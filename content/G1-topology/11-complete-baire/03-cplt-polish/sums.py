"""The numbers of G1 11.3: tickets, squares cut from a strip, and the intervals of the first floors.

That the irrational numbers between 0 and 1 are the tree of tickets, and that each Polish space is an image of the tree, are theorems
of handbook G1 11.3. Here we check the numbers of the tale, and the first floors of the intervals.
"""
from fractions import Fraction as F
from itertools import product
from math import isqrt, pi, sqrt


def ticket(x, floors=20):
    """The numbers of squares that one can cut from a strip with the sides 1 and x. For a fraction the list stops."""
    out = []
    while x and len(out) < floors:
        out.append(int(1 / x))
        x = 1 / x - out[-1]
    return out


def place(numbers, rest=0):
    """The number between 0 and 1 to which a list of numbers of squares belongs."""
    x = rest
    for a in reversed(numbers):
        x = 1 / (a + x)
    return x


def apart(s, t):
    """The distance of two tickets: 1 divided by 2 for each floor on which they go through the same doors."""
    n = 0
    while s[n] == t[n]:
        n += 1
    return F(1, 2**n)


def room(numbers):
    """The interval of all numbers whose ticket begins with these numbers. The ends are fractions and do not belong to it."""
    return tuple(sorted((place(numbers, F(0)), place(numbers, F(1)))))


BIG = 10**80
ROOT = F(isqrt(2 * BIG**2), BIG) - 1  # the square root of 2 without its 1, with 80 digits
HALF = F(isqrt(BIG**2 // 2), BIG)  # the square root of 1/2
GOLD = (F(isqrt(5 * BIG**2), BIG) - 1) / 2
PIECE = F('0.14159265358979323846264338327950288419716939937510582097494459230781640628620899')
TICKETS = {'root': ticket(ROOT, 12), 'half': ticket(HALF, 12), 'gold': ticket(GOLD, 12), 'piece': ticket(PIECE, 8)}
EIGHTHS = ticket(F(3, 8))


if __name__ == '__main__':
    assert TICKETS['root'] == [2] * 12
    assert TICKETS['half'] == [1] + [2] * 11
    assert TICKETS['gold'] == [1] * 12
    assert TICKETS['piece'][:4] == [7, 15, 1, 292]
    assert abs(float(PIECE) - (pi - 3)) < 1e-15 and round(float(ROOT), 4) == .4142 and round(float(HALF), 4) == .7071 and round(float(GOLD), 4) == .6180
    assert EIGHTHS == [2, 1, 2] and place(EIGHTHS, F(0)) == F(3, 8)
    assert ticket(F(355, 113) - 3) == [7, 16]
    assert ticket(F(3, 5)) == [1, 1, 2] and ticket(F(5, 13)) == [2, 1, 1, 2]
    # the strip that is left of 1 and sqrt(2) - 1 has the same shape: x = 1/(2 + x)
    x = sqrt(2) - 1
    assert abs(x - 1 / (2 + x)) < 1e-15 and abs((1 - 2 * x) / x - x) < 1e-15
    # each fraction stops, and no fraction takes more floors than its denominator says
    for q in range(2, 200):
        for p in range(1, q):
            t = ticket(F(p, q), 500)
            assert len(t) < 500 and place(t, F(0)) == F(p, q) and 2 ** ((len(t) - 1) / 2) <= q

    assert apart([3, 1, 4, 1], [3, 1, 5, 1]) == F(1, 4)
    assert apart([1, 1, 1], [2, 1, 1]) == apart([1, 1, 1], [9, 1, 1]) == 1
    assert apart([2] * 9 + [1], [2] * 9 + [7]) == F(1, 512)

    # the intervals of the first floors
    assert room([1]) == (F(1, 2), 1) and room([2]) == (F(1, 3), F(1, 2)) and room([3]) == (F(1, 4), F(1, 3))
    assert room([2, 1]) == (F(1, 3), F(2, 5)) and room([2, 2]) == (F(2, 5), F(3, 7)) and room([2, 3]) == (F(3, 7), F(4, 9))
    for k in range(1, 6):
        for s in product(range(1, 6), repeat=k):
            a, b = room(list(s))
            assert b - a <= F(1, 2**k)
            c, d = room(list(s[:-1])) if k > 1 else (0, 1)
            assert c <= a < b <= d and 2 * (b - a) <= d - c  # a door gets at most half of the interval
    lengths = [room([2] * k)[1] - room([2] * k)[0] for k in range(1, 6)]
    assert lengths[:3] == [F(1, 6), F(1, 35), F(1, 204)]
    # two tickets for one house in the guide that uses decimals
    assert sum(F(9, 10**k) for k in range(2, 60)) + F(4, 10) == F(1, 2) - F(1, 10**59)
    print('ok')
