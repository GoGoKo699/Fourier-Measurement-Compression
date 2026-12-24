# Why every smaller alphabet loses the boundary

[Model](model.md) · [Approximate preservation](tolerance.md) · [Checks](../verification/README.md)

**Claim.** For the two noisy Fourier measurements of the [model](model.md), equality with the full critical visibility requires at least $`p`$ labels on one setting, where $`p`$ is the least prime divisor of $`d`$. Both settings cannot be binary for $`d>2`$.

The phase construction proves sufficiency. Necessity has to rule out every possible incompatibility witness. We do that by studying what such a witness must annihilate at the boundary. The argument uses no covariance assumption on a reporting rule.

## Random reports

Fix alphabet caps. Draw a deterministic table by independently sampling one report for each input label according to the channel. Forget the table. This reproduces the stochastic report, and we may draw a pair of tables for the two settings. At any given visibility at which all the deterministic pairs are compatible, mixing their parents gives compatibility of the randomized pair. There are finitely many tables. Thus a strict improvement of the compatible interval for *each* deterministic pair gives a common strict improvement for *all* stochastic pairs. This also applies to the quantitative bounds below. Delete unused labels.

## Two binary detectors

A trivial setting is compatible with any other. For a nontrivial binary report the fraction of fine labels in its first bin is between $`1/d`$ and $`1-1/d`$. Keeping the projectors fixed, interpolate independently between these two endpoint noise fractions. At a high endpoint exchange the two outcomes and complement the projector. Both effects now take the form

```math
(1-\lambda)P+\lambda I/d,\qquad \lambda=1-\eta.
```

The [common-bias bound of Heinosaari, Kiukas and Reitzner](../references/RELATED_WORK.md) guarantees compatibility for any two such projections when

```math
\lambda\ge \frac{1}{2+\sqrt{8(d-1)}/d}.
```

For $`d>2`$ this lower endpoint is strictly less than $`1-\eta_0=1/(2+2/\sqrt d)`$. Mixing the four parents proves strict loss for all binary pairs. At $`d=2`$ the original pair already has two outcomes and a constant report cannot work.

## What a boundary witness must kill

Assume now that the two partitions preserve $`\eta_0`$. Consider the cone of pairs of row and column sums of positive arrays. It is closed because convergence of the sums bounds the total trace and hence every cell. A pair of normalized measurements in this cone automatically has a normalized parent.

Separate the reported pair just above $`\eta_0`$ from the cone using Hermitian row and column potentials. Lift these potentials to the fine labels as $`U_x,V_y`$, constant on the respective bins. Nonnegativity on the cone is precisely

```math
H_{xy}=U_x+V_y\succeq0
```

since a test array can have one nonzero cell. Normalize the mean trace of these matrices to one. They are now bounded, and the potentials can be taken bounded by fixing one column potential to zero. Take a subsequential limit as visibility decreases to the threshold. The limiting functional has value zero there by compatibility and continuity.

Evaluate it on the known parent. All summands are nonnegative, so each vanishes. With the [parent vectors](model.md) this gives

```math
H_{xy}(e_x+\overline{\chi_y(x)}f_y)=0.
```

Define operators by their columns in the two bases, $`M e_x=U_x e_x`$ and $`N f_y=V_y f_y`$. A bar over an operator family below denotes its uniform average. Sum the kernel equation over $`y`$. Then multiply the equation by $`\chi_y(x)`$ and sum over $`x`$. Using $`s=\sqrt d`$ gives

```math
(s+1)M+N=-s\bar V,\qquad
M+(s+1)N=-s\bar U.
```

For example, the sum of $`\overline{\chi_y(x)} f_y`$ over $`y`$ is $`s e_x`$. The system is invertible over the reals, so both operators are Hermitian. Adding the equations gives $`\mathrm{Tr}(M+N)=-s/(s+2)`$.

Put $`A_x=U_x+N`$ and $`B_y=V_y+M`$. These auxiliary operators are Hermitian and constant on bins. They need not be positive. The crucial identity is

```math
B_y e_x=H_{xy}e_x=-\overline{\chi_y(x)} A_x f_y. \qquad(1)
```

In particular $`\langle e_x|B_y|e_x\rangle\ge0`$. Yet the sum of $`\langle f_y|B_y|f_y\rangle`$ over all $`y`$ equals $`\mathrm{Tr}(M+N)\lt0`$. We will show that two small alphabets make this impossible.

## The frequency labels force a shift symmetry

