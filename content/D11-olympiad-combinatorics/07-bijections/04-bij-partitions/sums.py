"""The numbers of D11 7.4: heaps of marbles, a machine that pushes equal heaps together, and its way back."""
from collections import Counter
from functools import cache


def ways(n, top=None):
    """All ways to put n marbles into heaps, the largest heap first."""
    top = n if top is None else top
    if n == 0:
        return [()]
    return [(k, *rest) for k in range(min(n, top), 0, -1) for rest in ways(n - k, k)]


def oliver(way, k=3):
    return all(heap % k for heap in way)


def alice(way, k=3):
    return all(times < k for times in Counter(way).values())


def pushes(way, k=3):
    """All ways that come from one push of k equal heaps."""
    found = []
    for heap, times in Counter(way).items():
        if times >= k:
            left = list(way)
            for _ in range(k):
                left.remove(heap)
            found.append(tuple(sorted([*left, heap * k], reverse=True)))
    return found


def cuts(way, k=3):
    """All ways that come from one cut of a heap into k equal heaps."""
    found = []
    for heap in {h for h in way if h % k == 0}:
        left = list(way)
        left.remove(heap)
        found.append(tuple(sorted([*left, *[heap // k] * k], reverse=True)))
    return found


@cache
def ends(way, k=3, move=pushes):
    """All ways in which the moves can stop, whatever the order of the moves is."""
    after = move(way, k)
    return frozenset().union(*(ends(w, k, move) for w in after)) if after else frozenset([way])


def end(way, k=3, move=pushes):
    (only,) = ends(way, k, move)
    return only


def family(heap, k=3):
    while heap % k == 0:
        heap //= k
    return heap


def trail(way, k=3, move=pushes):
    """One walk from a way to its end, always the largest heaps first."""
    steps = [way]
    while move(steps[-1], k):
        steps.append(max(move(steps[-1], k)))
    return steps


OLIVER = [w for w in ways(6) if oliver(w)]
ALICE = [w for w in ways(6) if alice(w)]
COUNTS = {n: (len(ways(n)), sum(map(oliver, ways(n))), sum(map(alice, ways(n)))) for n in range(1, 11)}
LAZY = {n: sum(3 not in w and 6 not in w for w in ways(n)) for n in range(1, 11)}
BIG = (5, 2, 2, 2, 2, 1, 1, 1)
NINE = (2, 2, 2, 1, 1, 1)
TWOS = {w: end(w, 2) for w in OLIVER}


if __name__ == '__main__':
    assert len(ways(6)) == 11
    assert OLIVER == [(5, 1), (4, 2), (4, 1, 1), (2, 2, 2), (2, 2, 1, 1), (2, 1, 1, 1, 1), (1,) * 6]
    assert ALICE == [(6,), (5, 1), (4, 2), (4, 1, 1), (3, 3), (3, 2, 1), (2, 2, 1, 1)]
    both_lists = set(OLIVER) & set(ALICE)
    assert both_lists == {(5, 1), (4, 2), (4, 1, 1), (2, 2, 1, 1)}
    # The machine on all seven ways, forwards and backwards.
    assert trail((2, 2, 2)) == [(2, 2, 2), (6,)]
    assert trail((2, 1, 1, 1, 1)) == [(2, 1, 1, 1, 1), (3, 2, 1)]
    assert trail((1,) * 6) == [(1,) * 6, (3, 1, 1, 1), (3, 3)]
    assert not alice((3, 1, 1, 1))
    assert all(end(w) == w for w in both_lists)
    assert [end(w) for w in OLIVER] == [(5, 1), (4, 2), (4, 1, 1), (6,), (2, 2, 1, 1), (3, 2, 1), (3, 3)]
    # Every order of the pushes and of the cuts ends in the same way, and the two walks undo each other.
    for n in range(1, 21):
        for w in ways(n):
            assert len(ends(w)) == 1 and len(ends(w, 3, cuts)) == 1
            weight = lambda v: Counter({f: sum(h for h in v if family(h) == f) for f in map(family, v)})
            assert weight(end(w)) == weight(w) == weight(end(w, 3, cuts))
            assert alice(end(w)) and oliver(end(w, 3, cuts))
            if oliver(w):
                assert end(end(w), 3, cuts) == w
            if alice(w):
                assert end(end(w, 3, cuts)) == w
    assert end(BIG) == (6, 5, 3, 2) and sum(BIG) == 16
    assert end((1,) * 9) == (9,) and len(trail((1,) * 9)) - 1 == 4
    assert sorted(pushes(NINE)) == [(3, 2, 2, 2), (6, 1, 1, 1)] and end(NINE) == (6, 3)
    assert [c[1:] for c in COUNTS.values()] == [(x, x) for x in (1, 2, 2, 4, 5, 7, 9, 13, 16, 22)]
    assert [c[0] for c in COUNTS.values()] == [1, 2, 3, 5, 7, 11, 15, 22, 30, 42]
    # A lazy rule, no heap of 3 and no heap of 6, agrees up to eight marbles and fails for nine.
    assert all(LAZY[n] == COUNTS[n][1] for n in range(1, 9)) and LAZY[9] == 17 and COUNTS[9][1] == 16
    # Pushing two equal heaps together loses the way back on Oliver's list.
    assert Counter(TWOS.values()) == {(4, 2): 6, (5, 1): 1}
    assert [w for w in ways(6) if alice(w, 2)] == [(6,), (5, 1), (4, 2), (3, 2, 1)]
    # Two and two, four and four: the same machine with another number.
    for k in (2, 4, 5):
        for n in range(1, 15):
            left, right = [w for w in ways(n) if oliver(w, k)], [w for w in ways(n) if alice(w, k)]
            assert sorted(end(w, k) for w in left) == sorted(right)
    assert sum(oliver(w, 2) for w in ways(6)) == 4 and sum(oliver(w, 4) for w in ways(6)) == 9
    # Think about it
    assert end((4, 4, 4, 1, 1, 1, 1)) == (12, 3, 1)
    assert end((9, 6, 1), 3, cuts) == (2, 2, 2) + (1,) * 10
    assert end((1,) * 14) == (9, 3, 1, 1)
    print('7.4: all sums are right')
