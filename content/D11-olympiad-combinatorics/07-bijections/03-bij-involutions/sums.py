"""The numbers of 7.3: teams from four people, coins for even and odd teams, and who stays without a partner."""
from itertools import combinations, permutations
from math import comb

PEOPLE = 'AOPM'  # Alice, Oliver, the professor, the mirror cleaner
TALL = 'AOMP'  # from small to tall


def teams(people, most):
    return [frozenset(c) for k in range(most + 1) for c in combinations(people, k)]


def toggle(team, who='A'):
    """If who is in, send her out. If she is not in, let her in."""
    return team ^ {who}


def alone(people, most, who='A'):
    cards = set(teams(people, most))
    return [t for t in teams(people, most) if toggle(t, who) not in cards]


def coins(cards):
    return sum(1 if len(t) % 2 == 0 else -1 for t in cards)


def without_tallest(team):
    return team - {max(team, key=TALL.index)}


CARDS = teams(PEOPLE, 2)
ALONE = alone(PEOPLE, 2)
GUESTS = {t: sum(without_tallest(c) == t for c in CARDS if len(c) == 2) for t in CARDS if len(t) == 1}

if __name__ == '__main__':
    assert len(CARDS) == 11 and [sum(len(t) == k for t in CARDS) for k in range(3)] == [1, 4, 6] and coins(CARDS) == 1 - 4 + 6 == 3
    assert sorted(map(sorted, ALONE)) == [['M', 'O'], ['M', 'P'], ['O', 'P']]
    assert sum(len(t) % 2 == 0 for t in CARDS) == 7 and 20 + coins(CARDS) == 23
    assert [GUESTS[frozenset(w)] for w in 'AOMP'] == [3, 2, 1, 0]
    people = 'ABCDEFGHIJKL'
    for n in range(1, 9):
        for most in range(n + 1):
            cards = teams(people[:n], most)
            for who in people[:n]:
                left = alone(people[:n], most, who)
                danced = [t for t in cards if t not in left]
                assert all(toggle(toggle(t, who), who) == t and len(toggle(t, who)) % 2 != len(t) % 2 for t in danced)
                assert all(len(t) == most and who not in t for t in left) and coins(cards) == coins(left) == (-1) ** most * comb(n - 1, most)
    assert [coins(teams(PEOPLE, m)) for m in range(5)] == [1, -3, 3, -1, 0] and len(teams(PEOPLE, 4)) == 16
    big = teams(people, 4)
    assert [comb(12, k) for k in range(5)] == [1, 12, 66, 220, 495] and len(big) == 794 and coins(big) == 330 == comb(11, 4) == 11 * 10 * 9 * 8 // 24
    # nothing: the same pairs say nothing about the sum without signs, and a swap of two people does not change the sign
    assert len(CARDS) == 2 * 4 + 3
    swap = {'O': 'P', 'P': 'O'}
    assert all(len({swap.get(x, x) for x in t}) == len(t) for t in CARDS)
    # a guest with two of three things
    assert 1 - 2 + 1 == 0 and 1 - 3 + 3 - 1 == 0
    # no card on its own place, for four cards
    missed = [p for p in permutations(range(4)) if all(p[i] != i for i in range(4))]
    assert len(missed) == 9 == 24 - 24 + 12 - 4 + 1
    d = [sum(all(p[i] != i for i in range(n)) for p in permutations(range(n))) for n in range(7)]
    assert d == [1, 0, 1, 2, 9, 44, 265] and all(d[n] == (n - 1) * (d[n - 1] + d[n - 2]) for n in range(2, 7))
    # Think about it
    assert alone(PEOPLE, 2, 'O') and len(alone(PEOPLE, 2, 'O')) == 3 and coins(teams('ABCDE', 3)) == 1 - 5 + 10 - 10 == -4 == -comb(4, 3)
    print('7.3: all sums are right')
