"""The numbers of G1 11.4: hide and seek on a map full of threads, the same game among fractions, and the castle again.

The theorem for complete metric spaces is @thm:baire-category in handbook G1, the one for locally compact Hausdorff spaces is
@thm:cplt-baire-lch, and the one about isolated points is @prop:cplt-countable-lch. A program can only check the moves of the game.
The theorem on limits of continuous functions is in Baire's thesis (1899). The tale tells it without a proof.
"""
from fractions import Fraction as F
from itertools import count, islice
from math import gcd, isqrt
from random import Random


def fractions():
    """The list of the fractions from 0 to 1: 0, 1, 1/2, 1/3, 2/3, 1/4, 3/4, 1/5 and so on."""
    yield F(0)
    yield F(1)
    for q in count(2):
        yield from (F(p, q) for p in range(1, q) if gcd(p, q) == 1)


LIST = list(islice(fractions(), 400))


def move(centre, r, across, thread, prefer=1):
    """Baire's rule: half a radius away from the thread, then a disc with a quarter of the radius.

    A thread is upright (across = 0) at the distance `thread` from the left edge, or lies (across = 1) at this height.
    If it goes through the centre, both sides are good, and `prefer` chooses one.
    """
    side = prefer if centre[across] == thread else 1 if centre[across] > thread else -1
    new = list(centre)
    new[across] += side * r / 2
    return tuple(new), r / 4


START = ((F(50), F(50)), F(40))  # centimetres on a map of one metre by one metre


def game(turns=5):
    """The geographers lay each thread through the middle of the disc, upright and lying by turns. Baire goes right, up, left, down."""
    rows, (centre, r) = [], START
    for n in range(turns):
        across, thread = n % 2, centre[n % 2]
        centre, r = move(centre, r, across, thread, 1 if n % 4 < 2 else -1)
        rows.append((n + 1, across, thread, centre, r))
    return rows


GAME = game()


def hunt(turns=4):
    """The same game among fractions on the road from 0 to 1, with the flags in the order of the list.

    Baire begins with the interval from 1/8 to 7/8. A flag outside the interval changes nothing. A flag in the middle sends him to the left.
    """
    rows, c, r = [], F(1, 2), F(3, 8)
    for q in LIST:
        if abs(q - c) <= r and len(rows) < turns:
            old = (c, r)
            (c, _), r = move((c, 0), r, 0, q, -1)
            rows.append((q, *old, c, r))
    return rows


HUNT = hunt()


if __name__ == '__main__':
    assert [(float(c[0]), float(c[1]), float(r)) for _, _, _, c, r in GAME] == [
        (70, 50, 10), (70, 55, 2.5), (68.75, 55, .625), (68.75, 54.6875, .15625), (68.828125, 54.6875, .0390625)]
    assert [float(t) for _, _, t, _, _ in GAME] == [50, 50, 70, 55, 68.75]

    # the rule is good against each thread: the new disc lies in the old one and does not touch the thread
    dice = Random(11)
    for _ in range(3000):
        c, r = (F(dice.randint(0, 999), 7), F(dice.randint(0, 999), 9)), F(dice.randint(1, 99), 5)
        across = dice.randint(0, 1)
        thread = c[across] if dice.random() < .3 else c[across] + r * F(dice.randint(-100, 100), 60)
        d, s = move(c, r, across, thread, dice.choice((-1, 1)))
        assert abs(d[0] - c[0]) + abs(d[1] - c[1]) + s < r  # one of the two is 0, so this is the distance of the centres
        assert abs(d[across] - thread) > s and s == r / 4

    # after ten threads the radius is less than half a thousandth of a millimetre
    ten = game(10)[-1]
    assert ten[4] == F(40, 4**10) and .00038 < float(ten[4]) * 10 < .0005

    # the place at the end of this game, if the pattern goes on: question 1
    x = F(50) + 20 * sum(F(-1, 16)**k for k in range(30))
    y = F(50) + 5 * sum(F(-1, 16)**k for k in range(30))
    assert abs(x - F(1170, 17)) < F(1, 10**30) and abs(y - F(930, 17)) < F(1, 10**30)
    assert round(1170 / 17, 2) == 68.82 and round(930 / 17, 2) == 54.71
    for _, across, thread, centre, r in game(40):
        assert (centre[0] - F(1170, 17))**2 + (centre[1] - F(930, 17))**2 < r**2
        assert (F(1170, 17), F(930, 17))[across] != thread

    # among fractions: the intervals miss the flags of the list one by one, up to the last flag that was needed
    assert [str(row[0]) for row in HUNT] == ['1/2', '1/3', '1/4', '3/11']
    for q, _, _, c, r in HUNT:
        assert all(abs(p - c) > r for p in LIST[:LIST.index(q) + 1])
    assert [str(q) for q in LIST[:7]] == ['0', '1', '1/2', '1/3', '2/3', '1/4', '3/4']

    # what door n of the castle sends away has no interval in it: each interval has a fraction (here some hundred intervals)
    for k in range(1, 200):
        a, wide = F(isqrt(2 * k * 10**8), 10**6) % 1, F(1, k)
        q = 2 * k
        assert a < F(int(a * q) + 1, q) < a + wide

    # question 3: the closed set without intervals that keeps half of the road. Step n takes out 2^(n-1) gaps of length 1/4^n.
    assert sum(2**(n - 1) * F(1, 4**n) for n in range(1, 60)) < F(1, 2)
    assert F(1, 2) - sum(2**(n - 1) * F(1, 4**n) for n in range(1, 60)) < F(1, 10**15)
    piece = F(1)
    for n in range(1, 30):  # each piece loses its gap in the middle, and the gap always fits
        assert piece > F(1, 4**n)
        piece = (piece - F(1, 4**n)) / 2
        assert piece < F(1, 2**n)

    # the posts 1, 1/2, 1/3, ...: each has a free interval around it, and 0 has none
    for n in range(1, 300):
        free = F(1, n * (n + 1))
        assert all(abs(F(1, m) - F(1, n)) >= free for m in range(1, 400) if m != n)
    print('ok')
