"""The sets of G1 3.3: glued points, a pond on the seam, two colours of a line, the ring, four sheets with arrows, and two painters."""
from itertools import chain, combinations, product
from math import cos, isclose, pi, sin

LATE = 0.95
# the sheets of Figure 4, a = blue and b = orange: the sides, read once round from the lower left corner; a capital letter is an arrow against the reading
WORDS = {'cylinder': '.b.B', 'moebius': '.B.B', 'torus': 'abAB', 'klein': 'aBAB', 'plane': 'abab'}


def subsets(points):
    points = sorted(points)
    return [frozenset(c) for k in range(len(points) + 1) for c in combinations(points, k)]


def is_topology(points, opens):
    return frozenset() in opens and frozenset(points) in opens and all(u | v in opens and u & v in opens for u in opens for v in opens)


def quotient(opens, q):
    """The sets of classes whose points, all together, are an open set."""
    return {v for v in subsets(set(q.values())) if frozenset(x for x in q if q[x] in v) in opens}


def continuous(source, target, f):
    return all(frozenset(x for x in f if f[x] in v) in source for v in target)


def ring(t):
    return cos(2 * pi * t), sin(2 * pi * t)


def glued(points, pairs):
    """The classes that the pairs make, as a map point -> name of the class."""
    name = {p: p for p in points}
    for a, b in pairs:
        old, new = name[a], name[b]
        name = {p: new if c == old else c for p, c in name.items()}
    return name


def sheet(word, n=6):
    """How many edges are left and how many sides a painter finds: a sheet of n by n squares, each with two faces."""
    cells = list(product(range(n), range(n)))
    faces = [(x, y, side) for x, y in cells for side in (0, 1)]
    pairs = [((x, y, s), (x + 1, y, s)) for x, y, s in faces if x + 1 < n] + [((x, y, s), (x, y + 1, s)) for x, y, s in faces if y + 1 < n]
    bottom, right, top, left = word
    if right != '.':
        same = right != left            # one letter small and one capital: the arrows go the same way up
        pairs += [((n - 1, y, s), (0, y if same else n - 1 - y, s if same else 1 - s)) for y in range(n) for s in (0, 1)]
    if bottom != '.':
        same = bottom != top
        pairs += [((x, n - 1, s), (x if same else n - 1 - x, 0, s if same else 1 - s)) for x in range(n) for s in (0, 1)]
    sides = len(set(glued(faces, pairs).values()))
    # the free edges: the ends of the top and the bottom are joined through the glued left and right sides
    if bottom != '.':
        edges = 0
    else:
        same = right != left
        ends = glued(['bottom', 'top'], [] if same else [('bottom', 'top')])
        edges = len(set(ends.values()))
    return edges, sides


def corners(word):
    """The classes of the four corners. Corner k is where side k starts, and side k ends in corner k + 1."""
    pairs = []
    for i, j in combinations(range(4), 2):
        if word[i] != '.' and word[i].lower() == word[j].lower():
            a, b = (i, (i + 1) % 4), (j, (j + 1) % 4)
            pairs += list(zip(a, b if word[i] == word[j] else b[::-1], strict=True))
    return len(set(glued(range(4), pairs).values()))


def painters(n):
    """The way of the brush on a Moebius strip is one ring of 2n places, place k + n on the other face of place k.
    The two start back to back and go away from each other."""
    alice, oliver, steps = 0, n, 0
    while alice != oliver:
        alice, oliver, steps = alice + 1, oliver - 1, steps + 1
    return steps, 2 * n - 2 * steps


if __name__ == '__main__':
    # two colours of the line: a line with five places stands for it, with the small open sets of its order
    places = (-2, -1, 0, 1, 2)
    # colour 0 is the part below 0 (open), colour 1 is the part from 0 on (not open, no room to the left of 0)
    def open_in_line(part):      # a union of the open part below 0 and nothing, or everything
        return part in (frozenset(), frozenset({-2, -1}), frozenset(places))
    colour = {x: 0 if x < 0 else 1 for x in places}
    table = [open_in_line(frozenset(x for x in places if colour[x] in v)) for v in ((), (0,), (1,), (0, 1))]
    assert table == [True, True, False, True]
    # each quotient of a small space is a topology, it is the longest list for which q is continuous, and maps pass down exactly when they agree on glued points
    town = {frozenset(s) for s in ((), (1,), (1, 2), (3, 4), (1, 3, 4), (1, 2, 3, 4))}
    small = {frozenset(), frozenset('a'), frozenset('ab')}
    for values in product('xyz', repeat=4):
        q = dict(zip((1, 2, 3, 4), values, strict=True))
        down, classes = quotient(town, q), set(values)
        assert is_topology(classes, down) and continuous(town, down, q)
        assert all(continuous(town, {v}, q) == (v in down) for v in subsets(classes))
        for h in (dict(zip(sorted(classes), w, strict=True)) for w in product('ab', repeat=len(classes))):
            assert continuous(down, small, h) == continuous(town, small, {x: h[q[x]] for x in q})
    # the ring: only 0 and 1 meet
    ends = [ring(k / 100) for k in range(101)]
    meets = [(i, j) for i, j in combinations(range(101), 2) if all(isclose(a, b, abs_tol=1e-9) for a, b in zip(ends[i], ends[j], strict=True))]
    assert meets == [(0, 100)]
    # four sheets, and the fifth one: edges that are left, sides for a painter
    assert {k: sheet(w) for k, w in WORDS.items()} == {'cylinder': (2, 2), 'moebius': (1, 1), 'torus': (0, 2), 'klein': (0, 1), 'plane': (0, 1)}
    # both orange arrows turned about: the same bottle under its other name
    assert WORDS['klein'].replace('B', 'b') == 'abAb' and (sheet('abAb'), corners('abAb')) == (sheet('aBAB'), corners('aBAB'))
    assert corners(WORDS['torus']) == corners(WORDS['klein']) == 1 and corners(WORDS['cylinder']) == corners(WORDS['moebius']) == corners(WORDS['plane']) == 2
    # the painters meet when each has gone half a round, and half of the paper is not painted yet
    steps, left = painters(12)
    assert steps == 6 and left == 12 and left == 24 // 2
    # that a Klein bottle does not fit into three dimensions is stated in 3.3 of the handbook and not proved there
    assert len(list(chain(*WORDS.values()))) == 20
    print('ok')
