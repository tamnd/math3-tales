"""The eight pictures of A1 12.3: an egg that came as an equation, its axes, its box, and other curves."""
from math import cos, cosh, pi, sin, sinh, sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import EGG, LEVEL, SHELF, form, half_axis

STEEP, GENTLE, SHELL = ORANGE, BLUE, '#efe3c8'
TEXT = {
    'en': dict(
        c=',', inside='less than 8: inside', outside='more than 8: outside', mixed='6 for x with y', half='3 and 3', paper='the paper', turned='the paper, turned', value='value', distance='distance from the middle, in hands',
        rim='the rim: 8', wrong='the box of Oliver', fits='the box that fits', long='4 hands', wide='2 hands', hands=('1 hand', '2 hands'), moves='where the points go', level='points with the value 8',
        names=dict(ellipse='ellipse', circle='circle', hyperbola='hyperbola', lines='two lines', nothing='no point'), values='eigenvalues', to='and',
        boxes=[('The equation', 'ask it at each point'), ('Symmetric matrix', 'halve the mixed number'), ('Eigenvectors', 'draw the two axes'), ('Eigenvalues', 'look at their signs'), ('Half axes', 'take the root of c/λ'), ('The box', 'long where λ is small')],
        titles=['A grid of points with the values of the expression. The points with values below 8 lie in a slanted oval',
                'A table with the rows x and y and the columns x and y: 5, 3, 3, 5. The number 6 is split into two threes',
                'The same slanted egg twice: on a straight sheet with the axes x and y, and on a turned sheet with the axes u and v',
                'Two curves that start at 0: the steep one reaches the height 8 at the distance 1, the gentle one at the distance 2',
                'Two boxes with the same egg: in the first the egg sticks out on both sides, and in the second it fits',
                'Five sheets: an ellipse, a circle, a hyperbola, two parallel lines, and an empty sheet, with their eigenvalues',
                'Two ellipses: the first is long to the upper right, and the second is long to the lower right',
                'The road from the equation over the matrix, its eigenvectors, its eigenvalues and the half axes to the box']),
    'vi': dict(
        c=';', inside='nhỏ hơn 8: bên trong', outside='lớn hơn 8: bên ngoài', mixed='số 6 của xy', half='3 và 3', paper='tờ giấy', turned='tờ giấy đã xoay', value='giá trị', distance='khoảng cách từ tâm, tính bằng gang tay',
        rim='vành: 8', wrong='hộp của Oliver', fits='hộp vừa khít', long='4 gang', wide='2 gang', hands=('1 gang', '2 gang'), moves='nơi các điểm đi đến', level='những điểm có giá trị 8',
        names=dict(ellipse='đường elip', circle='đường tròn', hyperbola='đường hypebol', lines='hai đường thẳng', nothing='không có điểm'), values='trị riêng', to='và',
        boxes=[('Phương trình', 'thử tại từng điểm'), ('Ma trận đối xứng', 'chia đôi số trước xy'), ('Vector riêng', 'vẽ hai trục'), ('Trị riêng', 'xem dấu của chúng'), ('Bán trục', 'lấy căn của c/λ'), ('Chiếc hộp', 'dài ở nơi λ nhỏ')],
        titles=['Lưới điểm cùng giá trị của biểu thức. Những điểm có giá trị nhỏ hơn 8 nằm trong một hình bầu dục nghiêng',
                'Bảng có hàng x, y và cột x, y: 5, 3, 3, 5. Số 6 được chia thành hai số 3',
                'Cùng một quả trứng nghiêng vẽ hai lần: trên tờ giấy đặt thẳng với trục x, y và trên tờ giấy đã xoay với trục u, v',
                'Hai đường cong bắt đầu từ 0: đường dốc lên đến 8 ở khoảng cách 1, đường thoải lên đến 8 ở khoảng cách 2',
                'Hai chiếc hộp với cùng một quả trứng: ở hộp thứ nhất trứng thò ra hai bên, ở hộp thứ hai trứng nằm vừa',
                'Năm tờ giấy: đường elip, đường tròn, đường hypebol, hai đường thẳng song song và một tờ trống, kèm trị riêng',
                'Hai đường elip: đường thứ nhất dài về góc trên bên phải, đường thứ hai dài về góc dưới bên phải',
                'Con đường từ phương trình qua ma trận, vector riêng, trị riêng và bán trục đến chiếc hộp']),
}


