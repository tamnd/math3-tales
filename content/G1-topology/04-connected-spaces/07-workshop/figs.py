"""The seven pictures of the workshop. The numbers come from sums.py, and the islands stand where they stand in play.js."""
from math import cos, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BRIDGES, BUILT, EGG, FAR, FLAME, MONDAY, NEAR, SEATS, TEAPOT, TUESDAY, WALL, halving, shadow, weak

DASH = '7 5'
GREEN = '#2f7d4f'

TEXT = {
    'en': dict(attempt='try ', dist='distance of the egg from the flame, in cm', wall='wall', flame='flame', jug='jug', egg='egg', shadow='shadow', string='string', ring='ring', cloth='cloth', alice='Alice', oliver='Oliver', meet='they meet', cake='Monday, with the cake', plate='Tuesday, with the plate',
               step='height, m', hour='time', hours=['8.00', '8.15', '8.30', '8.45', '9.00'], path='path-connected', connected='connected', flags='all flags have one colour', middle='no value in the middle is left out', locally='if also locally path-connected', both='with both ends', none='without the ends', metre='1 metre',
               titles=['Five bars that get shorter, each one half of the bar before', 'A candle, an egg at two places, its two shadows on the wall and a jug', 'Two fingers on a string, on a ring and on a cloth', 'Two walks on one page, one up and one down', 'Eight islands with three bridges and nine dotted places', 'Four ideas with arrows between them', 'Two strings and the librarian with his key']),
    'vi': dict(attempt='lần ', dist='khoảng cách từ ngọn lửa đến quả trứng, tính bằng cm', wall='tường', flame='ngọn lửa', jug='bình', egg='trứng', shadow='bóng', string='sợi dây', ring='cái vòng', cloth='tấm khăn', alice='Alice', oliver='Oliver', meet='gặp nhau', cake='thứ hai, bưng bánh', plate='thứ ba, bưng đĩa',
               step='độ cao, m', hour='giờ', hours=['8h00', '8h15', '8h30', '8h45', '9h00'], path='liên thông đường', connected='liên thông', flags='mọi lá cờ cùng một màu', middle='không giá trị nào ở giữa bị bỏ sót', locally='nếu thêm: liên thông đường địa phương', both='có hai đầu mút', none='thiếu hai đầu mút', metre='1 mét',
               titles=['Năm thanh ngắn dần, thanh sau bằng nửa thanh trước', 'Ngọn nến, quả trứng ở hai chỗ, hai cái bóng trên tường và chiếc bình', 'Hai ngón tay trên sợi dây, trên cái vòng và trên tấm khăn', 'Hai chuyến đi trên một trang giấy, một lên một xuống', 'Tám hòn đảo với ba cây cầu và chín chỗ vẽ nét chấm', 'Bốn ý tưởng và các mũi tên giữa chúng', 'Hai sợi dây và ông thủ thư cầm chìa khóa']),
}


def halves(t, num):
    s = Sheet(700, 330)

    def at(d):
        return 110 + (d - NEAR) * 11

    for d in range(NEAR, FAR + 1, 10):
        s.line(at(d), 40, at(d), 256, PALE, 1.5)
        s.text(at(d), 280, num(d), size=15)
    s.text(at(35), 312, t['dist'], size=15)
    s.line(at(30), 24, at(30), 262, INK, 2)
    for i, (a, b, m, _) in enumerate(halving(TEAPOT, 5)):
        y = 52 + 42 * i
        s.rect(at(a), y - 11, at(b) - at(a), 22, BLUE, r=4, opacity=.45)
        s.dot(at(m), y, ORANGE, 7)
        s.text(84, y + 5, t['attempt'] + num(i + 1), at='end', size=15)
    return s


def egg(s, x, y, unit):
    h = EGG * unit
    s.path(f'M{x - 7} {y - 14}h14l-4 14h-6z', '#fff', INK, 1.5)
    s.add(f'<ellipse cx="{x}" cy="{y - h + 13}" rx="9" ry="13" fill="#f3dcc0" stroke="{INK}" stroke-width="1.5"/>')


