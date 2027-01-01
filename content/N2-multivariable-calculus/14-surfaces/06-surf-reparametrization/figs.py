"""The seven pictures of N2 14.6, drawn from the numbers in sums.py."""
import sys
from math import atan2, cos, pi, sin, sqrt
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import RINGS, TENT, pole, tent

sys.path.append(str(Path(__file__).resolve().parents[1]))
from round import RoundTent  # noqa: E402
from space import Space, add, steps  # noqa: E402

GREEN = '#3f7d4e'
S = sqrt(8)
TEXT = {
    'en': dict(
        nell='Nell’s book', his='the tailor’s book', lazy='every second blue thread', length='pole', ground='ground', mast='mast', patch='patch', cloth='the tailor’s flat cloth', grass='the ground from above',
        s='distance s', t='turn t', full='2π', names=('0 to 1', '1 to 2', '2 to 3'), first='distance first', second='turn first', out='OUT', one='1', two='2', edge='2', at='1.9', ball='half ball, radius 2',
        road=[('Two books', 'poles of 3 and 8.49'), ('Larger steps', 'twice the ground too'), ('The determinant', 'the ground under a board'),
              ('Three rings', 'the same cloth'), ('The labels', 'the order is the side'), ('Bad places', 'top, edge, twice round')],
        titles=['The round tent twice. On the left with two kinds of straight threads and a pole at the patch, on the right with rings and lines from the top and a pole in the same direction, 2.83 times as long',
                'Three pieces of ground at the patch: a square of area 1, a rectangle of area 2, and a slanted rectangle of area 2.83',
                'On the left a rectangle with distance and turn as sides and three equal strips, one piece of each strip coloured. On the right the three rings on the ground with the same pieces, which grow outward',
                'For each of the three rings two rectangles of the same area, one for each book: ground times pole',
                'The patch twice with the two threads numbered. On the left the pole stands outside the tent, on the right it stands inside',
                'The cross cut of a half ball with equal strips of ground under it. The poles get longer and longer towards the edge',
                'Six boxes: two books, larger steps, the determinant, three rings, the labels, bad places']),
    'vi': dict(
        nell='sổ của bà Nell', his='sổ của ông thợ may', lazy='hai sợi xanh dương tính một', length='sào', ground='đất', mast='cột', patch='miếng vá', cloth='tấm vải phẳng của ông thợ may', grass='mặt đất nhìn từ trên',
        s='khoảng cách s', t='góc quay t', full='2π', names=('0 tới 1', '1 tới 2', '2 tới 3'), first='khoảng cách đứng trước', second='góc quay đứng trước', out='NGOÀI', one='1', two='2', edge='2', at='1,9', ball='nửa quả bóng, bán kính 2',
        road=[('Hai cuốn sổ', 'sào dài 3 và 8,49'), ('Bước dài hơn', 'đất cũng gấp đôi'), ('Định thức', 'phần đất dưới tấm ván'),
              ('Ba vòng', 'vẫn từng ấy vải'), ('Những cái nhãn', 'thứ tự định phía'), ('Chỗ xấu', 'đỉnh, mép, đi hai vòng')],
        titles=['Chiếc lều tròn vẽ hai lần. Bên trái có hai loại sợi chỉ thẳng và một cây sào ở miếng vá, bên phải có các vòng tròn và các sợi chạy từ đỉnh xuống, cây sào cùng hướng nhưng dài gấp 2,83 lần',
                'Ba mảnh đất ở miếng vá: hình vuông diện tích 1, hình chữ nhật diện tích 2 và hình chữ nhật nằm nghiêng diện tích 2,83',
                'Bên trái là hình chữ nhật có hai cạnh là khoảng cách và góc quay, chia thành ba dải bằng nhau, mỗi dải tô màu một mảnh. Bên phải là ba vòng trên mặt đất với đúng những mảnh ấy, càng ra ngoài càng to',
                'Mỗi vòng trong ba vòng có hai hình chữ nhật cùng diện tích, mỗi cuốn sổ một hình: đất nhân với sào',
                'Miếng vá vẽ hai lần, hai sợi chỉ được đánh số. Bên trái cây sào đứng ngoài lều, bên phải cây sào đứng trong lều',
                'Nửa quả bóng cắt qua giữa, bên dưới là những dải đất rộng bằng nhau. Càng gần mép các cây sào càng dài',
                'Sáu ô: hai cuốn sổ, bước dài hơn, định thức, ba vòng, những cái nhãn, chỗ xấu']),
}


def nets(t, num):
    s = Sheet(700, 370)
    for x0, name, size in ((175, 'nell', 1), (525, 'his', S)):
        p = RoundTent(s, x0, 272, 46, 105)
        p.skin()
        if size == 1:
            p.threads()
        else:
            for r in (.5, 1, 1.5, 2, 2.5):
                p.on(lambda a, r=r: (r * cos(a), r * sin(a)), -pi, 1.4 * pi, BLUE, 1.6, 240)
            for k in range(16):
                a = pi * k / 8
                p.on(lambda r, a=a: (r * cos(a), r * sin(a)), 0, 3, ORANGE, 1.6)
        p.outline()
        at = tent(2, 2)
        p.arrow(at, add(at, (2, 2, 1), size / 3), GREEN, 5, 13), p.dot(at, INK, 5)
        s.text(x0, 26, t[name], bold=True)
        s.text(x0, 356, t['length'] + ' ' + num(3 * size, 0 if size == 1 else 2), GREEN, bold=True)
    return s


