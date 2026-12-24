# Learning the Fourier compression result

[Overview](../README.md) · [Review bridge](BRIDGE.md)

Start with the detector in [dimension nine](../README.md#a-detector-with-three-lights). Can you explain why two particular Fourier lights matter, why two lights on each detector would fail, and how that answer could change if a small error were allowed?

Ten milestones build the background. They take the reader from probabilities to the known joint measurement that sets the benchmark. Twenty follow the research argument. Thirteen cover exact preservation because finding a working report and excluding every cheaper one require different proofs. Seven cover tolerance because the proof of exactness gives no estimate of the size of the loss.

The review cited below is [Gühne, Haapasalo, Kraft, Pellonpää and Uola, Reviews of Modern Physics 95, 011003 (2023)](https://doi.org/10.1103/RevModPhys.95.011003). Its sections supply background. The linked research sections give the arguments for this reporting problem. Use the question in each heading as a self-test before following the link.

## Background and preliminaries

### M01 How does an operator become a probability?

Explain why a positive operator gives a nonnegative expectation in every state and why summing the effects to the identity normalizes the probabilities. Check this on one basis state.

**Starting point** — Basic matrix algebra and probability suffice. This gives a way to compare two detectors on every input by comparing their effects.

**Read** [What is fixed](../science/model.md#what-is-fixed) and review II.A.

### M02 What is a sharp measurement?

Build the rank-one projectors of an orthonormal basis. Show that a sum over a subset projects onto the span of those basis vectors and that its trace counts the selected labels.

**Builds on M01** — The size of this subspace will determine how much noise a reported event receives.

**Read** [What is fixed](../science/model.md#what-is-fixed) and review II.A.

### M03 What distinguishes a Fourier pair from two arbitrary bases?

Use character orthogonality to check the Fourier basis. Show that measuring a position state in this basis gives a uniform distribution. Identify the phase information that disappears on taking squared magnitudes.

**Builds on M02** — Uniform overlaps control noise estimates. The phase pattern will determine which labels can share a bin.

**Read** [What is fixed](../science/model.md#what-is-fixed) and review III.D for symmetry in higher dimensions.

### M04 Where does noise enter the experiment?

Compute the reported probabilities when a detector with nine fine outcomes groups them into bins of sizes one, one and seven. At zero visibility the large bin should receive seven ninths of the trials.

**Builds on M01–M03** — Noise enters before reporting. The unequal noise fractions matter in both the exact witness and the estimates for binary reports.

**Read** [What is fixed](../science/model.md#what-is-fixed) and review III.B.2 for the role of a noise model.

### M05 What information reaches the observer?

Describe a deterministic partition and a stochastic report as tables of conditional probabilities. Explain why a separate record of the chosen table, a discarded trial or a new choice of question would change the experiment.

**Builds on M04** — Fixing one channel per setting makes the larger output count a meaningful cost.

**Read** [What is fixed](../science/model.md#what-is-fixed), [Result and scope](../science/model.md#result-and-scope) and review V.C.3.

### M06 When can two records come from one measurement?

Draw a small array of positive effects and recover its two measurements by summing rows and columns. Explain why the same array must work for every input state.

**Builds on M01 and M05** — This joint measurement, called a parent, certifies compatibility. Grouping its cells produces a parent for grouped outcomes.

**Read** [What is fixed](../science/model.md#what-is-fixed) and review II.B and III.C.

### M07 Why is there a single critical visibility?

Mix a parent with the noise-only parent. Explain why this fills the interval below a compatible visibility, why the endpoint is attained, and why processing the reports can only move it upward.

**Builds on M04–M06** — Exact preservation now requires ruling out every increase in the endpoint, however small.

**Read** [What is fixed](../science/model.md#what-is-fixed) and review III.B.2.

### M08 How can one prove a parent impossible?

View the unknown cells as positive matrices constrained by linear equations. Check how a Hermitian weight for each row and column gives a linear test by adding the two weights at each cell.

**Builds on M06–M07** — This is the dual viewpoint of semidefinite programming. It lets the converse consider all linear tests, including ones unrelated to the construction.

**Read** [What a boundary witness must kill](../science/converse.md#what-a-boundary-witness-must-kill), opening paragraphs, and review III.B.1–2.

### M09 How much coherence can a positive cell carry?

Restrict a positive matrix to two orthogonal modes. Use its determinant to bound the magnitude of the off-diagonal entry by the geometric mean of the diagonal entries. Check what happens when a diagonal entry vanishes.

**Builds on M01 and M06** — This local constraint will turn two selected Fourier modes into a test of the entire parent.

**Read** [Keeping the right phase](../science/model.md#keeping-the-right-phase), the coherence bound.

### M10 Which parent sets the benchmark?

Form the phase-aligned sum of one position vector and one Fourier vector. Expand its outer product and sum over the Fourier label. Recover the stated visibility from the resulting marginal and check the other marginal.

**Builds on M03, M06 and M07** — The known parent proves compatibility at the benchmark. Its individual vectors later constrain every test that is tight there.

**Read** [The full boundary](../science/model.md#the-full-boundary) and review III.C–D.

## The research argument · exact preservation

### M11 What must survive compression?

Group the benchmark parent into arbitrary pairs of bins. Explain which direction of the threshold comparison this proves. State the remaining task in terms of detecting incompatibility above the benchmark.

**Builds on M05, M07 and M10** — This separates the easy guarantee shared by all reports from the property that makes a particular report optimal.

**Read** [The full boundary](../science/model.md#the-full-boundary) and [Result and scope](../science/model.md#result-and-scope).

### M12 How few phases can a nontrivial character have?

Call the smallest prime divisor of the group size p. Use Cauchy’s theorem in the dual group to find a character of order p. Explain why its values give exactly p bins, even for a noncyclic group.

**Builds on M03 and M11** — The first reporting rule groups positions with equal relative phase. The second isolates the trivial character and the chosen character.

**Read** [Keeping the right phase](../science/model.md#keeping-the-right-phase).

### M13 Why reserve two individual Fourier lights?

Apply the triangle inequality to each parent row and the two-mode bound to each cell. Use Cauchy–Schwarz down each column. Identify the resulting sum of geometric means as the overlap of two reported distributions.

**Builds on M06, M09 and M12** — The two individual lights keep the high-probability events separate. All other outcomes contribute identical noise to the two distributions.

**Read** [Keeping the right phase](../science/model.md#keeping-the-right-phase), the parent inequality.

### M14 Does the test reach the full threshold?

Show that equal phases add without cancellation inside each position bin. Substitute the two distributions into the overlap bound and solve for visibility, checking visibility one separately. In dimension nine compare modes 0 and 3 with modes 0 and 1.

**Builds on M10–M13** — The first choice detects every increase above the benchmark. Cancellation for the second choice illustrates why losing one test leaves the converse open.

**Read** [Keeping the right phase](../science/model.md#keeping-the-right-phase), final paragraphs.

### M15 Could random reporting improve the cost?

Sample a deterministic table for each setting and average the resulting parents. Explain why finitely many deterministic pairs with strictly positive threshold shifts have a common positive lower bound on those shifts.

**Builds on M05–M07 and M11** — A lower bound proved for every pair of partitions now covers stochastic reports with the same alphabet limits.

**Read** [Random reports](../science/converse.md#random-reports).

### M16 Why do two binary reports fail above dimension two?

Express each binary noise fraction as a mixture of its two extreme allowed values. Complement the high-end outcome, apply the common-bias compatibility bound and compare its noise requirement with the full threshold.

**Builds on M04, M07 and M15** — Mixing four parents gives a strict loss. This supplies the lower bound of three even when the smallest prime factor is two.

**Read** [Two binary detectors](../science/converse.md#two-binary-detectors).

### M17 Why must a successful partition admit a tight witness?

Explain why bounded total trace controls all cells of a positive array. Separate incompatible marginals just above the boundary, normalize the mean trace of the cell weights and take a bounded subsequence.

**Builds on M08, M11 and M15** — The limiting test vanishes at the boundary. Lifting its weights back to fine labels makes them constant on bins, with no assumed symmetry of the partition.

**Read** [What a boundary witness must kill](../science/converse.md#what-a-boundary-witness-must-kill), through the limiting functional, and review III.B.1.

### M18 What does equality force in every fine cell?

Evaluate the limiting test on the benchmark parent. Show why each nonnegative summand vanishes separately and why a zero expectation of a positive matrix puts the vector in its kernel.

**Builds on M09, M10 and M17** — A single equality for the reported measurements becomes a vector equation for every pair of fine labels.

**Read** [What a boundary witness must kill](../science/converse.md#what-a-boundary-witness-must-kill), the kernel equation.

### M19 Where does the negative expectation come from?

Average the kernel equations in each basis, inserting the character phase for the position sum. Solve the two coupled equations for the column operators. Track how the normalization fixes the sign of their combined trace.

**Builds on M03 and M18** — The auxiliary matrices have nonnegative position diagonals, yet at least one has a negative expectation in its corresponding Fourier mode. This tension drives the converse.

**Read** [What a boundary witness must kill](../science/converse.md#what-a-boundary-witness-must-kill), ending at identity (1) and its consequences.

### M20 How does a repeated frequency report force a translation?

Match character coefficients using Hermiticity. Apply the index replacement twice and track all three indices. If the Fourier detector has fewer than p outputs, find a repeated report among the first p points visited by taking a fixed nonzero step.

**Builds on M12 and M19** — The gap between repeats is coprime to the step’s order. Iterating therefore shifts both matrix indices by one step while keeping the frequency label fixed.

**Read** [The frequency labels force a shift symmetry](../science/converse.md#the-frequency-labels-force-a-shift-symmetry), through identity (2).

### M21 How does the frequency symmetry constrain position columns?

Expand a position entry in the Fourier basis and reindex the sum by the difference of its frequency indices. Remove the phases of the mode with negative expectation. Check the diagonal, total sum and number of distinct columns.

**Builds on M19–M20** — The resulting matrix has a negative total and a nonnegative diagonal. Its columns depend only on the reported position, so counting them bounds the alphabet.

**Read** [The shift transfer](../science/converse.md#the-frequency-labels-force-a-shift-symmetry), final paragraph, and [The position labels forbid a negative entry](../science/converse.md#the-position-labels-forbid-a-negative-entry).

### M22 Why must there be at least p distinct columns?

Choose a negative real part whose position difference has the smallest possible order. Restrict to the resulting cyclic coset. Explain why nongenerating differences carry no negative marks and generating differences have constant marks along each cyclic diagonal.

**Builds on M12 and M21** — The columns of the marked matrix rotate a nonconstant word. Its least period divides the coset size and exceeds one, forcing at least p columns in the original matrix.

**Read** [The position labels forbid a negative entry](../science/converse.md#the-position-labels-forbid-a-negative-entry).

### M23 What exactly has been minimized?

Combine the phase construction, the binary exclusion and the column count. Recover cost two in dimension two and the larger of three and p otherwise. Explain the different outcomes for dimensions 25, 256 and 257.

**Builds on M14–M16 and M22** — This closes the exact problem for both deterministic and randomized reports. The result controls the larger alphabet and leaves the total number of labels and the cost of the apparatus separate.

**Read** [Result and scope](../science/model.md#result-and-scope) and [the end of the converse](../science/converse.md#the-position-labels-forbid-a-negative-entry).

## The research argument · allowing a tolerance

### M24 How should a missed threshold be measured?

Define the error as the reported critical visibility minus the full one, minimized over allowed reports. Explain the difference between a strictly positive shift at every finite dimension and a shift bounded away from zero as dimension grows.

**Builds on M07, M15 and M23** — The exact theorem leaves room for binary detectors to meet any fixed positive allowance eventually.

**Read** [Allowing a shift in the noise threshold](../science/tolerance.md#allowing-a-shift-in-the-noise-threshold), opening theorem.

### M25 How large a loss is unavoidable for binary reports?

Split a pair of projections into commuting pieces and invariant planes. For tiny bins use the trace bound to set the common cell to zero. For larger bins explain how the two plane inequalities allow a common cell and why interpolation restores the desired noise fraction.

**Builds on M02, M04, M06 and M24** — Constructing parents above the benchmark for every binary pair gives a lower bound on error of order the inverse fourth root of dimension.

**Read** [A lower bound on every binary report](../science/tolerance.md#a-lower-bound-on-every-binary-report).

### M26 How can two almost coincident subspaces limit compatibility?

Bound the joint cell of two selected events using the noise on the complements of the projections. Compare this with the lower bound from the remaining cells. Identify the denominator that vanishes at perfect overlap.

**Builds on M06 and M25** — Small rank fractions keep the noise low. Choosing a large overlap strictly below one makes the resulting inequality useful for an upper bound on error.

**Read** [What an overlap forces](../science/tolerance.md#what-an-overlap-forces).

### M27 Can small subspaces capture nearly the same vector in any group?

Follow a subgroup chain across the square root of the dimension. If a nearby subgroup is available, use its indicator and annihilator. For a large jump, explain how repeated convolution on a prime quotient confines position support while suppressing Fourier tails.

**Builds on M03, M12 and M26** — Tracking the lifted supports and lost norm gives a concentrated vector even in prime dimension, where intermediate subgroups are unavailable.

**Read** [Finding two small, nearly coincident subspaces](../science/tolerance.md#finding-two-small-nearly-coincident-subspaces).

### M28 When should a binary detector stop adding positions?

Add one position at a time and bound how far the largest compressed eigenvalue can jump using the trace of the update. Explain why stopping at the first crossing controls the distance from perfect overlap on both sides.

**Builds on M26–M27** — This gives an explicit binary pair with vanishing error. A subgroup near the square root of dimension removes the logarithmic overhead in this construction.

**Read** [One bit on both settings](../science/tolerance.md#one-bit-on-both-settings).

### M29 What can a third label do that trimming cannot?

Split the original position set using signs. Bound the mean squared size of the compressed difference and recover a fixed split by choosing signs successively. Explain how each part can have moderate overlap while their union still captures the concentrated vector.

**Builds on M26–M28** — Two separate cell bounds now apply to a union with high concentration. This improves the error estimate while keeping the reporting rule fixed during data collection.

**Read** [A third label separates the rates](../science/tolerance.md#a-third-label-separates-the-rates).

### M30 Which detector would you choose for a given tolerance?

Compare three demands along increasing prime dimensions. Exact equality requires full reporting on one side. With an allowance of the inverse cube root of dimension, the minimum cost eventually equals three. For any fixed positive allowance, binary reports eventually suffice.

**Builds on M23–M25 and M28–M29** — Justify the middle case by comparing both proven bounds with the allowance. Explain why the logarithmic gap for binary reports and the optimal shift with a third label in prime dimensions remain open.

**Read** [The tolerance theorem](../science/tolerance.md#allowing-a-shift-in-the-noise-threshold) and [the remaining questions](../science/tolerance.md#a-third-label-separates-the-rates).
