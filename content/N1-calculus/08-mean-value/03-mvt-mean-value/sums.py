"""The numbers of N1 8.3, and the table of Oliver's drive, which the later tales of the chapter use too.

Nobody in 8.3 may say more about the drive than the two stamps. The table is told in 8.8.

Run: python3 sums.py
"""
from bisect import bisect_right
from itertools import pairwise
from math import cos, pi, sin, sqrt

WAY, TIME, LAW = 9000, 30, 15                                                  # metres, minutes, kilometres an hour
MEAN = 18
FINE_FROM, PURSE = 15, 12                                                      # one crown for each km/h above fifteen
# minutes after 10.00 and speed in kilometres an hour; in between the speed changes evenly
TABLE = ((0, 0), (4, 27), (10, 27), (13, 0), (14, -13.5), (15, 0), (19, 27), (26, 27), (30, 0))


def speed(t):
    """Kilometres an hour, t minutes after 10.00."""
    i = min(max(bisect_right([a for a, _ in TABLE], t)-1, 0), len(TABLE)-2)
    (a, u), (b, v) = TABLE[i], TABLE[i+1]
    return u+(v-u)*(t-a)/(b-a)


def place(t):
    """Metres from the first post, t minutes after 10.00."""
    s = 0
    for (a, u), (b, v) in pairwise(TABLE):
        if t <= a: break
        e = min(t, b); w = u+(v-u)*(e-a)/(b-a)
        s += (u+w)/2*1000/60*(e-a)
    return s


def times(v):
    """All minutes at which the speed is exactly v, for a v that is not the speed of a level piece."""
    out = []
    for (a, p), (b, q) in pairwise(TABLE):
        if p != q and min(p, q) <= v <= max(p, q):
            t = a+(b-a)*(v-p)/(q-p)
            if not out or abs(out[-1]-t) > 1e-9: out.append(t)
    return out


# the drive of the pictures: somebody's, not Oliver's
def drawn(t):
    """Kilometres after t minutes."""
    return 9*(t/30-sin(2*pi*t/30)/(2*pi))


def drawn_speed(t):
    return 18*(1-cos(2*pi*t/30))


if __name__ == '__main__':
    assert [round(place(a), 1) for a, _ in TABLE] == [0, 900, 3600, 4275, 4162.5, 4050, 4950, 8100, 9000]
    assert WAY/TIME*60/1000 == MEAN and [round(t, 2) for t in times(18)] == [2.67, 11, 17.67, 27.33]
    assert (MEAN-FINE_FROM, 27-FINE_FROM) == (3, PURSE)
    # the legs of the guests: three people and a cat
    assert (3*2+4)/4 == 2.5 and (12+24)/2 == MEAN
    # the second sledge: at eighteen it makes 300 metres a minute
    assert MEAN*1000/60 == 300 and 300*TIME == WAY
    # the drive in the pictures
    assert drawn(0) == 0 and abs(drawn(30)-9) < 1e-12 and round(.3*7.5-drawn(7.5), 2) == 1.43 and round(drawn(22.5)-.3*22.5, 2) == 1.43
    assert abs(drawn_speed(7.5)-18) < 1e-9 and abs(drawn_speed(22.5)-18) < 1e-9 and abs(drawn(15)-4.5) < 1e-9
    # the root of 101
    assert 10.045 < sqrt(101) < 10.05 and 1/20 == .05 and 1/22 > .045
    # puzzles: 100 km in 70 minutes; the parabola; two sledges, 9 km and 6 km
    assert round(100/70*60, 1) == 85.7
    assert (1**2-0)/1 == 2*.5 and (9-1)/(3-1) == 2*2 and 9/6 == 1.5
    # the jumping drive of the play: 15 minutes at 12 and 15 minutes at 24
    assert 12/4+24/4 == 9
    print('ok')
