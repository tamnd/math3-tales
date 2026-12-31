"""The numbers of D1 4.2: a hundred pigeons in nine holes, averages, and ten bags in a ring."""
from itertools import permutations, product
from math import ceil

M, N = 100, 9
EVEN = [12] + [11] * 8
NIGHT = [14, 12, 9, 13, 12, 12, 13, 8, 7]
ALONE = [0, 0, 0, 100, 0, 0, 0, 0, 0]
ONE_LOW = [12] * 8 + [4]
CASES = [(10, 3), (10, 9), (99, 9), (100, 9), (100, 12)]
RING = [10, 1, 4, 9, 5, 3, 7, 8, 2, 6]
PARCELS = [2.5, 4.0, 3.1]


def threes(ring):
    return [ring[i] + ring[(i + 1) % len(ring)] + ring[(i + 2) % len(ring)] for i in range(len(ring))]


def above(row):
    return sum(x * len(row) > sum(row) for x in row)


def best_ring(limit):
    """Is there an order of the bags 1 to 10 in which no three neighbours weigh more than limit?"""
    def grow(ring, left):
        if len(ring) >= 3 and sum(ring[-3:]) > limit:
            return False
        if not left:
            return max(threes(ring)) <= limit
        return any(grow([*ring, x], left - {x}) for x in left)
    return grow([10], frozenset(range(1, 10)))


if __name__ == '__main__':
    assert 9 * 11 == 99 and M == 11 * N + 1 and round(M / N, 2) == 11.11
    assert [ceil(m / n) for m, n in CASES] == [4, 2, 11, 12, 9]
    assert [round(m / n, 2) for m, n in CASES] == [3.33, 1.11, 11, 11.11, 8.33]
    assert all(sum(r) == 100 and len(r) == 9 for r in (EVEN, NIGHT, ALONE, ONE_LOW))
    assert max(EVEN) == 12 and max(NIGHT) == 14
    assert [above(r) for r in (EVEN, NIGHT, ALONE, ONE_LOW)] == [1, 6, 1, 8]
    assert sum(max(0, x - 12) for x in NIGHT) == 4 and [k + 1 for k, x in enumerate(NIGHT) if x > 12] == [1, 4, 7]
    # the rule on small walls, all ways: m pigeons in n holes, and the promise is reached by some way
    for n in range(1, 5):
        for m in range(1, 7):
            most = [max(w.count(h) for h in range(n)) for w in product(range(n), repeat=m)]
            assert min(most) == ceil(m / n)
    assert abs(sum(PARCELS) / 3 - 3.2) < 1e-9 and max(PARCELS) >= 3.2 and min(PARCELS) <= 3.2
    # the ring
    assert sorted(RING) == list(range(1, 11)) and sum(RING) == 55 and sum(threes(RING)) == 165
    assert threes(RING) == [15, 14, 18, 17, 15, 18, 17, 16, 18, 17] and max(threes(RING)) == 18
    assert not best_ring(17) and best_ring(18)
    assert 5 * 17 + 5 * 16 == 165
    # the questions: 30 children and 7 days; five numbers with the average 20; a ring of 1 to 5 with two neighbours
    assert ceil(30 / 7) == 5 and 4 * 7 == 28 and 7 * 4 + 1 == 29
    pairs = min(max(p[i] + p[(i + 1) % 5] for i in range(5)) for p in permutations(range(1, 6)))
    assert pairs == 7 and 2 * 15 / 5 == 6
    print('ok')
