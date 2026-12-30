"""The spaces of G1 6.2: Fog Street with its lists of open districts, all lists for up to four points, the suburb and the light sleepers."""
from fractions import Fraction as F
from itertools import combinations

A, W = 'A', 'W'
FOG = [set(), {A, W}]                 # the indiscrete space with two points
PLATE = [set(), {A}, {A, W}]          # the Sierpinski space: Alfred has a district of his own
BOTH = [set(), {A}, {W}, {A, W}]      # the discrete space
LISTS = {'fog': FOG, 'plate': PLATE, 'both': BOTH}


def subsets(points):
    return [frozenset(c) for k in range(len(points) + 1) for c in combinations(points, k)]


def topologies(points):
    """All topologies on a finite set, by going through all families with the empty set and the whole set."""
    points = tuple(points)
    middle = [s for s in subsets(points) if 0 < len(s) < len(points)]
    for bits in range(2 ** len(middle)):
        family = {frozenset(), frozenset(points)} | {s for k, s in enumerate(middle) if bits >> k & 1}
        if all(a | b in family and a & b in family for a in family for b in family):
            yield family


def apart(opens, first, second):
    """Are there two open sets without a common point, one around each of the two sets?"""
    return any(first <= u and second <= v and not u & v for u in opens for v in opens)


def tests(opens):
    """The five tests of the ladder without T1 in the last two: T0, T1, Hausdorff, points from closed sets, closed sets from closed sets."""
    opens = [frozenset(u) for u in opens]
    points = frozenset().union(*opens)
    closed = [points - u for u in opens]
    pairs = [(x, y) for x in points for y in points if x != y]
    return (all(any((x in u) != (y in u) for u in opens) for x, y in pairs),
            all(any(x in u and y not in u for u in opens) for x, y in pairs),
            all(apart(opens, {x}, {y}) for x, y in pairs),
            all(apart(opens, {x}, c) for c in closed for x in points - c),
            all(apart(opens, c, d) for c in closed for d in closed if not c & d))


def step(opens):
    """The highest step of the ladder, where regular and normal contain T1: none, T0, T1, Hausdorff, regular, normal."""
    t0, t1, t2, point, sets = tests(opens)
    ladder = [t0, t1, t2, t1 and point, t1 and sets]
    assert ladder == sorted(ladder, reverse=True)  # each step contains the steps below it
    return ('none', 'T0', 'T1', 'Hausdorff', 'regular', 'normal')[sum(ladder)]


# The street of the light sleepers: the K-line. The sleepers live at 1, 1/2, 1/3 and so on, and the trombonist at 0.
EPS = F(3, 10)                             # an old interval around 0, without its sleepers, is the district of the trombonist
SLEEPER = F(1, 4)                          # a sleeper inside that interval
BED = (F(24, 100), F(26, 100))             # his own interval
COMMON = F(51, 200)                        # 0.255, a house in both districts


def is_sleeper(x):
    return x > 0 and x.numerator == 1


# The suburb: a district leaves out only finitely many houses.
OUT_1, OUT_2 = {2, 5}, {3, 7, 8}

if __name__ == '__main__':
    assert [step(LISTS[k]) for k in ('fog', 'plate', 'both')] == ['none', 'T0', 'normal']
    assert tests(FOG)[3:] == (True, True)  # with nothing to separate, Fog Street would pass both tests of closed sets
    # Of two men, T0 lets nobody choose which one is served: in the second list each district with Wilfred has Alfred too.
    assert all(A in u for u in PLATE if W in u) and not all(W in u for u in PLATE if A in u)
    found = {n: [step(t) for t in topologies(range(n))] for n in (1, 2, 3, 4)}
    assert [len(found[n]) for n in (1, 2, 3, 4)] == [1, 4, 29, 355]
    assert [sum(s != 'none' for s in found[n]) for n in (1, 2, 3, 4)] == [1, 3, 19, 219]
    assert all(set(found[n]) <= {'none', 'T0', 'normal'} for n in found)     # a finite space stops at T0, or reaches the top
    assert all(found[n].count('normal') == 1 for n in found)                 # and only the full list reaches it
    # T1 is the same as: each point is closed.
    for t in topologies(range(4)):
        assert tests(t)[1] == all(frozenset(range(4)) - {x} in t for x in range(4))

    # The district of the trombonist and the one of the sleeper at 1/4 meet.
    assert is_sleeper(SLEEPER) and SLEEPER < EPS and BED[0] < SLEEPER < BED[1]
    assert BED[0] < COMMON < BED[1] and -EPS < COMMON < EPS and not is_sleeper(COMMON)
    assert not (OUT_1 | OUT_2) & {1, 4, 6}
    print('ok')
