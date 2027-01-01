"""The numbers of D11 1.1: the supper with four guest couples, tried for all parties that are small enough."""
from collections import defaultdict
from itertools import combinations, product

# The people are named by their answers. The wife of the ticket seller and the ticket seller himself ("host") both have 4.
GUESTS = [(8, 0), (7, 1), (6, 2), (5, 3)]  # the couples of the card, each with the two answers
PEOPLE = [8, 0, 7, 1, 6, 2, 5, 3, 'wife', 'host']
CLINKS = {p: p if isinstance(p, int) else 4 for p in PEOPLE}


def partners(a, b):
    return {a, b} == {'wife', 'host'} or (a, b) in GUESTS or (b, a) in GUESTS


# One party that fits the card: two people clink if they are not a couple and their numbers add up to 9 or more.
# 4 and 4 would only be the host and his wife.
PARTY = [(a, b) for a, b in combinations(PEOPLE, 2) if not partners(a, b) and CLINKS[a] + CLINKS[b] >= 9]
PAIRS = 10 * 9 // 2 - 5  # pairs of people who may clink

# Two suppers with two guest couples in which the host hears 1, 2, 2, 3, 4. 0 is the host, 1 his wife, 2 and 3 a couple, 4 and 5 a couple.
SAME = {1: [(0, 4), (0, 5), (1, 5), (2, 4), (2, 5), (3, 4), (3, 5)], 3: [(0, 4), (0, 5), (1, 3), (1, 4), (1, 5), (2, 5), (3, 5)]}


def count(party, people):
    return [sum(p in pair for pair in party) for p in people]


def all_parties(couples):
    """Go through every party with so many guest couples. People 2i and 2i+1 are a couple, 0 is the host and 1 his wife.
    It gives a dictionary: the sorted answers of all but the host, and the set of numbers that the wife can have."""
    n = 2 * couples + 2
    pairs = [(a, b) for a, b in combinations(range(n), 2) if a // 2 != b // 2]
    found = defaultdict(set)
    for choice in product((0, 1), repeat=len(pairs)):
        count = [0] * n
        for (a, b), yes in zip(pairs, choice, strict=True):
            count[a] += yes
            count[b] += yes
        found[tuple(sorted(count[1:]))].add((count[1], count[0]))
    return found


def realizable(couples):
    """For larger parties: send the couple with the largest and the smallest number home, as in the tale, and give the number of the wife."""
    numbers, fallen = list(range(2 * couples + 1)), 0
    while len(numbers) > 1:
        numbers = [x - 1 for x in numbers[1:-1]]
        fallen += 1
    return numbers[0] + fallen


if __name__ == '__main__':
    assert PAIRS == 40 and 2 ** PAIRS == 1_099_511_627_776
    have = {p: sum(p in pair for pair in PARTY) for p in PEOPLE}
    assert have == CLINKS and len(PARTY) == 20 and sum(have.values()) == 40
    assert all(not partners(a, b) for a, b in PARTY)
    for couples in (1, 2):
        found = all_parties(couples)
        different = tuple(range(2 * couples + 1))
        assert found[different] == {(couples, couples)}  # the wife and the host
        if couples == 1:  # answer 3: what is left after three couples have gone home
            assert {w for w, _ in found[(0, 1, 1)]} == {0, 1}
        if couples == 2:
            print('answers 1, 2, 2, 3, 4: the wife can have', sorted({w for w, _ in found[(1, 2, 2, 3, 4)]}))
            assert {w for w, _ in found[(1, 2, 2, 3, 4)]} == {1, 2, 3, 4}
    for wife, party in SAME.items():
        have = count(party, range(6))
        assert have[1] == wife and sorted(have[1:]) == [1, 2, 2, 3, 4] and all(a // 2 != b // 2 for a, b in party)
    assert [realizable(c) for c in (1, 2, 3, 4)] == [1, 2, 3, 4]
    print('ok')
