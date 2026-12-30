"""The numbers of A1 14.2: the covariance of five leaves, of five irises, and of water with growth."""
import runpy
from math import isclose, sqrt
from pathlib import Path

ONE = runpy.run_path(str(Path(__file__).parent.with_name('01-data-matrix') / 'sums.py'))
IRIS, FIVE, mean, centred = ONE['IRIS'], ONE['FIVE'], ONE['mean'], ONE['centred']
LEAVES = [(1, 2), (3, 4), (4, 5), (5, 8), (7, 6)]  # width and length in centimetres of a leaf from each pumpkin seedling
INVENTED = (2, 7)  # a leaf that did not grow in the greenhouse
WATER = [(1, 2), (2, 5), (3, 6), (4, 5), (5, 2)]  # cups of water in a week, and growth in centimetres
AGAINST = [(1, 7), (3, 8), (4, 5), (5, 3), (7, 2)]  # an invented cloud that goes down
NONE = [(1, 6), (3, 2), (4, 7), (5, 5), (7, 5)]  # an invented cloud with covariance 0


def cov(rows):
    z, n, d = centred(rows), len(rows), len(rows[0])
    return [[sum(r[i] * r[j] for r in z) / (n - 1) for j in range(d)] for i in range(d)]


def corr(rows):
    s = cov(rows)
    return [[s[i][j] / sqrt(s[i][i] * s[j][j]) for j in range(len(s))] for i in range(len(s))]


def along(s, w):
    """The variance of the mixture with the weights w: w^T S w."""
    return sum(w[i] * s[i][j] * w[j] for i in range(len(w)) for j in range(len(w)))


if __name__ == '__main__':
    z = centred(LEAVES)
    assert mean(LEAVES) == (4, 5) and z == [(-3, -3), (-1, -1), (0, 0), (1, 3), (3, 1)]
    assert [a * b for a, b in z] == [9, 1, 0, 3, 3] and cov(LEAVES) == [[5, 4], [4, 5]]
    # an invented leaf, narrower and longer than the average
    assert (INVENTED[0] - 4) * (INVENTED[1] - 5) == -4
    # water and growth: a relation, and the covariance is 0
    assert centred(WATER) == [(-2, -2), (-1, 1), (0, 2), (1, 1), (2, -2)]
    assert [a * b for a, b in centred(WATER)] == [4, -1, 0, 1, -4] and cov(WATER)[0][1] == 0
    assert cov(AGAINST)[0][1] == -5 and cov(NONE)[0][1] == 0
    # the irises
    s, r = cov(FIVE), corr(FIVE)
    assert [[round(x, 2) for x in row] for row in s] == [[.51, -.04, 1.45, .64], [-.04, .05, -.21, -.1], [1.45, -.21, 4.49, 1.99], [.64, -.1, 1.99, .88]]
    assert [round(a[0] * a[2], 2) for a in centred(FIVE)] == [1.46, 1.92, .57, 1.61, .23] and round(s[0][2], 3) == 1.446
    assert [[round(x, 2) for x in row] for row in r] == [[1, -.23, .96, .96], [-.23, 1, -.43, -.44], [.96, -.43, 1, 1], [.96, -.44, 1, 1]]
    assert round(r[2][3], 3) == .999
    # two mixtures of width and length
    plus, minus = [a + b for a, b in z], [a - b for a, b in z]
    assert plus == [-6, -2, 0, 4, 4] and minus == [0, 0, 0, -2, 2]
    assert sum(x * x for x in plus) / 4 == along([[5, 4], [4, 5]], (1, 1)) == 5 + 5 + 2 * 4 == 18
    assert sum(x * x for x in minus) / 4 == along([[5, 4], [4, 5]], (1, -1)) == 5 + 5 - 2 * 4 == 2
    assert along([[1, 3], [3, 1]], (1, -1)) == -4  # so this table is not a covariance matrix
    # units and correlation
    milli = [(10 * a, b) for a, b in LEAVES]
    assert cov(milli) == [[500, 40], [40, 5]] and isclose(corr(milli)[0][1], .8) and isclose(corr(LEAVES)[0][1], .8)
    # think about it: every leaf has length = 2 times width
    line = [(1, 2), (2, 4), (3, 6)]
    assert cov(line)[0][1] == 2 and isclose(corr(line)[0][1], 1) and isclose(corr([(1, 5), (2, 4), (3, 3)])[0][1], -1)
    print('all numbers of 14.2 agree')
