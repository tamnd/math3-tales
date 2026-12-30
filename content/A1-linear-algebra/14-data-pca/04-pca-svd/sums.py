"""The numbers of A1 14.4: the three factors of a centred table, the raw table, the layers, and the two roads."""
import runpy
from math import acos, degrees, hypot, sqrt
from pathlib import Path

THREE = runpy.run_path(str(Path(__file__).parent.with_name('03-principal-components') / 'sums.py'))
LEAVES, FIVE, IRIS, mean, centred, cov, scores, directions = (THREE[k] for k in ('LEAVES', 'FIVE', 'IRIS', 'mean', 'centred', 'cov', 'scores', 'directions'))
PHOTOS, PIXELS = 100, 64 * 64
RULERS = [(1, 1), (-1, -1), (.0001, -.0001), (-.0001, .0001)]  # four stalks, two rulers, already centred


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def svd(z):
    """The three factors (places, strengths, recipes) of a table: turn pairs of columns until all of them are at right angles."""
    cols = [list(c) for c in zip(*z, strict=True)]
    d = len(cols)
    w = [[float(i == j) for j in range(d)] for i in range(d)]  # w[k] is the recipe of column k
    for _ in range(40):
        for p in range(d):
            for q in range(p + 1, d):
                a, b, c = dot(cols[p], cols[p]), dot(cols[q], cols[q]), dot(cols[p], cols[q])
                if abs(c) < 1e-15:
                    continue
                m = (b - a) / (2 * c)
                t = (1 if m >= 0 else -1) / (abs(m) + sqrt(1 + m * m))
                cs = 1 / sqrt(1 + t * t)
                for v in (cols, w):
                    v[p], v[q] = [cs * x - cs * t * y for x, y in zip(v[p], v[q], strict=True)], [cs * t * x + cs * y for x, y in zip(v[p], v[q], strict=True)]
    out = []
    for c, r in zip(cols, w, strict=True):
        sign, length = (1 if max(r, key=abs) > 0 else -1), hypot(*c)
        out.append((length, [sign * x / length if length > 1e-12 else 0. for x in c], [sign * x for x in r]))
    out.sort(reverse=True)
    return [u for _, u, _ in out], [s for s, _, _ in out], [r for _, _, r in out]


def layer(rows, k):
    """Layer k (from 0) of the centred table."""
    u, s, w = svd(centred(rows))
    return [[s[k] * a * b for b in w[k]] for a in u[k]]


def rebuilt(rows, i, k):
    """Object i from the average and the first k layers."""
    return [m + sum(layer(rows, j)[i][c] for j in range(k)) for c, m in enumerate(mean(rows))]


if __name__ == '__main__':
    r2 = lambda v: [round(x, 2) + 0. for x in v]
    z = centred(LEAVES)
    # before the turn the two columns are not at a right angle, after it they are
    a, b = zip(*z, strict=True)
    assert dot(a, b) == 16
    t1, t2 = [(y + x) / sqrt(2) for x, y in z], [(y - x) / sqrt(2) for x, y in z]
    assert r2(t1) == [-4.24, -1.41, 0, 2.83, 2.83] and r2(t2) == [0, 0, 0, 1.41, -1.41] and abs(dot(t1, t2)) < 1e-9
    assert (round(hypot(*t1), 9), round(hypot(*t2), 9)) == (6, 2)
    u, s, w = svd(z)
    assert r2(s) == [6, 2] and r2(u[0]) == [-.71, -.24, 0, .47, .47] and r2(w[0]) == [.71, .71]
    assert [abs(x) for x in r2(u[1])] == [0, 0, 0, .71, .71] and u[1][3] * w[1][1] > 0
    # leaf 4 comes back: its width is 1 more than the average, its length 3 more
    assert round(6 * u[0][3] * w[0][0] + 2 * u[1][3] * w[1][0], 9) == 1 and round(6 * u[0][3] * w[0][1] + 2 * u[1][3] * w[1][1], 9) == 3
    assert round(6 * u[0][3] * w[0][0], 9) == 2 and round(2 * u[1][3] * w[1][0], 9) == -1
    # squares over n - 1 are the variances of 14.3
    assert [x ** 2 / 4 for x in (6, 2)] == [9, 1] and r2(x for x, _ in directions(cov(LEAVES))) == [9, 1]
    # the five irises, centred and raw
    u, s, w = svd(centred(FIVE))
    assert [round(x, 2) for x in s] == [4.83, .53, .22, .07]
    assert all(abs(x * x / 4 - y) < 1e-9 for x, (y, _) in zip(s, directions(cov(FIVE)), strict=True))
    assert r2(w[0]) == [.28, -.04, .88, .39]
    _, sr, wr = svd(FIVE)
    m = mean(FIVE)
    unit_mean = [x / hypot(*m) for x in m]
    assert r2(m) == [5.74, 3.16, 3.68, 1.2] and r2(wr[0]) == [.74, .4, .51, .17] and r2(unit_mean) == [.75, .42, .48, .16]
    assert round(degrees(acos(dot(unit_mean, wr[0]))), 1) == 2.3 and round(100 * sr[0] ** 2 / sum(x * x for x in sr)) == 96
    # the picture with two features, sepal length and petal length
    two = [(r[0], r[2]) for r in FIVE]
    raw, own = svd(two)[2][0], svd(centred(two))[2][0]
    assert r2(raw) == [.82, .57] and r2(own) == [.31, .95]
    # the layers of flower 3
    want = [[5.74, 3.16, 3.68, 1.2], [6.08, 3.11, 4.73, 1.67], [6.27, 3.33, 4.69, 1.64], [6.3, 3.31, 4.68, 1.64], [6.3, 3.3, 4.7, 1.6]]
    assert [r2(rebuilt(FIVE, 2, k)) for k in range(5)] == want
    assert round(s[0] * u[0][2], 2) == 1.2 and round(s[1] * u[1][2], 2) == .29 and r2(w[1]) == [.65, .74, -.14, -.09]
    off = [max(abs(rebuilt(FIVE, i, k)[c] - FIVE[i][c]) for i in range(5) for c in range(4)) for k in (1, 2)]
    print('largest error with 1 and 2 layers', off)
    print([r2(r) for r in layer(FIVE, 0)], [r2(r) for r in layer(FIVE, 1)], [r2(r) for r in layer(FIVE, 2)], [r2(r) for r in centred(FIVE)], sep='\n')
    # a calculator with eight digits
    zz = [[dot(p, q) for q in zip(*RULERS, strict=True)] for p in zip(*RULERS, strict=True)]
    assert [round(x, 8) for x in zz[0]] == [2.00000002, 1.99999998] and {f'{x:.7f}' for r in zz for x in r} == {'2.0000000'}
    s = svd(RULERS)[1]
    assert round(s[0], 7) == 2 and round(s[1], 9) == .0002 and round(s[1] ** 2 / s[0] ** 2, 12) == 1e-8
    # a hundred photographs
    assert PIXELS == 4096 and PHOTOS * PIXELS == 409_600 and PIXELS ** 2 == 16_777_216 and round(PIXELS ** 2 / (PHOTOS * PIXELS)) == 41
    # the questions
    assert [x * x / 10 for x in (10, 5)] == [10, 2.5] and round(100 * 10 / 12.5) == 80
    assert abs(sum(centred([(1,), (4,), (7,)])[i][0] for i in range(3))) < 1e-9
    print('all numbers of 14.4 agree')
