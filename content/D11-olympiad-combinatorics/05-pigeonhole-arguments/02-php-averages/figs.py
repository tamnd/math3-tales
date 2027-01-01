"""The eight pictures of D11 5.2, drawn from the floors of sums.py."""
from sheet import BLUE, INK, ORANGE, PALE, Sheet, both
from sums import ROWS, SLANT, SNAKE, THREE, TWO, WET, climbs, fences, gap, largest, quarrels, walk

TILE, TEAL = '#efe6d6', '#2f7f6f'
TEXT = {
    'en': dict(near='neighbours', far='not neighbours', fine='1 or 2: they suit', bad='3 or more: a peg', names=['as one reads', 'as a snake crawls', 'slanting lines'], most='largest', along='along the row', down='down the column',
               height='number', steps='step', mean='mean 2.5', climb='climb', total='1 + 2 + 3 + 4 + 3 + 2 = 15', fifteen='15 steps of 1', means='mean 1', promise='promised: 2', found='largest',
               road=[('16 tickets, 16 tiles', 'too many floors to try'), ('24 fences', 'no fixed total'), ('From 1 to 16', 'climb 15 in all'),
                     ('At most 6 steps', 'the row, then the column'), ('15 ÷ 6 = 2.5', 'so some step is at least 3'), ('The truth is 4', 'the mean does not see it')],
               titles=['A floor of four by four tiles with the numbers 1 to 16. Pegs lie on 23 of the 24 common sides',
                       'Three floors with the largest differences 4, 7 and 4',
                       'The walk 1, 11, 6, 3, 15, 16 on the floor: along the row and then down the last column',
                       'The heights 1, 11, 6, 3, 15, 16 along the walk, with the differences up 10, down 5, down 3, up 12, up 1',
                       'Six bars with the heights 1, 2, 3, 4, 3, 2 and a line at the mean 2.5',
                       'A snake through all sixteen tiles from 1 to 16 in fifteen steps of 1',
                       'A floor of two by two tiles with the largest difference 2, and one of three by three tiles with the largest difference 3',
                       'Six steps: too many floors, no fixed total, the climb of 15, six steps, the mean, and the truth 4']),
    'vi': dict(near='hàng xóm', far='không phải hàng xóm', fine='chênh 1 hoặc 2: hợp nhau', bad='từ 3 trở lên: đặt kẹp', names=['như đọc sách', 'như rắn bò', 'theo đường chéo'], most='lớn nhất', along='dọc theo hàng', down='xuống theo cột',
               height='số trên gạch', steps='bước', mean='trung bình 2,5', climb='số đơn vị leo', total='1 + 2 + 3 + 4 + 3 + 2 = 15', fifteen='15 bước, mỗi bước 1', means='trung bình 1', promise='lời hứa: 2', found='lớn nhất',
               road=[('16 phiếu, 16 viên gạch', 'quá nhiều cách xếp'), ('24 hàng rào', 'tổng không cố định'), ('Từ 1 tới 16', 'tính chung leo 15'),
                     ('Nhiều nhất 6 bước', 'theo hàng rồi theo cột'), ('15 ÷ 6 = 2,5', 'có bước ít nhất là 3'), ('Sự thật là 4', 'trung bình không nhìn ra')],
               titles=['Sàn bốn nhân bốn viên gạch mang các số từ 1 đến 16. Có kẹp trên 23 trong 24 cạnh chung',
                       'Ba cách xếp có độ chênh lớn nhất là 4, 7 và 4',
                       'Đường đi 1, 11, 6, 3, 15, 16 trên sàn: dọc theo hàng rồi xuống theo cột cuối',
                       'Các độ cao 1, 11, 6, 3, 15, 16 trên đường đi, với các độ chênh lên 10, xuống 5, xuống 3, lên 12, lên 1',
                       'Sáu cột cao 1, 2, 3, 4, 3, 2 và một đường ngang ở mức trung bình 2,5',
                       'Đường rắn bò qua cả mười sáu viên gạch từ 1 tới 16, gồm mười lăm bước, mỗi bước 1 đơn vị',
                       'Sàn hai nhân hai có độ chênh lớn nhất là 2, sàn ba nhân ba có độ chênh lớn nhất là 3',
                       'Sáu bước: quá nhiều cách xếp, tổng không cố định, leo 15, sáu bước, số trung bình, và sự thật là 4']),
}


