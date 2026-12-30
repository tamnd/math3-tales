"""The six pictures of T1 8.4. The numbers come from sums.py. Orange is the seed or the single tile, blue is a floor or an answer."""
from math import log

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import ALL, EVERY_SECOND, RULER

TEXT = {
    'en': dict(sep=', ', square='square: 6 rows of 6', triangle='triangle: 1 + 2 + … + 8', eight='8 · 6 + 1 = 49', stranger='a stranger?', nobody='nobody', divide='divide by 3 + √8',
               seed='seed', skipped='skipped', side='side', next='the next side is 204',
               titles=['Thirty-six tiles as a square with six rows, and the same tiles as a triangle with eight rows.',
                       'A square with the side 7, made of eight stair-shaped triangles with 6 tiles each around one orange tile in the middle.',
                       'A ruler with marks at 1, 5.83, 33.97, 197.99 and 1154, all at the same distance. A question mark between two marks moves to the left by two steps.',
                       'Two rows. In the first are (3, 1), (17, 6), (99, 35) and (577, 204). In the second (3, 1) and (99, 35) are missing.',
                       'Three squares with the sides 1, 6 and 35 at the same scale.',
                       'Six boxes: a dance floor, x² − 8y² = 1, the ruler, divide down, the smallest seed, six times.'],
               road=[('A dance floor', 'square and triangle'), ('x² − 8y² = 1', 'eight triangles, one tile'), ('A ruler', 'each step multiplies'),
                     ('Divide down', 'nobody below the seed'), ('The smallest seed', 'another one skips some'), ('A rule without roots', '6 · last − one before')]),
    'vi': dict(sep='; ', square='hình vuông: 6 hàng, mỗi hàng 6', triangle='tam giác: 1 + 2 + … + 8', eight='8 · 6 + 1 = 49', stranger='người lạ?', nobody='không có ai', divide='chia cho 3 + √8',
               seed='hạt giống', skipped='bị bỏ qua', side='cạnh', next='cạnh tiếp theo là 204',
               titles=['Ba mươi sáu viên gạch xếp thành hình vuông sáu hàng, và cũng những viên ấy xếp thành tam giác tám hàng.',
                       'Hình vuông cạnh 7 ghép từ tám tam giác hình bậc thang, mỗi tam giác 6 viên, quanh một viên màu cam ở giữa.',
                       'Cây thước có các vạch 1, 5,83, 33,97, 197,99 và 1154 cách đều nhau. Dấu hỏi giữa hai vạch lùi sang trái hai bước.',
                       'Hai hàng. Hàng trên có (3; 1), (17; 6), (99; 35) và (577; 204). Hàng dưới thiếu (3; 1) và (99; 35).',
                       'Ba hình vuông cạnh 1, 6 và 35 vẽ cùng tỉ lệ.',
                       'Sáu ô: sàn nhảy, x² − 8y² = 1, cây thước, chia xuống, hạt giống nhỏ nhất, sáu lần.'],
               road=[('Sàn nhảy', 'vuông và tam giác'), ('x² − 8y² = 1', 'tám tam giác, một viên'), ('Cây thước', 'mỗi bước là phép nhân'),
                     ('Chia xuống', 'dưới hạt giống không ai'), ('Hạt nhỏ nhất', 'hạt khác thì bỏ sót'), ('Quy tắc không căn', '6 · số cuối − số trước')]),
}


def floor(t, num):
    s = Sheet(700, 320)
    u = 34
    for i in range(6):
        for j in range(6):
            s.rect(50 + i * u, 50 + j * u, u, u, BLUE, '#fff', 2, opacity=.45)
    for i in range(8):
        for j in range(i + 1):
            s.rect(400 + j * u, 16 + (i * u) * .94, u, u * .94, BLUE, '#fff', 2, opacity=.45)
    s.text(152, 306, t['square'])
    s.text(536, 306, t['triangle'])
    s.text(330, 160, '=', size=30)
    return s


