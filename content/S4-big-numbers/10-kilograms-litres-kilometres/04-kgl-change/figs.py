"""The pictures of S4 10.4: a piano among the beets, the road of 2 km 35 m, and the cart with one seat for the kilometres and three for the metres.

The road is drawn to scale. The digits on the seats are made from the way, and the asserts compare them with the tale.
"""
# ruff: noqa: E501
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit
from landing import CREAM, DARK, INK, WOOD
from lighthouse import tag
from sheet import Sheet, both
from shop import DRIVER, RED, SEATS, beet, cart, counter, field, horse, inside, outdoors, paper, piano, post

KM, M = 2, 35
WAY, NOTE = KM * 1000 + M, int(f'{KM}{M}')
assert WAY == 2035 and NOTE == 235 and WAY - NOTE == 1800 and NOTE < 1000
DIGITS = (str(KM), *f'{M:03d}')                                                         # the driver's seat, then the three seats behind it
assert DIGITS == ('2', '0', '3', '5') and int(''.join(DIGITS)) == WAY
BOX = (3, 50)
assert 3 * 1000 + 50 == 3050

TEXT = {
    'en': dict(field='A piano stands in a field between rows of beets. The driver with a hat scratches his head, and his empty cart with a brown horse stands behind him',
               notes='Two papers lie on a counter. The left one says: 2 km 35 m. The right one says: 235 m', book=['to the barn', '2 km 35 m'], note=['unload after', '235 m'],
               road='A long road from a shop at the left to a barn at the right. A sign with 1 km stands in the middle and a sign with 2 km just before the barn. The piano stands near the shop', piano='235 m',
               ask='The cart from near. On the blue seat at the front stands a 2. The three red seats behind it are empty, and above them float a 3 and a 5', km='km', m='m',
               seats='The same cart. 2 stands on the blue seat, and 0, 3 and 5 stand on the three red seats',
               end='The piano stands in the barn under paper flags. Alice presses a key, and a beet flies out of the top. Oliver, Edmund and the driver look at it',
               home='A sack with a label: 3 kg 50 g. Under it lie three cards: 350 g, 3500 g, 3050 g', label='3 kg 50 g', cards=['350 g', '3500 g', '3050 g']),
    'vi': dict(field='Một chiếc đàn piano đứng giữa ruộng củ dền. Bác đánh xe đội mũ gãi đầu, phía sau là chiếc xe trống và con ngựa nâu',
               notes='Trên quầy có hai tờ giấy. Tờ bên trái ghi: 2 km 35 m. Tờ bên phải ghi: 235 m', book=['tới nhà kho', '2 km 35 m'], note=['dỡ đàn sau', '235 m'],
               road='Một con đường dài từ cửa hàng ở bên trái tới nhà kho ở bên phải. Biển 1 km đứng ở giữa, biển 2 km đứng ngay trước nhà kho. Chiếc đàn đứng gần cửa hàng', piano='235 m',
               ask='Chiếc xe nhìn gần. Trên ghế xanh dương phía trước có số 2. Ba ghế đỏ phía sau còn trống, bên trên là số 3 và số 5', km='km', m='m',
               seats='Vẫn chiếc xe ấy. Số 2 ở trên ghế xanh dương, các số 0, 3, 5 ở trên ba ghế đỏ',
               end='Chiếc đàn đứng trong nhà kho treo cờ giấy. Alice nhấn phím, một củ dền bay vọt ra. Oliver, ông Edmund và bác đánh xe cùng nhìn',
               home='Một bao tải có nhãn: 3 kg 50 g. Bên dưới là ba tấm thẻ: 350 g, 3500 g, 3050 g', label='3 kg 50 g', cards=['350 g', '3500 g', '3050 g']),
}


def turned(s, draw):
    """What draw(sheet) draws, as in a mirror, so that the horse goes to the left and the seats stand in the order in which one writes."""
    other = Sheet(s.w, s.h)
    draw(other)
    s.add(f'<g transform="translate({s.w} 0) scale(-1 1)">{"".join(other.body)}</g>')


