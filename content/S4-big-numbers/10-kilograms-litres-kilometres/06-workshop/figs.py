"""The pictures of the workshop of S4 Chapter 10: Edmund on the sack scales, the two drawers, the bread, the box of one litre and the puzzles.

Every needle, every level of milk and every packet is drawn from its number, and sums.py calculates the same numbers again.
"""
# ruff: noqa: E501
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit
from landing import CREAM, DARK, GOLD, INK, WOOD
from sheet import Sheet, both
from shop import CM, EUCLID, IRON, KRAFT, RED, TRAY, bag, counter, dial, drawer, inside, jug, kilo, level, outdoors, paper, post, scales, table

MAN, CAT = 78000, 4400
OLD, MORE = 1600, 500
BREAD, GUESS = 800, dict(alice=500, oliver=1000)
MELON = 3750
SIGNS = ('1 km 50 m', '950 m', '1500 m', '1 km 5 m')
BOX, EMPTY = (1, 150), 300

TEXT = {
    'en': dict(twice='Edmund stands on the large scales for the sacks with Euclid on his arm. Alice points at a board. It says: alone 78 kg, with cat 82 kg 400 g', board=['alone:', '78 kg', 'with cat:', '82 kg 400 g'],
               start='In the large drawer lies one packet of 1 kg, in the small one lie six bags of 100 g. On the table stands a bag of 500 g', kg='kg', g='g',
               guess='A loaf of bread lies on the scales, and the needle stands at the eighth little line after the 0. Alice holds a card with 500 g, Oliver one with 1 kg', cards=['500 g', '1 kg'],
               box='An open box whose edges are 10 cm long. Lines cut the front into squares of 1 cm. A tiny cube of 1 cm lies beside it',
               bare='A bucket with the number 10, a pencil with the number 18, an apple with the number 150 and a mug with the number 250. No number has a unit',
               melon='A melon lies on the tray of the scales. On the face there are four steps from each number to the next. The needle stands three steps after the 3',
               milk='A jug with a card 400 mL, a full bottle with a card 1 L, and a glass with a card 200 mL',
               signs='Four road signs with 1 km 50 m, 950 m, 1500 m and 1 km 5 m',
               same='A very large sack with a feather on it and the card 1 kg. Beside it a small packet of nails with the card 1000 g',
               kitten='At the left a kitten looks out of a box, and the card says 1 kg 150 g. At the right the same box is empty, and the card says 300 g',
               post='A road from the post office at the left to a farm and on to a house in the wood. The first part is 850 m, the second 1 km 400 m',
               door='The scales stand under a cloth. In front of them lies a note: 2 kg 980 g + 1 kg 10 g = 7 kg 90 g', note=['2 kg 980 g + 1 kg 10 g', '= 7 kg 90 g']),
    'vi': dict(twice='Ông Edmund bế Euclid đứng trên chiếc cân lớn để cân bao tải. Alice chỉ vào tấm bảng. Bảng ghi: một mình 78 kg, có mèo 82 kg 400 g', board=['một mình:', '78 kg', 'có mèo:', '82 kg 400 g'],
               start='Ngăn lớn có một gói 1 kg, ngăn nhỏ có sáu gói 100 g. Trên bàn có một túi 500 g', kg='kg', g='g',
               guess='Ổ bánh mì nằm trên cân, kim chỉ vạch nhỏ thứ tám sau số 0. Alice cầm tấm thẻ ghi 500 g, Oliver cầm tấm thẻ ghi 1 kg', cards=['500 g', '1 kg'],
               box='Chiếc hộp không nắp, cạnh nào cũng dài 10 cm. Mặt trước kẻ thành các ô vuông cạnh 1 cm. Bên cạnh có một khối vuông tí hon cạnh 1 cm',
               bare='Chiếc xô ghi số 10, bút chì ghi số 18, quả táo ghi số 150, chiếc ca ghi số 250. Không số nào có đơn vị',
               melon='Quả dưa nằm trên đĩa cân. Trên mặt cân, từ số này đến số kế tiếp có bốn bước. Kim ở bước thứ ba sau số 3',
               milk='Một bình sữa có thẻ 400 mL, một chai đầy có thẻ 1 L và một chiếc cốc có thẻ 200 mL',
               signs='Bốn tấm biển đường ghi 1 km 50 m, 950 m, 1500 m và 1 km 5 m',
               same='Một bao thật to vẽ chiếc lông vũ, có thẻ 1 kg. Bên cạnh là một gói đinh nhỏ, có thẻ 1000 g',
               kitten='Bên trái, mèo con ngó ra khỏi chiếc hộp, tấm thẻ ghi 1 kg 150 g. Bên phải vẫn là chiếc hộp ấy nhưng trống, tấm thẻ ghi 300 g',
               post='Con đường từ bưu điện ở bên trái tới nông trại rồi tới ngôi nhà trong rừng. Đoạn đầu dài 850 m, đoạn sau dài 1 km 400 m',
               door='Chiếc cân phủ khăn. Phía trước có tờ giấy ghi: 2 kg 980 g + 1 kg 10 g = 7 kg 90 g', note=['2 kg 980 g + 1 kg 10 g', '= 7 kg 90 g']),
}


