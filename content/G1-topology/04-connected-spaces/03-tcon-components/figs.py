"""The seven pictures of the islands, the ribbon and the fence. The bridges, the rounds and the addresses come from sums.py."""
from fractions import Fraction
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BRIDGES, HILLTOPS, address, ribbon

DASH = '7 5'
SEA = '#dfeaf3'
PLACES = {'A': (165, 105, 88, 50), 'B': (360, 75, 58, 38), 'C': (300, 200, 56, 36), 'D': (505, 190, 88, 50), 'E': (625, 80, 42, 34)}

TEXT = {
    'en': dict(hill='hilltop', low='low meadow', x='x', comp='component of x', share='one common place', one='together they are connected', left='left third', right='right third', cut='cut out',
               round_='round', word='LR', middle='middle', p='p', q='q', missing=['the missing', 'pale'], zoom='enlarge 3 times', start='the whole ribbon', where='place',
               titles=['Five islands in the sea with seven hilltops', 'Connected sets that grow round a place, and two connected sets with a common place', 'Five islands with five numbered bridges', 'A ribbon after no round and after one to five rounds of cutting',
                       'The place one quarter in four rounds, each enlarged to the full length', 'A fence with pales that come nearer and nearer to two nails', 'The steps of the tale'],
               road=[('Begin at x', 'add what holds'), ('Component', 'the largest one'), ('Bridges', 'one less, or none'), ('Ribbon', 'cut the middles'), ('Dust', 'pieces of one grain'), ('Two nails', 'not parted, not one')]),
    'vi': dict(hill='đỉnh đồi', low='bãi cỏ thấp', x='x', comp='thành phần của x', share='một chỗ chung', one='gộp lại vẫn liên thông', left='một phần ba trái', right='một phần ba phải', cut='cắt bỏ',
               round_='lượt', word='TP', middle='giữa', p='p', q='q', missing=['thanh rào', 'bị mất'], zoom='phóng to 3 lần', start='cả dải ruy băng', where='chỗ',
               titles=['Năm hòn đảo trên biển với bảy đỉnh đồi', 'Các tập liên thông lớn dần quanh một chỗ, và hai tập liên thông có một chỗ chung', 'Năm hòn đảo với năm cây cầu đánh số', 'Dải ruy băng khi chưa cắt và sau một đến năm lượt cắt',
                       'Chỗ một phần tư qua bốn lượt, mỗi lượt được phóng to bằng cả dải', 'Hàng rào có các thanh tiến sát dần đến hai cái đinh', 'Các bước của câu chuyện'],
               road=[('Bắt đầu từ x', 'chỗ nào liền thì gộp'), ('Thành phần', 'tập lớn nhất'), ('Những cây cầu', 'bớt một hoặc không'), ('Dải ruy băng', 'cắt khúc giữa'), ('Đám bụi', 'mỗi mảnh một hạt'), ('Hai cái đinh', 'không tách, không liền')]),
}


def island(s, name, colour=SAND, edge=INK):
    cx, cy, rx, ry = PLACES[name]
    k = ord(name)
    pts = [(cx + rx * (1 + .07 * sin(3 * a + k)) * cos(a), cy + ry * (1 + .08 * cos(4 * a + k)) * sin(a)) for a in (2 * pi * i / 80 for i in range(80))]
    s.poly(pts, colour, edge, 2.5)


def hill(s, x, y, w=30, h=30):
    s.path(f'M{x - w} {y} Q{x - w * .4} {y - 2} {x - 5} {y - h} Q{x} {y - h - 5} {x + 5} {y - h} Q{x + w * .4} {y - 2} {x + w} {y}Z', '#a9c08a', INK, 1.6)


def sea(s, h):
    s.rect(6, 6, 688, h - 12, SEA, 'none', 0, 8)


def seven(t, num):
    s = Sheet(700, 280)
    sea(s, 280)
    for name, (cx, cy, *_) in PLACES.items():
        island(s, name)
        for k in range(HILLTOPS[name]):
            hill(s, cx + (0 if HILLTOPS[name] == 1 else -42 + 84 * k), cy + 8, 26, 28)
        s.text(cx, cy + (29 if HILLTOPS[name] == 1 else -26), name, bold=True)
    s.line(165, 112, 165, 176, INK, 1.3)
    s.text(165, 194, t['low'], size=15)
    s.line(547, 160, 575, 138, INK, 1.3)
    s.text(580, 142, t['hill'], at='start', size=15)
    s.add(kit.boat(80, 245, '#9b2f3f', .9))
    return s


