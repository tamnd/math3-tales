"""The nine pictures of A1 13.5: three owners for one disc, the honest way back, the shortest and the nearest answer, and a threshold."""
from math import hypot

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import APPLES, NEAREST, READ, SHORTEST, STALL

DOUGH, CRUST = '#f0d9ae', '#8a5a24'
TEXT = {
    'en': dict(
        comma=', ', things=['the ball', 'the cylinder', 'the top'], owners=['the schoolmaster', 'the carpenter', 'the girl'], disc='the same disc', wide='3 numbers in, 2 out',
        back='2 numbers in, 3 out', inn='can go in', out='comes out', honest='the shortest', baskets=('first basket', 'second basket'), sum6='sum 6', lost='lost direction', scales=('first scale', 'second scale'),
        can='can come out', said='the scales said', near='nearest', pears=('small pear', 'large pear'), gives='all give', once=['ball', 'disc', 'disc'], trip='there and back', nothing='height 0',
        pull='pull σ', factor='factor on the way back', limit='threshold', below='a pull to the left of this line counts as 0',
        road=[('Look at the σ', 'which pulls are 0?'), ('Set a threshold', 'what is below it is 0'), ('Undo the pulls', '1/σ, and 0 for the rest'), ('Turn back', 'V Σ⁺ Uᵀ'), ('The answer', 'first nearest, then shortest')],
        titles=['A ball, a cylinder and a spinning top with a point at the bottom, each under the press, and three times the same flat disc',
                'The middle machine 5 0 0 / 0 2 0 and the way back with 1/5, 1/2 and a row of noughts',
                'The arrows (1, 0), (1, 1) and (1, 3) end on one dashed line and all give (3, 4). The shortest is (1, 0)',
                'The line of all pairs with the sum 6, with (6, 0), (5, 1) and (3, 3). The arrow to (3, 3) stands at a right angle to the line',
                'The point (3, 1) lies beside the line through (1, 2). The nearest point of the line is (1, 2)',
                'The line x + 2y = 1 and its point nearest to the origin, (0.2, 0.4)',
                'A ball becomes a disc on the first round trip and stays a disc on the second',
                'The curve 1/σ climbs near 0. At 0 stands a point with the value 0, and below the threshold the curve is cut off',
                'Five boxes: look at the σ, set a threshold, undo the pulls, turn back, the answer']),
    'vi': dict(
        comma='; ', things=['quả cầu', 'khối trụ', 'con quay'], owners=['thầy giáo', 'bác thợ mộc', 'cô bé'], disc='cùng một cái đĩa', wide='vào 3 số, ra 2 số',
        back='vào 2 số, ra 3 số', inn='có thể đã đi vào', out='đi ra', honest='ngắn nhất', baskets=('giỏ thứ nhất', 'giỏ thứ hai'), sum6='tổng bằng 6', lost='hướng bị mất', scales=('cân thứ nhất', 'cân thứ hai'),
        can='có thể đi ra', said='hai cân đã chỉ', near='gần nhất', pears=('quả nhỏ', 'quả to'), gives='đều cho ra', once=['quả cầu', 'cái đĩa', 'cái đĩa'], trip='đi rồi về', nothing='độ cao 0',
        pull='lực kéo σ', factor='hệ số nhân trên đường về', limit='ngưỡng', below='lực kéo nằm bên trái đường này coi như 0',
        road=[('Xem các σ', 'lực kéo nào bằng 0?'), ('Đặt ngưỡng', 'dưới ngưỡng coi như 0'), ('Trả lại lực kéo', '1/σ, còn lại là 0'), ('Xoay trở lại', 'V Σ⁺ Uᵀ'), ('Câu trả lời', 'gần nhất, rồi ngắn nhất')],
        titles=['Quả cầu, khối trụ và con quay chân nhọn lần lượt nằm dưới máy ép, và ba lần ra cùng một cái đĩa dẹt',
                'Máy giữa 5 0 0 / 0 2 0 và đường quay về với 1/5, 1/2 và một hàng số 0',
                'Các mũi tên (1; 0), (1; 1) và (1; 3) có đầu trên cùng một đường nét đứt và đều cho ra (3; 4). Ngắn nhất là (1; 0)',
                'Đường thẳng gồm mọi cặp số có tổng 6, với (6; 0), (5; 1) và (3; 3). Mũi tên đến (3; 3) vuông góc với đường thẳng',
                'Điểm (3; 1) nằm ngoài đường thẳng qua (1; 2). Điểm gần nhất trên đường thẳng là (1; 2)',
                'Đường thẳng x + 2y = 1 và điểm gần gốc tọa độ nhất trên đó, (0,2; 0,4)',
                'Đi rồi về lần thứ nhất, quả cầu thành cái đĩa. Lần thứ hai, cái đĩa vẫn là cái đĩa',
                'Đường cong 1/σ vọt lên khi gần 0. Ở số 0 có một điểm mang giá trị 0, và phần dưới ngưỡng bị cắt bỏ',
                'Năm ô: xem các σ, đặt ngưỡng, trả lại lực kéo, xoay trở lại, câu trả lời']),
}


