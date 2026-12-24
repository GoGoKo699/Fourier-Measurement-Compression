# Two measurements, two records

[Overview](../README.md) · [Converse](converse.md) · [Tolerance](tolerance.md)

A position detector and a Fourier detector can each have many pixels. Suppose the electronics can report only a few distinct values. We want to preserve the boundary between statistics that admit one common measurement and those that do not. A small alphabet is useful even if the underlying apparatus cannot be made smaller.

## What is fixed

Let $`G`$ be a finite abelian group of order $`d\ge 2`$, written additively. The dual group labels the characters $`\chi_y`$. These are phase functions obeying $`\chi_y(x+x')=\chi_y(x)\chi_y(x')`$. Set $`s=\sqrt d`$ and choose orthonormal bases with

```math
\langle e_x|f_y\rangle=\chi_y(x)/s.
```

Thus the squared overlaps are all $`1/d`$. For a cyclic group use $`\chi_y(x)=\exp(2\pi ixy/d)`$. The trivial character has label zero. Write $`P_x`$ and $`Q_y`$ for the projectors onto these vectors. With $`r=(1-\eta)/d`$, the two fine measurements have effects

```math
E_x=\eta P_x+rI,\qquad F_y=\eta Q_y+rI.
```

A positive operator valued measure (POVM) is a family of positive semidefinite effects summing to the identity. Each state assigns probabilities by taking the trace of the state times each effect. The scalar $`0\le\eta\le1`$ is the common visibility.

A report channel assigns each fine label a distribution over a fixed alphabet. Only the reported value and the choice of measurement are available. There is no side record, postselection, joint processing across runs or extra choice of binning setting. For a deterministic bin $`S`$ the reported effect is

```math
E(S)=\eta P_S+(1-\eta)\frac{|S|}{d}I,
\qquad P_S=\sum_{x\in S}P_x.
```

The larger bin receives more noise. Adding uniform noise to the final alphabet instead would define a different experiment.

Compatibility means there are positive operators $`J_{ab}`$ with row sums the first reported POVM and column sums the second. They form a single POVM. Mixing any compatible point with the noise-only pair retains compatibility. The largest compatible visibility exists by compactness, and any classical processing can only increase it. The cost is the larger alphabet size. We minimize this cost subject to preserving the full critical visibility.

## The full boundary

The threshold and the following parent are [known for mutually unbiased bases](../references/RELATED_WORK.md). Define

```math
v_{xy}=e_x+\overline{\chi_y(x)} f_y,\qquad
J_{xy}=\frac{|v_{xy}\rangle\langle v_{xy}|}{2d(1+1/s)}.
```

Summing the numerators over the second index gives $`(d+2s)P_x+I`$ by character orthogonality. Interchanging the bases gives the other marginal. Thus the parent works at

```math
\eta_0=\frac{s+2}{2(s+1)}.
```

Summing its cells within each pair of bins proves compatibility at this same point for any partition. The next argument rules out higher visibility even after a particular compression.

## Keeping the right phase

Let $`p`$ be the smallest prime divisor of $`d`$. The dual group has order $`d`$, so it has a character $`k`$ of order $`p`$ by Cauchy's group theorem. Its image contains exactly $`p`$ phases. Use the following deterministic reports.

1. At the first detector return the value of $`\chi_k(x)`$. In the cyclic case choose $`k=d/p`$ and return the residue modulo $`p`$.
2. At the second detector distinguish $`0`$, $`k`$ and all remaining labels together. Omit the empty remainder at $`d=2`$.

The report can be implemented by comparing labels and evaluating a character in the known group. No tomography or optimization over input states enters this construction.

Let $`A_a,B_b`$ denote the two reported POVMs. If a parent exists, positivity of each cell on the span of the two distinguished modes gives the [coherence bound](../references/RELATED_WORK.md)

```math
\sum_a|\langle f_0|A_a|f_k\rangle|
\le \sum_b\sqrt{b_0 b_k},
\qquad b_j=\langle f_j|B_b|f_j\rangle .
```

Indeed use the triangle inequality on the row sums, bound each off-diagonal entry by the geometric mean of its two diagonal entries, then apply Cauchy–Schwarz down each column. Here $`b_j`$ refers to the current column $`b`$.

The noise is diagonal. Each first-detector bin adds equal-phase terms, so the left side is exactly $`\eta`$. The right side is the overlap of two distributions with the high-probability outcome in different singleton bins. Consequently

```math
\eta\le 2\sqrt{r(\eta+r)}+(d-2)r.
```

For $`\eta\lt1`$, divide by $`1-\eta`$ and set $`t=\eta/(1-\eta)`$. The bound becomes $`dt\le 2\sqrt{dt+1}+d-2`$, or $`(\sqrt{dt+1}-1)^2\le d`$. This is exactly $`\eta\le\eta_0`$. At visibility one the inequality fails directly.

In dimension nine the position bins are the three residue classes. Modes 0 and 3 have relative phases constant on each class. Modes 0 and 1 instead cancel within every class. Losing this witness alone would not prove a threshold change. The [independent linear test](../verification/README.md) illustrates that distinction.

## Result and scope

The [converse](converse.md) proves that the construction minimizes the larger alphabet, including among stochastic reports. The optimum is two for $`d=2`$ and $`\max(3,p)`$ otherwise. It need not minimize the sum of the alphabet sizes. Only one setting must retain all labels in prime dimension above three. The construction says nothing about detector fabrication, sample complexity, or the ability to reconstruct the discarded record.

The result concerns a single pair of complementary settings. Asking for one parent for many alternative binary questions would change the experiment. The [tolerance bounds](tolerance.md) show why exact equality also matters.
