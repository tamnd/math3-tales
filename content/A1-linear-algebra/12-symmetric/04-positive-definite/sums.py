"""The numbers of A1 12.4: a soup plate that is a saddle, five tests for a bowl, a trough, and the way down."""
from math import hypot

PLATE, BOWL, TROUGH, TRAP = [[1, 2], [2, 1]], [[2, 1], [1, 2]], [[1, 1], [1, 1]], [[0, 0], [0, -1]]
MINUS = [[2, -1], [-1, 2]]
R = [[1, 0], [0, 1], [1, 1]]
FLAT, NARROW = [[1, 0], [0, 2]], [[1, 0], [0, 10]]
CORNERS = [[2, -1, 0], [-1, 2, -1], [0, -1, 2]]
START, NEAR = (10, 1), .01
B, LOWEST = (4, 5), (1, 2)


def times(m, v):
    return tuple(sum(a * b for a, b in zip(row, v, strict=True)) for row in m)


def dot(a, b):
    return sum(p * q for p, q in zip(a, b, strict=True))


def form(m, v):
    return dot(v, times(m, v))


def det(m):
    """The determinant by the first row, for small matrices."""
    if len(m) == 1:
        return m[0][0]
    return sum((-1) ** j * m[0][j] * det([row[:j] + row[j + 1:] for row in m[1:]]) for j in range(len(m)))


def way_down(m, x=START, near=NEAR):
    """The places of a tired marble: always the steepest way, straight on until it would go up again."""
    places = [x]
    while hypot(*x) >= near:
        g = times(m, x)
        a = dot(g, g) / form(m, g)
        x = tuple(p - a * q for p, q in zip(x, g, strict=True))
        places.append(x)
    return places


if __name__ == '__main__':
    assert [form(PLATE, v) for v in ((1, 0), (2, 0), (0, 1), (0, 2), (1, 1), (1, -1), (2, -2))] == [1, 4, 1, 4, 6, -2, -8]
    grid = [(x, y) for x in range(-4, 5) for y in range(-4, 5)]
    for x, y in grid:
        assert form(MINUS, (x, y)) == x * x + y * y + (x - y) ** 2
        assert form(BOWL, (x, y)) == x * x + y * y + (x + y) ** 2 == 2 * (x + y / 2) ** 2 + 1.5 * y * y
        assert form(BOWL, (x, y)) == dot(times(R, (x, y)), times(R, (x, y)))
        assert form(PLATE, (x, y)) == (x + 2 * y) ** 2 - 3 * y * y and form(TROUGH, (x, y)) == (x + y) ** 2
        assert form(TRAP, (x, y)) == -y * y
    assert times(BOWL, (1, 1)) == (3, 3) and times(BOWL, (1, -1)) == (1, -1)
    assert times(PLATE, (1, 1)) == (3, 3) and times(PLATE, (1, -1)) == (-1, 1)
    assert [[sum(r[i] * r[j] for r in R) for j in range(2)] for i in range(2)] == BOWL
    assert det(BOWL) == 3 and det(PLATE) == -3 and det(TROUGH) == 0 and det(TRAP) == 0
    assert [det([row[:n] for row in CORNERS[:n]]) for n in (1, 2, 3)] == [2, 3, 4]
    # the lowest point of half of x.Ax minus b.x
    assert times(BOWL, LOWEST) == B

    def height(v):
        return form(BOWL, v) / 2 - dot(B, v)
    low = height(LOWEST)
    assert low == -7 and all(height((1 + x, 2 + y)) == low + form(BOWL, (x, y)) / 2 for x, y in grid)
    # one variable first: half of 2x² minus 4x, and every step h from the place with 2x = 4
    assert all(x * x - 4 * x == (x - 2) ** 2 - 4 for x in range(-5, 9)) and all(2 * 2 * h - 4 * h + h * h == h * h for h in range(-4, 5))
    # elimination leaves the pivots 2 and 3/2, and the corners are their products
    assert BOWL[1][1] - BOWL[1][0] / BOWL[0][0] * BOWL[0][1] == 1.5 and 2 * 1.5 == det(BOWL)
    # the way down
    assert len(way_down(FLAT)) - 1 == 4 and len(way_down(NARROW)) - 1 == 35
    # think about it
    assert det([[4, 6], [6, 8]]) == -4 and det([[1, 2], [2, 5]]) == 1 and form([[4, 6], [6, 8]], (-3, 2)) == -4
    print('ok')