def point(t, num, p):
    return f"({num(p[0])}{t['comma']}{num(p[1])})"


def square(s, p, q, cx, cy, d=12):
    a, b = ((v[0] / hypot(*v) * d, -v[1] / hypot(*v) * d) for v in (p, q))
    s.poly([(cx + a[0], cy + a[1]), (cx + a[0] + b[0], cy + a[1] + b[1]), (cx + b[0], cy + b[1])], stroke=INK, width=1.5, closed=False)


def clay(s, kind, x, y, r):
    """A piece of clay that stands on the line y: the ball, the cylinder, the top or the flat disc."""
    if kind == 0:
        s.path(f'M{x - r} {y - r}a{r} {r} 0 1 0 {2 * r} 0a{r} {r} 0 1 0 {-2 * r} 0z', DOUGH, CRUST)
        s.path(f'M{x - r} {y - r}a{r} {r * .3} 0 0 0 {2 * r} 0', 'none', CRUST, 1.2)
    elif kind == 1:
        h, e = 4 * r - r * .3, r * .3
        s.path(f'M{x - r} {y - h}v{h - e}a{r} {e} 0 0 0 {2 * r} 0v{e - h}', DOUGH, CRUST)
        s.path(f'M{x - r} {y - h}a{r} {e} 0 1 0 {2 * r} 0a{r} {e} 0 1 0 {-2 * r} 0z', DOUGH, CRUST)
    elif kind == 2:
        e = r * .3
        s.path(f'M{x - r} {y - 1.2 * r}L{x} {y}L{x + r} {y - 1.2 * r}a{r} {e} 0 1 0 {-2 * r} 0a{r} {e} 0 0 0 {2 * r} 0', DOUGH, CRUST)
        s.line(x, y - 1.2 * r, x, y - 2.1 * r, CRUST, 5)
    else:
        e = r * .3
        s.path(f'M{x - r} {y - e - 4}v4a{r} {e} 0 0 0 {2 * r} 0v-4', DOUGH, CRUST)
        s.path(f'M{x - r} {y - e - 4}a{r} {e} 0 1 0 {2 * r} 0a{r} {e} 0 1 0 {-2 * r} 0z', DOUGH, CRUST)


def press(t, num):
    s = Sheet(700, 370)
    for k in range(3):
        x, r = 120 + 230 * k, 30
        s.text(x, 26, t['things'][k], bold=True)
        s.line(x - 62, 228, x + 62, 228, INK, 5)
        for d in (-56, 56):
            s.line(x + d, 54, x + d, 228, GREY, 4)
        s.rect(x - 62, 48, 124, 8, GREY, INK, 1.2)
        s.line(x, 56, x, 78, INK, 5)
        s.rect(x - 48, 78, 96, 14, GREY, INK, 1.5, 3)
        clay(s, k, x, 225, r)
        s.arrow(x, 240, x, 276, INK, 2.5)
        clay(s, 3, x, 314, r)
        s.text(x, 340, t['disc'], size=15)
        s.text(x, 361, t['owners'][k], size=15, italic=True)
    return s


def middle(t, num):
    s, y = Sheet(700, 250), 70
    s.text(170, 30, t['wide'], bold=True)
    s.matrix(82, y + 24, [['5', '0', '0'], ['0', '2', '0']], fill=lambda i, j: ((ORANGE, BLUE)[i], .25) if i == j else (SAND, 1))
    s.text(170, 222, 'Σ', bold=True, size=20)
    s.arrow(312, y + 64, 404, y + 64, INK, 2.5)
    s.text(530, 30, t['back'], bold=True)
    s.matrix(472, y, [['1/5', '0'], ['0', '1/2'], ['0', '0']], fill=lambda i, j: ((ORANGE, BLUE)[i], .25) if i == j else ((GREY, .3) if i == 2 else (SAND, 1)))
    s.text(530, 222, 'Σ⁺', bold=True, size=20)
    return s


