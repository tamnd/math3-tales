"""The four pictures of the workshop N1 12.8, drawn from the functions in sums.py."""
from math import comb, exp, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import marks, total

TEXT = {
    'en': dict(cut='one straight cut', rim='rim 6.9 cm', high='2.2 cm', wave='one wave', up='upper piece', down='lower piece', bell='a bell', zoom='steps 6 to 10, ten times taller', heads='number of heads', ways='ways out of 1024', five='252 of 1024', step='steps n', true='1.6449', sums='sums without the slide', two='the two marks',
               time='time in hours', speed='speed in km/h', q='area = distance = ?',
               titles=['A candle in paper with a slanted cut, and the unrolled paper whose edge is a wave. The wave cuts its rectangle into two equal pieces',
                       'Eleven bars for 0 to 10 heads: 1, 10, 45, 120, 210, 252 and back, with a bell above them',
                       'For the steps 1 to 10 an upright stroke between the two marks, and a dot for the sum. The strokes shrink towards 1.6449. A box shows the last five strokes ten times taller',
                       'Seven points for the speed of a train in the first hour, with no curve between them']),
    'vi': dict(cut='một nhát cắt thẳng', rim='chu vi 6,9 cm', high='2,2 cm', wave='một con sóng', up='mảnh trên', down='mảnh dưới', bell='quả chuông', zoom='bậc 6 đến 10, cao gấp mười', heads='số mặt ngửa', ways='số cách trong 1024', five='252 trong 1024', step='số bậc n', true='1,6449', sums='tổng riêng khi không có cầu trượt', two='hai mốc',
               time='thời gian, giờ', speed='vận tốc, km/h', q='diện tích = quãng đường = ?',
               titles=['Cây nến bọc giấy với nhát cắt chếch, và tờ giấy mở ra có mép là một con sóng. Con sóng cắt hình chữ nhật thành hai mảnh bằng nhau',
                       'Mười một cột cho 0 đến 10 mặt ngửa: 1, 10, 45, 120, 210, 252 rồi giảm lại, với quả chuông phía trên',
                       'Với các bậc 1 đến 10 có vạch đứng giữa hai mốc và dấu chấm cho tổng riêng. Các vạch thu nhỏ về 1,6449. Một khung vẽ năm vạch cuối cao gấp mười lần',
                       'Bảy điểm ghi vận tốc của đoàn tàu trong giờ đầu tiên, không có đường cong nào ở giữa']),
}


def axes(s, x0, y0, right, top, xs=(), ys=(), names=('', '')):
    """Two axes. xs and ys are pairs (place on the sheet, words)."""
    for x, words in xs:
        s.line(x, y0, x, y0 + 5, INK, 1.5)
        s.text(x, y0 + 21, words, size=14)
    for y, words in ys:
        s.line(x0, y, right, y, PALE, 1)
        s.text(x0 - 10, y + 5, words, at='end', size=14)
    s.arrow(x0, y0, right + 14, y0, INK, 1.5, head=8)
    s.arrow(x0, y0, x0, top - 14, INK, 1.5, head=8)
    s.text((x0 + right) / 2, y0 + 44, names[0], size=15)
    s.text(x0 - 24, top - 24, names[1], at='start', size=15)


def candle(t, num):
    s = Sheet(700, 330)
    u, cx, low = 42, 120, 280
    r = 1.1 * u
    top = lambda x: 130 - (x - cx)
    s.rect(cx - r, 60, 2 * r, low - 60, PALE, GREY, 1.2)
    s.poly([(cx - r, low), (cx - r, top(cx - r)), (cx + r, top(cx + r)), (cx + r, low)], SAND, INK, 2)
    s.line(cx, 60, cx, 44, INK, 2)
    s.line(cx - r - 22, top(cx - r - 22), cx + r + 22, top(cx + r + 22), ORANGE, 3)
    s.text(cx, 312, t['cut'], ORANGE, bold=True)
    s.arrow(205, 180, 250, 180, INK, 2)
    x0, w = 285, 2.2 * pi * u
    X = lambda i, k=0: x0 + w * (i / 60 + k)
    y = lambda i: 130 - r * sin(2 * pi * i / 60)
    pts = [(X(i), y(i)) for i in range(61)]
    s.poly([(x0, low), *pts, (x0 + w, low)], SAND, INK, 2)
    s.poly([*pts, (x0 + w, 130 + r), (x0, 130 + r)], BLUE, opacity=.35)
    s.poly([*pts, (x0 + w, 130 - r), (x0, 130 - r)], ORANGE, opacity=.2)
    s.rect(x0, 130 - r, w, 2 * r, 'none', GREY, 1.5)
    s.curve(pts, ORANGE, 3)
    s.dot(x0 + w / 2, 130, INK, 5)
    s.text(x0 + w * .75, 112, t['up'], INK, bold=True)
    s.text(x0 + w * .25, 158, t['down'], INK, bold=True)
    s.text(x0 + w / 2, 72, t['wave'], ORANGE, bold=True)
    s.size(x0, low + 14, x0 + w, low + 14)
    s.text(x0 + w / 2, low + 36, t['rim'], INK)
    s.size(x0 + w + 18, 130 - r, x0 + w + 18, 130 + r)
    s.text(x0 + w + 30, 135, t['high'], INK, 'start', size=14)
    return s


