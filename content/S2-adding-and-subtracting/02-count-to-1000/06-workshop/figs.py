"""Pictures of the workshop of S2 Chapter 2: the trail of the snail, the line of the play, the strip with two pegs, the strip for the wall, six puzzles and the last step.

ROUND is the round of the play that the text prints, and the asserts check it and the answers of the puzzles.
"""
from itertools import permutations

import kit
from lane import CREAM, DARK, GOLD, INK, TINT, TRAY, TRAYS, cart, lane, rod, table, wall, willow
from sheet import Sheet, both

SNAIL, ROUND = 712, [(500, 1), (750, -1), (600, 1), (700, 1), (720, -1), (710, 1), (712, 0)]
assert all((SNAIL > n) - (SNAIL < n) == way for n, way in ROUND) and len(ROUND) == 7
possible, questions = 1001, 0                                                     # ask for the middle each time: how many questions are enough?
while possible:
    possible, questions = possible // 2, questions + 1
assert questions == 10
PEGS = (400, 500)
WORDS, NEXT = (197, 198, 199), (200, 201)
TRAY_NUMBER = (4, 9, 9)
LEAF = 670
CRATES = (398, 401, 389)
DIGITS = (3, 0, 8)
assert sum(PEGS) // 2 == 450 and NEXT == (199 + 1, 199 + 2) and 499 + 1 == 500
assert 635 + 10 == 645 and 635 + 100 == 735 and sorted(CRATES) == [389, 398, 401]
made = [100 * a + 10 * b + c for a, b, c in permutations(DIGITS) if a]
assert sorted(made) == [308, 380, 803, 830] and 900 + 100 == 990 + 10 == 1000
GRASS, WOOD = '#b7cf96', '#c9a06a'


def snail(x, y, k=1.0):
    """The snail of the tale 2.4; (x, y) is the middle of its foot."""
    return (f'<g transform="translate({x:.1f} {y}) scale({k})" stroke="{DARK}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"><path d="M-36 0 Q-20 -10 0 -9 L22 -11 Q24 -28 33 -28 Q43 -27 41 -14 Q39 0 26 0 Z" fill="#e6cfa2"/><path d="M33 -27 L29 -42 M37 -27 L42 -41" fill="none"/>'
            f'<circle cx="29" cy="-43" r="2.6" fill="{INK}"/><circle cx="42" cy="-42" r="2.6" fill="{INK}"/><path d="M33 -12 q4 2 6 -1" fill="none"/><circle cx="0" cy="-23" r="21" fill="#d98a4a"/><path d="M0 -23 q5 -5 7 1 q1 8 -8 8 q-10 -1 -9 -11 q2 -11 13 -10 q12 2 12 14" fill="none"/></g>')


def thumb(x, y, w):
    """A thumb of the width w that comes from below; (x, y) is its tip."""
    h = w / 2
    return (f'<path d="M{x - h} 310 V{y + h} A{h} {h} 0 0 1 {x + h} {y + h} V310 Z" fill="#f3c9a0" stroke="{DARK}" stroke-width="2.4"/>'
            f'<path d="M{x - h * .62:.1f} {y + h * 1.5:.1f} V{y + h * .95:.1f} A{h * .62:.1f} {h * .62:.1f} 0 0 1 {x + h * .62:.1f} {y + h * .95:.1f} V{y + h * 1.5:.1f} Q{x} {y + h * 1.85:.1f} {x - h * .62:.1f} {y + h * 1.5:.1f} Z" fill="#fbe6d6" stroke="#b98a68" stroke-width="1.6"/>')


def sky(s, y):
    s.rect(0, 0, s.w, y, '#dff0f4')
    s.path(f'M0 {y - 100} Q{s.w * .3} {y - 140} {s.w * .6} {y - 105} T{s.w} {y - 112} V{y} H0 Z', fill='#c6d9c0')


def card(s, x, y, word, w=86, h=92, fill='#fffdf7', edge=DARK, size=46):
    """A card with its middle at (x, y)."""
    s.rect(x - w / 2, y - h / 2, w, h, fill, edge, 3, r=8)
    if word:
        s.text(x, y + size * .35, word, size=size, bold=True)


def peg(x, y, colour):
    """A clothes peg that bites a strip of paper from above, with its tip at (x, y)."""
    return f'<g transform="translate({x} {y})" stroke="{DARK}" stroke-width="2.4" stroke-linejoin="round"><path d="M-13 -74 L-3 -74 L0 -34 L0 22 L-9 22 Z" fill="{colour}"/><path d="M13 -74 L3 -74 L0 -34 L0 22 L9 22 Z" fill="{colour}"/><path d="M-10 -36 H10" stroke-width="5" stroke="#8c9197"/></g>'


def strip(s, x, y, length, h=54, labels=None, tens=True):
    """A paper strip from 0 to 1000 with a seam and a thick mark at each hundred. labels: word for each hundred that has one."""
    s.rect(x - 22, y, length + 44, h, '#fff7dc', DARK, 2.4)
    for n in range(0, 1001, 10 if tens else 100):
        a = x + length * n / 1000
        s.line(a, y, a, y + (h * .5 if n % 100 == 0 else h * .22), INK, 4 if n % 100 == 0 else 1.4)
    for n, word in (labels or {}).items():
        s.text(x + length * n / 1000, y + h + 30, word, size=24, bold=True)


