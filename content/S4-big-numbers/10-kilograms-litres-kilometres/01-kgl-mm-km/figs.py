"""The pictures of S4 10.1: the same number 5 as a thread, a shoelace, a clothes line and a road.

Every length on a ruler is drawn from its millimetres, and the asserts compare the units with the words of the tale.
"""
# ruff: noqa: E501
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit
from landing import CREAM, DARK, INK, RUST, WOOD
from lighthouse import bubble, room
from sheet import Sheet, both
from shop import EUCLID, RED, coil, counter, inside, lace, paper, ruler, strand, table

FIVE = dict(mm=5, cm=5 * 10, m=5 * 1000, km=5 * 1000 * 1000)                          # all in millimetres
assert FIVE['cm'] == 10 * FIVE['mm'] and FIVE['m'] == 100 * FIVE['cm'] and FIVE['km'] == 1000 * FIVE['m']
ROLLS, ROLL = 50, 100
assert ROLLS * ROLL == FIVE['km'] // 1000 == 5000
RUBBER, LENTIL = (20, 70), (90, 95)                                                     # where they lie on the ruler, in millimetres
assert RUBBER[1] - RUBBER[0] == FIVE['cm'] and LENTIL[1] - LENTIL[0] == FIVE['mm']

TEXT = {
    'en': dict(first='An empty envelope lies on a table. The cat Euclid looks at a red thread in front of his nose that is as short as a grain of rice',
               to=['To', 'Oliver'],
               shop='Edmund stands at his counter and holds a note with the words: a rope of 5', note=['a rope', 'of 5'], says=['There is a 5', 'on it.', 'I read it twice.'],
               on='A ruler with little and large steps. A red thread reaches from 0 to the fifth little step, a blue shoelace from 0 to the large 5',
               four='Four pictures, and under each one is a 5 with an empty place: a grain of rice, a thumb, two hooks in a kitchen with a dashed line between them, a road to a lighthouse',
               end='Five towels hang on a line between two hooks. Oliver looks at a very short pencil, Alice stands beside him, and Euclid sits under the line',
               home='A ruler. A rubber lies on it from 2 to 7, and a lentil from 9 to the fifth little step after 9'),
    'vi': dict(first='Một chiếc phong bì rỗng nằm trên bàn. Mèo Euclid nhìn một sợi chỉ đỏ trước mũi, ngắn như hạt gạo',
               to=['Gửi', 'Oliver'],
               shop='Ông Edmund đứng sau quầy, tay cầm tờ giấy ghi: dây dài 5', note=['dây', 'dài 5'], says=['Có ghi số 5.', 'Tôi đọc', 'hai lần rồi.'],
               on='Một cây thước có bước nhỏ và bước lớn. Sợi chỉ đỏ đi từ 0 đến bước nhỏ thứ năm, sợi dây giày xanh dương đi từ 0 đến số 5 lớn',
               four='Bốn bức tranh, dưới mỗi bức có số 5 và một chỗ trống: hạt gạo, ngón tay cái, hai cái móc trong bếp với một đường đứt nối nhau, con đường tới ngọn hải đăng',
               end='Năm chiếc khăn treo trên dây giữa hai cái móc. Oliver nhìn mẩu bút chì rất ngắn, Alice đứng cạnh, mèo Euclid ngồi dưới dây',
               home='Một cây thước. Cục tẩy nằm từ 2 đến 7, hạt đậu lăng nằm từ 9 đến vạch nhỏ thứ năm sau số 9'),
}


