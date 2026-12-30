"""The eight pictures of T1 7.5, drawn from the towers of the roots."""
from math import cos, pi, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import CUBE, pattern, walk

GREEN = '#398d76'
TEXT = {
    'en': dict(
        roof='roof', again='and once more', area='14 less 9 is 5', zone='between the limits', chair='a chair for a visitor', start='start', whole='the whole tower y', once='and here y once more', floor='floor', out='534',
        road=[('Seven labels', 'digits are not enough'), ('The rest returns', 'exactly, for 14'), ('Few chairs', 'only four for 14'), ('No label', 'from pattern to number'), ('The mirror', 'forwards and backwards'), ('Cube root of 2', 'nobody knows')],
        titles=['A long scarf with stripes of 3, 1, 2, 1, 6, 1, 2, 1, 6 rows in blue and orange, out of a chest and through a window',
                'A square with the side root of 14, from which a square of 3 by 3 is cut. The rest is laid out as a long strip',
                'Three rows for P = 1, 2, 3 and columns for Q from 1 to 13. Of the eight dots, four lie in the shaded limits: 2 and 5, and 1 and 5',
                'A round table with four chairs and arrows from chair to chair, marked 1, 2, 1 and 6',
                'The tower 2 plus 1 over 1 plus 1 over a small box. The small box is a copy of the whole tower',
                'A ring of eleven beads: 14 at the top, and 1, 4, 3, 1, 2 on each side',
                'Bars for the floors 0 to 35 of the cube root of 2. The last bar goes out of the picture',
                'Six steps: seven labels, the rest returns, few chairs, no label, the mirror, the cube root of 2']),
    'vi': dict(
        roof='nóc', again='lại từ đầu', area='14 trừ 9 bằng 5', zone='trong giới hạn', chair='ghế có khách', start='bắt đầu', whole='cả ngọn tháp y', once='ở đây lại là y', floor='tầng', out='534',
        road=[('Bảy cái nhãn', 'chữ số không đủ'), ('Phần dư quay lại', 'bằng đúng, với số 14'), ('Ít ghế', 'số 14 chỉ có bốn'), ('Mất nhãn', 'từ hoa văn ra số'), ('Tấm gương', 'đọc xuôi, đọc ngược'), ('Căn bậc ba của 2', 'chưa ai biết')],
        titles=['Chiếc khăn dài có các sọc 3, 1, 2, 1, 6, 1, 2, 1, 6 hàng màu xanh và cam, từ trong rương ra ngoài cửa sổ',
                'Hình vuông cạnh căn bậc hai của 14 bị cắt mất một hình vuông 3 nhân 3. Phần còn lại xếp thành một băng dài',
                'Ba hàng cho P = 1, 2, 3 và các cột cho Q từ 1 đến 13. Trong tám chấm có bốn chấm nằm trong vùng tô: 2 và 5, rồi 1 và 5',
                'Bàn tròn có bốn chiếc ghế, mũi tên nối ghế này sang ghế kia ghi 1, 2, 1 và 6',
                'Ngọn tháp 2 cộng 1 trên 1 cộng 1 trên một ô nhỏ. Ô nhỏ là bản sao của cả ngọn tháp',
                'Vòng mười một hạt: 14 ở trên đỉnh, hai bên là 1, 4, 3, 1, 2',
                'Các thanh cho tầng 0 đến 35 của căn bậc ba của 2. Thanh cuối vượt ra ngoài khung',
                'Sáu bước: bảy cái nhãn, phần dư quay lại, ít ghế, mất nhãn, tấm gương, căn bậc ba của 2']),
}


