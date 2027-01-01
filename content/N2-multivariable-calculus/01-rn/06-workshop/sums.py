"""The numbers of the workshop of N2 Chapter 1: the string, the shirt, the glasses and the puzzles."""
from itertools import product
from math import atan2, cos, degrees, dist, hypot, isclose, radians, sin, sqrt

PINS, STRING = ((0, 0), (6, 0)), 10  # centimetres
HUTS = ((0, 0), (4, 3))
SLIDES = (.5, 1, 2)
GLASSES, ALLOWED = (1, 3, 4, 5), 6   # spoonfuls
BEST = (1, 2, 2, 2)


def over(inn, ends=PINS):
    """The way from one end to the other over an inn, by the ruler of the crow."""
    return sum(dist(inn, e) for e in ends)


def mule(p, q):
    return sum(abs(a - b) for a, b in zip(p, q, strict=True))


def oval(deg):
    """A place on the string: the circle, 5 times as wide and 4 times as high, with its middle between the pins."""
    return 3 + 5 * cos(radians(deg)), 4 * sin(radians(deg))


def pull(slide, x, y):
    return x + slide * y, y


def stretch(slide, deg):
    return hypot(*pull(slide, cos(radians(deg)), sin(radians(deg))))


def longest(slide):
    """The direction of the largest stretch and the stretch."""
    g = (slide + sqrt(slide * slide + 4)) / 2
    return degrees(atan2(g, 1)), g


def size(change):
    return hypot(*change)


if __name__ == '__main__':
    # first experiment
    assert all(isclose(over(oval(a)), STRING) for a in range(360))
    assert isclose(over((3, 4)), 10) and isclose(over((8, 0)), 10) and isclose(over((-2, 0)), 10)
    assert over((2, 0)) == 6 and min(over((x / 10, y / 10)) for x in range(-20, 90) for y in range(-30, 31)) >= 6 - 1e-12
    corners = list(product(range(-5, 10), range(-5, 10)))
    free = [c for c in corners if sum(mule(c, h) for h in HUTS) == 7]
    assert len(free) == 20 == 5 * 4 and set(free) == set(product(range(5), range(4)))
    assert [c for c in corners if isclose(over(c, HUTS), 5)] == list(HUTS)
    # second experiment: by trying, and by the formula
    for slide, angle, most in zip(SLIDES, (52.0, 58.3, 67.5), (1.281, 1.618, 2.414), strict=True):
        a, g = longest(slide)
        tried = max((stretch(slide, k / 100), k / 100) for k in range(18000))
        assert round(a, 1) == angle and round(g, 3) == most and abs(tried[1] - a) < .01 and isclose(tried[0], g, rel_tol=1e-7)
        low = min((stretch(slide, k / 100), k / 100) for k in range(18000))
        assert abs(low[1] - a - 90) < .01 and isclose(low[0], 1 / g, rel_tol=1e-6)
        for deg in range(180):
            wave = 1 + slide**2 / 2 + slide * sin(radians(2 * deg)) - slide**2 / 2 * cos(radians(2 * deg))
            assert isclose(stretch(slide, deg)**2, wave)
    assert [round(1 / longest(s)[1], 3) for s in SLIDES] == [.781, .618, .414] and isclose(longest(2)[1], 1 + sqrt(2))
    assert isclose(stretch(2, 45), sqrt(5)) and isclose(stretch(2, 90), sqrt(5)) and round(sqrt(5), 3) == 2.236
    assert round(longest(.01)[0], 1) == 45.1
    assert [round(stretch(.5, a), 3) for a in (0, 45, 90, 135)] == [1, 1.275, 1.118, .791] and round(stretch(2, 30), 3) == 1.932
    assert [round(c, 3) for c in (cos(radians(30)), *pull(2, cos(radians(30)), .5))] == [.866, 1.866, .5]
    for slide in SLIDES:  # the arrow in the dot product points to twice the best angle, and the two lengths have the product 1
        assert isclose(degrees(atan2(slide, -slide**2 / 2)) / 2, longest(slide)[0])
        assert isclose((1 + slide**2 / 2)**2 - hypot(slide, slide**2 / 2)**2, 1)
    assert isclose((sqrt(2) + 1)**2, 3 + sqrt(8)) and isclose((sqrt(2) - 1)**2, 3 - sqrt(8)) and isclose((sqrt(2) + 1) * (sqrt(2) - 1), 1)
    # third experiment
    assert sum(GLASSES) == 13 and sum(GLASSES) - ALLOWED == 7
    assert round(sqrt(29), 2) == 5.39 and size((0, 0, 2, 5))**2 - 29 < 1e-9 and round(size((0, 1, 2, 4)), 2) == 4.58
    whole = [d for d in product(range(2), range(4), range(5), range(6)) if sum(d) == 7]
    squares = sorted((sum(x * x for x in d), d) for d in whole)
    assert squares[0] == (13, BEST) and squares[1][0] == 15 and round(sqrt(13), 2) == 3.61 and 7 / 2 == 3.5
    fine = min((sum((x / 4)**2 for x in d), d) for d in product(range(5), range(13), range(17), range(21)) if sum(d) == 28)
    assert fine == (13, (4, 8, 8, 8))
    assert min(max(d) for d in whole) == 2 and [g - 7 / 4 for g in GLASSES] == [-.75, 1.25, 2.25, 3.25]
    # puzzles; the last one: the pins and the string for the oval on the cloth
    angle, g = longest(2)
    x, y = pull(2, cos(radians(angle)), sin(radians(angle)))
    far = sqrt(g * g - 1 / g**2)
    pins = [(k * far * x / g, k * far * y / g) for k in (-1, 1)]
    assert all(isclose(over(pull(2, cos(radians(a)), sin(radians(a))), pins), 2 * g) for a in range(360))
    assert (round(g * g, 3), round(1 / g**2, 3), round(far, 2), round(2 * g, 2)) == (5.828, .172, 2.38, 4.83)
    assert dist((3, 1), (4, 3)) == sqrt(5) and ((3 + 4) / 2, (1 + 3) / 2) == (3.5, 2) and (4 + 2, 3 + 4) == (6, 7)
    assert round(5 * sqrt(2), 2) == 7.07 and round(5 / sqrt(2), 2) == 3.54
    most = max(hypot(cos(k / 1000) + sin(k / 1000), cos(k / 1000) + sin(k / 1000)) for k in range(6284))
    assert isclose(most, 2, rel_tol=1e-6)
    assert all(x + 2 * y + 3 * z == 6 for x, y, z in ((6, 0, 0), (0, 3, 0), (0, 0, 2))) and round(6 / sqrt(14), 2) == 1.60
    assert round(sqrt(2) - 1, 2) == .41 and sqrt(4) - 1 == 1 and sqrt(100) - 1 == 9
    print('ok')
