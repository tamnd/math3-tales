"""The numbers of N1 3.5: the restless lock, the hand on the book, the two halves of the fork, and the kitchen."""
from fractions import Fraction as F


def mark(n):
    return 3 + (-1)**n*(1 + F(1, n))


def rest(n):
    """The highest and the lowest mark from bell n on. Both come at once, because the even marks fall and the odd ones rise."""
    return max(mark(n), mark(n+1)), min(mark(n), mark(n+1))


def show(v):
    return f'{float(v):.3f}'


bells = (1, 2, 3, 4, 5, 6, 7, 8, 171, 172)
assert [show(mark(n)) for n in bells] == ['1.000', '4.500', '1.667', '4.250', '1.800', '4.167', '1.857', '4.125', '1.994', '4.006']
cover = (1, 3, 5, 7, 101, 173)
assert [show(rest(n)[0]) for n in cover] == ['4.500', '4.250', '4.167', '4.125', '4.010', '4.006']
assert [show(rest(n)[1]) for n in cover] == ['1.000', '1.667', '1.800', '1.857', '1.990', '1.994']
for n in range(1, 400):
    far = [mark(k) for k in range(n, n+200)]
    assert (max(far), min(far)) == rest(n) and rest(n+1)[0] <= rest(n)[0] and rest(n+1)[1] >= rest(n)[1]
    assert rest(n)[0] > 4 and rest(n)[1] < 2

# the kitchen: floor 8.3, funnel 4.2, and 1.86 of water under the ship
floor, funnel, keel = F(83, 10), F(42, 10), F(186, 100)
assert F(9, 2) + funnel == F(87, 10) > floor and mark(4) + funnel - floor == F(15, 100)
assert mark(173) > keel > 1 and F(9, 100) < floor - funnel - mark(174) < F(10, 100)
assert all(mark(n) != 3 for n in range(1, 1000))

# a finger above four, a finger below two
finger = F(1, 100)
over = [n for n in range(1, 1000) if mark(n) > 4 + finger]
assert over == list(range(2, 100, 2)) and mark(100) == 4 + finger
assert all(mark(n) > 4 - finger for n in range(2, 1000, 2)) and all(mark(n) > 2 - finger for n in range(101, 1000))
assert F(4, 1000) < mark(173) - (2 - finger) < F(5, 1000)


def hour(n):
    """The day after Saturday and the hour of bell n."""
    return (12 + n - 1)//24, (12 + n - 1) % 24


assert (hour(3), hour(4), hour(100)) == ((0, 14), (0, 15), (4, 15))
assert (hour(172), hour(173), hour(174)) == ((7, 15), (7, 16), (7, 17))
assert 65536//2 == 32768 and 32768//2 == 16384
