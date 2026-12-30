"""The pictures of the workshop of N1 Chapter 7: two curves under the glass, the mirror on the curve, the cube of sugar, the two posts."""
import os
import sys
from math import atan2, cos, pi, sin

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import mirror, shell, sides, way

GREEN, SNOW, GLASS = '#166534', '#e8eef5', '#7d94a8'
TEXT = {
    'en': dict(titles=['The cork and the new wheel for h = 1, each with a line to the left and a line to the right', 'The crack for h = 1, h = 0.1 and h = 0.01', 'A mirror across the curve, turned wrongly and turned rightly',
                       'A cube of 4 by 4 by 4 lumps of sugar and what is missing to 5 by 5 by 5', 'Two posts one kilometre apart, with a wood between them'],
               names=('cork', 'new wheel'), both='both slopes: {}', left='left: {}', right='right: {}', wrong='a corner', good='no corner', mirror='mirror', parts=('three squares', 'three rows', 'one corner'), post=('first post', 'second post'), time=('3:00:00', '3:03:20'), way='1 kilometre', wood='nobody looks'),
    'vi': dict(titles=['Nút bấc và bánh xe mới với h = 1, mỗi hình một đường kẻ sang trái và một đường kẻ sang phải', 'Vết nứt với h = 1, h = 0,1 và h = 0,01', 'Chiếc gương chắn ngang đường cong, xoay sai và xoay đúng',
                       'Khối đường 4 nhân 4 nhân 4 và phần còn thiếu để thành 5 nhân 5 nhân 5', 'Hai cây cột cách nhau một kilômét, ở giữa là rừng'],
               names=('nút bấc', 'bánh xe mới'), both='hai độ dốc: {}', left='trái: {}', right='phải: {}', wrong='có góc gãy', good='hết góc gãy', mirror='gương', parts=('ba hình vuông', 'ba hàng', 'một viên ở góc'), post=('cột thứ nhất', 'cột thứ hai'), time=('3:00:00', '3:03:20'), way='1 kilômét', wood='không ai nhìn thấy'),
}


def glass(s, lang, t, num):
    for i in range(2):
        cx, cy, r = 185 + 330 * i, 150, 112
        u = r / 2.7
        left, right = sides(i, 1)
        s.add(f'<clipPath id="g{i}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><g clip-path="url(#g{i})">')
        s.line(cx - r, cy, cx + r, cy, GREY, 1)
        s.line(cx, cy - r, cx, cy + r, GREY, 1)
        s.curve([(cx + u * k / 20, cy - u * way(i, k / 20)) for k in range(-60, 61)], BLUE, 6)
        s.line(cx, cy, cx - 3 * u, cy + 3 * u * left, ORANGE, 2.5, '9 7')
        s.line(cx, cy, cx + 3 * u, cy - 3 * u * right, GREEN, 2.5, '9 7')
        s.dot(cx - u, cy + u * left, ORANGE)
        s.dot(cx + u, cy - u * right, GREEN)
        s.dot(cx, cy, INK)
        s.add('</g>')
        s.ring(cx, cy, r, colour=INK, width=4, dash='')
        s.text(cx, 26, t['names'][i], bold=True, size=18)
        s.text(cx - 60, 292, t['left'].format(num(round(left, 3))), ORANGE, bold=True)
        s.text(cx + 60, 292, t['right'].format(num(round(right, 3))), GREEN, bold=True)


def crack(s, lang, t, num):
    for i, h in enumerate((1, .1, .01)):
        cx, cy, r = 122 + 228 * i, 148, 100
        u = r / 2.7
        slope = sides(2, h)[1]
        s.add(f'<clipPath id="c{i}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><g clip-path="url(#c{i})">')
        s.line(cx - r, cy, cx + r, cy, GREY, 1)
        s.line(cx, cy - r, cx, cy + r, GREY, 1)
        # a point (x, y) with y on an even scale, so that the steep part is drawn well
        ys = [k / 40 * 2.8 for k in range(-40, 41)]
        s.curve([(cx + u * y ** 3 * h * h, cy - u * y) for y in ys], BLUE, 6)
        k = 3 / max(1, slope)
        s.line(cx, cy, cx - k * u, cy + k * u * slope, ORANGE, 2.5, '9 7')
        s.line(cx, cy, cx + k * u, cy - k * u * slope, GREEN, 2.5, '9 7')
        if i == 0:
            s.dot(cx - u, cy + u, ORANGE)
            s.dot(cx + u, cy - u, GREEN)
        s.dot(cx, cy, INK)
        s.add('</g>')
        s.ring(cx, cy, r, colour=INK, width=4, dash='')
        s.text(cx, 28, f'h = {num(h)}', bold=True, size=18)
        s.text(cx, 278, t['both'].format(num(round(slope, 1))), bold=True)


