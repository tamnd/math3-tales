"""The numbers of D1 8.4. All heaps are listed and compared with the rules."""


def heaps(n, most=None):
    """All partitions of the number n, longest row first."""
    if n == 0:
        return [[]]
    return [[a, *rest] for a in range(min(n, most or n), 0, -1) for rest in heaps(n - a, a)]


def turn(heap):
    return [sum(row > j for row in heap) for j in range(heap[0])] if heap else []


def rule(n, k):
    """The number of heaps of n crates with k rows, with the rule of the tale."""
    if n < 0 or k < 0:
        return 0
    if n == 0 or k == 0:
        return int(n == k)
    return rule(n - 1, k - 1) + rule(n - k, k)


def hooks(heap):
    """The hooks of a heap that is its own mirror picture."""
    return [2 * (row - i) - 1 for i, row in enumerate(heap) if row > i]


def times(a, b):
    """The product of two series, up to the power 8."""
    return [sum(a[i] * b[m - i] for i in range(m + 1)) for m in range(9)]


HEAP = [5, 3, 3, 1]
TABLE = [[rule(n, k) for k in range(1, n + 1)] for n in range(1, 9)]
THREES = [h for h in heaps(8) if len(h) == 3]
MIRRORS = [h for h in heaps(8) if turn(h) == h]

if __name__ == '__main__':
    assert sum(HEAP) == 12 and turn(HEAP) == [4, 3, 3, 1, 1] and turn(turn(HEAP)) == HEAP
    # the rule of the boats is wrong for heaps
    assert [h for h in heaps(4) if len(h) == 2] == [[3, 1], [2, 2]] and 2 * rule(3, 2) + rule(3, 1) == 3
    # the table
    assert TABLE == [[1], [1, 1], [1, 1, 1], [1, 2, 1, 1], [1, 2, 2, 1, 1], [1, 3, 3, 2, 1, 1], [1, 3, 4, 3, 2, 1, 1], [1, 4, 5, 5, 3, 2, 1, 1]]
    assert [sum(r) for r in TABLE] == [1, 2, 3, 5, 7, 11, 15, 22]
    for n in range(15):
        assert all(rule(n, k) == sum(len(h) == k for h in heaps(n)) for k in range(16))
        assert all(turn(turn(h)) == h and sum(turn(h)) == n for h in heaps(n))
        for k in range(1, 9):
            assert sum(len(h) == k for h in heaps(n)) == sum(h[:1] == [k] for h in heaps(n))
            assert sum(len(h) <= k for h in heaps(n)) == sum(max(h, default=0) <= k for h in heaps(n))
        assert sum(turn(h) == h for h in heaps(n)) == sum(all(r % 2 for r in h) and len(set(h)) == len(h) for h in heaps(n))
    assert rule(8, 3) == 5 == rule(7, 2) + rule(5, 3) == 3 + 2
    assert THREES == [[6, 1, 1], [5, 2, 1], [4, 3, 1], [4, 2, 2], [3, 3, 2]] and [h[-1] for h in THREES] == [1, 1, 1, 2, 2]
    assert [turn(h) for h in THREES] == [[3, 1, 1, 1, 1, 1], [3, 2, 1, 1, 1], [3, 2, 2, 1], [3, 3, 1, 1], [3, 3, 2]]
    # the coins
    assert 1 + 4 + 5 == 10 == sum(max(h) <= 3 for h in heaps(8)) == sum(len(h) <= 3 for h in heaps(8))
    assert [sum(h.count(3) == t and max(h) <= 3 for h in heaps(8)) for t in range(3)] == [5, 3, 2]
    one, two, three = ([int(m % c == 0) for m in range(9)] for c in (1, 2, 3))
    assert times(times(one, two), three)[8] == 10
    # the heaps with a mirror
    assert MIRRORS == [[4, 2, 1, 1], [3, 3, 2]] and [hooks(h) for h in MIRRORS] == [[7, 1], [5, 3]]
    assert [h for h in heaps(8) if all(r % 2 for r in h) and len(set(h)) == len(h)] == [[7, 1], [5, 3]]
    # the questions
    assert turn([4, 2, 1]) == [3, 2, 1, 1] and rule(9, 3) == rule(8, 2) + rule(6, 3) == 4 + 3 == 7
    assert [h for h in heaps(9) if turn(h) == h] == [[5, 1, 1, 1, 1], [3, 3, 3]] and [hooks(h) for h in ([5, 1, 1, 1, 1], [3, 3, 3])] == [[9], [5, 3, 1]]
    print('D1 8.4: all sums are right')
