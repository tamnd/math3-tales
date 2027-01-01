"""The pictures of tale S2 7.5: a board with 286 + 315, four folded answers, and a parrot who laughs at three of them.

Each wrong answer is worked out here from its slip, so the number on the paper is the number of the text.
"""
import runpy
from pathlib import Path

import kit
from lane import DARK, GOLD, INK, WOOD, columns, kip, lane
from sheet import Sheet, both

F = runpy.run_path(str(Path(__file__).resolve().parent.parent / 'fair.py'))
tag, stall, note, laughing, asleep, toffee_apple, crowd = (F[n] for n in 'tag stall note laughing asleep toffee_apple crowd'.split())
A, B = 286, 315
RIGHT = A + B
BESIDE = int(f'{200 + 300}'[0] + f'{8 + 1}' + f'{6 + 5}')                       # 5, 9 and 11 beside each other
NO_CARRY = (2 + 3) * 100 + ((8 + 1 + 1) % 10) * 10 + (6 + 5) % 10               # the second small 1 is forgotten
assert (RIGHT, BESIDE, NO_CARRY) == (601, 5911, 501) and RIGHT - B == A
ROUND = 290 + 320
assert ROUND == 610 and abs(ROUND - RIGHT) <= 10 and 602 % 10 != (6 + 5) % 10
assert 47 + 36 == 83 and 83 - 36 == 47 and 90 - 73 == 17 and 58 + 27 == 85 and 452 - 167 == 285 and 611 - B == 296
TEXT = {'en': dict(ha='ha!'), 'vi': dict(ha='ha!')}
SUM = f'{A} + {B}'


def box(x, y, k=1.0):
    """The box for the slips with a slot, 120 x 60 times k, standing on (x, y)."""
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{DARK}" stroke-width="3" stroke-linejoin="round"><rect x="-60" y="-60" width="120" height="60" rx="4" fill="#a9cbe9"/><rect x="-34" y="-42" width="68" height="8" rx="4" fill="{INK}"/></g>'


def scene(slip, t, mood, turn=-4):
    """Above the board, at the left one open slip, at the right Kip on the box."""
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#f3e4c8')
    s.rect(0, 272, 700, 58, WOOD)
    s.add(tag(190, 46, SUM, 1.25, 190), note(190, 180, slip, 1.75, turn), box(510, 276, 1.15))
    if mood == 'laughs':
        laughing(s, 500, 206, 1.25, -1, t['ha'])
    else:
        s.add(asleep(510, 206, 1.25, -1))
    return s


def draw(lang, t, num):
    s = Sheet(700, 390)
    lane(s, 130, houses=False)
    s.add(crowd(20, 262, 4, 2, 1.1))
    stall(s, 330, 360, 1.35, SUM)
    top = 360 - 100 * 1.35
    s.add(toffee_apple(232, top, 1.15), box(390, top, .95), f'<clipPath id="slot"><rect x="330" y="{top - 120:.1f}" width="100" height="{120 - 36:.1f}"/></clipPath><g clip-path="url(#slot)">{note(372, top - 42, "", .6, -6, folded=True)}</g>', kip(414, top - 57, .68, -1))
    s.add(kit.person('alice', 640, 372, 1.4, -1, 20), kit.person('oliver', 572, 372, 1.35, -1, -62))
    s.save('01', lang, 'The ticket stall with the board 286 + 315, a toffee apple, folded slips, and Kip on the box')

    scene(BESIDE, t, 'laughs').save('02', lang, 'An open slip with 5911, and Kip on the box laughs')
    scene(602, t, 'laughs', 3).save('03', lang, 'An open slip with 602, and Kip on the box laughs')
    scene(NO_CARRY, t, 'laughs', -2).save('04', lang, 'An open slip with 501, and Kip on the box laughs')

    s = Sheet(700, 205)
    at = lambda n: 62 + (n - 500) * 4.9                                          # noqa: E731
    s.rect(at(600), 84, at(620) - at(600), 62, GOLD, opacity=.75, r=4)
    s.line(20, 115, 680, 115, INK, 4)
    for n in range(500, 626):
        if n % 10 == 0:
            big = n % 100 == 0
            s.line(at(n), 115 - (20 if big else 11), at(n), 115 + (20 if big else 11), INK, 5 if big else 2.6)
    for n in (500, 600, ROUND, 620):
        s.text(at(n), 178, n, size=23, bold=True)
    for side in (-1, 1):
        for i in (0, 1):
            a, b = at(ROUND + side * 5 * i), at(ROUND + side * 5 * (i + 1))
            s.add(f'<path d="M{a:.1f} 82 Q{(a + b) / 2:.1f} 48 {b:.1f} 82" fill="none" stroke="#2f66ad" stroke-width="3.4" stroke-linecap="round"/>')
            s.text((a + b) / 2, 56, 5, '#2f66ad', size=21, bold=True)
    s.add(note(at(NO_CARRY) + 66, 46, NO_CARRY, .8, 4))
    s.arrow(at(NO_CARRY) + 30, 82, at(NO_CARRY) + 2, 112, '#c2410c', 4, head=13)
    s.dot(at(NO_CARRY), 115, '#c2410c', 7)
    s.save('05', lang, 'A line with a yellow part from 600 to 620 around 610, and the slip 501 far to the left of it')

    scene(RIGHT, t, 'asleep', 2).save('06', lang, 'An open slip with 601, and Kip on the box has his eyes closed')

    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, '#cfa673')
    columns(s, 110, 34, RIGHT, B, '−', way=lang, steps=0)
    s.add(tag(510, 90, SUM, 1.25, 190), note(510, 196, RIGHT, 1.2, 2))
    s.save('07', lang, 'The page of the squared book with 601 minus 315, and the place for the answer is empty')

    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#f3ead8')
    s.add(tag(350, 56, '47 + 36', 1.4, 160))
    for x, y, n, turn in ((100, 160, 713, -4), (266, 214, 82, 3), (432, 160, 73, -2), (598, 214, 83, 4)):
        s.add(note(x, y, n, .95, turn))
    s.save('08', lang, 'A sheet with 47 + 36 and four slips: 713, 82, 73 and 83')


both(draw, TEXT)
