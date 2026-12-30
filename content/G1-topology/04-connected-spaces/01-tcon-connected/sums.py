"""The numbers and the small spaces of 4.1: all sets of a finite space are tried, and a road is walked by halving."""
from itertools import chain, combinations, product
from math import pi, sin

COLD, WARM, HOT = 20, 50, 80  # degrees of the tea water
CAKES = (5, 3)

# the lists of open sets in the story. H is the hall and C is the cupboard
CUPBOARD = ({'H', 'C'}, [set(), {'H'}, {'H', 'C'}])
TWO_ROOMS = ({'H', 'C'}, [set(), {'H'}, {'C'}, {'H', 'C'}])
THREE = ({1, 2, 3}, [set(), {1}, {3}, {1, 2}, {1, 3}, {1, 2, 3}])


def subsets(points):
    points = sorted(points)
    return [set(c) for c in chain.from_iterable(combinations(points, k) for k in range(len(points) + 1))]


def is_topology(points, opens):
    return set() in opens and points in opens and all(a | b in opens and a & b in opens for a in opens for b in opens)


def clopen(points, opens):
    return [a for a in subsets(points) if a in opens and points - a in opens]


def separations(points, opens):
    return [(a, points - a) for a in clopen(points, opens) if a and a != points]


def flag_maps(points, opens):
    """All continuous maps to two separate points: the red set and the blue set are both open."""
    points = sorted(points)
    maps = [dict(zip(points, colours, strict=True)) for colours in product('RB', repeat=len(points))]
    return [m for m in maps if all({p for p in points if m[p] == c} in opens for c in 'RB')]


def water(t):
    """The temperature at the time t from 0 to 1. It goes up, falls back a little when the lid is off, and goes up again."""
    return COLD + 60 * (t + .3 * (1 - t) * sin(3 * pi * t))


def halving(f, value, a, b, steps=50):
    """The end of the stretch: a place where f has the value. f(a) is below it and f(b) is above it."""
    for _ in range(steps):
        m = (a + b) / 2
        a, b = (m, b) if f(m) < value else (a, m)
    return a


if __name__ == '__main__':
    for points, opens in (CUPBOARD, TWO_ROOMS, THREE):
        assert is_topology(points, opens)
        # the three tests of the tale agree: no separation, only two clopen sets, only flags of one colour
        connected = not separations(points, opens)
        assert connected == (len(clopen(points, opens)) == 2) == all(len(set(m.values())) == 1 for m in flag_maps(points, opens))
    assert not separations(*CUPBOARD) and len(separations(*TWO_ROOMS)) == 2  # the same cut, written in two orders
    assert clopen(*THREE) == [set(), {3}, {1, 2}, {1, 2, 3}]
    # the three tests agree for each topology on three points
    count = 0
    middle = [s for s in subsets({1, 2, 3}) if s not in (set(), {1, 2, 3})]
    for r in range(len(middle) + 1):
        for some in combinations(middle, r):
            opens = [set(), {1, 2, 3}, *some]
            if is_topology({1, 2, 3}, opens):
                count += 1
                assert (not separations({1, 2, 3}, opens)) == all(len(set(m.values())) == 1 for m in flag_maps({1, 2, 3}, opens))
    assert count == 29  # the known number of topologies on three points
    # the water passes 50 degrees
    assert water(0) == COLD and abs(water(1) - HOT) < 1e-9
    assert water(.2) > water(.45) and all(water(i / 1000) < WARM for i in range(450))  # it falls back before it is warm
    t = halving(water, WARM, 0, 1)
    assert abs(water(t) - WARM) < 1e-9 and 0 < t < 1
    # the fractions can be cut at the square root of 2, because no fraction has the square 2 (a search for small ones)
    assert not any(p * p == 2 * q * q for q in range(1, 400) for p in range(1, 600))
    # a road without the point 1/2 is cut in two open parts: each point has room on its own side
    assert all(abs(x - .5) > 0 for x in (k / 1000 for k in range(1001) if k != 500))
    # The connected subsets of the line are the intervals, and a continuous image of a connected space is connected: handbook 4.1.
    print('ok')