def three(t, num):
    s, u = Sheet(700, 270), 44
    x, y = 110, 205
    for i in range(4):
        s.line(x + i * u, y, x + i * u, y - 4 * u, PALE if i else GREY, 1)
    for j in range(5):
        s.line(x, y - j * u, x + 3 * u, y - j * u, PALE if j else GREY, 1)
    s.line(x + u, y + 8, x + u, y - 4 * u, INK, 1.5, '5 5')
    for p, c in (((1, 3), BLUE), ((1, 1), GREY), ((1, 0), ORANGE)):
        s.arrow(x, y, x + u, y - p[1] * u, c, 5 if c == ORANGE else 3.5)
        s.text(x + u + 10, y - p[1] * u + (22 if p[1] == 0 else 6), point(t, num, p) + (f", {t['honest']}" if p[1] == 0 else ''), at='start', bold=c == ORANGE)
    s.text(x + 1.5 * u, 256, t['inn'], size=15)
    s.rect(330, 90, 78, 60, '#e8c766', INK, 1.5, 5)
    for i, row in enumerate(STALL):
        for j, v in enumerate(row):
            s.text(354 + 30 * j, 115 + 25 * i, num(v), bold=True, size=17)
    s.arrow(280, 120, 322, 120, INK, 2.5)
    s.arrow(416, 120, 458, 120, INK, 2.5)
    x = 490
    for i in range(5):
        s.line(x + i * u * .9, y, x + i * u * .9, y - 3.6 * u, PALE if i else GREY, 1)
        s.line(x, y - i * u * .9, x + 3.6 * u, y - i * u * .9, PALE if i else GREY, 1)
    s.arrow(x, y, x + 2.7 * u, y - 3.6 * u, INK, 5)
    s.text(x + 2.7 * u - 8, y - 3.6 * u - 8, point(t, num, (3, 4)), bold=True)
    s.text(x + 1.8 * u, 256, t['out'], size=15)
    return s


def apples(t, num):
    s = Sheet(700, 370)
    p = s.plane(170, 310, 40, (0, 7), (0, 6), names=t['baskets'], num=num)
    s.line(*p(-.4, 6.4), *p(6.6, -.6), INK, 2.5)
    for q, c in ((APPLES[0], GREY), (APPLES[1], GREY), (APPLES[2], ORANGE)):
        s.arrow(*p(0, 0), *p(*q), c, 5 if c == ORANGE else 3)
        s.text(p(*q)[0] + 14, p(*q)[1] - 8, point(t, num, q), at='start', bold=c == ORANGE)
    square(s, (-1, -1), (1, -1), *p(3, 3))
    s.text(p(3, 3)[0] + 66, p(3, 3)[1] - 8, t['honest'], at='start', size=15)
    s.text(p(1, 5)[0] + 14, p(1, 5)[1] - 6, t['sum6'], at='start', size=15)
    s.arrow(480, 100, 540, 160, BLUE, 3)
    s.arrow(480, 100, 440, 60, BLUE, 3)
    s.text(530, 104, t['lost'], at='start', size=15)
    return s


def scales(t, num):
    s = Sheet(700, 400)
    p = s.plane(190, 370, 50, (0, 4), (0, 6), names=t['scales'], num=num)
    s.line(*p(0, 0), *p(3.2, 6.4), ORANGE, 4)
    s.text(p(3.2, 6.4)[0] + 12, p(3.2, 6.4)[1] + 14, t['can'], at='start', size=15)
    s.arrow(*p(*READ), *p(*NEAREST), BLUE, 3.5)
    square(s, (-1, -2), (2, -1), *p(*NEAREST))
    for q in ((3, 6), (.5, 1)):
        s.line(*p(*READ), *p(*q), GREY, 1.5, '5 5')
        s.dot(*p(*q), GREY, 6)
    s.dot(*p(*READ), INK, 7)
    s.dot(*p(*NEAREST), ORANGE, 8)
    s.text(p(*READ)[0] + 14, p(*READ)[1] + 5, f"{point(t, num, READ)}  {t['said']}", at='start', bold=True)
    s.text(p(3, 6)[0] + 14, p(3, 6)[1] + 26, point(t, num, (3, 6)), at='start')
    s.text(*p(1.32, 2.12), f"{point(t, num, (1, 2))}  {t['near']}", at='start', bold=True)
    s.text(*p(.55, .58), point(t, num, (.5, 1)), at='start')
    s.text(*p(2.5, 1.5), num(hypot(2, 1), 2), size=15, bold=True)
    s.text(p(3, 3.6)[0] + 10, p(3, 3.6)[1], '5', size=15, at='start')
    s.text(*p(2.1, .68), num(2.5), size=15)
    return s


