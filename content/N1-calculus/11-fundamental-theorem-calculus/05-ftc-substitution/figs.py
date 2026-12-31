"""The six pictures of tale 11.5: two clocks at five moments, one clock over the other, the strips by both clocks, the clock inside a formula, the clock 1/t, the map."""
import os
import sys
from math import cos, pi, sin, sqrt

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from archive import BLUE, GREY, INK, PALE, SAND, SOFT, Graph, forked
from sheet import Sheet, both

TEXT = {
    'en': dict(titles=['Five pairs of clocks. The watch shows 12:00, 1:00, 1:25, 1:44 and 2:00, the wall clock shows 12:00, 1:00, 2:00, 3:00 and 4:00',
                       'The curve u = t squared from 0 to 2. Steps of half an hour below become steps of 0.25, 0.75, 1.25 and 1.75 at the left',
                       'Two regions with four strips each: at the left over the hours of the watch, at the right over the hours of the wall clock. Strips of the same number are equal in area',
                       'Two regions of area 3.393: t times the root of 1 + t squared from 0 to 2, and half the root of u from 1 to 5',
                       'The curve 1/t from −1 to 1, with a break at 0',
                       'A map: another clock changes the letter, the width and the ends. These meet in one page, and then come the clock in a formula and the clock that runs back or breaks'],
               watch='watch', wall='wall clock', t='t, watch', u='u, wall clock', moves='it moves by', left='(1 + t²) · 2t', right='1 + u', root='t · √(1 + t²)', half='√u / 2', land='area {}', none='at t = 0 it shows no time',
               shows='x = 1/t', tt='t',
               road=[('Another clock', 'u = g(t)'), ('The letter', 'f(u) becomes f(g(t))'), ('The width', "times the speed g′(t)"), ('The ends', 'read from the new clock'), ('One page, two clocks', 'chain rule, then tale 11.3'),
                     ('A clock in a formula', 'its speed must be there'), ('Back is allowed', 'but a break is not')]),
    'vi': dict(titles=['Năm cặp đồng hồ. Đồng hồ bỏ túi chỉ 12:00, 1:00, 1:25, 1:44 và 2:00, đồng hồ tường chỉ 12:00, 1:00, 2:00, 3:00 và 4:00',
                       'Đường cong u = t bình phương từ 0 đến 2. Các bước nửa giờ ở dưới thành các bước 0,25, 0,75, 1,25 và 1,75 ở bên trái',
                       'Hai miền, mỗi miền bốn dải: bên trái theo giờ của đồng hồ bỏ túi, bên phải theo giờ của đồng hồ tường. Hai dải cùng số có diện tích bằng nhau',
                       'Hai miền có diện tích 3,393: t nhân căn của 1 + t bình phương từ 0 đến 2, và một nửa căn của u từ 1 đến 5',
                       'Đường cong 1/t từ −1 đến 1, đứt đoạn tại 0',
                       'Bản đồ: đổi đồng hồ là đổi chữ, đổi bề rộng và đổi cận. Ba thứ gặp nhau ở một trang, rồi đến đồng hồ trong công thức và đồng hồ chạy lùi hoặc hỏng'],
               watch='đồng hồ bỏ túi', wall='đồng hồ tường', t='t, đồng hồ bỏ túi', u='u, đồng hồ tường', moves='kim đi được', left='(1 + t²) · 2t', right='1 + u', root='t · √(1 + t²)', half='√u / 2', land='diện tích {}', none='tại t = 0 không chỉ giờ nào',
               shows='x = 1/t', tt='t',
               road=[('Một đồng hồ khác', 'u = g(t)'), ('Chữ', 'f(u) thành f(g(t))'), ('Bề rộng', 'nhân tốc độ g′(t)'), ('Hai cận', 'đọc trên đồng hồ mới'), ('Một trang, hai đồng hồ', 'đạo hàm hàm hợp, truyện 11.3'),
                     ('Đồng hồ trong công thức', 'tốc độ phải có sẵn'), ('Chạy lùi thì được', 'hỏng giữa chừng thì không')]),
}
HALVES = (0, .5, 1, 1.5, 2)
SHADES = (.16, .3, .16, .3)


def face(s, x, y, hours, colour):
    """A clock that shows the given number of hours after twelve."""
    s.add(f'<circle cx="{x}" cy="{y}" r="50" fill="#fff" stroke="{colour}" stroke-width="4"/>')
    for k in range(12):
        a = pi * k / 6
        r = 38 if k % 3 == 0 else 42
        s.line(x + r * sin(a), y - r * cos(a), x + 46 * sin(a), y - 46 * cos(a), GREY, 1.6)
    for turn, length, width in ((hours / 12, 24, 5), (hours % 1, 36, 2.6)):
        a = 2 * pi * turn
        s.line(x, y, x + length * sin(a), y - length * cos(a), INK, width)
    s.dot(x, y, INK, 4)


def clocks(t, num):
    s = Sheet(700, 326)
    s.text(132, 76, t['watch'], at='end', size=15)
    s.text(132, 232, t['wall'], at='end', size=15)
    for x, a, b, c, d in ((198, 0, 0, '12:00', '12:00'), (309, 1, 1, '1:00', '1:00'), (420, sqrt(2), 2, '1:25', '2:00'), (531, sqrt(3), 3, '1:44', '3:00'), (642, 2, 4, '2:00', '4:00')):
        face(s, x, 70, a, GREY)
        s.text(x, 144, c, bold=True)
        face(s, x, 226, b, BLUE)
        s.text(x, 300, d, bold=True)
    return s


