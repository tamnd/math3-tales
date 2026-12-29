"""Every number of N1 6.4 that a reader can check."""
import runpy
from fractions import Fraction as F
from math import sqrt
from pathlib import Path

path = runpy.run_path(str(Path(__file__).parent.parent/'01-int-ivt'/'sums.py'))
H, GAP, LONG, height = path['H'], path['GAP'], path['LONG'], path['height']
STAFF, ROPE = 4, 8
# the differences from pole 32 down to pole 16, eight metres at a time, in the order in which they are measured
LOG = [height(x-ROPE)-height(x) for x in range(32*GAP, 16*GAP, -ROPE)]


def worst(rope):
    """The largest difference in height between the two ends of a rope, anywhere on the whole path."""
    return max(abs(height(x+rope)-height(x)) for x in range(0, LONG-rope+1))


def wall(a, e=F(1, 2)):
    """The longest rope that is right at the place a in front of the Ice Wall, where the height is 1/x and the staff has the length e."""
    d = e*a*a/(1+e*a)
    assert 1/(a-d)-1/a == e and 1/a-1/(a+d) < e
    return d


if __name__ == '__main__':
    assert 32*GAP//2 == 512 == 16*GAP and len(LOG) == 512//ROPE == 64 and 64*3 == 3*60+12
    # the trial at the door: from pole 64 down to pole 63
    assert [height(LONG)-height(LONG-r) for r in (32, 16, 8)] == [14, 7, F(7, 2)] and 14-STAFF == 10 and 7-STAFF == 3
    # the steepest piece is between pole 52 and pole 59, and there the rope of eight metres is just right
    assert [i for i in range(64) if H[i+1]-H[i] == 16] == list(range(52, 59)) and (worst(32), worst(16), worst(ROPE)) == (16, 8, STAFF)
    # the day: 24 times up, then 40 times down
    ups, downs = [d for d in LOG if d > 0], [d for d in LOG if d < 0]
    assert LOG == ups+downs and (len(ups), len(downs)) == (24, 40) and (sum(ups), sum(downs)) == (33, -74)
    assert 993+33 == 1026 == H[26] and 1026-74 == 952 == H[16] and 32*GAP-24*ROPE == 26*GAP
    assert abs(LOG[24]) == F(1, 2)
    # the Ice Wall
    assert [round(float(wall(F(a, 100)))*100, 1) for a in (85, 50, 30)] == [25.4, 10.0, 3.9]
    for k in range(1, 50):
        assert 1/F(1, k+1)-1/F(1, k) == 1 and F(1, k)-F(1, k+1) == F(1, k*(k+1))
    # with an end at ten centimetres one rope is right for all places
    d = F(1, 200)/(1+F(1, 20))
    assert all(1/F(a, 1000)-1/(F(a, 1000)+d) < F(1, 2) for a in range(100, 990))
    # the puzzles
    assert all(abs(F(x, 100)**2-F(x+5, 100)**2) <= F(1, 10) for x in range(0, 96))
    assert abs(100.05**2-100**2-10.0025) < 1e-9
    assert abs(sqrt(.01)-.1) < 1e-12 and all(sqrt(k/1000+.01)-sqrt(k/1000) <= .1+1e-12 for k in range(0, 991))
