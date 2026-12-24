"""Finite checks for noisy Fourier measurements. Run with Python 3.10 or later."""

import cmath
import itertools
import math
import unittest


class Group:
    """Index a product of cyclic groups and its characters in the same order."""

    def __init__(self, *orders):
        self.orders = orders
        self.d = math.prod(orders)
        self.labels = range(self.d)
        self.p = next(n for n in range(2, self.d + 1) if self.d % n == 0)
        elements = list(itertools.product(*(range(n) for n in orders)))
        index = {x: i for i, x in enumerate(elements)}
        self.add = []
        self.sub = []
        self.chi = []
        for x in elements:
            for table, sign in [(self.add, 1), (self.sub, -1)]:
                table.append([index[tuple((a + sign*b) % n for a, b, n in zip(x, y, orders))]
                              for y in elements])
            self.chi.append([cmath.exp(2j * math.pi * sum(a*b/n for a, b, n in zip(x, y, orders)))
                             for y in elements])
        j = next(i for i, n in enumerate(orders) if n % self.p == 0)
        self.phase = [x[j] % self.p for x in elements]
        self.special = index[tuple(n // self.p if i == j else 0 for i, n in enumerate(orders))]


def partitions(size, limit):
    """Unlabelled partitions via restricted growth strings."""
    def extend(prefix, used):
        if len(prefix) == size:
            yield prefix
            return
        for a in range(min(used + 1, limit)):
            yield from extend(prefix + (a,), max(used, a + 1))
    yield from extend((0,), 1)


def witness(group, eta, special):
    """Compute the off-diagonal sum and the classical overlap from grouped effects."""
    r = (1 - eta) / group.d
    coherence = 0
    for b in range(group.p):
        entries = [eta * (v == b) + r * group.phase.count(b) for v in group.phase]
        coherence += abs(sum(entries[x] * group.chi[x][special]
                             for x in group.labels)) / group.d
    bins = [{0}, {special}, set(group.labels) - {0, special}]
    def probability(block, y):
        return eta * (y in block) + r * len(block)
    overlap = sum(math.sqrt(probability(b, 0) * probability(b, special)) for b in bins)
    return coherence, overlap


class Classes:
    """Union-find for exact equality constraints on entries of an array."""

    def __init__(self, size):
        self.parent = list(range(size))

    def find(self, i):
        while self.parent[i] != i:
            self.parent[i] = self.parent[self.parent[i]]
            i = self.parent[i]
        return i

    def join(self, i, j):
        self.parent[self.find(i)] = self.find(j)


def implications(g, report):
    """Test two separate implications under the same candidate partition."""
    d = g.d
    representatives = [report.index(a) for a in report]
    f, c = Classes(d**3), Classes(d**2)
    shifts = []
    for m, n in itertools.product(g.labels, repeat=2):
        h = g.sub[m][n]
        u, v = g.add[m][h], g.add[n][h]
        # In C the second index is the reported position.
        c.join(m*d+n, m*d+representatives[n])
        c.join(m*d+n, u*d+v)
        for y in g.labels:
            # In F the first index is the reported frequency.
            idx = (y*d+m)*d+n
            f.join(idx, (representatives[y]*d+m)*d+n)
            f.join(idx, (m*d+g.add[y][h])*d+y)
            shifts.append((idx, (y*d+u)*d+v))
    recurrence = all(f.find(i) == f.find(j) for i, j in shifts)
    diagonal = {c.find(i*d+i) for i in g.labels}
    sign = all(c.find(i) in diagonal for i in range(d*d))
    return recurrence, sign


class FourierTests(unittest.TestCase):
    examples = [(2,), (3,), (4,), (2, 2), (5,), (3, 2), (7,), (2, 2, 2),
                (9,), (3, 3), (5, 3)]
    tol = 1e-11

    def test_parent(self):
        for orders in self.examples:
            with self.subTest(group=orders):
                g = Group(*orders)
                d, r = g.d, g.labels
                s = math.sqrt(d)
                eta = (s+2) / (2*s+2)
                dark = (1-eta) / d
                f = [[g.chi[m][y] / s for m in r] for y in r]
                rays = [[[(m == x) + g.chi[x][y].conjugate() * f[y][m]
                          for m in r] for y in r] for x in r]
                for m, n in itertools.product(r, repeat=2):
                    rows, cols = [0j]*d, [0j]*d
                    for x, y in itertools.product(r, repeat=2):
                        v = rays[x][y]
                        entry = v[m] * v[n].conjugate() / (2*d*(1+1/s))
                        rows[x] += entry
                        cols[y] += entry
                    self.assertLess(abs(sum(rows) - (m == n)), self.tol)
                    for i in r:
                        a = eta * (i == m == n) + dark * (m == n)
                        b = eta * f[i][m] * f[i][n].conjugate() + dark * (m == n)
                        self.assertLess(abs(rows[i] - a), self.tol)
                        self.assertLess(abs(cols[i] - b), self.tol)

    def test_threshold(self):
        for orders in self.examples:
            with self.subTest(group=orders):
                g = Group(*orders)
                eta = 0.5 + 0.5 / (math.sqrt(g.d) + 1)
                a, b = witness(g, eta, g.special)
                self.assertLess(abs(a - eta), self.tol)
                self.assertLess(abs(a - b), self.tol)
                for delta in [-0.001, 0.001]:
                    a, b = witness(g, eta + delta, g.special)
                    self.assertGreater((a - b) * delta, self.tol)
                if g.d > 2:
                    binary_noise = 1 / (2 + math.sqrt(8*(g.d-1))/g.d)
                    self.assertLess(binary_noise, 1 - eta)

    def test_phase_choice(self):
        g = Group(9)
        eta = 5 / 8
        correct, overlap = witness(g, eta, 3)
        wrong, _ = witness(g, eta, 1)
        self.assertLess(abs(correct - overlap), self.tol)
        self.assertLess(wrong, self.tol)

    def test_recurrence_and_sign(self):
        for orders in [(3,), (4,), (5,), (7,), (9,), (3, 3)]:
            g = Group(*orders)
            for report in partitions(g.d, g.p - 1):
                self.assertEqual(implications(g, report), (True, True), (orders, report))

    def test_basis_change(self):
        # Build one entry table with a different integer on each shift orbit.
        for orders in [(5,), (9,), (3, 3), (3, 2)]:
            g = Group(*orders)
            pairs = list(itertools.product(g.labels, repeat=2))
            table = {}
            for m, n in pairs:
                h = g.sub[m][n]
                value = 1 + len(table)
                while (m, n) not in table:
                    table[m, n] = value
                    m, n = g.add[m][h], g.add[n][h]
            # Direct change of basis without using the reindexing proof.
            position = {}
            for a, b in pairs:
                position[a, b] = sum(g.chi[a][m] * g.chi[b][n].conjugate()
                                     * table[m, n] for m, n in pairs) / g.d
            for a, b in pairs:
                h = g.sub[a][b]
                shifted = position[g.add[a][h], g.add[b][h]]
                self.assertLess(abs(position[a, b] - shifted), self.tol)

    def test_strict_alphabet_limit(self):
        # A negative off-diagonal mask is possible at p labels.
        g = Group(9)
        self.assertEqual(implications(g, g.phase), (False, False))


if __name__ == "__main__":
    unittest.main(verbosity=2)