def peg(s, x, y, upright):
    """A clothes-peg on a common side. The side is upright when the neighbours lie in one row."""
    w, h = (9, 24) if upright else (24, 9)
    s.rect(x - w / 2, y - h / 2, w, h, ORANGE, INK, 1.2, r=3)


def floor(s, x0, y0, u, numbers, pegs=True, marked=(), size=18):
    """A floor whose tiles have the side u."""
    n = len(numbers)
    for r, row in enumerate(numbers):
        for c, x in enumerate(row):
            s.rect(x0 + u * c, y0 + u * r, u, u, '#cfe0f3' if (r, c) in marked else TILE, '#8c8273', 1.6)
            s.text(x0 + u * (c + .5), y0 + u * (r + .5) + size * .35, x, bold=True, size=size)
    if pegs:
        for (r, c), (p, q) in quarrels(numbers):
            peg(s, x0 + u * (c + q + 1) / 2, y0 + u * (r + p + 1) / 2, r == p)
    s.rect(x0, y0, u * n, u * n, stroke=INK, width=2.4)


def first(s, t):
    floor(s, 40, 20, 66, WET)
    for k, (words, colour) in enumerate(((t['near'], '#cfe0f3'), (t['far'], '#cfe0f3'))):
        y = 24 + 68 * k
        for r in range(2):
            for c in range(2):
                blue = (r, c) in ([(0, 0), (0, 1)] if k == 0 else [(0, 0), (1, 1)])
                s.rect(370 + 26 * c, y + 26 * r, 26, 26, colour if blue else '#fff', '#8c8273', 1.5)
        s.text(440, y + 31, words, at='start')
    for k, (a, b, words) in enumerate(((15, 16, t['fine']), (2, 15, t['bad']))):
        y = 200 + 48 * k
        for j, x in enumerate((a, b)):
            s.rect(370 + 34 * j, y, 34, 34, TILE, '#8c8273', 1.5)
            s.text(387 + 34 * j, y + 22, x, bold=True, size=14)
        if k:
            peg(s, 404, y + 17, True)
        s.text(450, y + 23, words, at='start')


def second(s, t):
    for k, (numbers, name) in enumerate(zip((ROWS, SNAKE, SLANT), t['names'], strict=False)):
        x = 20 + 228 * k
        floor(s, x, 42, 51, numbers, size=16)
        s.text(x + 102, 28, name, bold=True)
        s.text(x + 102, 274, f"{t['most']}: {largest(numbers)}")


def third(s, t):
    x0, y0, u = 218, 16, 66
    way = walk(WET)
    floor(s, x0, y0, u, WET, pegs=False, marked=way)
    at = [(x0 + u * (c + .5), y0 + u * (r + .5)) for r, c in way]
    for (x, y), (a, b) in zip(at, at[1:], strict=False):
        dx, dy = (a - x) / u, (b - y) / u
        s.arrow(x + 17 * dx, y + 17 * dy + (0 if dx else 2), a - 17 * dx, b - 17 * dy, BLUE, 4)
    s.text(x0 - 14, y0 + 1.5 * u + 6, t['along'], BLUE, at='end', bold=True)
    s.text(x0 + 4 * u + 14, y0 + 2.9 * u + 6, t['down'], BLUE, at='start', bold=True)


