"""N1 17.4: a snow field of 1,000 tonnes and a bare one in a rain that grows from day to day, and a drip."""
from math import cos, exp, log, sin

HEAP = 1000


def dry(t):
    """The old snow without rain."""
    return HEAP * exp(-t / 10)


def fallen(t):
    """All the rain until day t: the area under the line q = t."""
    return t * t / 2


def field(t, start=HEAP):
    """y' = -y/10 + t."""
    return 10 * t - 100 + (start + 100) * exp(-t / 10)


def drip(t, start=0):
    """y' = -y/10 + 20, in milligrams and hours."""
    return 200 + (start - 200) * exp(-t / 10)


LOW = 10 * log(11)

if __name__ == '__main__':
    def slope(f, x, h=1e-5):
        return (f(x + h) - f(x - h)) / (2 * h)
    days = (0, 10, 20, 30, 40)
    assert [round(dry(t) + fallen(t)) for t in days] == [1000, 418, 335, 500, 818]
    assert [round(field(t)) for t in days] == [1000, 405, 249, 255, 320]
    assert [round(field(t, 0)) for t in days] == [0, 37, 114, 205, 302]
    assert [round(field(t) - field(t, 0)) for t in days] == [1000, 368, 135, 50, 18]
    for s in (0, 200, 1000):
        for t in range(1, 41):
            assert abs(slope(lambda u, s=s: field(u, s), t) + field(t, s) / 10 - t) < 1e-5
            # snow times glass has the slope rain times glass
            assert abs(slope(lambda u, s=s: field(u, s) * exp(u / 10), t) - t * exp(t / 10)) < 1e-3
    assert round(1000 * exp(-8), 2) == .34 and round(field(80) - field(80, 0), 2) == .34
    assert round(LOW) == 24 and round(field(LOW)) == 240 and abs(field(LOW) - 10 * LOW) < 1e-9
    # what one tonne of rain on day 10 counts: 2.72 on the scale of the glass
    assert round(exp(1), 2) == 2.72
    # the corks: y' - y = -x with the factor e^(-x)
    cork = lambda x, c: x + 1 + c * exp(x)  # noqa: E731
    assert all(abs(slope(lambda u, c=c: cork(u, c), 1.3) - cork(1.3, c) + 1.3) < 1e-6 for c in (-.1, 0, .1))
    assert [round(.2 * exp(x), 1) for x in range(4)] == [.2, .5, 1.5, 4.0]
    # the drip
    assert abs(slope(drip, 5) - (20 - drip(5) / 10)) < 1e-7 and round(10 * log(10)) == 23 and abs(drip(10 * log(10)) - 180) < 1e-9 and drip(7, 200) == 200
    # questions
    assert abs(slope(lambda x: 2 - 2 * exp(-2 * x), .7) + 2 * (2 - 2 * exp(-1.4)) - 4) < 1e-8
    assert abs(slope(lambda x: x * x + 3 * x, 2) - (4 + 6) / 2 - 2) < 1e-6
    assert all(abs(slope(lambda x: (sin(x) - cos(x)) / 2 + 2 * exp(-x), x) + (sin(x) - cos(x)) / 2 + 2 * exp(-x) - sin(x)) < 1e-8 for x in (0, 1, 5))
    assert round(exp(-5), 4) == .0067
    print('ok')