def pieces(t, num):
    s = Sheet(700, 330)
    k = 42
    for x0, name, a, b, size in ((40, 'nell', (1, 0), (0, 1), 1), (272, 'lazy', (2, 0), (0, 1), 2), (500, 'his', (cos(pi / 4), sin(pi / 4)), (-2, 2), S)):
        y0 = 262
        def q(u, v, x0=x0, y0=y0):
            return x0 + k * u, y0 - k * v
        s.line(*q(-.4, 0), *q(4.2, 0), GREY, 1.2), s.line(*q(0, -.4), *q(0, 5), GREY, 1.2)
        for i in range(1, 5):
            s.line(*q(i, 0), *q(i, 4.8), '#dddddd', 1), s.line(*q(0, i), *q(4.2, i), '#dddddd', 1)
        if name == 'his':
            s.curve([q(S * cos(r), S * sin(r)) for r in steps(0, pi / 2, 40)], BLUE, 1.6)
            s.line(*q(0, 0), *q(3.4, 3.4), ORANGE, 1.6)
        p = (2, 2)
        s.poly([q(*c) for c in (p, (p[0] + a[0], p[1] + a[1]), (p[0] + a[0] + b[0], p[1] + a[1] + b[1]), (p[0] + b[0], p[1] + b[1]))], GREEN, 'none', 0, .3)
        s.arrow(*q(*p), *q(p[0] + a[0], p[1] + a[1]), ORANGE, 3.5), s.arrow(*q(*p), *q(p[0] + b[0], p[1] + b[1]), BLUE, 3.5)
        s.dot(*q(2, 2), INK, 5), s.dot(*q(0, 0), INK, 4)
        s.text(x0 + 2 * k + 6, 26, t[name], bold=True, size=15)
        s.text(x0 + 6, y0 + 18, t['mast'], at='start', size=14)
        s.text(*(q(3, 1.75) if name == 'his' else (x0 + 2 * k + 30, y0 - 2 * k + 20)), t['patch'], size=14)
        s.text(x0 + 2 * k + 6, 314, t['ground'] + ' ' + num(size, 0 if size < 2.5 else 2), GREEN, bold=True)
    return s


def strips(t, num):
    s = Sheet(700, 380)
    colours = (ORANGE, BLUE, GREEN)
    k, x0, y0 = 46, 70, 335
    for i, c in enumerate(colours):
        s.rect(x0 + i * k, y0 - 2 * pi * k, k, 2 * pi * k, c, INK, 1.2, 0, .22)
        s.rect(x0 + i * k, y0 - (pi / 6 + pi / 4) * k, k, pi / 4 * k, c, INK, 1.6, 0, .9)
        s.text(x0 + (i + 1) * k, y0 + 20, str(i + 1), size=15)
    s.text(x0, y0 + 20, '0', size=15), s.text(x0 - 12, y0 - 2 * pi * k + 8, t['full'], at='end', size=15)
    s.text(x0 + 3 * k + 14, y0 + 20, t['s'], at='start', size=15), s.text(x0 + 3 * k + 14, y0 - 2 * pi * k + 12, t['t'], at='start', size=15)
    s.text(20, 26, t['cloth'], at='start', bold=True)
    cx, cy, k = 515, 205, 50
    for r, c in ((3, GREEN), (2, BLUE), (1, ORANGE)):
        s.add(f'<circle cx="{cx}" cy="{cy}" r="{r * k}" fill="#fff"/><circle cx="{cx}" cy="{cy}" r="{r * k}" fill="{c}" fill-opacity=".22" stroke="{INK}" stroke-width="1.2"/>')
    for i, c in enumerate(colours):
        arc = steps(pi / 6, pi / 6 + pi / 4, 20)
        pts = [(cx + k * (i + 1) * cos(a), cy - k * (i + 1) * sin(a)) for a in arc] + [(cx + k * i * cos(a), cy - k * i * sin(a)) for a in reversed(arc)]
        s.poly(pts, c, INK, 1.6, .9)
    s.text(cx, 26, t['grass'], bold=True)
    s.arrow(300, 205, 345, 205, GREY, 3)
    return s


