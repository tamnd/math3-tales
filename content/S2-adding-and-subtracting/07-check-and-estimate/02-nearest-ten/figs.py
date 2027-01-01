"""The pictures of tale S2 7.2: Kip flies from a number on the white line to the nearest ten, and at 45 he cannot choose.

The steps are counted with asserts. A perch stands at each ten.
"""
import runpy
from pathlib import Path

import kit
from lane import CREAM, GOLD, INK, RUST, cloud, jump, kip, wall
from sheet import Sheet, both

F = runpy.run_path(str(Path(__file__).resolve().parent.parent / 'fair.py'))
perch, dizzy, grass, tilted, nut = (F[n] for n in 'perch dizzy grass tilted nut'.split())


def nearest(n, step=10):
    """The nearest multiple of step; from the middle one goes up, as the lane has agreed."""
    return (n + step // 2) // step * step


assert [(n, nearest(n), abs(nearest(n) - n)) for n in (47, 43, 38)] == [(47, 50, 3), (43, 40, 3), (38, 40, 2)]
assert 47 - 40 == 7 and 50 - 43 == 7 and 38 - 30 == 8
assert 45 - 40 == 50 - 45 == 5 and nearest(45) == 50
assert [n for n in range(41, 50) if nearest(n) == 40] == [41, 42, 43, 44]
TEXT = {'en': dict(), 'vi': dict()}


def scene(first, last, numbers, high=330, y=240, big=None):
    """The wall with a perch at each ten, in front of the sky."""
    s = Sheet(700, high)
    s.rect(0, 0, 700, high, '#dff0f4')
    s.add(cloud(130, 46, .8), cloud(560, 60, .7))
    s.path('M0 170 Q180 130 360 166 T700 150 V260 H0 Z', fill='#c6d9c0')
    grass(s, y + 64)
    at = wall(s, 60, y, 580, first, last, numbers, size=24, stones=False)
    for n in range(0, 1001, 10):
        if 0 <= at(n) <= 700:
            s.add(perch(at(n), y - 42, 1.1))
    return s, at


TOP = 240 - 42


def draw(lang, t, num):
    s, at = scene(30, 60, [30, 40, 47, 50, 60])
    s.add(tilted(kip(at(47), TOP, 1.15, 1), at(47), TOP, 14), kit.person('alice', at(54), 330, 1.35, -1, 62))
    s.save('01', lang, 'The wall from 30 to 60 with a perch at each ten, and Kip at 47, where there is no perch')

    s, at = scene(30, 60, [30, 40, 43, 50, 60])
    s.add(kip(at(43), TOP, 1.15, 1), kit.person('alice', at(34.4), 330, 1.35, 1, 62))
    s.save('02', lang, 'Kip at 43, between the perches of 40 and 50')

    s, at = scene(25, 55, [30, 38, 40, 50])
    s.add(kip(at(38), TOP, 1.15, -1), nut(at(30), 330 - 1.6 * 122, 1.3), kit.person('oliver', at(30) - 1.6 * 31, 330, 1.6, 1, 66))
    s.save('03', lang, 'Kip at 38, and Oliver points to the perch of 30')

    s, at = scene(29, 42, [30, 38, 40], high=356)
    s.add(kip(at(38), TOP, 1.15, -1))
    s.rect(0, 304, 700, 52, CREAM)                       # the steps go along a light band under the numbers, so that Kip hides none of them
    s.line(0, 304, 700, 304, '#5d5043', 1.5)
    for n in range(30, 38):
        jump(s, at(n + 1) - 3, at(n) + 3, 346, 26, RUST)
    for n in (38, 39):
        jump(s, at(n) + 3, at(n + 1) - 3, 346, 26, '#2f66ad')
    s.save('04', lang, 'Kip stands at 38. Under the wall eight red steps go back to 30, and two blue steps go on to 40')

    s, at = scene(30, 60, [30, 40, 45, 50, 60])
    s.add(tilted(kip(at(45), TOP, 1.15, -1), at(45), TOP, -8))
    s.save('05', lang, 'Kip at 45, and a perch at each side')

    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#dff0f4')
    s.rect(0, 20, 700, 130, '#7f6f5d')
    for row in range(3):
        s.line(0, 50 + 34 * row, 700, 50 + 34 * row, '#6b5c4c', 1.6)
    grass(s, 150)
    s.add(tilted(kip(330, 184, 1.5, 1, beak=True), 330, 184, 180), dizzy(330, 302, 1.5), kit.cat(510, 290, 1.5, look=-1))
    s.save('06', lang, 'Kip lies on his back in the grass under the wall, with his feet in the air, and the black cat looks at him')

    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#dff0f4')
    grass(s, 304)
    at = wall(s, 60, 240, 580, 40, 50, list(range(40, 51)), size=24, stones=False)
    for n in (40, 50):
        s.add(perch(at(n), TOP, 1.2))
    s.arrow(at(45), 222, at(45) + 92, 222, '#fff', 6, head=22)
    s.add(kip(at(50), TOP - 31, 1.15, -1))
    s.save('07', lang, 'The wall from 40 to 50 with each number, and an arrow at 45 that goes to the side of 50')

    s = Sheet(700, 260)
    s.rect(0, 0, 700, 260, '#f3ead8')
    s.rect(40, 120, 620, 84, CREAM, INK, 2, r=4)
    a = lambda n: 80 + (n - 20) * 18                                             # noqa: E731
    s.line(a(20), 150, a(50), 150, INK, 3)
    for n in range(20, 51):
        ten = n % 10 == 0
        s.line(a(n), 150 - (15 if ten else 7), a(n), 150 + (15 if ten else 7), INK, 4 if ten else 2)
        if ten:
            s.rect(a(n) - 19, 82, 38, 50, GOLD, INK, 2.2, r=4)
            s.text(a(n), 194, n, size=24, bold=True)
    s.add(kit.cat(a(33), 142, 1, look=1))
    s.text(a(33), 190, 33, size=20, bold=True)
    s.save('08', lang, 'A paper line from 20 to 50 with a small box at each ten, and a toy cat at 33')


both(draw, TEXT)