def oval(cx, cy, k, along, across):
    """An ellipse with the half axis along on the line (1, 1) and the half axis across on the line (1, −1)."""
    return [(cx + k * (along * cos(t) + across * sin(t)) / sqrt(2), cy - k * (along * cos(t) - across * sin(t)) / sqrt(2)) for t in (i * pi / 60 for i in range(121))]


def slanted_box(s, cx, cy, k, along, across, fill, stroke=INK, width=2, opacity=1):
    corners = ((along, across), (along, -across), (-along, -across), (-along, across))
    s.poly([(cx + k * (a + b) / sqrt(2), cy - k * (a - b) / sqrt(2)) for a, b in corners], fill, stroke, width, opacity)


def values(t, num):
    s = Sheet(700, 400)
    cx, cy, k = 230, 200, 74
    s.arrow(cx - 200, cy, cx + 205, cy, GREY, 1.4, head=9)
    s.arrow(cx, cy + 190, cx, cy - 192, GREY, 1.4, head=9)
    s.text(cx + 214, cy + 5, 'x', at='start', italic=True)
    s.text(cx + 12, cy - 182, 'y', at='start', italic=True)
    for x in range(-2, 3):
        for y in range(-2, 3):
            v = form(EGG, (x, y))
            fill = '#d3e2f3' if v < LEVEL else '#f8dfc6'
            s.add(f'<circle cx="{cx + k * x}" cy="{cy - k * y}" r="21" fill="{fill}" stroke="{BLUE if v < LEVEL else ORANGE}" stroke-width="1.8"/>')
            s.text(cx + k * x, cy - k * y + 6, num(v, 0), bold=True)
    for y, fill, stroke, words in ((150, '#d3e2f3', BLUE, t['inside']), (200, '#f8dfc6', ORANGE, t['outside'])):
        s.add(f'<circle cx="490" cy="{y}" r="13" fill="{fill}" stroke="{stroke}" stroke-width="1.8"/>')
        s.text(512, y + 5, words, at='start', size=15)
    return s


def split_six(t, num):
    s = Sheet(700, 250)
    x0, y0 = 392, 62
    s.matrix(x0, y0, [['5', '3'], ['3', '5']], 100, 70, fill=lambda i, j: ('#8d8d8d', .22) if i == j else (ORANGE, .35))
    for i, name in enumerate('xy'):
        s.text(x0 + 50 + 105 * i, y0 - 18, name, italic=True, bold=True, size=18)
        s.text(x0 - 26, y0 + 41 + 75 * i, name, italic=True, bold=True, size=18)
    for i, a in enumerate('xy'):
        for j, b in enumerate('xy'):
            s.text(x0 + 50 + 105 * j, y0 + 62 + 75 * i, f'{a} · {b}', '#666', size=14)
    s.rect(30, 98, 176, 60, '#fbe6d2', ORANGE, 1.8, 8)
    s.text(118, 134, t['mixed'], bold=True)
    s.text(288, 104, t['half'], ORANGE, bold=True, size=15)
    s.arrow(210, 128, 340, 128, ORANGE, 2.4)
    return s


