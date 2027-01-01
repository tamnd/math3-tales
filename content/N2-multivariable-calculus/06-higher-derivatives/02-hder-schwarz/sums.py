"""The numbers of N2 6.2: the wobble of a table, the same sum for the slope x^3 y + y^2, and the ground on which the two orders differ."""
from fractions import Fraction as F

CORNERS = dict(sw=0, se=8, nw=6, ne=18)  # centimetres


def wobble(sw, se, nw, ne):
    return ne - se - nw + sw


def f(x, y):
    return x**3 * y + y**2


def square(rule, x, y, h, k):
    """The sum over the corners of the field with the corner (x, y), the width h and the depth k."""
    return wobble(rule(x, y), rule(x + h, y), rule(x, y + k), rule(x + h, y + k))


def odd(x, y):
    """The ground with two answers."""
    return x * y * (x * x - y * y) / (x * x + y * y) if x or y else F(0)


FIELDS = [(1, 1), (2, 1), (10, 1), (1, 10)]


def share(h, k):
    return F(h * h - k * k, h * h + k * k)


def walk(p, q):
    """Once round the square of one rope, against the clock from the corner (0, 0), with the slope p to the east and q to the north.

    Both slopes are linear, so the middle of each side gives its climb exactly.
    """
    half = F(1, 2)
    return p(half, 0), q(1, half), -p(half, 1), -q(0, half)


if __name__ == '__main__':
    c = CORNERS
    assert wobble(**c) == 4
    assert (c['se'] - c['sw'], c['ne'] - c['nw']) == (8, 12) and (c['nw'] - c['sw'], c['ne'] - c['se']) == (6, 10)
    assert c['se'] + c['nw'] - c['sw'] == 14
    # three legs on SW, SE and NE: the plane of the feet stands at 10 above NW, the ground at 6
    assert c['sw'] + c['ne'] - c['se'] - c['nw'] == 4
    x, y = F(1), F(2)
    s = F(1, 10)
    assert (f(x, y), f(x + s, y), f(x, y + s), f(x + s, y + s)) == (6, F('6.662'), F('6.51'), F('7.2051'))
    assert square(f, x, y, s, s) == F('0.0331')
    shares = [square(f, x, y, F(1, n), F(1, n)) * n * n for n in (10, 100, 1000)]
    assert shares == [F('3.31'), F('3.0301'), F('3.003001')]
    assert shares[0] == 3 + 3 * s + s * s  # the second way: the rule ((1 + h)^3 - 1) / h
    place = (3.31 / 3) ** .5
    assert round(place, 2) == 1.05 and 1 < place < 1.1 and abs(3 * place**2 - 3.31) < 1e-12
    # the two steps of the reason: D(x) = f(x, b + k) - f(x, b) grows by the wobble, and D' is a difference of slopes east
    def rise(u):
        return f(u, y + s) - f(u, y)
    assert rise(x + s) - rise(x) == square(f, x, y, s, s)
    assert abs(s * (3 * place**2 * (2.1 - 2)) - .0331) < 1e-12
    # the ground with two answers
    for h, k in FIELDS:
        assert square(odd, F(0), F(0), F(h), F(k)) / (h * k) == share(h, k)
        assert square(odd, F(0), F(0), F(h, 100), F(k, 100)) * 10000 / (h * k) == share(h, k)
    assert [share(*q) for q in FIELDS] == [0, F(3, 5), F(99, 101), F(-99, 101)] and round(99 / 101, 2) == .98
    tiny = F(1, 10**8)
    for t in (F(1), F(1, 2), F(-3)):
        assert abs(odd(tiny, t) / tiny + t) < F(1, 10**6) and abs(odd(t, tiny) / tiny - t) < F(1, 10**6)
    # a register that belongs to no mountain, and one that does (x y)
    assert walk(lambda x, y: y, lambda x, y: 2 * x) == (0, 2, -1, 0)
    assert sum(walk(lambda x, y: y, lambda x, y: x)) == 0
    # answers: the heights 2, 4, 7, 9 and the function x y + sqrt(1 + y^4)
    assert wobble(2, 4, 7, 9) == 0 and wobble(0, 3, 1, 2) == -2
    g = lambda x, y: float(x) * float(y) + (1 + float(y) ** 4) ** .5
    assert abs(square(g, 1, 2, 1e-3, 1e-3) * 1e6 - 1) < 1e-4
