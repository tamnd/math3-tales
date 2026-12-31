"""The numbers of P1 3.7: one fair number on the wheel, and the curve of the lamp ship read backwards."""
import runpy
from fractions import Fraction
from math import exp, log
from pathlib import Path
from random import Random

lamp = runpy.run_path(str(Path(__file__).parent.with_name('03-rv-distribution-functions') / 'sums.py'))
mail = runpy.run_path(str(Path(__file__).parent.with_name('05-rv-densities') / 'sums.py'))
BOOK, F, clock = lamp['BOOK'], lamp['F'], lamp['clock']
STAIR = [Fraction(n, 8) for n in (1, 4, 7, 8)]


def back(u):
    """The first time, in hours after 4.10, at which the curve of the lamp ship has the height u."""
    return max(4 * u - 1, 0)


def queue(u):
    """The first number of noon passengers at which the stair has the height u."""
    return next(k for k, h in enumerate(STAIR) if h >= u)


def gap(times):
    """The largest distance between the curve of these ships and the curve of the lamp ship."""
    xs, n = sorted(times), len(times)
    dots = sum(x == 0 for x in xs)
    best = abs(dots / n - .25)
    for i, x in enumerate(xs[dots:], dots):
        best = max(best, (i + 1) / n - float(F(x)), float(F(x)) - i / n)
    return best


rng = Random(37)
SHIPS = [back(rng.random()) for _ in range(200)]
MADE = [sum(x == 0 for x in SHIPS)] + [sum(k / 2 < x <= (k + 1) / 2 for x in SHIPS) for k in range(6)]


if __name__ == '__main__':
    assert [clock(back(Fraction(u))) for u in ('0.1', '0.25', '0.4', '0.5', '0.7', '0.95')] == ['4.10', '4.10', '4.46', '5.10', '5.58', '6.58']
    assert clock(Fraction(7, 10) * 3) == '6.16' and float(F(Fraction(3, 2))) == .625  # Oliver's first idea, and the middle of the three hours
    assert clock(back(Fraction(3, 4))) == '6.10' and clock(back(Fraction(9, 10))) == '6.46'
    assert BOOK == [50] + [25] * 6 and MADE == [55, 20, 18, 35, 29, 21, 22] and sum(MADE) == 200
    # the first time on a fine grid of minutes, and the switch of the two questions
    for i in range(1, 100):
        u = Fraction(i, 100)
        first = next(Fraction(m, 25) for m in range(-25, 101) if F(Fraction(m, 25)) >= u)
        assert first == back(u)
        assert all((back(u) <= Fraction(m, 20)) == (u <= F(Fraction(m, 20))) for m in range(-20, 81))
        assert all((queue(u) <= k) == (u <= STAIR[k]) for k in range(4))
    assert [round(float(F(x)), 2) for x in (1, 1.8, 2)] == [.5, .7, .75]
    # the largest gaps of many ships
    r = Random(37)
    assert [round(gap([back(r.random()) for _ in range(n)]), 3) for n in (200, 2000, 20000)] == [.045, .018, .004]
    # the noon queue: the lengths of the four pieces of the wheel, and the medians from 1 to 2
    many = [queue(Fraction(2 * i + 1, 1600)) for i in range(800)]
    assert [many.count(k) for k in range(4)] == [100, 300, 300, 100]
    assert queue(Fraction(1, 2)) == 1 and STAIR[1] == Fraction(1, 2) and 1 - STAIR[0] == Fraction(7, 8) and 1 - STAIR[1] == Fraction(1, 2)
    # from the ship back to the wheel
    r, G, low = Random(307), mail['F'], 0
    trips = []
    while len(trips) < 40000:  # a second way to make mail boats: throw a point under the hill
        x, y = r.uniform(-.5, .5), r.uniform(0, 1.5)
        if y <= mail['f'](x):
            trips.append(float(G(x)))
    assert all(abs(sum(g <= u for g in trips) / 40000 - u) < .01 for u in (.1, .3, .5, .8))
    late = [float(F(back(r.random()))) for _ in range(40000)]
    assert min(late) == .25 and abs(late.count(.25) / 40000 - .25) < .01 and not any(g <= .2 for g in late)
    # minus the logarithm, with 1 - u
    assert all(abs(1 - exp(-(-log(1 - u))) - u) < 1e-12 for u in (.1, .5, .9))
    # Think about it: the target, F(r) = r * r; the die
    assert Fraction(1, 2) ** 2 == Fraction(1, 4) and round(.5 ** .5, 2) == .71
    die = lambda u: next(k for k in range(1, 7) if Fraction(k, 6) >= u)
    assert die(Fraction(4, 10)) == 3 and die(Fraction(1, 2)) == 3 and [k for k in range(1, 7) if k >= 3 and 7 - k >= 3] == [3, 4]
    print('ok')
