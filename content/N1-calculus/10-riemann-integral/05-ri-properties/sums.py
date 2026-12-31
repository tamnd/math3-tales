"""The numbers of tale 10.5: the meadow cut at 30 and 60, the last piece shared by a slanting path, and the garden that is owed."""
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from meadow import depth, equal, garden, inside, outside, whole

ROW = [0, 20, 30, 40, 60, 80, 100]
PIECES = [(0, 30), (30, 60), (60, 100)]


def near(x):
    """The part of the elder sister, between the road and the path, from 60 to 100."""
    return 100 - F(x)


def far(x):
    """The part of the younger sister, between the path and the river."""
    return depth(x) - near(x)


def part(a, b):
    """Boards and sheets of one piece with the posts of the row."""
    p = [x for x in ROW if a <= x <= b]
    return inside(p), outside(p)


def owed(n):
    """The garden with n equal strips, n even: boards and sheets as land."""
    p = equal(n, 0, 60)
    pairs = [sorted((garden(a), garden(b))) for a, b in zip(p, p[1:], strict=False)]
    return sum(a for a, _ in pairs) * F(60, n), sum(b for _, b in pairs) * F(60, n)


if __name__ == '__main__':
    old = [0, 20, 40, 60, 80, 100]
    assert (inside(old), outside(old)) == (4400, 6400) and (inside(ROW), outside(ROW)) == (4450, 6330)
    assert [part(*p) for p in PIECES] == [(640, 770), (1010, 1480), (2800, 4080)]
    assert 640 + 1010 + 2800 == 4450 and 770 + 1480 + 4080 == 6330 and 130 + 470 + 1280 == 1880 == 6330 - 4450
    assert (24 * 20, 24 * 10 + 29 * 10) == (480, 530) and (36 * 20, 29 * 10 + 36 * 10) == (720, 650)
    areas = [whole(*p) for p in PIECES]
    assert areas == [690, 1230, F(10240, 3)] and sum(areas) == whole(0, 100) == F(16000, 3)
    assert [a * 3 / 100 for a in areas] == [F('20.7'), F('36.9'), F('102.4')] and sum(areas) * 3 / 100 == 160
    # the sisters
    assert [near(60), near(100), far(60), far(100)] == [40, 0, 16, 120]
    assert all(far(x + 1) > far(x) for x in range(60, 100))
    assert (0 * 40, 40 * 40, 16 * 40, 120 * 40, 56 * 40, 160 * 40) == (0, 1600, 640, 4800, 2240, 6400)
    assert 800 + F(7840, 3) == areas[2] and 800 * 3 / 100 == 24 and F(7840, 3) * 3 / 100 == F('78.4')
    for n in (1, 40, 400):
        p = equal(n, 60, 100)
        doubt = outside(p, far) - inside(p, far) + inside(p, near) - outside(p, near)
        assert doubt == F(5760, n) and outside(p) - inside(p) == F(2560, n)
        assert inside(p, far) + outside(p, near) <= inside(p) <= areas[2] <= outside(p) <= outside(p, far) + inside(p, near)
    # the garden
    assert owed(6) == (260, 440) and owed(60)[0] < 360 < owed(60)[1] and 9 * 40 == 360
    assert areas[0] + areas[1] + areas[2] - 360 == F(14920, 3) and F(16000, 3) + 360 == F(17080, 3)
    assert 360 * 3 / 100 == 10.8 and F(14920, 3) * 3 / 100 == F('149.2')
    assert all(garden(x) + F(x * x, 100) == F(60 * x, 100) for x in range(61)) and F(60 * 36, 2) - F(60 * 36, 3) == 1080 - 720 == 360
    assert whole(0, 30) == 600 + 90 and whole(0, 60) == 1200 + 720 and 40 * 40 == 1600 and 104 * 40 == 4160 and far(100) - far(60) == 104
    # the questions
    assert whole(0, 80) - whole(0, 50) == whole(50, 80) == 1890 and 3 * F(1, 3) - 2 * F(1, 2) + 5 == 5 and 20 * 5 - 5 * 20 == 0
    print('ok')