def rectangles(t, num):
    s = Sheet(700, 306)
    kx, ky, y0 = 8.6, 27, 232
    x = 36
    for i, r in enumerate(RINGS):
        ground, high = 2 * pi * r, sqrt(1 + r * r)
        left = x
        for w, h, c in ((ground, high, ORANGE), (2 * pi, r * high, BLUE)):
            s.rect(x, y0 - h * ky, w * kx, h * ky, c, INK, 1.2, 0, .5)
            s.text(x + w * kx / 2, y0 + 19, num(w, 2), size=14)
            s.text(x + w * kx / 2, y0 - h * ky - 8, num(h, 3), size=14)
            x += w * kx + 24
        s.text((left + x - 24) / 2, y0 + 44, t['names'][i] + ': ' + num(ground * high, 2), bold=True, size=15)
        x += 34
    s.rect(36, 24, 16, 16, ORANGE, INK, 1, 0, .5), s.text(60, 38, t['nell'], at='start', size=15)
    s.rect(36, 50, 16, 16, BLUE, INK, 1, 0, .5), s.text(60, 64, t['his'], at='start', size=15)
    return s


def order(t, num):
    s = Sheet(700, 350)
    for x0, name, way in ((175, 'first', 1), (525, 'second', -1)):
        p = Space(s, x0 - 22, 205, 62, 70, 24)
        half = .95
        mid = pi / 4
        faces = [[tent(r * cos(c), r * sin(c)) for r, c in ((a, c0), (b, c0), (b, c1), (a, c1))] for a, b in zip(steps(S - half, 3.05, 8), steps(S - half, 3.05, 8)[1:], strict=False)
                 for c0, c1 in zip(steps(mid - .55, mid + .55, 12), steps(mid - .55, mid + .55, 12)[1:], strict=False)]
        # the patch of cloth is moved so that the place (2, 2) stands at the origin
        shift = tent(2, 2)
        faces = [[tuple(a - b for a, b in zip(q, shift, strict=True)) for q in f] for f in faces]
        down, along = [(cos(mid) * .5, sin(mid) * .5, -S * .5), (-sin(mid) * 1.5, cos(mid) * 1.5, 0)]
        tip = tuple(way * c * .62 for c in (2, 2, 1))
        if way < 0:
            s.arrow(*p(0, 0, 0), *p(*tip), GREEN, 5, '7 5', 13)
        p.faces(faces, '#cfc3a5', edge='none', width=0, opacity=.8 if way < 0 else 1)
        edge = [tent(r * cos(c), r * sin(c)) for r, c in [(S - half, c) for c in steps(mid - .55, mid + .55, 20)] + [(r, mid + .55) for r in steps(S - half, 3.05, 12)]
                + [(3.05, c) for c in steps(mid + .55, mid - .55, 20)] + [(r, mid - .55) for r in steps(3.05, S - half, 12)]]
        p.curve([tuple(a - b for a, b in zip(q, shift, strict=True)) for q in edge], INK, 1.5)
        p.arrow((0, 0, 0), down, ORANGE, 4), p.arrow((0, 0, 0), along, BLUE, 4)
        if way > 0:
            p.arrow((0, 0, 0), tip, GREEN, 5, 13)
        p.dot((0, 0, 0), INK, 5)
        p.text(down, '1' if way > 0 else '2', 2, 20, colour=ORANGE, bold=True), p.text(along, '2' if way > 0 else '1', 14, 2, colour=BLUE, bold=True)
        s.text(x0, 26, t[name], bold=True)
        s.text(x0, 334, t['ad'], bold=True) if 'ad' in t else s.text(x0, 334, f'ad − bc = {num(way * S, 2)}'.replace('-', '−'), GREEN, bold=True)
    return s


def half(t, num):
    s = Sheet(700, 330)
    k, x0, y0 = 100, 300, 270
    s.poly([(x0 + k * 2 * cos(a), y0 - k * 2 * sin(a)) for a in steps(0, pi, 90)], SAND)
    s.curve([(x0 + k * 2 * cos(a), y0 - k * 2 * sin(a)) for a in steps(0, pi, 90)], INK, 3)
    s.line(40, y0, 680, y0, INK, 2)
    for i in range(10):
        a, b = i * .2, (i + 1) * .2
        c = (ORANGE, BLUE)[i % 2]
        s.line(x0 + k * a, y0, x0 + k * b, y0, c, 7)
        mid = (a + b) / 2
        for x in (a, b):
            s.line(x0 + k * x, y0, x0 + k * x, y0 - k * sqrt(max(4 - x * x, 0)), '#cccccc', 1)
        f = sqrt(4 - mid * mid)
        n = (mid / f, 1)
        at = (x0 + k * mid, y0 - k * f)
        s.arrow(*at, at[0] + k * n[0] / 3, at[1] - k * n[1] / 3, GREEN, 3, head=9)
    for i, part in enumerate(t['ball'].split(', ')):
        s.text(x0 - 95, y0 - 76 + 22 * i, part, bold=True, size=15)
    s.text(x0 + 192, y0 + 26, t['at'], at='end', size=15), s.text(x0 + 200, y0 + 26, t['edge'], at='start', size=15), s.text(x0, y0 + 26, '0', size=15)
    for x in (0, 190, 200):
        s.line(x0 + x, y0 - 6, x0 + x, y0 + 9, INK, 2)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


assert round(TENT, 1) == 64.1 and abs(pole(tent, 2, 2)[0] - 2) < 1e-6 and atan2(0, 1) == 0 and kit


def draw(lang, t, num):
    for i, make in enumerate((nets, pieces, strips, rectangles, order, half, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