def face(s, x, y, k):
    """Euclid lies and looks at us: his head, 200 k wide, his back behind it and two paws on the table at y."""
    p = lambda a, b: f'{x + a * k:.0f} {y + b * k:.0f}'
    s.path(f'M{p(-120, -20)} Q{p(-150, -190)} {p(0, -200)} Q{p(150, -190)} {p(120, -20)} Z', fill='#36332d')
    s.path(f'M{p(-96, 0)} Q{p(-112, -70)} {p(-84, -112)} L{p(-90, -182)} L{p(-38, -142)} Q{p(0, -150)} {p(38, -142)} L{p(90, -182)} L{p(84, -112)} Q{p(112, -70)} {p(96, 0)} Z', fill=EUCLID)
    for u in (-1, 1):
        s.add(f'<ellipse cx="{x + u * 62 * k:.0f}" cy="{y + 4 * k:.0f}" rx="{34 * k:.0f}" ry="{19 * k:.0f}" fill="{EUCLID}" stroke="#55514a" stroke-width="2"/>')
        s.path(f'M{p(u * 52, 10)} V{y + 21 * k:.0f} M{p(u * 70, 10)} V{y + 21 * k:.0f}', stroke='#55514a', width=2)
        s.path(f'M{p(u * 80, -162)} L{p(u * 76, -124)} L{p(u * 50, -142)} Z', fill='#7a5560')
        s.ring(x + u * 40 * k, y - 82 * k, 21 * k, 17 * k, '#e7c65a', 0, '')
        s.add(f'<ellipse cx="{x + u * 40 * k:.0f}" cy="{y - 82 * k:.0f}" rx="{21 * k:.0f}" ry="{17 * k:.0f}" fill="#e7c65a"/><ellipse cx="{x + u * 36 * k:.0f}" cy="{y - 76 * k:.0f}" rx="{6 * k:.0f}" ry="{11 * k:.0f}" fill="#111"/>')
        for b in (-44, -30, -16):
            s.path(f'M{p(u * 26, b + 4)} L{p(u * 128, b * 1.5 + 14)}', stroke='#b9b2a4', width=2)
    s.path(f'M{p(-11, -52)} H{x + 11 * k:.0f} L{p(0, -40)} Z', fill='#d98d93')
    s.path(f'M{p(-18, -24)} Q{p(-4, -22)} {p(0, -38)} Q{p(4, -22)} {p(18, -24)}', stroke='#b9b2a4', width=2.4)


def first(lang, t, num):
    s = Sheet(700, 350)
    table(s)
    px = 2.3                                                                            # pixels for one millimetre
    s.add(f'<g transform="rotate(-5 190 202)"><rect x="{190 - 70 * px}" y="{207 - 50 * px}" width="{140 * px}" height="{100 * px}" rx="4" fill="{CREAM}" stroke="{DARK}" stroke-width="2.6"/>'
          f'<path d="M{190 - 70 * px} {207 - 50 * px} L190 {207 - 92 * px} L{190 + 70 * px} {207 - 50 * px}" fill="#f2e6cb" stroke="{DARK}" stroke-width="2.6"/><rect x="306" y="108" width="32" height="38" fill="{RUST}"/></g>')
    s.text(185, 217, t['to'][0], size=28, bold=True)
    s.text(185, 254, t['to'][1], size=28, bold=True)
    face(s, 545, 250, .95)
    strand(s, 545 - FIVE['mm'] * px / 2, 545 + FIVE['mm'] * px / 2, 282, RED, 3)
    s.save('01', lang, t['first'])


def shop(lang, t, num):
    s = Sheet(700, 380)
    inside(s, 262)
    s.add(kit.person('edmund', 400, 320, 1.5, -1, 20))
    counter(s, 268)
    s.add(coil(600, 268, 1.3), coil(600, 268 - 52, 1.3))
    s.add(paper(255, 212, 150, 96, t['note'], 30, -3))
    bubble(s, 470, 96, 210, 104, (432, 168), t['says'], 23)
    s.add(f'<circle cx="95" cy="246" r="21" fill="{RED}" stroke="{DARK}" stroke-width="2.4"/><path d="M76 238 q20 12 38 2 M78 250 q20 10 36 0 M92 226 q-10 20 2 40" fill="none" stroke="#8f2f20" stroke-width="2"/>')
    s.save('02', lang, t['shop'])


