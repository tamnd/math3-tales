"""The numbers of P1 6.3: cups that are poured by eye, 200 millilitres on average, with the standard deviation 8 millilitres."""
from math import erf, erfc, exp, log10, pi, sqrt
from random import Random

MU, SIGMA, RIM = 200, 8, 220
SEED, CUPS = 5, 1000


def hill(z):
    """The height of the standard normal curve."""
    return exp(-z * z / 2) / sqrt(2 * pi)


def left(z):
    """The area under the standard curve on the left of z."""
    return erfc(-z / sqrt(2)) / 2


def simpson(a, b, boards):
    """The area under the standard curve from a to b, with parabolas over an even number of boards."""
    h = (b - a) / boards
    return h / 3 * sum((1 if k in (0, boards) else 4 if k % 2 else 2) * hill(a + k * h) for k in range(boards + 1))


def cups():
    """A list of a thousand cups, made by a computer with a fixed start."""
    r = Random(SEED)
    return [r.gauss(MU, SIGMA) for _ in range(CUPS)]


LIST = cups()
EDGES = [0, 184, 192, 200, 208, 216, 400]
FOUND = [sum(a <= c < b for c in LIST) for a, b in zip(EDGES, EDGES[1:], strict=False)]
MADE = [round(1000 * (left((b - MU) / SIGMA) - left((a - MU) / SIGMA))) for a, b in zip(EDGES, EDGES[1:], strict=False)]
EXACT = sum(199.5 <= c < 200.5 for c in LIST)

if __name__ == '__main__':
    assert FOUND == [31, 139, 320, 364, 119, 27] and MADE == [23, 136, 341, 341, 136, 23] and EXACT == 47
    assert sum(FOUND) == 1000 and round(1000 * (left(.0625) - left(-.0625))) == 50
    assert round(sum(LIST) / CUPS, 1) == 199.8 and round(sqrt(sum((c - MU) ** 2 for c in LIST) / CUPS), 1) == 8.0
    assert [sum(abs(c - MU) <= 8 * k for c in LIST) for k in (1, 2, 3)] == [684, 942, 998]
    assert round(max(LIST)) == 228 and round(min(LIST)) == 175
    # the formula of the height, step by step
    assert [round(exp(-z * z / 2), 4) for z in range(5)] == [1, .6065, .1353, .0111, .0003]
    assert round(1 + 2 * (.6065 + .1353 + .0111 + .0003), 4) == 2.5064 and round(sqrt(2 * pi), 4) == 2.5066
    assert [round(hill(z), 3) for z in range(4)] == [.399, .242, .054, .004]
    assert [round(hill(z), 3) for z in (1.25, 1.5, 2.5)] == [.183, .13, .018]
    # the areas, by the function of the computer and by parabolas over boards
    assert round(simpson(0, 1, 2), 4) == .3415 and round(simpson(0, 1, 4), 4) == .3414 and round(left(1) - .5, 4) == .3413
    assert abs((hill(0) + 4 * hill(.5) + hill(1)) / 6 - simpson(0, 1, 2)) < 1e-12
    assert round(hill(.5), 4) == .3521 and round((.3989 + 4 * .3521 + .2420) / 6, 3) == .342 and round(simpson(0, 1, 4), 3) == .341
    for z in (.5, 1, 1.5, 2, 2.5, 3):
        assert abs(.5 + simpson(0, z, 60) - left(z)) < 1e-7
    assert [round(left(z), 4) for z in (0, .5, 1, 1.5, 2, 2.5, 3)] == [.5, .6915, .8413, .9332, .9772, .9938, .9987]
    assert [round(1000 * (left(k) - left(-k))) for k in (1, 2, 3)] == [683, 954, 997]
    # the full cup and the cup that is too small
    assert (RIM - MU) / SIGMA == 2.5 and round(1000 * (1 - left(2.5))) == 6 and sum(c > RIM for c in LIST) == 7
    assert (190 - MU) / SIGMA == -1.25 and round(left(1.25), 4) == .8944 and round(left(-1.25), 3) == .106 and sum(c < 190 for c in LIST) == 119
    # move and stretch: the full cup with 150 grams of its own, and teaspoons of 5 millilitres
    assert MU + 150 == 350 and MU / 5 == 40 and SIGMA / 5 == 1.6 and round(sqrt(8), 1) == 2.8
    # Oliver pours half of the cups: two hills
    mean = (200 + 150) / 2
    spread = sqrt(((200 - mean) ** 2 + (150 - mean) ** 2) / 2 + SIGMA ** 2)
    assert mean == 175 and round(spread, 1) == 26.2
    near = sum(left((180 - m) / SIGMA) - left((170 - m) / SIGMA) for m in (150, 200)) / 2
    assert round(1000 * near) == 6 and round(1000 * (left(5 / 26.25) - left(-5 / 26.25))) == 151
    # the promise of Chapter 4 at three standard deviations, and the tail at an empty cup
    assert round(1 - 1 / 9, 2) == .89 and round(log10(exp(-25 ** 2 / 2) / (25 * sqrt(2 * pi)))) == -138
    # think about it
    assert round(left(-1.5), 3) == .067 and (188 - MU) / SIGMA == -1.5 and round(1000 * (left(2) - left(1))) == 136
    assert RIM - 3 * 8 == 196 and (220 - 204) / 8 == 2 and round(1 - left(2), 3) == .023
