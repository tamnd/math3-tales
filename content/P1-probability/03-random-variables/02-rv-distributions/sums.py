"""Checks each number of P1 3.2: the noon list, the baker's cards, the soup with one ticket, with two and with the cat."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

NOONS = [''.join(c) for n in range(4) for c in combinations('WTG', n)]
CARDS = [0, 1, 1, 1, 2, 2, 2, 3]            # the baker draws one of them each afternoon


def law(values):
    values = list(values)
    return {k: F(n, len(values)) for k, n in sorted(Counter(values).items())}


NOON = law(len(n) for n in NOONS)
ONE = law(2 * x for x in CARDS)                      # one ticket for both queues
TWO = law(x + y for x, y in product(CARDS, CARDS))   # a ticket for each queue
CAT = law(x + (3 - x) for x in CARDS)                # the guests, and the cat eats what is left


def more(m, k): return sum(p for v, p in m.items() if v > k)


if __name__ == '__main__':
    assert NOON == law(CARDS) == {0: F(1, 8), 1: F(3, 8), 2: F(3, 8), 3: F(1, 8)}
    assert [800 * p for p in NOON.values()] == [100, 300, 300, 100]
    assert NOON == law(3 - x for x in CARDS) and all(3 - x != x for x in CARDS)
    assert ONE == {0: F(1, 8), 2: F(3, 8), 4: F(3, 8), 6: F(1, 8)}
    assert [64 * TWO[k] for k in range(7)] == [1, 6, 15, 20, 15, 6, 1] and CAT == {3: 1}
    assert (more(ONE, 3), more(TWO, 3), more(CAT, 3)) == (F(1, 2), F(22, 64), 0)
    # the first tickets of the grey roll in 3.1 and here
    assert [2 * t for t in (2, 1, 1, 3, 0, 2)] == [4, 2, 2, 6, 0, 4]
    # a question about the number alone
    assert NOON[2] + NOON[3] == F(1, 2)
    # puzzles
    die = range(1, 7)
    assert law(die) == law(7 - x for x in die) and all(x != 7 - x for x in die)
    assert sum(x == y for x, y in product(CARDS, CARDS)) == 20 and F(20, 64) == F(5, 16)
    seq = list(product('HT', repeat=10))
    first = [(s.index('H') + 1 if 'H' in s else 11, s.index('T') + 1 if 'T' in s else 11) for s in seq]
    assert all(a != b and 1 in (a, b) for a, b in first)
    assert F(sum(a >= 5 for a, _ in first), len(seq)) == F(1, 16) == F(sum(b >= 5 for _, b in first), len(seq))
    # the play: an even total has the chance one half with two tickets, and a three has 20/64
    assert sum(TWO[k] for k in (0, 2, 4, 6)) == F(1, 2) and TWO[3] == F(5, 16) and F(1, 2) ** 5 == F(1, 32) and round(1 / F(5, 16) ** 5) == 336
    # the card: with a coin that shows heads with the chance p, heads-tails and tails-heads weigh the same
    p = F(7, 10)
    assert p * (1 - p) == (1 - p) * p == F(21, 100)
    print('P1 3.2: all numbers agree')
