"""Every number of N1 6.2 that a reader can check: the book of hours, the meeting of the two days, and the fixed points."""
import runpy
from fractions import Fraction as F
from math import sqrt
from pathlib import Path

path = runpy.run_path(str(Path(__file__).parent.parent/'01-int-ivt'/'sums.py'))
H, places = path['H'], path['places']
POLES = [0, 16, 32, 48, 64]


def clock(s):
    a, b = s.split(':')
    return int(a)*60+int(b)


UP = [clock(s) for s in ('8:00', '9:40', '12:10', '14:00', '16:00')]          # Monday, at the poles from below to above
DOWN = [clock(s) for s in ('12:30', '11:25', '10:20', '9:10', '8:00')]        # Tuesday, at the same poles
SOUP = (clock('10:10'), clock('11:10'))                                       # Monday in the hut; the book does not say it


def where(t, times, poles):
    """The pole at the minute t, when he walks evenly between two lines of the book."""
    for (a, p), (b, q) in zip(zip(times, poles, strict=True), zip(times[1:], poles[1:], strict=True), strict=False):
        if a <= t <= b:
            return p+F(t-a, b-a)*(q-p)


HUT = F(676, 32)
MON = ([UP[0], UP[1], *SOUP, *UP[2:]], [0, 16, HUT, HUT, 32, 48, 64])
TUE = (DOWN[::-1], POLES[::-1])
monday, tuesday = lambda t: where(t, *MON), lambda t: where(t, *TUE)
if __name__ == '__main__':
    assert UP == sorted(UP) and DOWN == sorted(DOWN, reverse=True) and H[16] == 952 and H[32] == 993
    # the book alone: at pole 32 the one of Tuesday comes first at 10:20, at pole 16 the one of Monday has been there first
    assert [u < d for u, d in zip(UP, DOWN, strict=True)] == [True, True, False, False, False]
    assert clock('9:40') < clock('10:20') < clock('11:25') < clock('12:10')
    # at 10:20 the one of Monday is below pole 32, at 11:25 above pole 16
    assert monday(clock('10:20')) < 32 == tuesday(clock('10:20')) and monday(clock('11:25')) > 16 == tuesday(clock('11:25'))
    start, end = clock('8:00'), clock('12:30')
    gap = [monday(t)-tuesday(t) for t in range(start, end+1)]
    assert gap[0] == -64 and gap[-1] > 0 and sum(a < 0 <= b for a, b in zip(gap, gap[1:], strict=False)) == 1
    meet = F(676-512, 512)                                                    # the part of the piece 16 to 32 below the hut
    at = clock('11:25')-meet*65
    assert tuesday(at) == HUT and SOUP[0] < at < SOUP[1] and int(at) == clock('11:04')
    assert 16*32 == 512 and places(1000)[0] == 676 and 16 < 676/32 < 32
    # the holes: five of them in one day, each one metre wide
    assert 5 < 512
    # the secret
    f = lambda x: (x*x+1)/3                                                   # noqa: E731
    p = (3-sqrt(5))/2
    assert abs(f(p)-p) < 1e-12 and round(p, 3) == .382 and f(0) == 1/3 and f(1) == 2/3 and f(0) > 0 and f(1) < 1
    # the puzzles
    assert f(.3) > .3 and f(.4) < .4 and round(f(.3), 3) == .363 and round(f(.4), 3) == .387 and f(.35) > .35
    assert 80-10 > 0 > 30-60
    # the cards
    assert abs((30.22-29.22)*1000-1000) < 1                                   # about 1,000 feet for each inch
    s = lambda a, b: 60*a+b                                                   # noqa: E731
    assert s(37, 49)/12 > s(65, 50)/21.1 and int(s(37, 49)/12) == s(3, 9) and round(s(65, 50)/21.1) == s(3, 7)
    assert 2*s(27, 0)+s(11, 50) == s(65, 50) and abs(2*9.1+2.9-21.1) < 1e-9 and s(27, 0)+s(11, 50) == s(38, 50) > s(37, 49)
