"""The six pictures of F1 6.2, drawn from the rules that sums.py tests."""
from math import cos, hypot, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import HATS, TABLES

SKIN, HAT = '#f0cba8', '#7a3b2e'
TEXT = {
    'en': dict(
        names=['reflexive', 'symmetric', 'transitive'], notes=['a loop at each dot', 'there and back', 'the direct one too'], hat='each hat: size 52', cm='cm', of=['60', '12', '3'],
        row=['60 = 5 rods of 12', '12 = 4 rods of 3', 'so 60 = 5 · 4 rods of 3'], table='table', watch='the watchman, with his lamp', out='no table, no arrow',
        sym='symmetric', nsym='not symmetric', anti='antisymmetric', nanti='not antisymmetric', ex=['"is equal to"', '"divides"', '"in the same month"', '"knows", on Monday'],
        q='a question about all', no='"no"', yes='"yes"', one='one case against it', reason='a reason for any case', more=['A thousand cases for it', 'prove nothing.'], given=['Take any elements. Use only', 'what the "if" gives.'],
        titles=['Three drawings with dots and arrows: loops, arrows there and back, and a chain with its direct arrow',
                'Nine people on a bench with larger and larger heads, each with a hat of the same size',
                'A rod of 60 above five rods of 12 above twenty rods of 3',
                'Four tables with eleven people, and the watchman without a table and without an arrow',
                'Four small relations for the four pairs of answers to symmetric and antisymmetric',
                'A question about all goes to "no" by one case and to "yes" by a reason']),
    'vi': dict(
        names=['phản xạ', 'đối xứng', 'bắc cầu'], notes=['chấm nào cũng có vòng', 'có đi có về', 'có cả mũi tên thẳng'], hat='mũ nào cũng cỡ 52', cm='cm', of=['60', '12', '3'],
        row=['60 = 5 thanh 12', '12 = 4 thanh 3', 'vậy 60 = 5 · 4 thanh 3'], table='bàn', watch='bác gác đêm xách đèn', out='không bàn, không mũi tên',
        sym='đối xứng', nsym='không đối xứng', anti='phản đối xứng', nanti='không phản đối xứng', ex=['"bằng"', '"chia hết"', '"sinh cùng tháng"', '"quen mặt", thứ Hai'],
        q='câu hỏi về mọi phần tử', no='"không"', yes='"có"', one='một trường hợp trái ngược', reason='một lý do đúng cho tất cả', more=['Nghìn trường hợp thuận', 'cũng chưa chứng minh gì.'], given=['Lấy phần tử bất kỳ, chỉ dùng', 'điều mà chữ "nếu" cho.'],
        titles=['Ba hình vẽ bằng chấm và mũi tên: những cái vòng, những mũi tên đi và về, một chuỗi có mũi tên đi thẳng',
                'Chín người ngồi trên ghế băng, đầu to dần, ai cũng đội mũ cùng một cỡ',
                'Một thanh dài 60, bên dưới là năm thanh 12, dưới nữa là hai mươi thanh 3',
                'Bốn chiếc bàn có mười một người, và bác gác đêm không có bàn, không có mũi tên',
                'Bốn quan hệ nhỏ cho bốn kiểu trả lời về đối xứng và phản đối xứng',
                'Câu hỏi về mọi phần tử đi đến "không" nhờ một trường hợp, đi đến "có" nhờ một lý do']),
}


def head(s, x, y, dx, dy, colour, size=10):
    n = hypot(dx, dy)
    c, d, w = dx / n, dy / n, size * .45
    s.poly([(x, y), (x - size * c - w * d, y - size * d + w * c), (x - size * c + w * d, y - size * d - w * c)], fill=colour)


def link(s, p, q, colour=INK, r=22, bend=0, width=2, size=10):
    """An arrow from the dot p to the dot q. It keeps the distance r from both, and bend makes it a curve."""
    n = hypot(q[0] - p[0], q[1] - p[1])
    cx, cy = (p[0] + q[0]) / 2 - (q[1] - p[1]) / n * bend, (p[1] + q[1]) / 2 + (q[0] - p[0]) / n * bend
    ends = []
    for x, y in (p, q):
        m = hypot(cx - x, cy - y)
        ends.append((x + (cx - x) / m * r, y + (cy - y) / m * r, (x - cx) / m, (y - cy) / m))
    (x1, y1, _, _), (x2, y2, dx, dy) = ends
    s.path(f'M{x1:.1f} {y1:.1f}Q{cx:.1f} {cy:.1f} {x2 - dx * size * .7:.1f} {y2 - dy * size * .7:.1f}', stroke=colour, width=width)
    head(s, x2, y2, dx, dy, colour, size)


