"""Numbers of A2 12.2: kinds of sheets, the label of a sheet, and the rack for four edges."""
from itertools import combinations, permutations, product
from math import comb

U, V = (1, 2, 0), (0, 1, 3)
FIVE = [((2, 1), (1, 3)), ((1, 0), (0, 1)), ((3, 0), (1, 2)), ((0, 2), (1, 1)), ((1, 2), (2, 4))]
GAUGES = [(1, 0, 0), (2, 0, 1), (0, -1, 1)]


def add(*many):
    return tuple(sum(c) for c in zip(*many, strict=True))


def label(*edges):
    """The coordinates of the wedge of k edges: one minor for each choice of k coordinates, in the order of the list."""
    k, n = len(edges), len(edges[0])
    out = []
    for cols in combinations(range(n), k):
        total = 0
        for p in permutations(range(k)):
            term = (-1) ** sum(p[i] > p[j] for i in range(k) for j in range(i + 1, k))
            for i, j in enumerate(p):
                term *= edges[i][cols[j]]
            total += term
        out.append(total)
    return tuple(out)


def by_hand(u, v):
    """The second way: multiply the two sums out, drop equal edges, and turn the pairs that stand the wrong way round."""
    n = len(u)
    out = {c: 0 for c in combinations(range(n), 2)}
    for i, j in product(range(n), repeat=2):
        if i != j:
            out[min(i, j), max(i, j)] += u[i] * v[j] * (1 if i < j else -1)
    return tuple(out.values())


def read(gauge, lab):
    return sum(a * b for a, b in zip(gauge, lab, strict=True))


def kinds(n, k):
    return len(list(combinations(range(n), k)))


def faces(n, k=2):
    """Faces of dimension k of a box with n edges at a corner, counted one by one: each other edge is at its start or at its end."""
    return sum(1 for c in combinations(range(n), k) for _ in product((0, 1), repeat=n - k))


if __name__ == '__main__':
    assert [''.join(str(i + 1) for i in c) for c in combinations(range(4), 2)] == ['12', '13', '14', '23', '24', '34']
    assert 4 * 3 == len(list(permutations(range(4), 2))) == 12 and kinds(4, 2) == 6 and kinds(3, 2) == 3
    assert faces(3) == 6 == 3 * 2 and faces(4) == 24 == 6 * 4
    # the label 1, 3, 6
    assert label(U, V) == (1, 3, 6) == by_hand(U, V)
    assert label(V, U) == (-1, -3, -6)
    # each alternating rule reads the label
    assert [read(g, label(U, V)) for g in GAUGES] == [1, 8, 3]
    small = list(product((-1, 0, 2), repeat=3))
    for g in GAUGES:
        def f(a, b, g=g):
            place = {(0, 1): 0, (0, 2): 1, (1, 2): 2}
            return sum(a[i] * b[j] * g[place[min(i, j), max(i, j)]] * (1 if i < j else -1) for i in range(3) for j in range(3) if i != j)
        assert all(f(a, b) == read(g, label(a, b)) and f(a, a) == 0 for a in small for b in small)
    # the kinds are independent: the minor of one pair is 1 on this pair and 0 on the others
    e = [tuple(int(i == j) for j in range(4)) for i in range(4)]
    assert [label(e[i], e[j]) for i, j in combinations(range(4), 2)] == [tuple(int(a == b) for b in range(6)) for a in range(6)]
    # five sheets in the plane, one kind
    assert [label(*s) for s in FIVE] == [(5,), (1,), (6,), (-2,), (0,)]
    # the rack
    assert [[kinds(n, k) for k in range(n + 1)] for n in range(1, 5)] == [[1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
    assert all(kinds(n, k) == comb(n, k) for n in range(9) for k in range(n + 2)) and all(sum(comb(n, k) for k in range(n + 1)) == 2 ** n for n in range(9))
    assert comb(8, 2) == 28 and comb(8, 3) == 56 and comb(8, 4) == 70 and 2 ** 8 == 256 and 4 * 3 * 2 // 6 == 4
    assert kinds(4, 5) == 0
    print('A2 12.2: ok')
