"""Check approximate reporting using selected submatrices of cyclic Fourier bases."""

import math

import numpy as np


TOL = 1e-10


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def example(d, r):
    """Return positions, frequencies and a unit vector on the positions."""
    k = math.isqrt(d)
    if k*k == d:
        subgroup = np.arange(0, d, k)
        return subgroup, subgroup, np.ones(k) / math.sqrt(k)
    require(all(d % n for n in range(2, k+1)), "Expected a prime cyclic quotient")
    length = math.ceil(math.sqrt(d/r))
    uniform = np.ones(length) / length
    vector = np.array([1.0])
    for _ in range(r):
        vector = np.convolve(vector, uniform)
    band = math.isqrt(r*d)
    return np.arange(len(vector)), np.arange(-band, band+1), vector / np.linalg.norm(vector)


def first_crossing(gram, target, step):
    """Binary search over the nested prefixes, checking both sides of the crossing."""
    def top(n):
        return np.linalg.eigvalsh(gram[:n, :n])[-1] if n else 0.0

    lo, hi = 0, len(gram)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if top(mid) >= target:
            hi = mid
        else:
            lo = mid
    before, after = top(lo), top(hi)
    require(before < target <= after, "Missing crossing")
    require(after - before <= step + TOL, "Rank-one increment too large")
    return hi, after


def split(matrix, gram):
    # The cross term with each previous summand is its squared row overlap.
    weights = abs(gram)**2
    signs = np.ones(len(gram))
    for i in range(len(gram)):
        if weights[i, :i] @ signs[:i] > 0:
            signs[i] = -1
    difference = matrix.conj().T @ (signs[:, None] * matrix)
    require(np.linalg.norm(difference)**2 <= np.trace(weights) + TOL, "Greedy cost")
    norm = max(abs(np.linalg.eigvalsh(difference)))
    require(norm <= 0.5 + TOL, "Split misses the target")
    for sign in [-1, 1]:
        part = matrix[signs == sign]
        require(len(part) > 0, "Empty class")
        require(np.linalg.norm(part, ord=2)**2 <= 0.75 + TOL, "Class overlap")
    return norm


def check(d):
    r = (d-1).bit_length()
    rho = 3 * math.sqrt(r/d)
    s, t, v = example(d, r)
    b = len(t)/d
    require(max(len(s), len(t))/d <= rho, "Rank budget")
    matrix = np.exp(2j * np.pi * (np.outer(s, t) % d) / d) / math.sqrt(d)
    gram = matrix @ matrix.conj().T
    # Measure leakage directly, avoiding subtraction from an almost unit norm.
    state = np.zeros(d)
    state[s] = v
    coefficients = np.fft.fft(state, norm="ortho")
    require(np.linalg.norm(coefficients[t] - matrix.conj().T @ v) < TOL, "Fourier convention")
    coefficients[t] = 0
    loss = np.linalg.norm(coefficients)**2
    require(loss <= 1/d, "Excess leakage")
    top = np.linalg.eigvalsh(gram)[-1]
    require(top >= 1-loss-TOL, "Insufficient concentration")
    size, tuned = first_crossing(gram, 1-math.sqrt(rho), b)
    require(math.sqrt(rho)-rho-TOL <= 1-tuned <= math.sqrt(rho)+TOL, "Tuning interval")
    if math.isqrt(d)**2 == d:
        # The original subgroup pair commutes. Its compression is a projection.
        require(np.linalg.norm(gram @ gram - gram) < TOL, "Subgroup commutation")
        require(abs(top-1) < TOL and tuned < 1-TOL, "Trimming must break coincidence")
    # With all signs equal, the difference has norm equal to the original top value.
    require(top > 0.5 + TOL, "The unsplit control should fail the norm bound")
    norm = split(matrix, gram)
    print(f"{d:5d}  {len(s):4d}  {len(t):4d}  {loss:9.2e}  {size:4d}  {tuned:.6f}  {norm:.6f}")


if __name__ == "__main__":
    print("    d   |S|   |T|    leakage   |R|  tuned^2   sign norm")
    for dimension in [1009, 4093, 4096]:
        check(dimension)
