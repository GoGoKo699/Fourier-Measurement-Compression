# Allowing a shift in the noise threshold

[Model](model.md) · [Exact converse](converse.md) · [Verification](../verification/README.md)

Let $`\Delta_{a,b}`$ denote the smallest reported critical visibility minus the full critical visibility $`\eta_0`$ with at most $`a,b`$ labels on the respective settings. The [finite mixture argument](converse.md) permits deterministic partitions throughout. The error is additive in visibility.

**Theorem.** For absolute positive constants $`c_0,C`$ and every finite abelian group of sufficiently large order $`d`$,

```math
c_0 d^{-1/4}\le\Delta_{2,2}
\le C(\log d/d)^{1/4},
\qquad
0\le\Delta_{3,2}\le C\sqrt{\log d/d}.
```

The two settings can be exchanged. Thus any fixed positive tolerance eventually needs at most one bit per setting. If the tolerance shrinks like $`d^{-1/3}`$, the minimum larger alphabet is eventually **exactly three**. The binary lower bound exceeds that allowance and the three-by-two upper bound falls below it. Along the primes this interpolates between full reporting on one setting for equality and a single bit for fixed tolerance.

## A lower bound on every binary report

Complement labels and exchange settings so the selected fractions satisfy $`0\lt a\le b\le1/2`$. Trivial settings need no bound. Denote the corresponding projections by $`P,Q`$ and put $`w=1-\eta`$. Two projections split into commuting pieces and two-dimensional blocks with rank-one projections. To see this, diagonalize $`PQP`$ on the range of $`P`$. An eigenvector with eigenvalue strictly between zero and one and its image under $`Q`$ span an invariant plane. Such planes are orthogonal for orthogonal eigenvectors. Endpoints and the remaining complement commute. On each plane the eigenvalues of the sum are one plus or minus the overlap. Thus $`\|P+Q\|=1+\|PQ\|`$ for nonzero projections.

If $`b\lt1/(4\sqrt d)`$, flat Fourier entries give

```math
\|PQ\|^2\le\mathrm{Tr}(PQ)=dab\lt1/16.
```

At $`\eta=1/2+d^{-1/4}/20`$ the two selected effects sum to at most the identity for large $`d`$. Set their common cell to zero and fill the other three by subtraction.

Otherwise keep $`F=\eta Q+wbI`$ and consider $`E=\eta P`$. Interpolation with $`I-\eta(I-P)`$ will give the actual first effect, since the following argument works for every projection. On a noncommuting plane put $`z=\mathrm{Tr}(PQ)`$ within that plane and $`u=wb`$. A joint cell $`gP`$ works if $`0\le g\le\eta`$ and

```math
g\le\frac{u(\eta+u)}{u+\eta(1-z)},\qquad
\eta-g\le\frac{(1-u)(w-u)}{w-u+\eta z}.
```

These are the conditions $`gP\le F`$ and $`(\eta-g)P\le I-F`$, obtained by conjugating with the appropriate inverse square root. The denominators sum to one. By Cauchy–Schwarz the two upper bounds sum to at least

```math
\left(\sqrt{u(\eta+u)}+\sqrt{(1-u)(w-u)}\right)^2.
```

For $`1/2\le\eta\lt1`$ this is at least $`\eta`$ precisely when $`(2\eta-1)^2\le4w^3 b(1-b)`$, by squaring after moving the two nonradical terms. Then a suitable split exists. At the same test visibility as above the left side is $`d^{-1/2}/100`$ and the right side is at least $`4(0.45)^3/(8\sqrt d)`$. This proves compatibility. Since $`\eta_0-1/2=1/[2(\sqrt d+1)]`$, subtraction gives the claimed lower order. Only mutual unbiasedness was needed here.

## What an overlap forces

For selected projections $`S,T`$ of rank fractions $`a,b`$ let $`c=\|ST\|\lt1`$. In any joint measurement the common cell $`J`$ is below both corresponding noisy effects. On the complement of each projection it is bounded by that effect's noise. Consequently

```math
(1-c)J\le J^{1/2}(2I-S-T)J^{1/2}
\le w(a+b)I.
```

For the last step, the norm of $`J^{1/2}(I-S)J^{1/2}`$ equals that of $`(I-S)J(I-S)`$ by exchanging a product and its adjoint product. The latter is at most $`wa`$. The same holds for $`T`$. If the selected events are the yes bins of two binary reports, their intersection also dominates the sum of the effects minus the identity. Thus

```math
\eta(1+c)-1+w(a+b)\le\frac{w(a+b)}{1-c}.
\qquad(1)
```

We want high overlap and little added noise, but $`c=1`$ defeats this argument. For a subgroup and its annihilator the projections actually commute. The frequency projector averages over translates within each subgroup coset and hence preserves the subgroup and its complement.

## Finding two small, nearly coincident subspaces

