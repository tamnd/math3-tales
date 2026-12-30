"""The numbers of A1 14.3: scores, the variance along a turning line, the principal directions, and the clouds where they fail."""
import runpy
from math import atan2, cos, degrees, pi, radians, sin, sqrt
from pathlib import Path

TWO = runpy.run_path(str(Path(__file__).parent.with_name('02-covariance') / 'sums.py'))
LEAVES, FIVE, IRIS, mean, centred, cov, along = (TWO[k] for k in ('LEAVES', 'FIVE', 'IRIS', 'mean', 'centred', 'cov', 'along'))
RING = [(cos(i * pi / 6), sin(i * pi / 6)) for i in range(12)]
SLIP = [(1, 2), (3, 4), (14, 5), (5, 8), (7, 6)]  # leaf 3 with a 1 too many: 14 in place of 4
PEAS = [(x, y) for y in (1, -1) for x in range(-5, 6)]  # two rows of sweet peas: red at y = 1, white at y = -1


def unit(degree):
    return cos(radians(degree)), sin(radians(degree))


def scores(rows, w):
    return [sum(a * b for a, b in zip(z, w, strict=True)) for z in centred(rows)]


def directions(s):
    """The eigenvalues and unit eigenvectors of a symmetric matrix, the largest first (the method of Jacobi)."""
    n = len(s)
    a, v = [list(r) for r in s], [[float(i == j) for j in range(n)] for i in range(n)]
    for _ in range(40):
        for p in range(n):
            for q in range(p + 1, n):
                t = .5 * atan2(2 * a[p][q], a[q][q] - a[p][p])
                c, d = cos(t), sin(t)
                for k in range(n):
                    a[k][p], a[k][q] = c * a[k][p] - d * a[k][q], d * a[k][p] + c * a[k][q]
                for k in range(n):
                    a[p][k], a[q][k] = c * a[p][k] - d * a[q][k], d * a[p][k] + c * a[q][k]
                for k in range(n):
                    v[k][p], v[k][q] = c * v[k][p] - d * v[k][q], d * v[k][p] + c * v[k][q]
    found = sorted(((a[i][i], [v[k][i] for k in range(n)]) for i in range(n)), reverse=True)
    # the largest weight of each direction is positive, except where the tale says something else
    return [(x, tuple(w if max(ws, key=abs) > 0 else -w for w in ws)) for x, ws in found]


W1, W2 = (1 / sqrt(2), 1 / sqrt(2)), (-1 / sqrt(2), 1 / sqrt(2))

if __name__ == '__main__':
    near = lambda a, b, e=1e-9: all(abs(x - y) < e for x, y in zip(a, b, strict=True))
    s = cov(LEAVES)
    assert s == [[5, 4], [4, 5]]
    # the table of the three lines
    assert near(scores(LEAVES, (1, 0)), (-3, -1, 0, 1, 3)) and near(scores(LEAVES, (0, 1)), (-3, -1, 0, 3, 1))
    assert [round(x, 2) for x in scores(LEAVES, W1)] == [-4.24, -1.41, 0, 2.83, 2.83]
    # one score by hand: leaf 4 and the arrow (0.6, 0.8), and an arrow that is twice as long
    assert round(scores(LEAVES, (.6, .8))[3], 9) == 3 and round(along(s, (.6, .8)), 2) == 8.84 and round(along(s, (1.2, 1.6)), 2) == 35.36
    # the same variance three times: the formula of 14.2, the dot product with S times the arrow, and the two steps c and s
    x = tuple(5 * a + 4 * b for a, b in ((.6, .8), (.8, .6)))
    assert near(x, (6.2, 6.4)) and round(5 * .36 + 5 * .64 + 2 * .48 * 4, 9) == round(.6 * x[0] + .8 * x[1], 9) == 8.84
    c, d = (.6 + .8) / sqrt(2), (.8 - .6) / sqrt(2)
    assert (round(c, 2), round(d, 2), round(c * c, 9), round(d * d, 9)) == (.99, .14, .98, .02) and round(9 * c * c + d * d, 9) == 8.84
    # the curve
    assert [round(along(s, unit(t)), 9) for t in (0, 45, 90, 135, 180)] == [5, 9, 5, 1, 5]
    assert all(abs(along(s, unit(t)) - (5 + 4 * sin(radians(2 * t)))) < 1e-9 for t in range(181))
    # two arrows that do not turn, one that does
    times = lambda m, w: tuple(sum(a * b for a, b in zip(r, w, strict=True)) for r in m)
    assert times(s, (1, 1)) == (9, 9) and times(s, (-1, 1)) == (-1, 1) and times(s, (1, 0)) == (5, 4)
    # every arrow of length 1 is c of the first and s of the second, and its variance is 9 c^2 + 1 s^2
    for t in range(181):
        w = unit(t)
        c, d = sum(a * b for a, b in zip(w, W1, strict=True)), sum(a * b for a, b in zip(w, W2, strict=True))
        assert abs(c * c + d * d - 1) < 1e-9 and abs(9 * c * c + d * d - along(s, w)) < 1e-9
    # the second scores, and covariance 0 between the two
    t1, t2 = scores(LEAVES, W1), scores(LEAVES, W2)
    assert [round(x, 2) for x in t2] == [0, 0, 0, 1.41, -1.41]
    assert abs(sum(a * b for a, b in zip(t1, t2, strict=True))) < 1e-9 and round(sum(x * x for x in t2) / 4, 9) == 1
    assert [round(a * b, 9) for a, b in zip(t1, t2, strict=True)] == [0, 0, 0, 4, -4]
    # the five irises
    e = directions(cov(FIVE))
    lam, (w1, w2, _, _) = [x for x, _ in e], [w for _, w in e]
    assert [round(x, 3) for x in lam] == [5.844, .07, .013, .001] and round(sum(lam), 2) == 5.93
    assert [round(100 * x / sum(lam), 1) for x in lam] == [98.6, 1.2, .2, 0]
    assert [round(x, 2) for x in w1] == [.28, -.04, .88, .39] and [round(x, 2) for x in scores(FIVE, w1)] == [-2.58, -2.62, 1.2, 2.47, 1.53]
    assert round(sum(x * x for x in w1), 9) == 1
    # where it fails
    r = cov(RING)
    assert near((r[0][0], r[0][1], r[1][1]), (6 / 11, 0, 6 / 11))
    assert cov(SLIP) == [[25, 4], [4, 5]]
    (a, u), (b, _) = directions(cov(SLIP))
    assert (round(a, 2), round(b, 2)) == (25.77, 4.23) and round(degrees(atan2(u[1], u[0])), 1) == 10.9
    p = cov(PEAS)
    assert (round(p[0][0], 2), round(p[0][1], 9), round(p[1][1], 2)) == (10.48, 0, 1.05) and round(100 * p[0][0] / (p[0][0] + p[1][1])) == 91
    # the questions: a cloud with the matrix (3, 0; 0, 7), and a leaf with width 6 and length 9
    assert [x for x, _ in directions([[3, 0], [0, 7]])] == [7, 3]
    leaf = (6 - 4, 9 - 5)
    assert round(sum(x * w for x, w in zip(leaf, W1, strict=True)), 2) == 4.24 and round(sum(x * w for x, w in zip(leaf, W2, strict=True)), 2) == 1.41
    print('all numbers of 14.3 agree')
