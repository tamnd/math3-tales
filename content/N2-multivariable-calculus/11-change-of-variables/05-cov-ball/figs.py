"""The eight pictures of N2 11.5. The room of the balls, the shares and the skins come from sums.py."""
from math import cos, pi, sin, sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import ball, crate, skin

WOOD, PALEWOOD, CRATE = '#d9b384', '#f0dcc0', '#b07a3a'
TEXT = {
    'en': dict(
        ways=['1 direction', '2 directions', '3 directions'], share='share', rod='rod', r='r', h='h', one='1', floor='the floor from above',
        cutt='cut through the middle', spot='spot', four=['r = 0', 'r = 0.5', 'r = 0.8', 'r = 0.95'], radius='radius', big='first two numbers a, b',
        small='last two numbers c, d', dirs='directions', axis='number of directions', room='room', wall='wall', corner='corner', middle='middle', away='away',
        skinn='skin', core='all the rest',
        road=[('The crate', 'globe 4.19 of 8'), ('A list', 'squares together at most 1'), ('Over a disc', 'from n − 2 to n'),
              ('Factor 2π/n', 'up to 5, then down'), ('The corners', '√n away'), ('The skin', 'n large: nearly all')],
        titles=['A rod that fills its crate, a disc in a square, and a globe in a box with empty corners',
                'A globe cut through the middle with upright rods, one of them coloured at the distance r, and its round floor with one coloured ring',
                'A large disc with four spots at growing distances from the middle, and beside each spot a smaller and smaller disc',
                'Twelve bars. They rise up to the fifth, 5.26, and then fall to 1.34',
                'Ten bars for the share of the crate. They fall from 100 per cent to one quarter of a per cent',
                'Four lines: the wall is always at the distance 1, the corner at 1.41, 1.73, 3.16 and 10',
                'Five bars for 2, 3, 10, 50 and 100 directions. The coloured part, the skin, grows from 10 to 99.4 per cent',
                'Six steps: the crate, a list, over a disc, the factor, the corners, the skin']),
    'vi': dict(
        ways=['1 chiều', '2 chiều', '3 chiều'], share='tỉ lệ', rod='que', r='r', h='h', one='1', floor='sàn nhìn từ trên',
        cutt='bổ qua tâm', spot='chỗ', four=['r = 0', 'r = 0,5', 'r = 0,8', 'r = 0,95'], radius='bán kính', big='hai số đầu a, b',
        small='hai số cuối c, d', dirs='chiều', axis='số chiều', room='chỗ', wall='vách', corner='góc', middle='tâm', away='cách',
        skinn='vỏ', core='phần còn lại',
        road=[('Cái thùng', 'quả cầu 4,19 trong 8'), ('Một danh sách', 'tổng bình phương ≤ 1'), ('Trên hình tròn', 'từ n − 2 lên n'),
              ('Hệ số 2π/n', 'lên tới 5 rồi xuống'), ('Những cái góc', 'cách tâm √n'), ('Lớp vỏ', 'n lớn: gần như tất cả')],
        titles=['Cái que lấp kín thùng, hình tròn trong hình vuông, và quả cầu trong cái hộp có các góc trống',
                'Quả cầu bổ qua tâm với các que dựng đứng, một que được tô màu ở khoảng cách r, và sàn tròn của nó có một vòng được tô màu',
                'Một hình tròn lớn có bốn chỗ càng lúc càng xa tâm, bên cạnh mỗi chỗ là một hình tròn càng lúc càng nhỏ',
                'Mười hai cột. Chúng cao dần tới cột thứ năm, 5,26, rồi thấp dần xuống 1,34',
                'Mười cột cho phần của thùng được lấp. Chúng giảm từ 100 phần trăm xuống một phần tư của một phần trăm',
                'Bốn đường: vách luôn ở khoảng cách 1, còn góc ở 1,41, 1,73, 3,16 và 10',
                'Năm thanh cho 2, 3, 10, 50 và 100 chiều. Phần được tô màu, lớp vỏ, tăng từ 10 lên 99,4 phần trăm',
                'Sáu bước: cái thùng, một danh sách, trên hình tròn, hệ số, những cái góc, lớp vỏ']),
}


def percent(num, n):
    return f'{num(100 * crate(n), 0 if n == 1 else 2 if n == 10 else 1)} %'