Write $`F(y,m,n)=\langle f_m|B_y|f_n\rangle`$. Expanding (1) in the Fourier basis gives

```math
-s\langle f_m|A_x|f_y\rangle
=\sum_n F(y,m,n)\chi_{y-n}(x).
```

Hermiticity of $`A_x`$ gives the conjugate expression with $`m,y`$ exchanged. Match the coefficient of $`\chi_{y-n}`$ and use Hermiticity of $`B_m`$. This yields

```math
F(y,m,n)=F(m,m+y-n,y).
```

Apply the replacement twice. For $`h=m-n`$ it translates **all three** indices by $`h`$. To fix the first index, suppose the frequency partition uses fewer than $`p`$ labels. For nonzero $`h`$ the order of $`h`$ divides $`d`$ and is at least $`p`$. Two of the first $`p`$ points $`y+jh`$ share a label, say at $`j=a,b`$ with $`a>b`$. Translate forward by $`ah`$, replace the first index alone using $`B_{y+ah}=B_{y+bh}`$, then translate back by $`bh`$. The last two indices have moved by $`(a-b)h`$.

This identity holds for every pair of difference $`h`$ with the same first index. Since $`1\le a-b\lt p`$, the difference is coprime to the order of $`h`$. Iteration therefore proves

```math
F(y,m,n)=F(y,m+h,n+h). \qquad(2)
```

The zero difference is automatic. To transfer (2) to position, expand the matrix element $`B_y[u,x]`$ in that basis as

```math
\frac1d\sum_{m,n}\chi_m(u)\overline{\chi_n(x)} F(y,m,n).
```

Translating both positions by $`t=u-x`$ multiplies each summand by $`\chi_{m-n}(t)`$. This is exactly the change in character factors under $`(m,n)\mapsto(m+h,n+h)`$. That change of indices is bijective because it preserves the difference. By (2) the sum is unchanged.

## The position labels forbid a negative entry

Choose $`y`$ for which the Fourier expectation of $`B_y`$ is negative. Remove its phases by setting

```math
C[u,x]=\chi_y(x-u) B_y[u,x].
```

The diagonal is nonnegative. The sum of all entries is $`d\langle f_y|B_y|f_y\rangle\lt0`$. By (1) the column at $`x`$ has entries $`-\overline{\chi_y(u)}\langle e_u|A_x|f_y\rangle`$, so the number of distinct columns is at most the number of position reports. Also $`C[u,x]=C[u+t,x+t]`$ for $`t=u-x`$.

Choose an entry with negative real part for which the order of its difference $`t`$ is as small as possible. Restrict both axes to its coset of the cyclic subgroup generated by $`t`$. Mark the entries whose real parts are negative.

- A difference that does not generate the subgroup has smaller order. It has no marks by minimality.
- For a generating difference the translation just proved runs around the entire coset. The marks are constant on this cyclic diagonal.

The resulting zero-one matrix is circulant. It has a mark but its main diagonal is unmarked. Its columns are rotations of a nonconstant word, so the number of distinct columns is a divisor greater than one of the coset size. That divisor is at least $`p`$. Restricting rows and marking entries cannot increase the number of distinct columns.

Thus if the frequency setting uses fewer than $`p`$ reports, position must use at least $`p`$. Together with the binary exclusion and the [phase construction](model.md), this proves the exact law. The proof uses equality at the threshold. It gives no dimension-independent penalty for missing it, as the [approximation theorem](tolerance.md) demonstrates.

## The wrong pair in dimension nine

Keep the three position residues in the cyclic example but isolate frequencies 0 and 1. Suppose this retained the threshold. Take the normalized additive witness from above.

Fix a position bin and the seven-element frequency remainder. Any vector orthogonal to the fine parent rays in this cell must have its position amplitudes on the bin proportional to the phase pattern of each frequency in the remainder. This follows by taking its inner product with each ray $`v_{xy}`$ at fixed $`y`$. Frequencies 2 and 3 give linearly independent patterns there, so all three position amplitudes must vanish. The ray equations then force orthogonality to all seven frequency modes. Only modes 0 and 1 remain, and their restrictions to the bin are linearly independent too. Hence the vector is zero.

The remainder cell therefore has zero witness matrix in every position row. By additivity, each singleton column has the same witness matrix in every row. For fixed frequency its rays span the whole space, since they are the images of the position basis under $`I+3Q_y`$. These two matrices must also vanish, contradicting the witness normalization. The changed lights strictly increase the threshold.
