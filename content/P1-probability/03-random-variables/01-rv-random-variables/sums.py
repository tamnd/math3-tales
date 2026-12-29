"""Checks each number of P1 3.1: the eight noons, the three columns, the flag, the bell and the puzzles."""
from fractions import Fraction as F
from itertools import combinations, product

WHO = 'WTG'                       # the washerwoman, the piano tuner, the woman with the geese
SACKS = dict(W=2, T=3, G=4)
LATE = dict(W=0, T=5, G=10)       # minutes after noon
NOONS = [''.join(c) for n in range(4) for c in combinations(WHO, n)]


def X(noon): return len(noon)


def Y(noon): return sum(SACKS[p] for p in noon)


def Z(noon): return max((LATE[p] for p in noon), default=0)


def chance(rule):
    return F(sum(rule(n) for n in NOONS), len(NOONS))


def sees(rule):
    """True if somebody who sees only the flag knows the value of the rule."""
    return all(len({rule(n) for n in NOONS if X(n) % 2 == odd}) == 1 for odd in (0, 1))


if __name__ == '__main__':
    assert NOONS == ['', 'W', 'T', 'G', 'WT', 'WG', 'TG', 'WTG']
    assert [X(n) for n in NOONS] == [0, 1, 1, 1, 2, 2, 2, 3]
    assert [Y(n) for n in NOONS] == [0, 2, 3, 4, 5, 6, 7, 9]
    assert [Z(n) for n in NOONS] == [0, 0, 5, 10, 5, 10, 10, 10]
    # the heaps of the story
    assert chance(lambda n: X(n) == 2) == F(3, 8) and chance(lambda n: X(n) <= 1) == F(1, 2)
    assert [n for n in NOONS if Y(n) > 6] == ['TG', 'WTG'] and chance(lambda n: Y(n) > 6) == F(1, 4) and chance(lambda n: Y(n) <= 6) == F(3, 4)
    assert [n for n in NOONS if Z(n) <= 5] == ['', 'W', 'T', 'WT'] and chance(lambda n: Z(n) <= 5) == F(1, 2)
    # X, Y and Z are made of three numbers that are nought or one
    for a, b, c in product((0, 1), repeat=3):
        n = 'W' * a + 'T' * b + 'G' * c
        assert X(n) == a + b + c and Y(n) == 2 * a + 3 * b + 4 * c and Z(n) == max(0 * a, 5 * b, 10 * c)
    # the flag: four noons on each side; it knows odd and even, and nothing else
    assert [n for n in NOONS if X(n) % 2] == ['W', 'T', 'G', 'WTG'] and [n for n in NOONS if X(n) % 2 == 0] == ['', 'WT', 'WG', 'TG']
    assert not sees(X) and not sees(Y) and not sees(Z) and sees(lambda n: X(n) % 2) and not sees(lambda n: X(n) ** 2)
    assert sees(lambda n: (-1) ** X(n)) and sees(lambda n: 7)
    # Oliver on Monday: 2 people, and with the flag one stool for three people
    assert X('WTG') == 3 and X('WTG') % 2 == X('W') % 2 == 1
    # puzzles
    dice = list(product(range(1, 7), repeat=2))
    assert sum(max(d) <= 4 for d in dice) == 16 and F(16, 36) == F(4, 9) and sum(max(d) <= 3 for d in dice) == 9
    assert 16 - 9 == 7 == sum(max(d) == 4 for d in dice)
    D = [X(n) - (3 - X(n)) for n in NOONS]
    assert {d: F(D.count(d), 8) for d in D} == {-3: F(1, 8), -1: F(3, 8), 1: F(3, 8), 3: F(1, 8)}
    # the play
    assert [chance(r) * 8 for r in (lambda n: X(n) <= 1, lambda n: Y(n) > 6, lambda n: Z(n) == 5, lambda n: X(n) == 2 and Y(n) <= 5)] == [4, 2, 2, 1]
    print('P1 3.1: all numbers agree')