Put $`r=\lceil\log_2 d\rceil`$ and $`\rho=3\sqrt{r/d}`$. We construct position and frequency subsets with rank fractions at most $`\rho`$ and $`\|ST\|^2\ge1-1/d`$.

Take a chain of subgroups from zero to the whole group with cyclic prime quotients. Such a chain follows by successively lifting prime-order subgroups of the remaining quotient. Pick adjacent groups $`H\subset K`$ straddling $`\sqrt d`$. Write $`h=|H|`$, $`q=|K|/h`$, $`N=\sqrt d/h`$ and $`M=q/N`$.

If $`N\le2\sqrt r`$, choose $`H`$ and its annihilator. If $`M\le2\sqrt r`$, use $`K`$ instead. Each pair has ranks at most $`2\sqrt{rd}`$, and the normalized subgroup indicator lies in both ranges.

Otherwise identify $`K/H`$ with the cyclic group of prime order $`q`$. Let $`L=\lceil N/\sqrt r\rceil`$, $`W=M\sqrt r`$. On this quotient convolve the uniform probability on $`0,\ldots,L-1`$ with itself $`r`$ times in total. Lift the result to a vector constant on the corresponding cosets of $`H`$ and zero outside $`K`$. Take $`S`$ to cover its support. Its rank is at most

```math
h[r(L-1)+1]\le(\sqrt r+1)\sqrt d .
```

Only characters trivial on $`H`$ contribute. Each quotient frequency has $`d/|K|`$ extensions to the group, since its extensions form a coset of the annihilator of $`K`$ and restriction is onto by counting. On these extensions the Fourier coefficients are proportional to $`U_j^r`$, where $`U_j`$ is the mean of $`\exp(2\pi i j t/q)`$ over the initial interval, up to conjugation. Use centered representatives and let $`T`$ keep all extensions with $`|j|\le W`$. Its rank is at most $`(2W+1)d/|K|\le(2\sqrt r+1)\sqrt d`$.

Outside this band the geometric sum and the sine bound on a half-period give

```math
|U_j|\le\frac{q}{2L|j|}\le\frac{W}{2|j|}\lt\frac12.
```

The zero frequency has unit amplitude before the common normalization. The lost squared norm fraction is therefore at most $`q4^{-r}\le1/d`$. Normalizing the lifted vector proves the overlap claim. This includes the case of prime $`d`$, where the chain has just one step.

## One bit on both settings

Keep $`T`$ fixed and add position labels of $`S`$ one at a time to an initially empty projector $`R`$. Each step raises the greatest eigenvalue of $`TRT`$ by at most $`b\le\rho`$ because the update is rank one with trace $`b`$. Stop at its first crossing of $`1-\sqrt\rho`$. The preceding estimate guarantees a crossing. With $`c=\|RT\|`$ we get

```math
\sqrt\rho-\rho\le1-c^2\le\sqrt\rho .
```

Thus $`1-c`$ has order $`\sqrt\rho`$. Report membership in $`R`$ and $`T`$. Their fractions sum to at most $`2\rho`$. Equation (1) forces $`\eta\le1/2+O(\sqrt\rho)`$ for any compatible pair, proving the binary upper bound. If the group has a subgroup of size within a constant factor of $`\sqrt d`$, the same argument starts with exact concentration and uses $`\rho=O(d^{-1/2})`$. Then the binary rate is sharp up to constants without a logarithm.

## A third label separates the rates

Start again with the untrimmed $`S,T`$. Split the positions in $`S`$ into two classes $`S_1,S_2`$ by independent fair signs. With $`D=T(S_1-S_2)T`$, cancellation of distinct signs gives

```math
\mathbb E\,\mathrm{Tr}(D^2)
=\mathrm{rank}(S)b^2\le d\rho^3=o(1).
```

Indeed the squared Hilbert–Schmidt norm of each compressed rank-one summand is $`b^2`$. Fix a split with $`\|D\|\le1/2`$ for large $`d`$. It can be found by choosing each sign to minimize the squared Hilbert–Schmidt norm of the current partial sum. The average of the two choices increases that square by exactly $`b^2`$. There is no random setting or hidden record during data collection.

Since $`TS_iT=(TST\pm D)/2`$, both overlaps $`\|S_i T\|`$ are at most $`\sqrt{3}/2`$. Report the two classes and the complement of $`S`$, against membership in $`T`$. The two cells meeting $`T`$ in these classes have total norm bounded by $`3w\rho/(1-\sqrt3/2)`$ by the common-cell inequality. Their sum dominates the noisy effects of $`S,T`$ added together minus the identity. On the original concentrated unit vector its expectation is at least $`\eta(2-1/d)-1`$. Thus compatibility requires $`\eta\le1/2+O(\rho)`$, as claimed.

The design uses known group data and offline linear algebra to select fixed reports. It charges only report alphabet sizes. No bound on the number of experimental shots follows. Whether the logarithmic overhead in the binary construction can be removed uniformly, and the optimal nonzero shift with a third label in prime dimensions, remain open here.
