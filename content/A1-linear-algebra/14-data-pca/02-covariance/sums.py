"""The numbers of A1 14.2: rectangles on a lawn, two units, and one number that is negative."""
import runpy
from math import isclose, sqrt
from pathlib import Path

S1 = runpy.run_path(str(Path(__file__).parent.parent / '01-data-matrix' / 'sums.py'))
IRIS, FIVE, centred = S1['IRIS'], S1['FIVE'], S1['centred']
SEEDLINGS = [(1, 2), (3, 4), (4, 5), (5, 8), (7, 6)]        # thick and tall, in fingers


def covariance(rows):
    c, n, d = centred(rows), len(rows), len(rows[0])
    return [[sum(r[j] * r[k] for r in c) / (n - 1) for k in range(d)] for j in range(d)]


def correlation(rows, j, k):
    s = covariance(rows)
    return s[j][k] / sqrt(s[j][j] * s[k][k])


C = centred(SEEDLINGS)
assert C == [(-3, -3), (-1, -1), (0, 0), (1, 3), (3, 1)]
assert [x * y for x, y in C] == [9, 1, 0, 3, 3] and sum(x * y for x, y in C) == 16
assert [x * x for x, _ in C] == [9, 1, 0, 1, 9] and sum(x * x for x, _ in C) == sum(y * y for _, y in C) == 20
assert covariance(SEEDLINGS) == [[5, 4], [4, 5]] and isclose(correlation(SEEDLINGS, 0, 1), .8)
# a finger is ten millimetres: each area is a hundred times as large, the share stays
mm = [(10 * a, 10 * b) for a, b in SEEDLINGS]
assert covariance(mm) == [[500, 400], [400, 500]] and isclose(correlation(mm, 0, 1), .8) and 16 / 20 == 1600 / 2000 == .8
# only the two thickest are in the wrong order
thick = [s for s, _ in sorted(enumerate(SEEDLINGS), key=lambda p: p[1][0])]
tall = [s for s, _ in sorted(enumerate(SEEDLINGS), key=lambda p: p[1][1])]
assert thick == [0, 1, 2, 3, 4] and tall == [0, 1, 2, 4, 3]
# the five irises of Sunday
P = [(a, b) for a, b, _, _ in centred(FIVE)]
assert [round(100 * a * b, 1) for a, b in P] == [-21.8, 13.4, 7.8, -12.2, -2.6]
assert round(covariance(FIVE)[0][1], 2) == -.04
# all hundred and fifty
S = covariance(IRIS)
assert [[round(x, 2) for x in r] for r in S] == [
    [.69, -.04, 1.27, .52], [-.04, .19, -.33, -.12], [1.27, -.33, 3.12, 1.3], [.52, -.12, 1.3, .58]]
assert round(correlation(IRIS, 0, 1), 2) == -.12
A = [(a, b) for a, b, _, _ in centred(IRIS)]
assert (sum(a * b > 0 for a, b in A), sum(a * b < 0 for a, b in A)) == (63, 87)
# w^T S w is never negative: the smallest of all directions of the plane for the seedlings is 1
assert min(5 * a * a + 8 * a * b + 5 * b * b for a, b in ((1, 0), (0, 1), (1, 1), (1, -1), (-1, 2))) > 0
# puzzles
assert covariance([(2, 0), (4, 1), (6, 5)]) == [[4, 5], [5, 7]] and round(correlation([(2, 0), (4, 1), (6, 5)], 0, 1), 2) == .94
corners = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
assert covariance(corners)[0][1] == 0
bowl = [(-2, 4), (-1, 1), (0, 0), (1, 1), (2, 4)]
assert covariance(bowl)[0][1] == 0
if __name__ == '__main__':
    print('ok')
