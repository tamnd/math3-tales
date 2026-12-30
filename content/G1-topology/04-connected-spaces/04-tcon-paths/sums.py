"""The road that shakes in 4.4. Its height over the distance x from the wall is sin(1/x)."""
from math import pi, sin

TIMETABLE = [(0, 'west'), (.25, 'market'), (.5, 'post'), (.75, 'market'), (1, 'east')]


def height(x):
    return sin(1 / x)


def peak(k):
    """The place of the peak number k = 0, 1, 2, ..., seen from the beginning x = 1."""
    return 2 / (pi * (4 * k + 1))


def trough(k):
    return 2 / (pi * (4 * k + 3))


PEAKS = [round(peak(k), 3) for k in range(3)]
TROUGHS = [round(trough(k), 3) for k in range(3)]


def peaks_before(x):
    """How many peaks lie between the beginning 1 and the place x."""
    k = 0
    while peak(k) >= x:
        k += 1
    return k


def hall_or_cupboard(t):
    """A continuous walk from the cupboard into the hall."""
    return 'C' if t == 0 else 'H'


if __name__ == '__main__':
    assert abs(2 * pi - 6.28) < .005 and round(height(1), 2) == .84
    assert PEAKS == [.637, .127, .071] and TROUGHS == [.212, .091, .058]
    for k in range(200):
        assert abs(height(peak(k)) - 1) < 1e-9 and abs(height(trough(k)) + 1) < 1e-9 and peak(k + 1) < trough(k) < peak(k)
    assert peaks_before(.1) == 2 and peaks_before(.01) == 16 and peaks_before(.001) == 159
    # near each place (0, h) of the wall there is a place of the road at the same height: solve sin(1/x) = h far out
    from math import asin
    for h in (-1, -.5, 0, .3, 1):
        x = 1 / (asin(h) + 2 * pi * 1000)
        assert abs(height(x) - h) < 1e-9 and x < .001
    # heights 1 and -1 cannot both be less than 1 away from one height
    assert not any(abs(1 - h / 100) < 1 and abs(-1 - h / 100) < 1 for h in range(-100, 101))
    # hall and cupboard: the times at which the walk is in the open set {H} are all times but 0, an open part of [0, 1]
    assert [hall_or_cupboard(t / 10) for t in range(3)] == ['C', 'H', 'H']
    # the road that calms down, x sin(1/x), comes to height 0
    assert all(abs(x * height(x)) <= x for x in (.1, .01, .001))
    # The road with the wall is connected and not path-connected: handbook 4.4.
    print('ok')