def pears(t, num):
    s, u = Sheet(700, 290), 280
    x, y = 200, 240
    s.arrow(x - 30, y, x + 1.25 * u, y, GREY, 1.5, head=8)
    s.arrow(x, y + 20, x, y - .72 * u, GREY, 1.5, head=8)
    s.text(x + 1.25 * u + 8, y + 5, t['pears'][0], at='start', size=15)
    s.text(x, y - .72 * u - 10, t['pears'][1], size=15)
    for v in (.2, 1):
        s.line(x + v * u, y - 5, x + v * u, y + 5, GREY, 1.5)
        s.text(x + v * u, y + 26, num(v), size=15)
    s.line(x - 5, y - .4 * u, x + 5, y - .4 * u, GREY, 1.5)
    s.text(x - 12, y - .4 * u + 5, num(.4), size=15, at='end')
    s.line(x - .12 * u, y - .56 * u, x + 1.1 * u, y + .05 * u, INK, 2.5)
    s.arrow(x, y, x + SHORTEST[0] * u, y - SHORTEST[1] * u, ORANGE, 5)
    square(s, (-1, -2), (2, -1), x + .2 * u, y - .4 * u)
    s.text(x + .2 * u + 12, y - .4 * u - 10, f"{point(t, num, SHORTEST)}  {t['honest']}", at='start', bold=True)
    s.text(x + .66 * u, y - .17 * u - 22, f"x + 2y = 1,  {t['gives']} {point(t, num, NEAREST)}", at='start', size=15)
    return s


def trips(t, num):
    s = Sheet(700, 172)
    for k in range(3):
        x = 90 + 260 * k
        clay(s, 0 if k == 0 else 3, x, 112, 34)
        s.text(x, 142, t['once'][k], bold=True)
        if k:
            s.text(x, 162, t['nothing'], size=15)
        if k < 2:
            s.arrow(x + 64, 86, x + 196, 86, INK, 2.5)
            s.text(x + 130, 72, t['trip'], size=15)
    return s


def dust(t, num):
    s = Sheet(700, 340)
    p = s.plane(110, 290, 90, (0, 5), (0, 5), unit_y=44, num=num, names=(t['pull'], ''))
    s.text(126, 40, t['factor'], at='start', size=15)
    cut = .5
    s.rect(p(0, 0)[0], p(0, 5)[1], cut * 90, 5 * 44, SAND, None, opacity=.8)
    s.curve([p(v / 100, 100 / v) for v in range(20, 50)], GREY, 2)
    s.curve([p(v / 100, 100 / v) for v in range(50, 501, 5)], ORANGE, 4)
    s.line(*p(cut, 0), *p(cut, 5), INK, 1.5, '6 5')
    s.line(*p(0, 0), *p(cut, 0), ORANGE, 4)
    s.dot(*p(0, 0), ORANGE, 7)
    s.text(p(cut, 4.4)[0] + 34, p(cut, 4.4)[1], t['limit'], at='start', bold=True)
    s.line(p(cut, 4.4)[0] + 4, p(cut, 4.4)[1] - 5, p(cut, 4.4)[0] + 28, p(cut, 4.4)[1] - 5, INK, 1.5)
    s.text(p(cut, 4.4)[0] + 34, p(cut, 4.4)[1] + 21, t['below'], at='start', size=15)
    s.dot(*p(2, .5), ORANGE, 6)
    s.text(p(2, .5)[0], p(2, .5)[1] - 14, '2 → 1/2', size=15)
    s.dot(*p(5, .2), ORANGE, 6)
    s.text(p(5, .2)[0], p(5, .2)[1] - 14, '5 → 1/5', size=15)
    s.dot(*p(1, 1), ORANGE, 6)
    s.text(p(1, 1)[0] + 14, p(1, 1)[1] - 8, '1 → 1', size=15, at='start')
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'], w=204)
    return s


def draw(lang, t, num):
    pictures = (press, middle, three, apples, scales, pears, trips, dust, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
