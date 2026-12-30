"""The numbers of T1 7.1: two smooth wheels with 67 and 29 teeth, and the tower that their strips give."""
from fractions import Fraction as F
from math import floor, gcd

LONG, SHORT = 67, 29


def tower(x):
    """The floors of a fraction x: whole part, then 1 divided by the rest, until no rest is left."""
    floors = []
    while True:
        a = floor(x)
        floors.append(a)
        if x == a:
            return floors
        x = 1 / (x - a)


def value(floors):
    """Work upwards from the last floor."""
    x = F(floors[-1])
    for a in reversed(floors[:-1]):
        x = a + 1 / x
    return x


def divisions(a, b):
    """Euclid: the rows (what is measured, measure, how often, rest)."""
    rows = []
    while b:
        rows.append((a, b, a // b, a % b))
        a, b = b, a % b
    return rows


FLOORS = tower(F(LONG, SHORT))
ROWS = divisions(LONG, SHORT)

if __name__ == '__main__':
    assert FLOORS == [2, 3, 4, 2]
    assert ROWS == [(67, 29, 2, 9), (29, 9, 3, 2), (9, 2, 4, 1), (2, 1, 2, 0)]
    # from the bottom up: 1, 2, 9, 29, 67
    assert (4 * 2 + 1, 3 * 9 + 2, 2 * 29 + 9) == (9, 29, 67)
    # the squares fill the rectangle: 2, 3, 4 and 2 of them, 11 together
    assert sum(q * b * b for _, b, q, _ in ROWS) == 67 * 29 == 1943 and sum(FLOORS) == 11
    # the ratio stays with double lengths, the last bit doubles
    assert tower(F(134, 58)) == FLOORS and divisions(134, 58)[-1][1] == gcd(134, 58) == 2 and gcd(67, 29) == 1
    # the recipe
    assert [value(FLOORS[k:]) for k in range(4)] == [F(67, 29), F(29, 9), F(9, 2), 2]
    # negative number, a number below 1, two towers
    assert tower(F(-7, 3)) == [-3, 1, 2] and F(-7, 3) + 3 == F(2, 3) and tower(F(29, 67)) == [0, 2, 3, 4, 2]
    assert value([2, 3, 4, 1, 1]) == F(67, 29)
    # think about it
    assert tower(F(43, 19)) == [2, 3, 1, 4] and value([1, 2, 3, 4]) == F(43, 30) and tower(F(19, 43)) == [0, 2, 3, 1, 4]
    assert divisions(43, 19) == [(43, 19, 2, 5), (19, 5, 3, 4), (5, 4, 1, 1), (4, 1, 4, 0)]
    assert value([3, 4]) == F(13, 4) and value([2, 3, 4]) == F(30, 13) and value([5, 1]) == 6
    # general claims, checked for all a up to 60 and b up to 40
    for b in range(1, 41):
        for a in range(-20, 61):
            t = tower(F(a, b))
            assert value(t) == F(a, b) and all(q >= 1 for q in t[1:]) and (len(t) == 1 or t[-1] >= 2)
            assert value([*t[:-1], t[-1] - 1, 1]) == F(a, b)
            if a > 0:
                assert [r[2] for r in divisions(a, b)] == t and divisions(a, b)[-1][1] == gcd(a, b) and len(t) <= b + 1
    # exactly two towers: all lists with at most 4 floors and numbers up to 5 below the top floor
    seen = {}
    for a in range(1, 4):
        lists = [[a]]
        for _ in range(3):
            lists += [x + [q] for x in lists for q in range(1, 6) if x + [q] not in lists]
        for x in lists:
            seen.setdefault(value(x), []).append(x)
    assert max(map(len, seen.values())) == 2
    # why the roof of 67/29 cannot be 1, and the two towers of a whole number
    assert F(67, 29) - 1 == F(38, 29) > 1 and 2 + F(1, 1) == 3
    print('ok')
