import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 4, 'figs'))
from fractions import Fraction as F

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import ROOT, halving

GRASS, DARK, EARTH = '#a9c98a', '#6c8a4a', '#c9a678'

TEXT = {
    'en': dict(
        beds='two beds, area 1 each', garden='one garden, area s²', goat='for the goat', left='What is left over, in the same scale. The last two are only dots.', grows='grows by h', shrinks='shrinks by h', twice='counted twice',
        curve='t²', short='square below 2', height='height 2', cube='the cube', slabs='3 slabs', rods='3 rods', dice='1 dice',
        number='the number', root='its square root', step='step', side='the side of the garden',
        steps=[('Leftover turf', 'fractions never fit'), ('Too short', 'then a wider one fits'), ('Too long', 'then an earlier one does'),
               ('s² = 2', 'the third possibility'), ('Any root', 'squares, cubes, pianos'), ('Halving', 'digits, step by step')],
        titles=['Two square beds of turf, one square garden, a goat, and the turf left over for four fences',
                'A square with side c, two strips of width h and a small square in the corner',
                'A square with side c from which two strips of width h are cut that overlap in a corner',
                'The curve of the squares, the line at the height 2 and the numbers whose square is below 2',
                'A cube, three slabs, three rods and a small dice',
                'Two number lines with arrows from 4, 2, 1, 1/4 and 0.01 to their square roots',
                'Eight rows, each with a thick piece half as long as the one above, around the square root of 2',
                'The steps of the tale in six boxes']),
    'vi': dict(
        beds='hai vạt, mỗi vạt 1', garden='một khu vườn, diện tích s²', goat='phần của dê', left='Phần thừa, vẽ cùng tỉ lệ. Hai phần cuối chỉ còn là chấm.', grows='nới thêm h', shrinks='rút đi h', twice='tính hai lần',
        curve='t²', short='bình phương bé hơn 2', height='độ cao 2', cube='khối ban đầu', slabs='3 tấm', rods='3 thanh', dice='1 viên nhỏ',
        number='số', root='căn bậc hai', step='bước', side='cạnh khu vườn',
        steps=[('Cỏ thừa', 'phân số không bao giờ khít'), ('Ngắn quá', 'thì còn nới được'), ('Dài quá', 'thì còn lùi được'),
               ('s² = 2', 'khả năng thứ ba'), ('Căn bất kỳ', 'vườn, hộp trà, đàn piano'), ('Chia đôi', 'tìm từng chữ số')],
        titles=['Hai vạt cỏ vuông, một khu vườn vuông, một con dê, và phần cỏ thừa với bốn hàng rào',
                'Hình vuông cạnh c, hai dải rộng h và một hình vuông nhỏ ở góc',
                'Hình vuông cạnh c bị cắt đi hai dải rộng h chồng lên nhau ở góc',
                'Đường cong của các bình phương, đường ngang ở độ cao 2 và các số có bình phương bé hơn 2',
                'Một hình lập phương, ba tấm, ba thanh và một viên nhỏ',
                'Hai trục số với các mũi tên từ 4, 2, 1, 1/4 và 0,01 tới căn bậc hai của chúng',
                'Tám hàng, mỗi hàng có một khúc đậm dài bằng nửa khúc ở hàng trên, quanh căn bậc hai của 2',
                'Sáu ô ghi lại các bước của câu chuyện']),
}


def goat(s, x, y, k=1.0):
    s.add(f'<g transform="translate({x} {y}) scale({k})" stroke-linecap="round" stroke-linejoin="round">'
          f'<path d="M-24 -20V0M-14 -20V0M14 -20V0M23 -20V0" stroke="{INK}" stroke-width="5"/>'
          f'<path d="M-32 -46Q-30 -52 -20 -50H18Q30 -52 32 -38Q32 -20 18 -20H-20Q-32 -22 -32 -46Z" fill="#efe9dc" stroke="{INK}" stroke-width="2"/>'
          f'<path d="M-31 -44L-40 -54" stroke="{INK}" stroke-width="4"/>'
          f'<path d="M22 -44L34 -70L56 -58Q60 -52 54 -50L42 -48L34 -34Z" fill="#efe9dc" stroke="{INK}" stroke-width="2"/>'
          f'<path d="M35 -69Q30 -84 18 -84M40 -68Q38 -84 28 -90" fill="none" stroke="#8a7a55" stroke-width="4"/>'
          f'<path d="M34 -66L24 -62" stroke="{INK}" stroke-width="4"/><path d="M50 -50Q50 -42 46 -38" stroke="{INK}" stroke-width="2.5" fill="none"/>'
          f'<circle cx="45" cy="-59" r="2" fill="{INK}"/></g>')