def crates(t, num):
    s, u, cy = Sheet(700, 320), 78, 145
    a, b, c = 115, 335, 550
    s.rect(a - u, cy - 9, 2 * u, 18, PALEWOOD, CRATE, 2.5)
    s.line(a - u + 2, cy, a + u - 2, cy, ORANGE, 9)
    s.rect(b - u, cy - u, 2 * u, 2 * u, '#fff', CRATE, 2.5)
    s.dot(b, cy, ORANGE, u)
    dx, dy = 46, -30                                              # the side that goes back, drawn slanting
    cx, fy = c - dx / 2, cy - dy / 2
    back = lambda x, y: (x + dx, y + dy)
    corners = [(cx - u, fy - u), (cx + u, fy - u), (cx + u, fy + u), (cx - u, fy + u)]
    for i in range(4):
        s.line(*back(*corners[i]), *back(*corners[(i + 1) % 4]), CRATE, 1.5)
        s.line(*corners[i], *back(*corners[i]), CRATE, 1.5)
    s.dot(c, cy, ORANGE, u)
    for k in (-.5, 0, .5):
        s.ring(c, cy + u * k * .95, u * sqrt(1 - k * k), 12 * sqrt(1 - k * k), '#fff', 1.2, '')
    s.poly(corners, 'none', CRATE, 2.5)
    for n, x in enumerate((a, b, c), 1):
        s.text(x, 272, t['ways'][n - 1], bold=True)
        s.text(x, 298, f"{t['share']} {percent(num, n)}", size=15)
    return s


def rods(t, num):
    s, u, cx, cy, q = Sheet(700, 360), 130, 175, 170, .6
    s.dot(cx, cy, PALEWOOD, u)
    for i in range(-9, 10):
        x = i / 10
        y = sqrt(1 - x * x)
        s.line(cx + u * x, cy - u * y, cx + u * x, cy + u * y, '#c79a63', 2)
    s.ring(cx, cy, u, u, INK, 2, '')
    s.line(cx - u, cy, cx + u, cy, INK, 2)
    h = sqrt(1 - q * q)
    s.line(cx + u * q, cy - u * h, cx + u * q, cy + u * h, ORANGE, 7)
    s.line(cx, cy, cx + u * q, cy - u * h, INK, 2)
    s.line(cx, cy, cx + u * q, cy, BLUE, 4)
    for x, y, words in ((cx + u * q / 2, cy + 20, 'r'), (cx + u * q / 2 - 15, cy - u * h / 2 - 4, '1')):
        s.dot(x, y - 6, '#fff', 11)
        s.text(x, y, words, bold=True)
    s.dot(cx + u * q + 17, cy - u * h / 2 - 6, '#fff', 11)
    s.text(cx + u * q + 17, cy - u * h / 2, t['h'], bold=True)
    s.dot(cx, cy, INK, 5)
    s.text(cx, 340, t['cutt'], bold=True)
    fx = 510
    s.dot(fx, cy, PALEWOOD, u)
    s.ring(fx, cy, u, u, INK, 2, '')
    s.ring(fx, cy, u * q, u * q, ORANGE, 9, '')
    s.line(fx, cy, fx + u * q, cy, BLUE, 4)
    s.text(fx + u * q / 2, cy + 20, t['r'], bold=True)
    s.dot(fx, cy, INK, 5)
    for k in range(8):
        s.dot(fx + u * q * cos(pi * k / 4), cy - u * q * sin(pi * k / 4), INK, 3.5)
    s.text(fx, 340, t['floor'], bold=True)
    return s


def fibres(t, num):
    s, u, cx, cy = Sheet(700, 400), 155, 190, 185
    s.dot(cx, cy, '#e8f1f7', u)
    for k in (1, 2, 3, 4):
        s.ring(cx, cy, u * k / 4, u * k / 4, '#fff', 1.5, '')
    s.ring(cx, cy, u, u, INK, 2, '')
    s.text(cx, 376, t['big'], bold=True)
    s.text(560, 376, t['small'], bold=True)
    for (q, turn), y, name in zip(((0, 0), (.5, -.2), (.8, -.5), (.95, -1)), (62, 172, 260, 324), t['four'], strict=True):
        x0, y0 = cx + u * q * cos(turn), cy - u * q * sin(turn)
        small = u / 3 * sqrt(1 - q * q)
        tx = 470
        s.line(x0, y0, tx - small, y, GREY, 1.3, '5 4')
        s.dot(x0, y0, INK, 5)
        s.dot(tx, y, ORANGE, small)
        s.ring(tx, y, small, small, INK, 1.8, '')
        s.text(540, y + 1, name, at='start', bold=True)
        s.text(540, y + 21, f"{t['radius']} {num(sqrt(1 - q * q), 0 if q == 0 else 2)}", at='start', size=15)
    return s


