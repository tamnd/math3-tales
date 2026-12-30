"""The heaps of G1 1.5: overlaps of finitely many pieces, then unions. Oliver's three wishes, two strips and a walk, queues, the square in dictionary order."""
from fractions import Fraction
from itertools import chain, combinations


def subsets(xs):
    xs = sorted(xs)
    return [frozenset(c) for c in chain.from_iterable(combinations(xs, k) for k in range(len(xs) + 1))]


def overlaps(points, heap):
    """The first tray: overlaps of finitely many pieces. The overlap of no piece is the whole space."""
    out = {frozenset(points)}
    for piece in heap:
        out |= {u & frozenset(piece) for u in out}
    return out


def unions(pieces):
    """The second tray."""
    out = {frozenset()}
    for t in pieces:
        out |= {u | frozenset(t) for u in out}
    return out


def generated(points, heap):
    return unions(overlaps(points, heap))


def is_topology(points, opens):
    return frozenset() in opens and frozenset(points) in opens and all(a | b in opens and a & b in opens for a in opens for b in opens)


WISHES = ('AB', 'BC', 'CD')
NINE = ('', 'B', 'C', 'AB', 'BC', 'CD', 'ABC', 'BCD', 'ABCD')
BLUE_HALF, YELLOW_HALF = Fraction(1, 4), Fraction(1, 6)       # the strips round 0 on the wall reach so far to each side
WALK = [(Fraction(1, n), Fraction((-1) ** n, n)) for n in range(1, 13)]
STEPS = (5, 7)                                                # from this step on in the blue strip, in the yellow strip


def before(p, q):
    """Dictionary order on pairs: the page first, then the line."""
    return p[0] < q[0] or p[0] == q[0] and p[1] < q[1]


if __name__ == '__main__':
    assert overlaps('ABCD', WISHES) - set(map(frozenset, WISHES)) == {frozenset(x) for x in ('ABCD', 'B', 'C', '')}
    assert generated('ABCD', WISHES) == {frozenset(x) for x in NINE}
    # each heap on three houses gives a topology, and it is the smallest one with the heap in it
    small, towns = subsets('ABC'), []
    for some in subsets(range(1, 7)):
        towns.append({small[i] for i in some} | {small[0], small[7]})
    towns = [t for t in towns if is_topology('ABC', t)]
    assert len(towns) == 29
    for some in subsets(range(8)):
        heap = [small[i] for i in some]
        town = generated('ABC', heap)
        assert is_topology('ABC', town)
        around = [t for t in towns if set(heap) <= t]
        assert town == frozenset.intersection(*map(frozenset, around)) and town in around
    # the walk on the wall
    for i, half in enumerate((BLUE_HALF, YELLOW_HALF)):
        inside = [abs(p[i]) < half for p in WALK]
        assert all(inside[STEPS[i] - 1:]) and not inside[STEPS[i] - 2]
    # queues. In a finite queue each person is a district: "after the one before" and "before the one after" (handbook, section 1.5)
    queue = range(1, 7)
    rays = [frozenset(x for x in queue if x > a) for a in queue] + [frozenset(x for x in queue if x < a) for a in queue]
    assert generated(queue, rays) == set(subsets(queue))
    # the square: the steps (1/2 + 1/n, 0) are after (1/2, 1), and before each (1/2 + d, t) from some step on; (1/2, 0) has a district without them
    half = Fraction(1, 2)
    for n in range(2, 400):
        step = (half + Fraction(1, n), 0)
        assert step[0] <= 1 and before(step, (Fraction(3, 4), half)) == (n >= 4)
        assert before((half, 1), step) and not before(step, (half, half))
    for m in range(3, 100):
        assert before((half + Fraction(1, m + 1), 0), (half + Fraction(1, m), 0))
    # the answers: rays to the right only, and pieces with their end
    line = range(8)
    right = [frozenset(x for x in line if x > a) for a in line]
    assert generated(line, right) == {frozenset(line), frozenset()} | set(right)
    closed = [frozenset(x for x in line if x >= a) for a in line] + [frozenset(x for x in line if x <= a) for a in line]
    assert all(frozenset({x}) in overlaps(line, closed) for x in line)
    print('the heaps of 1.5 fit')
