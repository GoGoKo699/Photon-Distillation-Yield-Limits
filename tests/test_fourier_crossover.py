"""Check prime Fourier branch probabilities by independent optical propagation."""
from fractions import Fraction
from math import exp, log
import unittest

import numpy as np

from tools.fourier_crossover import direct_branches, exact_branches, numeric_common_mode


class FourierCrossoverTests(unittest.TestCase):
    def test_exact_counts_against_fourier_permanents(self):
        for n in (3, 5, 7):
            for bad in range(n + 1):
                for distinct in (False, True):
                    with self.subTest(n=n, bad=bad, distinct=distinct):
                        exact = exact_branches(n, bad, distinct_bad_modes=distinct)
                        direct = direct_branches(n, bad, distinct_bad_modes=distinct)
                        np.testing.assert_allclose(direct, np.asarray(exact, dtype=float), atol=2e-14, rtol=0)
                        self.assertGreaterEqual(min(exact), 0)
                        if 0 < bad < n:
                            self.assertLessEqual(sum(exact), Fraction(1, n))
                            self.assertLessEqual(exact[1], Fraction(bad, n**2))

    def test_one_bad_uses_the_ideal_probability(self):
        for n in (3, 5, 7, 11):
            ideal_good, ideal_bad = exact_branches(n, 0)
            self.assertEqual(ideal_bad, 0)
            for distinct in (False, True):
                good, bad = exact_branches(n, 1, distinct_bad_modes=distinct)
                self.assertEqual(good + bad, ideal_good / n)
                self.assertEqual(bad, ideal_good / n**2)

    def test_poisson_and_threshold_regimes(self):
        n = 100003
        poisson, tail = numeric_common_mode(n, 1 / n, maximum_bad=48)
        self.assertLess(tail, 1e-15 / n**2)
        herald = poisson.sum()
        self.assertAlmostEqual(herald, 1 / (4 * exp(1)), delta=2e-6)
        self.assertAlmostEqual(n**2 * poisson[1] / herald, 2 * exp(1) - 1, delta=2e-4)
        for x in (-1, 0, 1):
            with self.subTest(x=x):
                epsilon = (log(n) + x) / n
                near_threshold, tail = numeric_common_mode(n, epsilon, maximum_bad=90)
                self.assertLess(tail, 1e-15 / n**2)
                herald = near_threshold.sum()
                self.assertAlmostEqual(n * herald, (1 + exp(-x)) / 4, delta=5e-4)
                ratio = near_threshold[1] / herald / epsilon
                self.assertAlmostEqual(ratio, 2 / (1 + exp(-x)), delta=3e-4)
                if x:
                    self.assertEqual(ratio > 1, x > 0)


if __name__ == '__main__':
    unittest.main()
