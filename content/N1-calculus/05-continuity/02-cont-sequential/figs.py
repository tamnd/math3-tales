"""The seven pictures of N1 5.2: walkers on three sheets of the gauge house."""
from math import pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import INSPECTOR, PAWS, SPOILER, WALKERS, friday, monday, quarrel

GREEN = '#398d76'
TEXT = {
    'en': dict(
        before='hours before noon', after='hours after noon', height='height (cm)', noon='noon', empty='empty', names=['steady', 'halving', 'hopping'], window='window 0.2', stop='stop number', report='report (cm)',
        band='closeness 1', win='window', step='stop', insp='first inspector', cat='the cat',
        road=[('The limit is L', 'every bet is won'), ('Every walker brings home L', 'there is no spoiler'), ('Two walkers, two numbers', 'so there is no limit'), ('One walker, one number', 'proves nothing yet')],
        titles=['A wave between 230 and 250 that becomes faster and faster towards noon. After noon the sheet is empty',
                'Three small copies of the curve of Monday, each with the numbered stops of one walker',
                'Left: the steady walker enters the window of 0.2 hours. Right: his reports fall into the band of 1 cm around 240',
                'The wave with round marks where it crosses 240 and paw marks in its valleys at 230',
                'The sheet of Friday with stops that change from the left line to the right line and back',
                'Four windows, each shorter than the one before, and in each window one bad stop: 2/3, 2/5, 2/7 and 2/9',
                'Two boxes with an arrow in each direction: the limit is L, and every walker brings home L. Below: two numbers mean no limit, and one walker proves nothing']),
    'vi': dict(
        before='số giờ trước trưa', after='số giờ sau trưa', height='mực nước (cm)', noon='trưa', empty='giấy trống', names=['đi đều', 'chia đôi', 'nhảy qua lại'], window='khoảng 0,2', stop='số thứ tự chỗ dừng', report='báo cáo (cm)',
        band='sai số 1', win='khoảng', step='chỗ dừng', insp='thanh tra thứ nhất', cat='con mèo',
        road=[('Giới hạn là L', 'ván nào cũng thắng'), ('Mọi người đều mang về L', 'không có kẻ phá đám'), ('Hai người, hai số', 'vậy không có giới hạn'), ('Một người, một số', 'chưa chứng minh gì')],
        titles=['Một làn sóng giữa 230 và 250, càng gần trưa càng nhanh. Sau trưa tờ giấy để trống',
                'Ba bản nhỏ của đường cong thứ Hai, mỗi bản có các chỗ dừng đánh số của một người đi bộ',
                'Bên trái: người đi đều bước vào khoảng 0,2 giờ. Bên phải: các báo cáo của anh ta rơi vào dải rộng 1 cm quanh 240',
                'Làn sóng với các dấu tròn ở chỗ cắt mức 240 và dấu chân mèo ở các đáy sóng 230',
                'Tờ giấy thứ Sáu, các chỗ dừng chuyển từ đường bên trái sang đường bên phải rồi trở lại',
                'Bốn khoảng thời gian, khoảng sau ngắn hơn khoảng trước, mỗi khoảng có một chỗ dừng sai: 2/3, 2/5, 2/7 và 2/9',
                'Hai ô nối nhau bằng hai mũi tên ngược chiều: giới hạn là L, và mọi người đi bộ đều mang về L. Bên dưới: hai số khác nhau thì không có giới hạn, một người thì chưa chứng minh gì']),
}


def graph(s, x0, y0, w, h, xs, ys, xticks, yticks, num, names=('', '')):
    """A frame with its lower left corner at (x0, y0). It returns the map from a point (x, y) to its place on the sheet."""
    def p(x, y):
        return x0 + w * float(x - xs[0]) / (xs[1] - xs[0]), y0 - h * float(y - ys[0]) / (ys[1] - ys[0])
    for x in xticks:
        s.line(p(x, ys[0])[0], y0, p(x, ys[0])[0], y0 - h, PALE, 1)
        s.text(p(x, ys[0])[0], y0 + 20, num(abs(x)) if xs[1] <= .2 else num(x), size=14)
    for y in yticks:
        s.line(x0, p(xs[0], y)[1], x0 + w, p(xs[0], y)[1], PALE, 1)
        s.text(x0 - 8, p(xs[0], y)[1] + 5, num(y), at='end', size=14)
    s.line(x0, y0, x0 + w, y0, INK, 1.6)
    s.line(x0, y0, x0, y0 - h, INK, 1.6)
    s.text(x0 + w / 2, y0 + 42, names[0], size=15)
    s.text(x0 - 8, y0 - h - 12, names[1], at='start', size=15)
    return p


def points(p, f, a, b, n=80):
    return [p(a + (b - a) * k / n, f(a + (b - a) * k / n)) for k in range(n + 1)]


def ring(s, xy, colour=BLUE):
    s.dot(*xy, colour, 7)
    s.dot(*xy, '#fff', 4.5)


def quarrel_sheet(s, t, num, colour=BLUE):
    """The wave. The points are spaced evenly in 1/s, so each wave has the same number of them."""
    p = graph(s, 80, 270, 590, 210, (-1.05, .2), (226, 254), (-1, -.5, -.25, 0), (230, 240, 250), num, (t['before'], t['height']))
    s.curve([p(-1 / u, 240 + 10 * sin(pi * u)) for u in (1 + k / 24 for k in range(24 * 60))], colour, 1.8)
    (x, top), (a, low) = p(0, 250), p(-1 / 61, 230)
    s.rect(a, top, x - a, low - top, colour, opacity=.85)
    s.line(x, 270, x, 60, INK, 1.6, '6 5')
    s.text(x + 6, 56, t['noon'], size=15)
    return p