def loop(s, p, angle, colour=INK, r=22, reach=52, width=2, size=10):
    """A loop at the dot p. The angle says to which side it hangs, in degrees against the clock from the right."""
    a, b = radians(angle + 32), radians(angle - 32)
    (x1, y1), (x2, y2) = ((p[0] + r * cos(t), p[1] - r * sin(t)) for t in (a, b))
    (u1, v1), (u2, v2) = ((p[0] + reach * 1.25 * cos(t), p[1] - reach * 1.25 * sin(t)) for t in (a, b))
    m = hypot(x2 - u2, y2 - v2)
    dx, dy = (x2 - u2) / m, (y2 - v2) / m
    s.path(f'M{x1:.1f} {y1:.1f}C{u1:.1f} {v1:.1f} {u2:.1f} {v2:.1f} {x2 - dx * size * .7:.1f} {y2 - dy * size * .7:.1f}', stroke=colour, width=width)
    head(s, x2, y2, dx, dy, colour, size)


def three(t, num):
    s = Sheet(700, 290)
    for k, (name, note) in enumerate(zip(t['names'], t['notes'], strict=True)):
        x = 12 + k * 230
        s.rect(x, 12, 216, 266, SAND, GREY, 1, r=8)
        s.text(x + 108, 42, f'{k + 1}. {name}', size=17, bold=True)
        s.text(x + 108, 262, note, size=15)
        p = [(x + 44, 190), (x + 108, 112), (x + 172, 190)]
        if k == 0:
            for q in p:
                loop(s, q, 90, ORANGE, 13, 40)
        elif k == 1:
            for a, b in ((0, 1), (1, 2)):
                link(s, p[a], p[b], INK, 15, 14)
                link(s, p[b], p[a], ORANGE, 15, 14)
        else:
            link(s, p[0], p[1], INK, 15)
            link(s, p[1], p[2], INK, 15)
            link(s, p[0], p[2], ORANGE, 15)
        for q in p:
            s.dot(*q, BLUE, 11)
    return s


def bench(t, num):
    s = Sheet(700, 300)
    s.text(350, 30, t['hat'], size=17, bold=True)
    s.rect(20, 214, 660, 12, '#a67c52', r=3)
    for x in (94, 313, 605):
        s.line(x, 226, x, 268, '#a67c52', 8)
    coats = ['#2f6f8f', '#d9a41c', '#6b5b8c', '#2f6b5e', '#7a4a72', '#55753a', '#4a5560', '#2d4f9e', '#8a7a55']
    for i, size in enumerate(HATS):
        x, r = 58 + i * 73, 14 + (size - 52) * 1.9  # the heads are drawn larger than in truth, so that one can see them grow
        top = 156 - 2 * r + 14
        s.path(f'M{x - 20} 214Q{x - 22} 162 {x} 160Q{x + 22} 162 {x + 20} 214z', coats[i], coats[i], 1)
        s.dot(x, top + r, SKIN, r)
        s.dot(x - 4, top + r, INK, 1.8)
        s.dot(x + 4, top + r, INK, 1.8)
        lift = 6 if i < 3 else 2
        s.rect(x - 12, top - 14 + lift, 24, 14, HAT, r=3)
        s.line(x - 18, top + lift, x + 18, top + lift, HAT, 4)
        s.text(x, 254, size, size=16, bold=i in (0, 8))
    s.text(680, 288, t['cm'], at='end', size=15)
    s.arrow(76, 284, 620, 284, ORANGE, 2.5)
    return s


def rods(t, num):
    s, u, x0 = Sheet(700, 270), 11, 20
    s.rect(x0, 30, 60 * u, 40, BLUE, INK, 1.5, r=4, opacity=.55)
    s.text(350, 56, 60, size=18, bold=True)
    for i in range(5):
        s.rect(x0 + i * 12 * u, 96, 12 * u, 40, ORANGE, INK, 1.5, r=4, opacity=.45)
        s.text(x0 + (i + .5) * 12 * u, 122, 12, size=17, bold=True)
    for i in range(20):
        s.rect(x0 + i * 3 * u, 162, 3 * u, 40, '#4d7c5a', INK, 1.5, r=4, opacity=.35)
        s.text(x0 + (i + .5) * 3 * u, 188, 3)
    for i in range(6):
        s.line(x0 + i * 12 * u, 72, x0 + i * 12 * u, 94, GREY, 1.2, '3 4')
        s.line(x0 + i * 12 * u, 138, x0 + i * 12 * u, 160, GREY, 1.2, '3 4')
    for k, words in enumerate(t['row']):
        s.text(130 + 220 * k, 240, words, size=15, bold=k == 2)
    return s


