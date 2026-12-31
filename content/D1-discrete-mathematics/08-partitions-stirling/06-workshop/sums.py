"""The numbers of the workshop of D1 Chapter 8. Heaps are lists of rows, the longest first."""
from collections import Counter
from itertools import permutations, product
from math import comb


def heaps(n, most=None):
    if n == 0:
        yield ()
        return
    for a in range(min(n, most or n), 0, -1):
        for rest in heaps(n - a, a):
            yield (a, *rest)


def move(heap):
    """Take one coin from each row and lay them down as a new row."""
    return tuple(sorted([row - 1 for row in heap if row > 1] + [len(heap)], reverse=True))


def way(heap):
    """All heaps up to the first one that has been there before."""
    path = [heap]
    while move(path[-1]) not in path:
        path.append(move(path[-1]))
    return path


def rings(card):
    seen, out = set(), []
    for start in range(len(card)):
        ring = []
        while start not in seen:
            seen.add(start)
            ring.append(start + 1)
            start = card[start]
        if ring:
            out.append(tuple(ring))
    return out


def partitions(n):
    """All partitions of the people 1 to n into boats."""
    if n == 0:
        yield []
        return
    for smaller in partitions(n - 1):
        for i in range(len(smaller)):
            yield smaller[:i] + [smaller[i] + [n]] + smaller[i + 1:]
        yield smaller + [[n]]


STARTS = [(10,), (7, 3), (2,) * 5, (1,) * 10]
CARDS = (5, 2, 8, 1, 4, 7, 6, 3)
THROWS = Counter(tuple(sorted((w.count(b) for b in set(w)), reverse=True)) for w in product(range(3), repeat=4))
BUNS = [(h, THROWS[h], THROWS[h] // 3) for h in ((4,), (3, 1), (2, 2), (2, 1, 1))]

if __name__ == '__main__':
    # 1, ten coins
    rest = (4, 3, 2, 1)
    assert len(list(heaps(10))) == 42 and all(way(h)[-1] == rest for h in heaps(10)) and max(len(way(h)) - 1 for h in heaps(10)) == 12
    assert [len(way(h)) - 1 for h in STARTS] == [6, 8, 4, 7]
    assert way((7, 3)) == [(7, 3), (6, 2, 2), (5, 3, 1, 1), (4, 4, 2), (3, 3, 3, 1), (4, 2, 2, 2), (4, 3, 1, 1, 1), (5, 3, 2), rest]
    assert way((2,) * 5) == [(2,) * 5, (5, 1, 1, 1, 1, 1), (6, 4), (5, 3, 2), rest]
    # 2, eight cards
    assert rings([c - 1 for c in CARDS]) == [(1, 5, 4), (2,), (3, 8), (6, 7)]
    many, first = Counter(), Counter()
    for card in permutations(range(8)):
        r = rings(card)
        many[len(r)] += 1
        first[len(r[0])] += 1
    assert set(first.values()) == {5040} and len(first) == 8
    assert [many[k] for k in range(1, 9)] == [5040, 13068, 13132, 6769, 1960, 322, 28, 1] and sum(many.values()) == 40320
    assert [round(100 * many[k] / 40320, 1) for k in (1, 2, 3, 4)] == [12.5, 32.4, 32.6, 16.8] and round(100 * 2311 / 40320, 1) == 5.7
    assert 1960 + 322 + 28 + 1 == 2311
    mean = sum(k * v for k, v in many.items()) / 40320
    assert abs(mean - sum(1 / k for k in range(1, 9))) < 1e-12 and round(mean, 2) == 2.72
    # 3, buns and a die
    assert BUNS == [((4,), 3, 1), ((3, 1), 24, 8), ((2, 2), 18, 6), ((2, 1, 1), 36, 12)] and sum(b for _, b, _ in BUNS) == 81
    # puzzles
    assert sum(len(p) == 2 for p in partitions(5)) == 15 and 2**5 - 2 == 30
    assert sum(min(map(len, p)) > 1 for p in partitions(5)) == 11 == 1 + comb(5, 2)
    assert comb(10, 2) == 45
    assert sum(max(map(len, rings(c))) < 3 for c in permutations(range(4))) == 10 == 1 + 6 + 3
    assert sum(h[0] <= 3 for h in heaps(12)) == 19 and [sum(len(h) == k for h in heaps(12)) for k in (1, 2, 3)] == [1, 6, 12]
    three = [h for h in heaps(12) if len(h) == 3 and len(set(h)) == 3]
    assert len(three) == 7 == sum(len(h) == 3 for h in heaps(9))
    assert sorted((a - 2, b - 1, c) for a, b, c in three) == sorted(h for h in heaps(9) if len(h) == 3)
    assert not any(move(h) == h for h in heaps(8))
    assert way((8,)) == [(8,), (7, 1), (6, 2), (5, 2, 1), (4, 3, 1), (3, 3, 2), (3, 2, 2, 1), (4, 2, 1, 1)] and move((4, 2, 1, 1)) == (4, 3, 1)
    assert [n for n in range(1, 16) if any(move(h) == h for h in heaps(n))] == [1, 3, 6, 10, 15]
    assert comb(8, 3) == 56 and 6 * 5 * 4 * 3 == 360 and 2**5 - 1 == 31 == sum(len(p) == 2 for p in partitions(6))
    apart = [p for p in partitions(4) if not any(b[i + 1] - b[i] == 1 for b in p for i in range(len(b) - 1))]
    assert len(apart) == 5 == len(list(partitions(3)))
    assert sorted('|'.join(''.join(map(str, b)) for b in p) for p in apart) == ['13|24', '13|2|4', '14|2|3', '1|24|3', '1|2|3|4']
    assert [sum(len(p) == k for p in apart) for k in (2, 3, 4)] == [1, 3, 1] == [sum(len(p) == k for p in partitions(3)) for k in (1, 2, 3)]
    parts = {(n, k): sum(len(h) == k for h in heaps(n)) for n in range(1, 13) for k in range(1, 4)}
    assert parts[12, 3] == parts[11, 2] + parts[9, 3] == 5 + 7 and parts[12, 2] == 6
    assert move((3, 2, 1)) == (3, 2, 1)
    print('D1 8 workshop: all sums are right')
