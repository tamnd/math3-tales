"""The numbers of S5 1.5: a third of twelve animals, by number and by weight."""
from fractions import Fraction

ELEPHANTS, MICE, CHILDREN = 4, 8, 3
ALL = ELEPHANTS + MICE
WEIGHS = 4                                                   # one elephant weighs as much as four mice
HEAPS = [(3, 3), (1, 3), (0, 2)]                             # the heaps of Oliver: elephants, mice
ROWS = [(4, 0), (0, 4), (0, 4)]                              # the rows of Alice
FAIR = [(2, 0), (2, 0), (0, 8)]                              # the shares by weight
BUTTONS = {2: 6, 3: 4, 4: 3, 6: 2}


def count(share):
    return sum(share)


def weight(share):
    return share[0] * WEIGHS + share[1]                      # in mice


if __name__ == '__main__':
    assert ALL == 12 and Fraction(ALL, CHILDREN) == 4
    for shares in (HEAPS, ROWS, FAIR):
        assert len(shares) == CHILDREN and sum(e for e, _ in shares) == ELEPHANTS and sum(m for _, m in shares) == MICE
    assert [count(s) for s in HEAPS] == [6, 4, 2]
    assert [count(s) for s in ROWS] == [4, 4, 4] and [weight(s) for s in ROWS] == [16, 4, 4]
    assert sum(weight(s) for s in FAIR) == 24 and {weight(s) for s in FAIR} == {8} and [count(s) for s in FAIR] == [2, 2, 8]
    # no share of whole animals is a third by number and by weight at the same time for all three: each child would need 4 animals that weigh 8 mice
    assert not [e for e in range(5) if e * WEIGHS + 4 - e == 8]
    assert all(Fraction(1, n) * ALL == b for n, b in BUTTONS.items())
    assert Fraction(4, ALL) == Fraction(1, 3) and Fraction(6, ALL) == Fraction(1, 2)
    assert Fraction(6, 10) == Fraction(1, 2) + Fraction(1, 10)    # the loaves of Ahmes
    print('S5 1.5: the numbers are right')
