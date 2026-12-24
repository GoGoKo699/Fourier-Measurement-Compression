# What the reporting constraint changes

[Overview](../README.md) · [Bibliography](references.bib) · [Learning bridge](../learning/BRIDGE.md)

## The boundary and the measurement model

[Designolle, Farkas and Kaniewski](https://arxiv.org/abs/1906.00448), Eq. (72), give the depolarizing visibility for a pair of mutually unbiased bases. Their parent construction and the monotonicity of depolarizing robustness under postprocessing supply the starting boundary. Uniform noise on fine labels leads to noise proportional to the size of each bin.

[Das et al.](https://arxiv.org/abs/2401.01236v3), Definitions 1–2 and Sec. IV A, classify survival of incompatibility under classical operations and examine noisy bases in dimensions three and four. Their question about survival under all coarse-grainings has a different quantifier. Here the detector designer chooses one reporting map per basis and tries to retain the entire boundary. We use no numerical table as a premise.

[Gühne et al.](https://doi.org/10.1103/RevModPhys.95.011003), Sec. V.C.3, distinguish questions about coarse-grained measurements and coexistence. Requiring one parent to answer an entire menu of alternative binarizations would give the detector more settings than the two allowed here.

## Why the upper and lower bounds need different tools

[Kiukas, McNulty and Pellonpää](https://arxiv.org/abs/2011.07239), Propositions 1 and 3, relate off-diagonal coherence to overlap of the other measurement's outcome distributions and recover the full noisy-basis threshold. The [phase partition](../science/model.md) keeps the left side of their witness intact by grouping identical phases. Isolating two Fourier labels keeps its right side intact. Losing that witness would leave open whether another witness works.

[Heinosaari, Kiukas and Reitzner](https://arxiv.org/abs/1501.04554), Proposition 4 and Eqs. (15)–(18), bound the common biased noise needed for arbitrary binary effects. The proof here applies their bound at the two extremal bin fractions by outcome flips and convex mixing. The stronger asymptotic binary penalty also uses the prescribed bases and the relation between the two bin sizes and their overlap.

[Carmeli, Cassinelli and Toigo](https://arxiv.org/abs/1904.09451), Theorem 2, characterize extremality of full noisy Fourier pairs on the positive boundary in terms of parity of the dimension. An extreme pair can map to the boundary or the interior after grouping. That geometric classification does not decide which alphabets preserve the critical visibility.

The [converse](../science/converse.md) constrains **any** supporting functional by the fine parent rays. A collision of frequency labels enforces a translation symmetry, which limits what position labels can be merged. This symmetry is related to real Kirkwood–Dirac representations on finite groups, studied by [De Bièvre, Langrenez and Radchenko](https://arxiv.org/abs/2501.12252), Sec. 4. The proof uses a direct Fourier reindexing and a cyclic sign argument.

## Approximation

[Tao](https://arxiv.org/abs/math/0308286) gives the sharp additive uncertainty bound on exact supports for prime cyclic groups. [Zhu et al.](https://arxiv.org/abs/1707.05344) analyze periodic time-frequency concentration and spectra of discrete Fourier submatrices. Concentration concerns the mass of a vector in two windows. Compatibility concerns the existence of a positive joint array for all input states.

The [tolerance argument](../science/tolerance.md) constructs windows on an intermediate cyclic quotient and translates an overlap into a constraint on a joint cell. For two reports per detector the overlap must be tuned below one. With a third report one can instead split a window so its two parts have bounded overlaps while their union retains almost all the mass. A subgroup and its annihilator show why perfect concentration alone would give the wrong answer.