TEXT = {
    'en': dict(trail='Alice stands behind the wall at the mark 431, and a shiny trail runs from there to the right', line='The white line from 0 to 1000 with an arrow at 500', pegs='A paper strip from 0 to 1000 with a clothes peg at 400 and one at 500',
               make='A paper strip with ten equal parts; 0, 100, 200 and 1000 are written on it, and a question mark stands at the seventh mark', words='Five cards: 197, 198, 199 and two empty ones', trays='Four big bundles, nine red bundles and nine loose rods in the trays, and one more rod beside the table',
               leaf='A wall from 600 to 700 with a leaf on the seventh thin mark after 600', crates='Three cards with 398, 401 and 389', cover='On the left a 5 and a 4, each with two covered cards; on the right a 5 and a 5, each with two covered cards',
               digits='Three cards with the digits 3, 0 and 8 above three empty places', cart='Hanno in front of his cart with nine big bundles', step='A large piece of the white line with two thumbs on two steps: one is as wide as the step, and the other is narrower; the snail is on top of the wall'),
    'vi': dict(trail='Alice đứng sau tường ở vạch 431, từ đó có một vệt bóng chạy về bên phải', line='Đường sơn trắng từ 0 tới 1000, có mũi tên ở số 500', pegs='Một băng giấy từ 0 tới 1000, có một cái kẹp ở số 400 và một cái kẹp ở số 500',
               make='Một băng giấy chia mười phần bằng nhau, có ghi 0, 100, 200 và 1000, ở vạch to thứ bảy sau số 0 có dấu hỏi', words='Năm tấm thẻ: 197, 198, 199 và hai thẻ trống', trays='Trong khay có bốn bó to, chín bó đỏ, chín que lẻ, cạnh bàn có thêm một que',
               leaf='Bức tường từ 600 tới 700, một chiếc lá che vạch nhỏ thứ bảy sau số 600', crates='Ba tấm thẻ ghi 398, 401 và 389', cover='Bên trái là chữ số 5 và chữ số 4, sau mỗi chữ số có hai thẻ úp; bên phải là hai chữ số 5, sau mỗi chữ số có hai thẻ úp',
               digits='Ba tấm thẻ có chữ số 3, 0 và 8, bên dưới là ba ô trống', cart='Hanno đứng trước chiếc xe có chín bó to', step='Một đoạn đường sơn trắng vẽ thật to, hai ngón tay cái đặt lên hai bước: một ngón rộng vừa một bước, ngón kia hẹp hơn; ốc sên bò trên tường'),
}


