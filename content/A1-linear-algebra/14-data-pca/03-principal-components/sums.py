"""The numbers of A1 14.3: a direction found with six pebbles, and the widest shadow of five."""
import runpy
from math import atan2, cos, degrees, isclose, radians, sin, sqrt
from pathlib import Path

S2 = runpy.run_path(str(Path(__file__).parent.parent / '02-covariance' / 'sums.py'))
SEEDLINGS, centred, covariance = S2['SEEDLINGS'], S2['centred'], S2['covariance']
SNAIL = (10, 0)
SIX = [*SEEDLINGS, SNAIL]


def scores(rows, deg):
    return [a * cos(radians(deg)) + b * sin(radians(deg)) for a, b in centred(rows)]


def spread(rows, deg):
    return sum(z * z for z in scores(rows, deg)) / (len(rows) - 1)


def first(rows):
    """The first principal direction of a table with two columns, in degrees."""
    (a, b), (_, d) = covariance(rows)
    return degrees(atan2(2 * b, a - d)) / 2


# with the snail: eighteen lines, ten degrees apart
assert max(range(-90, 90, 10), key=lambda t: spread(SIX, t)) == -30 and round(first(SIX), 1) == -31.5
assert [round(sum(c) / 6, 2) for c in zip(*SIX, strict=True)] == [5, 4.17]
assert [round(z, 1) for z in scores(SIX, -30)] == [-2.4, -1.6, -1.3, -1.9, .8, 6.4]
LABELS = [round(z) for z in scores(SIX, -30)]
assert LABELS == [-2, -2, -1, -2, 1, 6]
assert len(range(-90, 90, 10)) == 18 and spread(SEEDLINGS, -30) < 1.54  # the labels of Tuesday hold nearly nothing of the seedlings
# without it
S = covariance(SEEDLINGS)
assert S == [[5, 4], [4, 5]] and isclose(first(SEEDLINGS), 45)
assert all(isclose(spread(SEEDLINGS, t), 5 + 4 * sin(radians(2 * t))) for t in range(0, 180, 5))
assert [round(spread(SEEDLINGS, t), 9) for t in (0, 45, 90, 135)] == [5, 9, 5, 1]
assert [round(z * sqrt(2), 9) for z in scores(SEEDLINGS, 45)] == [-6, -2, 0, 4, 4]
assert [round(z * sqrt(2), 9) + 0 for z in scores(SEEDLINGS, 135)] == [0, 0, 0, 2, -2]
RIGHT = [round(z) for z in scores(SEEDLINGS, 45)]
assert RIGHT == [-4, -1, 0, 3, 3]
assert all(isclose(spread(SEEDLINGS, t) + spread(SEEDLINGS, t + 90), 10) for t in range(0, 90, 7))
# Monday's table turns neither of the two
assert (5 + 4, 4 + 5) == (9, 9) and (-5 + 4, -4 + 5) == (-1, 1) and 9 + 1 == 5 + 5
assert 9 / 10 == .9
# puzzles: another garden, S = (3, 0; 0, 7), and the direction (3, 4)/5
assert isclose((5 * 9 + 2 * 4 * 12 + 5 * 16) / 25, 8.84) and 7 / (3 + 7) == .7
if __name__ == '__main__':
    print('ok')