def candle(t, num):
    s = Sheet(700, 310)
    x0, y0, u, v = 70, 262, 5.6, 4.4
    wall = x0 + WALL * u
    s.line(24, y0, 684, y0, INK, 3)
    s.line(wall, 34, wall, y0, INK, 4)
    s.text(wall, 24, t['wall'], size=15)
    for d, colour, side in ((15, ORANGE, 5), (35, BLUE, 13)):
        h = shadow(d)
        s.line(x0, y0 - FLAME * v, wall - side - 4, y0 - h * v, colour, 2, DASH)
        s.line(wall - side, y0 - 4, wall - side, y0 - h * v, colour, 7)
        egg(s, x0 + d * u, y0, v)
        s.text(x0 + d * u, y0 + 24, f'{t["egg"]} {num(d)} cm', size=15)
        s.text(wall - 26, y0 - h * v + (-22 if d == 15 else 34), f'{t["shadow"]} {num(h, 1 if d == 35 else 0)} cm', at='end', size=15)
    s.rect(x0 - 6, y0 - 9, 12, 9, '#fff', INK, 1.5)
    s.path(f'M{x0} {y0 - 23}q7 9 0 13q-7 -4 0 -13z', ORANGE)
    s.text(x0, y0 - 34, t['flame'], size=15)
    top = y0 - 33 * v
    s.line(wall - 34, top, wall + 40, top, INK, 2.5, '2 5')
    s.path(f'M{wall + 42} {y0}q-10 -4 -10 -18V{top + 16}q0 -16 10 -16h28q10 0 10 16V{y0 - 18}q0 14 -10 18z', '#cfe0f2', INK, 2)
    s.path(f'M{wall + 80} {top + 34}q24 4 22 34t-22 34', stroke=INK, width=5)
    s.text(wall + 56, top - 30, t['jug'], size=15)
    s.text(wall + 56, top - 11, '33 cm', size=15)
    return s


def fingers(t, num):
    s = Sheet(700, 270)
    for x, name in ((120, 'string'), (350, 'ring'), (580, 'cloth')):
        s.text(x, 256, t[name], bold=True)
    # the string
    s.line(30, 120, 210, 120, INK, 5)
    s.arrow(44, 96, 108, 96, BLUE)
    s.arrow(196, 144, 132, 144, ORANGE)
    s.dot(30, 120, BLUE, 9)
    s.dot(210, 120, ORANGE, 9)
    s.text(40, 80, t['alice'], size=15)
    s.text(194, 170, t['oliver'], size=15)
    s.line(120, 106, 120, 134, INK, 2)
    s.text(120, 204, t['meet'], size=15)
    s.arrow(120, 188, 120, 140, GREY, 1.5, head=8)
    # the ring
    cx, cy, r = 350, 120, 56
    s.ring(cx, cy, r, colour=INK, width=5, dash='')
    for start, colour in ((180, BLUE), (0, ORANGE)):
        pts = [(cx + 78 * cos(radians(a)), cy - 78 * sin(radians(a))) for a in range(start - 25, start - 146, -5)]
        s.curve(pts[:-2], colour)
        s.arrow(*pts[-4], *pts[-1], colour)
    s.dot(cx - r, cy, BLUE, 9)
    s.dot(cx + r, cy, ORANGE, 9)
    s.text(cx - r + 14, cy + 5, t['alice'], size=14, at='start')
    s.text(cx + r - 14, cy + 25, t['oliver'], size=14, at='end')
    # the cloth
    s.rect(480, 40, 200, 160, SAND, INK, 2, 6)
    s.path('M512 120C545 62 612 62 640 108', stroke=BLUE, width=2.5)
    s.arrow(637, 103, 642, 111, BLUE)
    s.arrow(636, 128, 526, 128, ORANGE)
    s.dot(504, 126, BLUE, 9)
    s.dot(656, 126, ORANGE, 9)
    s.text(496, 156, t['alice'], size=15, at='start')
    s.text(670, 156, t['oliver'], size=15, at='end')
    return s


