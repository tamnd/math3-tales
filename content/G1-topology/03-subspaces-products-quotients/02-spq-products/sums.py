"""The sets of G1 3.2: six ice creams, a square of two strings, bricks in a pond, a small world times itself, and a lever with tubs without end."""
from fractions import Fraction as F
from itertools import chain, combinations, product
from math import pi, sqrt

FLAVOURS, CONES = 3, 2
ANT, LADYBIRD = 0.35, 0.65
SMALL = [frozenset(), frozenset('a'), frozenset('ab')]      # the small world {a, b} with three open sets
LEVERS = [F(3, 10), F(1, 10), F(1, 100), F(1, 1000)]


def unions(sets):
    """All unions of the sets."""
    return {frozenset(chain(*c)) for k in range(len(sets) + 1) for c in combinations(list(sets), k)}


def rectangles(opens, others):
    return {frozenset(product(u, v)) for u in opens for v in others}


def continuous(source, target, f):
    """The points that land in an open set are an open set, for each open set of the target."""
    return all(frozenset(x for x in f if f[x] in v) in source for v in target)


def first_refusal(t):
    """The first tub n for which t is not less than 1/n away from 0."""
    n = 1
    while abs(t) < F(1, n):
        n += 1
    return n


def bricks(levels):
    """The largest square in the open disc of radius 1, then squares half, a quarter, an eighth as wide in the gaps: (x, y, side)."""
    big = sqrt(2)
    laid, todo = [], [(big * (i - 1.5), big * (j - 1.5), big) for i in range(3) for j in range(3)]
    for _ in range(levels):
        rest = []
        for x, y, w in todo:
            far = max(x * x, (x + w) ** 2) + max(y * y, (y + w) ** 2)
            near = sum(0 if a <= 0 <= a + w else min(a * a, (a + w) ** 2) for a in (x, y))
            if far <= 1 + 1e-9:
                laid.append((x, y, w))
            elif near < 1:
                rest += [(x + i * w / 2, y + j * w / 2, w / 2) for i in (0, 1) for j in (0, 1)]
        todo = rest
    return laid


if __name__ == '__main__':
    assert FLAVOURS * CONES == 6
    # the small world times itself: five rectangles, and a sixth open set that is not one of them
    boxes = rectangles(SMALL, SMALL)
    opens = unions(boxes)
    corner = frozenset([('a', 'a'), ('a', 'b'), ('b', 'a')])
    assert len(boxes) == 5 and len(opens) == 6 and opens - boxes == {corner}
    assert all(u & v in opens for u in opens for v in opens)
    # it is the coarsest topology for which both shadows are continuous: the strips are open, and the strips make all the rest
    strips = {frozenset((x, y) for x in 'ab' for y in 'ab' if (x, y)[i] in u) for u in SMALL for i in (0, 1)}
    crossings = {s & t for s in strips for t in strips} | {frozenset(product('ab', 'ab'))}
    assert unions(crossings) == opens
    # both shadows carry open sets to open sets, and not each closed set to a closed set: the diagonal corner of the small world
    for i in (0, 1):
        assert all(frozenset(p[i] for p in w) in SMALL for w in opens)
    # a map from a space with three points into the product is continuous exactly when both coordinates are
    line = [frozenset(s) for s in ((), (1,), (1, 2), (3,), (1, 3), (1, 2, 3))]
    assert all(a | b in line and a & b in line for a in line for b in line)
    count = 0
    for values in product(product('ab', 'ab'), repeat=3):
        f = dict(zip((1, 2, 3), values, strict=True))
        both = continuous(line, opens, f)
        assert both == all(continuous(line, SMALL, {x: f[x][i] for x in f}) for i in (0, 1))
        count += both
    assert 0 < count < 64
    # the bricks: one square in the disc covers less than two thirds of it, and small bricks never finish
    assert 0.63 < 2 / pi < 0.64
    area = [sum(w * w for *_, w in bricks(k)) / pi for k in (1, 4, 5, 6, 7)]
    assert abs(area[0] - 2 / pi) < 1e-12 and area == sorted(set(area)) and area[-1] < 1
    assert len({round(w, 6) for *_, w in bricks(7)}) == 5
    # the curve xy = 1 has a point over each x except 0
    assert all(x * (1 / x) == 1 for x in (F(1, 100), F(-3), F(7, 2)))
    assert 1 / 0.01 == 100
    # the lever: at t the first tub that refuses
    assert [first_refusal(t) for t in LEVERS] == [4, 10, 100, 1000]
    assert F(3, 10) < F(1, 3) and not F(3, 10) < F(1, 4) and not F(1, 100) < F(1, 100) and F(1, 100) < F(1, 99)
    assert all(first_refusal(F(1, k)) == k for k in range(1, 300))     # the point (1/k, 1/k, ...) never enters the box
    # with wishes for tubs 1, 2 and 3 only, each |t| < 1/3 will do
    assert all(all(abs(F(t, 100)) < F(1, n) for n in (1, 2, 3)) == (abs(F(t, 100)) < F(1, 3)) for t in range(-100, 101))
    print('ok')