def scarf(t, num):
    s, y, h, k = Sheet(700, 260), 96, 56, 20
    x = 114
    rows = [v[2] for v in walk(14, 13)]
    # The window.
    s.rect(470, 30, 150, 128, '#dfeaf2', INK, 2.5)
    s.line(545, 30, 545, 158, INK, 1.5)
    for i, a in enumerate(rows):
        colour = (BLUE, ORANGE)[i % 2]
        w = min(a * k, 700 - x)
        s.rect(x, y, w, h, colour, opacity=.75)
        for r in range(1, a):
            if x + r * k < 700:
                s.line(x + r * k, y + 4, x + r * k, y + h - 4, '#ffffff', 1.4)
        if i < 12:
            s.text(x + w / 2, y + h + 24, a, colour, bold=True)
        x += w
    s.rect(18, 128, 92, 74, '#c9a26b', INK, 2, 4)
    s.poly([(18, 128), (6, 66), (98, 66), (110, 128)], '#dcbf92', INK, 2)
    s.text(64, 172, '√14', bold=True)
    s.path('M117 206v8h54v-8', stroke=GREY, width=2)
    s.text(144, 236, t['roof'], size=15)
    for a, b, words in ((3, 13, ''), (13, 23, t['again'])):
        xa, xb = 114 + a * k + 3, 114 + b * k - 3
        s.path(f'M{xa} 206v8H{xb}v-8', stroke=GREEN, width=2)
        s.text((xa + xb) / 2, 236, words or '1, 2, 1, 6', GREEN, size=15, bold=True)
    return s


def strip(t, num):
    s, k, x, y = Sheet(700, 290), 56, 60, 40
    r, a = sqrt(14) * k, 3 * k
    s.rect(x, y + (r - a), a, a, PALE, GREY, 1.5)
    s.text(x + a / 2, y + r - a / 2 + 6, '3 × 3 = 9', size=17)
    s.rect(x, y, r, r - a, BLUE, INK, 1.6, opacity=.45)
    s.rect(x + a, y + r - a, r - a, a, ORANGE, INK, 1.6, opacity=.5)
    s.text(x + r / 2, y - 12, '√14')
    s.text(x + a / 2, y + r + 26, '3')
    s.text(x + a + (r - a) / 2 + 2, y + r + 26, '√14 − 3', size=15)
    s.arrow(x + r + 20, y + r / 2, x + r + 58, y + r / 2, INK, 2.5)
    x2, y2 = x + r + 72, y + 90
    k2 = (680 - x2) / (r + a)
    w = (r - a) * k2
    s.rect(x2, y2, r * k2, w, BLUE, INK, 1.6, opacity=.45)
    s.rect(x2 + r * k2, y2, a * k2, w, ORANGE, INK, 1.6, opacity=.5)
    s.text(x2 + r * k2 / 2, y2 - 12, '√14')
    s.text(x2 + r * k2 + a * k2 / 2, y2 - 12, '3')
    s.text(x2 + (680 - x2) / 2, y2 + w + 34, t['area'], bold=True)
    return s


def seats(t, num):
    s, x0, y0, k, h = Sheet(700, 250), 120, 46, 42, 48
    for q in range(1, 14):
        s.text(x0 + (q - .5) * k, 34, q, size=15)
    s.text(x0 - 16, 34, 'Q', at='end', bold=True)
    for p in (1, 2, 3):
        y = y0 + (p - .5) * h
        low, high = sqrt(14) - p, sqrt(14) + p
        s.rect(x0 + (low - .5) * k, y - 18, (high - low) * k, 36, BLUE, opacity=.18)
        s.line(x0, y, x0 + 13 * k, y, '#d8d3c8', 1)
        s.text(x0 - 16, y + 6, f'P = {p}', at='end', bold=True)
        for q in range(1, 14):
            if (14 - p * p) % q == 0:
                s.dot(x0 + (q - .5) * k, y, ORANGE if low < q < high else GREY, 10)
    s.rect(60, 212, 34, 20, BLUE, opacity=.18)
    s.text(102, 228, t['zone'], at='start', size=16)
    s.dot(395, 222, ORANGE, 9)
    s.text(412, 228, t['chair'], at='start', size=16)
    return s


def table(t, num):
    s, cx, cy = Sheet(700, 340), 350, 170
    s.ring(cx, cy, 92, 92, INK, 2)
    s.text(cx, cy + 10, '√14', size=26, bold=True)
    places = [(cx - 150, 52), (cx + 150, 52), (cx + 150, 288), (cx - 150, 288)]
    for (x, y), (p, q, _) in zip(places, walk(14, 5)[1:], strict=True):
        s.rect(x - 62, y - 34, 124, 68, '#f1e6d2', INK, 2, 10)
        s.text(x, y - 6, f'P = {p}', bold=True)
        s.text(x, y + 20, f'Q = {q}', bold=True)
    for (x1, y1), (x2, y2), a in zip(places, places[1:] + places[:1], (1, 2, 1, 6), strict=True):
        if y1 == y2:
            d = 1 if x2 > x1 else -1
            s.arrow(x1 + 70 * d, y1, x2 - 70 * d, y2, ORANGE, 3)
            s.text((x1 + x2) / 2, y1 + (-10 if d > 0 else 26), a, ORANGE, size=20, bold=True)
        else:
            d = 1 if y2 > y1 else -1
            s.arrow(x1, y1 + 42 * d, x2, y2 - 42 * d, ORANGE, 3)
            s.text(x1 + 20 * d, (y1 + y2) / 2 + 6, a, ORANGE, size=20, bold=True)
    return s