def eight(t, num):
    s = Sheet(700, 330)
    u, x, y = 40, 60, 24
    def owner(i, j):
        if j <= 2 and i <= 3:
            return 0 if i <= j else 1
        if i >= 4 and j <= 3:
            return 2 if j <= i - 4 else 3
        if j >= 4 and i >= 3:
            return 4 if 6 - i <= 6 - j else 5
        if i <= 2 and j >= 3:
            return 6 if 6 - j <= 2 - i else 7
        return None
    for i in range(7):
        for j in range(7):
            k = owner(i, j)
            s.rect(x + i * u, y + j * u, u, u, ORANGE if k is None else BLUE, '#fff', 1.5, opacity=1 if k is None else (.7 if k % 2 else .3))
    for i in range(7):
        for j in range(7):
            for di, dj in ((1, 0), (0, 1)):
                a, b = i + di, j + dj
                if a < 7 and b < 7 and owner(i, j) != owner(a, b):
                    s.line(x + a * u, y + b * u, x + (a + dj) * u, y + (b + di) * u, INK, 2.5)
    s.rect(x, y, 7 * u, 7 * u, 'none', INK, 2.5)
    s.text(400, 150, t['eight'], at='start', size=22, bold=True)
    s.size(x + 7 * u + 16, y, x + 7 * u + 16, y + 7 * u, '7')
    return s


def ruler(t, num):
    s = Sheet(700, 260)
    x0, u, y = 60, 140, 150
    s.line(x0 - 20, y, x0 + 4 * u + 40, y, INK, 2.5)
    for i, ((a, b), v) in enumerate(zip(ALL[:5], RULER[:5], strict=True)):
        x = x0 + i * u
        c = ORANGE if i == 1 else BLUE
        s.line(x, y - 14, x, y + 14, c, 4)
        s.text(x, y + 36, num(v, 2) if i in (1, 2, 3) else num(round(v), 0), size=15)
        s.text(x, y + 62, f'({a}{t["sep"]}{b})', bold=True)
    s.text(x0 + u, y + 86, t['seed'], size=15)
    f = log(80) / log(RULER[1])
    for k in range(3):
        x = x0 + (f - k) * u
        s.dot(x, y, GREY, 11, '?')
        if k:
            s.path(f'M{x + u:.1f} {y - 18}Q{x + u / 2:.1f} {y - 62} {x + 8:.1f} {y - 24}', stroke=INK, width=2)
            s.arrow(x + 14, y - 30, x + 5, y - 17, INK)
    s.text(x0 + f * u + 10, y - 34, t['stranger'], at='start', bold=True)
    s.text(x0 + (f - 1) * u, 60, t['divide'])
    s.text(x0 + (f - 2) * u - 34, y - 34, t['nobody'], bold=True)
    return s


def seeds(t, num):
    s = Sheet(700, 230)
    for row, seed in enumerate((ALL[1], EVERY_SECOND[1])):
        y = 40 + row * 105
        for i, p in enumerate(ALL[1:5]):
            x = 30 + i * 168
            here = row == 0 or p in EVERY_SECOND
            pair = f'({p[0]}{t["sep"]}{p[1]})'
            if here:
                s.rect(x, y, 130, 46, ORANGE if p == seed else BLUE, INK, 1.5, r=6, opacity=.4 if p == seed else .2)
                s.text(x + 65, y + 30, pair, size=18, bold=True)
                if p == seed:
                    s.text(x + 65, y + 68, t['seed'], size=15)
            else:
                s.rect(x, y, 130, 46, 'none', GREY, 1.5, r=6)
                s.text(x + 65, y + 29, t['skipped'], size=15, italic=True)
    return s


def scale(t, num):
    s = Sheet(700, 330)
    u = 8
    for x, n in ((60, 1), (130, 6), (260, 35)):
        s.rect(x, 300 - n * u, n * u, n * u, BLUE, INK, 1, opacity=.35)
        for k in range(1, n):
            s.line(x + k * u, 300 - n * u, x + k * u, 300, '#fff', 1)
            s.line(x, 300 - k * u, x + n * u, 300 - k * u, '#fff', 1)
        s.text(x + n * u / 2, 322, f'{t["side"]} {n}')
    s.arrow(556, 160, 600, 160, INK)
    s.text(556, 140, t['next'], at='start', size=14)
    return s


def road(t, num):
    s = Sheet(700, 208)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (make, title) in enumerate(zip((floor, eight, ruler, seeds, scale, road), t['titles'], strict=True), 1):
        make(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
