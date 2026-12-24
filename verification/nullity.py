"""Optional NumPy check of additive Hermitian witnesses for cyclic Fourier bases."""

import numpy as np


def hermitian_basis(d):
    """Frobenius-orthonormal real basis of all d by d Hermitian matrices."""
    units = np.eye(d)
    basis = [np.diag(e) for e in units]
    for i in range(d):
        for j in range(i):
            z = np.outer(units[i], units[j])
            basis.extend([(z + z.T) / np.sqrt(2), 1j * (z - z.T) / np.sqrt(2)])
    return np.array(basis)


def singular_values(position, frequency):
    """Build the annihilation equations directly, with the last potential fixed."""
    d = len(position)
    k, ell = max(position) + 1, max(frequency) + 1
    labels = np.arange(d)
    phase = np.exp(2j * np.pi * np.outer(labels, labels) / d)
    fourier = phase / np.sqrt(d)
    units = np.eye(d)
    basis = hermitian_basis(d)
    # One real coefficient per basis element of each independent potential.
    matrix = np.zeros((d, d, d, k + ell - 1, d*d), dtype=complex)
    for x, i in enumerate(position):
        for y, j in enumerate(frequency):
            ray = units[x] + np.conj(phase[x, y]) * fourier[:, y]
            columns = (basis @ ray).T
            matrix[x, y, :, i, :] = columns
            if j != ell - 1:
                matrix[x, y, :, k+j, :] = columns
    equations = matrix.reshape(d**3, -1)
    real_system = np.vstack([equations.real, equations.imag])
    return np.linalg.svd(real_system, compute_uv=False)


def check(position, frequency, expected):
    values = singular_values(position, frequency)
    tol = 1e-9
    nullity = np.count_nonzero(values < tol)
    gap = min(values[values >= tol])
    print(f"{len(position):2d}  {max(position)+1}  {max(frequency)+1}  "
          f"{nullity:3d}    {gap:.6f}")
    if nullity != expected or gap < 1e-5:
        raise ArithmeticError("Unexpected nullity or poorly separated singular values")


if __name__ == "__main__":
    print(" d  k  l  null   smallest positive singular value")
    for d, one_merge in [(3, 1), (5, 6), (7, 15)]:
        merged = [0] + list(range(d-1))
        check(merged, merged, 0)
        check(merged, list(range(d)), one_merge)
    for d, p in [(4, 2), (9, 3), (10, 2)]:
        groups = [x % p for x in range(d)]
        distinguished = [0 if y == 0 else 1 if y == d//p else 2 for y in range(d)]
        check(groups, distinguished, 1)
        if d == 9:
            check(groups, [0, 1] + [2]*7, 0)
