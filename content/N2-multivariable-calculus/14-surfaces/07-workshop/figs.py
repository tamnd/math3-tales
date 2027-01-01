"""The seven pictures of the workshop of N2 Chapter 14, drawn from the numbers in sums.py."""
import sys
from math import acos, cos, pi, radians, sin
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import ANGLES, through

sys.path.append(str(Path(__file__).resolve().parents[1]))
from space import Space, steps  # noqa: E402

GREEN = '#3f7d4e'
PEEL = '#e58a2f'
TEXT = {
    'en': dict(
        sign='FOUND', out='OUT', wind='wind', angle='angle', draw='draw round it', six='six circles of the same size', side='from the side', each='each slice fills one circle',
        top='upper half', low='lower half', first='the strip before gluing', after='at the seam A lies on A and B on B', unit='m³ per second', stream='the stream',
        titles=['On the grass lie pieces of orange peel, a strip of paper and a window frame, and beside them stands a board with the word found. Oliver and Alice look at it',
                'Half an orange with its cut face on paper, and six empty circles of the same size',
                'The window frame from above in the wind: seven arrows from the left, the frame turned by 20 degrees, the pole square to it. The amount is covered',
                'The orange from the side, cut into four slices of equal height, and four full circles beside it',
                'The strip with its middle line before gluing. At the left end the upper corner is called A and the lower one B, at the right end it is the other way round',
                'Five frames at 0, 30, 60, 90 and 120 degrees and the stream that gets through each of them',
                'A hoop with a net in a stream, seen from the side, and the water going through it']),
    'vi': dict(
        sign='NHẶT ĐƯỢC', out='NGOÀI', wind='gió', angle='góc', draw='vẽ viền quanh', six='sáu hình tròn bằng nhau', side='nhìn từ bên', each='mỗi lát lấp đầy một hình tròn',
        top='nửa trên', low='nửa dưới', first='dải giấy trước khi dán', after='ở đường dán, A nằm lên A và B nằm lên B', unit='m³ mỗi giây', stream='dòng suối',
        titles=['Trên cỏ có mấy mẩu vỏ cam, một dải giấy và một khung cửa sổ, bên cạnh là tấm bảng ghi chữ nhặt được. Oliver và Alice đứng nhìn',
                'Nửa quả cam úp mặt cắt lên giấy, bên cạnh là sáu hình tròn trống bằng nhau',
                'Khung cửa sổ nhìn từ trên xuống trong gió: bảy mũi tên từ bên trái, khung xoay 20 độ, cây sào vuông góc với khung. Lượng gió đi qua bị che lại',
                'Quả cam nhìn từ bên, cắt thành bốn lát cao bằng nhau, bên cạnh là bốn hình tròn đã đầy',
                'Dải giấy có đường giữa, trước khi dán. Ở đầu trái góc trên tên là A và góc dưới là B, ở đầu phải thì ngược lại',
                'Năm khung ở các góc 0, 30, 60, 90 và 120 độ và luồng gió lọt qua từng khung',
                'Một vòng có tấm lưới đặt trong dòng suối, nhìn từ bên, và nước chảy qua']),
}


def scrap(s, x, y, size, turn=0):
    s.poly([(x + size * r * cos(a + turn), y + .45 * size * r * sin(a + turn)) for a, r in ((0, 1), (1.1, .7), (2, 1), (3.1, .8), (4, 1), (5.2, .75))], PEEL, INK, 1)


