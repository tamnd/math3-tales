"""The numbers of A2 3.4: the shaft along (1, 1, 1), the gauges that show 0 on it, and the same on the clock with two hours."""
from itertools import product

SHAFT = (1, 1, 1)
LIST = [(1, -1, 0), (0, 1, -1), (3, -1, -2)]     # x - y, y - z, 3x - y - 2z
OTHER = (1, 1, 0)                                # x + y
RODS = [(1, 1, 1), (0, 1, 1), (0, 0, 1)]
DUAL = [(1, 0, 0), (-1, 1, 0), (0, -1, 1)]       # x, y - x, z - y
OUTSIDE = (1, 1, 2)
SAME = [(1, 0, 0), (3, 2, 2)]                    # two places with one shadow along the shaft
ROOMS = [(0, 3), (1, 2), (2, 1), (3, 0)]         # sizes of the room and of its list


def read(gauge, push):
    return sum(a * x for a, x in zip(gauge, push, strict=True))


def times(c, v):
    return tuple(c * a for a in v)


def rank(rows, p=10007):
    """The rank over the clock with p hours; p is large enough for these small numbers."""
    rows, r = [[a % p for a in row] for row in rows], 0
    for c in range(len(rows[0])):
        k = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if k is None:
            continue
        rows[r], rows[k] = rows[k], rows[r]
        inv = pow(rows[r][c], -1, p)
        for i in range(r + 1, len(rows)):
            q = rows[i][c] * inv
            rows[i] = [(a - q * b) % p for a, b in zip(rows[i], rows[r], strict=True)]
        r += 1
    return r


if __name__ == '__main__':
    small = range(-3, 4)
    for v in (SHAFT, times(2, SHAFT), times(-3, SHAFT)):
        assert [read(g, v) for g in LIST] == [0, 0, 0]
    assert read(OTHER, SHAFT) == 2 and read(OTHER, times(2, SHAFT)) == 4
    for a, b, c in product(small, repeat=3):
        assert (read((a, b, c), SHAFT) == 0) == (a + b + c == 0)
        if a + b + c == 0:                       # a times x - y and a + b times y - z
            assert tuple(a * p + (a + b) * q for p, q in zip(LIST[0], LIST[1], strict=True)) == (a, b, c)
    assert tuple(3 * p + 2 * q for p, q in zip(LIST[0], LIST[1], strict=True)) == LIST[2]
    # the rooms: nothing, the shaft, the plane x = y, everything; the list has the size 3 - size of the room
    rooms = [[(0, 0, 0)], [SHAFT], [SHAFT, (0, 0, 1)], RODS]
    for room, (size, long) in zip(rooms, ROOMS, strict=True):
        gauges = [g for g in product(small, repeat=3) if all(read(g, v) == 0 for v in room)]
        assert (rank(room), rank(gauges)) == (size, long) and size + long == 3
    assert [[read(g, r) for r in RODS] for g in DUAL] == [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    # the common zeros of x - y and y - z are the shaft; a place outside is caught
    assert all((read(LIST[0], v) == read(LIST[1], v) == 0) == (v == times(v[0], SHAFT)) for v in product(small, repeat=3))
    assert (read(LIST[0], OUTSIDE), read(LIST[1], OUTSIDE)) == (0, -1)
    # one shadow: x - y does not depend on the place, x + y does
    assert tuple(b - a for a, b in zip(*SAME, strict=True)) == times(2, SHAFT)
    assert [read(LIST[0], v) for v in SAME] == [1, 1] and [read(OTHER, v) for v in SAME] == [1, 5]
    # the clock with two hours: the line of (1, 1) is perpendicular to itself; its list is nothing and x + y
    two = list(product((0, 1), repeat=2))
    assert [v for v in two if read(v, (1, 1)) % 2 == 0] == [(0, 0), (1, 1)]
    # three digits with x + y + z = 0: each single wrong digit is caught, two wrong digits are not
    room = [v for v in product((0, 1), repeat=3) if sum(v) % 2 == 0]
    assert room == [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
    for v in room:
        for i in range(3):
            assert sum(v[:i] + (1 - v[i],) + v[i + 1:]) % 2 == 1
    assert sum((1, 1, 1)) % 2 == 1 and sum((0, 1, 1)) % 2 == 0
    # the questions: the plane x - 2y + z = 0, and the span of (1, 0, 1, 0) and (0, 1, 0, 1)
    assert read((1, -2, 1), (2, 1, 0)) == 0 == read((1, -2, 1), (-1, 0, 1)) and rank([(2, 1, 0), (-1, 0, 1)]) == 2
    four = [g for g in product((-1, 0, 1), repeat=4) if read(g, (1, 0, 1, 0)) == 0 == read(g, (0, 1, 0, 1))]
    assert rank(four) == 2 and (1, 0, -1, 0) in four and (0, 1, 0, -1) in four
    print('ok')
