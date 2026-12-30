"""The sums of the workshop of G1 Chapter 3: four rings and a pair of scissors, a letter on four boards, a round sheet round an orange, and the puzzles."""
from itertools import combinations, product
from math import cos, pi, sin

SIZE = 5
HOME = (3, 3)
WORLDS = ('cylinder', 'moebius', 'torus', 'klein')
MOVES = {'right': (0, 1), 'left': (0, -1), 'up': (-1, 0), 'down': (1, 0)}
# ring: (half turns before the glue, rows of the sheet, rows after which the scissors go)
CUTS = {'plain': (0, 6, (3,)), 'middle': (1, 6, (3,)), 'third': (1, 6, (2, 4)), 'full': (2, 6, (3,))}


def step(world, place, move):
    """One move of the letter: (row, column, mirrored). A wall leaves all as it was."""
    row, col, mirrored = place
    down, right = MOVES[move]
    row, col = row + down, col + right
    if not 1 <= row <= SIZE:
        if world in ('cylinder', 'moebius'):
            return place
        row = (row - 1) % SIZE + 1
    if not 1 <= col <= SIZE:
        col = (col - 1) % SIZE + 1
        if world in ('moebius', 'klein'):
            row, mirrored = SIZE + 1 - row, not mirrored
    return row, col, mirrored


def walk(world, moves, place=(*HOME, False)):
    for m in moves:
        place = step(world, place, m)
    return place


def classes(points, pairs):
    name = {p: p for p in points}
    for a, b in pairs:
        old, new = name[a], name[b]
        name = {p: new if c == old else c for p, c in name.items()}
    return name


def scissors(turns, rows, cuts):
    """The pieces of a cut ring: how often each goes round, and its number of edges. The left end is glued to the right end."""
    flip = turns % 2
    joined = [(r, rows - 1 - r if flip else r) for r in range(rows)]
    beside = [(r, r + 1) for r in range(rows - 1) if r + 1 not in cuts]
    pieces = classes(range(rows), joined + beside)
    # an edge is the upper (r, 0) or lower (r, 1) border of a row that touches a cut or the rim of the paper
    free = [(r, 0) for r in range(rows) if r == 0 or r in cuts] + [(r, 1) for r in range(rows) if r == rows - 1 or r + 1 in cuts]
    edges = classes(free, [((r, s), (rows - 1 - r, 1 - s) if flip else (r, s)) for r, s in free])
    result = []
    for p in sorted(set(pieces.values())):
        mine = [r for r in range(rows) if pieces[r] == p]
        strips = 1 + sum(r in cuts for r in mine if r != mine[0])
        result.append((strips, len({edges[e] for e in free if pieces[e[0]] == p}), len(mine) / strips / rows))
    return result


def band(turns, w):
    """A line on the ring with so many half turns, at the distance w from the middle. For an odd number it closes after two rounds."""
    rounds = 2 if turns % 2 and w else 1
    n = 240 * rounds
    line = []
    for k in range(n):
        a = 2 * pi * rounds * k / n
        r = 1 + w * cos(turns * a / 2)
        line.append((r * cos(a), r * sin(a), w * sin(turns * a / 2)))
    return line


def linked(one, two):
    """How often two closed lines are linked: half the signed crossings, seen from a direction in general position."""
    def seen(line):
        return [(x + .2137 * z, y + .1371 * z, z) for x, y, z in line]
    a, b, total = seen(one), seen(two), 0
    for i in range(len(a)):
        p, q = a[i - 1], a[i]
        for j in range(len(b)):
            r, s = b[j - 1], b[j]
            if max(p[0], q[0]) < min(r[0], s[0]) or max(r[0], s[0]) < min(p[0], q[0]) or max(p[1], q[1]) < min(r[1], s[1]) or max(r[1], s[1]) < min(p[1], q[1]):
                continue
            d, e = (q[0] - p[0], q[1] - p[1]), (s[0] - r[0], s[1] - r[1])
            det = d[0] * e[1] - d[1] * e[0]
            if not det:
                continue
            f = (r[0] - p[0], r[1] - p[1])
            t, u = (f[0] * e[1] - f[1] * e[0]) / det, (f[0] * d[1] - f[1] * d[0]) / det
            if 0 <= t < 1 and 0 <= u < 1:
                high = p[2] + t * (q[2] - p[2]) > r[2] + u * (s[2] - r[2])
                total += (1 if det > 0 else -1) * (1 if high else -1)
    assert total % 2 == 0
    return abs(total) // 2


