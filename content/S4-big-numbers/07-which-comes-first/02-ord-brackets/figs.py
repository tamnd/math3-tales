"""The pictures of Two Hands on a Note: two tables, a line of numbers, and what becomes of two hands when one draws round them."""
# ruff: noqa: E501
import sys
from pathlib import Path

import kit
from lighthouse import CREAM, DARK, INK, RED, ROOMS, STONE, WOOD, guest, quay
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from kitchen import EDGE, SKIN, cup, glass, hand, note  # noqa: E402

TABLES, CUPS, GLASSES = 2, 6, 4
assert (TABLES * CUPS + GLASSES, TABLES * (CUPS + GLASSES)) == (16, 20)
PLAIN, HELD = f'{TABLES} × {CUPS} + {GLASSES}', f'{TABLES} × ({CUPS} + {GLASSES})'
CLOTH = '#dfe9f2'

TEXT = {
    'en': dict(missing='Two tables outside. On the first one stand six cups and four glasses. On the second one stand six cups, and four places are empty.',
               hands='A note with the line 2 × 6 + 4. Two hands lie round 6 + 4.',
               full='Both tables are complete. On each one stand six cups and four glasses.',
               lines='Three pictures: two hands, then only the lines round the two hands, then only two bent lines, left and right.',
               notes='Two notes. Under 2 × 6 + 4 stand two rows of six cups and one row of four glasses. Under 2 × (6 + 4) stand two trays, and each has six cups and four glasses.',
               door='The blue kitchen door has a sign with the name Tibor between two round brackets. Tibor stands before it with a bowl of soup.',
               home='A long strip of paper with the line 2 + 3 × 4 + 1, and two hands beside it.'),
    'vi': dict(missing='Hai chiếc bàn ngoài trời. Bàn thứ nhất có sáu chén và bốn cốc. Bàn thứ hai có sáu chén, còn bốn chỗ để trống.',
               hands='Tờ giấy ghi dòng 2 × 6 + 4. Hai bàn tay ôm quanh 6 + 4.',
               full='Hai chiếc bàn đã đủ. Bàn nào cũng có sáu chén và bốn cốc.',
               lines='Ba hình: hai bàn tay, rồi nét vẽ quanh hai bàn tay, rồi chỉ còn hai nét cong, một trái một phải.',
               notes='Hai tờ giấy. Dưới 2 × 6 + 4 là hai hàng sáu chén và một hàng bốn cốc. Dưới 2 × (6 + 4) là hai khay, mỗi khay sáu chén và bốn cốc.',
               door='Cửa bếp màu xanh dương treo tấm biển ghi tên Tibor nằm giữa hai dấu ngoặc tròn. Bác Tibor đứng trước cửa, tay bưng bát xúp.',
               home='Một dải giấy dài ghi dòng 2 + 3 × 4 + 1, bên cạnh là hai bàn tay.'),
}


def laid(s, x, y, glasses=True, k=1.0):
    """A long table with six cups behind and four glasses in front, 300 wide. (x, y) is the middle of its front edge."""
    for side in (-1, 1):
        s.rect(x + side * 128 * k - 8, y, 16, 44 * k, WOOD, DARK, 2)
    s.poly([(x - 134 * k, y - 104 * k), (x + 134 * k, y - 104 * k), (x + 156 * k, y), (x - 156 * k, y)], CLOTH, DARK, 2)
    s.rect(x - 156 * k, y, 312 * k, 15 * k, '#c9d8e4', DARK, 2)
    for i in range(CUPS):
        s.add(cup(x + (i - 2.5) * 43 * k - 3, y - 64 * k, 1.08 * k))
    for i in range(GLASSES):
        gx = x + (i - 1.5) * 66 * k
        if glasses:
            s.add(glass(gx, y - 9 * k, 1.0 * k))
        else:
            s.ring(gx, y - 16 * k, 17 * k, 9 * k, INK, 2.2, '4 4')


def outside(name, second):
    def picture(lang, t):
        s = Sheet(700, 330)
        quay(s, 170, door_at=None)
        laid(s, 180, 262)
        laid(s, 520, 262, second)
        s.save(name, lang, t['full' if second else 'missing'])
    return picture


def held(lang, t):
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#b9895a')
    for y in (66, 150, 238):
        s.line(0, y, 700, y, '#a5713f', 2)
    note(s, 320, 150, 580, 190)
    s.text(96, 172, f'{TABLES}', size=64, bold=True)
    s.text(176, 172, '×', size=64, bold=True)
    s.text(398, 172, f'{CUPS} + {GLASSES}', size=64, bold=True)
    s.add(hand(284, 168, 1.5, -1), hand(512, 168, 1.5, 1))
    s.save('02', lang, t['hands'])


