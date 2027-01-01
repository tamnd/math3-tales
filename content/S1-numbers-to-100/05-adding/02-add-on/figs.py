"""The pictures of S1 5.2: six lanterns in a closed box and two beside it. One knocks, says six, and goes on.

The lanterns are data. The asserts hold the count of the tale and show that the usual mistake gives another number.
"""
import runpy
from pathlib import Path

import kit
from landing import DARK, INK, WOOD, guest, harbour, jump
from sheet import Sheet, both

A = runpy.run_path(str(Path(__file__).resolve().parent.parent / 'adding.py'))
lantern, label, word, finger = (A[n] for n in 'lantern label word finger'.split())

INSIDE, OUTSIDE = 6, 2
GOOD = [INSIDE + 1 + i for i in range(OUTSIDE)]                         # the words that the lanterns outside get
WRONG = [INSIDE + i for i in range(OUTSIDE)]                            # Oliver says six again
assert GOOD == [7, 8] and WRONG == [6, 7] and GOOD[-1] != WRONG[-1]

GROUND = 268


def box(s, x, y, k=1.0, lid=True, n=INSIDE):
    """The lantern box, 210 wide and 130 high with its lid; its lower left corner is at (x, y)."""
    s.rect(x, y - 112 * k, 210 * k, 112 * k, '#d6b384', DARK, 2.6, r=4)
    for i in (1, 2):
        s.line(x, y - 112 * k + 37 * k * i, x + 210 * k, y - 112 * k + 37 * k * i, DARK, 1.3)
    for a in (0, 194):
        s.rect(x + a * k, y - 112 * k, 16 * k, 112 * k, WOOD, DARK, 1.8)
    if lid:
        s.rect(x - 8 * k, y - 130 * k, 226 * k, 20 * k, WOOD, DARK, 2.6, r=4)
    label(s, x + 105 * k, y - 55 * k, str(n), round(46 * k))


def place(s, night=False):
    """The landing from near: water and hills behind, boards in front."""
    sky, hill, water, front = ('#33435f', '#3f5a58', '#3d5f78', '#8a6a48') if night else ('#dff0f4', '#c6d9c0', '#9dcbd8', '#cda678')
    s.rect(0, 0, s.w, s.h, sky)
    s.path('M0 130 Q120 84 260 120 T520 110 T700 124 V160 H0 Z', fill=hill)
    s.rect(0, 140, s.w, 90, water)
    s.rect(0, 222, s.w, s.h - 222, front)
    for y in (252, 290, 330):
        if y < s.h:
            s.line(0, y, s.w, y, '#6d5236' if night else '#a47e50', 1.6)


def sleeping_cat(x, y, k=1.0):
    """Euclid as a black loaf; (x, y) is the middle of his base."""
    return (f'<g transform="translate({x} {y}) scale({k})" fill="#26241f"><path d="M-46 0 C-54 -34 -14 -42 10 -36 C34 -34 46 -18 42 0 Z"/><circle cx="34" cy="-17" r="17"/><path d="M22 -28 L22 -46 L34 -34 Z M34 -34 L46 -45 L47 -26 Z"/>'
            '<path d="M-40 -4 C-20 8 10 6 24 -2" fill="none" stroke="#26241f" stroke-width="9" stroke-linecap="round"/><path d="M27 -15 q4 4 8 0 M39 -15 q4 4 8 0" fill="none" stroke="#fffdf7" stroke-width="2" stroke-linecap="round"/></g>')


TEXT = {
    'en': dict(closed='Oliver and Ebba stand beside a closed wooden box with the label 6', open='The box is open and empty, and six lanterns stand in a row beside it', cat='A black cat sleeps on the lid of the box with the label 6, and two lanterns stand beside it',
               wrong='Oliver points at the two lanterns outside, and over them stand the numbers 6 and 7', right='Alice knocks on the box, a 6 stands over it, and two jumps lead to the lanterns with 7 and 8',
               evening='In the evening two lanterns outside the box are lit, and the cat still sleeps on the lid', table='A pot with a closed lid and the label 5 stands on the table, and four spoons lie beside it'),
    'vi': dict(closed='Oliver và bác Ebba đứng cạnh một thùng gỗ đậy kín, trên thùng dán số 6', open='Thùng mở nắp và trống không, sáu chiếc đèn đứng thành một hàng bên cạnh', cat='Chú mèo đen ngủ trên nắp thùng dán số 6, bên cạnh có hai chiếc đèn',
               wrong='Oliver chỉ vào hai chiếc đèn bên ngoài, phía trên đèn là số 6 và số 7', right='Alice gõ vào thùng, trên thùng là số 6, hai bước nhảy dẫn tới hai chiếc đèn có số 7 và số 8',
               evening='Buổi tối, hai chiếc đèn bên ngoài thùng đã thắp sáng, chú mèo vẫn ngủ trên nắp', table='Trên bàn có cái nồi đậy vung dán số 5, bên cạnh là bốn cái thìa'),
}


