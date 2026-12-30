"""The comb, the tea party of the flea and all small finite spaces of 4.5, by a program."""
from fractions import Fraction as F
from itertools import combinations

TEA = (2, 10, 100, 1000)  # the teeth 1/n in the table
FLEA = (F(0), F(1, 2))
RULER = F(1, 4)


def jump(n):
    """The distance through the air from the flea to the same height on the tooth 1/n."""
    return F(1, n)


def walk(n):
    """The way on foot: half a comb down, along the board, half a comb up."""
    return F(1, 2) + F(1, n) + F(1, 2)


def cut(n):
    """A number between the teeth 1/(n+1) and 1/n."""
    return (F(1, n) + F(1, n + 1)) / 2


def ribbon(n):
    """The pieces of the ribbon of 4.3 after n rounds of cutting."""
    todo = [(F(0), F(1))]
    for _ in range(n):
        todo = [half for a, b in todo for half in ((a, a + (b - a) / 3), (b - (b - a) / 3, b))]
    return todo


def topologies(points):
    """All lists of open sets on a few points, tried one after the other."""
    points = frozenset(points)
    middle = [frozenset(c) for k in range(1, len(points)) for c in combinations(sorted(points), k)]
    for bits in range(2 ** len(middle)):
        opens = {frozenset(), points} | {s for i, s in enumerate(middle) if bits >> i & 1}
        if all(a | b in opens and a & b in opens for a in opens for b in opens):
            yield opens


def connected(points, opens):
    return not any(o and o != points and points - o in opens for o in opens)


def smallest(x, opens):
    """The smallest open set round x."""
    return frozenset.intersection(*(o for o in opens if x in o))


def reach(x, inside, opens):
    """All places that a walk from x inside the set can reach, one step from a place to its smallest room or back."""
    found = {x}
    while more := {y for y in inside - found for z in found if y in smallest(z, opens) or z in smallest(y, opens)}:
        found |= more
    return found


THRESHOLD = {frozenset(o) for o in ('', 'A', 'B', 'AB', 'ABT')}  # two rooms A and B and the threshold T

if __name__ == '__main__':
    assert [float(jump(n)) for n in TEA] == [.5, .1, .01, .001]
    assert [float(walk(n)) for n in TEA] == [1.5, 1.1, 1.01, 1.001]
    assert [walk(n) / jump(n) for n in TEA] == [3, 11, 101, 1001] and all(walk(n) / jump(n) == n + 1 for n in range(1, 200))
    # The room with radius 1/4 round the flea: it does not touch the board, and it holds pieces of all teeth from 1/5 on.
    assert FLEA[1] - RULER > 0 and [n for n in range(1, 9) if F(1, n) < RULER] == [5, 6, 7, 8]
    # A cut between two teeth meets no tooth.
    assert all(F(1, n + 1) < cut(n) < F(1, n) and cut(n).numerator != 1 for n in range(1, 200))
    # Finite spaces: 1, 4, 29, 355 lists of open sets. In each the smallest room of a place can be walked, and connected is path-connected.
    counts = []
    for size in (1, 2, 3, 4):
        points = frozenset(range(size))
        every = list(topologies(points))
        whole = 0
        for opens in every:
            whole += connected(points, opens)
            assert connected(points, opens) == (reach(0, points, opens) == points)
            for x in points:
                room = smallest(x, opens)
                assert reach(x, room, opens) == room
                assert reach(x, points, opens) in opens
        counts.append((len(every), whole))
    assert counts == [(1, 1), (4, 3), (29, 19), (355, 233)], counts
    assert smallest('A', THRESHOLD) == {'A'} and smallest('T', THRESHOLD) == {'A', 'B', 'T'} and connected(frozenset('ABT'), THRESHOLD)
    # The theorems (components of open sets, connected and locally path-connected) are proved in handbook 4.5.
    print('ok')
