"""Every number of A1 3.8 that a reader can check. A is the square, B the wood, C the mill, D the castle."""
from itertools import product

ROADS = ('AB', 'AC', 'BC', 'BD', 'CD')
KM = {'AB': 3, 'AC': 4, 'BC': 2, 'BD': 4, 'CD': 3}


def table(names, roads, oneway=()):
    """The adjacency matrix: a one where a road goes from the row to the column."""
    both = {*roads, *(r[::-1] for r in roads if r not in oneway)}
    return [[int(i+j in both) for j in names] for i in names]


def mul(a, b):
    return [[sum(x*y for x, y in zip(r, c, strict=True)) for c in zip(*b, strict=True)] for r in a]


def power(m, n):
    p = m
    for _ in range(n-1): p = mul(p, m)
    return p


def walks(names, m, n, start, end):
    """All walks of n stretches, made one after the other and not with a product."""
    at = {c: i for i, c in enumerate(names)}
    lists = (start+''.join(mid)+end for mid in product(names, repeat=n-1))
    return [w for w in lists if all(m[at[p]][at[q]] for p, q in zip(w, w[1:], strict=False))]


M = table('ABCD', ROADS)
TEN = walks('ABCD', M, 4, 'A', 'D')

if __name__ == '__main__':
    assert M == [[0, 1, 1, 0], [1, 0, 1, 1], [1, 1, 0, 1], [0, 1, 1, 0]]
    assert power(M, 2) == [[2, 1, 1, 2], [1, 3, 2, 1], [1, 2, 3, 1], [2, 1, 1, 2]]
    assert power(M, 3) == [[2, 5, 5, 2], [5, 4, 5, 5], [5, 5, 4, 5], [2, 5, 5, 2]]
    assert [power(M, n)[0] for n in (1, 2, 3, 4)] == [[0, 1, 1, 0], [2, 1, 1, 2], [2, 5, 5, 2], [10, 9, 9, 10]]
    assert [power(M, n)[0][3] for n in (1, 2, 3, 4, 5, 6)] == [0, 2, 2, 10, 18, 58]
    # each number of each table is the number of walks
    for n in range(1, 7):
        for i, a in enumerate('ABCD'):
            for j, b in enumerate('ABCD'): assert power(M, n)[i][j] == len(walks('ABCD', M, n, a, b))

    # the four years of Jonas, and the ten ways with a fourth bag
    assert walks('ABCD', M, 2, 'A', 'D') == ['ABD', 'ACD'] and walks('ABCD', M, 3, 'A', 'D') == ['ABCD', 'ACBD']
    assert TEN == ['ABABD', 'ABACD', 'ABCBD', 'ABDBD', 'ABDCD', 'ACABD', 'ACACD', 'ACBCD', 'ACDBD', 'ACDCD']
    # four of them come through the square again, four go through the castle, and none is without a repetition
    assert sum(w[2] == 'A' for w in TEN) == 4 and sum(w[2] == 'D' for w in TEN) == 4
    assert all(len(set(w)) < 5 for w in TEN) and sum(w[3] == 'B' for w in TEN) == 5
    # the way of this year: 13 km
    assert sum(KM[''.join(sorted(p+q))] for p, q in zip('ABACD', 'BACD', strict=False)) == 13

    # the three slides and the stretch, one after the other, on the tip of the bridge
    tip, seen = (0, 4), []
    for a, b, c, d in ((1, -1, 0, 1), (1, 0, 1, 1), (1, -1, 0, 1), (2, 0, 0, 1)):
        tip = (a*tip[0]+b*tip[1], c*tip[0]+d*tip[1])
        seen.append(tip)
    assert seen == [(-4, 4), (-4, 0), (-4, 0), (-8, 0)]

    # puzzle 1: out and back, and the round trips through a triangle
    assert walks('ABCD', M, 2, 'B', 'B') == ['BAB', 'BCB', 'BDB'] and [power(M, 2)[i][i] for i in range(4)] == [2, 3, 3, 2]
    assert walks('ABCD', M, 3, 'B', 'B') == ['BACB', 'BCAB', 'BCDB', 'BDCB']
    # puzzle 2: from the square to the wood with four stretches
    assert power(M, 4)[0][1] == 2+5+2 == 9
    # puzzle 3: the road between the wood and the mill goes only from the wood to the mill
    one = table('ABCD', ROADS, ('BC',))
    assert one == [[0, 1, 1, 0], [1, 0, 1, 1], [1, 0, 0, 1], [0, 1, 1, 0]]
    assert power(one, 2) == [[2, 0, 1, 2], [1, 2, 2, 1], [0, 2, 2, 0], [2, 0, 1, 2]]
    assert power(one, 3)[0] == [1, 4, 4, 1] and walks('ABCD', one, 3, 'A', 'D') == ['ABCD']

    # a thousand places: one product of two full tables
    assert 1000**3 == 10**9
    print('3.8 ok')