def draw(lang, t, num):
    # 1: the closed box
    s = Sheet(700, 320)
    place(s)
    s.add(guest('ebba', 150, 290, 1.5, 1, 10))
    box(s, 250, 290)
    s.add(kit.person('oliver', 560, 290, 1.5, -1, 40))
    s.save('01', lang, t['closed'])

    # 2: everything out
    s = Sheet(700, 320)
    place(s)
    box(s, 30, GROUND, .8, lid=False)
    s.path(f'M30 {GROUND - 90} L44 {GROUND - 104} H184 L198 {GROUND - 90} Z', fill='#6b4f30', stroke=DARK, width=2)
    s.rect(206, GROUND - 120, 14, 120, WOOD, DARK, 2.2, r=4)
    row = [(266 + 76 * i, 300) for i in range(INSIDE)]
    assert len(row) == 6
    for x, y in row:
        s.add(lantern(x, y, 1.15))
    s.save('02', lang, t['open'])

    # 3: the cat on the lid
    s = Sheet(700, 340)
    place(s)
    box(s, 120, 300)
    s.add(sleeping_cat(222, 172, 1.25))
    for i in range(OUTSIDE):
        s.add(lantern(440 + 110 * i, 300, 1.35))
    s.save('03', lang, t['cat'])

    # 4: Oliver says six again
    s = Sheet(700, 360)
    place(s)
    box(s, 50, 320)
    s.add(sleeping_cat(152, 192, 1.25))
    for i, n in enumerate(WRONG):
        x = 340 + 100 * i
        s.add(lantern(x, 320, 1.35))
        word(s, x, 168, str(n), 32)
    s.add(kit.person('oliver', 590, 330, 1.6, -1, 4))
    s.save('04', lang, t['wrong'])

    # 5: Alice knocks and goes on
    s = Sheet(700, 360)
    place(s)
    s.add(kit.person('alice', 92, 334, 1.6, 1, 10))
    box(s, 168, 320)
    s.add(sleeping_cat(322, 192, 1.05))
    for a, b in ((-10, -14), (4, -18), (17, -12)):
        s.line(160 + a * .9, 218 + b, 160 + a * 1.7, 218 + b * 1.9, INK, 3)
    xs = [470 + 110 * i for i in range(OUTSIDE)]
    for x in xs:
        s.add(lantern(x, 320, 1.35))
    stops = [226, *xs]
    for a, b in zip(stops, stops[1:]):
        jump(s, a + 26, b - 24, 112, 34)
    for x, n in zip(stops, [INSIDE, *GOOD], strict=True):
        word(s, x, 112, str(n), 32)
    s.save('05', lang, t['right'])

    # 6: the evening
    s = Sheet(700, 340)
    place(s, night=True)
    for x, y in ((90, 40), (210, 70), (350, 34), (480, 62), (610, 40)):
        s.dot(x, y, '#fff3c4', 2.6)
    box(s, 120, 300)
    s.add(sleeping_cat(222, 172, 1.25))
    for i in range(OUTSIDE):
        s.add(lantern(440 + 136 * i, 300, 1.35, lit=True))
    s.save('06', lang, t['evening'])

    # 7: now you
    s = Sheet(700, 330)
    A['table'](s)
    s.add(f'<g stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"><path d="M112 140 H92 V166 H116 M330 140 H350 V166 H326" fill="none" stroke-width="9"/><path d="M112 122 H330 L322 238 Q221 262 120 238 Z" fill="#8fa3ad"/><path d="M104 124 C116 74 326 74 338 124 Q221 142 104 124 Z" fill="#c3d0d6"/><circle cx="221" cy="80" r="11" fill="#3b3a36"/></g>')
    label(s, 221, 192, '5', 42)
    lying = [(424, 140), (524, 166), (420, 214), (524, 240)]
    assert len(lying) == 4 and 5 + len(lying) == 9
    for (x, y), turn in zip(lying, (-8, 6, 4, -6), strict=True):
        s.add(A['spoon'](x, y, .9, turn))
    s.save('07', lang, t['table'])


both(draw, TEXT)