def coins(t, num):
    s = Sheet(700, 340)
    X, Y = lambda k: 110 + k * 50, lambda v: 270 - v * .78
    axes(s, 70, 270, X(10.8), Y(250), [(X(k), k) for k in range(11)], [(Y(v), v) for v in (50, 100, 150, 200, 250)], (t['heads'], t['ways']))
    for k in range(11):
        s.rect(X(k) - 19, Y(comb(10, k)), 38, 270 - Y(comb(10, k)), ORANGE if k == 5 else BLUE, INK, 1.2, opacity=.5)
    s.curve([(X(i / 10), Y(1024 * exp(-(i / 10 - 5) ** 2 / 5) / (5 * pi) ** .5)) for i in range(-5, 106)], INK, 2)
    s.text(X(3), Y(158), t['bell'], INK, 'end', bold=True)
    s.text(X(6.1), Y(229), t['five'], ORANGE, 'start', bold=True)
    return s


def caught(t, num):
    s = Sheet(700, 350)
    X, Y = lambda n: 50 + n * 54, lambda v: 285 - (v - .9) * 205
    axes(s, 70, 285, X(10.6), Y(2), [(X(n), n) for n in range(1, 11)], [(Y(v), num(v, 1)) for v in (1, 1.2, 1.4, 1.6, 1.8, 2)], (t['step'], ''))
    s.line(70, Y(pi ** 2 / 6), X(10.6), Y(pi ** 2 / 6), INK, 1.3, '6 5')
    s.text(X(10.6) + 6, Y(pi ** 2 / 6) + 5, t['true'], INK, 'start', size=14, bold=True)
    for n in range(1, 11):
        a, b = marks(n)
        s.line(X(n), Y(a), X(n), Y(b), ORANGE, 6)
        s.dot(X(n), Y(total(n)), BLUE, 5)
    s.rect(X(5.55), 36, 270, 74, 'white', GREY, 1.3, r=4)
    s.text(X(5.55) + 135, 28, t['zoom'], INK, size=14)
    Z = lambda v: 75 - (v - pi ** 2 / 6) * 2050
    s.line(X(5.55), 75, X(5.55) + 270, 75, INK, 1.3, '6 5')
    for n in range(6, 11):
        a, b = marks(n)
        s.line(X(n), Z(a), X(n), Z(b), ORANGE, 6)
    s.text(X(2.3), Y(1.86), t['two'], ORANGE, 'start', bold=True)
    s.text(X(3.2), Y(1.22), t['sums'], BLUE, 'start', bold=True)
    return s


def train(t, num):
    s = Sheet(700, 320)
    X, Y = lambda h: 90 + h * 530, lambda v: 255 - v * 2.3
    axes(s, 90, 255, X(1.02), Y(80), [(X(i / 6), ('0', '1/6', '1/3', '1/2', '2/3', '5/6', '1')[i]) for i in range(7)], [(Y(v), v) for v in (20, 40, 60, 80)], (t['time'], t['speed']))
    for i, v in enumerate((0, 38, 61, 66, 52, 63, 74)):
        s.line(X(i / 6), 255, X(i / 6), Y(v), GREY, 1.2, '5 5')
        s.dot(X(i / 6), Y(v), BLUE, 6)
    s.text(X(.72), Y(90), t['q'], ORANGE, bold=True)
    return s


def draw(lang, t, num):
    for i, make in enumerate((candle, coins, caught, train)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
