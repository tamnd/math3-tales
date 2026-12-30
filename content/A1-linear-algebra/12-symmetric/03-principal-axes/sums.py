"""The numbers of A1 12.3: an egg that came as an equation, its axes, and a shelf of other curves."""
from fractions import Fraction
from math import cos, isclose, pi, sin, sqrt

EGG, LEVEL = [[5, 3], [3, 5]], 8
SECOND, SECOND_LEVEL = [[5, 2], [2, 2]], 6
SHELF = {  # the matrix and its two eigenvalues, for the curve with the value 1
    'ellipse': ([[2, 1], [1, 2]], (3, 1)),
    'circle': ([[1, 0], [0, 1]], (1, 1)),
    'hyperbola': ([[1, 2], [2, 1]], (3, -1)),
    'lines': ([[1, 1], [1, 1]], (2, 0)),
    'nothing': ([[-1, 0], [0, -1]], (-1, -1)),
}


def times(m, v):
    return tuple(sum(a * b for a, b in zip(row, v, strict=True)) for row in m)


def form(m, v):
    return sum(a * b for a, b in zip(v, times(m, v), strict=True))


def half_axis(value, level):
    return sqrt(level / value)


if __name__ == '__main__':
    half = Fraction(1, 2)
    assert [form(EGG, v) for v in ((0, 0), (1, 0), (0, 1), (1, 1), (1, -1), (half, half), (2, 0), (2, -2))] == [0, 5, 5, 16, 4, 4, 20, 16]
    assert all(form(EGG, (x, y)) == 5 * x * x + 6 * x * y + 5 * y * y for x in range(-3, 4) for y in range(-3, 4))
    assert all(x * (5 * x + 6 * y) + 5 * y * y == form(EGG, (x, y)) for x in range(-3, 4) for y in range(-3, 4))  # the 6 in one place
    assert times(EGG, (1, 1)) == (8, 8) and times(EGG, (1, -1)) == (2, -2)
    # on the turned axes the mixed term is gone
    for x, y in ((1, 0), (.3, -1.2), (2, 5)):
        u, v = (x + y) / sqrt(2), (x - y) / sqrt(2)
        assert isclose(form(EGG, (x, y)), 8 * u * u + 2 * v * v)
    assert half_axis(8, 8) == 1 and half_axis(2, 8) == 2 and 8 * .5 ** 2 == 2 and 2 * .5 ** 2 == .5
    # the whole rim lies between the distances 1 and 2
    far = [sqrt(LEVEL / form(EGG, (cos(t), sin(t)))) for t in (k * pi / 360 for k in range(720))]
    assert isclose(min(far), 1) and isclose(max(far), 2)
    # the whole egg, with its height as the third axis
    whole = [[5, 3, 0], [3, 5, 0], [0, 0, 8]]
    assert times(whole, (0, 0, 1)) == (0, 0, 8) and form(whole, (0, 0, 1)) == LEVEL and 2 * half_axis(8, 8) == 2
    # the second egg
    assert times(SECOND, (2, 1)) == (12, 6) and times(SECOND, (-1, 2)) == (-1, 2)
    assert half_axis(6, 6) == 1 and round(half_axis(1, 6), 2) == 2.45
    # the shelf: the determinant is the product, the trace is the sum
    for m, (one, two) in SHELF.values():
        assert m[0][0] + m[1][1] == one + two and m[0][0] * m[1][1] - m[0][1] * m[1][0] == one * two
    assert times(SHELF['hyperbola'][0], (1, 1)) == (3, 3) and times(SHELF['hyperbola'][0], (1, -1)) == (-1, 1)
    # think about it
    p = [[3, -1], [-1, 3]]
    assert times(p, (1, 1)) == (2, 2) and times(p, (1, -1)) == (4, -4) and half_axis(2, 8) == 2 and round(half_axis(4, 8), 2) == 1.41
    assert 1 * 1 - 3 * 3 == -8
    print('ok')