def turn_paper(t, num):
    s = Sheet(700, 412)
    k, cy = 54, 206
    for cx, turned in ((178, False), (522, True)):
        if turned:
            slanted_box(s, cx, cy, k, 1.95, 2.25, '#fbf9f4', '#cbbf9f', 1.4)
        else:
            s.rect(cx - 150, cy - 150, 300, 300, '#fbf9f4', '#cbbf9f', 1.4, 0)
        s.poly(oval(cx, cy, k, 1, 2), SHELL, INK, 2.4)
        q = k / sqrt(2)
        if turned:
            for a, name, colour, side in ((1.75, 'u', STEEP, 1), (2.1, 'v', GENTLE, -1)):
                s.arrow(cx - a * q, cy + side * a * q, cx + a * q, cy - side * a * q, colour, 2.2, head=10)
                s.text(cx + a * q + 14, cy - side * a * q + (0 if side > 0 else 14), name, colour, bold=True, italic=True, size=18)
        else:
            s.arrow(cx - 135, cy, cx + 135, cy, GREY, 2.2, head=10)
            s.arrow(cx, cy + 135, cx, cy - 135, GREY, 2.2, head=10)
            s.text(cx + 128, cy + 24, 'x', '#555', bold=True, italic=True, size=18)
            s.text(cx + 16, cy - 124, 'y', '#555', bold=True, italic=True, size=18)
    s.text(178, 40, t['paper'], size=15)
    s.text(522, 28, t['turned'], size=15)
    s.text(178, 398, '5x² + 6xy + 5y² = 8', bold=True)
    s.text(522, 398, '8u² + 2v² = 8', bold=True)
    return s


def climbs(t, num):
    s = Sheet(700, 370)
    p = s.plane(110, 310, 200, (0, 2), (0, 8), step=1, unit_y=32, numbers=False, grid=False)
    for v in (2, 4, 6, 8):
        s.line(*p(0, v), *p(2.25, v), PALE if v < 8 else INK, 1 if v < 8 else 1.8, None if v < 8 else '7 5')
        s.text(p(0, v)[0] - 12, p(0, v)[1] + 5, num(v, 0), '#666', 'end', size=14)
    for d in (1, 2):
        s.line(*p(d, 0), *p(d, 8), GREY, 1.4, '3 4')
        s.text(p(d, 0)[0], 330, num(d, 0), size=15, bold=True)
    s.curve([p(i / 100, 8 * (i / 100) ** 2) for i in range(103)], STEEP, 4)
    s.curve([p(i / 100, 2 * (i / 100) ** 2) for i in range(206)], GENTLE, 4)
    s.dot(*p(1, 8), STEEP, 7)
    s.dot(*p(2, 8), GENTLE, 7)
    s.text(p(.62, 0)[0], p(0, 4.6)[1], '8u²', STEEP, 'end', bold=True, size=18)
    s.text(p(1.62, 0)[0], p(0, 4.1)[1], '2v²', GENTLE, 'start', bold=True, size=18)
    s.text(p(2.28, 8)[0], p(2, 8)[1] + 5, t['rim'], at='start', size=15)
    s.text(110, 24, t['value'], '#666', size=14)
    s.text(p(1, 0)[0], 358, t['distance'], '#666', size=14)
    return s