def bars(values, labels, t, num, high, top=5):
    s, x0, base, w = Sheet(700, 330), 46, 270, 628 / len(values)
    for i, (v, label) in enumerate(zip(values, labels, strict=True)):
        x = x0 + i * w
        s.rect(x, base - high * v, w - 12, max(high * v, 1), ORANGE if i + 1 == top else BLUE, 'none', 0, 0, .8)
        s.text(x + (w - 12) / 2, base - high * v - 9, label, size=15, bold=i + 1 == top)
        s.text(x + (w - 12) / 2, base + 22, num(i + 1), size=16)
    s.line(x0 - 8, base, x0 + 628, base, INK, 2)
    s.text(350, base + 48, t['axis'], bold=True)
    return s


def corners(t, num):
    s, x0, u = Sheet(700, 330), 130, 52
    s.line(x0, 40, x0, 282, GREY, 1.5, '5 4')
    s.text(x0, 28, t['middle'], bold=True)
    s.text(x0 + u, 28, t['wall'], colour=BLUE, bold=True)
    for k, n in enumerate((2, 3, 10, 100)):
        y = 70 + 62 * k
        far = sqrt(n)
        s.text(x0 - 16, y + 6, f"{n} {t['dirs']}" if n < 100 else f"100 {t['dirs']}", at='end', size=15, bold=True)
        s.line(x0, y, x0 + u * far, y, CRATE, 3)
        s.line(x0, y, x0 + u, y, ORANGE, 9)
        s.dot(x0, y, INK, 5)
        s.dot(x0 + u * far, y, CRATE, 7)
        s.text(x0 + u * far + (14 if n < 100 else 0), y + (6 if n < 100 else -16), f"{t['corner']} {num(far, 0 if n == 100 else 2)}", at='start' if n < 100 else 'end', size=15)
    s.line(x0 + u, 40, x0 + u, 282, BLUE, 3)
    s.text(x0 + u, 306, '1', bold=True)
    s.add(kit.cat(560, 226, .9))
    return s


def peel(t, num):
    s, x0, w = Sheet(700, 330), 140, 430
    for k, n in enumerate((2, 3, 10, 50, 100)):
        y, v = 50 + 50 * k, skin(n)
        s.text(x0 - 14, y + 21, f"{n} {t['dirs']}", at='end', size=15, bold=True)
        s.rect(x0, y, w, 32, PALEWOOD, 'none', 0)
        s.rect(x0, y, w * v, 32, ORANGE, 'none', 0, 0, .9)
        s.rect(x0, y, w, 32, 'none', INK, 1.5)
        s.text(x0 + w + 14, y + 21, f'{num(100 * v, 1 if n == 100 else 0)} %', at='start', bold=True)
    s.rect(x0, 16, 18, 18, ORANGE, INK, 1)
    s.text(x0 + 26, 31, t['skinn'], at='start', size=15)
    s.rect(x0 + 120, 16, 18, 18, PALEWOOD, INK, 1)
    s.text(x0 + 146, 31, t['core'], at='start', size=15)
    return s


def draw(lang, t, num):
    road = Sheet(700, 210)
    road.road(t['road'])
    rooms = [ball(n) for n in range(1, 13)]
    shares = [crate(n) for n in range(1, 11)]
    pictures = [crates(t, num), rods(t, num), fibres(t, num), bars(rooms, [num(v, 0 if v == 2 else 2) for v in rooms], t, num, 42),
                bars(shares, [percent(num, n) for n in range(1, 11)], t, num, 215, 0), corners(t, num), peel(t, num), road]
    for i, (s, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        s.save(f'{i:02}', lang, title)


both(draw, TEXT)
