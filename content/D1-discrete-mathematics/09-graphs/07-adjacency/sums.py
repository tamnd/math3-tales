"""The numbers of D1 9.7: a table and cards for one map, a thousand islands, and what the powers of the table count."""
from itertools import combinations, permutations, product

ISLES = 'abcde'
LINES = ['ab', 'ac', 'bc', 'cd', 'de']
ORDER = 'edcba'
PRISM = ['12', '23', '13', '45', '56', '46', '14', '25', '36']
WELLS = [x + y for x in '135' for y in '246']


def table(dots, lines):
    have = {frozenset(e) for e in lines}
    return [[int(frozenset((u, v)) in have) for v in dots] for u in dots]


def times(a, b):
    return [[sum(x * y for x, y in zip(r, c, strict=True)) for c in zip(*b, strict=True)] for r in a]


def triangles(dots, lines):
    have = {frozenset(e) for e in lines}
    return sum(all(frozenset(p) in have for p in combinations(t, 2)) for t in combinations(dots, 3))


CARDS = {v: [u for u in ISLES if v + u in LINES or u + v in LINES] for v in ISLES}
A = table(ISLES, LINES)
SQUARE = times(A, A)
CUBE = times(SQUARE, A)

if __name__ == '__main__':
    assert A == [[0, 1, 1, 0, 0], [1, 0, 1, 0, 0], [1, 1, 0, 1, 0], [0, 0, 1, 0, 1], [0, 0, 0, 1, 0]]
    assert A == [list(c) for c in zip(*A, strict=True)] and all(A[i][i] == 0 for i in range(5))
    assert [sum(r) for r in A] == [len(CARDS[v]) for v in ISLES] == [2, 2, 3, 2, 1] and sum(map(sum, A)) == 10
    # a thousand islands with three thousand bridges
    assert 1000 ** 2 == 1_000_000 and 2 * 3000 == 6000 and 6000 / 1000 == 6 and 1_000_000 - 6000 == 994_000
    assert 1000 * 999 // 2 == 499_500 and 499_500 - 3000 == 496_500 and 2 * 496_500 == 993_000
    # the square counts the ways over two bridges, the cube the ways over three
    assert SQUARE == [[2, 1, 1, 1, 0], [1, 2, 1, 1, 0], [1, 1, 3, 0, 1], [1, 1, 0, 2, 0], [0, 0, 1, 0, 1]]
    for i, j in product(range(5), repeat=2):
        assert SQUARE[i][j] == len([w for w in ISLES if w in CARDS[ISLES[i]] and w in CARDS[ISLES[j]]])
        assert CUBE[i][j] == sum(ISLES[i] in CARDS[u] and v in CARDS[u] and ISLES[j] in CARDS[v] for u in ISLES for v in ISLES)
    assert [CUBE[i][i] for i in range(5)] == [2, 2, 2, 0, 0] and triangles(ISLES, LINES) == 1
    # six times the number of triangles, for all graphs with four dots and for the two plates of 9.6
    pairs = [x + y for x, y in combinations('1234', 2)]
    for k in range(7):
        for g in combinations(pairs, k):
            m = table('1234', g)
            c = times(times(m, m), m)
            assert sum(c[i][i] for i in range(4)) == 6 * triangles('1234', g)
    for g, want in ((PRISM, 12), (WELLS, 0)):
        m = table('123456', g)
        c = times(times(m, m), m)
        assert sum(c[i][i] for i in range(6)) == want == 6 * triangles('123456', g)
    # another order of the names gives another table of the same map
    assert table(ORDER, LINES) != A and len({str(table(p, LINES)) for p in permutations(ISLES)}) == 60
    print('ok')
