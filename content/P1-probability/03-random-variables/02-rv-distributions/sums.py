"""The numbers of P1 3.2: two queues with one table, and what the two tables do not say."""
from fractions import Fraction
from itertools import product

EIGHTH = Fraction(1, 8)
CARDS = [0, 1, 1, 1, 2, 2, 2, 3]  # the cards of the baker, and the tickets in the tin
LAW = {k: Fraction(CARDS.count(k), 8) for k in range(4)}
WEEK = [(3, 1), (2, 2), (1, 2), (0, 1), (1, 1), (2, 0), (2, 1)]  # an invented week: passengers at noon and in the evening


def law(rule, stories, weight):
    """Move the weight of each story to its number."""
    out = {}
    for story in stories:
        out[rule(story)] = out.get(rule(story), 0) + weight(story)
    return out


if __name__ == '__main__':
    noon = list(product((0, 1), repeat=3))
    assert law(sum, noon, lambda s: EIGHTH) == LAW == {0: EIGHTH, 1: 3 * EIGHTH, 2: 3 * EIGHTH, 3: EIGHTH}
    assert law(lambda i: CARDS[i], range(8), lambda i: EIGHTH) == LAW
    assert sum(LAW.values()) == 1 and sum(p for k, p in LAW.items() if .5 < k <= 2.5) == Fraction(6, 8)
    # the empty cushions have the same law and are never as many as the passengers
    assert law(lambda s: 3 - sum(s), noon, lambda s: EIGHTH) == LAW
    assert all(sum(s) != 3 - sum(s) for s in noon)
    assert set(law(lambda s: 2 * sum(s), noon, lambda s: EIGHTH)) == {0, 2, 4, 6}
    # noon and evening equal, if they are independent: with the law, and by going through all 64 pairs
    equal = sum(p * p for p in LAW.values())
    assert equal == Fraction(20, 64) == Fraction(5, 16) == Fraction(sum(sum(s) == c for s in noon for c in CARDS), 64)
    assert sum(a == b for a, b in WEEK) == 2
    # Think about it: the washerwoman comes for the first time at noon number n
    first = {n: Fraction(1, 2) ** n for n in range(1, 60)}
    assert 1 - sum(first[n] for n in range(1, 5)) == Fraction(1, 16) and 1 - sum(first.values()) == Fraction(1, 2**59)
    # one minus a fair number: at most x has the chance x again, tried with 1000 equal steps
    steps = [Fraction(2 * i + 1, 2000) for i in range(1000)]
    assert all(sum(1 - u <= x for u in steps) == sum(u <= x for u in steps) == 1000 * x for x in (Fraction(1, 4), Fraction(7, 10)))
    # the history note: two throws of a bent coin
    for p in (Fraction(7, 10), Fraction(1, 5), Fraction(1, 2)):
        assert p * (1 - p) == (1 - p) * p and 2 * p * (1 - p) <= Fraction(1, 2)
    assert Fraction(7, 10) * Fraction(3, 10) == Fraction(21, 100)
    print('ok')
