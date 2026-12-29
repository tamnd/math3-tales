"""The numbers of A1 14.6: the map of the notebook, the island, the two heaps of Monday, the units, and the way home."""
import runpy
from math import asin, atan2, cos, degrees, dist, isclose, radians, sin, sqrt, tan
from pathlib import Path

ONE = runpy.run_path(str(Path(__file__).parent.with_name('01-data-matrix')/'sums.py'))
IRIS, mean, centred = ONE['IRIS'], ONE['mean'], ONE['centred']
LAYERS = [IRIS[:50], IRIS[50:100], IRIS[100:]]


def dot(a, b): return sum(x*y for x, y in zip(a, b, strict=True))


def cov(rows):
    c = centred(rows)
    return [[sum(r[i]*r[j] for r in c)/(len(c)-1) for j in range(len(c[0]))] for i in range(len(c[0]))]


def directions(s):
    """Variances and principal directions of a symmetric table, largest first (Jacobi)."""
    n = len(s)
    a, v = [r[:] for r in s], [[float(i == j) for j in range(n)] for i in range(n)]
    for _ in range(40):
        for p in range(n):
            for q in range(p+1, n):
                t = .5*atan2(2*a[p][q], a[q][q]-a[p][p])
                c, d = cos(t), sin(t)
                for k in range(n): a[k][p], a[k][q] = c*a[k][p]-d*a[k][q], d*a[k][p]+c*a[k][q]
                for k in range(n): a[p][k], a[q][k] = c*a[p][k]-d*a[q][k], d*a[p][k]+c*a[q][k]
                for k in range(n): v[k][p], v[k][q] = c*v[k][p]-d*v[k][q], d*v[k][p]+c*v[k][q]
    return sorted(((a[i][i], tuple(v[k][i] for k in range(n))) for i in range(n)), reverse=True)


def chart(rows):
    """The first two scores of each row, the standing leaf counted to the right and the hanging one upwards; and the shares."""
    e = directions(cov(rows))
    w = [d if d[j] > 0 else tuple(-x for x in d) for (_, d), j in zip(e[:2], (2, 0), strict=True)]
    return [(dot(r, w[0]), dot(r, w[1])) for r in centred(rows)], [v/sum(x for x, _ in e) for v, _ in e], w


def wrong(chart, border):
    """Flowers of layer 2 to the right of the border and of layer 3 to the left of it."""
    return sum(x > border for x, _ in chart[50:100]), sum(x <= border for x, _ in chart[100:])


MAP, SHARE, W = chart(IRIS)
SD = [sqrt(cov(IRIS)[i][i]) for i in range(4)]
EVEN, SHARE_EVEN, _ = chart([tuple(x/s for x, s in zip(r, SD, strict=True)) for r in IRIS])
MILLI, SHARE_MILLI, W_MILLI = chart([(a, 10*b, c, d) for a, b, c, d in IRIS])
BORDER = 1.15
CROSSES = (2, 4, 7, 9, 13, 14, 19, 21, 24, 25, 26, 30, 35, 39, 42, 44, 46)  # invented: the roots that died in the wet bed
STRAY = [i+1 for i, (x, _) in enumerate(MAP) if (50 <= i < 100 and x > BORDER) or (i >= 100 and x <= BORDER)]

if __name__ == '__main__':
    assert [round(x, 3) for x in W[0]] == [.361, -.085, .857, .358] and [round(x, 3) for x in W[1]] == [.657, .73, -.173, -.075]
    assert [round(100*s, 1) for s in SHARE] == [92.5, 5.3, 1.7, .5] and round(100*(SHARE[0]+SHARE[1]), 1) == 97.8
    first = [x for x, _ in MAP]
    assert (round(min(first), 2), round(max(first), 2)) == (-3.22, 3.8) and all(-1.27 < y < 1.38 for _, y in MAP)
    # the island: fifty flowers, and a gap of more than a hand
    assert sorted(first)[:50] == sorted(first[:50]) and round(max(first[:50]), 2) == -2.2 and round(min(first[50:]), 2) == -.91
    assert not any(-2.19 < x < -.92 for x in first) and round((min(first[50:])-max(first[:50]))*10) == 13
    assert len(CROSSES) == 17 and max(CROSSES) <= 50
    # one line of the notebook, by the largest weight: the standing leaf
    assert max(r[2] for r in IRIS[:50]) == 1.9 and min(r[2] for r in IRIS[50:]) == 3.0
    # Monday: against in one heap, together in each of the kinds
    s = [cov(rows)[0][1] for rows in (IRIS, *LAYERS, IRIS[50:])]
    assert [round(x, 2) for x in s] == [-.04, .10, .09, .09, .12]
    assert [[round(x, 2) for x in mean(rows)[:2]] for rows in (LAYERS[0], IRIS[50:])] == [[5.01, 3.43], [6.26, 2.87]]
    # Alice's border: eight strays, and no upright border does better
    assert wrong(MAP, BORDER) == (7, 1) and min(sum(wrong(MAP, t/100)) for t in range(-100, 400)) == 8 and len(STRAY) == 8 and 71 not in STRAY and 107 in STRAY
    near = min((dist(MAP[i], MAP[j]), i+1, j+1) for i in range(50, 100) for j in range(100, 150))
    assert near[1:] == (71, 139) and round(near[0], 2) == .10
    assert IRIS[70] == (5.9, 3.2, 4.8, 1.8) and IRIS[138] == (6.0, 3.0, 4.8, 1.8)
    # units
    assert [round(100*s, 1) for s in SHARE_EVEN] == [73.0, 22.9, 3.7, .5] and round(100*(SHARE_EVEN[0]+SHARE_EVEN[1]), 1) == 95.8
    assert max(x for x, _ in EVEN[:50]) < min(x for x, _ in EVEN[50:])
    assert round(100*SHARE_MILLI[0], 1) == 84.6 and [round(x, 3) for x in W_MILLI[0]] == [.037, -.976, .202, .076]
    assert max(x for x, _ in MILLI[:50]) > min(x for x, _ in MILLI[50:])
    # the way home: river 1, boat 2, a hundred metres wide, no drift if half of the boat goes against the river
    a = asin(1/2)
    assert isclose(degrees(a), 30) and round(100*tan(a), 1) == 57.7 and round(100/(2*cos(a)), 1) == 57.7
    # puzzles: two heaps of three; line 57 and a new root; a ring of twelve
    heap = [(1, 4), (2, 5), (3, 6), (6, 0), (7, 1), (8, 2)]
    assert mean(heap) == (4.5, 3) and sum(x*y for x, y in centred(heap)) == -26
    assert all(isclose(sum(x*y for x, y in centred(h)), 2) for h in (heap[:3], heap[3:]))
    ring = cov([(cos(radians(30*k)), sin(radians(30*k))) for k in range(12)])
    assert isclose(ring[0][0], 6/11) and isclose(ring[1][1], 6/11) and abs(ring[0][1]) < 1e-12
    print('all numbers of 14.6 agree', STRAY, near)
