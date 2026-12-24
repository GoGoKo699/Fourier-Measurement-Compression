# Checking the reporting threshold

[Main result](../README.md)

From the repository root, run the six tests in [check.py](check.py) with Python 3.10 or later. They use only the standard library.

```sh
python3 verification/check.py
```

The suite constructs the joint measurement from its individual rays and checks every entry of the identity sum and both marginals. It tests the grouped coherence inequality at the threshold and on either side by 0.001. The 11 groups include a cyclic group of order nine and the product of two cyclic groups of order three. Floating-point equality checks use an absolute tolerance of 1e-11.

For the lower bound, the script enumerates all 1,444 unlabelled partitions with fewer than the smallest prime factor in dimensions 3, 4, 5, 7 and 9, including both groups of order nine. It checks two implications separately using exact integer indices.

- Equalities from the Fourier recurrence and repeated frequency labels force the simultaneous shift of the two matrix indices at a fixed frequency label.
- Equalities from the position shift and repeated position labels connect every entry to a diagonal entry. A nonnegative diagonal then prevents negative real parts throughout.

A direct basis change checks that the shift property survives Fourier transformation on sample tables. A dimension-nine control allows three residue classes, at which point neither implication follows from its stated equalities alone.

## Optional check of the witness equations

With NumPy installed, run [nullity.py](nullity.py) from the repository root.

```sh
python3 verification/nullity.py
```

This calculation imposes the annihilation equations on additive Hermitian arrays directly. It fixes the last frequency potential to zero to eliminate the freedom to shift a common matrix between the two potentials. The script counts singular values below 1e-9 and requires all others to exceed 1e-5.

The two rows for dimension nine use the same position reports modulo three. Keeping Fourier labels 0 and 3 separate from the rest gives nullity one. Choosing 0 and 1 instead gives zero, consistent with the loss of coherence within each residue class. A nonzero nullity leaves positivity to be established separately. These finite tests supplement the general proof.

## Approximate reporting

Run [tolerance.py](tolerance.py) with NumPy to check the [threshold shift constructions](../science/tolerance.md).

```sh
OPENBLAS_NUM_THREADS=1 python3 verification/tolerance.py
```

The script compares Fourier submatrices with a direct FFT in prime dimensions 1009 and 4093 and for a subgroup in dimension 4096. It measures leakage, locates the first prefix crossing and checks both classes of the deterministic sign split. The untuned subgroup pair commutes, and assigning every sign the same value fails the required norm bound. Numerical checks allow an absolute error of 1e-10. The reported squared overlap and sign norm describe the chosen subsets, without optimizing over other partitions.