def garden(t, num):
    s = Sheet(700, 322)
    k = 92
    for i in range(2):
        s.rect(20 + i * (k + 14), 60, k, k, GRASS, DARK, 2)
        s.text(20 + i * (k + 14) + k / 2, 112, '1', size=22, bold=True)
    s.text(20 + k + 7, 182, t['beds'])
    s.arrow(238, 106, 282, 106, INK, 3)
    side = 1.414 * k
    s.rect(304, 40, side, side, GRASS, INK, 4)
    s.text(304 + side / 2, 112, 's²', size=24, bold=True)
    s.text(304 + side / 2, 198, t['garden'])
    goat(s, 570, 166, 1.35)
    s.text(570, 198, t['goat'], '#a8492e', bold=True)
    s.line(20, 218, 680, 218, PALE, 2)
    s.text(20, 246, t['left'], at='start')
    for i, (q, area) in enumerate(((1.4, .04), (1.41, .0119), (1.414, .000604), (1.4142, .00003836))):
        x = 100 + i * 166
        a = max(1.6, area ** .5 * k)
        s.rect(x - a / 2 - 36, 286 - a / 2, a, a, GRASS, DARK, 1.2)
        s.text(x - 14, 292, num(q, len(str(q)) - 2), at='start', bold=True, size=18)
    return s


def wider(t, num):
    s = Sheet(700, 292)
    x, y, a, h = 200, 30, 200, 44
    s.rect(x, y + h, a, a, GRASS, INK, 2)
    s.rect(x, y, a, h, ORANGE, INK, 1.5, opacity=.45)
    s.rect(x + a, y + h, h, a, ORANGE, INK, 1.5, opacity=.45)
    s.rect(x + a, y, h, h, BLUE, INK, 1.5, opacity=.6)
    s.text(x + a / 2, y + h + a / 2 + 8, 'c²', size=26, bold=True)
    s.text(x + a / 2, y + h / 2 + 6, 'c · h', size=18, bold=True)
    s.text(x + a + h / 2, y + h + a / 2 + 6, 'ch', size=17, bold=True)
    s.text(x + a + h + 44, y + h / 2 + 6, 'h · h', '#1f4f7a', size=18, bold=True)
    s.text(x - 18, y + h + a / 2 + 6, 'c', at='end', size=18, bold=True)
    s.text(x - 18, y + h / 2 + 6, 'h', at='end', size=18, bold=True)
    s.text(x + a + h + 30, y + h + a / 2 + 6, t['grows'], '#a8492e', at='start', bold=True)
    s.arrow(x + a + h + 2, y + h + a / 2, x + a + h + 24, y + h + a / 2, ORANGE, 3)
    return s


def shorter(t, num):
    s = Sheet(700, 306)
    x, y, a, h = 200, 40, 220, 48
    s.rect(x, y + h, a - h, a - h, GRASS, INK, 2)
    s.rect(x, y, a - h, h, EARTH, INK, 1.5, opacity=.6)
    s.rect(x + a - h, y + h, h, a - h, EARTH, INK, 1.5, opacity=.6)
    s.rect(x + a - h, y, h, h, ORANGE, INK, 1.5, opacity=.75)
    s.text(x + (a - h) / 2, y + h + (a - h) / 2 + 8, '(c − h)²', size=22, bold=True)
    s.rect(x, y, a, h, 'none', DARK, 4)
    s.rect(x + a - h, y, h, a, 'none', BLUE, 4)
    s.text(x + a / 2 - 20, y + h / 2 + 6, 'c · h', '#48662a', size=18, bold=True)
    s.text(x + a - h / 2, y + a / 2 + 26, 'c · h', '#1f4f7a', size=16, bold=True)
    s.text(x - 14, y + h / 2 + 6, 'h', at='end', size=18, bold=True)
    s.arrow(x + a + 80, y + h / 2, x + a - 12, y + h / 2, INK, 2)
    s.text(x + a + 88, y + h / 2 + 5, t['twice'], '#a8492e', at='start', bold=True)
    s.size(x, y + a + 6, x + a, y + a + 6, 'c')
    s.arrow(x + a + 34, y + a * .62, x + a + 6, y + a * .62, ORANGE, 3)
    s.text(x + a + 42, y + a * .62 + 5, t['shrinks'], '#a8492e', at='start', bold=True)
    return s


