"""The numbers of N1 8.8: the portrait of the drive, the poles of the road, the six songs, and the curves of the secret and the puzzles.

Run: python3 sums.py
"""
import runpy
from pathlib import Path

DRIVE = runpy.run_path(str(Path(__file__).parent.parent/'03-mvt-mean-value'/'sums.py'))
TABLE, speed, place, times = (DRIVE[k] for k in ('TABLE', 'speed', 'place', 'times'))
POLE, SONG = 75, 12                                                            # metres from pole to pole, and the speed at which the runner sings


def pole(t):
    return place(t)/POLE


def songs():
    return sorted(times(SONG)+times(-SONG))


def cubic(x):
    return x**3-3*x


def ratio(x):
    return x/(1+x*x)


def quartic(x):
    return x**4-4*x**3


if __name__ == '__main__':
    near = lambda a, b: abs(a-b) < 1e-9                                        # noqa: E731
    # the poles that Oliver names
    assert all(near(pole(t), p) for t, p in ((0, 0), (4, 12), (10, 48), (13, 57), (14, 55.5), (15, 54), (19, 66), (26, 108), (30, 120)))
    assert 120*POLE == 9000 and (15-13)*60 == 120
    # ten numbers from pole to pole, one number a second: 27 kilometres an hour; the law wants eighteen numbers
    assert near(POLE/10*3.6, 27) and near(POLE/18*3.6, 15) and near(pole(4.5)-pole(4), 3) and 27-15 == 12
    # the songs: four forward, two backward and close together
    assert [round(t, 2) for t in songs()] == [1.78, 11.67, 13.89, 14.11, 16.78, 28.22] and [t for t in songs() if speed(t) < 0] == songs()[2:4]
    # flat twice, backwards only between the two places, and the bend changes at 10.14
    assert near(speed(13), 0) and near(speed(15), 0) and all(speed(13+k/50) < 0 for k in range(1, 100)) and near(speed(14), -13.5)
    # the letter fell out at pole 54, on the way there
    first = next(k/1000 for k in range(10000, 13000) if pole(k/1000) >= 54)
    assert 11.26 < first < 11.28 and 15 < speed(first) < 16
    # without the letter only the first song and the last one are left; backwards at ten at the most there are four
    assert len([t for t in songs() if t < 4 or t > 26]) == 2 and len(times(SONG)) == 4
    # the cubic, the quotient and the quartic
    assert (cubic(-1), cubic(1), cubic(0), cubic(-2), cubic(2)) == (2, -2, 0, -2, 2)
    assert all(cubic(x/9)+3*x/9 > 0 for x in range(1, 9)) and all(cubic(-x/9)-3*x/9 < 0 for x in range(1, 9))
    assert ratio(1) == .5 and max(ratio(k/100) for k in range(-900, 901)) == .5 and all(near(2*x*(x*x-3), 0) for x in (0, 3**.5, -3**.5))
    assert (quartic(3), quartic(2), quartic(0), quartic(4)) == (-27, -16, 0, 0) and min(quartic(k/100) for k in range(-200, 500)) == -27
    d1, d2 = lambda x: 4*x**3-12*x*x, lambda x: 12*x*x-24*x                    # noqa: E731
    assert d1(-1) < 0 and d1(1) < 0 and d1(4) > 0 and d2(-1) > 0 and d2(1) < 0 and d2(3) > 0
    print('ok')
