"""The numbers of A2 9.2: machines and their partners, in both orders."""
from fractions import Fraction as F

SHEAR = [[1, 1], [0, 1]]
QUARTER = [[0, -1], [1, 0]]
SWAP = [[0, 1], [1, 0]]
SPREAD = [[1, -1], [1, 1]]                      # normal, and of none of the three kinds
KNOCKS = [(1, 0), (0, 1), (1, 1)]
# Number Eight: the stair 3 -> 2 -> 1 -> gone, the stair of one step, a quarter turn, and the plate 0 -1 over 1 -1
BLOCKS = [([1, 2, 3], [[0, 1, 0], [0, 0, 1], [0, 0, 0]]), ([4], [[0]]), ([5, 6], QUARTER), ([7, 8], [[0, -1], [1, -1]])]


def flip(m):
    """The plate of the partner. An entry can be a complex number of Python."""
    return [[x.conjugate() for x in column] for column in zip(*m, strict=True)]


def times(a, b):
    return [[sum(x * y for x, y in zip(row, column, strict=True)) for column in zip(*b, strict=True)] for row in a]


def plus(a, b, factor=1):
    return [[x + factor * y for x, y in zip(r, s, strict=True)] for r, s in zip(a, b, strict=True)]


def run(m, v):
    return tuple(sum(x * y for x, y in zip(row, v, strict=True)) for row in m)


def size(v):
    """The square of the length."""
    return sum((x * x.conjugate()).real for x in v)


def difference(m):
    return plus(times(flip(m), m), times(m, flip(m)), -1)


def normal(m):
    return not any(any(row) for row in difference(m))


def knocks(m):
    """Only knocks on one dial and on two dials together: is the length always the same as with the partner?"""
    n = len(m)
    singles = [tuple(int(k == i) for k in range(n)) for i in range(n)]
    pairs = [tuple(int(k in (i, j)) for k in range(n)) for i in range(n) for j in range(i)]
    return all(size(run(m, v)) == size(run(flip(m), v)) for v in singles + pairs)


def eight():
    big = [[0] * 8 for _ in range(8)]
    for dials, plate in BLOCKS:
        for i, a in enumerate(dials):
            for j, b in enumerate(dials):
                big[a - 1][b - 1] = plate[i][j]
    return big


EIGHT = eight()

if __name__ == '__main__':
    # the bread: the machine leaves it on (1, 0), and the partner brings it to (1, 1)
    assert run(SHEAR, (1, 0)) == (1, 0) and run(flip(SHEAR), (1, 0)) == (1, 1)
    assert run(SHEAR, (1, 1)) == (2, 1)
    assert times(flip(SHEAR), SHEAR) == [[1, 1], [1, 2]] and times(SHEAR, flip(SHEAR)) == [[2, 1], [1, 1]]
    assert difference(SHEAR) == [[-1, 0], [0, 1]]
    # the lengths
    assert [(size(run(SHEAR, v)), size(run(flip(SHEAR), v))) for v in KNOCKS] == [(1, 2), (2, 1), (5, 5)]
    assert [(size(run(SPREAD, v)), size(run(flip(SPREAD), v))) for v in KNOCKS] == [(2, 2), (2, 2), (4, 4)]
    for x in range(-6, 7):
        for y in range(-6, 7):
            assert size(run(SHEAR, (x, y))) - size(run(flip(SHEAR), (x, y))) == y * y - x * x
    # the knocks on one dial and on pairs of dials decide for every real plate: try all plates with small entries
    r = range(-2, 3)
    count = 0
    for a in r:
        for b in r:
            for c in r:
                for d in r:
                    m = [[a, b], [c, d]]
                    assert normal(m) == knocks(m)
                    count += normal(m)
                    assert normal(m) == (b == c or (b == -c and a == d))
    # a complex plate needs a knock such as (1, i) as well: here the three real knocks see nothing
    lucky = [[0, 1j], [1j, 1]]
    lengths = [(size(run(lucky, v)), size(run(flip(lucky), v))) for v in [*KNOCKS, (1, 1j)]]
    assert not normal(lucky) and lengths == [(1, 1), (2, 2), (3, 3), (5, 1)]
    # the kinds
    assert flip(SWAP) == SWAP and flip(QUARTER) == [[0, 1], [-1, 0]] and times(flip(QUARTER), QUARTER) == [[1, 0], [0, 1]]
    assert all(normal(m) for m in (SWAP, QUARTER, SPREAD)) and times(flip(SPREAD), SPREAD) == [[2, 0], [0, 2]]
    assert flip(SPREAD) != SPREAD and flip(SPREAD) != [[-1, 1], [-1, -1]]
    # the same line, the conjugate number
    v = (1, -1j)
    assert run(SPREAD, v) == tuple((1 + 1j) * x for x in v) and run(flip(SPREAD), v) == tuple((1 - 1j) * x for x in v)
    # two normal machines, and their sum
    total = plus(SWAP, [[0, 1], [-1, 0]])
    assert total == [[0, 2], [0, 0]] and normal([[0, 1], [-1, 0]]) and not normal(total)
    assert (size(run(total, (1, 0))), size(run(flip(total), (1, 0)))) == (0, 4)
    flat = [[1, 0], [0, 0]]
    assert normal(flat) and times(SWAP, flat) == [[0, 0], [1, 0]] and not normal(times(SWAP, flat))
    # Number Eight, room by room
    assert [normal(plate) for _, plate in BLOCKS] == [False, True, True, False]
    assert not normal(EIGHT) and not knocks(EIGHT)
    assert [(size(run(QUARTER, v)), size(run(flip(QUARTER), v))) for v in KNOCKS] == [(1, 1), (1, 1), (2, 2)]
    assert sum(len(d) * (len(d) + 1) // 2 for d, _ in BLOCKS) == 13
    stair, last = BLOCKS[0][1], BLOCKS[3][1]
    assert (size(run(stair, (1, 0, 0))), size(run(flip(stair), (1, 0, 0)))) == (0, 1)
    assert [(size(run(last, v)), size(run(flip(last), v))) for v in KNOCKS] == [(1, 1), (2, 2), (1, 5)]
    assert run(last, (1, 1)) == (-1, 0) and run(flip(last), (1, 1)) == (1, -2)
    assert times(flip(last), last) == [[1, -1], [-1, 2]] and times(last, flip(last)) == [[1, 1], [1, 2]]
    # think about it
    q = [[1, 1j], [1j, 1]]
    assert normal(q) and flip(q) != q
    parts = [[F(1), F(1, 2)], [F(1, 2), F(1)]], [[0, F(1, 2)], [F(-1, 2), 0]]
    assert plus(*parts) == SHEAR and times(*parts) != times(parts[1], parts[0])
    assert times(*parts) == [[F(-1, 4), F(1, 2)], [F(-1, 2), F(1, 4)]] and times(parts[1], parts[0]) == [[F(1, 4), F(1, 2)], [F(-1, 2), F(-1, 4)]]
    assert 8 + 8 * 7 // 2 == 36
    print('ok')
