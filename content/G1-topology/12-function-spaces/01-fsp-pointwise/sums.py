"""The numbers of G1 12.1: the row of machines x, x^2, x^3, the waiting numbers, and cards with finitely many tests."""
from fractions import Fraction as Q
from itertools import product
from math import pi, sin

ROWS = [1, 2, 10, 100, 1000]
INPUTS = [.5, .9, .99, 1]
TABLE = [[x ** n for x in INPUTS] for n in ROWS]
CARD = [(.2, .75), (.45, .3), (.8, .6)]  # an input and the answer that the card wants
ROOM = .08
ASKED = [(0, 1), (2 ** .5 / 5, 0), (.5, 1), (2 ** .5 / 2, 0), (1, 1)]  # fractions want the answer 1, the two others want 0


def waiting(x, room=.01):
    """The first n with x^n < room."""
    n = 1
    while x ** n >= room:
        n += 1
    return n


def calm_curve(x):
    """A quiet machine that passes the three tests of CARD."""
    points = [(0, .7), *CARD, (1, .5)]
    for (a, u), (b, v) in zip(points, points[1:], strict=False):
        if x <= b:
            r = (x - a) / (b - a)
            return u + (v - u) * r * r * (3 - 2 * r)
    return None


def card_curve(x):
    """A wild machine that passes them too: at each test the wave that is added is 0."""
    phase = [(0, -2), (.2, 0), (.45, 4), (.8, 11), (1, 15)]
    for (a, u), (b, v) in zip(phase, phase[1:], strict=False):
        if x <= b:
            return calm_curve(x) + .28 * sin(pi * (u + (v - u) * (x - a) / (b - a)))
    return None


WAIT = {x: waiting(x) for x in (.5, .9, .99, .999)}

if __name__ == '__main__':
    # one card for two machines: twice x, and x + x; and two cards for the square and the double
    assert [x * x for x in (0, 1, 2, 3)] == [0, 1, 4, 9] and [2 * x for x in (0, 1, 2, 3)] == [0, 2, 4, 6]
    assert all((x + 1) ** 2 - 2 * x - 1 == x * x for x in range(-50, 50))  # the machine with the bell
    # finitely many inputs and answers: 2 answers for each of 3 inputs make 8 functions
    assert len(list(product((0, 1), repeat=3))) == 8
    # the table
    assert [f'{v:.3f}' for v in TABLE[0]] == ['0.500', '0.900', '0.990', '1.000']
    assert [f'{v:.3f}' for v in TABLE[1]] == ['0.250', '0.810', '0.980', '1.000']
    assert [f'{v:.3f}' for v in TABLE[2]] == ['0.001', '0.349', '0.904', '1.000']
    assert [f'{v:.3f}' for v in TABLE[3]] == ['0.000', '0.000', '0.366', '1.000']
    assert [f'{v:.3f}' for v in TABLE[4]] == ['0.000', '0.000', '0.000', '1.000']
    # the waiting numbers for a room of one hundredth
    assert WAIT == {.5: 7, .9: 44, .99: 459, .999: 4603}
    assert max(WAIT[x] for x in (.5, .9)) == 44
    # no number is large enough for all inputs: for each n there is x < 1 with x^n = 1/2
    assert all(abs((.5 ** (1 / n)) ** n - .5) < 1e-9 and .5 ** (1 / n) < 1 for n in (1, 10, 1000, 10 ** 6))
    # a card with infinitely many tests: x/n closer to 0 than x^2 fails at x = 1/n and at each smaller input
    assert all(not Q(1, n) / n < Q(1, n) ** 2 and Q(1, 2 * n) / n >= Q(1, 2 * n) ** 2 for n in range(1, 200))
    # Figure 5: the wild curve passes the three windows and leaves the picture of the calm one between them
    assert all(abs(f(x) - y) < 1e-9 for x, y in CARD for f in (calm_curve, card_curve))
    assert max(abs(card_curve(i / 1000) - calm_curve(i / 1000)) for i in range(1001)) > .27
    # Figure 7: five tests of the machine that knows the fractions. The root of 2 is no fraction, so a fifth and a half of it are none
    assert [round(x, 2) for x, y in ASKED if y == 0] == [.28, .71]
    # theorem of the handbook: prop:fsp-pointwise-product (convergence at each input), and Baire for the last remark
    print('ok')
