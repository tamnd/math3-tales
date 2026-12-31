"""The numbers of the workshop of F1 4: places between rings, the walk through eight boxes, the turned diagonal, the puzzles."""
from itertools import combinations, product
from math import cos, pi, sin

# rings as (x, y, rx, ry, turn in degrees)
ROUND = [(-38, -38, 100, 100, 0), (38, -38, 100, 100, 0), (38, 38, 100, 100, 0), (-38, 38, 100, 100, 0)]
OVAL = [(-56, 30, 119, 68, 135), (56, 30, 119, 68, 45), (0, 0, 112, 51, 135), (0, 0, 112, 51, 45)]
WALK = [(), (1,), (1, 2), (2,), (2, 3), (1, 2, 3), (1, 3), (3,)]
FOUR = {'A': 'B', 'B': 'AB', 'C': 'ACD', 'D': ''}


def inside(ring, x, y):
    """turn is the angle of the long side in degrees, against the clock on the page, where y goes down."""
    a, b, rx, ry, turn = ring
    c, s = cos(turn * pi / 180), sin(turn * pi / 180)
    u, v = (x - a) * c - (y - b) * s, (x - a) * s + (y - b) * c
    return (u / rx) ** 2 + (v / ry) ** 2 < 1


def places(rings, step=1):
    return {tuple(inside(r, x, y) for r in rings) for x in range(-190, 191, step) for y in range(-190, 191, step)}


def crossings(ring, other, n=3600):
    """The points where the border of a ring goes into the other ring or out of it."""
    a, b, rx, ry, turn = ring
    c, s = cos(turn * pi / 180), sin(turn * pi / 180)
    way = [(a + rx * cos(p) * c + ry * sin(p) * s, b - rx * cos(p) * s + ry * sin(p) * c) for p in (2 * pi * i / n for i in range(n + 1))]
    return [p for p, q in zip(way, way[1:], strict=False) if inside(other, *p) != inside(other, *q)]


def walks(n):
    """All walks through the parts of a set of n hats, one hat at a time, that begin with no hat and meet each part once."""
    def go(path):
        if len(path) == 2 ** n:
            yield path
            return
        for i in range(n):
            b = path[-1] ^ (1 << i)
            if b not in path:
                yield from go([*path, b])
    return list(go([0]))


if __name__ == '__main__':
    assert [len(places(ROUND[:k])) for k in (1, 2, 3, 4)] == [2, 4, 8, 14] and len(places(OVAL)) == 16
    assert set(product((True, False), repeat=4)) - places(ROUND) == {(True, False, True, False), (False, True, False, True)}
    assert [len(crossings(ROUND[3], r)) for r in ROUND[:3]] == [2, 2, 2] and len(crossings(OVAL[3], OVAL[2])) == 4
    most = [2]
    for k in range(1, 5):
        most.append(most[-1] + 2 * k)
    assert most == [2, 4, 8, 14, 22]
    # the walk with three hats
    assert len({*WALK}) == 8 and all(len({*a} ^ {*b}) == 1 for a, b in zip(WALK, WALK[1:] + WALK[:1], strict=True))
    ends = {n: {w[-1] for w in walks(n)} for n in (2, 3, 4)}
    assert all(bin(e).count('1') % 2 == 1 for v in ends.values() for e in v) and 0b111 in ends[3] and 0b11 not in ends[2] and 0b1111 not in ends[4]
    # the four lists
    new = ''.join(a for a in FOUR if a not in FOUR[a])
    assert new == 'AD' and new not in FOUR.values()
    # puzzle 1
    one, two = frozenset({1}), frozenset({2})
    a = {1, one, two}
    assert [1 in a, one in a, one <= a, 2 in a, frozenset({two}) <= a, two <= a] == [True, True, True, False, True, False]
    # puzzles 2, 3 and 6 with all parts of {0, 1, 2}
    parts = [frozenset(c) for k in range(4) for c in combinations(range(3), k)]

    def power(s):
        return {q for q in parts if q <= s}
    for x, y, z in product(parts, repeat=3):
        assert not (x | z == y | z and x & z == y & z) or x == y
        assert power(x) & power(y) == power(x & y) and power(x) | power(y) <= power(x | y)
        assert (set(product(x, y)) == set(product(y, x))) == (x == y or not x or not y)
        assert (power(x) | power(y) == power(x | y)) == (x <= y or y <= x)
    # puzzle 4 and 5
    assert [x for x in range(200) if all(x % n == 0 for n in range(1, 201))] == [0]
    assert {k for k in range(16) if 18 + 15 - k <= 30} == set(range(3, 16))
    assert 15 + 3 + 12 == 30 == 3 + 15 + 12 and (15 + 3, 3 + 12) == (18, 15) == (3 + 15, 15)