def on_ruler(lang, t, num):
    s = Sheet(700, 290)
    table(s)
    px, x, y = 10.8, 66, 168
    for mm in (FIVE['mm'], FIVE['cm']):
        s.line(x + mm * px, 44, x + mm * px, y, '#8a8a8a', 2, '6 6')
    strand(s, x, x + FIVE['mm'] * px, 62, RED, 8)
    lace(s, x, x + FIVE['cm'] * px, 116, 1.5)
    ruler(s, x, y, px, 55, 92, 34)
    s.save('03', lang, t['on'])


def four(lang, t, num):
    s = Sheet(700, 560)
    boxes = [(10, 10), (356, 10), (10, 286), (356, 286)]
    for x, y in boxes:
        s.rect(x, y, 334, 264, CREAM, DARK, 2.4, r=8)
    x, y = boxes[0]
    s.rect(x + 2, y + 2, 330, 186, '#efd9ab', r=6)
    s.path(f'M{x + 200} {y + 188} Q{x + 196} {y + 80} {x + 250} {y + 72} Q{x + 304} {y + 80} {x + 302} {y + 188} Z', fill='#f3cba6', stroke=DARK, width=2.4)
    s.path(f'M{x + 216} {y + 130} Q{x + 212} {y + 88} {x + 250} {y + 84} Q{x + 288} {y + 88} {x + 285} {y + 130} Q{x + 250} {y + 142} {x + 216} {y + 130} Z', fill='#fbe3d0', stroke='#c99a78', width=1.8)
    s.add(f'<ellipse cx="{x + 110}" cy="{y + 110}" rx="23" ry="10" fill="#fffdf7" stroke="{DARK}" stroke-width="2"/>')
    x, y = boxes[1]
    s.rect(x + 2, y + 2, 330, 186, '#efd9ab', r=6)
    s.path(f'M{x + 120} {y + 188} Q{x + 134} {y + 150} {x + 134} {y + 130} L{x + 142} {y + 56} Q{x + 146} {y + 24} {x + 167} {y + 24} Q{x + 190} {y + 24} {x + 192} {y + 58} Q{x + 190} {y + 120} {x + 232} {y + 150} L{x + 260} {y + 188} Z', fill='#f3cba6', stroke=DARK, width=2.4)
    s.path(f'M{x + 152} {y + 58} Q{x + 152} {y + 32} {x + 167} {y + 32} Q{x + 182} {y + 32} {x + 182} {y + 58} Q{x + 167} {y + 66} {x + 152} {y + 58} Z', fill='#fbe3d0', stroke='#c99a78', width=1.8)
    x, y = boxes[2]
    s.rect(x + 2, y + 2, 330, 186, '#f4e6c8', r=6)
    s.rect(x + 2, y + 160, 330, 28, '#dcbb8c')
    s.line(x + 20, y + 52, x + 314, y + 52, '#8a8a8a', 2.6, '9 7')
    for u in (16, 318):
        s.add(f'<path d="M{x + u} {y + 42} V{y + 56}" stroke="{DARK}" stroke-width="6" stroke-linecap="round"/>')
    s.add(kit.person('oliver', x + 292, y + 176, .68, -1))
    x, y = boxes[3]
    s.path(f'M{x + 2} {y + 8} H{x + 332} V{y + 188} H{x + 2} Z', fill='#dff0f4')
    s.path(f'M{x + 2} {y + 92} H{x + 332} V{y + 120} H{x + 2} Z', fill='#8fc1d4')
    s.path(f'M{x + 2} {y + 120} Q{x + 120} {y + 84} {x + 332} {y + 112} V{y + 188} H{x + 2} Z', fill='#bcd6a0')
    s.path(f'M{x + 20} {y + 188} Q{x + 70} {y + 150} {x + 160} {y + 146} T{x + 272} {y + 112}', stroke='#a98d5a', width=12)
    s.path(f'M{x + 20} {y + 188} Q{x + 70} {y + 150} {x + 160} {y + 146} T{x + 272} {y + 112}', stroke='#f0dfb4', width=8)
    s.path(f'M{x + 266} {y + 108} L{x + 270} {y + 62} H{x + 284} L{x + 288} {y + 108} Z', fill='#fffdf7', stroke=DARK, width=2)
    s.path(f'M{x + 267} {y + 62} L{x + 277} {y + 46} L{x + 287} {y + 62} Z', fill=RED, stroke=DARK, width=2)
    for x, y in boxes:
        s.line(x, y + 189, x + 334, y + 189, DARK, 2)
        s.text(x + 128, y + 244, '5', size=50, bold=True)
        s.rect(x + 160, y + 204, 88, 48, '#fff', DARK, 2.4, r=6)
    s.save('04', lang, t['four'])


