"""The sums of T1 1.8: the units as a group, small clubs, cosets, the shuffle of 52 cards."""
from itertools import combinations
from math import gcd, prod


def units(n):
    return [a for a in range(1, n) if gcd(a, n) == 1]


def closed(s, n):
    return all(a * b % n in s for a in s for b in s)


def clubs(n):
    u = units(n)
    return [s for r in range(1, len(u) + 1) for s in combinations(u, r) if closed(s, n)]


def rows(h, n):
    """The cosets of the subgroup h in the units modulo n, h first."""
    out, seen = [], set()
    for a in units(n):
        if a not in seen:
            out.append([a * b % n for b in h])
            seen |= set(out[-1])
    return out


def order(a, n):
    k, x = 1, a % n
    while x != 1:
        x, k = x * a % n, k + 1
    return k


def shuffle(cards):
    """Cut in halves and let the cards fall in turn. The top card stays on top."""
    h = len(cards) // 2
    return [c for pair in zip(cards[:h], cards[h:], strict=True) for c in pair]


SMALL = (1, 3, 7, 9)
FIVE = (1, 3, 7, 9, 11)
WALK = [2 ** k % 51 for k in range(8)]

if __name__ == '__main__':
    assert units(20) == [1, 3, 7, 9, 11, 13, 17, 19]
    assert clubs(20) == [(1,), (1, 9), (1, 11), (1, 19), (1, 3, 7, 9), (1, 9, 11, 19), (1, 9, 13, 17), (1, 3, 7, 9, 11, 13, 17, 19)]
    assert [11 * a % 20 for a in SMALL] == [11, 13, 17, 19] and rows(SMALL, 20) == [[1, 3, 7, 9], [11, 13, 17, 19]]
    assert rows((1, 9), 20) == [[1, 9], [3, 7], [11, 19], [13, 17]]
    # each number undoes: 3 with 7, 13 with 17
    assert {a: b for a in units(20) for b in units(20) if a * b % 20 == 1} == {1: 1, 3: 7, 7: 3, 9: 9, 11: 11, 13: 17, 17: 13, 19: 19}
    assert 9 * 11 * 19 == 94 * 20 + 1 and prod(units(20)) % 20 == 1
    # the salt: 3 is the square of 10
    assert 10 * 10 % 97 == 3 and order(3, 97) == 48 and [pow(3, k, 97) for k in (16, 24, 48)] == [61, 96, 1]
    salt = {pow(3, k, 97) for k in range(48)}
    assert salt & {5 * a % 97 for a in salt} == set() and len(salt | {5 * a % 97 for a in salt}) == 96
    assert 61 * 62 == 3782 == 38 * 97 + 96 and pow(3, 8, 97) == 62 and all(16 % k == 0 or 24 % k == 0 for k in range(1, 48) if 48 % k == 0)
    # the cards
    deck = list(range(52))
    d = shuffle(deck)
    assert all(d[2 * k % 51 if k < 51 else 51] == k for k in deck)
    for _ in range(7):
        d = shuffle(d)
    assert d == deck and order(2, 51) == 8 and WALK == [1, 2, 4, 8, 16, 32, 13, 26] and len(units(51)) == 32 and 256 == 5 * 51 + 1
    assert [k for k in range(52) if d[k] == shuffle(d)[k]] == [0, 51]
    # two clubs of four at twenty
    assert all(a * a % 20 == 1 for a in (1, 9, 11, 19)) and [pow(3, k, 20) for k in range(4)] == [1, 3, 9, 7]
    assert [a for a in SMALL if a * a % 20 == 1] == [1, 9]
    name = {1: 1, 9: 5, 11: 7, 19: 11}
    assert all(name[a * b % 20] == name[a] * name[b] % 12 for a in name for b in name)
    assert units(12) == [1, 5, 7, 11] and all(a * a % 12 == 1 for a in units(12)) and [pow(2, k, 5) for k in range(4)] == [1, 2, 4, 3]
    assert max(order(a, 20) for a in units(20)) == 4
    # the questions
    assert units(9) == [1, 2, 4, 5, 7, 8] and clubs(9) == [(1,), (1, 8), (1, 4, 7), (1, 2, 4, 5, 7, 8)]
    assert order(3, 10) == 4 and [pow(3, k, 10) for k in range(4)] == [1, 3, 9, 7] and all(a * a % 8 == 1 for a in units(8))
    assert order(2, 7) == 3 and order(2, 11) == 10 and shuffle(shuffle(shuffle(list(range(8))))) == list(range(8))
    print('ok')
