"""The numbers of P1 6.5: what comes out if one squares a standard normal error, divides it by another one, or takes e to it."""
from math import atan, erf, exp, log, pi, sqrt
from random import Random

SEED = 54
STOPS = (10, 100, 1000, 10000, 100000)


def phi(z):
    return exp(-z * z / 2) / sqrt(2 * pi)


def below(z):
    """The area under the hill to the left of z."""
    return (1 + erf(z / sqrt(2))) / 2


def fine_at_most(c):
    """The chance that the square of the error is at most c."""
    return 2 * below(sqrt(c)) - 1


def fine(x):
    """The density of the square."""
    return phi(sqrt(x)) / sqrt(x)


def steep(x):
    """The density of the steepness."""
    return 1 / (pi * (1 + x * x))


def steeper(x):
    """The chance that the steepness is more than x in size."""
    return 1 - 2 * atan(x) / pi


def lump(y):
    """The density of e to Z."""
    return phi(log(y)) / y


def boards(g, a, b, n=20000):
    """The area under g by thin boards."""
    w = (b - a) / n
    return w * sum(g(a + (k + .5) * w) for k in range(n))


def walk(seed=SEED, n=100000):
    """n drops: the forward error, and the forward error divided by the side error."""
    r = Random(seed)
    for _ in range(n):
        x, y = r.gauss(0, 1), r.gauss(0, 1)
        yield y, y / x


def tray(seed=5, n=400):
    """n drops on the tray, for the picture."""
    r = Random(seed)
    return [(r.gauss(0, 1), r.gauss(0, 1)) for _ in range(n)]


def averages(seed=SEED, n=100000):
    """The running averages of the steepness and of the forward error."""
    a = b = 0
    for k, (y, q) in enumerate(walk(seed, n), 1):
        a, b = a + q, b + y
        yield k, a / k, b / k


if __name__ == '__main__':
    # the fine: errors up to 1/2, 1, 2, 3 steps
    assert [round(1000 * fine_at_most(c)) for c in (.25, 1, 4, 9)] == [383, 683, 954, 997]
    assert round(fine_at_most(.5), 2) == .52 and round(1000 * fine_at_most(.455)) == 500
    # tiny fines: the thickness 8, 80
    assert round(fine_at_most(.01), 2) == .08 and round(fine_at_most(.0001), 3) == .008
    assert round(.08 / .01) == 8 and round(.008 / .0001) == 80
    # mean 1, variance 2: thin boards over the hill
    assert abs(boards(lambda z: z * z * phi(z), -10, 10) - 1) < 1e-6 and abs(boards(lambda z: z ** 4 * phi(z), -12, 12) - 3) < 1e-6
    # the density of the square is the difference of the chances
    for c in (.3, 1, 5):
        assert abs((fine_at_most(c + 1e-5) - fine_at_most(c)) / 1e-5 - fine(c)) < 1e-4
        assert abs(fine(c) - exp(-c / 2) / sqrt(2 * pi * c)) < 1e-12
    # gamma function at one half: x to the minus one half, with x = u * u
    assert abs(boards(lambda u: 2 * exp(-u * u), 0, 8) - sqrt(pi)) < 1e-6 and round(sqrt(pi), 2) == 1.77
    # the drop: more than 2 steps from the middle
    assert round(exp(-2), 3) == .135 and round(1000 * (1 - fine_at_most(4))) == 46
    r = Random(1)
    drops = [(r.gauss(0, 1), r.gauss(0, 1)) for _ in range(200000)]
    s = [x * x + y * y for x, y in drops]
    assert abs(sum(v > 4 for v in s) / 200000 - exp(-2)) < .003 and abs(sum(s) / 200000 - 2) < .02
    assert pi * phi(0) ** 2 == 1 / 2 or abs(pi * phi(0) ** 2 - 1 / 2) < 1e-12
    rings = [sum(k <= x * x + y * y < k + 1 for x, y in tray()) for k in range(8)]
    assert rings == [163, 94, 53, 33, 18, 19, 12, 3] and [round(400 * (exp(-k / 2) - exp(-(k + 1) / 2))) for k in range(4)] == [157, 95, 58, 35]
    assert sum(rings) == 395
    # most of the money comes from the 317 fines above 1
    assert round(1 - boards(lambda z: z * z * phi(z), -1, 1), 2) == .8
    # the same error twice: at most half a coin
    assert round(1000 * fine_at_most(.25)) == 383 and round(1000 * (1 - exp(-1 / 4))) == 221
    # the steepness
    assert steeper(1) == .5 and [round(1000 * steeper(x)) for x in (3, 10, 100)] == [205, 63, 6]
    assert [round(1000 * 2 * (1 - below(x))) for x in (1, 3, 10, 100)] == [317, 3, 0, 0]
    for x in (3, 10):
        assert abs(sum(abs(y / v) > x for v, y in drops) / 200000 - steeper(x)) < .003
        assert abs(1 - 2 * boards(steep, 0, x) - steeper(x)) < 1e-6
    half = lambda m: log(1 + m * m) / (2 * pi)
    assert [round(half(10 ** k), 2) for k in (1, 2, 3, 4)] == [.73, 1.47, 2.2, 2.93] and abs(boards(lambda x: x * steep(x), 0, 10) - half(10)) < 1e-5
    assert round(log(10) / pi, 2) == .73
    # ten times as far to the right as to the left: the right side stays heavier
    assert all(round(half(10 * m) - half(m), 2) == .73 for m in (100, 1000, 10 ** 5))
    # the averages that do not settle
    got = {k: (a, b) for k, a, b in averages() if k in (*STOPS, 61469, 61470)}
    assert [round(got[k][0], 2) for k in STOPS] == [-.22, .67, -1.45, .39, 2.45] and [round(got[k][1], 2) for k in STOPS] == [-.01, .08, -.03, -.01, 0]
    assert (round(got[61469][0], 2), round(got[61470][0], 2)) == (1.77, 3.94) and round(133544 / 61470, 2) == 2.17 == round(3.94 - 1.77, 2)
    assert round(max((q for _, q in walk()), key=abs)) == 133544
    # the sugar
    assert [round(exp(z), 2) for z in (-2, -1, 0, 1, 2)] == [.14, .37, 1, 2.72, 7.39]
    assert round(exp(.5), 2) == 1.65 and abs(boards(lambda z: exp(z) * phi(z), -10, 12) - exp(.5)) < 1e-6
    assert round(1000 * (1 - below(.5))) == 309 and abs(boards(lump, 1e-9, 1, 200000) - .5) < 1e-4
    # think about it
    assert round(exp(-.5), 2) == .61
