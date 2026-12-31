"""The numbers of the workshop of P1 Chapter 3: two sheets of ships, four rules for the wheel, a cut strip."""
import runpy
from fractions import Fraction
from itertools import product
from pathlib import Path
from random import Random

HERE = Path(__file__).parent
wheel = runpy.run_path(str(HERE.with_name('07-rv-quantiles') / 'sums.py'))
back, clock, F = wheel['back'], wheel['clock'], wheel['F']


def minutes(word):
    """The minutes after 4.10 of a time such as 5.58."""
    h, m = word.split('.')
    return (int(h) - 4) * 60 + int(m) - 10


# The sheet of the boy: 32 ships out of his head, with one ship on the dot in each group of four.
HEAD = '''5.02 4.10 6.21 4.47  6.55 5.31 4.10 5.48  4.10 4.33 6.08 5.17  6.36 5.09 4.58 4.10
6.44 4.10 5.24 4.19  5.55 7.04 4.26 4.10  4.41 6.15 4.10 5.38  4.10 6.02 4.54 6.29'''.split()


def ships(start):
    r = Random(start)
    return [clock(Fraction(round(60 * back(r.random())), 60)) for _ in range(32)]


START = 214
WHEEL = ships(START)


def rows(sheet):
    """How many ships of each group of four are exactly on the dot."""
    return [sum(w == '4.10' for w in sheet[i:i + 4]) for i in range(0, 32, 4)]


# the chance of at most x for the four rules, for x from 0 to 1
RULES = [lambda x: x ** .5, lambda x: x * x, lambda x: 2 * x * x if x <= .5 else 1 - 2 * (1 - x) ** 2, lambda x: x * x]
MAKE = [lambda u, v: u * u, lambda u, v: u ** .5, lambda u, v: (u + v) / 2, max]


if __name__ == '__main__':
    # the two sheets: each has 8 ships on the dot, but the rows of four differ
    assert len(HEAD) == len(WHEEL) == 32 and rows(HEAD) == [1] * 8 and rows(WHEEL) == [0, 3, 0, 1, 0, 2, 1, 1]
    hours = [[Fraction(minutes(w), 60) for w in sheet] for sheet in (HEAD, WHEEL)]
    assert [round(float(wheel['gap'](h)), 2) for h in hours] == [.05, .08]
    one = 4 * Fraction(1, 4) * Fraction(3, 4) ** 3
    assert one == Fraction(27, 64) and round(float(8 * one), 1) == 3.4 and round(1 / float(one ** 8)) == 997
    r = Random(38)
    assert abs(sum(sum(r.random() <= .25 for _ in range(4)) == 1 for _ in range(40000)) / 40000 - float(one)) < .01
    # the four rules: the chances of the lowest and the highest tenth
    assert [round(f(.1), 2) for f in RULES] == [.32, .01, .02, .01] and [round(1 - f(.9), 2) for f in RULES] == [.05, .19, .02, .19]
    for f, make in zip(RULES, MAKE, strict=False):
        xs = [make(r.random(), r.random()) for _ in range(40000)]
        assert all(abs(sum(x <= y for x in xs) / 40000 - f(y)) < .01 for y in (.1, .3, .5, .7, .9))
    # the strip of 20 cm: the shorter piece as a part of the longer one
    cuts = [Fraction(2 * j - 1, 2) for j in range(1, 21)]
    ratio = [min(c, 20 - c) / max(c, 20 - c) for c in cuts]
    assert sum(q <= Fraction(1, 3) for q in ratio) == 10 and sum(q >= Fraction(1, 2) for q in ratio) == 6
    G = lambda q: 2 * q / (1 + q)
    assert G(Fraction(1, 3)) == Fraction(1, 2) and G(Fraction(1, 2)) == Fraction(2, 3) and G(1) == 1
    breaks = [r.random() for _ in range(40000)]
    assert all(abs(sum(min(b, 1 - b) / max(b, 1 - b) <= q for b in breaks) / 40000 - G(q)) < .01 for q in (.2, 1 / 3, .5, .8))
    # the puzzles
    assert Fraction(3, 8) * 8 / 3 == 1 and round(4 ** (1 / 3), 2) == 1.59 and 1 - Fraction(1, 8) == Fraction(7, 8)
    bars = [Fraction(1, k * (k + 1)) for k in range(1, 100)]
    assert sum(bars) == Fraction(99, 100) and sum(bars[:98]) < Fraction(99, 100) and 1 - sum(bars[:4]) == Fraction(1, 5)
    die = {}
    for k in range(1, 7):
        die[abs(k - 3)] = die.get(abs(k - 3), 0) + Fraction(1, 6)
    assert die == {0: Fraction(1, 6), 1: Fraction(1, 3), 2: Fraction(1, 3), 3: Fraction(1, 6)}
    assert round(1 - .9 ** 10, 2) == .65 and round(.9 ** 10, 2) == .35
    sunday = [0] * 9
    for days in product((0, 1), repeat=8):
        sunday[sum(days)] += 1
    assert [sum(sunday[:k + 1]) for k in (4, 5, 6)] == [163, 219, 247] and 219 / 256 < .9 <= 247 / 256
    assert 9 * Fraction(1, 10) < 1 <= 10 * Fraction(1, 10) and 99 * Fraction(1, 100) < 1 <= 100 * Fraction(1, 100)
    print('ok')