def in_field(lang, t, num):
    s = Sheet(700, 390)
    outdoors(s, 130)
    field(s, 222, 4)
    turned(s, lambda o: (cart(o, 150, 250, .8), o.add(horse(400, 250, .8))))
    for i in range(9):
        s.add(beet(30 + 80 * i, 296, .8))
    s.add(piano(190, 346, 1.35), kit.person(DRIVER, 345, 356, 1.5, 1, 128))
    for i in range(8):
        if i not in (2, 3):
            s.add(beet(40 + 88 * i, 378, 1.05))
    s.save('01', lang, t['field'])


def notes(lang, t, num):
    s = Sheet(700, 300)
    inside(s, 400, shelves=False)
    counter(s, 262)
    s.add(paper(190, 140, 290, 170, t['book'], 36, -3, True), paper(512, 146, 270, 150, t['note'], 34, 3, True))
    s.save('02', lang, t['notes'])


def barn(x, y, k):
    """A small barn of red boards that stands at (x, y)."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="2.4" stroke-linejoin="round"><path d="M-46 0 V-54 L0 -92 L46 -54 V0 Z" fill="#b5483a"/>'
            '<path d="M-20 0 V-42 H20 V0 Z" fill="#7a4a2b"/><path d="M-20 0 L20 -42 M20 0 L-20 -42" fill="none" stroke="#fffdf7"/><path d="M-54 -48 L0 -94 L54 -48" fill="none" stroke-width="6"/></g>')


def house(x, y, k):
    """Edmund's shop from outside, with a striped roof over the window."""
    g = '<path d="M-40 0 V-62 H40 V0 Z" fill="#fff6df"/><path d="M-48 -62 L-34 -88 H34 L48 -62 Z" fill="#8a6238"/><path d="M14 0 V-38 H32 V0 Z" fill="#4f8a6b"/><path d="M-32 -14 V-36 H6 V-14 Z" fill="#a9d3e6"/>'
    g += ''.join(f'<path d="M{-34 + 11 * i} -38 h11 l-2 12 h-11 Z" fill="{RED if i % 2 else "#fff"}" stroke-width="1.4"/>' for i in range(4))
    return f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="2.4" stroke-linejoin="round">{g}</g>'


def road(lang, t, num):
    s = Sheet(700, 290)
    outdoors(s, 110)
    x0, px, y = 62, .27, 214                                                           # pixels for one metre
    at = lambda m: x0 + px * m
    s.path(f'M0 {y} H700 V{y + 34} H0 Z', fill='#f0dfb4', stroke='#a98d5a', width=2.4)
    s.add(house(x0 - 14, y, 1))
    for km in (1, 2):
        s.add(post(at(1000 * km), y, 1.15, f'{km} km', 26, 80, -38 if km == 2 else 0))
    s.add(barn(at(WAY) + 42, y, .74))                                                   # its left corner is where the way ends
    for m in (0, 1000, 2000):
        s.line(at(m), y, at(m), y + 34, INK, 3)
    s.path(f'M{at(NOTE) - 22} {y - 4} h110 v-22 h-110 Z', fill='#a47a52')
    s.add(piano(at(NOTE) + 30, y - 8, .46))
    s.line(at(NOTE), y, at(NOTE), y + 34, RED, 5)
    s.line(at(WAY), y, at(WAY), y + 34, RED, 5)
    s.text(at(NOTE), y + 64, t['piano'], size=27, bold=True)
    s.save('03', lang, t['road'])


def near_cart(s, t, digits):
    """The cart from near, with the horse at the left. digits: what stands on the four seats, '' for an empty seat."""
    outdoors(s, 150)
    s.path(f'M0 292 H{s.w} V{s.h} H0 Z', fill='#f0dfb4', stroke='#a98d5a', width=2.4)
    k, x, y = 1.62, 330, 330
    turned(s, lambda o: (o.add(piano(x - 106 * k, y - 58 * k, 1.05)), cart(o, x, y, k), o.add(horse(x + 290 * k, y, 1.35))))
    places = [s.w - (x + u * k) for u in (146, *reversed(SEATS))]
    for i, (u, digit) in enumerate(zip(places, digits, strict=True)):
        top = y - (108 if i == 0 else 88) * k
        if digit:
            s.rect(u - 30, top - 74, 60, 74, CREAM, DARK, 2.6, r=5)
            s.text(u, top - 19, digit, size=54, bold=True)
    return places


