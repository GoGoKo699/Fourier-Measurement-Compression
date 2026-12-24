# Fourier measurement compression

**How many labels must a detector report to preserve the exact point where two noisy quantum measurements become incompatible?** Consider a position basis and its Fourier basis on any finite abelian group of size $`d`$. One label must be returned on every trial.

The cost is the larger of the two output counts. For $`d>2`$ the minimum cost is

```math
K_{\rm exact}=\max\{3,p\},
```

where $`p`$ is the smallest prime divisor of $`d`$. For two dimensions the cost is two. Randomizing the reports cannot improve the minimum.

| Dimension | A working pair of label counts | Minimum cost |
|---:|---:|---:|
| 9 | 3 and 3 | 3 |
| 25 | 5 and 3 | 5 |
| 256 | 2 and 3 | 3 |
| 257 | 257 and 3 | 257 |

## A detector with three lights

In cyclic dimension nine, report the position modulo three. At the Fourier detector, give 0 and 3 their own lights and route every other outcome to the third. The relative phase of these two Fourier modes stays constant within each position bin. The compressed pair therefore preserves a test that already detects every visibility above the full threshold.

Each fine measurement mixes the ideal distribution with uniform noise of weight $`1-\eta`$ **before** reporting. Two measurements are compatible if one joint measurement reproduces both distributions as marginals for every input. The known full threshold is

```math
\eta_0=\frac{\sqrt d+2}{2(\sqrt d+1)}.
```

The pair is compatible up to and including this value. The converse proves that no other test can restore this boundary with fewer labels. This concerns the threshold alone. The detector still performs the fine measurement, and its report generally loses information about the input.

## What changes with a tolerance?

For any fixed positive allowance in visibility, **one bit per setting eventually suffices**, even along prime dimensions. The best binary threshold exceeds the full one by at least order $`d^{-1/4}`$ and at most order $`(\log d/d)^{1/4}`$. Giving one setting a third outcome reduces the upper bound to order $`\sqrt{\log d/d}`$. At an additive allowance of $`d^{-1/3}`$, the minimum larger alphabet is therefore exactly three for all sufficiently large dimensions. The general bounds leave a logarithmic gap in the binary rate.

## Reading routes

| Question | Start here |
|---|---|
| How do the reports and the noise work? | [Model and optimal construction](science/model.md) |
| Why can no other reporting rule do better? | [Converse](science/converse.md) |
| How can one bit become enough? | [Approximate preservation](science/tolerance.md) |
| How do I learn the argument? | [Milestones](learning/MILESTONES.md) · [Review bridge](learning/BRIDGE.md) |
| Which results are inherited? | [Related work](references/RELATED_WORK.md) · [Bibliography](references/references.bib) |
| How can I reproduce the checks? | [Verification](verification/README.md) · [Source guide](llms.txt) |

Run `python3 verification/check.py` with Python 3.10 or later. The [verification guide](verification/README.md) gives the additional checks and their limits.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