def card(s, x, y, text, size=28, pad=22):
    """A white card with its middle at (x, y) that is wide enough for its text."""
    w = len(text) * size * .54 + pad
    s.rect(x - w / 2, y - size * .78, w, size * 1.56, CREAM, DARK, 2.4, r=5)
    s.text(x, y + size * .36, text, INK, size=size, bold=True)


def twice(lang, t, num):
    assert MAN + CAT == 82400
    s = Sheet(700, 400)
    inside(s, 300)
    s.rect(322, 116, 16, 234, '#8b979c', DARK, 2.4)                                     # the scales for the sacks: a post with a face, and a board to stand on
    s.add(dial(330, 142, 48, 60 * (MAN + CAT) // 1000, 6000, 500, False))               # a whole turn is 100 kg
    s.rect(96, 346, 256, 18, '#4f8a6b', DARK, 2.6, r=4)
    s.rect(108, 362, 232, 12, '#35624b', DARK, 2.4, r=3)
    s.add(kit.person('edmund', 176, 347, 1.72, 1, -4), kit.cat(238, 196, .95, EUCLID, -1))
    s.rect(478, 104, 204, 176, '#3d5a50', DARK, 5, r=4)
    for i, line in enumerate(t['board']):
        s.text(580, 138 + i * 41, line, '#fffdf7', size=27, bold=True)
    s.add(kit.person('oliver', 392, 384, 1.45, -1), kit.person('alice', 446, 384, 1.5, 1, 42))
    s.save('01', lang, t['twice'])


def start(lang, t, num):
    assert (OLD + MORE) // 1000 == 2
    s = Sheet(700, 396)
    table(s)
    drawer(s, 34, 26, 330, 186, t['kg'], 30, 34)
    drawer(s, 444, 26, 212, 186, t['g'], 30, 34)
    for i in range(OLD // 1000):
        s.add(kilo(116 + 166 * i, 119))
    for i in range(OLD % 1000 // 100):
        s.add(bag(484 + 66 * (i % 3), 62 + 58 * (i // 3), .8, size=25))
    s.add(bag(350, 326, 1.5, f'{MORE} g', 23))
    s.save('02', lang, t['start'])


def loaf(x, y, k):
    """A loaf of bread, 200 x 74 times k, lying at (x, y)."""
    return f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><path d="M-96 0 Q-116 -60 -50 -70 Q0 -80 50 -70 Q116 -60 96 0 Z" fill="#c98a45"/><path d="M-52 -58 q18 12 14 36 M-8 -64 q18 12 14 36 M36 -60 q18 12 14 36" fill="none" stroke="#f0cf95" stroke-width="6"/></g>'


def guess(lang, t, num):
    s = Sheet(700, 440)
    inside(s, 330, False)
    counter(s, 402)
    s.add(kit.person('alice', 84, 440, 2, 1, -12), kit.person('oliver', 616, 440, 1.9, -1, -12))
    counter(s, 402)
    s.add(loaf(350, 402 - TRAY * 1.35, .95), scales(350, 402, 1.35, BREAD))
    card(s, 154, 318, t['cards'][0], 32)
    card(s, 546, 318, t['cards'][1], 32)
    s.save('03', lang, t['guess'])


def box(lang, t, num):
    s = Sheet(700, 428)
    table(s)
    k, x, y, dx, dy = 25, 110, 112, 84, 62                                               # k pixels are one centimetre
    a = 10 * k
    s.path(f'M{x} {y} L{x + dx} {y - dy} H{x + dx + a} L{x + a} {y} Z', fill='#d8c39a', stroke=DARK, width=2.6)
    s.path(f'M{x + dx} {y - dy} V{y} M{x + dx} {y - dy}', stroke=DARK, width=2)
    s.path(f'M{x + a} {y} L{x + a + dx} {y - dy} V{y - dy + a} L{x + a} {y + a} Z', fill='#e2cf9f', stroke=DARK, width=2.6)
    s.rect(x, y, a, a, CREAM, DARK, 2.6)
    for i in range(1, 10):
        s.line(x + i * k, y, x + i * k, y + a, '#7f9fb3', 1.8)
        s.line(x, y + i * k, x + a, y + i * k, '#7f9fb3', 1.8)
    s.path(f'M{x} {y + a + 10} V{y + a + 22} M{x} {y + a + 16} H{x + a} M{x + a} {y + a + 10} V{y + a + 22}', stroke=INK, width=2.4)
    s.text(x + a + 46, y + a + 24, '10 cm', INK, size=25, bold=True)
    u, v = 546, y + a - k
    s.path(f'M{u} {v} l8 -6 h{k} l-8 6 Z M{u + k} {v} l8 -6 v{k} l-8 6 Z', fill='#f0b84c', stroke=DARK, width=2)
    s.rect(u, v, k, k, GOLD, DARK, 2)
    s.text(u + 14, v + k + 32, '1 cm', INK, size=25, bold=True)
    s.save('04', lang, t['box'])


def bare(lang, t, num):
    s = Sheet(700, 360)
    inside(s, 250, False)
    counter(s, 270)
    cm = 5.5                                                                            # pixels for one centimetre, the same for all four things
    s.path('M50 142 Q114 52 178 142', stroke=IRON, width=6)
    s.path(f'M{114 - 13 * cm} {270 - 24 * cm} H{114 + 13 * cm} L{114 + 11 * cm} 270 H{114 - 11 * cm} Z', fill='#7fa7bd', stroke=DARK, width=2.8)
    n = 18 * cm
    s.path(f'M{300 - n / 2} 260 h{n - 18} l18 5 l-18 5 h{18 - n} Z', fill='#f2cf7c', stroke=DARK, width=2.2)
    s.path(f'M{300 - n / 2} 260 h8 v10 h-8 Z', fill=RED, stroke=DARK, width=1.8)
    s.path(f'M{300 + n / 2 - 6} 263.4 L{300 + n / 2} 265 L{300 + n / 2 - 6} 266.6 Z', fill=INK, stroke=INK, width=1)
    s.add(f'<path d="M460 236 q-5 -5 -12 -4 q-13 3 -10 19 q4 19 15 19 q5 0 7 -2 q2 2 7 2 q11 0 15 -19 q3 -16 -10 -19 q-7 -1 -12 4 Z" fill="{RED}" stroke="{DARK}" stroke-width="2.4"/><path d="M460 236 q-1 -8 5 -14" fill="none" stroke="{DARK}" stroke-width="3"/>')
    s.path(f'M{610 + 3.6 * cm:.1f} 236 q20 0 18 14 q-2 12 -18 12', stroke=DARK, width=6)
    s.path(f'M{610 - 3.6 * cm:.1f} {270 - 8 * cm} H{610 + 3.6 * cm:.1f} V264 q0 6 -6 6 H{616 - 3.6 * cm:.1f} q-6 0 -6 -6 Z', fill='#9fcfe4', stroke=DARK, width=2.6)
    for x, n in ((114, 10), (300, 18), (460, 150), (610, 250)):
        card(s, x, 322, str(n), 34, 40)
    s.save('05', lang, t['bare'])


def melon(lang, t, num):
    s = Sheet(700, 420)
    inside(s, 300, False)
    counter(s, 388)
    s.add(f'<ellipse cx="350" cy="62" rx="92" ry="54" fill="#5b9a52" stroke="{DARK}" stroke-width="2.8"/><path d="M268 50 Q350 84 432 50 M262 70 Q350 112 438 70 M300 18 Q350 40 400 18" fill="none" stroke="#3d7a3c" stroke-width="6"/>')
    s.add(scales(350, 388, 1.22, MELON, 6000, 250))
    s.save('06', lang, t['melon'])


def milk(lang, t, num):
    s = Sheet(700, 430)
    inside(s, 300, False)
    counter(s, 352)
    for kind, x, ml in (('tall', 150, 400), ('bottle', 350, 1000), ('glass', 560, 0)):
        assert level(kind, ml) * CM < 330
        s.add(jug(kind, x, 352, ml, .98))
    for x, words in ((150, '400 mL'), (350, '1 L'), (560, '200 mL')):
        card(s, x, 394, words, 30)
    s.save('07', lang, t['milk'])


def signs(lang, t, num):
    s = Sheet(700, 360)
    outdoors(s, 110)
    s.rect(0, 312, s.w, 48, '#f0dfb4', None, 0)
    for (x, y), words in zip(((178, 166), (522, 166), (178, 322), (522, 322)), SIGNS, strict=True):
        s.add(post(x, y, 1.75, words, 28, 166))
    s.save('08', lang, t['signs'])


def same(lang, t, num):
    s = Sheet(700, 420)
    inside(s, 320, False)
    counter(s, 346)
    s.path('M70 346 Q20 190 150 96 Q176 74 150 44 Q246 20 340 44 Q314 74 342 96 Q470 190 420 346 Z', fill='#f1e6cf', stroke=DARK, width=3)
    s.path('M164 78 Q246 96 328 78', stroke=RED, width=7)
    s.path('M180 290 Q196 190 318 150 Q316 240 214 272 Z', fill='#fff', stroke=DARK, width=2.6)
    s.path('M164 312 Q220 224 306 162 M214 246 l-2 -32 M238 222 l-2 -32 M222 238 l44 6 M246 214 l46 -2', stroke='#9a9385', width=2.6)
    s.add(bag(570, 346 - 33 * 1.55, 1.55, ''))
    card(s, 246, 386, '1 kg', 32)
    card(s, 570, 386, '1000 g', 32)
    s.save('09', lang, t['same'])


def kitten(lang, t, num):
    s = Sheet(700, 360)
    inside(s, 250, False)
    counter(s, 270)
    for x in (180, 520):
        s.path(f'M{x - 86} 172 l16 -18 h140 l16 18 Z', fill='#b98f5c', stroke=DARK, width=2.8)
        if x == 180:
            s.add('<g transform="translate(180 236)">' + kit.cat(0, 0, 2.1, '#8d8a86', 1) + '</g>')
        s.path(f'M{x - 86} 172 L{x - 112} 200 M{x + 86} 172 L{x + 112} 200', stroke=DARK, width=8)
        s.path(f'M{x - 86} 172 H{x + 86} V270 H{x - 86} Z', fill=KRAFT, stroke=DARK, width=2.8)
    card(s, 180, 320, f'{BOX[0]} kg {BOX[1]} g', 32)
    card(s, 520, 320, f'{EMPTY} g', 32)
    s.save('10', lang, t['kitten'])


def house(x, y, k, wall, roof):
    return f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="2.6" stroke-linejoin="round"><path d="M-44 0 V-50 H44 V0 Z" fill="{wall}"/><path d="M-54 -48 L0 -90 L54 -48 Z" fill="{roof}"/><path d="M-10 0 V-30 H12 V0 Z" fill="#7a4a2b"/>'


def post_round(lang, t, num):
    s = Sheet(700, 300)
    outdoors(s, 110)
    px = 540 / 2250
    a, b, c = 80, 80 + 850 * px, 80 + 2250 * px
    s.rect(0, 200, s.w, 30, '#f0dfb4', None, 0)
    for x in (540, 690, 655):
        s.add(f'<path d="M{x} 198 V176" stroke="{DARK}" stroke-width="8"/><path d="M{x - 30} 180 L{x} 92 L{x + 30} 180 Z" fill="#4d7c5a" stroke="{DARK}" stroke-width="2.4"/>')
    s.add(house(a, 200, .9, '#f3d879', '#8a6238') + '<path d="M-39 -43 h25 v17 h-25 Z M-39 -43 l12.5 10 l12.5 -10" fill="#fff" stroke-width="2"/></g>', house(b, 200, .9, '#fff', RED) + '</g>', house(c, 200, .9, WOOD, '#6b4a2c') + '</g>')
    for x in (a, b, c):
        s.line(x, 206, x, 240, INK, 4)
    for x1, x2, words in ((a, b, '850 m'), (b, c, '1 km 400 m')):
        s.line(x1, 224, x2, 224, INK, 2.4)
        s.text((x1 + x2) / 2, 268, words, INK, size=31, bold=True)
    s.save('11', lang, t['post'])


def door(lang, t, num):
    s = Sheet(700, 400)
    inside(s, 300)
    counter(s, 336)
    s.rect(72, 322, 240, 14, '#35624b', DARK, 2.6, r=2)
    s.path('M92 336 Q98 220 82 158 Q190 128 300 158 Q286 226 292 336 Q274 324 258 336 Q240 322 222 336 Q204 324 186 336 Q168 322 150 336 Q132 324 92 336 Z', fill='#9fb8c9', stroke=DARK, width=2.8)
    s.path('M130 170 Q126 250 134 318 M190 152 Q196 240 188 318 M250 168 Q246 250 252 318', stroke='#7f9bb0', width=3)
    s.add(paper(502, 236, 340, 118, t['note'], 28, 2))
    s.save('12', lang, t['door'])


for picture in (twice, start, guess, box, bare, melon, milk, signs, same, kitten, post_round, door):
    both(picture, TEXT)
