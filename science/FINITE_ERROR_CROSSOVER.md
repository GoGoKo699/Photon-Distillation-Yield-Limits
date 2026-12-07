# The finite-error crossover of Fourier photon distillation

The untapped Fourier receiver can either purify or amplify distinguishability errors, depending on its batch size. With one photon per input and a small input error rate $`\epsilon`$, the first crossover occurs near $`N\epsilon=\log N`$. A smaller batch with $`N\epsilon`$ fixed has constant herald yield and a quadratic output error in $`\epsilon`$.

## Model and results

Use the [untapped Fourier multiport and its zero-character count rule](OPTICAL_CONSTRUCTION.md#1-unitary-and-detector-rule). Output zero is chosen in advance and a herald reports exactly $`N-1`$ detected photons with zero total Fourier character. There is no optical loss. Each input is independently in a shared internal mode $`|g\rangle`$ with probability $`1-\epsilon`$. Otherwise it has a state $`\sigma_i`$ supported on its orthogonal complement. The $`\sigma_i`$ can vary with the input and with $`N`$. The detectors resolve number and are blind to internal mode.

Take $`N`$ through primes. Let $`h_N(\epsilon)`$ be the probability of a herald, $`B_N(\epsilon)`$ the joint probability of a herald and an orthogonal survivor, and $`e_N(\epsilon)=B_N(\epsilon)/h_N(\epsilon)`$ the conditional output error. All attempts cost $`N`$ photons, giving mean input consumption $`N/h_N(\epsilon)`$ per successful herald.

**The Poisson regime.** For $`N\epsilon\to\lambda\in[0,\infty)`$,

```math
\begin{aligned}
h_N(\epsilon)&\longrightarrow \tfrac14 e^{-\lambda},\\
N^2 e_N(\epsilon)&\longrightarrow \lambda(2e^\lambda-1).
\end{aligned}
```

For example, in this constant-yield family, taking $`\lambda\approx0.76804`$ minimizes the leading error coefficient $`(2e^\lambda-1)/\lambda`$ for $`\lambda\gt 0`$. It gives output error about $`4.31107\epsilon^2`$ and mean consumption about $`6.62214/\epsilon`$. The optimum in this family is the unique root of $`2e^\lambda(\lambda-1)+1=0`$.

**The crossover window.** For $`N\epsilon-\log N\to x\in\mathbb R`$,

```math
\begin{aligned}
N h_N(\epsilon)&\longrightarrow \tfrac14(1+e^{-x}),\\
\frac{e_N(\epsilon)}{\epsilon}&\longrightarrow \frac{2}{1+e^{-x}}.
\end{aligned}
```

Thus every fixed negative $`x`$ gives purification and every fixed positive $`x`$ gives amplification for large enough $`N`$. The first positive root of $`e_N(\epsilon)=\epsilon`$ exists for sufficiently large prime $`N`$ and obeys $`N\epsilon_N^*=\log N+o(1)`$. The yield in the window implies mean consumption asymptotic to $`4N^2/(1+e^{-x})`$. All limits are uniform in the choices of internal error states. The proof gives a locally uniform limit in $`x`$ as well.

## Fourier projection and a uniform error bound

Condition on a fixed set $`S`$ of $`k`$ bad inputs and on pure states for those inputs. Mixtures follow by linearity. Denote the resulting normalized Fock vector by $`|\Psi_S\rangle`$ and the one-step cyclic translation of the input modes by $`T`$. Inverting the Fourier transform takes the zero-character projector to

```math
\Pi=\frac{1}{N}\sum_{j=0}^{N-1}T^j.
```

The pulled-back occupation of output zero is the occupation of the uniform spatial mode. Let $`X`$ count its photons in the bad internal subspace and $`Y`$ its photons in $`|g\rangle`$. Both commute with $`T`$. Write $`Q_b=\mathbf 1_{X=1,Y=0}`$ and $`Q_g=\mathbf 1_{X=0,Y=1}`$. The bad and good joint herald probabilities are

```math
\langle\Psi_S|Q_b\Pi|\Psi_S\rangle,\qquad
\langle\Psi_S|Q_g\Pi|\Psi_S\rangle.
```

If $`1\le k\lt N`$, every nonidentity translation at prime $`N`$ changes the bad set, so the input is orthogonal to every one of its nonidentity translates. Therefore $`\|\Pi|\Psi_S\rangle\|^2=1/N`$ and the total herald probability is at most $`1/N`$. The bad joint success also obeys

```math
\langle\Psi_S|Q_b\Pi|\Psi_S\rangle
\le \langle\Psi_S|X\Pi|\Psi_S\rangle
=\frac{k}{N^2}.
```

Indeed, the mode-occupation operator $`X`$ transfers a bad photon from one input to another. Any transfer between distinct inputs creates a hole and a spatial double occupation, which is orthogonal to all the translated collision-free input vectors. Its restriction to the collision-free subspace is $`k/N`$ times the identity on the sector with $`k`$ bad photons.

Write $`H_N=h_N(0)`$. The ideal one-survivor rate is $`H_N\to1/4`$ by the [uniform-row integral](OPTICAL_CONSTRUCTION.md#4-fixed-coupling-asymptotic-attainment). For one bad input the exact joint probabilities are $`h_N(\epsilon\mid k=1)=H_N/N`$ and $`B_N(\epsilon\mid k=1)=H_N/N^2`$. The normalized projection of the one-bad input is the uniform superposition over its bad position. It is the normalized collective internal raising operator from $`g`$ to that one bad state applied to the ideal input. That operator commutes with the spatial interferometer and with number-only selection. In the one-survivor event the bad excitation lands at the survivor with probability $`1/N`$. Equivalently the bad joint probability follows from the [accepted-amplitude identity](OPTICAL_CONSTRUCTION.md#2-accepted-amplitudes-erase-the-erroneous-photons-input-label).

## Few bad inputs

We show that, uniformly for $`2\le k\le C\log N`$ for any fixed $`C\gt 0`$, the herald probabilities conditioned on any bad mask and internal states are

```math
\begin{aligned}
\langle\Psi_S|(Q_b+Q_g)\Pi|\Psi_S\rangle
   &=\frac{1+o(1)}{4N},\\
\langle\Psi_S|Q_b\Pi|\Psi_S\rangle
   &=\frac{k(1+o(1))}{2N^2}.
\end{aligned}
```

### Identity translation

The good and bad fields factor because their internal subspaces are orthogonal. The diagonal good mode has $`m=N-k`$ identical photons in distinct inputs. Its zero- and one-photon probabilities tend to $`1/2`$ and $`1/4`$, uniformly for $`k\le C\log N`$. The diagonal generating matrix element for that field is the $`d=0`$ case of the integral below. At $`z=0`$ it gives the vacuum probability; differentiating there gives the one-photon probability. In both integrals, $`(1-t/N)^{m-a}\to e^{-t}`$ for fixed $`t`$ uniformly over those $`k`$ and $`a=0,1`$. The bound $`|1-t/N|\le e^{t/(2N)}`$ gives integrable majorants.

For the bad field, the diagonal expectations obey $`\mathbb E X=k/N`$ and $`\mathbb E(X)_2\le 2k(k-1)/N^2`$. For the second bound, expand two annihilations of the uniform mode over occupied sites. The two ordered sequences for the same removed pair add at most twice their summed squared norms, and the different removed pairs leave orthogonal spatial occupancies. Summation over the two annihilated internal labels uses the norm-one condition for each photon. Since $`n\le n(n-1)`$ for integers $`n\ge2`$, it follows that

```math
\Pr(X=0)=1-O(k/N),\qquad
\Pr(X=1)=k/N+O(k^2/N^2).
```

The identity contribution to the unaveraged joint bad term is consequently $`(1+o(1))k/(2N)`$, and the identity contribution to total heralding is $`1/4+o(1)`$.

### Nonidentity translations

For a translation $`j\ne0`$, put $`d=|S\setminus(S+j)|`$. It is positive for prime $`N`$ and $`0\lt k\lt N`$. The two good fields also differ by $`d`$ removed sites. For arbitrary good input sets $`A,A'`$ of size $`m`$ with this distance, the uniform-mode occupation generating matrix element is

```math
\langle A'|z^Y|A\rangle
   =\frac{(z-1)^d}{N^d}\int_0^\infty
       t^d e^{-t}\bigl(1+(z-1)t/N\bigr)^{m-d}\,dt .
```

To derive it, expand $`z^Y`$ as $`\sum_{r\ge0}(z-1)^r(Y)_r/r!`$. Removing $`r`$ photons from each set leaves common spatial configurations exactly when $`r\ge d`$. There are $`\binom{m-d}{r-d}`$ such configurations and each contributes $`(r!)^2/N^r`$ to the falling factorial. Integrating $`t^r e^{-t}`$ gives the generating expression. Its value and derivative at zero give the vacuum and one-photon matrix elements. From $`|1-t/N|\le e^{t/(2N)}`$, both have magnitude at most

```math
6(d+1)\,\frac{2^d d!}{N^d}.
```

For the bad field the internal labels can differ. Its falling factorial matrix element for order $`r`$ is still zero for $`r\lt d`$, since otherwise the remaining bad spatial sets cannot match. For $`r\ge d`$ its magnitude is bounded by $`(k)_r^2/N^r`$. In the annihilation expansion, the two ordered sequences of removed sites form at most $`(k)_r^2`$ pairs. For each pair the internal contraction, summed over the removed-mode basis labels, is a product of normalized internal overlaps and has magnitude at most one. Remaining sites also contribute normalized overlaps. Expanding the vacuum or one-photon projector using these falling factorials then bounds either matrix element by

```math
\sum_{r=d}^k (r+1)(k^2/N)^r
   \le 4(d+1)(k^2/N)^d
   \qquad (k^2/N\le 1/2).
```

Multiplying the two field bounds controls each herald term by

```math
24(d+1)^2\,2^d d!\,(k^2/N^2)^d .
```

At most $`k(k-1)`$ nonidentity translations have overlapping bad sets, because every such shift is the nonzero difference of two members of $`S`$. For them the product is $`O(k^2/N^2)`$. For the other translations $`d=k`$ and the product is $`O(k^4/N^4)`$ when $`k\ge2`$. These bounds follow by comparing consecutive $`d`$ terms, whose ratio is $`O(k^3/N^2)`$ over $`1\le d\le k`$. Summing gives $`O(k^4/N^2)`$ before the factor $`1/N`$ in $`\Pi`$. This is $`o(k/N)`$ uniformly in the stated range, so it cannot change either leading diagonal term.

## Averaging the input errors

The input bad count $`K`$ is binomial with parameters $`N,\epsilon`$. Put $`q_N=\Pr(K=0)=(1-\epsilon)^N`$. In the Poisson regime, the all-good term gives the limiting herald yield. The contribution from $`1\le K\lt N`$ is at most $`1/N`$, and the all-bad event has negligible probability. For the bad joint success, $`N^2B_N(\epsilon\mid K=k)\le k`$ for $`k\lt N`$, with the all-bad contribution bounded by $`N^2\epsilon^N`$. The binomial counts are uniformly integrable when their means are bounded, for instance by their bounded second moments. The one-bad contribution with coefficient $`1/4`$ and all higher fixed counts with coefficient $`k/2`$ therefore give

```math
N^2 B_N(\epsilon)\longrightarrow
  \tfrac14\lambda e^{-\lambda}
  +\tfrac12\lambda(1-e^{-\lambda}).
```

Dividing by the limiting $`h_N`$ gives the Poisson formula.

In the crossover window the bad count has mean $`\log N+O(1)`$ and $`Nq_N\to e^{-x}`$. For a sufficiently large constant $`C`$, the binomial Chernoff bound gives $`\Pr(K\gt C\log N)=O(N^{-3})`$. This bound is uniform for bounded $`N\epsilon-\log N`$ and renders the tail negligible for both joint probabilities. The $`K=1`$ probability tends to zero and contributes a vanishing fraction of the count mean. The all-good and nonzero-count cases yield

```math
\begin{aligned}
h_N(\epsilon)&=q_N H_N+(1-q_N)(1+o(1))/(4N),\\
B_N(\epsilon)&=(1+o(1))\epsilon/(2N).
\end{aligned}
```

This proves the limiting crossover ratios. To locate the first root, consider any sequence $`\epsilon\gt 0`$ with $`N\epsilon-\log N\to-\infty`$. The uniform bound gives $`B_N/\epsilon\le 1/N+\epsilon^{N-1}`$, and $`h_N\ge q_NH_N`$ with $`Nq_N\to\infty`$. Hence $`e_N/\epsilon\to0`$ there. On any compact interval of negative crossover coordinates, the locally uniform formula puts the ratio strictly below one for large enough $`N`$. For every fixed $`\delta\gt 0`$ these two facts exclude a positive root at or below $`(\log N-\delta)/N`$. At $`(\log N+\delta)/N`$ the ratio exceeds one. The numerator and denominator depend continuously on $`\epsilon`$ and $`h_N\ge q_NH_N\gt 0`$ throughout this interval. The root therefore has the stated location.

## Interpretation and comparison

The all-good contribution to the herald remains close to a quarter of the probability of getting no bad input. A typical bad batch in the crossover window passes the character test at a probability of order $`1/N`$. The two contributions become comparable when the all-good probability also reaches order $`1/N`$. The bad-survivor term then governs the change from purification to amplification.

[Saied et al., arXiv:2404.14217v4](https://arxiv.org/html/2404.14217v4#S3) give the Fourier protocol, its one-error result and the projection to the symmetry-preserving sector. Their Figure 3 reports a finite-size power-law fit for the threshold with mutually orthogonal bad states, and Conjecture III.15 proposes a herald-yield lower bound. The asymptotic crossover above includes that error model and identifies an explicit logarithmic scale. The prime-size acceptance rule here agrees with their ideal-pattern rule by their Theorem III.11. Some composite Fourier multiports have zero-character records with zero amplitude on the ideal input. Keeping or removing those records gives distinct finite-error experiments. The stated crossover is for the prime-size receiver, and the [all-network cost converse](THEOREM.md) still concerns the zero-error derivative taken first.

[Verification instructions](../verification/FINITE_ERROR.md) give an exact finite-count calculation and an independent optical check.
