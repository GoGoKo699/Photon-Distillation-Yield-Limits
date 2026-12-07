# Finite-error Fourier checks

From the repository root, install the [pinned dependencies](../requirements.txt) and run:

```bash
python -m unittest discover -s tests -p test_fourier_crossover.py -v
python tools/fourier_crossover.py
```

The test also runs during ordinary test discovery in the [full verification workflow](README.md). It uses two independent finite calculations.

- The exact rational calculation evaluates the matrix elements of the Fourier-character projector. At prime batch size, each nonidentity shift puts all inputs on one cycle. With $`0\lt k\lt N`$ bad inputs, a mask at distance $`d`$ from its shift has $`d`$ bad runs. There are $`\frac{N}{d}\binom{k-1}{d-1}\binom{N-k-1}{d-1}`$ such masks, found by composing the good and bad runs and dividing by the choice of starting run. It evaluates both one common bad mode and mutually orthogonal bad modes.
- The direct calculation propagates each species using Fourier permanents, sums detector occupations by character, and accepts precisely one photon at the survivor. It verifies both joint survivor branches for every error count at $`N=3,5,7`$ for the same two internal models. The zero- and one-bad identities and the uniform occupancy bound also have exact tests.

The command-line calculation evaluates the sparse-error common-mode sums with Gauss–Laguerre quadrature and reports the omitted binomial mass. The large-batch smoke test samples both sides of the crossing at $`N=100003`$ and checks the Poisson case. Representative values are:

| Input scaling | Yield | Output error |
|---|---:|---:|
| $`N\epsilon=1`$ | $`h_N=0.09197121`$ | $`N^2e_N=4.43641307`$ |
| $`N\epsilon-\log N=-1`$ | $`Nh_N=0.92921681`$ | $`e_N/\epsilon=0.53799675`$ |
| $`N\epsilon-\log N=0`$ | $`Nh_N=0.49986189`$ | $`e_N/\epsilon=1.00010110`$ |
| $`N\epsilon-\log N=1`$ | $`Nh_N=0.34192909`$ | $`e_N/\epsilon=1.46201805`$ |

These numerical trends complement the [infinite-batch proof](../science/FINITE_ERROR_CROSSOVER.md), which gives both limiting statements uniformly over the allowed bad-state families.
