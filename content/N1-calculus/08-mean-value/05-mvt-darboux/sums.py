"""The numbers of N1 8.5: the six strokes in the watchman's book, and a drive beside a grey sledge at twelve.

Run: python3 sums.py
"""
import runpy
from math import acos, cos, pi, sin
from pathlib import Path

DRIVE = runpy.run_path(str(Path(__file__).parent.parent/'03-mvt-mean-value'/'sums.py'))
SONG = 12                                                                      # the runner sings at this speed, forwards and backwards
BACK = DRIVE['times'](-SONG)
STROKES = sorted(DRIVE['times'](SONG)+BACK)                                    # minutes after 10.00; only the order and the gaps are in the book
drawn, drawn_speed = DRIVE['drawn'], DRIVE['drawn_speed']                      # somebody's drive, as in 8.3
FAST = 7.5                                                                     # this drive is at eighteen here


def gap(t):
    """Kilometres before the grey sledge that goes at twelve."""
    return drawn(t)-SONG/60*t


LOW = 30/(2*pi)*acos(1-SONG/18)


def wild(x):
    return x*x*sin(1/x) if x else 0


def wild_slope(x):
    return 2*x*sin(1/x)-cos(1/x) if x else 0


if __name__ == '__main__':
    assert [round(t, 2) for t in STROKES] == [1.78, 11.67, 13.89, 14.11, 16.78, 28.22] and [round(t, 2) for t in BACK] == [13.89, 14.11]
    assert SONG*1000/60 == 200
    # the drive of the picture: slower than twelve at first, at eighteen later, and at twelve at the lowest place of the gap
    assert drawn_speed(0) == 0 and abs(drawn_speed(FAST)-18) < 1e-9 and abs(drawn_speed(LOW)-SONG) < 1e-9 and 0 < LOW < FAST
    assert min(range(0, 7501), key=lambda i: gap(i/1000)) == round(LOW*1000) and gap(LOW) < gap(FAST) < 0
    # the wild curve: slopes near 1 and near -1 as close to nought as one likes, and slope nought at nought itself
    for n in (1, 10, 1000):
        assert wild_slope(1/(2*pi*n)) == -1 or abs(wild_slope(1/(2*pi*n))+1) < 1e-9
        assert abs(wild_slope(1/(2*pi*n+pi))-1) < 1e-9
    assert all(abs(wild(h)/h) <= h for h in (.1, .01, .001))
    # puzzle 3: x^2-x has the slope -1 at 0 and 3 at 2; it is level at 1/2, and the slope is 1 at 1
    d = lambda x: 2*x-1                                                        # noqa: E731
    assert (d(0), d(2), d(.5), d(1)) == (-1, 3, 0, 1)
    print('ok')
