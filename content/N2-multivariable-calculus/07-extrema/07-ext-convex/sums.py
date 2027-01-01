"""The numbers of N2 7.7: a walk down in a long valley. One unit of way is 100 m and one unit of height is 10 m."""
from fractions import Fraction as F
from math import hypot, isclose

START = (F(4), F(1))
STEPS = dict(small=F(1, 100), good=F(1, 10), best=F(2, 11), long=F(21, 100))


def f(x, y, w=10):
    return F(1, 2) * (x * x + w * y * y) if isinstance(x, F) else .5 * (x * x + w * y * y)


def walk(t, n, start=START, w=10):
    """n steps against the arrow (x, w y)."""
    way = [start]
    for _ in range(n):
        x, y = way[-1]
        way.append((x - t * x, y - t * w * y))
    return way


def halve(x, y, t=F(1), share=F(1, 10)):
    """Halve the stride until the ground falls by a tenth of what the slope promises."""
    square, tries = x * x + 100 * y * y, []
    while True:
        new = (x - t * x, y - t * 10 * y)
        limit = f(x, y) - share * t * square
        tries.append((t, new, f(*new), limit))
        if f(*new) <= limit:
            return tries
        t /= 2


def hut(x, y, n=60, t=.001):
    """Steps down on the map of the hut: 1200 + 100 (p(x) + p(y)) with p(t) = 3t - t^3."""
    way = [(x, y)]
    for _ in range(n):
        x, y = x - t * 300 * (1 - x * x), y - t * 300 * (1 - y * y)
        if max(abs(x), abs(y)) > 2:
            break
        way.append((x, y))
    return way


if __name__ == '__main__':
    assert f(*START) == 13 and START[0] ** 2 + (10 * START[1]) ** 2 == 116
    a = walk(F(1, 100), 1)[1]
    assert a == (F(396, 100), F(9, 10)) and round(13 - float(f(*a)), 2) == 1.11 and 116 * F(1, 100) == F(116, 100)
    b = walk(F(1, 1000), 1)[1]
    assert round(13 - float(f(*b)), 4) == .1155
    for name, t in STEPS.items():
        print(name, [round(float(f(*q)), 2) for q in walk(t, 10)], tuple(round(float(v), 2) for v in walk(t, 10)[-1]))
    for t in STEPS.values():
        for k, (x, y) in enumerate(walk(t, 6)):
            assert (x, y) == (4 * (1 - t) ** k, (1 - 10 * t) ** k)
    assert walk(F(1, 10), 1)[1] == (F(36, 10), 0) and walk(F(2, 11), 1)[1] == (F(36, 11), F(-9, 11))
    assert all(f(*q) == 13 * F(81, 121) ** k for k, q in enumerate(walk(F(2, 11), 8)))
    assert walk(F(2, 10), 5)[5][1] == -1 and walk(F(2, 10), 4)[4][1] == 1
    # the best stride, a second time by trying
    worst = {t: max(abs(1 - t / 1000), abs(1 - t / 100)) for t in range(1, 200)}
    assert abs(min(worst, key=worst.get) / 1000 - 2 / 11) < 1e-3 and isclose(min(worst.values()), 9 / 11, abs_tol=2e-3)
    assert (9 / 11) ** 3 > .5 > (9 / 11) ** 4 and (99 / 101) ** 34 > .5 > (99 / 101) ** 35
    assert 1 - F(2, 101) == F(99, 101) == 100 * F(2, 101) - 1 and 1 - F(2, 3) == F(1, 3)
    assert [(t, float(h), float(m)) for t, _, h, m in halve(*START)] == [(1, 405, 1.4), (.5, 82, 7.2), (.25, 15.75, 10.1), (.125, 6.4375, 11.55)]
    # the rope: rope minus ground is s (1 - s) (a - b)^2
    for a, b, s in ((F(4), F(-2), F(1, 3)), (F(1), F(5), F(1, 2)), (F(-3), F(7), F(9, 10))):
        assert (1 - s) * a * a + s * b * b - ((1 - s) * a + s * b) ** 2 == s * (1 - s) * (a - b) ** 2
    q, r, o = hut(.9, .2), hut(1, -.5), hut(1.1, .2)
    assert hypot(q[-1][0] + 1, q[-1][1] + 1) < 1e-6 and hypot(r[-1][0] - 1, r[-1][1] + 1) < 1e-6 and o[-1][0] > 1.6 and len(o) < 20
    # the questions
    assert all(abs(1 - t) < 1 and abs(1 - 4 * t) < 1 for t in (.01, .25, .49)) and abs(1 - 4 * .51) > 1 and 1 - F(2, 5) == F(3, 5) == 4 * F(2, 5) - 1
    print('ok')