def edge(s, lang, t, num):
    good = atan2(float(mirror(5)) - 2.5, -5)
    for i, turn in enumerate((good + .42, good)):
        p = s.plane(48 + 345 * i, 366, 27, xs=(0, 10), ys=(0, 12), step=2)
        c, d = cos(turn), sin(turn)
        if i:
            for corners, across, up in ((((5, 2.5), (10, 2.5), (10, 7.5)), ('5', 7.5, 1.7), ('x', 9.4, 4.4)), (((5, 2.5), (5, 7.5), (0, 7.5)), ('x', 2.5, 7.8), ('5', 5.3, 5))):
                s.poly([p(*q) for q in corners], ORANGE, None, 0, .18)
                for name, a, b in (across, up):
                    s.text(*p(a, b), name, bold=True, italic=name == 'x')
        s.curve([p(k / 10, k * k / 1000) for k in range(100)], GREY, 1.5)
        image = []
        for k in range(12, 51):
            a, b = k / 10 - 5, k * k / 1000 - 2.5
            m = a * c + b * d
            image.append(p(5 + 2 * m * c - a, 2.5 + 2 * m * d - b))
        s.curve([p(k / 10, k * k / 1000) for k in range(51)], BLUE, 4)
        s.curve(image, ORANGE, 4)
        s.line(*p(5 - 2.2 * c, 2.5 - 2.2 * d), *p(5 + 2.2 * c, 2.5 + 2.2 * d), GLASS, 8)
        if i:
            s.line(*p(5 + 2.2 * c, 2.5 + 2.2 * d), *p(0, 7.5), INK, 2, '6 5')
            s.dot(*p(0, 7.5), INK)
            x, y = p(0, 7.5)
            s.text(x + 12, y - 10, num(7.5), at='start', bold=True)
        s.dot(*p(5, 2.5), INK)
        x, y = p(5 - 2.4 * c, 2.5 - 2.4 * d)
        s.text(x + 4, y + 16, t['mirror'], GLASS, bold=True, at='start' if i else 'middle')
        s.text(*p(5.2, 10.6), t['good' if i else 'wrong'], bold=True, size=18)


def sugar(s, lang, t, num):
    u, gap, middle, low = 14, 1.15, 62, 142
    at = lambda x, y, z: (middle + (x - y) * u * cos(pi / 6), low + (x + y) * u * sin(pi / 6) - z * u)

    def box(x, y, z, a, b, c, fill):
        for corner, e, f, n, m, light in (((x, y, z + c), (1, 0, 0), (0, 1, 0), a, b, .3), ((x + a, y, z), (0, 1, 0), (0, 0, 1), b, c, .75), ((x, y + b, z), (1, 0, 0), (0, 0, 1), a, c, .52)):
            go = lambda i, j: at(*(q + i * v + j * w for q, v, w in zip(corner, e, f, strict=True)))
            s.poly([go(0, 0), go(n, 0), go(n, m), go(0, m)], '#fff', None, 0)
            s.poly([go(0, 0), go(n, 0), go(n, m), go(0, m)], fill, None, 0, light)
            for i in range(n + 1):
                s.line(*go(i, 0), *go(i, m), INK, 1)
            for j in range(m + 1):
                s.line(*go(0, j), *go(n, j), INK, 1)

    box(0, 0, 0, 4, 4, 4, SAND)
    s.text(62, 222, 4 ** 3, bold=True)
    s.arrow(118, 144, 146, 144, INK, 2.5)
    u, middle, low = 21, 272, 150
    k = 4 + gap
    box(0, 0, 0, 4, 4, 4, SAND)
    box(0, 0, k, 4, 4, 1, BLUE)
    box(k, 0, 0, 1, 4, 4, BLUE)
    box(0, k, 0, 4, 1, 4, BLUE)
    box(k, 0, k, 1, 4, 1, GREEN)
    box(0, k, k, 4, 1, 1, GREEN)
    box(k, k, 0, 1, 1, 4, GREEN)
    box(k, k, k, 1, 1, 1, ORANGE)
    for i, (colour, n) in enumerate(zip((BLUE, GREEN, ORANGE), shell(4), strict=True)):
        y = 90 + 52 * i
        s.rect(430, y - 17, 22, 22, colour, INK, 1, opacity=.6)
        s.text(464, y, t['parts'][i], at='start', size=17)
        s.text(660, y, n, colour, at='end', bold=True, size=20)
    s.line(430, 214, 660, 214, INK, 1.5)
    s.text(660, 244, sum(shell(4)), at='end', bold=True, size=20)


def posts(s, lang, t, num):
    ground = 178
    s.rect(0, ground, 700, 62, SNOW)
    for k in range(13):
        x, h = 205 + 24 * k, 62 + 14 * (k * 7 % 4)
        s.poly([(x - 21, ground + 4), (x + 21, ground + 4), (x, ground - h)], '#3f6b52', '#2c4d3a', 1)
    for i, x in enumerate((130, 570)):
        s.line(x, ground + 6, x, 62, '#7a5a3c', 8)
        out = x + (54 if i else -54)
        s.rect(out - 28, ground - 44, 56, 48, '#c9a77a', INK, 1.5)
        s.poly([(out - 36, ground - 44), (out + 36, ground - 44), (out, ground - 74)], '#8a5a44', INK, 1.5)
        s.rect(out - 10, ground - 34, 20, 18, '#fff7d6', INK, 1.2)
        s.text(x, 26, t['post'][i], bold=True)
        s.text(x, 48, t['time'][i], ORANGE, bold=True, size=18)
    s.text(350, 48, t['wood'], GREY, size=17)
    s.size(130, 212, 570, 212, t['way'])
    s.add(kit.cat(52, ground + 44, .8, look=1))


def draw(lang, t, num):
    for i, (picture, h) in enumerate(((glass, 306), (crack, 292), (edge, 392), (sugar, 298), (posts, 250))):
        s = Sheet(700, h)
        picture(s, lang, t, num)
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