def line(s, x1, x2, y, sag, width, k):
    """A clothes line with five towels between two hooks."""
    at = lambda u: y + 4 * sag * u * (1 - u)
    for x in (x1, x2):
        s.add(f'<path d="M{x} {y - 16 * k} V{y}" stroke="{DARK}" stroke-width="{9 * k}" stroke-linecap="round"/>')
    s.path(f'M{x1} {y} Q{(x1 + x2) / 2} {y + 2 * sag} {x2} {y}', stroke='#b98a45', width=width)
    for i, colour in enumerate(('#c96f5a', '#f6efdf', '#6f9fc0', '#e0b652', '#8fb58a')):
        u = .1 + .2 * i
        a, b = x1 + (u - .066) * (x2 - x1), x1 + (u + .066) * (x2 - x1)
        s.path(f'M{a} {at(u - .066)} L{b} {at(u + .066)} L{b - 3} {at(u) + 112 * k} H{a + 3} Z', fill=colour, stroke=DARK, width=2)
        s.path(f'M{a + 3} {at(u) + 96 * k} H{b - 3}', stroke='#fff' if i != 1 else '#c96f5a', width=4 * k)
        for v in (a + 9 * k, b - 9 * k):
            s.add(f'<rect x="{v - 3 * k}" y="{at(u) - 8 * k}" width="{6 * k}" height="{18 * k}" fill="{WOOD}" stroke="{DARK}" stroke-width="1"/>')


def end(lang, t, num):
    s = Sheet(700, 400)
    room(s, 0, 300, None)
    line(s, 25, 675, 96, 12, 6, 1)                                                      # 130 pixels for one metre
    s.add(kit.person('alice', 130, 376, 1.45, 1), kit.cat(600, 372, 1.05, EUCLID, -1), kit.person('oliver', 380, 380, 1.42, 1, 20))
    s.add(f'<g transform="translate(441 254) rotate(-62)" stroke="{DARK}" stroke-width="1.6"><rect x="-8" y="-4" width="14" height="8" fill="#e8b93c"/><path d="M6 -4 L15 0 L6 4 Z" fill="{CREAM}"/><path d="M12 -1.4 L15 0 L12 1.4 Z" fill="{INK}"/></g>')
    s.save('05', lang, t['end'])


def home(lang, t, num):
    s = Sheet(700, 250)
    table(s)
    px, x, y = 5.7, 48, 128
    a, b = (x + v * px for v in RUBBER)
    s.rect(a, y - 62, b - a, 60, '#f0a7a0', DARK, 2.4, r=5)
    s.rect(a + 80, y - 62, b - a - 80, 60, '#6f9fc0', DARK, 2.4, r=5)
    a, b = (x + v * px for v in LENTIL)
    s.add(f'<ellipse cx="{(a + b) / 2}" cy="{y - 8}" rx="{(b - a) / 2}" ry="6" fill="#b5713a" stroke="{DARK}" stroke-width="1.6"/>')
    ruler(s, x, y, px, 105, 84, 30)
    s.save('06', lang, t['home'])


for picture in (first, shop, on_ruler, four, end, home):
    both(picture, TEXT)
