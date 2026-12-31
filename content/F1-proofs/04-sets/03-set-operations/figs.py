"""The seven pictures of F1 4.3: ten things in a hall, two rings of rope, and a third one."""
import sys
from math import cos, pi, sin
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from kit import cat  # noqa: E402
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both  # noqa: E402
from things import EDGE, GREEN, block, lens, moon, piece, rope, ruler, thing  # noqa: E402

TEXT = {
    'en': dict(
        w=dict(teapot='teapot', tongs='sugar tongs', stick='candlestick', bell='bell', cup='cup', cosy='cosy', strainer='strainer', boot='boot', umbrella='umbrella', globe='globe'),
        silver='silver', tea='for tea', handle='with a handle', before='Before', after='After', hall='the hall U', garden='the garden', tree='not silver either', comp='the complement of A',
        ops=['A ∪ B: 7 things', 'A ∩ B: 2 things', 'A \\ B: 2 things', 'B \\ A: 3 things'], inter=['I = [0, 3]', 'J = (2, 5)', 'I ∪ J = [0, 5)', 'I ∩ J = (2, 3]', 'I \\ J = [0, 2]', 'J \\ I = (3, 5)'],
        road=[('Is it in the ring?', 'the question from 4.1'), ('or', 'union A ∪ B'), ('and', 'intersection A ∩ B'), ('and not', 'difference A \\ B'), ('not', 'complement, needs U'), ('Do not count twice', '4 + 5 − 2 = 7'), ('Three rings', '2 · 2 · 2 = 8 places')],
        titles=['Two separate rings with a teapot between them, and two rings that cross with the teapot in the middle',
                'Two crossing rings. Candlestick and bell are only on the left, teapot and tongs in the middle, cup, cosy and strainer only on the right, boot, umbrella and globe outside',
                'Four pictures of two rings: the union, the intersection, and the two differences are coloured',
                'Two intervals, and below them their union, intersection and differences with full and empty dots',
                'A hall with ten things. The six that are not silver are in a coloured part. Outside there are a tree and a cat',
                'Three rings with eight places and the things that stand there',
                'One question at the bottom, four little words above it, and two ways to count']),
    'vi': dict(
        w=dict(teapot='ấm trà', tongs='kẹp gắp đường', stick='chân nến', bell='chuông', cup='tách', cosy='mũ ủ ấm', strainer='cái lọc trà', boot='ủng', umbrella='ô', globe='quả địa cầu'),
        silver='đồ bạc', tea='đồ pha trà', handle='có tay cầm', before='Lúc trước', after='Lúc sau', hall='cái sảnh U', garden='khu vườn', tree='cũng không bằng bạc', comp='phần bù của A',
        ops=['A ∪ B: 7 món', 'A ∩ B: 2 món', 'A \\ B: 2 món', 'B \\ A: 3 món'], inter=['I = [0; 3]', 'J = (2; 5)', 'I ∪ J = [0; 5)', 'I ∩ J = (2; 3]', 'I \\ J = [0; 2]', 'J \\ I = (3; 5)'],
        road=[('Có trong vòng không?', 'câu hỏi của 4.1'), ('hoặc', 'hợp A ∪ B'), ('và', 'giao A ∩ B'), ('và không', 'hiệu A \\ B'), ('không', 'phần bù, cần có U'), ('Đừng đếm hai lần', '4 + 5 − 2 = 7'), ('Ba chiếc vòng', '2 · 2 · 2 = 8 chỗ')],
        titles=['Hai vòng rời nhau, ấm trà ở giữa, và hai vòng gối lên nhau với ấm trà ở phần chung',
                'Hai vòng gối lên nhau. Bên trái chỉ có chân nến và chuông, ở giữa có ấm trà và kẹp gắp đường, bên phải chỉ có tách, mũ ủ ấm và cái lọc trà, bên ngoài có ủng, ô và quả địa cầu',
                'Bốn hình vẽ hai vòng: hợp, giao và hai hiệu được tô màu',
                'Hai khúc của trục số, bên dưới là hợp, giao và hai hiệu, có chấm đặc và chấm rỗng',
                'Cái sảnh có mười món. Sáu món không bằng bạc nằm trong phần tô màu. Bên ngoài có cây và mèo',
                'Ba vòng với tám chỗ và những món đứng ở đó',
                'Một câu hỏi ở dưới cùng, bốn chữ nhỏ ở trên, và hai cách đếm']),
}


