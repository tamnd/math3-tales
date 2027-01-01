"""The numbers of A2 7.3: tidying tables of whole numbers and of recipes. A recipe is a tuple, the constant first."""
from itertools import combinations
from math import gcd


# --- recipes with whole coefficients ---
def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return tuple(p)


def padd(p, q):
    n = max(len(p), len(q))
    return trim((p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n))


def pmul(p, q):
    out = [0] * max(len(p) + len(q) - 1, 0)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return trim(out)


def add_row(t, i, j, q, times, plus):
    """Row i gets q times row j."""
    t = [list(r) for r in t]
    t[i] = [plus(a, times(q, b)) for a, b in zip(t[i], t[j], strict=True)]
    return tuple(map(tuple, t))


def flip(t):
    return tuple(zip(*t, strict=True))


def rows(t, i, j, q):
    return add_row(t, i, j, q, lambda a, b: a * b, lambda a, b: a + b)


def cols(t, i, j, q):
    return flip(rows(flip(t), i, j, q))


def prows(t, i, j, q):
    return add_row(t, i, j, q, pmul, padd)


def pcols(t, i, j, q):
    return flip(prows(flip(t), i, j, q))


def swap(t):
    return (t[1], t[0], *t[2:])


def swap_cols(t):
    return flip(swap(flip(t)))


def det2(t):
    return t[0][0] * t[1][1] - t[0][1] * t[1][0]


def divisor(t):
    return gcd(*(x for r in t for x in r))


FIRST = ((2, 4), (6, 8))
FIRST_WAY = [FIRST, rows(FIRST, 1, 0, -3)]
FIRST_WAY.append(cols(FIRST_WAY[-1], 1, 0, -2))
TWO_THREE = ((2, 0), (0, 3))
SIX_WAY = [TWO_THREE, rows(TWO_THREE, 0, 1, 1)]
SIX_WAY.append(cols(SIX_WAY[-1], 1, 0, -1))
SIX_WAY.append(swap_cols(SIX_WAY[-1]))
SIX_WAY.append(rows(SIX_WAY[-1], 1, 0, -3))
SIX_WAY.append(cols(SIX_WAY[-1], 1, 0, -2))
RACE = ((2, 6), (4, 2))
ALICE = [RACE, rows(RACE, 1, 0, -2)]
ALICE.append(cols(ALICE[-1], 1, 0, -3))
OLIVER = [RACE, swap_cols(RACE)]
OLIVER.append(rows(OLIVER[-1], 0, 1, -3))
OLIVER.append(swap(OLIVER[-1]))
OLIVER.append(cols(OLIVER[-1], 1, 0, -2))
X2, X3 = (-2, 1), (-3, 1)  # x - 2 and x - 3
START = ((X2, ()), ((), X3))
RECIPE_WAY = [START, prows(START, 0, 1, (1,))]
RECIPE_WAY.append(pcols(RECIPE_WAY[-1], 1, 0, (-1,)))
RECIPE_WAY.append(swap_cols(RECIPE_WAY[-1]))
RECIPE_WAY.append(prows(RECIPE_WAY[-1], 1, 0, X3))
RECIPE_WAY.append(pcols(RECIPE_WAY[-1], 1, 0, X2))
Y, STAIR = (0, 1), (((0, 1), (-1,), ()), ((), (0, 1), ()), ((), (), (0, 1)))  # y = x - 2
STAIR_WAY = [STAIR, swap_cols(STAIR)]
STAIR_WAY.append(prows(STAIR_WAY[-1], 1, 0, Y))
STAIR_WAY.append(pcols(STAIR_WAY[-1], 1, 0, Y))


# the knocks beside the rows of RECIPE_WAY: at the start, after the first row move, after the last one
def beats(p, v, a=(2, 3)):
    """The recipe p applied to the arrow v on the machine with the numbers a on the diagonal."""
    return tuple(sum(c * d ** k for k, c in enumerate(p)) * w for d, w in zip(a, v, strict=True))


def minus(v, w):
    return tuple(a - b for a, b in zip(v, w, strict=True))


KNOCKS = [((1, 0), (0, 1))]
KNOCKS.append((KNOCKS[0][0], minus(KNOCKS[0][1], KNOCKS[0][0])))
KNOCKS.append((minus(KNOCKS[1][0], beats(X3, KNOCKS[1][1])), KNOCKS[1][1]))


def empty(table, pair):
    """Each column of the table, read as an order for the two knocks, delivers nothing."""
    return all(tuple(map(sum, zip(*(beats(table[i][j], pair[i]) for i in range(2)), strict=True))) == (0, 0) for j in range(2))


