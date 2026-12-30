"""The numbers of A1 11.5: a round roof and a battlement in a telegram that costs a penny for each number."""
from math import cos, isclose, pi, sin, sqrt

PLACES = [-1, -.5, 0, .5, 1]


def roof(x):
    return sqrt(max(0, 1 - x * x))


HEIGHTS = [roof(x) for x in PLACES]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def solve(m, r):
    """Gauss elimination. The matrices here are small and tame."""
    n, m = len(m), [[float(v) for v in row] + [float(b)] for row, b in zip(m, r, strict=True)]
    for i in range(n):
        k = max(range(i, n), key=lambda j: abs(m[j][i]))
        m[i], m[k] = m[k], m[i]
        m[i] = [v / m[i][i] for v in m[i]]
        for j in range(n):
            if j != i:
                m[j] = [v - m[j][i] * w for v, w in zip(m[j], m[i], strict=True)]
    return [row[-1] for row in m]


def fit(powers):
    """The best amounts of the blocks x^p at the five places."""
    cols = [[x ** p for x in PLACES] for p in powers]
    return solve([[dot(a, b) for b in cols] for a in cols], [dot(a, HEIGHTS) for a in cols])


def value(powers, c, x):
    return sum(k * x ** p for p, k in zip(powers, c, strict=True))


def miss(powers, c):
    return [h - value(powers, c, x) for x, h in zip(PLACES, HEIGHTS, strict=True)]


FIVE = fit((0, 1, 2))  # best at five places
WHOLE = [pi / 4 + 15 * pi / 192, 0, -45 * pi / 192]  # best for the whole curve
FOUR = fit((0, 2, 4))


def squares(f, g, a, b, n=20000):
    """The integral of the squared difference, by the middle of small steps."""
    d = (b - a) / n
    return sum((f(a + (i + .5) * d) - g(a + (i + .5) * d)) ** 2 for i in range(n)) * d


N = 12
TIMES = [(k + .5) * 2 * pi / N for k in range(N)]
WALL = [1] * 6 + [-1] * 6


def wave(j):
    return [sin(j * t) for t in TIMES]


AMOUNT = {j: 2 / N * dot(WALL, wave(j)) for j in range(1, 6)}
LIMIT = {j: 4 / (pi * j) for j in range(1, 400, 2)}


def battlement(amounts, t):
    return sum(b * sin(j * t) for j, b in amounts.items())


def error(last):
    return sum((w - battlement({j: b for j, b in AMOUNT.items() if j <= last}, t)) ** 2 for w, t in zip(WALL, TIMES, strict=True))


def horn(count):
    """The highest point of the first waves of the endless wall."""
    a = {j: LIMIT[j] for j in range(1, 2 * count, 2)}
    return max(battlement(a, k * pi / 2 / 4000) for k in range(4001))


if __name__ == '__main__':
    assert [round(h, 3) for h in HEIGHTS] == [0, .866, 1, .866, 0]
    assert [round(c, 2) for c in FIVE] == [1.08, 0, -1.07] and [round(c, 4) for c in FIVE] == [1.0796, 0, -1.0663]
    r = miss((0, 1, 2), FIVE)
    assert [round(v, 3) for v in r] == [-.013, .053, -.08, .053, -.013] and round(dot(r, r), 3) == .012
    # the two normal equations: 5a + 2.5c = 2.732 and 2.5a + 2.125c = 0.433
    assert sum(x * x for x in PLACES) == 2.5 and sum(x ** 4 for x in PLACES) == 2.125 and round(sum(HEIGHTS), 3) == 2.732
    assert round(sum(x * x * h for x, h in zip(PLACES, HEIGHTS, strict=True)), 3) == .433
    # fewer and more blocks: every amount changes
    flat = fit((0,))
    assert round(flat[0], 2) == .55 and [round(c, 2) for c in fit((0, 2))] == [1.08, -1.07] and [round(c, 2) for c in FOUR] == [1, -.38, -.62]
    assert round(dot(miss((0,), flat), miss((0,), flat)), 2) == 1.01 and max(map(abs, miss((0, 2, 4), FOUR))) < 1e-12
    # the whole curve: 2a + 2c/3 = pi/2 and 2a/3 + 2c/5 = pi/8
    a, _, c = WHOLE
    assert isclose(2 * a + 2 * c / 3, pi / 2) and isclose(2 * a / 3 + 2 * c / 5, pi / 8) and (round(a, 2), round(c, 2)) == (1.03, -.74)
    p5, pw = (lambda x: value((0, 1, 2), FIVE, x)), (lambda x: value((0, 1, 2), WHOLE, x))
    s5, sw = squares(roof, p5, -1, 1), squares(roof, pw, -1, 1)
    assert round(pw(1), 2) == .29 and round(p5(1), 2) == .01, (pw(1), p5(1))
    assert (round(s5, 3), round(sw, 3), round(sum((roof(x) - pw(x)) ** 2 for x in PLACES), 3)) == (.030, .003, .175)
    # the waves stand at right angles
    assert [round(v, 2) for v in wave(1)[:6]] == [.26, .71, .97, .97, .71, .26] and [round(v, 2) for v in wave(3)[:6]] == [.71, .71, -.71, -.71, .71, .71]
    assert [round(x * y, 2) for x, y in zip(wave(1), wave(3), strict=True)][:6] == [.18, .5, -.68, -.68, .5, .18]
    for i in range(1, 6):
        for j in range(1, 6):
            assert isclose(dot(wave(i), wave(j)), 6 if i == j else 0, abs_tol=1e-12)
        assert abs(sum(cos(2 * i * t) for t in TIMES)) < 1e-12
        assert abs(dot(WALL, [cos(i * t) for t in TIMES])) < 1e-12
    assert round(dot(WALL, wave(1)), 2) == 7.73 and [round(AMOUNT[j], 2) for j in (1, 3, 5)] == [1.29, .47, .35] and abs(AMOUNT[2]) + abs(AMOUNT[4]) < 1e-12
    assert [round(error(k), 2) for k in (0, 1, 3, 5)] == [12, 2.05, .71, 0]
    assert isclose(12 - 6 * AMOUNT[1] ** 2, error(1))
    assert [round(v * v, 2) for v in wave(1)] == [.07, .5, .93, .93, .5, .07] * 2
    assert len({(round(cos(4 * t), 9), round(sin(4 * t), 9)) for t in TIMES}) == 3
    assert round(.433 - 2.732 / 2, 3) == -.933 and round(-.933 / .875, 2) == -1.07
    # the limits for ever more places, and the horns
    assert [round(LIMIT[j], 2) for j in (1, 3, 5)] == [1.27, .42, .25]
    assert [round(horn(k), 2) for k in (3, 5, 10, 25, 100)] == [1.19, 1.18, 1.18, 1.18, 1.18]
    # four looks in a turn
    four = [k * pi / 2 for k in range(4)]
    assert all(isclose(sin(3 * t), -sin(t), abs_tol=1e-12) for t in four)
    # think about it: 1, 2, 3, 2 at four places
    f = [1, 2, 3, 2]
    assert sum(f) / 4 == 2 and isclose(dot(f, [cos(t) for t in four]) / 2, -1) and isclose(dot(f, [sin(t) for t in four]) / 2, 0, abs_tol=1e-12)
    print('ok')
