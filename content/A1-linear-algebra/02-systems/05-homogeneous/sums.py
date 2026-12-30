"""The numbers of A1 2.5: loads that leave the floating beam still, and a flame that loses no atom."""
from fractions import Fraction as F

BEAM = [[1, -1, 0], [1, 1, 1]]  # row 1: it does not tip, row 2: it neither rises nor sinks
STILL = (1, 1, -2)
HAT = (-2, -2)  # the hat weighs as much as two weights and hangs on the left hook
FIRST, SECOND = (-2, 0, 0), (0, 2, -4)  # two loads that hold the hat
FLAME = [[1, 0, -1, 0], [4, 0, 0, -2], [0, 2, -2, -1]]  # carbon, hydrogen, oxygen
BURN = (1, 2, 1, 2)


def times(m, x):
    return tuple(sum(a * b for a, b in zip(r, x, strict=True)) for r in m)


def stairs(rows):
    """An echelon form and the columns of its pivots."""
    rows, top, places = [[F(v) for v in r] for r in rows], 0, []
    for j in range(len(rows[0])):
        k = next((i for i in range(top, len(rows)) if rows[i][j]), None)
        if k is None:
            continue
        rows[top], rows[k] = rows[k], rows[top]
        for i in range(top + 1, len(rows)):
            c = rows[i][j] / rows[top][j]
            rows[i] = [a - c * b for a, b in zip(rows[i], rows[top], strict=True)]
        places.append(j)
        top += 1
    return rows, places


def walk(m, x):
    """The corners of the walk that takes column j x[j] times."""
    spot, out = (0, 0), [(0, 0)]
    for j, k in enumerate(x):
        for _ in range(abs(k)):
            step = 1 if k > 0 else -1
            spot = tuple(s + step * r[j] for s, r in zip(spot, m, strict=True))
            out.append(spot)
    return out


if __name__ == '__main__':
    # the table of the trials: one weight left and one right, then balloons in the middle
    assert times(BEAM, (1, 0, 0)) == (1, 1) and times(BEAM, (1, 1, 0)) == (0, 2)
    assert times(BEAM, (1, 1, -1)) == (0, 1) and times(BEAM, STILL) == (0, 0)
    assert times(BEAM, (1, 0, -1)) == (1, 0)
    # the staircase: pivots in columns 1 and 2, the middle is free
    assert stairs(BEAM) == ([[1, -1, 0], [0, 2, 1]], [0, 1])
    assert all(times(BEAM, (t, t, -2 * t)) == (0, 0) for t in (-3, 0, 1, 2, 40, F(1, 2)))
    # without the middle hook only nought is left
    assert stairs([[1, -1], [1, 1]])[1] == [0, 1]
    # between the posts: one equation, two free unknowns
    assert all(times([[1, 1, 1]], (-s - t, s, t)) == (0,) for s in range(-3, 4) for t in range(-3, 4))
    # sums of cake lists are not cake lists
    assert (7 + 2) + (3 + 8) == 20 != 10
    # the walk comes home
    assert walk(BEAM, STILL) == [(0, 0), (1, 1), (0, 2), (0, 1), (0, 0)]
    # the hat
    assert times(BEAM, FIRST) == times(BEAM, SECOND) == HAT
    assert tuple(b - a for a, b in zip(FIRST, SECOND, strict=True)) == (2, 2, -4)
    assert all(times(BEAM, (-2 + t, t, -2 * t)) == HAT for t in range(-4, 5))
    # the cakes: from (5, 5) along (1, -1)
    assert all((5 + t) + (5 - t) == 10 for t in range(-5, 6))
    # the flame
    assert times(FLAME, BURN) == (0, 0, 0) and stairs(FLAME)[1] == [0, 1, 2]
    assert times(FLAME, (1, 1, 1, 1)) != (0, 0, 0)
    # think about it: 2x + 3y = 0, then 2x + 3y = 12
    assert all(2 * 3 * t + 3 * -2 * t == 0 and 2 * (3 + 3 * t) + 3 * (2 - 2 * t) == 12 for t in range(-3, 4))
    # hydrogen and oxygen: 2 H2 + O2 = 2 H2O
    assert times([[2, 0, -2], [0, 2, -1]], (2, 1, 2)) == (0, 0)
    # the coins: 9 gold = 11 silver, and the exchange
    gold, silver = F(143, 4), F(117, 4)
    assert 9 * gold == 11 * silver and (10 * silver + gold) - (8 * gold + silver) == 13
    print('ok')
