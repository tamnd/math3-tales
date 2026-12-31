import os
import sys
from math import sqrt

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 4, 'figs'))
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Plane, Sheet, both
from sums import first, second

JUDGE = ('clara', dict(coat='#3c3f52', hair='#8d8a86'))
WOOD, WALL = '#9a7448', '#eef0ea'

TEXT = {
    'en': dict(
        wanted='WANTED', reward='1 pot of honey', dots='the three dots', suspects=['x', 'x³ − 3x', 'another one'], odd='x³ − 3x', top='local maximum 2', bottom='local minimum −2', bend='inflection point', tangent='tangent',
        concave='concave', convex='convex', changes='x³: changes its bend', stays='x⁴: does not', g='x/(1 + x²)', hole='hole', wrong='wrong', most='½ at 1', least='−½ at −1', mark='inflection at √3', asym='asymptote: the axis', piece=['first piece', 'second piece'],
        steps=[('1. Where?', 'domain, odd or even'), ('2. Zeros', 'and the sign of f'), ('3. Up or down', "the sign of f'"), ('4. Which bend', "the sign of f''"),
               ('5. The ends', 'and the holes'), ('6. Draw', 'dots first, then the line')],
        titles=['A poster on a door asks for x cubed minus 3x, Oliver shows the judge a sheet with a straight line and holds a spoon',
                'Three curves through the same three dots: a straight line and two waves on opposite sides of it',
                'The curve of x cubed minus 3x with its maximum, its minimum, its zeros and the tangent at 0 that it crosses',
                'x cubed crosses its tangent at 0, x to the fourth stays above its tangent',
                'The curve of x over 1 plus x squared inside a strip, highest at 1, lowest at minus 1, close to the axis far out',
                'The two pieces of 1 over x and a dashed joint through the hole at 0, marked as wrong',
                'The six questions in six boxes']),
    'vi': dict(
        wanted='TRUY NÃ', reward='1 hũ mật ong', dots='ba điểm chấm', suspects=['x', 'x³ − 3x', 'một đường khác'], odd='x³ − 3x', top='cực đại địa phương 2', bottom='cực tiểu địa phương −2', bend='điểm uốn', tangent='tiếp tuyến',
        concave='lõm', convex='lồi', changes='x³: đổi chiều cong', stays='x⁴: không đổi', g='x/(1 + x²)', hole='lỗ hổng', wrong='sai', most='½ tại 1', least='−½ tại −1', mark='điểm uốn tại √3', asym='đường tiệm cận: trục ngang', piece=['mảnh thứ nhất', 'mảnh thứ hai'],
        steps=[('1. Ở đâu?', 'tập xác định, chẵn hay lẻ'), ('2. Nghiệm', 'và dấu của f'), ('3. Lên hay xuống', "dấu của f'"), ('4. Cong phía nào', "dấu của f''"),
               ('5. Hai đầu', 'và các lỗ hổng'), ('6. Vẽ', 'chấm điểm trước, nối sau')],
        titles=['Tờ giấy trên cửa truy nã x lập phương trừ 3x, Oliver cầm thìa đưa cho bà thẩm phán xem tờ giấy vẽ một đường thẳng',
                'Ba đường qua cùng ba điểm chấm: một đường thẳng và hai đường lượn sóng ở hai phía của nó',
                'Đường cong x lập phương trừ 3x với cực đại, cực tiểu, các nghiệm và tiếp tuyến tại 0 bị nó cắt ngang',
                'x lập phương cắt ngang tiếp tuyến tại 0, x mũ bốn nằm trên tiếp tuyến',
                'Đường cong x chia 1 cộng x bình phương trong một dải, cao nhất tại 1, thấp nhất tại âm 1, ra xa thì sát trục',
                'Hai mảnh của 1 chia x và nét nối đứt đoạn qua lỗ hổng tại 0, có ghi là sai',
                'Sáu câu hỏi trong sáu ô']),
}


