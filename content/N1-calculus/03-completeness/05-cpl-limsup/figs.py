"""The pictures of N1 3.5: the cellar, the two stairs, the splash, two shelves, the places of the parts, two bands, the road."""
import os
import sys
from fractions import Fraction as F
from itertools import accumulate

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import high, low, mark

STONE, WATER, GREEN = '#d9d2c3', '#a9cfe0', '#4d7c5a'
KOLUMM = ('edmund', dict(h=154, coat='#33473f', hair='#2f2a28', legs='#33302e'))
SWING = [None] + [float(v) for v in accumulate(F((-1) ** (n + 1), n) for n in range(1, 400))]
TEXT = {
    'en': dict(titles=['The cellar with a shelf, a bucket and six marks', 'Twenty marks between a falling and a rising stair', 'The same marks with a splash of three metres at bell 6',
                       'Forty marks and two shelves, at 1.1 and at 0.9 metres', 'Marks on a wall with four places to which subsequences go',
                       'The two stairs of lock eight and of lock eleven', 'The steps of the tale'],
               zero='the painted line', bell='bell {}', shelf='how low?', cord='how short?', bells='bells', height='height (m)', top='highest still to come', floor='lowest still to come',
               splash='Oliver', jump='changed up to bell 6', same='from bell 7 on as before', dry='shelf at 1.1 m', damp='shelf at 0.9 m', four='wet 4 times, then dry', ever='wet again and again',
               sup='limit superior', inf='limit inferior', part='a subsequence', eight='lock eight', eleven='lock eleven',
               road=[('A wet cheese', 'no limit, two wishes'), ('Highest to come', 'it can only fall'), ('Lock one helps', 'so it has a limit'),
                     ('The splash', 'a record is no habit'), ('A hair higher', 'wet, then never again'), ('Two equal numbers', 'then it converges')]),
    'vi': dict(titles=['Căn hầm với cái kệ, cái xô và sáu vạch phấn', 'Hai mươi vạch nằm giữa một đường đi xuống và một đường đi lên', 'Vẫn các vạch ấy, thêm cú nhảy làm nước bắn lên ba mét ở hồi 6',
                       'Bốn mươi vạch và hai cái kệ, ở 1,1 và 0,9 mét', 'Các vạch trên tường với bốn chỗ mà các dãy con tiến đến',
                       'Hai đường bậc thang của âu thứ tám và âu thứ mười một', 'Các bước của câu chuyện'],
               zero='vạch sơn', bell='hồi {}', shelf='thấp đến đâu?', cord='ngắn đến đâu?', bells='hồi chuông', height='độ cao (m)', top='cao nhất từ hồi này trở đi', floor='thấp nhất từ hồi này trở đi',
               splash='Oliver', jump='thay đổi cho đến hồi 6', same='từ hồi 7 trở đi như cũ', dry='kệ ở 1,1 m', damp='kệ ở 0,9 m', four='ướt 4 lần rồi khô hẳn', ever='ướt hết lần này đến lần khác',
               sup='giới hạn trên', inf='giới hạn dưới', part='một dãy con', eight='âu thứ tám', eleven='âu thứ mười một',
               road=[('Pho mát ướt', 'hai điều cần biết'), ('Cao nhất từ đây', 'chỉ có thể giảm'), ('Âu thứ nhất giúp', 'nên có giới hạn'),
                     ('Cú nhảy', 'kỷ lục khác thói quen'), ('Nhích lên một chút', 'ướt vài lần rồi thôi'), ('Hai số bằng nhau', 'khi đó dãy hội tụ')]),
}


def frame(s, t, num, y, x0, x1, base, top, heights):
    s.arrow(x0, base, x1, base, GREY, 1.5, head=8)
    s.line(x0, base, x0, top, GREY)
    for h in heights:
        s.line(x0 - 4, y(h), x0 + 4, y(h), GREY)
        s.text(x0 - 9, y(h) + 5, num(h), GREY, at='end', size=15)


def stair(s, x, y, value, last, colour, first=1, width=2.5):
    points = []
    for n in range(first, last + 1):
        points += [(x(n - .5), y(value(n))), (x(n + .5), y(value(n)))]
    s.curve(points, colour, width)