def draw(lang, t, num):
    w = t['w']

    s = Sheet(700, 290)
    s.text(172, 28, t['before'], bold=True, size=18)
    s.text(530, 28, t['after'], bold=True, size=18)
    rope(s, 88, 150, 72)
    rope(s, 258, 150, 72)
    thing(s, 'stick', 74, 176, 1.1)
    thing(s, 'cup', 272, 176, 1.1)
    thing(s, 'teapot', 172, 262, 1.1)
    s.path('M150 236 C130 214 120 200 112 184', stroke=ORANGE, width=3)
    s.arrow(114, 190, 110, 178, ORANGE, 3)
    s.path('M196 236 C214 214 224 200 232 184', stroke=ORANGE, width=3)
    s.arrow(230, 190, 234, 178, ORANGE, 3)
    s.line(350, 20, 350, 270, GREY, 1, '4 5')
    s.path(lens(478, 582, 150, 90), '#f6dcae')
    rope(s, 478, 150, 90)
    rope(s, 582, 150, 90)
    thing(s, 'stick', 426, 176, 1.1)
    thing(s, 'cup', 630, 176, 1.1)
    thing(s, 'teapot', 530, 166, 1.1)
    for x, k in ((88, 'silver'), (258, 'tea')):
        s.text(x, 66, t[k], size=15)
    s.text(440, 262, t['silver'], size=15)
    s.text(620, 262, t['tea'], size=15)
    s.save('01', lang, t['titles'][0])

    s = Sheet(700, 380)
    s.rect(8, 8, 684, 364, SAND, GREY, 2, r=8)
    s.text(676, 34, 'U', at='end', size=20, bold=True)
    s.path(lens(232, 400, 170, 140), '#f6dcae')
    rope(s, 232, 170, 140)
    rope(s, 400, 170, 140)
    s.text(112, 56, 'A', size=22, bold=True)
    s.text(520, 56, 'B', size=22, bold=True)
    for x, x0, y0 in (('stick', 160, 144), ('bell', 172, 232), ('tongs', 316, 150), ('teapot', 314, 232), ('cup', 448, 128), ('cosy', 482, 200), ('strainer', 440, 262), ('boot', 610, 130), ('umbrella', 612, 216), ('globe', 612, 312)):
        thing(s, x, x0, y0, 1, w[x])
    s.text(200, 346, t['silver'], EDGE, bold=True)
    s.text(430, 346, t['tea'], EDGE, bold=True)
    s.save('02', lang, t['titles'][1])

    s = Sheet(700, 370)
    for i, words in enumerate(t['ops']):
        x, y = 175 + 350 * (i % 2), 80 + 180 * (i // 2)
        a, b, r = x - 40, x + 40, 66
        if i == 0:
            for c in (a, b):
                s.add(f'<circle cx="{c}" cy="{y}" r="{r}" fill="#9fc3e6"/>')
        else:
            s.path(lens(a, b, y, r) if i == 1 else moon(a, b, y, r, i == 2), '#9fc3e6')
        for c in (a, b):
            s.ring(c, y, r, None, INK, 2, '')
        s.text(a - 74, y + 6, 'A', size=18, bold=True)
        s.text(b + 74, y + 6, 'B', size=18, bold=True)
        s.text(x, y + 94, words, bold=True, size=17)
    s.save('03', lang, t['titles'][2])

    s = Sheet(700, 370)
    place = ruler(s, 250, 324, 76, 0, 5, num)
    for v in (0, 2, 3, 5):
        s.line(place(v), 20, place(v), 318, GREY, 1, '3 6')
    rows = [(0, 3, True, True), (2, 5, False, False), (0, 5, True, False), (2, 3, False, True), (0, 2, True, True), (3, 5, False, False)]
    for i, (words, row) in enumerate(zip(t['inter'], rows, strict=True)):
        y = 36 + 46 * i + (18 if i > 1 else 0)
        s.text(40, y + 6, words, at='start', size=18, bold=True)
        piece(s, place, y, *row, INK if i < 2 else BLUE)
    s.save('04', lang, t['titles'][3])

    s = Sheet(700, 330)
    s.rect(8, 34, 470, 270, '#cfe1f3', INK, 3, r=6)
    s.text(462, 60, t['hall'], at='end', bold=True)
    s.add('<circle cx="140" cy="172" r="116" fill="#fff"/>')
    rope(s, 140, 172, 116)
    s.text(48, 74, 'A', size=22, bold=True)
    for x, x0, y0 in (('teapot', 100, 156), ('tongs', 186, 156), ('stick', 100, 244), ('bell', 184, 244)):
        thing(s, x, x0, y0, .95, w[x] if x != 'tongs' else None)
    s.text(192, 174, w['tongs'], size=14) if lang == 'en' else s.text(196, 174, 'kẹp', size=14)
    for i, x in enumerate(('cup', 'cosy', 'strainer', 'boot', 'umbrella', 'globe')):
        thing(s, x, 308 + 126 * (i % 2), 126 + 72 * (i // 2), .9, w[x])
    s.text(200, 326, 'Aᶜ = U \\ A: ' + t['comp'], BLUE, bold=True)
    s.path('M560 300 V210', stroke='#7a5a3a', width=12)
    s.add(f'<circle cx="560" cy="164" r="54" fill="{GREEN}" fill-opacity=".75"/>')
    for x, y in ((538, 150), (582, 160), (556, 186), (566, 132)):
        s.dot(x, y, '#c8372d', 6)
    s.line(490, 300, 692, 300, GREY, 2)
    s.add(cat(654, 300, 1))
    s.text(592, 60, t['garden'], bold=True)
    s.text(592, 84, t['tree'], size=14)
    s.save('05', lang, t['titles'][4])

    s = Sheet(700, 504)
    s.rect(8, 8, 684, 488, SAND, GREY, 2, r=8)
    cx, cy, r, d = 320, 226, 160, 96
    middles = [(cx + d * cos(a), cy - d * sin(a)) for a in (5 * pi / 6, pi / 6, -pi / 2)]
    for (x, y), colour in zip(middles, (EDGE, EDGE, BLUE), strict=True):
        s.ring(x, y, r, None, colour, 4, '')
    s.text(62, 54, t['silver'], EDGE, bold=True)
    s.text(574, 54, t['tea'], EDGE, bold=True)
    s.text(530, 440, t['handle'], BLUE, bold=True)
    for x, x0, y0 in (('stick', 160, 150), ('tongs', 320, 130), ('cosy', 484, 150), ('teapot', 318, 225), ('bell', 206, 268), ('cup', 422, 238), ('strainer', 424, 298), ('umbrella', 320, 430), ('boot', 632, 210), ('globe', 632, 320)):
        thing(s, x, x0, y0, .95, w[x])
    s.save('06', lang, t['titles'][5])

    s = Sheet(700, 290)
    q = t['road']
    block(s, 215, 218, 270, *q[0], fill='#dbe8f5')
    for i in range(4):
        x0 = 12 + 171 * i
        block(s, x0, 118, 162, *q[i + 1])
        s.arrow(270 + 53 * i, 214, x0 + 81, 182, INK, 2)
    block(s, 60, 18, 236, *q[5])
    block(s, 404, 18, 236, *q[6])
    s.arrow(110, 114, 140, 82, INK, 2)
    s.arrow(250, 114, 216, 82, INK, 2)
    for x0 in (350, 435, 606):
        s.arrow(x0, 114, 470 + (x0 - 350) * .36, 82, INK, 2)
    s.save('07', lang, t['titles'][6])


if __name__ == '__main__':
    both(draw, TEXT)
