"""The numbers of D11 6.3: heads that one sees from the front of a queue, over all orders. Each queue is written from the front, with the heights 1 to n."""
from collections import Counter
from fractions import Fraction
from itertools import permutations


def seen(queue):
    """One stroke for each place whose head is taller than all heads in front of it."""
    return [int(all(h > g for g in queue[:i])) for i, h in enumerate(queue)]


def mean(n):
    return sum(Fraction(1, k) for k in range(1, n + 1))


ALL3, ALL4 = list(permutations(range(1, 4))), list(permutations(range(1, 5)))
SHEET3 = [list(r) for r in zip(*map(seen, ALL3), strict=True)]
SHEET4 = [list(r) for r in zip(*map(seen, ALL4), strict=True)]
OTHER3 = [[1, 1, 1, 1, 1, 1], [1, 1, 1, 0, 0, 0], [1, 1, 0, 0, 0, 0]]  # the same sums across, other sums down

if __name__ == '__main__':
    assert seen((1, 3, 2, 4)) == [1, 1, 0, 1]
    assert sorted(sum(seen(q)) for q in ALL3) == [1, 1, 2, 2, 2, 3] and [sum(r) for r in SHEET3] == [6, 3, 2] == [sum(r) for r in OTHER3]
    assert Fraction(11, 6) == mean(3) and [sum(c) for c in zip(*OTHER3, strict=True)] == [3, 3, 2, 1, 1, 1]
    assert [sum(r) for r in SHEET4] == [24, 12, 8, 6] and sum(map(sum, SHEET4)) == 50 and mean(4) == Fraction(50, 24) == Fraction(25, 12)
    assert Counter(sum(seen(q)) for q in ALL4) == {1: 6, 2: 11, 3: 6, 4: 1} and 6 + 2 * 11 + 3 * 6 + 4 == 50
    assert [sum(seen(q)[q.index(h)] for q in ALL4) for h in range(1, 5)] == [6, 8, 12, 24]  # rows of persons, from the shortest
    for k in range(1, 5):  # the first k walk round: in each group of k queues exactly one shows the head at place k
        for q in ALL4:
            assert sum(seen(q[i:k] + q[:i] + q[k:])[k - 1] for i in range(k)) == 1
    for n in range(1, 8):
        every = list(permutations(range(1, n + 1)))
        assert Fraction(sum(sum(seen(q)) for q in every), len(every)) == mean(n)
        assert sum(sum(h == i for i, h in enumerate(q, 1)) for q in every) == len(every)  # one person on average in the old place
    assert [round(float(mean(n)), 2) for n in (1, 2, 3, 4, 10, 100)] == [1, 1.5, 1.83, 2.08, 2.93, 5.19]
    assert mean(10) < 3 < mean(11)
    total, n = 0.0, 0
    while total < 10:
        n += 1
        total += 1 / n
    assert n == 12367
    # Question 1: how many stand in their old place. Question 2: front and back. Question 3: a taller one directly in front of a smaller one.
    assert Counter(sum(h == i for i, h in enumerate(q, 1)) for q in ALL4) == {0: 9, 1: 8, 2: 6, 4: 1}
    assert sum(sum(seen(q)) + sum(seen(q[::-1])) for q in ALL4) == 100
    assert sum(q[i] > q[i + 1] for q in ALL4 for i in range(3)) == 36
    print('all sums agree')
