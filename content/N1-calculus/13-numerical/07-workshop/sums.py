"""The numbers of the workshop of N1 Chapter 13: starts for the slide of 13.4, a strip in thirds, the edge of a plate, the puzzles and the plaster models."""
from fractions import Fraction as F
from math import cbrt, pi, sin, sqrt


def height(d):
    return 3 * d**2 - d**3 - 2.4


def slope(d):
    return 6 * d - 3 * d**2


def slides(d, most=40):
    """The places of the slide, without the start. Empty if the tangent at the start is level."""
    places = []
    while abs(slope(d)) > 1e-9 and len(places) < most:
        new = d - height(d) / slope(d)
        places.append(new)
        if abs(new - d) < 1e-9:
            break
        d = new
    return places


STARTS = (.1, .3, .5, 1, 1.5, 1.8, 1.9, 2)
LANDS = {s: slides(s) for s in STARTS}


def folds(guess, length=F(30), times=4):
    """Creases of the strip: the right end comes to the crease, then the left end, and so on."""
    marks = [F(guess)]
    for k in range(times):
        marks.append((length + marks[-1]) / 2 if k % 2 == 0 else marks[-1] / 2)
    return marks


def around(n, across=24):
    """The way around a polygon with n equal sides and its corners on the rim of a plate."""
    return across * n * sin(pi / n)


def model(n, x):
    return x**n


if __name__ == '__main__':
    for s, places in LANDS.items():
        print(s, [round(p, 4) for p in places])
    first = {s: round(p[0], 4) for s, p in LANDS.items() if p}
    assert first == {.1: 4.2596, .3: 1.7098, .5: 1.2889, 1: 1.1333, 1.5: 1.0667, 1.8: .4222, 1.9: -.8561}
    ends = {s: round(p[-1], 4) for s, p in LANDS.items() if p}
    assert ends == {.1: 2.6611, .3: 1.1341, .5: 1.1341, 1: 1.1341, 1.5: 1.1341, 1.8: 1.1341, 1.9: -.7952} and not LANDS[2]
    assert round(1.9 - 1.1341, 2) == .77 and round(1.1341 - .3, 2) == .83
    print('strip', [float(m) for m in folds(12)])
    assert folds(12) == [12, 21, F(21, 2), F(81, 4), F(81, 8)]
    six, twelve = around(6), around(12)
    print('plate', six, twelve, (4 * twelve - six) / 3, 24 * pi, (twelve - six) / (around(24) - twelve))
    assert round(six, 2) == 72 and round(twelve, 2) == 74.54 and round((4 * twelve - six) / 3, 2) == 75.39 and round(24 * pi, 2) == 75.40
    # puzzle 2: the cube root of 10
    a, b, middles = F(2), F(3), []
    for _ in range(4):
        m = (a + b) / 2
        middles.append(float(m))
        a, b = (a, m) if m**3 > 10 else (m, b)
    assert middles == [2.5, 2.25, 2.125, 2.1875] and (float(a), float(b)) == (2.125, 2.1875) and a < cbrt(10) < b and 2**9 < 1000 <= 2**10
    # puzzle 3
    x, y, one, two = F(0), F(19, 10), [], []
    for _ in range(4):
        x, y = 1 + x / 2, 2 * y - 2
        one.append(float(x))
        two.append(float(y))
    assert one == [1, 1.5, 1.75, 1.875] and two == [1.8, 1.6, 1.2, .4]
    # puzzle 4
    r, root = F(1), []
    for _ in range(3):
        r = (r + 2 / r) / 2
        root.append(r)
    assert root == [F(3, 2), F(17, 12), F(577, 408)] and 2e-6 < root[2] - sqrt(2) < 2.2e-6
    # puzzle 6: a melon 20 cm across
    assert round(20 * 4 * 100 * pi / 6) == 4189 == round(4 / 3 * pi * 1000)
    # puzzle 7: fifths, with a guess that is 16 too large
    e = F(16)
    m = 200 + e
    for right in (True, True, False, False):
        m = (1000 + m) / 2 if right else m / 2
    assert m == 201
    # puzzle 8
    assert abs(4.0125 - (4.05 - 4.0125) / 3 - 4) < 1e-12 and abs(1.15 + .05 - 1.2) < 1e-12
    print('models', {n: [round(model(n, x), 3) for x in (.5, .9, .99, 1)] for n in (1, 4, 16, 64)})
    assert [round(model(n, .9), 3) for n in (1, 4, 16, 64)] == [.9, .656, .185, .001] and [round(model(n, .99), 2) for n in (4, 16, 64)] == [.96, .85, .53]
    assert [round(model(n, .5), 5) for n in (1, 4, 16)] == [.5, .0625, .00002] and 1e-20 < model(64, .5) < 1e-19
    # two folds from a crease at x, and the slope of the cube root at 2
    assert all(folds(x)[1:3] == [F(30 + x, 2), F(30 + x, 4)] for x in range(1, 30)) and abs((cbrt(2.0001) - cbrt(1.9999)) / .0002 - cbrt(2) / 6) < 1e-6