def wave(t, num):
    s = Sheet(700, 330)
    p = quarrel_sheet(s, t, num)
    s.text(p(.1, 240)[0], p(0, 240)[1] + 40, t['empty'], size=14)
    return s


def three(t, num):
    s = Sheet(700, 310)
    for i, (name, w, colour) in enumerate(zip(t['names'], WALKERS, (ORANGE, GREEN, '#9670b5'), strict=True)):
        p = graph(s, 48 + i * 224, 240, 184, 170, (-1.1, 1.1), (236, 246), (-1, 0, 1), (240,), num, (t['after'], ''))
        s.text(140 + i * 224, 34, name, bold=True)
        s.curve(points(p, monday, -1.1, 1.1), BLUE, 2.2)
        ring(s, p(0, 240))
        for n in (4, 3, 2, 1):
            x, y = p(w(n), monday(w(n)))
            s.dot(x, y, colour, 5.5)
            if n < 4:
                s.text(x, y + (-12 if i == 0 or (i == 2 and n != 3) else 22), str(n), size=14)
    return s


def caught(t, num):
    s = Sheet(700, 330)
    p = graph(s, 60, 260, 280, 200, (-.35, 1.1), (238, 246), (-.2, .2, 1), (239, 240, 241, 245), num, (t['after'], t['height']))
    a, b = p(-.2, 241), p(.2, 239)
    s.rect(60, a[1], 280, b[1] - a[1], ORANGE, opacity=.16)
    s.rect(a[0], 60, b[0] - a[0], 200, BLUE, opacity=.14)
    s.text((a[0] + b[0]) / 2, 78, t['window'], size=14)
    s.curve(points(p, monday, -.35, 1.1), BLUE, 2.2)
    ring(s, p(0, 240))
    for n in range(12, 0, -1):
        x, y = p(WALKERS[0](n), monday(WALKERS[0](n)))
        s.dot(x, y, ORANGE, 5)
        if n in (1, 2, 3, 5):
            s.text(x + 5, y + 21, str(n), size=14)
    q = graph(s, 410, 260, 270, 200, (0, 13), (238, 246), (1, 5, 6, 12), (239, 240, 241, 245), num, (t['stop'], t['report']))
    s.rect(410, q(0, 241)[1], 270, q(0, 239)[1] - q(0, 241)[1], ORANGE, opacity=.16)
    s.text(676, q(0, 239)[1] - 6, t['band'], at='end', size=14)
    for n in range(1, 13):
        s.dot(*q(n, monday(WALKERS[0](n))), ORANGE, 5)
    return s


def paws(t, num):
    s = Sheet(700, 330)
    p = quarrel_sheet(s, t, num, '#9fbfe0')
    for n in range(1, 9):
        s.dot(*p(-INSPECTOR(n), 240), ORANGE, 5)
        x, y = p(-PAWS(n), 230)
        s.add(kit.paw(x, y + 2, 1.15, INK))
    s.dot(250, 24, ORANGE, 5)
    s.text(262, 29, t['insp'], at='start', size=15)
    s.add(kit.paw(450, 24, 1.15, INK))
    s.text(464, 29, t['cat'], at='start', size=15)
    return s


def hopper(t, num):
    s = Sheet(700, 300)
    p = graph(s, 80, 240, 580, 180, (-1.1, 1.1), (226, 242), (-1, 0, 1), (230, 238), num, (t['after'], t['height']))
    for a, b in ((-1.1, 0), (0, 1.1)):
        s.line(*p(a, friday((a + b) / 2)), *p(b, friday((a + b) / 2)), BLUE, 3)
    stops = [WALKERS[2](n) for n in range(1, 6)]
    for a, b in zip(stops[:3], stops[1:4], strict=True):
        (x1, y1), (x2, y2) = p(a, friday(a)), p(b, friday(b))
        s.line(x1, y1, x2, y2, GREY, 1.3, '4 5')
    for n, a in enumerate(stops, 1):
        x, y = p(a, friday(a))
        s.dot(x, y, '#9670b5', 6)
        s.text(x, y + (-13 if a > 0 else 23), str(n), size=15)
    ring(s, p(0, 230))
    ring(s, p(0, 238))
    return s


def spoiler(t, num):
    s = Sheet(700, 300)
    left, noon = 90, 640
    for n in range(1, 5):
        y = 50 + (n - 1) * 56
        x = noon - (noon - left) / n
        s.rect(x, y - 13, noon - x, 26, BLUE, opacity=.2)
        s.text(x - 8, y + 5, '1' if n == 1 else f'1/{n}', at='end', size=15)
        a = SPOILER(n)
        xs = noon - (noon - left) * float(a)
        s.dot(xs, y, ORANGE, 7)
        s.text(xs + 14, y + 5, f'{a.numerator}/{a.denominator}: {num(quarrel(a), 0)}', at='start', size=15, bold=True)
    s.line(noon, 24, noon, 250, INK, 1.8, '6 5')
    s.text(noon, 274, t['noon'], size=15)
    s.text(300, 274, t['before'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 200)
    for (title, line), x, y in zip(t['road'], (12, 418, 12, 418), (14, 14, 118, 118), strict=True):
        s.rect(x, y, 270, 68, '#f5f0e8' if y < 100 else '#fff', INK, r=9)
        s.text(x + 135, y + 29, title, bold=True)
        s.text(x + 135, y + 51, line, size=14)
    s.arrow(290, 36, 410, 36, INK, 2)
    s.arrow(410, 60, 290, 60, INK, 2)
    return s


def draw(lang, t, num):
    pictures = (wave, three, caught, paws, hopper, spoiler, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