def draw(lang, t, num):
    # 1: the trail
    s = Sheet(700, 340)
    sky(s, 240)
    s.add(willow(40, 198, .9), kit.person('alice', 180, 262, 1.5, 1, 20))
    at = wall(s, 72, 240, 520, 400, 500)
    s.rect(0, 302, 700, 38, GRASS)
    x = at(431)
    s.add(f'<path d="M{x:.1f} 198 Q{x + 120:.1f} 195 {x + 250:.1f} 198 T720 197" fill="none" stroke="#8fb9c4" stroke-width="10" stroke-linecap="round"/><path d="M{x + 4:.1f} 197 Q{x + 120:.1f} 194 {x + 250:.1f} 197 T720 196" fill="none" stroke="#f4fbfc" stroke-width="4" stroke-linecap="round"/>')
    for a, size in ((90, 9), (205, 12), (330, 9), (430, 12)):                      # it shines
        s.add(f'<path d="M{x + a:.1f} {184 - size} L{x + a + 3:.1f} 181 L{x + a + size:.1f} 184 L{x + a + 3:.1f} 187 L{x + a:.1f} {184 + size} L{x + a - 3:.1f} 187 L{x + a - size:.1f} 184 L{x + a - 3:.1f} 181 Z" fill="#ffffff" stroke="#8fb9c4" stroke-width="1.5" stroke-linejoin="round"/>')
    s.line(x, 204, x, 226, GOLD, 4, '5 6')
    s.poly([(x, 236), (x - 9, 221), (x + 9, 221)], fill=GOLD, stroke=DARK, width=1.5)
    s.rect(x - 32, 244, 64, 34, '#fffdf7', DARK, 2, r=5)
    s.text(x, 269, '431', size=23, bold=True)
    s.save('01', lang, t['trail'])

    # 2: the line of the play
    s = Sheet(700, 250)
    sky(s, 150)
    at = wall(s, 36, 150, 628, 0, 1000, size=19)
    s.rect(0, 212, 700, 38, GRASS)
    s.rect(at(500) - 48, 24, 96, 50, '#fffdf7', DARK, 2.6, r=7)
    s.text(at(500), 60, '500', size=34, bold=True)
    s.poly([(at(500), 124), (at(500) - 13, 96), (at(500) + 13, 96)], fill=GOLD, stroke=DARK, width=2)
    s.save('02', lang, t['line'])

    # 3: two pegs
    s = Sheet(700, 230)
    s.rect(0, 0, 700, 230, '#e9d3ac')
    strip(s, 40, 108, 620, labels={0: '0', 400: '400', 500: '500', 1000: '1000'})
    s.add(peg(40 + 620 * .4, 108, WOOD), peg(40 + 620 * .5, 108, WOOD))
    s.save('03', lang, t['pegs'])

    # 4: the strip for the wall
    s = Sheet(700, 190)
    s.rect(0, 0, 700, 190, '#f3e4c8')
    strip(s, 40, 58, 620, labels={0: '0', 100: '100', 200: '200', 1000: '1000'})
    s.rect(40 + 620 * .7 - 17, 118, 34, 38, '#fffdf7', DARK, 2.4, r=5)
    s.text(40 + 620 * .7, 147, '?', size=28, bold=True)
    s.save('04', lang, t['make'])

    # 5: two empty cards
    s = Sheet(700, 150)
    s.rect(0, 0, 700, 150, GRASS)
    for i, word in enumerate([str(n) for n in WORDS] + ['', '']):
        card(s, 94 + 128 * i, 75, word, w=112, size=42)
    s.save('05', lang, t['words'])

    # 6: trays with one more rod
    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, '#ecdcb4')
    table(s, 24, 18, .8, *TRAY_NUMBER, legs=0)
    s.add(rod(630, 200, 1.05, 16))
    s.save('06', lang, t['trays'])

    # 7: a leaf on a mark
    s = Sheet(700, 250)
    sky(s, 150)
    at = wall(s, 90, 150, 520, 600, 700)
    s.rect(0, 212, 700, 38, GRASS)
    s.add(f'<path transform="translate({at(LEAF):.1f} 150) rotate(12) scale(1.55)" d="M0 16 L-6 5 L-18 7 L-12 -5 L-15 -15 L-4 -11 L0 -20 L4 -11 L15 -15 L12 -5 L18 7 L6 5 Z M0 14 V-12" fill="#5f9a55" stroke="#2f5a34" stroke-width="1.5" stroke-linejoin="round"/>')
    s.save('07', lang, t['leaf'])

    # 8: three numbers
    s = Sheet(700, 150)
    s.rect(0, 0, 700, 150, GRASS)
    for i, n in enumerate(CRATES):
        card(s, 150 + 200 * i, 75, str(n), w=136, size=50)
    s.save('08', lang, t['crates'])

    # 9: covered cards
    s = Sheet(700, 260)
    s.rect(0, 0, 700, 260, '#e9d3ac')
    s.line(350, 20, 350, 240, '#b98f5a', 3, '8 8')
    for x0, pair in ((70, '54'), (420, '55')):
        for y, first in zip((74, 186), pair, strict=True):
            for i, name in enumerate(TRAYS):
                x = x0 + 88 * i + 18
                if i:
                    card(s, x, y, '', w=76, fill=dict(red='#cf6a55', plain='#d9b27c')[name])
                    s.rect(x - 28, y - 36, 56, 72, 'none', CREAM, 2.5, r=5)        # the back of a playing card: nothing that looks like a cross
                    for k in range(3):
                        s.add(f'<path d="M{x - 20} {y - 14 + 16 * k} q10 -12 20 0 t20 0" fill="none" stroke="{CREAM}" stroke-width="2.5" stroke-linecap="round"/>')
                else:
                    card(s, x, y, first, w=76, fill=TINT[name], edge=TRAY[name][1])
    s.save('09', lang, t['cover'])

    # 10: three digits and three places
    s = Sheet(700, 270)
    s.rect(0, 0, 700, 270, '#e9d3ac')
    for i, n in enumerate(DIGITS):
        card(s, 230 + 120 * i, 70, str(n))
    for i, name in enumerate(TRAYS):
        s.rect(230 + 120 * i - 46, 148, 92, 100, TINT[name], TRAY[name][1], 4, r=8)
    s.save('10', lang, t['digits'])

    # 11: nine on the cart
    s = Sheet(700, 340)
    lane(s, 110)
    s.add(cart(230, 300, 1.1, 9, 1))
    s.save('11', lang, t['cart'])

    # 12: one step
    s = Sheet(700, 300)
    sky(s, 170)
    s.add(snail(330, 124, 1.9))
    s.rect(0, 134, 700, 122, '#7f6f5d')
    s.rect(0, 122, 700, 16, '#a89782', '#5d5043', 1.5)
    s.line(0, 196, 700, 196, '#ffffff', 8)
    for i in range(11):
        x = 25 + 65 * i
        s.line(x, 196 - (34 if i == 5 else 18), x, 196 + (34 if i == 5 else 18), '#ffffff', 6 if i == 5 else 4)
    s.rect(0, 256, 700, 44, GRASS)
    s.add(thumb(25 + 65 * 2.5, 206, 65), thumb(25 + 65 * 7.5, 206, 46))
    s.save('12', lang, t['step'])


both(draw, TEXT)
