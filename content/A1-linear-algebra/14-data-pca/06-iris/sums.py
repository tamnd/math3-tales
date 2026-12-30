"""The numbers of A1 14.6: the map of 150 irises, the string, the names, two labels side by side, and three units."""
import runpy
from math import dist, hypot, sqrt
from pathlib import Path

HERE = Path(__file__).parent
FOUR = runpy.run_path(str(HERE.with_name('04-pca-svd') / 'sums.py'))
IRIS, FIVE, mean, centred, scores, dot, svd = (FOUR[k] for k in ('IRIS', 'FIVE', 'mean', 'centred', 'scores', 'dot', 'svd'))
standardized = runpy.run_path(str(HERE.with_name('01-data-matrix') / 'sums.py'))['standardized']
KINDS = [range(0, 50), range(50, 100), range(100, 150)]  # setosa, versicolor, virginica
BORDER = 1.15  # the best place for an upright string, in metres on the lawn


def chart(rows):
    """The scores of each row along all directions, the weights and the shares. A plus is chosen for petal length, then for sepal width."""
    _, strength, w = svd(centred(rows))
    w = [d if d[j] > 0 else [-x for x in d] for d, j in zip(w, (2, 1, 2, 3), strict=True)]
    return list(zip(*(scores(rows, d) for d in w), strict=True)), w, [s * s / sum(x * x for x in strength) for s in strength]


def wrong(first, border):
    """How many versicolor stand right of the border, and how many virginica do not."""
    return sum(first[i] > border for i in KINDS[1]), sum(first[i] <= border for i in KINDS[2])


MAP, W, SHARE = chart(IRIS)
FIRST = [p[0] for p in MAP]
EVEN = chart(standardized(IRIS))
MILLI = chart([(a, 10 * b, c, d) for a, b, c, d in IRIS])
on_map = lambda i, j: dist(MAP[i - 1][:2], MAP[j - 1][:2])
in_garden = lambda i, j: dist(IRIS[i - 1], IRIS[j - 1])


def strangers(points):
    """How many flowers have their nearest neighbour in another species."""
    near = [min((dist(p, q), j) for j, q in enumerate(points) if j != i)[1] for i, p in enumerate(points)]
    return sum(i // 50 != j // 50 for i, j in enumerate(near))


if __name__ == '__main__':
    r = lambda v, k=2: [round(x, k) + 0. for x in v]
    assert len(IRIS) == 150 and [IRIS.index(f) + 1 for f in FIVE] == [1, 2, 57, 105, 150]
    assert r(mean(IRIS)) == [5.84, 3.06, 3.76, 1.2]
    assert r(W[0]) == [.36, -.08, .86, .36] and r(W[1]) == [.66, .73, -.17, -.08]
    assert r([100 * s for s in SHARE], 1) == [92.5, 5.3, 1.7, .5] and round(100 * sum(SHARE[:2]), 1) == 97.8
    v = [s * sum(x * x for z in centred(IRIS) for x in z) / 149 for s in SHARE]
    assert r(v) == [4.23, .24, .08, .02]
    # label 57 step by step, with the rounded numbers of the tale
    z = r([a - b for a, b in zip(IRIS[56], (5.84, 3.06, 3.76, 1.2), strict=True)])
    assert z == [.46, .24, .94, .4] and round(dot(z, (.36, -.08, .86, .36)), 2) == 1.1
    assert r(MAP[56][:2]) == [1.1, .28] and r(MAP[0][:2]) == [-2.68, .32]
    # the size of the lawn
    second = [p[1] for p in MAP]
    assert r([min(FIRST), max(FIRST), min(second), max(second)]) == [-3.22, 3.8, -1.27, 1.37]
    # the lonely group: fifty labels, and a gap of 1.3 metres
    assert sorted(range(150), key=FIRST.__getitem__)[:50] == sorted(range(50), key=FIRST.__getitem__)
    assert round(max(FIRST[:50]), 2) == -2.2 and round(min(FIRST[50:]), 2) == -.91 and round(min(FIRST[50:]) - max(FIRST[:50]), 1) == 1.3
    # in the large cloud there is no such gap before the last few labels
    right = sorted(FIRST[50:])
    assert max(b - a for a, b in zip(right, right[1:], strict=False)) < .35
    # the string
    assert wrong(FIRST, BORDER) == (7, 1) and min(sum(wrong(FIRST, x)) for x in FIRST) == 8
    assert [i + 1 for i in range(50, 150) if (FIRST[i] > BORDER) != (i >= 100)] == [51, 53, 73, 77, 78, 84, 87, 107]
    # neighbours: 71 and 139 with the string between them, 115 and 135, and two flowers with equal numbers
    assert r([FIRST[70], FIRST[138]]) == [1.12, 1.17] and round(FIRST[138] - FIRST[70], 2) == .05
    assert round(on_map(71, 139), 2) == .1 and round(in_garden(71, 139), 2) == .22
    assert round(on_map(115, 135), 2) == .2 and round(in_garden(115, 135), 2) == 1.17
    assert IRIS[114] == (5.8, 2.8, 5.1, 2.4) and IRIS[134] == (6.1, 2.6, 5.6, 1.4) and IRIS[101] == IRIS[142]
    side = [MAP[114][k] - MAP[134][k] for k in (2, 3)]
    assert round(hypot(*side), 2) == 1.16 and round(hypot(on_map(115, 135), *side), 2) == 1.17
    assert all(on_map(i, j) <= in_garden(i, j) + 1e-9 for i in range(1, 151) for j in range(1, i))
    assert round(sqrt(sum(p[2] ** 2 + p[3] ** 2 for p in MAP) / 150), 2) == .32
    assert strangers([p[:2] for p in MAP]) == 6 and strangers(IRIS) == 6
    # units
    assert r([100 * s for s in EVEN[2]], 1) == [73, 22.9, 3.7, .5] and r([100 * s for s in MILLI[2]], 1) == [84.6, 14.8, .5, .1]
    assert r(EVEN[1][0]) == [.52, -.27, .58, .56] and r(MILLI[1][0]) == [.04, -.98, .2, .08]
    assert min(sum(wrong([p[0] for p in EVEN[0]], p[0])) for p in EVEN[0]) == 10
    assert max(p[0] for p in EVEN[0][:50]) < min(p[0] for p in EVEN[0][50:])
    assert max(p[0] for p in MILLI[0][:50]) > min(p[0] for p in MILLI[0][50:])
    # the third map still has a narrow strip for setosa, but it lies across the short axis
    slant = [p[0] * .2756 + p[1] * .9613 for p in MILLI[0]]
    assert min(slant[50:]) - max(slant[:50]) > 1.8
    # the late flower, number 151, among the versicolor
    late = (5.8, 2.9, 4.4, 1.3)
    assert late not in IRIS and r([dot([a - b for a, b in zip(late, mean(IRIS), strict=True)], w) for w in W[:2]]) == [.58, -.26]
    assert all(j in KINDS[1] for j in sorted(range(150), key=lambda j: dist(IRIS[j], late))[:5])
    # question 1: a flower that is average except for petals one centimetre longer
    assert r([dot((0, 0, 1, 0), w) for w in W[:2]]) == [.86, -.17]
    print('14.6: all numbers agree')
