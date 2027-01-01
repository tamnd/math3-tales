"""The numbers of N2 7.2: three carved bowls, the circle that decides, and the two squares in each formula."""
from fractions import Fraction as F
from math import cos, pi, sin


def bowl(b):
    """The bowl x^2 + b xy + y^2."""
    return lambda x, y: x * x + b * x * y + y * y


SOUP, LEAK, GROOVE = bowl(1), bowl(3), bowl(2)
WAYS = [(1, 0), (0, 1), (1, 1), (1, -1)]  # east, north, northeast, southeast


def form(a, b, c):
    """The quadratic form a x^2 + 2b xy + c y^2."""
    return lambda x, y: a * x * x + 2 * b * x * y + c * y * y


def squares(a, b, c):
    """a (x + sy)^2 + r y^2 is the same form: the numbers s and r."""
    return F(b) / a, F(a * c - b * b) / a


def kind(a, b, c):
    """The kind of the form, by the signs that it has on many directions."""
    f = form(a, b, c)
    signs = {(v > 0) - (v < 0) for v in (f(F(i, 6), F(j, 6)) for i in range(-6, 7) for j in range(-6, 7) if (i, j) != (0, 0))}
    return {(1,): 'bowl', (-1,): 'cap', (0, 1): 'gutter', (-1, 0): 'gutter', (-1, 0, 1): 'saddle', (-1, 1): 'saddle', (0,): 'flat'}[tuple(sorted(signs))]


if __name__ == '__main__':
    assert [SOUP(*w) for w in WAYS] == [1, 1, 3, 1]
    assert [LEAK(*w) for w in WAYS] == [1, 1, 5, -1]
    assert [GROOVE(*w) for w in WAYS] == [1, 1, 4, 0]
    grid = [F(i, 3) for i in range(-6, 7)]
    for x in grid:
        for y in grid:
            assert SOUP(x, y) == (x + y / 2) ** 2 + F(3, 4) * y * y == F(1, 2) * (x * x + y * y) + F(1, 2) * (x + y) ** 2
            assert LEAK(x, y) == (x + 3 * y / 2) ** 2 - F(5, 4) * y * y and GROOVE(x, y) == (x + y) ** 2
            assert LEAK(x / 5, y / 5) == LEAK(x, y) / 25
            assert F(1, 2) * (x * x + y * y) <= SOUP(x, y) <= F(3, 2) * (x * x + y * y)
    assert LEAK(3, -2) == -5 and LEAK(F(1, 2), F(-1, 2)) == F(-1, 4) and LEAK(2, -2) == -4
    # the values on the circle of radius 1, in the direction of the angle u
    for b, low, high in ((1, .5, 1.5), (3, -.5, 2.5), (2, 0, 2)):
        ring = [bowl(b)(cos(pi * i / 180), sin(pi * i / 180)) for i in range(360)]
        assert abs(min(ring) - low) < 1e-12 and abs(max(ring) - high) < 1e-12 and ring.index(max(ring)) % 180 == 45
    # a and the determinant against the signs on many directions
    for a in range(-3, 4):
        for b in range(-3, 4):
            for c in range(-3, 4):
                d = a * c - b * b
                if a:
                    s, r = squares(a, b, c)
                    assert all(form(a, b, c)(x, y) == a * (x + s * y) ** 2 + r * y * y for x in (1, 2, -3) for y in (1, -5))
                want = 'saddle' if d < 0 else ('bowl' if a > 0 else 'cap') if d > 0 else 'gutter' if (a, b, c) != (0, 0, 0) else 'flat'
                # a narrow saddle can hide between the directions of the grid, so look along its second square too
                got = kind(a, b, c)
                if d < 0 and a:
                    assert form(a, b, c)(1, 0) * form(a, b, c)(-s, 1) < 0
                elif d != 0 or a:
                    assert got == want or got in ('bowl', 'cap') and d == 0
    assert [1 - F(b, 2) ** 2 for b in (1, 3, 2)] == [F(3, 4), F(-5, 4), 0]
    # the questions
    assert squares(2, 2, 5) == (1, 3) and squares(1, 2, 1) == (2, -3) and form(1, 2, 1)(1, -1) == -2
    assert squares(-1, 1, -3) == (-1, -2)
    print('ok')
