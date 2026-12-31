"""The numbers of N1 7.3: the wheel that starts at ten, the cat that leaps, the crack, the needle between boards and between curves."""
from fractions import Fraction as F


def rim(t):
    """Metres that a mark on the rim has gone after t seconds."""
    return 0 if t <= 10 else 2 * (t - 10)


def cat(t):
    """The height of the cat in metres, as the miller tells it."""
    return F(1, 2) if t <= 10 else F(5, 2)


def quotient(f, a, h):
    return (f(a + h) - f(a)) / h


def needle(x, power=1):
    """The line that goes from the upper edge at 1 to the lower edge at 1/2 and so on. The edges are x and -x, or the square of x."""
    if x <= 0:
        return F(0)
    b, side = F(1), 1
    while x < b / 2:
        b, side = b / 2, -side
    p, q = side * b ** power, -side * (b / 2) ** power
    return q + (p - q) * (x - b / 2) / (b / 2)


STEPS = [F(1), F(1, 10), F(1, 100), F(1, 1000)]

if __name__ == '__main__':
    for h in STEPS:
        assert quotient(rim, 10, h) == 2 and quotient(rim, 10, -h) == 0
        assert quotient(cat, 10, -h) == 0
    assert [quotient(cat, 10, h) for h in STEPS] == [2, 20, 200, 2000]
    # a line of slope 1 at the corner: error divided by h
    assert [(rim(10 + h) - h) / h for h in (F(1, 10), F(-1, 10))] == [1, -1]
    # the cork: averages between 1.9 and 2.1 for steps up to one second, so the change is at most 2.1 h
    for h in STEPS + [-h for h in STEPS]:
        q = ((10 + h) ** 2 / 10 - 10) / h
        assert F(19, 10) <= q <= F(21, 10)
    assert F(21, 10) * F(1, 100) == F(21, 1000)
    # the cube root: h = 1/8, 1/1000, 1/1000000 has the root 1/2, 1/10, 1/100
    assert [r / r ** 3 for r in (F(1), F(1, 2), F(1, 10), F(1, 100))] == [1, 4, 100, 10000]
    # the needle
    for k in range(8):
        x = F(1, 2 ** k)
        assert needle(x) == (-1) ** k * x and needle(x, 2) == (-1) ** k * x * x
        assert needle(x) / x == (-1) ** k and needle(x, 2) / x == (-1) ** k * x
    for i in range(1, 400):
        x = F(i, 400)
        assert abs(needle(x)) <= x and abs(needle(x, 2)) <= x * x
    # questions: |x^2 - 4| at 2; x^2 and 2x - 1 at 1
    for h in (F(1, 10), F(1, 1000)):
        assert abs(abs((2 + h) ** 2 - 4) / h - 4) == h and abs(abs((2 - h) ** 2 - 4) / -h + 4) == h
        assert ((1 - h) ** 2 - 1) / -h == 2 - h and (2 * (1 + h) - 1 - 1) / h == 2
    print('ok')
