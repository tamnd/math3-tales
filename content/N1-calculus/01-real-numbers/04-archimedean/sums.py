"""The numbers of N1 1.4: the steps of the cat, the bet for 1/n, the tar on the rope."""
from fractions import Fraction as F
from math import floor

GATE = 2 ** .5  # in lengths; one length is 100 metres
STEP = F(1, 400)  # 25 centimetres
TAR = (F(711, 1000), F(714, 1000))


def steps_past(way, step):
    """The first n with n * step > way."""
    n = floor(way / step)
    while n * step <= way:
        n += 1
    return n


def first_below(eps):
    n = 1
    while F(1, n) >= eps:
        n += 1
    return n


def fraction_between(x, y):
    """The first print beyond x, with steps 1/n shorter than the gap."""
    n = first_below(y - x)
    return F(floor(n * x) + 1, n), n


if __name__ == '__main__':
    metres = 100 * GATE
    assert [steps_past(metres, s) for s in (.25, .1, .01, .001)] == [566, 1415, 14143, 141422]
    assert 565 * .25 == 141.25 and 566 * .25 == 141.5
    # the place nobody passes, tried at 100 metres
    assert 400 * .25 == 100 and 399 * .25 == 99.75 and 400 * .25 > 99.75 and 401 * .25 > 100
    # halving
    total, piece = F(0), F(1)
    for _ in range(50):
        piece /= 2
        total += piece
        assert total == 1 - piece < 1
    # the bet
    assert [first_below(F(e)) for e in ('0.3', '0.01', '0.003')] == [4, 101, 334]
    assert F(1, 333) > F(3, 1000) > F(1, 334)
    assert first_below(F('0.3')) == 4
    # the walkers: t against 1000, and 1/t against 1/1000, at times after 1000
    assert all(u > 1000 and 0 < F(1, u) < F(1, 1000) for u in range(1001, 1200))
    # whole part
    assert floor(2.7) == 2 and floor(-2.7) == -3 and floor(5) == 5 and floor(141.42 / .25) == 565
    # the tar, there and back
    assert STEP < TAR[1] - TAR[0]
    there = [n for n in range(566) if TAR[0] < n * STEP < TAR[1]]
    back = [n for n in range(566) if TAR[0] < GATE - n * STEP < TAR[1]]
    assert there == [285] and back == [281]
    print([float(n * STEP * 100) for n in (284, 285, 286)], [round(100 * GATE - n * .25, 2) for n in (280, 281, 282)])
    assert fraction_between(F(71, 100), F(74, 100)) == (F(25, 34), 34)
    assert fraction_between(F(1, 5), F(1, 4)) == (F(5, 21), 21) and F(1, 5) < F(5, 21) < F(1, 4)
    assert first_below(F('0.0007')) == 1429
    print('ok')
