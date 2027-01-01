"""The numbers of tale 9.6: six nails, red and blue string, and the corners with two colours."""
from itertools import combinations, product
from math import comb

# the board of Magnus: the red strings; all others are blue
RED = {(1, 6), (2, 5), (2, 6), (3, 4), (3, 5), (4, 5)}
HALVES = {(1, 2), (1, 3), (2, 3), (4, 5), (4, 6), (5, 6)}  # three against three
RING = {(1, 2), (2, 3), (3, 4), (4, 5), (1, 5)}  # five nails: the ring is red, the star is blue


def degree(red, v):
    return sum(v in p for p in red)


def corners(red, n):
    """The corners with a red and a blue string, at each nail."""
    return {v: degree(red, v) * (n - 1 - degree(red, v)) for v in range(1, n + 1)}


def same(red, n):
    """The triangles of one colour."""
    return [t for t in combinations(range(1, n + 1), 3) if sum(p in red for p in combinations(t, 2)) in (0, 3)]


def least(n):
    """What the count leaves: all triangles minus the largest possible number of mixed ones."""
    return comb(n, 3) - n * ((n - 1) ** 2 // 4) // 2


def around(n, steps):
    """Nails on a circle, red between those that are some number of steps apart."""
    return {(a, b) for a, b in combinations(range(1, n + 1), 2) if min(b - a, n - b + a) in steps}


SEVEN = {(1, 3), (1, 4), (1, 5), (2, 3), (2, 4), (2, 6), (3, 4), (5, 6), (5, 7), (6, 7)}

if __name__ == '__main__':
    assert comb(6, 2) == 15 and comb(6, 3) == 20
    assert same(RED, 6) == [(1, 2, 3), (1, 2, 4), (3, 4, 5)] and not any(6 in t for t in same(RED, 6))
    assert corners(RED, 6) == {1: 4, 2: 6, 3: 6, 4: 6, 5: 6, 6: 6} and sum(corners(RED, 6).values()) == 34 == 2 * 17
    assert [degree(RED, v) for v in range(1, 7)] == [1, 2, 2, 2, 3, 2]
    assert [r * (5 - r) for r in range(6)] == [0, 4, 6, 6, 4, 0]
    # all 32,768 boards: the count is right for each, and two is the least
    pairs, smallest = list(combinations(range(1, 7), 2)), 20
    for bits in product((0, 1), repeat=15):
        red = {p for p, b in zip(pairs, bits, strict=True) if b}
        k = len(same(red, 6))
        assert 2 * (20 - k) == sum(corners(red, 6).values())
        smallest = min(smallest, k)
    assert smallest == 2 == len(same(HALVES, 6)) and set(corners(HALVES, 6).values()) == {6}
    # the table for 5 to 9 nails, and a board for each line
    print([(n, comb(n, 3), (n - 1) ** 2 // 4, n * ((n - 1) ** 2 // 4) / 2, least(n)) for n in range(5, 10)])
    assert [least(n) for n in range(5, 10)] == [0, 2, 4, 8, 12]
    assert same(RING, 5) == [] and set(corners(RING, 5).values()) == {4}
    assert len(same(SEVEN, 7)) == 4
    assert len(same({p for p in combinations(range(1, 9), 2) if (p[0] <= 4) == (p[1] <= 4)}, 8)) == 8
    assert len(same(around(9, (1, 2)), 9)) == 12
    # the party: ten people, each knows exactly four
    assert comb(10, 3) == 120 and 10 * 4 * 5 // 2 == 100 and len(same(around(10, (1, 2)), 10)) == 20
    # question 1: one nail with five red strings; question 2: no nail has 1, 2 or 3 mixed corners
    star = {(1, v) for v in range(2, 7)}
    assert sum(corners(star, 6).values()) == 20 and len(same(star, 6)) == 10 == comb(5, 3)
    # seventeen people and three topics
    assert 16 == 3 * 5 + 1
