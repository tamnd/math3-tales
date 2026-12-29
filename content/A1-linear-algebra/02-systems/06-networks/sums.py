"""The numbers of A1 2.6: water in three pipes, and a current through three lamps."""
from fractions import Fraction as F

CITY = [[1, 1, 0], [1, 0, -1], [0, 1, 1]]  # A, B, C; x goes from A to B, y from A to C, z from B to C
GATES = (100, 40, 60)
RING = (1, -1, 1)
LAMPS = [[1, -1, -1], [2, 2, 0], [0, 2, -4]]
VOLTS = (0, 10, 0)


def times(m, x):
    return tuple(sum(a * b for a, b in zip(r, x, strict=True)) for r in m)


def flow(t):
    """The flows in the three pipes, when t runs in the cross pipe."""
    return 40 + t, 60 - t, t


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


def box(m, b):
    return [[*r, v] for r, v in zip(m, b, strict=True)]


if __name__ == '__main__':
    assert all(times(CITY, flow(t)) == GATES for t in (-20, 0, 25, 60, 75))
    assert times(CITY, RING) == (0, 0, 0)
    # the staircase: rank 2, the last row is 0 = 0
    done, places = stairs(box(CITY, GATES))
    assert done == [[1, 1, 0, 100], [0, -1, -1, -60], [0, 0, 0, 0]] and places == [0, 1]
    # row B + row C = row A
    assert tuple(b + c for b, c in zip(*box(CITY, GATES)[1:], strict=True)) == (1, 1, 0, 100)
    # a leak: 55 instead of 60 at the last gate
    assert stairs(box(CITY, (100, 40, 55)))[1] == [0, 1, 3] and 40 + 55 == 95
    # the three maps, the meter, and the night
    assert flow(0) == (40, 60, 0) and flow(25) == (65, 35, 25) and flow(60) == (100, 0, 60) and flow(75) == (115, -15, 75)
    assert tuple(a - b for a, b in zip(flow(25), flow(0), strict=True)) == tuple(25 * r for r in RING)
    assert [t for t in range(-100, 200) if min(flow(t)) >= 0] == list(range(61))
    # pipes minus junctions plus one ring
    assert 3 - 3 + 1 == 1 == 3 - len(places)
    # the lamps
    assert times(LAMPS, (3, 2, 1)) == VOLTS and len(stairs(LAMPS)[1]) == 3
    # think about it: the pipe with 80 and 35, then the square with two diagonals' worth of rings
    assert 80 - 35 == 45
    assert flow(-10) == (30, 70, -10)
    assert 5 - 4 + 1 == 2
    print('ok')