def itself(t, num):
    s = Sheet(700, 270)
    s.rect(120, 20, 330, 230, '#f7f3ea', INK, 2, 10)
    s.text(150, 72, '2  +', at='start', size=26, bold=True)
    s.text(320, 56, '1', size=24, bold=True)
    s.line(222, 68, 425, 68, INK, 2.2)
    s.text(236, 122, '1  +', at='start', size=26, bold=True)
    s.text(360, 108, '1', size=24, bold=True)
    s.line(306, 118, 418, 118, INK, 2.2)
    s.rect(316, 130, 94, 68, '#f7f3ea', ORANGE, 2.5, 5)
    s.text(324, 146, '2 +', at='start', size=14)
    s.line(348, 143, 402, 143, INK, 1.2)
    s.text(350, 162, '1 +', at='start', size=14)
    s.line(374, 159, 402, 159, INK, 1.2)
    s.rect(376, 164, 24, 18, '#ffffff', ORANGE, 1.6, 2)
    s.text(470, 60, t['whole'], at='start', bold=True)
    s.text(470, 170, t['once'], ORANGE, 'start', bold=True)
    s.arrow(466, 165, 416, 165, ORANGE, 2)
    return s


def ring(t, num):
    s, cx, cy, r = Sheet(700, 340), 350, 176, 122
    beads = pattern(61)[1]
    beads = beads[-1:] + beads[:-1]
    s.ring(cx, cy, r, r, GREY, 2)
    s.line(cx, 16, cx, 326, GREY, 1.5, dash='6 6')
    for i, a in enumerate(beads):
        an = 2 * pi * i / 11 - pi / 2
        x, y = cx + r * cos(an), cy + r * sin(an)
        colour = ORANGE if i == 0 else [BLUE, GREEN, '#9670b5', '#b58b45', '#4f7f96'][min(i, 11 - i) - 1]
        s.dot(x, y, colour, 24 if i == 0 else 20)
        s.text(x, y + 7, a, '#ffffff', size=20, bold=True)
    s.path(f'M{cx + 40} 18Q{cx + 74} 26 {cx + 96} 46', stroke=ORANGE, width=2.5)
    s.arrow(cx + 90, 40, cx + 104, 54, ORANGE, 2.5)
    s.text(cx + 112, 34, t['start'], ORANGE, 'start', bold=True)
    s.rect(cx - 36, cy - 18, 72, 40, '#ffffff', None)
    s.text(cx, cy + 10, '√61', size=26, bold=True)
    return s


def cube(t, num):
    s, x0, y0, k = Sheet(700, 270), 44, 226, 11.5
    for v in (5, 10, 15):
        s.line(x0, y0 - v * k, 690, y0 - v * k, '#e2ded5', 1)
        s.text(x0 - 8, y0 - v * k + 5, v, at='end', size=14)
    s.line(x0, y0, 690, y0, INK, 2)
    for i, a in enumerate(CUBE[:36]):
        x = x0 + 5 + 17.8 * i
        s.rect(x, y0 - min(a, 18) * k, 13, min(a, 18) * k, ORANGE if a > 100 else BLUE)
        if i % 5 == 0:
            s.text(x + 6, y0 + 20, i, size=14)
    xb = x0 + 5 + 17.8 * 35
    s.poly([(xb - 3, 66), (xb + 16, 54), (xb + 16, 62), (xb - 3, 74)], '#ffffff', None)
    s.text(x0 + 17.8 * 35 - 2, 32, t['out'], ORANGE, 'end', bold=True)
    s.text(690, 262, t['floor'], at='end', size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((scarf, strip, seats, table, itself, ring, cube, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
