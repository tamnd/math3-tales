"""The numbers of N1 10.2: any posts, the posts of Edmund, and one fence with all posts in it."""
import runpy
from fractions import Fraction as F
from itertools import combinations, pairwise
from pathlib import Path

_m = runpy.run_path(str(Path(__file__).parent.parent/'01-ri-area'/'sums.py'), run_name='meadow')
inside, outside, river, posts, TRUE, PRICE = (_m[k] for k in ('inside', 'outside', 'river', 'posts', 'TRUE', 'PRICE'))

OURS = [10*k for k in range(11)]
HIS = [0, 18, 36, 54, 63, 72, 81, 90, 100]           # true metres from the gate
ROD = F(9, 10)                                       # what the rod of Edmund measures when it says one metre


def both(p, q):
    return sorted({*p, *q})


def doubt(p):
    return outside(p)-inside(p)


if __name__ == '__main__':
    assert [F(x)/ROD for x in HIS[:-1]] == [0, 20, 40, 60, 70, 80, 90, 100] and round(float(100/ROD), 1) == 111.1
    assert (float(inside(HIS)), float(outside(HIS))) == (4778.3, 5959.74) and len(both(OURS, HIS))-2 == 15
    assert int(inside(HIS)/ROD**2) == 5899 and 5899 > outside(OURS) == 5850                                      # the paper
    assert round(5899*PRICE) == 177 and round(5850*PRICE, 1) == 175.5
    assert (float(inside(both(OURS, HIS))), float(outside(both(OURS, HIS))), float(doubt(both(OURS, HIS)))) == (4958.32, 5730.68, 772.36)
    # two spare posts: at 5 and 15, or at 85 and 95
    assert (inside(both(OURS, [5, 15])), outside(both(OURS, [5, 15])), doubt(both(OURS, [5, 15]))) == (4857.5, 5837.5, 980)
    assert (inside(both(OURS, [85, 95])), outside(both(OURS, [85, 95])), doubt(both(OURS, [85, 95]))) == (4937.5, 5757.5, 820)
    one = both(OURS, [95])
    assert inside(one)-inside(OURS) == 5*(river(95)-101) == F(185, 4) and outside(OURS)-outside(one) == 5*(120-river(95)) == F(195, 4) and river(95) == 110.25
    away = [x for x in OURS if x != 90]                                                                        # the post at 90 pulled out
    assert doubt(away) == 1000-170-190+20*(120-84) == 1360
    # the play: four posts anywhere
    best = min(combinations(range(5, 100, 5), 4), key=lambda q: doubt([0, *q, 100]))
    assert best == (30, 50, 70, 85) and doubt([0, *best, 100]) == 1835 and doubt([0, 20, 40, 60, 80, 100]) == 2000
    fine = min(combinations(range(28, 92), 4), key=lambda q: sum((b-a)*(b*b-a*a) for a, b in pairwise((0, *q, 100))))
    assert float(doubt([0, *fine, 100])) == 1821.92
    # the puzzles: x squared from -1 to 2, where the smallest is inside a strip
    low = lambda a, b: 0 if a <= 0 <= b else min(a*a, b*b)                                                      # noqa: E731
    L = lambda p: sum((b-a)*low(a, b) for a, b in pairwise(p))                                                  # noqa: E731
    U = lambda p: sum((b-a)*max(a*a, b*b) for a, b in pairwise(p))                                              # noqa: E731
    assert (L([-1, 2]), U([-1, 2])) == (0, 12) and (L([-1, 0, 1, 2]), U([-1, 0, 1, 2])) == (1, 6)
    h = F(1, 2)
    assert (L([-1, 0, 1, 1+h, 2]), U([-1, 0, 1, 1+h, 2])) == (1+F(5, 8), 2+F(9, 8)+2) == (1.625, 5.125)
    print('ok')
