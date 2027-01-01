"""The numbers of D11 4.3: who throws at whom, who stays dry, and the line with exactly two pegs."""
import random
from itertools import combinations, product
from math import comb, isclose, sqrt

# The places in steps on the floor of the hall.
FIVE = {'cat': (-10, 2), 'alice': (-5, 4), 'oliver': (-1, 3), 'abel': (0, 0), 'sailor': (2, 0)}
MOVED = FIVE | {'cat': (3, 0)}                        # Oliver carries the cat to the other side of the sailor
APART = {'P': (0, 0), 'Q': (1, 0), 'R': (6, 1), 'S': (8, 2), 'T': (7, 5)}     # the closest two are hit by nobody else
SIX = {'P': (0, 2), 'Q': (1, 1), 'R': (3, 6), 'S': (4, 6), 'T': (7, 0), 'U': (9, 0)}
PEGS = [(0, 0), (12, 0), (5, 9), (6, 0), (2.5, 4.5), (8.5, 4.5), (17 / 3, 3)]     # corners, middles of the sides, and the crossing of the middle lines


def square(p, q):
    return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2


def throws(place):
    """Each one throws at the nearest other one."""
    return {a: min((b for b in place if b != a), key=lambda b: square(place[a], place[b])) for a in place}


def dry(place):
    return set(place) - set(throws(place).values())


def closest(place):
    return min(combinations(place, 2), key=lambda p: square(place[p[0]], place[p[1]]))


def different(place):
    """All distances between two people are different."""
    d = [square(place[a], place[b]) for a, b in combinations(place, 2)]
    return len(set(d)) == len(d)


def turn(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


def lines(pegs):
    """All lines through two pegs or more, each as the sorted tuple of the numbers of its pegs."""
    return sorted({tuple(k for k in range(len(pegs)) if k in (i, j) or isclose(turn(pegs[i], pegs[j], pegs[k]), 0, abs_tol=1e-9))
                   for i, j in combinations(range(len(pegs)), 2)})


def away(pegs, line, k):
    """The distance of peg k from the line."""
    p, q = pegs[line[0]], pegs[line[1]]
    return abs(turn(p, q, pegs[k])) / sqrt(square(p, q))


def nearest_pair(pegs):
    """The shortest distance from a peg to a line that does not hold it: (distance, line, peg)."""
    return min((away(pegs, line, k), line, k) for line in lines(pegs) for k in range(len(pegs)) if k not in line)


if __name__ == '__main__':
    assert different(FIVE) and different(MOVED) and different(APART) and different(SIX)
    assert throws(FIVE) == {'cat': 'alice', 'alice': 'oliver', 'oliver': 'abel', 'abel': 'sailor', 'sailor': 'abel'}
    assert dry(FIVE) == {'cat'} and closest(FIVE) == ('abel', 'sailor')
    chain = ['cat', 'alice', 'oliver', 'abel', 'sailor']
    assert [square(FIVE[a], FIVE[b]) for a, b in zip(chain, chain[1:], strict=False)] == [29, 17, 10, 4]
    assert [round(sqrt(v), 1) for v in (29, 17, 10, 4)] == [5.4, 4.1, 3.2, 2.0]
    assert throws(MOVED) == {'cat': 'sailor', 'alice': 'oliver', 'oliver': 'abel', 'abel': 'sailor', 'sailor': 'cat'} and dry(MOVED) == {'alice'}
    assert dry(APART) and throws(APART)['P'] == 'Q' and throws(APART)['Q'] == 'P' and not {'P', 'Q'} & {throws(APART)[m] for m in 'RST'}
    near = [square(SIX[a], SIX[b]) for a, b in ('PQ', 'RS', 'TU')]
    assert max(near) == 4 and sorted(square(SIX[a], SIX[b]) for a, b in combinations(SIX, 2))[3] >= 25      # the pairs are far from each other
    assert dry(SIX) == set() and throws(SIX) == {'P': 'Q', 'Q': 'P', 'R': 'S', 'S': 'R', 'T': 'U', 'U': 'T'}

    rng = random.Random(3)
    for n in (3, 5, 7, 9):
        for _ in range(4000):
            place = {k: (rng.random(), rng.random()) for k in range(n)}
            assert dry(place)
            hit = throws(place)
            a, b = closest(place)
            assert hit[a] == b and hit[b] == a                  # the closest two hit each other
            # no ring of throws is longer than two: follow the throws, and the distances get shorter until two hit each other
            m = 0
            while hit[hit[m]] != m:
                assert square(place[hit[m]], place[hit[hit[m]]]) < square(place[m], place[hit[m]])
                m = hit[m]
            assert max(list(hit.values()).count(k) for k in place) <= 5
    # all wholes in a small square: each choice of three or five places with different distances leaves somebody dry
    grid = list(product(range(5), repeat=2))
    seen = 0
    for n in (3, 5):
        for points in combinations(grid, n):
            d = {square(p, q) for p, q in combinations(points, 2)}
            if len(d) == comb(n, 2):
                seen += 1
                assert dry(dict(enumerate(points)))
    assert seen > 1000, seen
    # equal distances: each of three can choose its right neighbour, and then nobody is dry
    tri = [(0, 0), (4, 0), (2, 2 * sqrt(3))]
    assert all(isclose(square(p, q), 16) for p, q in combinations(tri, 2))

    # the seven pegs
    found = lines(PEGS)
    assert len(found) == 9 and sorted(map(len, found)) == [2] * 3 + [3] * 6
    close = min(combinations(range(7), 2), key=lambda p: square(PEGS[p[0]], PEGS[p[1]]))
    assert any(set(close) < set(line) and len(line) == 3 for line in found)       # the two nearest pegs are on a line with three
    gap, line, peg = nearest_pair(PEGS)
    assert len(line) == 2
    print(found, close, round(gap, 2), line, peg)
    # the same for random sets of points of a small grid, where lines with three points and more are common
    for _ in range(1500):
        points = rng.sample(grid, rng.randint(3, 9))
        ls = lines(points)
        if len(ls) > 1:
            assert len(nearest_pair(points)[1]) == 2
    # the endless grid: the line through two points holds a third one, as far beyond the second as the first is before it
    for p, q in combinations(grid, 2):
        third = (2 * q[0] - p[0], 2 * q[1] - p[1])
        assert turn(p, q, third) == 0
    # and there is no shortest distance: a line to (1, n) passes the point (0, 1) at less than 1/n
    assert all(away([(0, 0), (1, n), (0, 1)], (0, 1), 2) < 1 / n for n in (10, 100, 1000))
    # a line with three pegs, a peg away from it: the near one of two pegs on one side is nearer to the slanted line
    for _ in range(2000):
        y, z, h = rng.uniform(0, 3), rng.uniform(3.1, 9), rng.uniform(.5, 5)
        assert away([(0, h), (z, 0), (y, 0)], (0, 1), 2) < h
