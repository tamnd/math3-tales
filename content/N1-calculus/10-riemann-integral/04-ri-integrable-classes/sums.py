"""The numbers of tale 10.4: the Stair Meadow and its crate, a staircase without a first step, the garden with two crates and with low boxes."""
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from meadow import equal, garden, inside, outside


def stairs(x):
    """The Stair Meadow: 10 metres deep before 20, 25 metres before 45, then 40 metres."""
    return 10 if x < 20 else 25 if x < 45 else 40


def tiny(x):
    """The staircase without a first step: 1/n between 1/(n + 1) and 1/n, and 0 at 0."""
    return F(1, int(1 / F(x))) if x else F(0)


STAIRS = {n: (inside(equal(n, 0, 60), stairs), outside(equal(n, 0, 60), stairs)) for n in (6, 12, 60, 600)}


def boxes(n):
    """The heights between board and sheet in the garden for n equal strips."""
    p = equal(n, 0, 60)
    return [(9 if a <= 30 <= b else max(garden(a), garden(b))) - min(garden(a), garden(b)) for a, b in zip(p, p[1:], strict=False)]


if __name__ == '__main__':
    assert [stairs(x) for x in range(0, 61, 10)] == [10, 10, 25, 25, 25, 40, 40]
    assert STAIRS == {6: (1350, 1650), 12: (1425, 1575), 60: (1425, 1455), 600: (1425, 1428)}
    assert 20 * 10 + 25 * 25 + 15 * 40 == 1425
    for n in range(1, 130):
        p = equal(n, 0, 60)
        assert outside(p, stairs) - inside(p, stairs) == F(60 * 30, n)
        q = equal(n, 0, 1)
        assert outside(q, tiny) - inside(q, tiny) == F(1, n)
        w = F(60, n)
        assert sum(boxes(n)) * w <= 18 * w and max(boxes(n)) <= F(6, 10) * w
    assert [tiny(F(1, k)) for k in (1, 2, 3, 10)] == [1, F(1, 2), F(1, 3), F(1, 10)] and tiny(F(2, 5)) == F(1, 2)
    assert F(1800, 1801) < 1
    # the garden, for a difference of one square metre
    assert 18 * F(60, 1080) == 1 and F(6, 10) * F(1, 36) == F(1, 60) and 60 / F(1, 36) == 2160 and 60 * F(1, 60) == 1
    assert sum(boxes(6)) * 10 == 180 and max(boxes(6)) == 5 and boxes(6) == [5, 3, 1, 1, 3, 5]
    pts = [F(k, 3) for k in range(181)]
    assert all(abs(garden(x) - garden(y)) <= F(6, 10) * abs(x - y) for x in pts[::4] for y in pts)
    # a turn inside a strip: five strips
    assert garden(24) == garden(36) == F(864, 100) and 9 - garden(24) == F(36, 100) and boxes(5)[2] == F(36, 100)
    assert all(garden(y) - garden(x) == (y - x) * F(60 - x - y, 100) for x in range(61) for y in range(61))
    # the questions
    assert F(4 * 2, 8000) == F(1, 1000) and 5 * 3 == 15
    print('ok')
