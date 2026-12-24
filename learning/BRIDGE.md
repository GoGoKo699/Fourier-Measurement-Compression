# From joint measurements to three lights

[Overview](../README.md) · [Milestones](MILESTONES.md) · [Attribution](../references/RELATED_WORK.md)

Use Otfried Gühne, Erkka Haapasalo, Tristan Kraft, Juha-Pekka Pellonpää and Roope Uola, [*Colloquium: Incompatible measurements in quantum information science*](https://doi.org/10.1103/RevModPhys.95.011003), Reviews of Modern Physics 95, 011003 (2023). Section numbers below follow the [open version, v3](https://arxiv.org/abs/2112.06784v3). The review explains how to test compatibility. The extra question here is how many possible messages the experimenter must receive to keep the test equally sensitive to noise.

## A route through the review

| Review sections | Translate to the detector problem | Milestones |
|---|---|---|
| II.A–B | A measurement choice selects position or frequency. A positive effect gives the probability of a single reported event. A joint outcome specifies one report for each choice. | M01–M06 |
| III.B.1–2 and III.C | Feasibility means filling a positive array with given row and column sums. Visibility measures the weight of the ideal measurement. A dual witness rules out such an array. | M07–M10 |
| III.D and V.C.3 | Use the symmetry to design a report. Keep just one fixed report per setting. Testing a whole menu of binary questions with one parent changes the problem. | M11–M15 |
| Return to III.B.1 | Follow the witness down to every fine outcome pair. The Fourier recurrence and the argument for an arbitrary partition are developed in the [converse](../science/converse.md). | M16–M23 |
| Return to III.B.2 | Measure the increase in the largest compatible visibility. Use the [overlap estimates](../science/tolerance.md) to bound that increase. | M24–M30 |

## Work out the nine-pixel detector

Take the cyclic group of order nine. A position report of zero groups pixels 0, 3 and 6. Each contributes the same phase to the matrix element between Fourier modes 0 and 3. Their contributions add to $`3\eta/9`$. The other two reports have the same magnitude. If a parent exists, the sum of these magnitudes cannot exceed the overlap of the two frequency-report distributions.

At the [full threshold](../science/model.md#the-full-boundary) the visibility is $`5/8`$. The noise per fine outcome is $`1/24`$. Give 0 and 3 separate frequency lights. On input mode 0 the three lights have probabilities $`(16,1,7)/24`$. On mode 3 the probabilities are $`(1,16,7)/24`$. Taking square roots of matching products and summing gives

```math
\frac{2\sqrt{16\cdot1}+7}{24}=\frac{15}{24}=\frac58.
```

The coherence test just reaches equality. The known parent still works there, and the [visibility calculation](../science/model.md#keeping-the-right-phase) excludes every larger value. Treating the three lights as equally noisy would change the 7 in this calculation.

## Why do the chosen lights matter?

Replace frequency 3 by 1. On pixels 0, 3 and 6 the three phases now sum to zero. That loses one test. To exclude every possible test at the boundary, use the [annihilation condition](../science/converse.md#what-a-boundary-witness-must-kill) from M18.

The seven-element remainder contains frequencies 2 and 3. Their phase patterns are independent on each position bin, so its witness cells vanish. Additivity then forces both singleton columns to vanish too. Work through the [short proof](../science/converse.md#the-wrong-pair-in-dimension-nine) to see why the threshold must increase. The [nullity check](../verification/README.md#optional-check-of-the-witness-equations) tests the same prediction directly.

## From equality to an allowance

The witness argument detects any strict loss, however small. To decide whether a detector meets a given tolerance, compare the two rates in [approximate preservation](../science/tolerance.md). A shift of $`d^{-1/3}`$ eventually exceeds the three-by-two guarantee and falls below the unavoidable binary loss. This is a large-dimension statement. It gives no numerical cutoff for the nine-pixel example.