def corners(word):
    """The classes of the four corners, for the sides read once round. A capital letter is an arrow against the reading."""
    pairs = []
    for i, j in combinations(range(4), 2):
        if word[i] != '.' and word[i].lower() == word[j].lower():
            a, b = (i, (i + 1) % 4), (j, (j + 1) % 4)
            pairs += list(zip(a, b if word[i] == word[j] else b[::-1], strict=True))
    return len(set(classes(range(4), pairs).values()))


if __name__ == '__main__':
    # the scissors: (rounds, edges, breadth) of each piece
    cut = {k: scissors(*v) for k, v in CUTS.items()}
    assert cut['plain'] == cut['full'] == [(1, 2, .5), (1, 2, .5)]
    assert cut['middle'] == [(2, 2, .5)]
    third = 1 / 3
    assert sorted(cut['third'], reverse=True) == [(2, 2, third), (1, 1, third)]
    # links in the room: the two halves of a plain ring and of a ring with a full turn, and the middle and the outer part of the strip
    assert linked(band(0, .25), band(0, -.25)) == 0 and linked(band(2, .25), band(2, -.25)) == 1
    assert linked(band(1, 0), band(1, .33)) == 1
    # the long ring: its two edges are linked twice, as in a flat ring with four half turns
    assert linked(band(1, .1), band(1, .4)) == 2 == linked(band(4, .1), band(4, -.1))
    # the letter: five steps to the right, ten steps to the right, five steps up
    tour = {w: [walk(w, [m] * k) for m, k in (('right', 5), ('right', 10), ('up', 5))] for w in WORLDS}
    right, turned = (3, 3, False), (3, 3, True)
    assert tour == {'cylinder': [right, right, (1, 3, False)], 'moebius': [turned, right, (1, 3, False)], 'torus': [right] * 3, 'klein': [turned, right, right]}
    # another row: row 2 comes back as row 4, and after ten steps all is as before
    for w in ('moebius', 'klein'):
        assert walk(w, ['right'], (2, 5, False)) == (4, 1, True)
        assert walk(w, ['right'] * 5, (2, 3, False)) == (4, 3, True) and walk(w, ['right'] * 10, (2, 3, False)) == (2, 3, False)
    # which world is it? Three moves to the right and three up tell the four apart, and no list of five moves does
    best = ['right'] * 3 + ['up'] * 3
    assert len({tuple(walk(w, best[:k]) for k in range(7)) for w in WORLDS}) == 4
    for moves in product(MOVES, repeat=5):
        assert len({tuple(walk(w, moves[:k]) for k in range(6)) for w in WORLDS}) < 4
    # no walk on the cylinder and the torus mirrors the letter
    for w in ('cylinder', 'torus'):
        assert not any(step(w, (r, c, False), m)[2] for r in range(1, 6) for c in range(1, 6) for m in MOVES)
    # puzzle 4: the corners of the sheets
    assert [corners(w) for w in ('.b.B', '.b.b', 'abAB', 'abAb', 'abab')] == [2, 2, 1, 1, 2]
    # puzzle 5: the Klein sheet cut at half its height: the rows are joined at the top and the bottom, and left and right with a flip
    rows = 6
    pairs = [(r, (r + 1) % rows) for r in range(rows) if r + 1 != rows // 2]
    assert len(set(classes(range(rows), pairs + [(r, rows - 1 - r) for r in range(rows)]).values())) == 1
    free = [(2, 1), (3, 0)]
    assert len(set(classes(free, [((2, 1), (3, 0))]).values())) == 1        # one edge: rows 2 and 3 change places at the glued side
    # puzzle 7: the mirror on a ring of twelve places: two places stay, so seven orbits in a row from 0 to 6
    orbits = {frozenset({k, -k % 12}) for k in range(12)}
    assert len(orbits) == 7 and sorted(min(o) for o in orbits if len(o) == 1) == [0, 6]
    # that the disc with its rim in one point is the sphere is a theorem of the handbook, 3.3
    print('ok')