def ask(lang, t, num):
    s = Sheet(700, 400)
    places = near_cart(s, t, (DIGITS[0], '', '', ''))
    for u, digit, turn in ((places[1] + 20, '3', -8), (places[2] + 48, '5', 9)):
        s.add(f'<g transform="translate({u} 62) rotate({turn})"><rect x="-30" y="-37" width="60" height="74" rx="5" fill="{CREAM}" stroke="{DARK}" stroke-width="2.6"/><text y="19" text-anchor="middle" font-size="54" font-weight="600" fill="{INK}">{digit}</text></g>')
    signs(s, t, places)
    s.save('04', lang, t['ask'])


def signs(s, t, places):
    """Under the seats: which of them are for km and which for m."""
    s.rect(places[0] - 36, 350, 72, 40, '#3f78b5', DARK, 2.2, r=6)
    s.text(places[0], 380, t['km'], '#fff', size=30, bold=True)
    s.rect(places[1] - 36, 350, places[3] - places[1] + 72, 40, '#b5483a', DARK, 2.2, r=6)
    s.text(places[2], 380, t['m'], '#fff', size=30, bold=True)


def seats(lang, t, num):
    s = Sheet(700, 400)
    signs(s, t, near_cart(s, t, DIGITS))
    s.save('05', lang, t['seats'])


def end(lang, t, num):
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#d9a878')
    for u in range(0, 700, 58):
        s.line(u, 0, u, 310, '#b98652', 2.4)
    s.rect(0, 306, 700, 94, '#e6cf9a')
    s.line(0, 306, 700, 306, DARK, 2.4)
    s.path('M0 24 Q175 84 350 24 Q525 84 700 24', stroke=WOOD, width=3)
    for i, u in enumerate(range(28, 690, 54)):
        y = 24 + 120 * (u % 350 / 350) * (1 - u % 350 / 350)
        s.path(f'M{u - 14} {y} H{u + 14} L{u} {y + 30} Z', fill=('#c8452f', '#3f78b5', '#e0b652', '#5b9a52')[i % 4], stroke=DARK, width=1.6)
    s.add(piano(330, 352, 1.6), kit.person('alice', 180, 372, 1.55, 1, 12), kit.person('oliver', 82, 380, 1.5, 1))
    s.add(kit.person('edmund', 520, 376, 1.55, -1), kit.person(DRIVER, 628, 378, 1.55, -1))
    s.add(f'<g transform="rotate(24 330 148)">{beet(330, 148, 1.15, False)}</g>')
    s.path('M300 178 V160 M360 178 V162 M274 176 L264 162 M386 176 L398 162', stroke=INK, width=3.4, extra='stroke-linecap="round"')
    s.save('06', lang, t['end'])


def home(lang, t, num):
    s = Sheet(700, 370)
    inside(s, 460, shelves=False)
    counter(s, 232)
    s.path('M268 232 Q238 150 306 92 L292 60 Q350 76 408 60 L394 92 Q462 150 432 232 Z', fill='#dcc08c', stroke=DARK, width=2.8)
    s.path('M304 92 H396', stroke='#8a6a35', width=6)
    s.add(paper(350, 168, 156, 54, [t['label']], 32))
    for x, words in zip((125, 350, 575), t['cards'], strict=True):
        s.rect(x - 84, 284, 168, 62, CREAM, DARK, 2.4, r=7)
        s.text(x, 327, words, INK, size=34, bold=True)
    s.save('07', lang, t['home'])


for picture in (in_field, notes, road, ask, seats, end, home):
    both(picture, TEXT)