def boxes(t, num):
    s = Sheet(700, 370)
    k, cy = 62, 190
    for cx, along, across, word in ((178, 2.06, 1.06, t['wrong']), (522, 1.06, 2.06, t['fits'])):
        slanted_box(s, cx, cy, k, along, across, '#d9b98c', '#7a5a33', 5)
        s.poly(oval(cx, cy, k, 1, 2), SHELL, INK, 2.4, .92)
        s.text(cx, 24, word, bold=True)
    q = 62 / sqrt(2)
    for a1, b1, a2, b2, word, dx, dy, at in ((-1.34, -2, -1.34, 2, t['long'], -14, 14, 'end'), (-1, 2.36, 1, 2.36, t['wide'], 4, 28, 'start')):
        x1, y1, x2, y2 = (522 + q * (a1 + b1), cy - q * (a1 - b1), 522 + q * (a2 + b2), cy - q * (a2 - b2))
        s.arrow((x1 + x2) / 2, (y1 + y2) / 2, x1, y1, INK, 1.6, head=8)
        s.arrow((x1 + x2) / 2, (y1 + y2) / 2, x2, y2, INK, 1.6, head=8)
        s.text((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy, word, at=at, bold=True, size=15)
    return s


def shelf(t, num):
    s = Sheet(700, 278)
    for i, (key, (m, (one, two))) in enumerate(SHELF.items()):
        x0 = 8 + 138 * i
        cx, cy, k = x0 + 66, 116, 34
        s.rect(x0, 50, 132, 132, '#fbf9f4', '#cbbf9f', 1.4, 4)
        s.line(x0 + 4, cy, x0 + 128, cy, PALE, 1.2)
        s.line(cx, 54, cx, 178, PALE, 1.2)
        s.text(cx, 34, t['names'][key], bold=True, size=14)
        if one > 0 and two > 0:
            s.poly(oval(cx, cy, k, half_axis(one, 1), half_axis(two, 1)), SHELL, INK, 2.6)
        elif two < 0 < one:
            for side in (1, -1):
                pts = [(side * cosh(w / 10) / sqrt(3), sinh(w / 10)) for w in range(-11, 12)]
                s.curve([(cx + k * (u + v) / sqrt(2), cy - k * (u - v) / sqrt(2)) for u, v in pts], INK, 2.6)
        elif two == 0:
            for side in (1, -1):
                u = side / sqrt(2)
                s.line(cx + k * (u - 1.6) / sqrt(2), cy - k * (u + 1.6) / sqrt(2), cx + k * (u + 1.6) / sqrt(2), cy - k * (u - 1.6) / sqrt(2), INK, 2.6)
        a, b, c = m[0][0], 2 * m[0][1], m[1][1]
        words = {'ellipse': '2x² + 2xy + 2y²', 'circle': 'x² + y²', 'hyperbola': 'x² + 4xy + y²', 'lines': 'x² + 2xy + y²', 'nothing': '−x² − y²'}[key]
        assert (a, b, c) == {'ellipse': (2, 2, 2), 'circle': (1, 0, 1), 'hyperbola': (1, 4, 1), 'lines': (1, 2, 1), 'nothing': (-1, 0, -1)}[key]
        s.text(cx, 207, words, size=15.5)
        s.text(cx, 264, f"{num(one, 0)} {t['to']} {num(two, 0)}", STEEP, bold=True, size=17)
    s.text(14, 238, t['values'] + ':', '#666', 'start', size=16)
    return s


def two_uses(t, num):
    s = Sheet(700, 380)
    cy = 200
    for cx, k, along, across, word in ((178, 15.5, 8, 2, t['moves']), (522, 62, 1, 2, t['level'])):
        s.arrow(cx - 145, cy, cx + 145, cy, GREY, 1.3, head=9)
        s.arrow(cx, cy + 145, cx, cy - 145, GREY, 1.3, head=9)
        s.text(cx + 140, cy + 22, 'x', '#555', italic=True)
        s.text(cx + 14, cy - 136, 'y', '#555', italic=True)
        s.poly(oval(cx, cy, k, along, across), SHELL, INK, 2.4, .8)
        if along == 8:
            s.poly(oval(cx, cy, k, 1, 1), SAND, GREY, 2)
        q = k / sqrt(2)
        s.arrow(cx, cy, cx + q * along, cy - q * along, STEEP, 3)
        s.arrow(cx, cy, cx + q * across, cy + q * across, GENTLE, 3)
        words = ('× 8', '× 2') if along == 8 else t['hands']
        s.text(cx + q * along + (8 if along == 8 else 12), cy - q * along + (22 if along == 8 else -4), words[0], STEEP, 'start', bold=True)
        s.text(cx + q * across + (10 if along == 8 else -20), cy + q * across + (18 if along == 8 else 30), words[1], GENTLE, 'start', bold=True)
        s.text(cx, 28, word, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 216)
    s.road(t['boxes'])
    return s


def draw(lang, t, num):
    pictures = (values, split_six, turn_paper, climbs, boxes, shelf, two_uses, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