def cellar(s, lang, t, num):
    y = lambda v: 215 - 44 * float(v)
    s.rect(24, 20, 420, 324, STONE)
    s.rect(24, y(-1.2), 420, 344 - y(-1.2), WATER)
    s.line(24, y(0), 444, y(0), ORANGE, 2.5)
    s.text(434, y(0) - 8, t['zero'], '#a85000', at='end', size=16)
    for h in (-2, -1, 1, 2):
        s.line(24, y(h), 34, y(h), INK, 1.5)
        s.text(40, y(h) + 5, num(h), at='start', size=15)
    for n in range(1, 7):
        x = 84 + 52 * (n - 1)
        s.line(x, y(mark(n)), x + 34, y(mark(n)), '#fff', 7)
        s.line(x, y(mark(n)), x + 34, y(mark(n)), BLUE, 3.5)
        s.text(x + 17, y(mark(n)) + (22 if n % 2 else -12), t['bell'].format(n), size=15)
    # the platform, the shelf and the bucket
    s.rect(444, y(-1.2), 236, 344 - y(-1.2), WATER)
    s.rect(560, 136, 120, 10, '#8d867a')
    s.rect(666, 146, 14, 198, '#8d867a')
    s.add(kit.person(KOLUMM, 636, 136, .8, -1, 25))
    s.rect(444, y(1.25), 86, 7, kit.WOOD)
    s.add(f'<path d="M466 {y(1.25):.1f} V{y(1.25) - 18:.1f} L504 {y(1.25) - 26:.1f} V{y(1.25):.1f}Z" fill="#f0c548" stroke="#222" stroke-width="1.5"/>')
    s.arrow(520, y(1.25) + 12, 520, y(1.25) + 40, INK, 2)
    s.text(454, 112, t['shelf'], bold=True, at='start', size=17)
    s.line(590, 146, 590, 252, INK, 2)
    s.add('<path d="M574 252 H606 L601 280 H579Z" fill="#9aa5ad" stroke="#222" stroke-width="1.6"/>')
    s.text(582, 236, t['cord'], bold=True, at='end', size=17)
    s.rect(560, y(-1.2), 104, 344 - y(-1.2), WATER, opacity=.6)


def bands(s, lang, t, num):
    x, y = (lambda n: 60 + 26 * n), (lambda v: 176 - 66 * float(v))
    frame(s, t, num, y, 60, 604, y(0), 34, (-2, -1, 0, 1))
    s.line(60, y(0), 60, y(-2.1), GREY)
    s.text(694, y(0) + 5, t['bells'], at='end', size=14)
    s.text(18, 22, t['height'], GREY, at='start', size=15)
    s.curve([(x(n), y(mark(n))) for n in range(1, 21)], '#c4c4c4', 1.2)
    stair(s, x, y, high, 20, ORANGE)
    stair(s, x, y, low, 20, GREEN)
    for n in range(1, 21):
        s.dot(x(n), y(mark(n)), BLUE, 4.5)
    for n in (5, 10, 15, 20):
        s.text(x(n) + 9, y(0) + 20, n, GREY, size=15)
    s.text(x(5), y(1.5) - 6, 'S', '#a85000', bold=True, size=18)
    s.text(x(6), y(1.5) - 6, t['top'], '#a85000', at='start', size=17)
    s.text(x(5), y(-1.65), 'I', GREEN, bold=True, size=18)
    s.text(x(6), y(-1.65), t['floor'], GREEN, at='start', size=17)


def splash(s, lang, t, num):
    x, y = (lambda n: 60 + 38 * n), (lambda v: 200 - 56 * float(v))
    row = lambda n: 3 if n == 6 else mark(n)
    frame(s, t, num, y, 60, 604, y(0), 24, (-2, -1, 0, 1, 2, 3))
    s.line(60, y(0), 60, y(-2.1), GREY)
    s.text(694, y(0) + 5, t['bells'], at='end', size=14)
    stair(s, x, y, high, 14, '#e9b58c', width=2)
    stair(s, x, y, lambda n: 3 if n < 7 else high(n), 14, ORANGE, width=3.5)
    for n in range(1, 15):
        s.dot(x(n), y(row(n)), ORANGE if n == 6 else BLUE, 7 if n == 6 else 4.5)
        if n in (1, 6, 7, 14):
            s.text(x(n) + (11 if n % 2 == 0 else 0), y(0) + (-8 if n % 2 else 20), n, GREY, size=15)
    s.line(x(6), y(0), x(6), y(3) + 10, WATER, 6)
    s.dot(x(6), y(3), ORANGE, 7)
    s.text(x(6) + 26, y(3) + 6, t['splash'], bold=True, at='start', size=17)
    s.text(x(3), y(3) - 10, t['jump'], '#a85000', size=16)
    s.text(x(7) - 10, y(1.5), t['same'], '#a85000', at='start', size=16)