def ramp(t, num):
    s = Sheet(700, 350)

    def at(k, height):
        return 90 + 125 * k, 290 - height * 10

    for height in range(0, 25, 8):
        s.line(*at(0, height), *at(4, height), PALE, 1.5)
        s.text(78, at(0, height)[1] + 5, num(height), at='end', size=15)
    for k, hour in enumerate(t['hours']):
        s.line(*at(k, 0), *at(k, 24), PALE, 1.5)
        s.text(at(k, 0)[0], 314, hour, size=15)
    s.text(78, 26, t['step'], at='end', size=15)
    s.text(at(4, 0)[0] + 40, 314, t['hour'], at='start', size=15)
    s.curve([at(k, v) for k, v in enumerate(MONDAY)], BLUE, 4)
    s.curve([at(k, v) for k, v in enumerate(TUESDAY)], ORANGE, 4)
    k = 2 + 4 / 13
    x, y = at(k, 8 + 10 * 4 / 13)
    s.dot(x, y, INK, 7)
    s.text(x - 28, y + 46, t['meet'], at='start', size=15)
    s.text(at(3, 0)[0] - 4, 74, t['cake'], at='end', size=15)
    s.line(at(3, 0)[0] + 2, 72, *at(3.6, 21.8), GREY, 1.3)
    s.text(at(2, 0)[0] + 10, 270, t['plate'], at='start', size=15)
    return s


def islands(t, num):
    s = Sheet(700, 330)
    s.rect(6, 6, 688, 318, '#e4eef7', r=10)
    bad = weak(BUILT)
    seat = {c: (x + 25, y + 5) for c, (x, y) in SEATS.items()}
    for b in BRIDGES:
        p, q = seat[b[0]], seat[b[1]]
        if b in BUILT:
            s.line(*p, *q, ORANGE if b in bad else BLUE, 8)
        else:
            s.line(*p, *q, GREY, 2.2, '1 8')
    for c, (x, y) in seat.items():
        s.add(f'<circle cx="{x}" cy="{y}" r="21" fill="#f5e6c0" stroke="{INK}" stroke-width="2"/>')
        s.text(x, y + 6, c, size=18, bold=True)
    return s


def ideas(t, num):
    s = Sheet(700, 330)

    def box(x, y, w, words, bold=False):
        s.rect(x - w / 2, y - 25, w, 50, SAND, INK, 2, 9)
        s.text(x, y + 6, words, bold=bold)

    s.arrow(330, 68, 330, 142, INK)
    s.arrow(370, 142, 370, 68, GREY, 2.5, '3 6')
    s.text(388, 111, t['locally'], at='start', size=15)
    s.arrow(290, 196, 190, 262, INK)
    s.arrow(216, 268, 316, 202, INK)
    s.arrow(400, 196, 500, 262, INK)
    box(350, 40, 230, t['path'], True)
    box(350, 170, 230, t['connected'], True)
    box(160, 290, 280, t['flags'])
    box(525, 290, 310, t['middle'])
    return s


def strings(t, num):
    s = Sheet(700, 270)
    s.add(kit.person('bernard', 90, 252, 1.25, 1, 20))
    x, y = 144, 100
    s.ring(x + 6, y, 13, colour=INK, width=6, dash='')
    s.path(f'M{x + 6} {y + 13}V{y + 74}M{x + 6} {y + 68}h18M{x + 6} {y + 52}h14', stroke=INK, width=7)
    for y, words in ((70, t['both']), (170, t['none'])):
        s.line(210 + (12 if y == 170 else 0), y, 660 - (12 if y == 170 else 0), y, BLUE, 6)
        s.text(435, y - 24, words, bold=True)
    for x in (210, 660):
        s.dot(x, 70, BLUE, 9)
        s.add(f'<circle cx="{x}" cy="170" r="9" fill="#fff" stroke="{INK}" stroke-width="2.2" stroke-dasharray="4 3"/>')
    s.size(210, 220, 660, 220, t['metre'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((halves, candle, fingers, ramp, islands, ideas, strings), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
