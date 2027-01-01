"""The pictures of S4 10.5: a large drawer for the kilograms, a small one for at most 999 grams, and nails in bags of 100 g.

Every bag and every packet is drawn from the grams, and the asserts compare them with the tale.
"""
# ruff: noqa: E501
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit
from landing import CREAM, DARK, INK
from sheet import Sheet, both
from shop import BRASS, EUCLID, RED, bag, counter, drawer, inside, kilo, paper, table

BAG, OLD, NEW, TAKE, LATE = 100, (1, 600), (0, 800), 600, 700


def carry(kg, g):
    """A thousand grams move out into the large drawer."""
    return kg + g // 1000, g % 1000


SUM = carry(OLD[0] + NEW[0], OLD[1] + NEW[1])
LOOSE = (OLD[1] + NEW[1]) // BAG
assert SUM == (2, 400) and LOOSE == 14 and OLD[1] <= 999 < OLD[1] + NEW[1]
LEFT = divmod(SUM[0] * 1000 + SUM[1] - TAKE, 1000)
assert LEFT == (1, 800) and SUM[1] < TAKE and LOOSE - TAKE // BAG == LEFT[1] // BAG == 8
assert divmod(LEFT[0] * 1000 + LEFT[1] + LATE, 1000) == (2, 500)
assert divmod(500 + 750, 1000) == (1, 250)

TEXT = {
    'en': dict(knee='A chest from the side. Out of it stands a small drawer that is so full of bags that they stick out over its edge. Edmund presses his knee against it, and Oliver and Alice look on',
               before='Two drawers from above. In the large one lies one packet of 1 kg, in the small one lie six bags of 100 g. Eight more bags of 100 g lie on the table', kg='kg', g='g',
               ten='Fourteen bags of 100 g in three rows. A dashed line goes round two rows of five', after='In the large drawer lie two packets of 1 kg, and in the small one four bags of 100 g',
               back='The small drawer holds four bags. One packet of 1 kg is open, and its ten bags of 100 g stand beside it. In the large drawer one packet is left. A paper says: 600 g, please', order=['600 g,', 'please'],
               late='Both drawers are shut. Edmund holds a parcel of 700 g and has lifted his knee again', parcel='700 g',
               home='Two packets with 500 g and 750 g. Under them are two empty drawers, one for kg and one for g'),
    'vi': dict(knee='Chiếc tủ nhìn từ bên hông. Ngăn kéo nhỏ chìa ra, đầy tới mức các gói đinh nhô cao hơn thành ngăn. Ông Edmund tì đầu gối vào ngăn kéo, Oliver và Alice đứng nhìn',
               before='Hai ngăn kéo nhìn từ trên xuống. Ngăn lớn có một gói 1 kg, ngăn nhỏ có sáu gói 100 g. Trên bàn có thêm tám gói 100 g', kg='kg', g='g',
               ten='Mười bốn gói 100 g xếp thành ba hàng. Một đường nét đứt vòng quanh hai hàng, mỗi hàng năm gói', after='Ngăn lớn có hai gói 1 kg, ngăn nhỏ có bốn gói 100 g',
               back='Ngăn nhỏ có bốn gói. Một gói 1 kg đã mở, mười gói 100 g trong đó nằm bên cạnh. Ngăn lớn còn một gói. Tờ giấy ghi: lấy 600 g', order=['lấy', '600 g'],
               late='Cả hai ngăn kéo đã đóng. Ông Edmund ôm một gói 700 g và lại nhấc đầu gối lên', parcel='700 g',
               home='Hai gói ghi 500 g và 750 g. Bên dưới là hai ngăn kéo trống, một ngăn cho kg, một ngăn cho g'),
}


def chest(s, x, y, out):
    """The chest from the side with its left edge at x, standing at y. out: how far the small drawer stands open."""
    if out:
        for i in range(4):
            s.add(f'<g transform="rotate({(-9, 6, -4, 8)[i]} {x - out + 30 + 40 * i} {y - 128})">{bag(x - out + 30 + 40 * i, y - 130 - (i % 2) * 12, .62, "", 18)}</g>')
        s.rect(x - out, y - 122, out + 10, 56, '#a97c45', DARK, 2.6)
    s.rect(x - out - 12, y - 128, 13, 68, '#8a6238', DARK, 2.6, r=3)
    s.add(f'<circle cx="{x - out - 18}" cy="{y - 78}" r="7" fill="{BRASS}" stroke="{DARK}" stroke-width="2"/>')
    s.rect(x - 12, y - 52, 13, 44, '#8a6238', DARK, 2.6, r=3)
    s.add(f'<circle cx="{x - 18}" cy="{y - 30}" r="7" fill="{BRASS}" stroke="{DARK}" stroke-width="2"/>')
    s.rect(x, y - 212, 220, 208, '#b98a52', DARK, 2.8)
    s.rect(x - 14, y - 226, 250, 16, '#8a6238', DARK, 2.8, r=3)
    for v in (y - 160, y - 108, y - 56):
        s.line(x + 8, v, x + 212, v, '#a07340', 2)


