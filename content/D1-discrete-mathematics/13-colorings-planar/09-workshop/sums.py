"""The numbers of the workshop of D1 Chapter 13: the two maps of the play, the one-line drawing, the solids of peas, and the puzzles."""
import runpy
from collections import Counter
from itertools import combinations, permutations
from math import cos, hypot, pi, sin
from pathlib import Path

HERE = Path(__file__).parent


def of(folder, *names):
    module = runpy.run_path(str(HERE.with_name(folder) / 'sums.py'))
    return [module[k] for k in names]


FILL, LETTER, DARK, bucket, chart, spot, painter, greedy, least, ring = of(
    '01-vertex-colorings', 'FILL', 'LETTER', 'DARK', 'bucket', 'chart', 'spot', 'painter', 'greedy', 'least', 'ring')
TWENTY, THIRTY = of('05-plane-graphs', 'TWENTY', 'THIRTY')

# the two maps of the play; the places are the same in play.js
TREE = dict(places=dict(A=(170, 40), C=(60, 230), M=(150, 200), G=(250, 130), E=(390, 130), L=(470, 40), K=(490, 200), F=(580, 230)),
            lines=[('G', 'A'), ('G', 'M'), ('M', 'C'), ('G', 'E'), ('E', 'L'), ('E', 'K'), ('K', 'F')])
SIX = dict(places=dict(A=(230, 50), C=(410, 50), E=(500, 140), F=(410, 230), G=(230, 230), K=(140, 140)), lines=ring('ACEFGK'))
BAD, WORSE = 'ACMLFKEG', 'AFGCEK'

# corners, sticks, sides; sticks around a side, sticks at a corner
SOLIDS = {'tetrahedron': (4, 6, 4, 3, 3), 'cube': (8, 12, 6, 4, 3), 'octahedron': (6, 12, 8, 3, 4),
          'dodecahedron': (20, 30, 12, 5, 3), 'icosahedron': (12, 30, 20, 3, 5)}


def doodle(n=240):
    """Oliver's line, a closed curve on a sheet of 700 by 330."""
    turns = [2 * pi * i / n for i in range(n)]
    far = [.62 + .38 * cos(4 * t) + .07 * sin(t) for t in turns]
    return [(350 + 235 * r * cos(3 * t + .4) + 30 * cos(t), 165 + 140 * r * sin(3 * t + .4) + 8 * sin(2 * t)) for r, t in zip(far, turns, strict=True)]


def meets(line):
    """All crossings: the two stretches, how far along each one, and the point."""
    n, found = len(line), []
    for i, j in combinations(range(n), 2):
        if j - i < 2 or j - i == n - 1:
            continue
        (a, b), (c, d), (p, q), (r, s) = line[i], line[(i + 1) % n], line[j], line[(j + 1) % n]
        det = (c - a) * (s - q) - (d - b) * (r - p)
        if det:
            t, u = ((p - a) * (s - q) - (q - b) * (r - p)) / det, ((p - a) * (d - b) - (q - b) * (c - a)) / det
            if 0 <= t < 1 and 0 <= u < 1:
                found.append((i, t, j, u, (a + t * (c - a), b + t * (d - b))))
    return found


def crossings(line):
    return [m[4] for m in meets(line)]


def rings(line):
    """Follow the line with a finger; at a point where it has been before, a ring is closed and taken out."""
    on = {i: [] for i in range(len(line))}
    for i, t, j, u, p in meets(line):
        on[i].append((t, p))
        on[j].append((u, p))
    walk = [q for i, p in enumerate(line) for q in [p, *[c for _, c in sorted(on[i])]]]
    out, way = [], []
    for p in walk:
        if p in way:
            k = way.index(p)
            out.append(way[k:])
            del way[k:]
        way.append(p)
    return [*out, way]