def shelves(s, lang, t, num):
    for j, (h, name, note) in enumerate(((1.1, 'dry', 'four'), (.9, 'damp', 'ever'))):
        x, y = (lambda n: 46 + 344 * j + 7 * n), (lambda v: 262 - 330 * (float(v) - .85))
        s.line(x(0), 262, x(41), 262, GREY, 1.5)
        for n in range(2, 41, 2):
            over = mark(n) > F(h).limit_denominator(100)
            s.line(x(n), 262, x(n), y(mark(n)), ORANGE if over else BLUE, 5)
        s.line(x(0), y(h), x(41), y(h), kit.WOOD, 5)
        s.line(x(0), y(1), x(41), y(1), INK, 1.5, '5 5')
        s.text(x(22), 28, t[name], bold=True, size=18)
        s.text(x(22), 304, t[note], size=17)
        for n in (2, 20, 40):
            s.text(x(n), 281, n, GREY, size=15)
        for v in (1, 1.25, 1.5):
            s.line(x(0) - 4, y(v), x(0) + 4, y(v), GREY)
            s.text(x(0) - 8, y(v) + 5, num(v, 2 if v == 1.25 else None), GREY, at='end', size=14)
        s.line(x(0), 40, x(0), 262, GREY, 1.5)
        s.text(x(41) + 4, y(1) + 5, 'L', bold=True, at='start', size=17)


def places(s, lang, t, num):
    y = lambda v: 160 - 108 * v
    goals = (1, .45, -.2, -1)
    s.rect(60, 22, 420, 276, STONE)
    for k, g in enumerate(goals):
        ends = k in (0, 3)
        s.line(60, y(g), 480, y(g), ORANGE if ends else GREY, 3 if ends else 1.5, None if ends else '5 5')
        for i in range(16):
            n = 1 + 4 * i + (k * 3) % 4
            v = g + (-1) ** (i + k) * .3 / (1 + n / 6)
            s.dot(66 + 6.3 * n, y(v), BLUE, 4)
    s.arrow(60, 312, 480, 312, GREY, 1.5, head=8)
    s.text(488, 317, t['bells'], at='start', size=16)
    s.text(490, y(1) + 6, t['sup'], '#a85000', bold=True, at='start', size=17)
    s.text(490, y(-1) + 6, t['inf'], '#a85000', bold=True, at='start', size=17)
    for g in (.45, -.2):
        s.text(490, y(g) + 6, t['part'], at='start', size=16)
    for v in (-1, 0, 1):
        s.line(54, y(v), 60, y(v), GREY)
        s.text(48, y(v) + 5, num(v), GREY, at='end', size=15)


def two(s, lang, t, num):
    tops = lambda n: max(SWING[n:])
    floors = lambda n: min(SWING[n:])
    for j, (name, up, down, value, unit, middle) in enumerate((('eight', tops, floors, lambda n: SWING[n], 300, .75), ('eleven', high, low, mark, 56, -.25))):
        x, y = (lambda n: 44 + 344 * j + 14 * n), (lambda v: 150 - unit * (float(v) - middle))
        band = [(x(n + d), y(up(n))) for n in range(1, 20) for d in (-.5, .5)] + [(x(n + d), y(down(n))) for n in range(19, 0, -1) for d in (.5, -.5)]
        s.add('<polygon points="' + ' '.join(f'{a:.1f},{b:.1f}' for a, b in band) + f'" fill="{WATER}" opacity=".55"/>')
        stair(s, x, y, up, 19, ORANGE)
        stair(s, x, y, down, 19, GREEN)
        for n in range(1, 20):
            s.dot(x(n), y(value(n)), BLUE, 3.8)
        s.text(x(10), 30, t[name], bold=True, size=18)
        s.line(x(0), 262, x(20), 262, GREY, 1.5)
        for n in (1, 10, 19):
            s.text(x(n), 281, n, GREY, size=15)
        for v in ((.5, .75, 1) if j == 0 else (-2, -1, 0, 1)):
            s.line(x(0) - 4, y(v), x(0) + 4, y(v), GREY)
            s.text(x(0) - 8, y(v) + 5, num(v, 2 if v == .75 else None), GREY, at='end', size=15)
        s.line(x(0), 50, x(0), 262, GREY, 1.5)


def draw(lang, t, num):
    for i, (picture, h) in enumerate(((cellar, 352), (bands, 325), (splash, 330), (shelves, 318), (places, 328), (two, 292), (lambda s, *_: s.road(t['road']), 215))):
        s = Sheet(700, h)
        picture(s, lang, t, num)
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