def edmund(s, x, y, k, arm, up=True):
    """Edmund from the side, standing on one leg, with his knee against something."""
    body = kit.person('edmund', x, y, k, 1, arm)
    leg = '<path d="M7 -22.2 L7 -3 L13 -3" fill="none" stroke="#4a4a55" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    assert body.count(leg) == 1                                                         # kit.person draws it so; if that changes, this picture must be looked at again
    s.add(body.replace(leg, '').replace('</g>', '') + '<path d="M2 -32 L32 -40 L25 -14 L31 -13" fill="none" stroke="#4a4a55" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></g>')


def knee(lang, t, num):
    s = Sheet(700, 400)
    inside(s, 300)
    s.add(kit.person('oliver', 60, 372, 1.5, 1), kit.person('alice', 142, 374, 1.5, 1))
    chest(s, 486, 372, 150)
    edmund(s, 246, 374, 2, -10)
    s.save('01', lang, t['knee'])


def bags(s, x, y, n, k=.8, dx=66, dy=58, across=3, skip=()):
    """n bags of 100 g in rows; (x, y) is the middle of the first."""
    for i in range(n):
        if i not in skip:
            s.add(bag(x + dx * (i % across), y + dy * (i // across), k, size=25))


def drawers(s, t, packets, loose, y=26, h=186):
    """The two drawers from above with so many packets of 1 kg and so many bags of 100 g."""
    drawer(s, 34, y, 330, h, t['kg'], 30, 34)
    drawer(s, 444, y, 212, h, t['g'], 30, 34)
    for i in range(packets):
        s.add(kilo(116 + 166 * i, y + h / 2, 1))
    bags(s, 484, y + 36, loose)


def before(lang, t, num):
    s = Sheet(700, 448)
    table(s)
    drawers(s, t, OLD[0], OLD[1] // BAG)
    bags(s, 176, 314, NEW[1] // BAG, .95, 116, 74, 4)
    s.save('02', lang, t['before'])


def ten(lang, t, num):
    s = Sheet(700, 320)
    table(s)
    bags(s, 110, 62, LOOSE, 1.05, 118, 92, 5)
    s.path('M46 14 H644 V200 H46 Z', stroke='#2a6fbb', width=4, extra='stroke-dasharray="12 9"')
    s.save('03', lang, t['ten'])


def after(lang, t, num):
    s = Sheet(700, 280)
    table(s)
    drawers(s, t, SUM[0], SUM[1] // BAG)
    s.save('04', lang, t['after'])


def back(lang, t, num):
    s = Sheet(700, 430)
    table(s)
    drawers(s, t, SUM[0] - 1, SUM[1] // BAG)
    s.path('M34 290 H368 L376 412 H26 Z', fill='#c79a62', stroke=DARK, width=2.4)
    s.path('M34 290 L14 276 M368 290 L388 276', stroke=RED, width=5)
    bags(s, 72, 326, 10, .8, 65, 58, 5)
    s.add(paper(560, 352, 190, 106, t['order'], 32, 3))
    s.save('05', lang, t['back'])


def late(lang, t, num):
    s = Sheet(700, 400)
    inside(s, 300)
    chest(s, 486, 372, 0)
    edmund(s, 350, 374, 2, 2)
    s.rect(398, 142, 84, 56, '#c79a62', DARK, 2.6, r=4)
    s.text(440, 181, t['parcel'], INK, size=25, bold=True)
    s.add(kit.person('alice', 92, 374, 1.5, 1, -25), kit.person('oliver', 186, 372, 1.5, 1, 22), kit.cat(600, 146, .95, EUCLID, -1))
    s.save('06', lang, t['late'])


def home(lang, t, num):
    s = Sheet(700, 430)
    table(s)
    for x, words, colour in ((210, '500 g', '#e9b9a0'), (490, '750 g', '#b9d3a8')):
        s.rect(x - 84, 24, 168, 104, colour, DARK, 2.6, r=6)
        s.rect(x - 64, 52, 128, 50, CREAM, DARK, 2, r=4)
        s.text(x, 88, words, INK, size=32, bold=True)
    drawer(s, 34, 172, 330, 186, t['kg'], 30, 34)
    drawer(s, 444, 172, 212, 186, t['g'], 30, 34)
    s.save('07', lang, t['home'])


for picture in (knee, before, ten, after, back, late, home):
    both(picture, TEXT)