def axes(s, p, xs, ys, a, b, c, d, num):
    """Axes through 0 from a to b and from c to d, with numbers at xs and ys."""
    x0, y0 = p(0, 0)
    s.arrow(p(a, 0)[0], y0, p(b, 0)[0], y0, GREY, 1.5, head=8)
    s.arrow(x0, p(0, c)[1], x0, p(0, d)[1], GREY, 1.5, head=8)
    s.text(p(b, 0)[0] + 8, y0 + 5, 'x', at='start', size=15, italic=True)
    for x in xs:
        s.line(p(x, 0)[0], y0 - 4, p(x, 0)[0], y0 + 4, GREY, 1.5)
        s.text(p(x, 0)[0], y0 + 21, num(x), GREY, size=14)
    for y in ys:
        s.line(x0 - 4, p(0, y)[1], x0 + 4, p(0, y)[1], GREY, 1.5)
        s.text(x0 - 9, p(0, y)[1] + 5, num(y), GREY, at='end', size=14)


def plot(s, p, f, a, b, colour, width=3.8, n=120):
    s.curve([p(a + (b - a) * k / n, f(a + (b - a) * k / n)) for k in range(n + 1)], colour, width)


def door(t, num):
    s = Sheet(700, 340)
    s.rect(0, 0, 700, 300, WALL)
    s.rect(0, 300, 700, 40, SAND)
    s.rect(60, 24, 200, 276, WOOD, INK, 2)
    s.dot(244, 180, '#d9c27a', 7)
    s.rect(84, 58, 146, 176, '#fff', INK, 1.5)
    s.text(157, 92, t['wanted'], bold=True, size=24)
    s.text(157, 148, 'x³ − 3x', BLUE, bold=True, size=25)
    s.line(98, 174, 216, 174, GREY, 1.2)
    s.text(157, 206, t['reward'], size=16)
    s.add(kit.person('oliver', 360, 320, 1.15, look=1, arm=35))
    s.line(332, 250, 318, 222, GREY, 4)
    s.add('<ellipse cx="314" cy="213" rx="7" ry="11" fill="#9aa0a6" transform="rotate(-26 314 213)"/>')
    s.rect(424, 126, 116, 112, '#fff', INK, 1.5)
    s.line(434, 226, 530, 138, ORANGE, 3)
    for k in (-1, 0, 1):
        s.dot(482 + 34 * k, 182 - 31.2 * k, INK, 5)
    s.add(kit.person(JUDGE, 620, 322, 1.4, look=-1, arm=25))
    s.add(kit.cat(288, 322, .7))
    return s


def suspects(t, num):
    s = Sheet(700, 360)
    p = Plane(300, 180, 92, 40)
    axes(s, p, (-2, 2), (), -2.6, 2.7, -4, 4.1, num)
    s.line(*p(-2.45, -2.45), *p(2.45, 2.45), ORANGE, 3)
    plot(s, p, first, -2.2, 2.2, BLUE)
    s.path('M' + 'L'.join('{:.1f} {:.1f}'.format(*p(x, x - .75 * x * (x * x - 4))) for x in [k / 40 for k in range(-93, 94)]) + '" stroke-dasharray="9 6', stroke=INK, width=2.8)
    for x in (-2, 0, 2):
        s.dot(*p(x, x), INK, 8)
    s.text(p(2.45, 0)[0] + 10, p(0, 2.45)[1] + 6, 'x', ORANGE, at='start', bold=True)
    s.text(p(2.3, 0)[0] + 8, p(0, 4.0)[1], t['suspects'][1], BLUE, at='start', bold=True)
    s.text(p(1.15, 0)[0], p(0, 3.95)[1], t['suspects'][2], INK, bold=True)
    return s


def portrait(t, num):
    s = Sheet(700, 440)
    p = Plane(330, 215, 105, 48)
    axes(s, p, (-1, 1), (-2, 2), -2.5, 2.6, -4.2, 4.2, num)
    s.line(*p(-1.25, 3.75), *p(1.25, -3.75), GREY, 2.2, '8 6')
    plot(s, p, first, -2.2, 0, ORANGE, 4.2)
    plot(s, p, first, 0, 2.2, BLUE, 4.2)
    for x, y in ((-sqrt(3), 0), (sqrt(3), 0), (0, 0), (-1, 2), (1, -2)):
        s.dot(*p(x, y), INK, 6.5)
    s.text(p(-1, 0)[0] - 18, p(0, 2.35)[1], t['top'], at='end', bold=True)
    s.text(p(1, 0)[0] + 16, p(0, -2.55)[1], t['bottom'], at='start', bold=True)
    s.text(p(-sqrt(3), 0)[0] - 10, p(0, 0)[1] - 12, '−√3', at='end')
    s.text(p(sqrt(3), 0)[0] + 12, p(0, 0)[1] + 22, '√3', at='start')
    s.text(p(.16, 0)[0], p(0, .32)[1], t['bend'], at='start', bold=True)
    s.text(p(-1.25, 0)[0] + 12, p(0, 3.75)[1] + 2, t['tangent'], GREY, at='start')
    s.text(p(-1.6, 0)[0] - 6, p(0, -2.4)[1], t['concave'], ORANGE, at='start', bold=True)
    s.text(p(1.86, 0)[0], p(0, 2.4)[1], t['convex'], BLUE, at='end', bold=True)
    return s


