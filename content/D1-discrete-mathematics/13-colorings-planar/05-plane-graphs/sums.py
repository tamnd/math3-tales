"""The numbers of D1 13.5: the pieces of water of a drawing, counted by a walk along the bridges."""
import runpy
from math import atan2, cos, pi, sin
from pathlib import Path

ONE = runpy.run_path(str(Path(__file__).parent.with_name('01-vertex-colorings') / 'sums.py'))
bucket, chart, spot, painter, ring = (ONE[k] for k in ('bucket', 'chart', 'spot', 'painter', 'ring'))


def pieces(dots, lines):
    """The number of pieces of a map."""
    left, n = set(dots), 0
    while left:
        row, n = [left.pop()], n + 1
        for a in row:
            for p, q in [*lines, *[(b, a) for a, b in lines]]:
                if p == a and q in left:
                    left.remove(q)
                    row.append(q)
    return n


def crossing(places, lines):
    def side(p, q, r):
        return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    for i, (a, b) in enumerate(lines):
        for c, d in lines[i + 1:]:
            if not {a, b} & {c, d}:
                a1, b1, c1, d1 = (places[k] for k in (a, b, c, d))
                if side(a1, b1, c1) * side(a1, b1, d1) < 0 and side(c1, d1, a1) * side(c1, d1, b1) < 0:
                    return True
    return False


def walks(places, lines):
    """The walks around the waters of a drawing with straight bridges and no crossing, one for each water of a map in one piece."""
    near = {}
    for a, b in lines:
        near.setdefault(a, []).append(b)
        near.setdefault(b, []).append(a)
    for a in near:
        near[a].sort(key=lambda b: atan2(places[b][1] - places[a][1], places[b][0] - places[a][0]))
    steps, found = {(a, b) for a in near for b in near[a]}, []
    while steps:
        start = step = min(steps)
        way = []
        while True:
            steps.discard(step)
            way.append(step[0])
            a, b = step
            row = near[b]
            step = (b, row[(row.index(a) + 1) % len(row)])
            if step == start:
                break
        found.append(way)
    return found


def waters(places, lines):
    """Each piece of the map has its own walk along the open sea, so the sea is counted once only."""
    assert not crossing(places, lines)
    alone = [d for d in places if not any(d in line for line in lines)]
    return len(walks(places, lines)) + len(alone) - pieces(places, lines) + 1


def count(places, lines):
    return len(places), len(lines), waters(places, lines)


# ---- the plan of twenty islands: ring of five, spokes, ring of ten, spokes, ring of five
def circle(r, turn, names, x=0, y=0, flat=1.0):
    return {d: (x + r * sin(2 * pi * i / 5 + turn), y - flat * r * cos(2 * pi * i / 5 + turn)) for i, d in enumerate(names)}


def plan(x=0, y=0, s=1.0, flat=1.0):
    return (circle(100 * s, 0, range(1, 6), x, y, flat) | circle(70 * s, 0, range(6, 11), x, y, flat)
            | circle(53 * s, pi / 5, range(11, 16), x, y, flat) | circle(27 * s, pi / 5, range(16, 21), x, y, flat))


TWENTY = plan()
THIRTY = ring(range(1, 6)) + [(i, i + 5) for i in range(1, 6)] + [(i + 5, i + 10) for i in range(1, 6)] + [(i + 10, i % 5 + 6) for i in range(1, 6)]
THIRTY += [(i + 10, i + 15) for i in range(1, 6)] + ring(range(16, 21))

# ---- the small plan that the storm takes apart
SMALL = dict(A=(0, 0), C=(90, 0), E=(90, 90), F=(0, 90), K=(170, 130))
BRIDGES = [('A', 'C'), ('C', 'E'), ('E', 'F'), ('F', 'A'), ('A', 'E'), ('E', 'K')]
STORM = ['AE', 'AC', 'K', 'C', 'A', 'E']  # two bridges of rings, then an end island each time

FOUR = dict(a=(0, 0), b=(100, 0), c=(50, 90), m=(50, 30))
CUBE = dict(a=(0, 0), b=(90, 0), c=(90, 90), d=(0, 90), e=(30, 30), f=(60, 30), g=(60, 60), h=(30, 60))
TWO = dict(a=(0, 0), b=(40, 0), c=(20, 40), d=(100, 0), e=(140, 0), f=(120, 40))

if __name__ == '__main__':
    assert count(TWENTY, THIRTY) == (20, 30, 12) and pieces(TWENTY, THIRTY) == 1
    assert [len(w) for w in walks(TWENTY, THIRTY)] == [5] * 12
    assert count(dict(a=(0, 0)), []) == (1, 0, 1) and count(dict(a=(0, 0), b=(1, 0)), [('a', 'b')]) == (2, 1, 1)
    three = {k: FOUR[k] for k in 'abc'}
    assert count(three, ring('abc')) == (3, 3, 2)
    assert count(FOUR, [*ring('abc'), ('a', 'm'), ('b', 'm'), ('c', 'm')]) == (4, 6, 4)
    cube = [*ring('abcd'), *ring('efgh'), ('a', 'e'), ('b', 'f'), ('c', 'g'), ('d', 'h')]
    assert count(CUBE, cube) == (8, 12, 6)
    # the storm
    places, lines, table = dict(SMALL), list(BRIDGES), [count(SMALL, BRIDGES)]
    assert sorted(len(w) for w in walks(SMALL, BRIDGES)) == [3, 3, 6]
    for what in STORM:
        if len(what) == 2:
            lines.remove(tuple(what))
        else:
            assert sum(what in line for line in lines) == 1  # an end island
            lines = [line for line in lines if what not in line]
            del places[what]
        table.append(count(places, lines))
        assert pieces(places, lines) == 1
    print(table)
    assert table == [(5, 6, 3), (5, 5, 2), (5, 4, 1), (4, 3, 1), (3, 2, 1), (2, 1, 1), (1, 0, 1)] and list(places) == ['F']
    assert all(a - b + c == 2 for a, b, c in table)
    # two pieces, and a crossing
    assert count(TWO, ring('abc') + ring('def')) == (6, 6, 3) and count(TWO, [*ring('abc'), *ring('def'), ('b', 'd')]) == (6, 7, 3)
    square = {k: CUBE[k] for k in 'abcd'}
    assert crossing(square, [*ring('abcd'), ('a', 'c'), ('b', 'd')])
    middle = square | dict(x=(45, 45))
    assert count(middle, [*ring('abcd'), *[(k, 'x') for k in 'abcd']]) == (5, 8, 5)
    # the football
    sides = 12 * 5 + 20 * 6
    assert sides == 180 and sides // 2 == 90 and sides // 3 == 60 and 60 - 90 + 32 == 2
    assert 10 - 15 + 7 == 2
    print('ok')
