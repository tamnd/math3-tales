"""The numbers of G1 11.5: strips along the diagonal, two charts of one road, four houses, x squared, and a chart for the number 5.

The theorems are in handbook G1 11.5: @prop:cplt-metric-uniform, @prop:cplt-group-uniform and @prop:cplt-metric-complete.
That each completely regular space has strips is cited there from Engelking, and the tale gives only the idea.
"""
from itertools import combinations, pairwise, product
from math import atan, degrees


def angle(x, y):
    """The distance of two houses with the telescope of tale 11.1, in degrees."""
    return abs(degrees(atan(x)) - degrees(atan(y)))


STEPS = {x: angle(x, x + 1) for x in (0, 1, 2, 5, 10, 100)}

HOUSES = (1, 2, 3, 4)
PAIRS = tuple(product(HOUSES, HOUSES))
DIAGONAL = frozenset((x, x) for x in HOUSES)
NEXT_DOOR = frozenset((x, y) for x, y in PAIRS if abs(x - y) <= 1)
BLOCKS = frozenset((x, y) for x, y in PAIRS if (x < 3) == (y < 3))


def turned(u):
    return frozenset((y, x) for x, y in u)


def twice(v):
    """All pairs that one reaches with two steps of v."""
    return frozenset((x, z) for (x, y), (w, z) in product(v, v) if y == w)


def good(e):
    """A filter on a finite set consists of all sets that contain its smallest member e. This tests the three rules for it."""
    return e >= DIAGONAL and turned(e) >= e and twice(e) <= e


def structures():
    """The smallest members of all uniform structures on the four houses."""
    rest = [p for p in PAIRS if p not in DIAGONAL]
    return [e for k in range(len(rest) + 1) for some in combinations(rest, k) if good(e := DIAGONAL | frozenset(some))]


def fives(n):
    """How many times the whole number n can be divided by 5."""
    k = 0
    while n % 5 == 0:
        n, k = n // 5, k + 1
    return k


WALK = (2, 7, 57, 182, 2057)  # the squares of these numbers come nearer and nearer to -1 in the chart for 5


if __name__ == '__main__':
    assert [round(STEPS[x], 1) for x in (0, 1, 2, 5)] == [45.0, 18.4, 8.1, 1.8]
    assert round(STEPS[10], 2) == .52 and round(STEPS[100], 4) == .0057
    # each strip of the telescope contains a strip of the ground: one kilometre is never more than 180/pi degrees
    for a in range(-300, 300, 7):
        for b in range(-300, 300, 11):
            assert angle(a / 10, b / 10) <= degrees(abs(a - b) / 10) + 1e-9

    # the four houses
    assert NEXT_DOOR >= DIAGONAL and turned(NEXT_DOOR) == NEXT_DOOR and (1, 3) in twice(NEXT_DOOR) and (1, 3) not in NEXT_DOOR
    assert not good(NEXT_DOOR) and good(BLOCKS) and twice(BLOCKS) == BLOCKS
    found = structures()
    assert len(found) == 15 and BLOCKS in found and DIAGONAL in found and frozenset(PAIRS) in found
    for e in found:  # each of them divides the houses into blocks, and the open sets are the unions of blocks
        rooms = {frozenset(y for y in HOUSES if (x, y) in e) for x in HOUSES}
        assert sum(len(r) for r in rooms) == 4

    # half of a strip: two steps, each shorter than 1/2, are together shorter than 1
    assert all(abs(a - c) < 10 for a in range(20) for b in range(20) for c in range(20) if abs(a - b) < 5 and abs(b - c) < 5)
    # a set of pairs that does not look like a strip and contains one
    assert all(abs(x - y) < 100 + abs(x) for x in range(-300, 300, 7) for y in range(-300, 300, 3) if abs(x - y) < 100)

    # x squared: the same step of 0.1 at three places
    assert [round((x + .1)**2 - x**2, 2) for x in (1, 10, 100)] == [.21, 2.01, 20.01]

    # the chart for 5
    assert fives(132 - 7) == 3 and fives(8 - 7) == 0
    assert [w * w + 1 for w in WALK] == [5, 50, 3250, 33125, 4231250]
    assert [fives(w * w + 1) for w in WALK] == [1, 2, 3, 4, 5]
    assert [fives(b - a) for a, b in pairwise(WALK)] == [1, 2, 3, 4]
    for a, b, c in product(range(0, 130, 5), range(0, 130), range(0, 130, 3)):  # here two steps of a strip stay in the same strip
        if (a - b) % 25 == 0 and (b - c) % 25 == 0:
            assert (a - c) % 25 == 0
    print('ok')