def patches(line, w=700, h=330, step=5):
    """The patches of a closed line: the place with most room in each one, and whether a way out crosses the line an odd number of times."""
    edges = list(zip(line, [*line[1:], line[0]], strict=True))

    def room(x, y):
        out = 1e9
        for (a, b), (c, d) in edges:
            u = max(0, min(1, ((x - a) * (c - a) + (y - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2)))
            out = min(out, hypot(x - a - u * (c - a), y - b - u * (d - b)))
        return out
    free = {(x, y): r for x in range(0, w, step) for y in range(0, h, step) if (r := room(x, y)) > .75 * step}
    found = []
    while free:
        todo, seen = [next(iter(free))], {}
        while todo:
            x, y = todo.pop()
            if (x, y) in free:
                seen[x, y] = free.pop((x, y))
                todo += [(x + step, y), (x - step, y), (x, y + step), (x, y - step)]
        x, y = max(seen, key=seen.get)
        odd = sum((b > y) != (d > y) and x < a + (y - b) * (c - a) / (d - b) for (a, b), (c, d) in edges) % 2
        found.append((x, y, seen[x, y], odd))
    return found


def paintable(dots, lines, k):
    """A colouring with at most k colours, or nothing; the dots in turn, and a step back where nothing is free."""
    dots, near = list(dots), {d: [b if a == d else a for a, b in lines if d in (a, b)] for d in dots}

    def go(paint):
        if len(paint) == len(dots):
            return paint
        d = max((d for d in dots if d not in paint), key=lambda d: sum(n in paint for n in near[d]))
        tries = (go(paint | {d: c}) for c in range(1, k + 1) if all(paint.get(n) != c for n in near[d]))
        return next((t for t in tries if t), None)
    return go({})


def solid(name):
    """Corners in space and sticks; a stick joins two corners with the least distance."""
    g = (1 + 5 ** .5) / 2
    signs = [(a, b, c) for a in (1, -1) for b in (1, -1) for c in (1, -1)]

    def turn(x, y):
        return [t for _, b, c in signs[:4] for t in ((0, b * x, c * y), (b * x, c * y, 0), (c * y, 0, b * x))]
    at = {'tetrahedron': [t for t in signs if t[0] * t[1] * t[2] == 1], 'cube': signs,
          'octahedron': [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)],
          'icosahedron': turn(1, g), 'dodecahedron': signs + turn(1 / g, g)}[name]
    far = {(i, j): hypot(*(p - q for p, q in zip(at[i], at[j], strict=True))) for i, j in combinations(range(len(at)), 2)}
    return at, [e for e, d in far.items() if d < min(far.values()) + 1e-6]


def orders(one):
    dots = ''.join(one['places'])
    return Counter(max(greedy(o, one['lines']).values()) for o in permutations(dots))


if __name__ == '__main__':
    print('tree', orders(TREE), 'ring of six', orders(SIX), 'ring of four', orders(dict(places=dict.fromkeys('ACEF'), lines=ring('ACEF'))))
    assert least(TREE['places'], TREE['lines']) == least(SIX['places'], SIX['lines']) == 2
    print(greedy(BAD, TREE['lines']), [w for w in permutations('ACEFGK') if max(greedy(w, SIX['lines']).values()) == 3][:3])
    assert max(greedy(BAD, TREE['lines']).values()) == 4
    for v, e, f, p, q in SOLIDS.values():
        assert v - e + f == 2 and f * p == v * q == 2 * e
    assert {(p, q) for p in range(3, 60) for q in range(3, 60) if 2 * (p + q) > p * q} == {s[3:] for s in SOLIDS.values()}
    assert len(crossings(doodle())) == 8 and len(patches(doodle())) == 10
    assert len(rings(doodle())) == 3 and not any(crossings(r) for r in rings(doodle()))
    assert len(TWENTY) == 20 and paintable(TWENTY, THIRTY, 3) and not paintable(TWENTY, THIRTY, 2)
    for name, (v, e, _, _, q) in SOLIDS.items():
        at, sticks = solid(name)
        assert (len(at), len(sticks)) == (v, e) and all(sum(d in s for s in sticks) == q for d in range(v))
    print({n: next(k for k in range(1, 6) if paintable(range(len(solid(n)[0])), solid(n)[1], k)) for n in SOLIDS})
    # with rings in the map, six islands are enough for four buckets
    six = [('v', 'a'), ('v', 'b'), ('v', 'c'), ('b', 'p'), ('c', 'p'), ('c', 'q'), ('a', 'q')]
    print('six islands', least('vabcpq', six), max(greedy('apbqcv', six).values()), greedy('ACEFGKLM', TREE['lines']), greedy('AFGCEK', SIX['lines']))
    # puzzles
    star = [('m', d) for d in range(5)]
    assert {max(greedy(o, star).values()) for o in permutations(['m', *range(5)])} == {2}
    assert {a for v in range(4, 200, 2) for a in range(3 + v // 2) if 4 * a + 6 * (2 + v // 2 - a) == 3 * v} == {6}
    days = [[(10, t)] + [((t - 1 + j) % 9 + 1, (t - 1 - j) % 9 + 1) for j in range(1, 5)] for t in range(1, 10)]
    assert len({frozenset(r) for day in days for r in day}) == 45
    print(days[0], days[2])
    assert least(range(7), ring(range(7))) == 3
    assert 8 * 6 // 2 == 24 > 3 * 8 - 6 == 18
    print('ok')
