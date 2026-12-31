"""The numbers of D1 8.3. All dances are listed as permutations and sorted by their rings."""
from itertools import permutations, product
from math import factorial, lcm, prod

DANCE = {1: 4, 2: 7, 3: 1, 4: 3, 5: 8, 6: 6, 7: 2, 8: 5}


def rings(p):
    """The rings of a permutation, given as a dict. Each ring starts with its smallest number."""
    out, seen = [], set()
    for a in sorted(p):
        if a not in seen:
            ring = [a]
            while p[ring[-1]] != a:
                ring.append(p[ring[-1]])
            seen |= set(ring)
            out.append(ring)
    return out


def dances(n):
    return [dict(enumerate(p, 1)) for p in permutations(range(1, n + 1))]


def rule(n, k):
    if n == 0 or k == 0:
        return int(n == k)
    return (n - 1) * rule(n - 1, k) + rule(n - 1, k - 1)


def after(p, m):
    """Where each dancer stands after m beats."""
    place = {a: a for a in p}
    for _ in range(m):
        place = {a: p[b] for a, b in place.items()}
    return place


def shuffle(cards):
    half = len(cards) // 2
    return [c for pair in zip(cards[:half], cards[half:], strict=True) for c in pair]


TABLE = [[rule(n, k) for k in range(1, n + 1)] for n in range(1, 7)]
FOURS = [r[0] for r in map(rings, dances(4)) if len(r) == 1]

if __name__ == '__main__':
    assert rings(DANCE) == [[1, 4, 3], [2, 7], [5, 8], [6]] and sum(map(len, rings(DANCE))) == 8
    # four dancers
    kinds = [tuple(sorted(map(len, rings(p)), reverse=True)) for p in dances(4)]
    assert [kinds.count(k) for k in ((4,), (3, 1), (2, 2), (2, 1, 1), (1, 1, 1, 1))] == [6, 8, 3, 6, 1] and len(kinds) == 24 == 4 * 3 * 2 * 1
    assert 1 + 4 + 3 + 6 + 1 == 15 and 6 + 4 * 2 + 3 + 6 + 1 == 24 and len(FOURS) == 6
    # the triangle
    assert TABLE == [[1], [1, 1], [2, 3, 1], [6, 11, 6, 1], [24, 50, 35, 10, 1], [120, 274, 225, 85, 15, 1]]
    assert all(rule(n, k) == sum(len(rings(p)) == k for p in dances(n)) for n in range(1, 8) for k in range(1, n + 1))
    assert all(sum(rule(n, k) for k in range(n + 1)) == factorial(n) and rule(n, 1) == factorial(n - 1) for n in range(1, 9))
    assert 3 * 3 + 2 == 11 and 4 * 11 + 6 == 50 and 5 * 50 + 24 == 274
    # the ribbons
    for x, n in product(range(-3, 6), range(1, 7)):
        assert prod(x + i for i in range(n)) == sum(rule(n, k) * x**k for k in range(n + 1))
        assert prod(x - i for i in range(n)) == sum((-1) ** (n - k) * rule(n, k) * x**k for k in range(n + 1))
    assert 2 * 3 * 4 * 5 == 120 == 6 * 2 + 11 * 4 + 6 * 8 + 1 * 16 and (12, 44, 48, 16) == (6 * 2, 11 * 4, 6 * 8, 16)
    # the beats
    assert [after(DANCE, m)[1] for m in range(1, 7)] == [4, 3, 1, 4, 3, 1] and [after(DANCE, m)[2] for m in range(1, 7)] == [7, 2] * 3
    assert min(m for m in range(1, 50) if all(a == b for a, b in after(DANCE, m).items())) == 6 == lcm(3, 2, 2, 1)
    for n in range(1, 7):
        for p in dances(n):
            assert min(m for m in range(1, 200) if all(a == b for a, b in after(p, m).items())) == lcm(*map(len, rings(p)))
    # the cards
    eight = list(range(1, 9))
    assert shuffle(eight) == [1, 5, 2, 6, 3, 7, 4, 8] and shuffle(shuffle(eight)) == [1, 3, 5, 7, 2, 4, 6, 8] and shuffle(shuffle(shuffle(eight))) == eight
    where = {c: shuffle(eight).index(c) + 1 for c in eight}
    assert list(where.values()) == [1, 3, 5, 7, 2, 4, 6, 8] and rings(where) == [[1], [2, 3, 5], [4, 7, 6], [8]]
    deck = list(range(1, 53))
    lengths = sorted(map(len, rings({c: shuffle(deck).index(c) + 1 for c in deck})))
    assert lengths == [1, 1, 2] + [8] * 6 and lcm(*lengths) == 8 and 1 + 1 + 2 + 6 * 8 == 52
    # the questions
    q = {1: 3, 2: 5, 3: 6, 4: 4, 5: 2, 6: 1}
    assert rings(q) == [[1, 3, 6], [2, 5], [4]] and lcm(3, 2, 1) == 6 and rule(5, 1) == 24
    print('D1 8.3: all sums are right')