def grow(t, num):
    s = Sheet(700, 280)
    for rx, ry, dx in ((130, 92, 18), (95, 66, 8), (60, 42, 2), (27, 20, 0)):
        s.add(f'<ellipse cx="{170 + dx}" cy="135" rx="{rx}" ry="{ry}" fill="{BLUE}" fill-opacity=".11" stroke="{INK}" stroke-width="{2.5 if rx == 130 else 1.4}"/>')
    s.dot(170, 135, INK, 5)
    s.text(184, 141, t['x'], bold=True)
    s.text(188, 260, t['comp'], bold=True)
    s.add(f'<ellipse cx="455" cy="135" rx="85" ry="62" fill="{BLUE}" fill-opacity=".14" stroke="{INK}" stroke-width="2"/>',
          f'<ellipse cx="600" cy="135" rx="60" ry="78" fill="{ORANGE}" fill-opacity=".14" stroke="{INK}" stroke-width="2"/>')
    s.dot(540, 135, INK, 6)
    s.line(540, 126, 540, 48, INK, 1.3)
    s.text(530, 38, t['share'], size=15)
    s.text(530, 260, t['one'], size=15, bold=True)
    return s


def bridges(t, num):
    s = Sheet(700, 280)
    sea(s, 280)
    ends = [((252, 100), (303, 78)), ((345, 108), (322, 168)), ((205, 146), (252, 180)), ((568, 158), (606, 106)), ((354, 200), (420, 194))]
    for n, ((a, b), (p, q)) in enumerate(zip(BRIDGES, ends, strict=True), 1):
        if n != 3:
            s.line(*p, *q, INK, 9)
            s.line(*p, *q, ORANGE, 5)
    for name, (cx, cy, *_) in PLACES.items():
        island(s, name)
        s.text(cx, cy + 6, name, bold=True, size=18)
    for n, (p, q) in enumerate(ends, 1):
        if n == 3:
            s.line(*p, *q, INK, 5, '1 9')
        else:
            s.dot(*p, INK, 4)
            s.dot(*q, INK, 4)
        x, y = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        dx, dy = {1: (2, -18), 2: (22, 6), 3: (-12, 20), 4: (-18, -6), 5: (0, 26)}[n]
        s.add(f'<circle cx="{x + dx}" cy="{y + dy}" r="12" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
        s.text(x + dx, y + dy + 5, str(n), size=15, bold=True)
    return s


def rounds(t, num):
    s = Sheet(700, 300)
    s.text(50, 28, t['round_'], size=15)
    for n in range(6):
        y = 45 + 42 * n
        s.text(50, y + 15, str(n), bold=True)
        for a, b in ribbon(n):
            s.rect(90 + 580 * float(a), y, max(580 * float(b - a), 1), 20, ORANGE)
    s.text(90, 292, num(0), size=15)
    s.text(670, 292, num(1), size=15)
    return s


def quarter(t, num):
    s = Sheet(700, 380)
    x = Fraction(1, 4)
    word = address(x, 4)
    x0, w = 110, 480
    for n in range(4):
        y = 50 + 88 * n
        s.rect(x0, y, w / 3, 26, BLUE, opacity=.28)
        s.rect(x0 + 2 * w / 3, y, w / 3, 26, BLUE, opacity=.28)
        s.path(f'M{x0 + w / 3} {y}H{x0 + 2 * w / 3}V{y + 26}H{x0 + w / 3}Z', stroke=GREY, width=1.5, extra='stroke-dasharray="4 4"')
        s.text(x0 + w / 2, y + 18, t['cut'], size=14)
        mark = x0 + w * float(x)
        s.dot(mark, y + 13, ORANGE, 8)
        left = word[n] == 'L'
        s.text(mark + (-28 if left else 28), y + 19, f'{x.numerator}/{x.denominator}', size=16, bold=True)
        s.text(660, y + 19, t['word'][0 if left else 1], size=20, bold=True)
        s.text(60, y + 18, f'{t["round_"]} {n + 1}', size=15)
        if n < 3:
            a = x0 if left else x0 + 2 * w / 3
            s.line(a, y + 28, x0, y + 86, GREY, 1.2, '3 4')
            s.line(a + w / 3, y + 28, x0 + w, y + 86, GREY, 1.2, '3 4')
        x = 3 * x if left else 3 * x - 2
    s.text(x0 + w / 3 / 2, 372, t['left'], size=14)
    s.text(x0 + 5 * w / 6, 372, t['right'], size=14)
    return s


def fence(t, num):
    s = Sheet(700, 340)
    x0, w, top, foot = 130, 500, 70, 270
    for n in range(1, 41):
        s.line(x0 + w / n, top, x0 + w / n, foot, BLUE, 4 if n < 6 else 2 if n < 14 else 1)
    for y, name in ((foot, t['p']), (top, t['q'])):
        s.add(f'<ellipse cx="{x0}" cy="{y}" rx="66" ry="34" fill="{ORANGE}" fill-opacity=".14" stroke="{INK}" stroke-width="1.8" stroke-dasharray="{DASH}"/>')
        s.dot(x0, y, INK, 6)
        s.text(x0 - 18, y + 6, name, bold=True, size=18)
    s.line(x0, top + 14, x0, foot - 14, GREY, 1.5, '2 7')
    for k, line in enumerate(t['missing']):
        s.text(12, 168 + 18 * k, line, at='start', size=14)
    for n, name in ((1, '1'), (2, '1/2'), (3, '1/3'), (4, '1/4')):
        s.text(x0 + w / n, 325, name, size=16)
    s.text(x0, 325, '0', size=16)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((seven, grow, bridges, rounds, quarter, fence, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