def fourth(s, t):
    numbers = [WET[r][c] for r, c in walk(WET)]
    x0, y0, u, v = 110, 262, 100, 14
    for h in (1, 4, 8, 12, 16):
        s.line(x0 - 10, y0 - v * h, x0 + 5 * u + 20, y0 - v * h, PALE, 1.5)
        s.text(x0 - 18, y0 - v * h + 5, h, at='end', size=15)
    s.text(20, 24, t['height'], at='start', size=15)
    at = [(x0 + u * k, y0 - v * x) for k, x in enumerate(numbers)]
    s.curve(at, BLUE, 4)
    for k, ((x, y), (a, b), d) in enumerate(zip(at, at[1:], climbs(WET), strict=False)):
        sign = '+' if d > 0 else '−'
        right = (k in (0, 3))
        s.text((x + a) / 2 + (-10 if right else 8), (y + b) / 2 - (12 if k != 4 else 16), f'{sign}{abs(d)}', ORANGE if abs(d) >= 3 else INK, at='end' if right else 'start', bold=True, size=18)
    for (x, y), n in zip(at, numbers, strict=False):
        s.add(f'<circle cx="{x}" cy="{y}" r="15" fill="#fff" stroke="{INK}" stroke-width="2"/>')
        s.text(x, y + 6, n, bold=True)
    s.arrow(x0 + 5 * u + 42, y0 - v, x0 + 5 * u + 42, y0 - 16 * v, TEAL, 3)
    s.text(x0 + 5 * u + 50, y0 - 8.5 * v + 6, '15', TEAL, at='start', bold=True, size=18)


def fifth(s, t, num):
    x0, y0, u, v = 120, 222, 74, 44
    for h in range(1, 5):
        s.line(x0, y0 - v * h, x0 + 6 * u, y0 - v * h, PALE, 1.5)
        s.text(x0 - 10, y0 - v * h + 5, h, at='end', size=15)
    for k, d in enumerate(climbs(SLANT)):
        s.rect(x0 + u * k + 12, y0 - v * d, u - 24, v * d, ORANGE if d >= 2.5 else '#9db8d6', INK, 1.5, r=3)
        s.text(x0 + u * (k + .5), y0 + 20, k + 1, size=15)
    s.line(x0, y0, x0 + 6 * u, y0, INK, 2)
    s.line(x0 - 4, y0 - 2.5 * v, x0 + 6 * u + 8, y0 - 2.5 * v, TEAL, 3, dash='8 6')
    s.text(x0 + 6 * u + 14, y0 - 2.5 * v + 5, t['mean'], TEAL, at='start', bold=True, size=15)
    s.text(20, 24, t['climb'], at='start', size=15)
    s.text(x0 + 6 * u + 14, y0 + 20, t['steps'], at='start', size=15)
    s.text(x0 + 3 * u, y0 + 46, t['total'], bold=True)


def sixth(s, t):
    x0, y0, u = 130, 16, 62
    floor(s, x0, y0, u, SNAKE, pegs=False)
    place = {x: (x0 + u * (c + .5), y0 + u * (r + .5)) for r, row in enumerate(SNAKE) for c, x in enumerate(row)}
    for k in range(1, 16):
        (x, y), (a, b) = place[k], place[k + 1]
        dx, dy = (a - x) / u, (b - y) / u
        s.arrow(x + 16 * dx, y + 16 * dy, a - 16 * dx, b - 16 * dy, BLUE, 3)
    s.text(430, 120, t['fifteen'], at='start', bold=True)
    s.text(430, 150, t['means'], at='start')


def seventh(s, t):
    for x, u, numbers in ((110, 80, TWO), (420, 62, THREE)):
        n = len(numbers)
        floor(s, x, 20, u, numbers, pegs=False)
        big = largest(numbers)
        for f in fences(n):
            if gap(numbers, f) == big:
                (r, c), (p, q) = f
                cx, cy = x + u * (c + q + 1) / 2, 20 + u * (r + p + 1) / 2
                s.add(f'<circle cx="{cx}" cy="{cy}" r="11" fill="#fff" stroke="{ORANGE}" stroke-width="2.5"/>')
                s.text(cx, cy + 5, big, ORANGE, bold=True, size=14)
        s.text(x + u * n / 2, 232, t['promise'])
        s.text(x + u * n / 2, 256, f"{t['found']}: {big}", bold=True)


def draw(lang, t, num):
    for k, (paint, high) in enumerate(((first, 304), (second, 290), (third, 296), (fourth, 276), (lambda s, t: fifth(s, t, num), 284), (sixth, 280), (seventh, 272), (lambda s, t: s.road(t['road'], w=206), 214))):
        s = Sheet(700, high)
        paint(s, t)
        s.save(f'0{k + 1}', lang, t['titles'][k])


both(draw, TEXT)