def found(t, num):
    s = Sheet(700, 300)
    g = 250
    s.rect(0, g, 700, 50, '#dfe8d4'), s.line(0, g, 700, g, INK, 2)
    s.rect(106, 150, 8, 100, '#a9835a', INK, 1), s.rect(40, 92, 140, 62, SAND, INK, 2, 4), s.text(110, 129, t['sign'], bold=True)
    s.add(kit.person('oliver', 240, g, .9, 1), kit.person('alice', 320, g, .9, 1))
    for i, (x, y) in enumerate(((388, 272), (416, 262), (442, 278), (474, 268))):
        scrap(s, x, y, 13, i)
    s.curve([(395 + 1.15 * k, 226 + 12 * sin(k / 14)) for k in range(0, 100, 2)], INK, 13), s.curve([(395 + 1.15 * k, 226 + 12 * sin(k / 14)) for k in range(0, 100, 2)], '#f7f1e3', 10)
    s.text(470, 186, t['out'], size=15, bold=True), s.line(464, 192, 464, 204, GREY, 1.5)
    # the children are 1.4 m tall, so the opening of one square metre is 65 wide
    s.add(f'<rect x="575" y="{g - 74}" width="75" height="75" fill="none" stroke="{INK}" stroke-width="12"/><rect x="575" y="{g - 74}" width="75" height="75" fill="none" stroke="#c9a06a" stroke-width="8"/>')
    for y in (194, 213, 232):
        s.arrow(545, y, 634, y, BLUE, 2.5)
    return s