def parabola(t, num):
    s = Sheet(700, 386)
    x0, y0, u, v = 110, 326, 260, 96

    def at(a, b):
        return x0 + a * u, y0 - b * v

    s.arrow(x0 - 20, y0, 640, y0, INK, 2)
    s.arrow(x0, y0 + 10, x0, 20, INK, 2)
    s.curve([at(i / 50, (i / 50) ** 2) for i in range(88)], BLUE, 3.5)
    s.line(x0, y0 - 2 * v, 640, y0 - 2 * v, ORANGE, 2.5, '7 5')
    s.text(632, y0 - 2 * v - 10, t['height'], '#a8492e', at='end', bold=True)
    s.line(*at(0, 0), *at(ROOT, 0), DARK, 8)
    s.line(*at(ROOT, 0), *at(ROOT, 2), INK, 2, '5 4')
    s.dot(*at(ROOT, 2), INK, 6)
    s.text(at(ROOT, 0)[0], y0 + 26, 's = √2', bold=True, size=18)
    s.text(at(.62, 0)[0], y0 + 48, t['short'], '#48662a', bold=True)
    s.text(at(1.74, 3.02)[0] + 14, at(1.74, 3.02)[1] + 6, t['curve'], '#1f4f7a', at='start', bold=True, size=20)
    for k in (0, 1):
        s.text(at(k, 0)[0], y0 + 26, k)
    for k in (1, 2, 3):
        s.text(x0 - 12, at(0, k)[1] + 5, k, at='end')
        s.line(x0 - 5, at(0, k)[1], x0 + 5, at(0, k)[1], INK, 2)
    return s


def mix(c, white):
    """The colour c with some white in it."""
    return '#' + ''.join(f'{round(int(c[i:i + 2], 16) * (1 - white) + 255 * white):02x}' for i in (1, 3, 5))


def block(s, x, y, w, d, h, c):
    """A box: w to the right, h up, d to the back; (x, y) is the front corner at the bottom left."""
    e = d * .45
    s.poly([(x, y - h), (x + e, y - h - e), (x + w + e, y - h - e), (x + w, y - h)], mix(c, .6), INK, 1.5)
    s.poly([(x + w, y), (x + w + e, y - e), (x + w + e, y - h - e), (x + w, y - h)], mix(c, 0), INK, 1.5)
    s.rect(x, y - h, w, h, mix(c, .3), INK, 1.5)


def cube(t, num):
    s = Sheet(700, 230)
    y, a, h = 172, 84, 16
    block(s, 26, y, a, a, a, GRASS)
    s.text(88, y + 34, t['cube'], bold=True)
    s.text(196, y - 46, '+', size=26, bold=True)
    for i in range(3):
        block(s, 222 + i * 44, y, h, a, a, ORANGE)
    s.text(294, y + 34, t['slabs'], bold=True)
    s.text(392, y - 46, '+', size=26, bold=True)
    for i in range(3):
        block(s, 420, y - i * 38, a, h, h, BLUE)
    s.text(466, y + 34, t['rods'], bold=True)
    s.text(548, y - 46, '+', size=26, bold=True)
    block(s, 600, y - 36, h, h, h, '#7a5aa0')
    s.text(612, y + 34, t['dice'], bold=True)
    return s


def to_one(t, num):
    s = Sheet(700, 250)

    def at(v):
        return 130 + v * 134
    top, low = 70, 186
    s.line(at(0), top, at(4.1), top, INK, 2.5)
    s.line(at(0), low, at(4.1), low, INK, 2.5)
    s.text(118, top + 5, t['number'], at='end', bold=True)
    s.text(118, low + 5, t['root'], at='end', bold=True)
    for v, w, r in ((4, '4', '2'), (2, '2', '1.414'), (1, '1', '1'), (.25, '1/4', '1/2'), (.01, '0.01', '0.1')):
        q = v ** .5
        s.arrow(at(v), top + 8, at(q), low - 8, BLUE if v > 1 else (GREY if v == 1 else ORANGE), 2.5)
        s.dot(at(v), top, INK, 5)
        s.dot(at(q), low, INK, 5)
        s.text(at(v), top - 16, num(v) if '.' in w else w, bold=True)
        s.text(at(q), low + 28, num(float(r)) if '.' in r else r, bold=True)
    return s


def bisect(t, num):
    s = Sheet(700, 330)

    def at(v):
        return 110 + (float(v) - 1) * 520
    s.line(at(ROOT), 34, at(ROOT), 298, ORANGE, 1.5)
    s.text(at(ROOT), 24, t['side'], '#a8492e', bold=True)
    s.text(60, 24, t['step'], bold=True)
    for k, (a, b) in enumerate(halving(2, F(1), F(2), 7)):
        y = 52 + k * 32
        s.line(at(1), y, at(2), y, PALE, 3)
        s.rect(at(a), y - 7, at(b) - at(a), 14, BLUE)
        s.text(60, y + 5, k)
        s.text(690, y + 5, '1' if k == 0 else f'1/{2 ** k}', at='end', size=15)
    for v in (1, 1.25, 1.5, 1.75, 2):
        s.line(at(v), 288, at(v), 298, INK, 2)
        s.text(at(v), 318, num(v), size=15)
    s.line(at(1), 293, at(2), 293, INK, 2)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['steps'], w=206)
    return s


PICTURES = [garden, wider, shorter, parabola, cube, to_one, bisect, road]


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
