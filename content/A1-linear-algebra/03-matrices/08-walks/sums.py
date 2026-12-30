"""The numbers of A1 3.8: the map of Thomas, the tables with two to five roads, the last stop, triangles, distances and the one-way slide."""
from itertools import product as choices

ROADS = ('AB', 'AC', 'BC', 'BD', 'CD')
SLIDE = 'DA'  # the slide from the castle down to the square


def table(names, roads, oneway=()):
    """The adjacency matrix: 1 where a road goes from the row to the column."""
    links = {*roads, *(r[::-1] for r in roads), *oneway}
    return tuple(tuple(int(i + j in links) for j in names) for i in names)


def product(a, b):
    return tuple(tuple(sum(x * y for x, y in zip(row, col, strict=True)) for col in zip(*b, strict=True)) for row in a)


def power(m, k):
    p = m
    for _ in range(k - 1):
        p = product(p, m)
    return p


def walks(m, k, start, end, names='ABCD'):
    """All walks with k roads, written one after the other and not found with a product."""
    at = {c: i for i, c in enumerate(names)}
    lists = (start + ''.join(middle) + end for middle in choices(names, repeat=k - 1))
    return [w for w in lists if all(m[at[p]][at[q]] for p, q in zip(w, w[1:], strict=False))]


M = table('ABCD', ROADS)
M2, M3, M4, M5 = (power(M, k) for k in (2, 3, 4, 5))
WITH_SLIDE = table('ABCD', ROADS, (SLIDE,))
PAIR = table('XY', ('XY',))

if __name__ == '__main__':
    assert M == ((0, 1, 1, 0), (1, 0, 1, 1), (1, 1, 0, 1), (0, 1, 1, 0))
    assert M2 == ((2, 1, 1, 2), (1, 3, 2, 1), (1, 2, 3, 1), (2, 1, 1, 2))
    assert M3 == ((2, 5, 5, 2), (5, 4, 5, 5), (5, 5, 4, 5), (2, 5, 5, 2))
    assert [m[0] for m in (M, M2, M3, M4, M5)] == [(0, 1, 1, 0), (2, 1, 1, 2), (2, 5, 5, 2), (10, 9, 9, 10), (18, 29, 29, 18)]
    # each number in each table is the number of walks
    for k in range(1, 6):
        for i, a in enumerate('ABCD'):
            for j, b in enumerate('ABCD'):
                assert power(M, k)[i][j] == len(walks(M, k, a, b))
    assert power(M, 10)[0][3] == 2330
    # the week of Thomas
    assert walks(M, 2, 'A', 'D') == ['ABD', 'ACD'] and walks(M, 3, 'A', 'D') == ['ABCD', 'ACBD']
    ten = walks(M, 4, 'A', 'D')
    assert ten == ['ABABD', 'ABACD', 'ABCBD', 'ABDBD', 'ABDCD', 'ACABD', 'ACACD', 'ACBCD', 'ACDBD', 'ACDCD']
    assert all(len(set(w)) < 5 for w in ten) and sum(w[2] == 'D' for w in ten) == 4
    assert sum(w[3] == 'B' for w in ten) == sum(w[3] == 'C' for w in ten) == 5
    assert 2 + 2 + 10 + 18 == 32 and [w for k in range(2, 5) for w in walks(M, k, 'A', 'D') if len(set(w)) == len(w)] == ['ABD', 'ACD', 'ABCD', 'ACBD']
    # the diagonals: the number of roads of a place, and the triangles
    assert [M2[i][i] for i in range(4)] == [sum(r) for r in M] == [2, 3, 3, 2]
    assert walks(M, 3, 'A', 'A') == ['ABCA', 'ACBA'] and [M3[i][i] for i in range(4)] == [2, 4, 4, 2]
    assert sum(M3[i][i] for i in range(4)) == 12 and 12 / 6 == 2
    # the hamlet with one road
    assert [power(PAIR, k)[0][1] for k in range(1, 7)] == [1, 0, 1, 0, 1, 0]
    # the slide
    assert WITH_SLIDE == ((0, 1, 1, 0), (1, 0, 1, 1), (1, 1, 0, 1), (1, 1, 1, 0))
    assert WITH_SLIDE[3][0] == 1 and WITH_SLIDE[0][3] == 0
    # the questions: the road through the bridge is closed, and a square of four places
    closed = table('ABCD', ('AB', 'BC', 'BD', 'CD'))
    assert closed == ((0, 1, 0, 0), (1, 0, 1, 1), (0, 1, 0, 1), (0, 1, 1, 0))
    assert [power(closed, k)[0][3] for k in (2, 3)] == [1, 1] and walks(closed, 3, 'A', 'D') == ['ABCD']
    assert M5[0][3] == M4[0][1] + M4[0][2] == 18