def circles(t, num):
    s = Sheet(700, 290)
    s.rect(30, 34, 640, 236, '#ffffff', GREY, 1.5, 6)
    x0, y0, r = 150, 150, 52
    s.dot(x0, y0, INK, r + 5), s.dot(x0, y0, PEEL, r), s.dot(x0, y0, '#f7c98b', r - 8)
    for k in range(8):
        s.line(x0, y0, x0 + (r - 9) * cos(k * pi / 4), y0 + (r - 9) * sin(k * pi / 4), '#ffffff', 2)
    s.text(x0, 238, t['draw'], size=15)
    for i in range(6):
        s.ring(330 + 125 * (i % 3), 98 + 112 * (i // 3), r, colour=INK, width=2, dash='')
    s.text(455, 22, t['six'], size=15)
    return s


def frame(t, num, angle=20):
    s = Sheet(640, 300)
    x0, y0, half = 210, 150, 65
    a = radians(angle)
    for y in range(60, 241, 30):
        s.arrow(24, y, 92, y, BLUE, 2.5)
    s.text(58, 38, t['wind'], BLUE, bold=True)
    s.line(x0 - sin(a) * half, y0 - cos(a) * half, x0 + sin(a) * half, y0 + cos(a) * half, INK, 8)
    s.line(x0, y0, x0 + 110, y0, BLUE, 2, '6 5')
    s.curve([(x0 + 50 * cos(p), y0 - 50 * sin(p)) for p in steps(0, a, 30)], GREEN, 2)
    s.arrow(x0, y0, x0 + 80 * cos(a), y0 - 80 * sin(a), GREEN, 4.5)
    s.text(x0, 286, f'{t["angle"]} {angle}°', GREEN, bold=True)
    s.rect(440, 70, 180, 160, '#f6f1e6', GREY, 1.5, 8), s.text(530, 168, '?', GREY, size=56, bold=True)
    return s


def four(t, num):
    s = Sheet(700, 200)
    x0, y0, r = 78, 84, 56
    colours = (PEEL, '#f3b56b', PEEL, '#f3b56b')
    for i, c in enumerate(colours):
        a, b = acos(1 - i / 2), acos(1 - (i + 1) / 2)
        arc = [(x0 + r * sin(p), y0 - r * cos(p)) for p in steps(a, b, 30)]
        s.poly(arc + [(2 * x0 - x, y) for x, y in reversed(arc)], c, INK, 1.5)
        s.text(x0, y0 - r + r * (i + .5) / 2 + 5, str(i + 1), bold=True)
    s.text(x0, 178, t['side'], size=15)
    for i, c in enumerate(colours):
        x = 232 + 126 * i
        s.dot(x, y0, INK, r + .75), s.dot(x, y0, c, r - .75), s.text(x, y0 + 6, str(i + 1), bold=True)
    s.text(421, 178, t['each'], size=15)
    return s


def strip(t, num):
    s = Sheet(700, 250)
    x, y, w, h = 90, 74, 520, 84
    s.rect(x, y, w, h / 2, ORANGE, 'none', 0, 0, .3), s.rect(x, y + h / 2, w, h / 2, BLUE, 'none', 0, 0, .3)
    s.rect(x, y, w, h, 'none', INK, 2), s.line(x, y + h / 2, x + w, y + h / 2, INK, 2.5, '9 6')
    s.text(x + w / 2, y + 28, t['top'], ORANGE, bold=True), s.text(x + w / 2, y + h - 14, t['low'], BLUE, bold=True)
    for px, names in ((x - 16, 'AB'), (x + w + 16, 'BA')):
        s.text(px, y + 10, names[0], bold=True), s.text(px, y + h, names[1], bold=True)
    s.arrow(x, y + h, x, y, INK, 4), s.arrow(x + w, y, x + w, y + h, INK, 4)
    s.text(x + w / 2, 30, t['first'], bold=True)
    s.text(x + w / 2, 214, t['after'], size=15)
    return s


def five(t, num):
    s = Sheet(700, 250)
    size = 76
    for i, angle in enumerate((0, 30, 60, 90, 120)):
        x0, y0, a = 62 + 140 * i, 112, radians(angle)
        wide = size / 2 * abs(cos(a))
        if wide > 1:
            s.rect(x0 - 46, y0 - wide, 110, 2 * wide, '#dbe7f6')
        for y in (y0 - 30, y0, y0 + 30):
            s.arrow(x0 - 50, y, x0 - 26 - (8 if abs(y - y0) < 1 else 0), y, BLUE, 2)
        s.line(x0 - sin(a) * size / 2, y0 - cos(a) * size / 2, x0 + sin(a) * size / 2, y0 + cos(a) * size / 2, INK, 6)
        s.arrow(x0, y0, x0 + 46 * cos(a), y0 - 46 * sin(a), GREEN, 3.5)
        s.text(x0, 28, f'{angle}°', GREEN, bold=True)
        s.text(x0, 204, num(through(angle), 0 if angle != 30 else 2).replace('-', '−'), ORANGE if through(angle) < -.1 else INK, bold=True)
    s.text(350, 236, t['unit'], size=15)
    return s


def hoop(t, num):
    s = Sheet(700, 280)
    s.rect(0, 60, 700, 190, '#dbe7f6')
    s.curve([(x, 60 + 3 * sin(x / 18)) for x in range(0, 701, 5)], BLUE, 2.5)
    s.curve([(x, 250 + 5 * sin(x / 31)) for x in range(0, 701, 5)], INK, 2.5)
    for y in (100, 130, 160, 190, 220):
        s.arrow(40, y, 120, y, BLUE, 2.5), s.arrow(560, y, 640, y, BLUE, 2.5)
    p = Space(s, 290, 160, 62, -60, 12)
    rule = lambda d, a: (1.9 * (1 - d * d) + 0, d * cos(a), d * sin(a))  # noqa: E731
    for d in (.25, .5, .75):
        p.curve([rule(d, a) for a in steps(0, 2 * pi, 60)], GREY, 1.2)
    for k in range(12):
        p.curve([rule(d, k * pi / 6) for d in steps(0, 1, 20)], GREY, 1.2)
    p.curve([rule(1, a) for a in steps(0, 2 * pi, 80)], ORANGE, 6)
    s.line(*p(0, 0, 1), p(0, 0, 1)[0], 14, INK, 5)
    s.text(90, 40, t['stream'], BLUE, bold=True), s.text(p(0, 0, 1)[0] + 20, 34, '?', ORANGE, at='start', size=30, bold=True)
    return s


assert ANGLES[0] == 0


def draw(lang, t, num):
    for i, make in enumerate((found, circles, frame, four, strip, five, hoop)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