def inn(t, num):
    s = Sheet(700, 400)
    for k, group in enumerate(TABLES):
        row, col = divmod(k, 2)
        cx, cy = 130 + col * 232, 104 + row * 192
        s.rect(cx - 106, cy - 90, 212, 180, SAND, GREY, 1, r=8)
        names = sorted(group)
        step = 360 / len(names)
        p = {n: (cx + 54 * cos(radians(90 - i * step)), cy + 4 - 46 * sin(radians(90 - i * step))) if len(names) > 2 else (cx - 40 + 80 * i, cy) for i, n in enumerate(names)}
        for a in names:
            for b in names:
                if a != b:
                    link(s, p[a], p[b], INK, 15, 5, 1.6, 8)
            x, y = p[a]
            side = 90 if len(names) == 2 else {90: 90, 0: 0, -90: -90, -180: 180}.get(round(90 - names.index(a) * step), 200 if x < cx else -20)
            loop(s, p[a], side, ORANGE, 14, 30, 1.8, 8)
        for a, q in p.items():
            s.dot(*q, BLUE, 12)
            s.text(q[0], q[1] + 5, a, '#fff', size=14, bold=True)
    s.add(kit.person(('edmund', dict(coat='#26365e', hair='#8a8a8a')), 580, 270, 1.15, -1, 12))
    s.line(533, 180, 533, 196, INK, 1.5)
    s.rect(525, 196, 16, 22, '#f2c14e', INK, 1.5, r=3)
    s.dot(620, 150, BLUE, 13)
    s.text(620, 155, 4, '#fff', size=15, bold=True)
    s.text(582, 312, t['watch'], size=15)
    s.text(582, 336, t['out'], size=15, bold=True)
    return s


def four_kinds(t, num):
    s, x0, y0, w, h = Sheet(700, 420), 146, 50, 260, 170
    for j, words in enumerate((t['anti'], t['nanti'])):
        s.text(x0 + j * (w + 12) + w / 2, 32, words, bold=True)
    for i, words in enumerate((t['sym'], t['nsym'])):
        s.text(134, y0 + i * (h + 12) + h / 2, words, at='end', bold=True)
    data = [({(1, 1), (2, 2), (3, 3)}, (1, 2, 3)), ({(1, 1), (2, 2), (1, 2), (2, 1), (3, 3)}, (1, 2, 3)),
            ({(1, 1), (2, 2), (6, 6), (1, 2), (1, 6), (2, 6)}, (1, 2, 6)), ({(1, 1), (1, 2), (2, 1), (3, 2)}, (1, 2, 3))]
    order = [(0, 0, 0), (0, 1, 1), (1, 0, 2), (1, 1, 3)]
    labels = [t['ex'][0], t['ex'][2], t['ex'][1], t['ex'][3]]
    for i, j, k in order:
        x, y = x0 + j * (w + 12), y0 + i * (h + 12)
        s.rect(x, y, w, h, SAND, GREY, 1, r=8)
        pairs, dots = data[k]
        p = {n: (x + 56 + 74 * m, y + (84 if m != 1 else (84 if k != 2 else 70))) for m, n in enumerate(dots)}
        for a, b in sorted(pairs):
            if a == b:
                loop(s, p[a], 90, BLUE, 14, 34, 1.8, 8)
            elif k == 2 and (a, b) == (1, 6):
                link(s, p[a], p[b], INK, 15, 44, 1.8, 9)
            else:
                link(s, p[a], p[b], ORANGE if (b, a) in pairs else INK, 15, 13 if (b, a) in pairs else 0, 1.8, 9)
        for n, q in p.items():
            s.dot(*q, INK, 12)
            s.text(q[0], q[1] + 5, n, '#fff', size=14, bold=True)
        s.text(x + w / 2, y + h - 16, labels[k], size=15)
    return s


def one_no(t, num):
    s = Sheet(700, 300)
    s.rect(225, 14, 250, 54, SAND, INK, r=9)
    s.text(350, 47, t['q'], bold=True)
    for x, first, last, more, colour in ((180, t['one'], t['no'], t['more'], ORANGE), (520, t['reason'], t['yes'], t['given'], BLUE)):
        s.arrow(350 + (x - 350) * .35, 72, x, 106, INK, 2)
        s.rect(x - 118, 110, 236, 50, colour, INK, 1.5, r=9, opacity=.18)
        s.text(x, 141, first)
        s.arrow(x, 164, x, 188, INK, 2)
        s.rect(x - 60, 192, 120, 40, '#fff', INK, 2, r=9)
        s.text(x, 218, last, size=18, bold=True)
        for i, words in enumerate(more):
            s.text(x, 258 + 22 * i, words, '#444', size=15)
    s.line(350, 100, 350, 286, PALE, 2)
    return s


PICTURES = (three, bench, rods, inn, four_kinds, one_no)


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