def over(t, num):
    s = Sheet(700, 384)
    g = Graph(s, 140, 316, 170, 62, (0, 2), (0, 4), ('', t['u']), num, HALVES, [h * h for h in HALVES], grid=False)
    for a, b, shade in zip(HALVES, HALVES[1:], SHADES, strict=False):
        x, y = g.at(0, b * b)
        s.rect(x, y, 2 * g.ux, (b * b - a * a) * g.uy, BLUE, opacity=shade * .7)
        s.text(g.at(2, 0)[0] + 32, g.at(0, (a * a + b * b) / 2)[1] + 5, '+' + num(b * b - a * a), at='start', bold=True)
    s.text(g.at(1, 0)[0], 364, t['t'], size=15)
    s.text(g.at(2, 0)[0] + 32, g.at(0, 4)[1] - 14, t['moves'], at='start', size=15)
    for h in HALVES[1:]:
        s.line(*g.at(h, 0), *g.at(h, h * h), GREY, 1.4, '4 4')
        s.line(*g.at(0, h * h), *g.at(h, h * h), GREY, 1.4, '4 4')
        g.dot(h, h * h, INK, 4.5)
    g.curve(lambda x: x * x, 0, 2, BLUE)
    return s


def strips(t, num):
    s = Sheet(700, 392)
    left = Graph(s, 62, 330, 130, 14, (0, 2), (0, 20), ('', t['left']), num, HALVES, (0, 10, 20))
    right = Graph(s, 400, 330, 65, 28, (0, 4), (0, 5), ('', t['right']), num, range(5), (0, 1, 5))
    s.text(left.at(1, 0)[0], 376, t['t'], size=15)
    s.text(right.at(2, 0)[0], 376, t['u'], size=15)
    for k, (a, b, shade) in enumerate(zip(HALVES, HALVES[1:], SHADES, strict=False), 1):
        left.land(lambda x: (1 + x * x) * 2 * x, a, b, BLUE, shade)
        right.land(lambda x: 1 + x, a * a, b * b, BLUE, shade)
        if b < 2:
            s.line(*left.at(b, 0), *left.at(b, (1 + b * b) * 2 * b), BLUE, 1.4)
            s.line(*right.at(b * b, 0), *right.at(b * b, 1 + b * b), BLUE, 1.4)
        x, y = {1: (.43, .14), 2: (.8, .5), 3: (1.27, 2), 4: (1.77, 5)}[k]
        s.text(*left.at(x, y), k, bold=True, size=12 if k == 1 else 16)
        s.text(*right.at((a * a + b * b) / 2, .35), k, bold=True, size=15)
    left.curve(lambda x: (1 + x * x) * 2 * x, 0, 2, BLUE)
    right.curve(lambda x: 1 + x, 0, 4, BLUE)
    return s


def inside(t, num):
    s = Sheet(700, 300)
    left = Graph(s, 58, 250, 100, 42, (0, 2), (0, 4.5), ('t', t['root']), num, (0, 1, 2), (0, 2, 4))
    right = Graph(s, 350, 250, 60, 70, (0, 5), (0, 1.2), ('u', t['half']), num, range(6), (0, .5, 1))
    left.land(lambda x: x * sqrt(1 + x * x), 0, 2, BLUE, .24)
    left.curve(lambda x: x * sqrt(1 + x * x), 0, 2, BLUE)
    right.land(lambda x: sqrt(x) / 2, 1, 5, BLUE, .24)
    right.curve(lambda x: sqrt(x) / 2, 0, 5, GREY, 2)
    right.curve(lambda x: sqrt(x) / 2, 1, 5, BLUE)
    words = t['land'].format(num(3.393, 3))
    s.text(left.at(.2, 0)[0], left.at(0, 2.6)[1], words, at='start', bold=True, size=15)
    s.text(right.at(3.1, 0)[0], right.at(0, .34)[1], words, bold=True, size=15)
    return s


def broken(t, num):
    s = Sheet(700, 372)
    g = Graph(s, 350, 186, 240, 24, (-1, 1), (-6, 6), ('', ''), num, (-1, -.5, .5, 1), (), grid=False)
    s.text(g.at(1, 0)[0] + 24, 176, t['tt'], at='end', size=15)
    for y in (-5, -1, 1, 5):
        s.line(*g.at(-1, y), *g.at(1, y), PALE, 1)
        s.text(g.at(-1, 0)[0] - 12, g.at(0, y)[1] + 5, num(y), SOFT, at='end', size=14)
    s.line(*g.at(0, -6.6), *g.at(0, 6.6), GREY, 1.4, '5 5')
    g.curve(lambda x: 1 / x, -1, -1 / 6.6, BLUE)
    g.curve(lambda x: 1 / x, 1 / 6.6, 1, BLUE)
    g.dot(-1, -1, BLUE)
    g.dot(1, 1, BLUE)
    s.text(g.at(.42, 0)[0], g.at(0, 3.4)[1], t['shows'], at='start', bold=True)
    s.rect(350 - 112, 186 - 40, 224, 26, SAND, INK, width=1.2, r=6)
    s.text(350, 186 - 21, t['none'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 424)
    boxes = [(350, 14, *t['road'][0]), (118, 122, *t['road'][1]), (350, 122, *t['road'][2]), (582, 122, *t['road'][3]), (350, 230, *t['road'][4]), (200, 342, *t['road'][5]), (500, 342, *t['road'][6])]
    forked(s, boxes, [(0, 1), (0, 2), (0, 3), (1, 4), (2, 4), (3, 4), (4, 5), (4, 6)], w=218)
    return s


PICTURES = [clocks, over, strips, inside, broken, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
