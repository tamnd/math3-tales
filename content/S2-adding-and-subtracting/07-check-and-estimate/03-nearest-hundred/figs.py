"""The pictures of tale S2 7.3: the way from 349 to the nearest hundred, once with a rest at 350 and once without.

The distances are checked with asserts. A small perch stands at each ten, and a big one with a red bar at each hundred.
"""
import runpy
from math import cos, radians, sin
from pathlib import Path

import kit
from lane import DARK, GOLD, INK, RUST, STRIP, cloud, jump, kip, wall
from sheet import Sheet, both

F = runpy.run_path(str(Path(__file__).resolve().parent.parent / 'fair.py'))
perch, grass, asleep, nut = (F[n] for n in 'perch grass asleep nut'.split())
NUTS, LOW, HIGH, MIDDLE = 349, 300, 400, 350
STRING = NUTS - LOW
SKY, Y = '#dff0f4', 240
TOP = Y - 42


def nearest(n, step):
    return (n + step // 2) // step * step


assert STRING == 49 and HIGH - NUTS == 51 and NUTS + STRING == 398
assert nearest(NUTS, 10) == MIDDLE and nearest(MIDDLE, 100) == HIGH and nearest(NUTS, 100) == LOW
assert [nearest(n, 100) for n in (168, 120, 149, 151, 195, 620, 680, 449)] == [200, 100, 100, 200, 200, 600, 700, 400]
assert nearest(nearest(449, 10), 100) == 500 and nearest(nearest(149, 10), 100) == 200 and nearest(320, 10) == 320
TEXT = {'en': dict(), 'vi': dict()}


def scene(numbers, behind=(), first=295, last=405, night=False, rain=False):
    """The wall with its perches. behind: people who stand behind the wall, so that they hide no mark."""
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#33456b' if night else '#cfdde2' if rain else SKY)
    if night:
        s.add(f'<circle cx="520" cy="60" r="24" fill="{GOLD}"/>', *(f'<circle cx="{a}" cy="{b}" r="2.4" fill="#fff"/>' for a, b in ((210, 40), (300, 90), (420, 34), (640, 100), (590, 30))))
    else:
        s.add(cloud(130, 40, .8), cloud(600, 54, .7))
    s.path('M0 170 Q180 130 360 166 T700 150 V260 H0 Z', fill='#4d6a5c' if night else '#c6d9c0')
    at = lambda n: 50 + (n - first) * 600 / (last - first)                       # noqa: E731
    s.add(*(svg(at) for svg in behind))
    grass(s, Y + 64)
    assert abs(wall(s, 50, Y, 600, first, last, numbers, size=24, stones=False)(NUTS) - at(NUTS)) < .01
    for n in range(0, 1001, 10):
        if 0 <= at(n) <= 700:
            s.add(perch(at(n), TOP, 1, big=n % 100 == 0))
    return s, at


def shells(x, y, k=1.0):
    """What is left of three nuts: three empty halves on (x, y)."""
    return ''.join(f'<path transform="translate({x + d * k:.1f} {y:.1f}) scale({k})" d="M-11 -6 Q-10 4 0 4 Q10 4 11 -6 Z" fill="#b9773a" stroke="{DARK}" stroke-width="2"/>' for d in (-26, 0, 26))


def window(s, at, cx=350, hop=False):
    """A round window in the sky that shows the wall from 348 to 351 larger, with the nuts exactly at 349 and the small perch at 350."""
    cy, r, unit = 82, 74, 44
    s.poly([(cx - 26, cy + 60), (at(NUTS), TOP - 14), (cx + 26, cy + 60)], '#fff', INK, 1.6, opacity=.55)
    s.add(f'<clipPath id="w"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><circle cx="{cx}" cy="{cy}" r="{r}" fill="#eef7f9"/><g clip-path="url(#w)">')
    place = lambda n: cx + (n - 349.5) * unit                                    # noqa: E731
    s.rect(cx - r, cy + 10, 2 * r, r, '#7f6f5d')
    s.rect(cx - r, cy + 4, 2 * r, 9, '#a89782', '#5d5043', 1.5)
    s.line(cx - r, cy + 26, cx + r, cy + 26, '#fff', 4)
    for n in range(347, 353):
        s.line(place(n), cy + (17 if n == 350 else 21), place(n), cy + (35 if n == 350 else 31), '#fff', 3 if n == 350 else 2)
    for n in (NUTS, MIDDLE):
        s.text(place(n), cy + 55, n, '#fff', size=20, bold=True)
    s.add('</g>', perch(place(350), cy + 4, 1))
    if not hop:
        s.add(*(nut(place(349) + dx, cy + dy, .72) for dx, dy in ((-9, -5), (9, -5), (0, -21))))
    else:
        s.add(shells(place(349), cy + 1, .5))
        jump(s, place(349), place(350), cy - 30, 20, RUST)
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="4"/>')


def hat(x, y, k=1.0):
    """A straw hat with its brim on (x, y)."""
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{DARK}" stroke-width="2.4"><path d="M-17 0 Q-18 -24 0 -24 Q18 -24 17 0 Z" fill="#ecc96b"/><ellipse cy="0" rx="34" ry="7" fill="#ecc96b"/><path d="M-17 -5 H17" stroke="{RUST}" stroke-width="5"/></g>'


def holder(who, n, arm, look, k=1.5, foot=300):
    """Somebody behind the wall whose hand is over the number n."""
    shoulder = -82 if who == 'oliver' else -68
    dx = look * k * (7 + 34 * cos(radians(arm)))
    hand = foot + k * (shoulder + 6 - 34 * sin(radians(arm)))
    return lambda at: kit.person(who, round(at(n) - dx, 1), foot, k, look, arm), hand


def draw(lang, t, num):
    s, at = scene([300, 349, 400])
    window(s, at)
    s.add(kip(190, 130, 1.1, 1, fly=True))
    s.save('01', lang, 'The wall with a big red perch at 300 and at 400, small perches between them, and nuts at 349. A round window shows the nuts larger.')

    s, at = scene([300, 349, 400])
    window(s, at, 232, hop=True)
    jump(s, at(350), at(400) - 26, TOP - 42, 50, RUST)
    s.add(kip(at(400), TOP - 41, 1.1, 1), kit.person('alice', at(385), 326, 1.15, 1, 60))
    s.save('02', lang, 'Monday: one small hop from 349 to 350, and then a long flight to 400')

    s, at = scene([300, 349, 400], rain=True)
    for i, a in enumerate(range(20, 700, 46)):
        b = 30 + (i * 53) % 90
        s.line(a, b, a - 6, b + 16, '#7f9fb0', 2.6)
    s.add(shells(at(349), TOP - 3, .5))
    jump(s, at(349), at(300) + 26, TOP - 42, 50, '#2f66ad')
    s.add(kip(at(300), TOP - 41, 1.1, -1), kit.person('oliver', at(315), 326, 1.15, -1, 60))
    s.save('03', lang, 'Tuesday in the rain: one flight from 349 to 300')

    a, ha = holder('alice', 349, 8, -1, 1.5, 268)
    o, ho = holder('oliver', 300, 5, 1, 1.5, 286)
    s, at = scene([300, 349, 400], behind=(a, o), first=285)
    assert abs(ho - ha) < 12
    s.line(at(300), ho, at(349), ha, '#c2410c', 5)
    for n, y in ((300, ho), (349, ha)):
        s.line(at(n), y + 6, at(n), Y - 24, INK, 2.2, '5 5')
    s.save('04', lang, 'Alice holds a string at 349, and Oliver pulls its other end back to 300')

    o, ho = holder('oliver', 398, 0, -1, 1.7, 284)
    s, at = scene([390, 400], behind=(o,), first=389, last=403)
    s.add(f'<circle cx="{at(398) + 1.7 * 48:.1f}" cy="{284 - 1.7 * 97:.1f}" r="7.5" fill="#d9523f" stroke="{DARK}" stroke-width="2"/>')
    s.line(0, ho - 6, at(398), ho, '#c2410c', 6)
    s.line(at(398), ho + 6, at(398), Y - 10, INK, 2.2, '5 5')
    s.save('05', lang, 'The other side, drawn larger: the string comes from the left and ends before the red perch of 400')

    s, at = scene([300, 350, 400], night=True)
    s.add(asleep(at(300), TOP - 41, 1.1, 1), hat(at(350), TOP - 30, 1))
    s.save('06', lang, 'Night: Kip sleeps on the red perch at 300, and a straw hat hangs on the small perch at 350')

    s = Sheet(700, 230)
    s.rect(0, 0, 700, 230, '#f3ead8')
    place = lambda n: 50 + (n - 100) * 6                                         # noqa: E731
    s.poly([(50, 66), (350, 84), (350, 164), (50, 146)], STRIP[0], INK, 2.4)
    s.poly([(350, 84), (650, 66), (650, 146), (350, 164)], '#efe6d2', INK, 2.4)
    for n in range(110, 200, 10):
        if n != 150:
            y = 146 + 18 * (1 - abs(n - 150) / 50)
            s.line(place(n), y - 20, place(n), y - 3, INK, 2.4)
    s.text(92, 118, 100, size=28, bold=True)
    s.text(608, 118, 200, size=28, bold=True)
    s.line(350, 84, 350, 164, RUST, 4, '8 7')
    s.save('07', lang, 'A paper strip from 100 to 200 with a fold in the middle and a thin mark at each ten')


both(draw, TEXT)