def pair(t, num):
    s = Sheet(700, 300)
    for x0, f, a, words, c in ((180, lambda x: x ** 3, 1.35, t['changes'], ORANGE), (520, lambda x: x ** 4, 1.22, t['stays'], BLUE)):
        p = Plane(x0, 150, 92, 46)
        s.line(x0, 262, x0, 24, GREY, 1.3)
        s.line(*p(-1.6, 0), *p(1.6, 0), INK, 2, '8 6')
        plot(s, p, f, -a, a, c, 4)
        s.dot(x0, 150, INK, 7)
        s.text(p(1.6, 0)[0], 174, t['tangent'], at='end', size=15)
        s.text(x0, 288, words, c, bold=True)
    return s


def strip(t, num):
    s = Sheet(700, 310)
    p = Plane(350, 150, 52, 200)
    s.rect(30, p(0, .5)[1], 640, 200, SAND)
    axes(s, p, (-6, -4, -2, 2, 4, 6), (), -6.3, 6.3, -.62, .64, num)
    s.line(30, 50, 670, 50, GREY, 1.4, '6 5')
    s.line(30, 250, 670, 250, GREY, 1.4, '6 5')
    plot(s, p, second, -6.1, 6.1, BLUE, 4, 240)
    r = sqrt(3)
    for x in (-1, 1):
        s.dot(*p(x, second(x)), INK, 6.5)
    for x in (-r, 0, r):
        s.dot(*p(x, second(x)), ORANGE, 6.5)
    s.text(p(1, 0)[0], 38, t['most'], bold=True, at='start')
    s.text(p(-1, 0)[0], 274, t['least'], bold=True, at='end')
    s.line(p(r, 0)[0], p(0, second(r))[1] + 8, p(r, 0)[0], p(0, .165)[1], ORANGE, 1.5)
    s.text(p(r, 0)[0] - 12, p(0, .085)[1], t['mark'], ORANGE, at='start', bold=True)
    s.text(p(-6, 0)[0], p(0, .05)[1], t['asym'], at='start', size=15)
    s.text(p(-4.2, 0)[0], p(0, .22)[1], t['g'], BLUE, bold=True)
    return s


def hole(t, num):
    s = Sheet(700, 350)
    p = Plane(340, 175, 92, 46)
    axes(s, p, (-2, -1, 1, 2), (), -3, 3, -3.5, 3.5, num)
    plot(s, p, lambda x: 1 / x, .3, 2.8, BLUE, 4)
    plot(s, p, lambda x: 1 / x, -2.8, -.3, BLUE, 4)
    s.line(*p(-1, -1), *p(1, 1), ORANGE, 3, '8 6')
    for x in (-1, 1):
        s.dot(*p(x, x), INK, 6.5)
    s.dot(*p(0, 0), '#fff', 8)
    s.ring(*p(0, 0), 8, colour=ORANGE, width=2.5, dash='')
    s.text(p(0, 0)[0] - 14, p(0, .4)[1], t['hole'], ORANGE, at='end', bold=True)
    s.text(p(.62, 0)[0] + 6, p(0, .28)[1], t['wrong'], ORANGE, at='start', bold=True)
    s.text(p(-1.9, 0)[0], p(0, -1.3)[1], t['piece'][0], BLUE)
    s.text(p(1.75, 0)[0], p(0, 1.15)[1], t['piece'][1], BLUE, at='start')
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['steps'], w=206)
    return s


PICTURES = [door, suspects, portrait, pair, strip, hole, road]


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