def outline(x, y, k, side):
    """Only the pencil line round the hand of kitchen.hand."""
    d = 'M-38 52 C-48 30 -46 -50 -10 -74 C0 -78 6 -68 2 -62 C12 -62 12 -52 6 -48 C18 -48 18 -38 10 -34 C20 -36 22 -24 14 -20 C-2 -6 -8 10 -8 34 C0 38 6 32 10 24 C16 18 24 26 20 34 C12 48 4 54 -6 56'
    return f'<g transform="translate({x} {y}) scale({-side * k} {k})"><path d="{d}" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>'


def to_lines(lang, t):
    s = Sheet(700, 270)
    for i in range(3):
        x = 120 + i * 230
        note(s, x, 130, 206, 216)
        if i < 2:
            s.arrow(x + 106, 130, x + 124, 130, INK, 4, head=13)
    s.add(hand(82, 142, .95, -1), hand(158, 142, .95, 1))
    s.add(outline(312, 142, .95, -1), outline(388, 142, .95, 1))
    s.path('M552 66 Q520 130 552 194 M608 66 Q640 130 608 194', stroke=INK, width=6, extra='stroke-linecap="round"')
    s.save('04', lang, t['lines'])


def two_notes(lang, t):
    s = Sheet(700, 430)
    s.rect(0, 0, 350, 430, '#fbf3e2')
    s.rect(350, 0, 350, 430, '#eaf1ee')
    note(s, 175, 58, 290, 76, PLAIN, 46)
    note(s, 525, 58, 290, 76, HELD, 46)
    for r in range(TABLES):
        for i in range(CUPS):
            s.add(cup(52 + i * 48, 180 + r * 64, 1.2))
    for i in range(GLASSES):
        s.add(glass(85 + i * 60, 350, 1.3))
    for r in range(TABLES):
        y = 270 + r * 146
        s.rect(376, y - 126, 298, 132, '#dcbb8c', DARK, 2, r=10)
        for i in range(CUPS):
            s.add(cup(402 + i * 47, y - 84, 1.12))
        for i in range(GLASSES):
            s.add(glass(435 + i * 60, y - 8, 1.1))
    s.save('05', lang, t['notes'])


def the_door(lang, t):
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, ROOMS[0])
    for i, y in enumerate(range(30, 340, 52)):
        for x in range(-40 + (i % 2) * 50, 700, 104):
            s.rect(x, y, 60, 20, STONE, r=7, opacity=.8)
    s.rect(0, 346, 700, 54, '#dcbb8c', DARK, 2)
    s.path('M206 352 V120 Q206 24 350 24 Q494 24 494 120 V352 Z', fill='#3f78b5', stroke=DARK, width=10)
    for x in (278, 350, 422):
        s.line(x, 40, x, 346, '#2f5f92', 2)
    s.dot(232, 220, '#d9a63a', 9)
    s.path('M300 92 L350 66 L400 92', stroke=INK, width=2.4)
    s.rect(238, 92, 224, 80, CREAM, DARK, 3, r=6)
    s.text(350, 148, '(Tibor)', size=50, bold=True)
    s.add(guest('tibor', 578, 386, 1.45, -1, 4))
    s.path('M470 198 H536 Q532 232 510 232 H496 Q474 232 470 198 Z', fill='#5b86a8', stroke=INK, width=2.4)
    s.path('M486 190 q-5 -8 0 -15 t0 -15 M503 190 q-5 -8 0 -15 t0 -15 M520 190 q-5 -8 0 -15 t0 -15', stroke='#fff', width=3)
    s.save('06', lang, t['door'])


def strip_at_home(lang, t):
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#eef3ee')
    s.rect(24, 52, 652, 92, '#fffdf6', DARK, 2)
    for i, words in enumerate(('2', '+', '3', '×', '4', '+', '1')):
        s.text(72 + i * 93, 118, words, size=58, bold=True)
    s.add(hand(250, 226, .95, -1, '#2f6f8f'), hand(450, 226, .95, 1, '#2f6f8f'))
    s.save('07', lang, t['home'])


def draw(lang, t, num):
    for picture in (outside('01', False), held, outside('03', True), to_lines, two_notes, the_door, strip_at_home):
        picture(lang, t)


both(draw, TEXT)
