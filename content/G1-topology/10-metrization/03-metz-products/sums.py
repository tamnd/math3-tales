"""The numbers of G1 10.3: the two midnights in the palace, the cut, the weights, the walking lamp and the clerks."""
from fractions import Fraction as F
from itertools import product

ROOMS = (F(3), F(4, 10), F(0), F(8, 10), F(25, 10))   # how far the thing in rooms 1 to 5 was moved, in the unit of the room


def cut(d):
    """A ruler that never says more than 1."""
    return min(d, F(1))


def weight(n):
    return F(1, 2 ** n)


def parts(moves):
    return [weight(n) * cut(d) for n, d in enumerate(moves, 1)]


def rest(n):
    """The weight of all rooms after room n."""
    return weight(n)


def lamp(n, count):
    """Night n: only lamp n of the corridor burns."""
    return tuple(int(k == n) for k in range(1, count + 1))


def with_weights(x, y):
    return sum(weight(n) * abs(a - b) for n, (a, b) in enumerate(zip(x, y, strict=True), 1))


def without(x, y):
    """The greatest difference of all rooms, without weights."""
    return max(abs(a - b) for a, b in zip(x, y, strict=True))


if __name__ == '__main__':
    assert sum(ROOMS) == F('6.7')
    p = parts(ROOMS)
    assert [float(v) for v in p] == [.5, .1, 0, .05, .03125] and float(sum(p)) == .68125
    assert rest(5) == F(1, 32) and float(sum(p) + rest(5)) == .7125
    assert abs(1 - sum(weight(k) for k in range(1, 40)) - rest(39)) == 0
    # weights alone do not help: with the distance 4^n in room n, each part is 2^n
    assert all(weight(n) * 4 ** n == 2 ** n for n in range(1, 20))
    # the cut keeps the detour rule, on a grid of numbers, and the balls with a radius up to 1
    grid = [F(k, 10) for k in range(31)]
    assert all(cut(a + b) <= cut(a) + cut(b) for a in grid for b in grid)
    assert all((d < r) == (cut(d) < r) for d in grid for r in grid[1:11])
    # hand number 40
    assert weight(40) < F(1, 10 ** 12) and weight(39) > F(1, 10 ** 12)
    # first test: a wish of 0.1 in room 2 is kept by the ball with radius 0.025
    assert weight(2) * F(1, 10) == F(25, 1000)
    # second test: three rooms within 1/8 and all others free give a distance below 1/4
    assert rest(3) == F(1, 8) and sum(weight(k) for k in (1, 2, 3)) * F(1, 8) + rest(3) < F(1, 4)
    # equal in the first N rooms: at most 2^-N
    states = list(product((0, 1), repeat=8))
    for n in range(8):
        assert max(with_weights((0,) * 8, s) for s in states if not any(s[:n])) < rest(n) or n == 0
    # the walking lamp
    dark = (0,) * 12
    assert [with_weights(dark, lamp(n, 12)) for n in range(1, 5)] == [F(1, 2), F(1, 4), F(1, 8), F(1, 16)]
    assert all(without(dark, lamp(n, 12)) == 1 for n in range(1, 13))
    # five clerks with finitely many rooms each: a room that is on no slip can be lit without a complaint
    slips = [{F(1, 2)}, {F(1, 3), F(3, 4)}, {F(1, 5)}, {F(7, 8), F(1, 9)}, {F(2, 3)}]
    room = F(4, 10)
    assert not any(room in slip for slip in slips)
    # the ruler of a countable product is thm:metz-countable-product; the palace with too many rooms is prop:metz-uncountable-product
    print('ok')
