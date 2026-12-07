"""Exact finite sums and numerical crossover checks for prime Fourier batches."""
from __future__ import annotations

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations
from math import comb, factorial, isqrt, log

import numpy as np
from scipy.special import roots_laguerre
from scipy.stats import binom


def check_prime(batch_size: int) -> None:
    if batch_size < 3 or any(batch_size % p == 0 for p in range(2, isqrt(batch_size) + 1)):
        raise ValueError('Use a prime batch size of at least three.')


@cache
def species_exact(n: int, photons: int, distance: int, count: int) -> Fraction:
    """A vacuum or one-photon matrix element for two same-species input sets."""
    return sum(
        (
            Fraction(
                (-1) ** (order - count)
                * comb(order, count)
                * factorial(order)
                * comb(photons - distance, order - distance),
                n**order,
            )
            for order in range(max(distance, count), photons + 1)
        ),
        start=Fraction(0),
    )


def shift_weights(n: int, bad: int):
    """Probability of an input-set distance under a random mask and shift."""
    yield 0, True, Fraction(1, n)
    if bad == 0 or bad == n:
        yield 0, False, Fraction(n - 1, n)
        return
    masks = comb(n, bad)
    for distance in range(1, min(bad, n - bad) + 1):
        # A nonzero prime shift orders all N sites in one cycle. Distance is
        # the number of runs of bad sites in that cycle. Count compositions
        # of both run lengths and cancel the choice of starting run.
        numerator = (n - 1) * comb(bad - 1, distance - 1) * comb(n - bad - 1, distance - 1)
        yield distance, False, Fraction(numerator, distance * masks)


def orthogonal_exact(n: int, bad: int, identity: bool, count: int) -> Fraction:
    """Bad-field matrix element when its photons have distinct internal modes."""
    if identity:
        if bad == 0:
            return Fraction(int(count == 0))
        if count == 0:
            return Fraction(n - 1, n) ** bad
        return Fraction(bad, n) * Fraction(n - 1, n) ** (bad - 1)
    vacuum = Fraction(-1, n) ** bad
    return vacuum if count == 0 else -bad * vacuum


def exact_branches(n: int, bad: int, *, distinct_bad_modes: bool = False) -> tuple[Fraction, Fraction]:
    """Return the joint good- and bad-survivor probabilities at fixed bad count."""
    check_prime(n)
    if not 0 <= bad <= n:
        raise ValueError('The bad count must lie between zero and the batch size.')
    probabilities = [Fraction(0), Fraction(0)]
    for distance, identity, weight in shift_weights(n, bad):
        for kept_bad in range(2):
            if distinct_bad_modes:
                bad_element = orthogonal_exact(n, bad, identity, kept_bad)
            else:
                bad_element = species_exact(n, bad, distance, kept_bad)
            probabilities[kept_bad] += (
                weight * bad_element * species_exact(n, n - bad, distance, 1 - kept_bad)
            )
    return tuple(probabilities)


@cache
def occupations(modes: int, photons: int):
    if modes == 1:
        return ((photons,),)
    return tuple(
        (first,) + rest
        for first in range(photons + 1)
        for rest in occupations(modes - 1, photons - first)
    )


@cache
def output_histogram(n: int, inputs: tuple[int, ...]) -> Counter:
    """Compute one species' Fourier probability by expanding each permanent."""
    omega = np.exp(2j * np.pi / n)
    input_orders = tuple(permutations(inputs))
    histogram = Counter()
    for counts in occupations(n, len(inputs)):
        if counts[0] > 1:
            continue
        outputs = tuple(mode for mode, count in enumerate(counts) for _ in range(count))
        powers = Counter(
            sum(i * j for i, j in zip(outputs, order)) % n
            for order in input_orders
        )
        permanent = sum(multiplicity * omega**power for power, multiplicity in powers.items())
        normalization = n ** len(inputs)
        for count in counts:
            normalization *= factorial(count)
        character = sum(mode * count for mode, count in enumerate(counts)) % n
        histogram[counts[0], character] += abs(permanent) ** 2 / normalization
    return histogram


def add_species(n: int, first: Counter, second: Counter) -> Counter:
    combined = Counter()
    for (count, character), first_probability in first.items():
        for (added, added_character), second_probability in second.items():
            if count + added <= 1:
                combined[count + added, (character + added_character) % n] += (
                    first_probability * second_probability
                )
    return combined


def direct_branches(n: int, bad: int, *, distinct_bad_modes: bool = False) -> np.ndarray:
    """Propagate each good or bad species optically then sum allowed count records."""
    result = np.zeros(2)
    for bad_inputs in combinations(range(n), bad):
        good_inputs = tuple(i for i in range(n) if i not in bad_inputs)
        good_hist = output_histogram(n, good_inputs)
        if distinct_bad_modes:
            bad_hist = Counter({(0, 0): 1.0})
            for bad_input in bad_inputs:
                bad_hist = add_species(n, bad_hist, output_histogram(n, (bad_input,)))
        else:
            bad_hist = output_histogram(n, bad_inputs)
        for kept_bad in range(2):
            result[kept_bad] += sum(
                bad_hist[kept_bad, character] * good_hist[1 - kept_bad, -character % n]
                for character in range(n)
            )
    return result / comb(n, bad)


@cache
def quadrature():
    return roots_laguerre(112)


@cache
def species_numeric(n: int, photons: int, distance: int, count: int) -> float:
    """Evaluate the occupation integral when the exact alternating sum is large."""
    nodes, weights = quadrature()
    scaled = nodes / n
    power = scaled**distance
    rest = (1 - scaled) ** (photons - distance)
    vacuum = np.dot(weights, power * rest)
    if count == 0:
        return (-1) ** distance * vacuum
    derivative = 0.0
    if photons > distance:
        terms = (photons - distance) * (1 - scaled) ** (photons - distance - 1) * scaled
        derivative = np.dot(weights, power * terms)
    return (-1) ** distance * (derivative - distance * vacuum)


def numeric_common_mode(n: int, epsilon: float, *, maximum_bad: int):
    """Sum the common-bad-mode probabilities and return the omitted count mass."""
    check_prime(n)
    if not 0 <= epsilon <= 1 or not 0 <= maximum_bad <= n:
        raise ValueError('Use an error probability in [0, 1] and a valid maximum bad count.')
    branches = np.zeros(2)
    for bad in range(maximum_bad + 1):
        probability = binom.pmf(bad, n, epsilon)
        for distance, _, weight in shift_weights(n, bad):
            for kept_bad in range(2):
                branches[kept_bad] += (
                    probability * float(weight)
                    * species_numeric(n, bad, distance, kept_bad)
                    * species_numeric(n, n - bad, distance, 1 - kept_bad)
                )
    return branches, float(binom.sf(maximum_bad, n, epsilon))


def main() -> None:
    for n in (101, 1009, 10007, 100003):
        branches, omitted = numeric_common_mode(n, 1 / n, maximum_bad=48)
        herald = branches.sum()
        print(f'N={n}: Poisson lambda=1, h={herald:.8f}, N^2 e={n*n*branches[1]/herald:.8f}, tail={omitted:.1e}')
        for x in (-1, 0, 1):
            epsilon = (log(n) + x) / n
            branches, omitted = numeric_common_mode(n, epsilon, maximum_bad=90)
            herald = branches.sum()
            print(f'N={n}: x={x:+d}, N h={n*herald:.8f}, e/epsilon={branches[1]/herald/epsilon:.8f}, tail={omitted:.1e}')


if __name__ == '__main__':
    main()
