"""The six pictures of N2 16.5, drawn from the numbers in sums.py."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import R, W, polar

TEXT = {
    'en': dict(
        tray='the paper in the tray', out='the mountain', p='P', at='(2, θ)', there='(1.2, 1.6)', steps=('(1, 0)', '(0, 1)', '(0.6, 0.8)', '(−1.6, 1.2)'), names=('r', 'θ', 'x', 'y'),
        flat='area on the paper 6.28', round='area outside 9.42',
        clocks=('clock t', 'clock s'), sums='sum 1',
        faces=('the front', 'the back'), signs=('+ 3π', '− 3π'), east=('east', 'west'),
        grind='grind', carry='carry in', height='x²y', far='2xy dx + x² dy', near='r³ cos²θ sin θ', end='3.456 dr − 4.416 dθ', place='at r = 2, cos θ = 0.6', where=('on the mountain', 'on the paper'),
        road=[('Two steps', 'from the paper outside'), ('The pullback', 'the numbers come in'), ('The brackets', 'dx ∧ dy = r dr ∧ dθ'), ('Two clocks', 'one road, one sum'), ('The glass map', 'the minus stays'), ('Mill and tray', 'both orders agree')],
        titles=['Left squared paper with r and theta and two steps at r = 2, right x and y with the circle of radius 2 and two arrows (0.6, 0.8) and (minus 1.6, 1.2) at the place (1.2, 1.6)',
                'Left a rectangle of small squares, r from 1 to 2 and theta from 0 to 2 pi, right the ring with the same pieces; three pieces are coloured in both',
                'The road from (0, 0) to (1, 1) twice, left with the dots of the clock t, right with the dots of the clock s, close together at first and far apart at the end',
                'A glass map with a ring and a round arrow from the front and from the back, where the arrow turns the other way, with a cat beside it',
                'Four boxes in a square: x squared y, 2xy dx + x squared dy, r cubed cos squared theta sin theta, and 3.456 dr minus 4.416 d theta, joined by arrows for grinding and carrying in',
                'Six boxes: two steps, the pullback, the brackets, two clocks, the glass map, mill and tray']),
    'vi': dict(
        tray='tờ giấy trong khay', out='ngọn núi', p='P', at='(2; θ)', there='(1,2; 1,6)', steps=('(1; 0)', '(0; 1)', '(0,6; 0,8)', '(−1,6; 1,2)'), names=('r', 'θ', 'x', 'y'),
        flat='diện tích trên giấy 6,28', round='diện tích ngoài kia 9,42',
        clocks=('đồng hồ t', 'đồng hồ s'), sums='tổng bằng 1',
        faces=('mặt trước', 'mặt sau'), signs=('+ 3π', '− 3π'), east=('đông', 'tây'),
        grind='xay', carry='mang về', height='x²y', far='2xy dx + x² dy', near='r³ cos²θ sin θ', end='3,456 dr − 4,416 dθ', place='tại r = 2, cos θ = 0,6', where=('trên núi', 'trên giấy'),
        road=[('Hai bước đi', 'từ tờ giấy ra ngoài'), ('Kéo lùi', 'những con số vào nhà'), ('Mở ngoặc', 'dx ∧ dy = r dr ∧ dθ'), ('Hai đồng hồ', 'một đường, một tổng'), ('Bản đồ kính', 'dấu trừ ở lại'), ('Cối và khay', 'thứ tự nào cũng được')],
        titles=['Bên trái là giấy kẻ ô với r và theta cùng hai bước tại r = 2, bên phải là x và y với đường tròn bán kính 2 và hai mũi tên (0,6; 0,8) và (trừ 1,6; 1,2) tại chỗ (1,2; 1,6)',
                'Bên trái là hình chữ nhật gồm các ô nhỏ, r từ 1 đến 2 và theta từ 0 đến 2 pi, bên phải là vành khuyên với cùng những mẩu ấy; ba mẩu được tô màu ở cả hai bên',
                'Con đường từ (0; 0) đến (1; 1) vẽ hai lần, bên trái với các chấm của đồng hồ t, bên phải với các chấm của đồng hồ s, lúc đầu sát nhau và về cuối xa nhau',
                'Tấm bản đồ kính có vành khuyên và mũi tên vòng, nhìn từ mặt trước và từ mặt sau, ở mặt sau mũi tên quay chiều kia, bên cạnh có một con mèo',
                'Bốn ô xếp thành hình vuông: x bình phương y, 2xy dx + x bình phương dy, r lập phương cos bình phương theta sin theta, và 3,456 dr trừ 4,416 d theta, nối bằng các mũi tên xay và mang về',
                'Sáu ô: hai bước đi, kéo lùi, mở ngoặc, hai đồng hồ, bản đồ kính, cối và khay']),
}


def steps(t, num):
    s = Sheet(700, 400)
    s.text(150, 26, t['tray'], bold=True), s.text(520, 26, t['out'], bold=True)
    p = s.plane(60, 340, 62, (0, 3), (0, 4), names=t['names'][:2], num=num)
    x, y = p(R, W)
    s.arrow(x, y, *p(R + 1, W), ORANGE, 4), s.arrow(x, y, *p(R, W + 1), BLUE, 4), s.dot(x, y, INK, 5)
    s.text(x + 34, y + 24, t['steps'][0], ORANGE, bold=True), s.text(x - 8, y - 46, t['steps'][1], BLUE, at='end', bold=True)
    s.text(x - 12, y + 6, t['at'], at='end', size=15)
    s.arrow(282, 190, 352, 190, GREY, 3), s.text(317, 178, t['p'], GREY, bold=True, italic=True, size=19)
    q = s.plane(472, 340, 62, (-1, 3), (0, 4), names=t['names'][2:], num=num)
    s.curve([q(*polar(R, k * pi / 2 / 40)) for k in range(46)], GREY, 1.5)
    a, b = polar(R, W)
    x, y = q(a, b)
    s.line(*q(0, 0), x, y, GREY, 1.5, dash='5 5')
    s.arrow(x, y, *q(a + .6, b + .8), ORANGE, 4), s.arrow(x, y, *q(a - 1.6, b + 1.2), BLUE, 4), s.dot(x, y, INK, 5)
    s.text(x + 48, y - 40, t['steps'][2], ORANGE, at='start', bold=True), s.text(*q(.15, 3.3), t['steps'][3], BLUE, at='start', bold=True)
    s.text(x + 14, y + 12, t['there'], at='start', size=15)
    return s


def strip(t, num):
    s = Sheet(700, 370)
    u, x0, y0, n, m = 47, 90, 325, 12, 4
    cx, cy, v = 490, 175, 70
    marked = {(0, 1): ORANGE, (3, 1): ORANGE, (1, 7): BLUE}
    for i in range(m):
        for j in range(n):
            r, h, w, g = 1 + i / m, 1 / m, 2 * pi * j / n, 2 * pi / n
            c = marked.get((i, j))
            s.rect(x0 + u * r, y0 - u * (w + g), u * h, u * g, c or PALE, GREY, 1, opacity=.75 if c else 1)
            pts = [(r, w + g * k / 8) for k in range(9)] + [(r + h, w + g * k / 8) for k in range(8, -1, -1)]
            s.poly([(cx + v * a * cos(b), cy - v * a * sin(b)) for a, b in pts], c or PALE, GREY, 1, opacity=.75 if c else 1)
    s.arrow(x0, y0, x0 + 2.7 * u, y0, INK, 1.5, head=8), s.arrow(x0, y0, x0, y0 - 6.8 * u, INK, 1.5, head=8)
    s.text(x0 + 2.7 * u + 12, y0 + 5, 'r', italic=True), s.text(x0 - 14, y0 - 6.7 * u + 5, 'θ', italic=True)
    s.text(x0 + u, y0 + 18, '1', size=14), s.text(x0 + 2 * u, y0 + 18, '2', size=14), s.text(x0 - 8, y0 - 2 * pi * u + 5, '2π', at='end', size=15)
    s.line(x0 - 4, y0 - 2 * pi * u, x0 + 4, y0 - 2 * pi * u, INK, 1.5)
    s.text(x0 + 2.3 * u, y0 + 40, t['flat'], bold=True, size=15), s.text(cx, y0 + 40, t['round'], bold=True, size=15)
    s.dot(cx, cy, INK, 4)
    s.arrow(232, 175, 322, 175, GREY, 3), s.text(277, 163, t['p'], GREY, bold=True, italic=True, size=19)
    return s


def clocks(t, num):
    s = Sheet(700, 320)
    for x0, c, name, go in ((70, BLUE, t['clocks'][0], lambda k: k), (420, ORANGE, t['clocks'][1], lambda k: k * k)):
        p = s.plane(x0, 270, 210, (0, 1), (0, 1), names=('x', 'y'), num=num)
        s.curve([p(k / 40, (k / 40)**2) for k in range(41)], GREY, 2)
        for k in range(1, 11):
            a = go(k / 10)
            s.dot(*p(a, a * a), c, 6)
        s.text(*p(.3, .82), name, c, bold=True, size=19), s.text(*p(.3, .7), t['sums'], size=16)
    return s


def glass(t, num):
    s = Sheet(700, 310)
    for i, x0 in enumerate((40, 300)):
        k = 1 - 2 * i
        s.rect(x0, 50, 210, 210, '#dfe9f2', BLUE, 2.5, r=6)
        cx, cy = x0 + 105, 155
        s.add(f'<circle cx="{cx}" cy="{cy}" r="56" fill="none" stroke="#fffdf5" stroke-width="36"/>')
        s.dot(cx, cy, GREY, 20)
        pts = [(cx + k * 56 * cos(a), cy - 56 * sin(a)) for a in (.3 + j * 4.6 / 40 for j in range(41))]
        s.curve(pts[:-2], ORANGE, 4.5), s.arrow(*pts[-4], *pts[-1], ORANGE, 4.5, head=15)
        s.text(cx, 38, t['faces'][i], bold=True, size=18), s.text(cx, 292, t['signs'][i], bold=True, size=22)
        side = x0 + 200 if i == 0 else x0 + 10
        s.text(side, 250, t['east'][0], GREY, at='end' if i == 0 else 'start', size=15)
        s.text(x0 + 10 if i == 0 else x0 + 200, 250, t['east'][1], GREY, at='start' if i == 0 else 'end', size=15)
    s.add(kit.cat(610, 258, 1.5, look=-1))
    return s


def square(t, num):
    s = Sheet(700, 290)

    def box(x, y, words, fill):
        s.rect(x - 110, y - 26, 220, 52, fill, INK, 1.4, r=5), s.text(x, y + 7, words, bold=True, size=18)
    a, b, c, d = (230, 74), (560, 74), (230, 220), (560, 220)
    box(*a, t['height'], SAND), box(*b, t['far'], SAND), box(*c, t['near'], '#dfe9f2'), box(*d, t['end'], '#dfe9f2')
    s.text(560, 268, t['place'], size=15)
    for y in (74, 220):
        s.arrow(345, y, 445, y, ORANGE, 4, head=13), s.text(395, y - 12, 'd', ORANGE, bold=True, italic=True, size=20), s.text(395, y + 24, t['grind'], ORANGE, size=15)
    for x in (230, 560):
        s.arrow(x, 104, x, 190, BLUE, 4, head=13), s.text(x + 14, 152, t['carry'], BLUE, at='start', size=15)
        s.text(x - 12, 152, 'P*', BLUE, at='end', bold=True, italic=True, size=18)
    s.text(104, 80, t['where'][0], GREY, at='end', size=14), s.text(104, 226, t['where'][1], GREY, at='end', size=14)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((steps, strip, clocks, glass, square, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
