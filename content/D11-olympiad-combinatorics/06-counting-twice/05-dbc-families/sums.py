"""The numbers of D11 6.5: teams of four people, queues, and books of teams in which no team lies inside another."""
from itertools import combinations, permutations
from math import comb, factorial

PEOPLE = 4
TEAMS = [frozenset(c) for k in range(1, PEOPLE + 1) for c in combinations(range(PEOPLE), k)]
QUEUES = list(permutations(range(PEOPLE)))
PAIRS = [t for t in TEAMS if len(t) == 2]
MIXED = [frozenset(t) for t in ((0,), (1, 2), (1, 3), (2, 3))]  # Alice alone, and the three pairs without her


def front(team, queue):
    """Do the members of the team hold the first places of the queue?"""
    return frozenset(queue[:len(team)]) == team


def sheet(book, n=PEOPLE):
    return [[int(front(t, q)) for q in permutations(range(n))] for t in book]


def price(k, n):
    """The queues of n people in which a given team of k stands in front."""
    return factorial(k) * factorial(n - k)


def books(teams, fits):
    """The sizes of all books in which any two teams fit together."""
    sizes, best = {}, 0

    def go(start, book):
        nonlocal best
        sizes[len(book)] = sizes.get(len(book), 0) + 1
        best = max(best, len(book))
        for i in range(start, len(teams)):
            if all(fits(teams[i], t) for t in book):
                go(i + 1, [*book, teams[i]])
    go(0, [])
    return best, sizes


if __name__ == '__main__':
    assert len(TEAMS) == 15 and len(QUEUES) == 24 and 2**15 == 32768
    assert [price(k, 4) for k in range(1, 5)] == [6, 4, 6, 24]
    assert all(sum(front(t, q) for q in QUEUES) == price(len(t), 4) for t in TEAMS)
    for q in QUEUES:  # in one queue the teams in front lie one inside the other
        inside = sorted((t for t in TEAMS if front(t, q)), key=len)
        assert [len(t) for t in inside] == [1, 2, 3, 4] and all(a < b for a, b in zip(inside, inside[1:], strict=False))

    best, sizes = books(TEAMS, lambda a, b: not (a <= b or b <= a))
    print('no team inside another:', best, sizes)
    assert best == 6 and sizes[6] == 1
    assert [sum(c) for c in zip(*sheet(PAIRS), strict=True)] == [1] * 24
    down = [sum(c) for c in zip(*sheet(MIXED), strict=True)]
    assert sum(down) == 18 == 6 + 3 * 4 and max(down) == 1 and down.count(0) == 6

    assert all(q[1] == 0 for q, c in zip(QUEUES, down, strict=True) if c == 0)  # Alice is second in the six free queues

    # Oliver's exchange: a team of three costs the three pairs in it.
    for k, left in ((1, 4), (2, 3), (3, 3), (4, 4)):
        for threes in combinations([t for t in TEAMS if len(t) == 3], k):
            assert k + sum(not any(p < t for t in threes) for p in PAIRS) == left

    assert [comb(n, n // 2) for n in range(2, 7)] == [2, 3, 6, 10, 20]
    assert all(min(price(k, n) for k in range(1, n + 1)) * comb(n, n // 2) == factorial(n) for n in range(2, 11))
    three = [frozenset(c) for k in range(1, 4) for c in combinations(range(3), k)]
    assert books(three, lambda a, b: not (a <= b or b <= a))[0] == 3

    share, _ = books(TEAMS, lambda a, b: bool(a & b))
    assert share == 8 == sum(0 in t for t in TEAMS)

    # Questions: five people; Alice and the other three; ten people with teams of at most three.
    assert [price(k, 5) for k in range(1, 6)] == [24, 12, 12, 24, 120] and 120 // 12 == 10
    five = [frozenset(c) for k in (2, 3) for c in combinations(range(5), k)]
    best, sizes = books(five, lambda a, b: not (a <= b or b <= a))
    assert best == 10 and sizes[10] == 2  # all pairs, or all teams of three, and no mixture
    pair = [frozenset((0,)), frozenset((1, 2, 3))]
    assert all(any(t <= b or b <= t for b in pair) for t in TEAMS)
    assert [factorial(10) // price(k, 10) for k in (1, 2, 3)] == [10, 45, 120]
    print('all sums agree')