def pdet(t):
    if len(t) == 1:
        return t[0][0]
    out = ()
    for j in range(len(t)):
        out = padd(out, pmul(((-1) ** j,), pmul(t[0][j], pdet([r[:j] + r[j + 1:] for r in t[1:]]))))
    return out


def minors(t, k):
    n = range(len(t))
    return [pdet([tuple(t[i][j] for j in c) for i in r]) for r in combinations(n, k) for c in combinations(n, k)]


if __name__ == '__main__':
    assert FIRST_WAY == [FIRST, ((2, 4), (0, -4)), ((2, 0), (0, -4))]
    assert rows(FIRST_WAY[1], 1, 0, 3) == FIRST  # the way back
    assert SIX_WAY == [((2, 0), (0, 3)), ((2, 3), (0, 3)), ((2, 1), (0, 3)), ((1, 2), (3, 0)), ((1, 2), (0, -6)), ((1, 0), (0, -6))]
    assert ALICE == [((2, 6), (4, 2)), ((2, 6), (0, -10)), ((2, 0), (0, -10))]
    assert OLIVER == [((2, 6), (4, 2)), ((6, 2), (2, 4)), ((0, -10), (2, 4)), ((2, 4), (0, -10)), ((2, 0), (0, -10))]
    for way, first, size in ((FIRST_WAY, 2, 8), (SIX_WAY, 1, 6), (ALICE, 2, 20), (OLIVER, 2, 20)):
        assert all(divisor(t) == first and abs(det2(t)) == size for t in way)
        end = way[-1]
        assert abs(end[0][0]) == first and abs(end[0][0] * end[1][1]) == size and end[1][1] % end[0][0] == 0
    # recipes for 2 and 3
    x23 = pmul(X2, X3)
    assert x23 == (6, -5, 1)
    assert RECIPE_WAY[1:] == [((X2, X3), ((), X3)), ((X2, (-1,)), ((), X3)), (((-1,), X2), (X3, ())), (((-1,), X2), ((), x23)), (((-1,), ()), ((), x23))]
    # the knock that is left over: (-1, 1), and its beat on the machine with 2 and 3
    v = (-1, 1)
    beat = (2 * v[0], 3 * v[1])
    assert beat == (-2, 3) and v[0] * beat[1] - v[1] * beat[0] == -1
    # the knocks change with the rows, and the orders stay empty
    assert KNOCKS == [((1, 0), (0, 1)), ((1, 0), (-1, 1)), ((0, 0), (-1, 1))]
    assert [empty(t, KNOCKS[k]) for t, k in zip(RECIPE_WAY, (0, 1, 1, 1, 2, 2), strict=True)] == [True] * 6
    assert not empty(RECIPE_WAY[1], KNOCKS[0]) and beats((0, 1), v) == beat and beats(X3, v) == (1, 0)
    assert (9 * 1 + 4 * -1, 9 * 0 + 4 * 1) == (5, 4)
    # the order (x, 1) for the two knocks, minus 1 times column 1, has no beat left: 2 copies and 1 copy
    assert (padd((0, 1), pmul((-1,), X2)), (1,)) == ((2,), (1,)) and beats((0, 1), (1, 0)) == (2, 0)
    # the minors of 2, 3, 6 on a diagonal
    three = [[(2,), (), ()], [(), (3,), ()], [(), (), (6,)]]
    sizes = [sorted({abs(m[0]) if m else 0 for m in minors(three, k)}) for k in (1, 2, 3)]
    assert sizes == [[0, 2, 3, 6], [0, 6, 12, 18], [36]] and [gcd(*q) for q in sizes] == [1, 6, 36]
    # the stair, with y = x - 2
    assert STAIR_WAY[1] == (((-1,), Y, ()), (Y, (), ()), ((), (), Y))
    assert STAIR_WAY[-1] == (((-1,), (), ()), ((), (0, 0, 1), ()), ((), (), Y))
    # a second way: every minor of size 2 of the stair is a multiple of y, one of them is y or -y, and the determinant is y^3
    two = [m for m in minors(STAIR, 2) if m]
    assert all(m[0] == 0 for m in two) and (0, -1) in two and pdet(STAIR) == (0, 0, 0, 1)
    assert (-1,) in minors(STAIR, 1)
    # think about it
    t = ((4, 0), (0, 6))
    t1 = rows(t, 0, 1, 1)
    t2 = cols(t1, 1, 0, -1)
    t3 = swap_cols(t2)
    t4 = rows(t3, 1, 0, -3)
    assert [t1, t2, t3, t4, cols(t4, 1, 0, -2)] == [((4, 6), (0, 6)), ((4, 2), (0, 6)), ((2, 4), (6, 0)), ((2, 4), (0, -12)), ((2, 0), (0, -12))]
    assert divisor(t) == 2 and det2(t) // 2 == 12
    print('ok')
