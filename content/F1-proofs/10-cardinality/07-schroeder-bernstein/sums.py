"""The numbers of F1 10.7: two rows of houses, chains of keys and pairs. A house is a side ('E' or 'W') and a number."""
from fractions import Fraction
from math import gcd


def opens(house):
    """The house that the key hanging in this house opens."""
    side, n = house
    return ('W' if side == 'E' else 'E', 2 * n)


def opened_by(house):
    """The only house that has a key to this one, or None."""
    side, n = house
    return ('W' if side == 'E' else 'E', n // 2) if n % 2 == 0 else None


def chain(house, steps):
    row = [house]
    while len(row) < steps:
        row.append(opens(row[-1]))
    return row


def start(house):
    """The first house of the chain, or None for a ring."""
    first = house
    while opened_by(house) is not None:
        house = opened_by(house)
        if house == first:
            return None
    return house


def partner(n):
    """The partner in the west of the house n in the east."""
    first = start(('E', n))
    return opens(('E', n))[1] if first is None or first[0] == 'E' else opened_by(('E', n))[1]


PAIRS = [partner(n) for n in range(9)]
CHAINS = [chain(h, 5) for h in (('E', 1), ('W', 1), ('E', 3), ('W', 3))]

if __name__ == '__main__':
    assert opens(('E', 3)) == ('W', 6) and opens(('W', 0)) == ('E', 0)
    assert PAIRS == [0, 2, 1, 6, 8, 10, 3, 14, 4]
    assert [start(('E', n)) for n in range(9)] == [None, ('E', 1), ('W', 1), ('E', 3), ('E', 1), ('E', 5), ('W', 3), ('E', 7), ('W', 1)]
    assert CHAINS[0] == [('E', 1), ('W', 2), ('E', 4), ('W', 8), ('E', 16)] and CHAINS[1] == [('W', 1), ('E', 2), ('W', 4), ('E', 8), ('W', 16)]
    assert opened_by(('E', 12)) == ('W', 6) and opened_by(('W', 6)) == ('E', 3) and opened_by(('E', 3)) is None
    # a pairing: no house of the west twice, and none is left over
    found = [partner(n) for n in range(4000)]
    assert len(set(found)) == 4000 and set(range(1000)) <= set(found)
    # the ribbons
    assert [Fraction(x) / 2 + Fraction(1, 4) for x in (0, Fraction(1, 2), 1)] == [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)]
    # fractions as numbers 2^m 3^n
    assert 2 ** 2 * 3 ** 3 == 108 and 2 ** 1 * 3 ** 2 == 18 and 2 ** 5 * 3 ** 1 == 96
    codes = [2 ** m * 3 ** n for m in range(1, 40) for n in range(1, 40) if gcd(m, n) == 1]
    assert len(set(codes)) == len(codes)
    # a number and the fractions below it: 0.5 and 0.51 are parted by 101/200
    assert Fraction(1, 2) < Fraction(101, 200) < Fraction(51, 100)
    # exercises: keys to the next house, on both sides
    pair = {n: n + 1 if n % 2 == 0 else n - 1 for n in range(1000)}
    assert sorted(pair.values()) == list(range(1000)) and [pair[n] for n in range(4)] == [1, 0, 3, 2]
    # East 12: 12, W 6, E 3 begins in the east. East 10: W 5 begins in the west
    assert partner(12) == 24 and partner(10) == 5
    print('ok')
