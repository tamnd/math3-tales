"""The pictures of tale 3.2: the stick on the stair, five columns of crews, the cannonballs, the helmsman, two banks, one crew in four lists."""
from math import comb

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import BY_BANK, BY_TOP, LAYERS

TEXT = {
    'en': dict(
        titles=['A hockey stick on the stair from step 2 to step 7', 'The 35 crews in five columns, sorted by the highest number', 'Six layers of cannonballs',
                'One crew with three helmsmen, and one helmsman with fifteen pairs', 'The 35 crews as four rectangles', 'The crew 2, 3, 7 sorted in four ways'],
        step='step', line='line of place 2', place='place', top='highest:', layer='layer', crews='crews', first='crew first', rudder='helmsman first', pairs='15 pairs for the other seats',
        three='3 helmsmen for each crew', upper='Upper Bank', lower='Lower Bank', side='Side by side: the choices on the Lower Bank. Downwards: the choices on the Upper Bank.',
        four=[('Highest number: 7', 'in the column of 15 crews'), ('Who stays?', '1, 4, 5 and 6 stay on the quay'), ('Who holds the rudder?', 'three pairs of crew and helmsman'),
              ('Two banks', 'two Upper, one Lower Bank: 18 crews')]),
    'vi': dict(
        titles=['Cây gậy khúc côn cầu trên bậc thang, từ bậc 2 đến bậc 7', 'Ba mươi lăm đội trong năm cột, xếp theo số áo lớn nhất', 'Sáu lớp đạn đại bác',
                'Một đội với ba người cầm lái, và một người cầm lái với mười lăm cặp', 'Ba mươi lăm đội thành bốn hình chữ nhật', 'Đội gồm các số 2, 3 và 7, sắp theo bốn kiểu'],
        step='bậc', line='đường chéo của vị trí 2', place='vị trí', top='số lớn nhất:', layer='lớp', crews='đội', first='chọn đội trước', rudder='chọn người cầm lái trước', pairs='15 cặp cho hai chỗ còn lại',
        three='3 người cầm lái cho mỗi đội', upper='Bờ Trên', lower='Bờ Dưới', side='Chiều ngang: các cách chọn ở Bờ Dưới. Chiều dọc: các cách chọn ở Bờ Trên.',
        four=[('Số áo lớn nhất: 7', 'ở cột có 15 đội'), ('Ai ở lại?', '1, 4, 5 và 6 ở lại trên bến'), ('Ai cầm lái?', 'ba cặp gồm đội và người lái'),
              ('Hai bờ', 'hai người Bờ Trên, một người Bờ Dưới: 18 đội')]),
}


def place(n, k, x0=375, y0=26, dx=72, dy=42):
    return x0 + (k - n / 2) * dx, y0 + n * dy


def stick(t, num):
    s = Sheet(700, 376)
    a, b, c = place(2, 2), place(6, 2), place(7, 3)
    s.path(f'M{a[0] + 9} {a[1] - 12}L{b[0]} {b[1]}Q{b[0] - 10} {b[1] + 26} {b[0] + 14} {b[1] + 34}L{c[0]} {c[1]}', stroke=ORANGE, width=48, extra='stroke-linecap="round" stroke-linejoin="round" stroke-opacity=".28"')
    for n in range(8):
        x, y = place(n, 0)
        s.text(20, y + 6, f"{t['step']} {n}", at='start', size=15)
        for k in range(n + 1):
            x, y = place(n, k)
            under, blade = k == 2 and 2 <= n <= 6, (n, k) == (7, 3)
            s.rect(x - 29, y - 16, 58, 32, '#f3c9a3' if under else ORANGE if blade else SAND, ORANGE if under or blade else GREY, r=6)
            s.text(x, y + 6, comb(n, k), '#fff' if blade else INK, bold=under or blade)
    s.text(a[0] + 44, a[1] + 6, t['line'], ORANGE, 'start', 15)
    s.text(20, 368, t['place'], at='start', size=15)
    for k in range(8):
        s.text(place(7, k)[0], 368, k, size=15, bold=k == 3)
    return s


def columns(t, num):
    s = Sheet(700, 400)
    for i, (top, crews) in enumerate(BY_TOP.items()):
        x = 24 + 134 * i
        s.text(x + 56, 26, f"{t['top']} {top}", bold=True)
        for j, c in enumerate(crews):
            y = 40 + 21.5 * j
            s.rect(x, y, 112, 19, BLUE, r=3, opacity=.13)
            for m, r in enumerate(c):
                s.text(x + 28 + 28 * m, y + 15, r, bold=r == top, size=15)
        s.text(x + 56, 40 + 21.5 * len(crews) + 18, f"{len(crews)}", size=17, bold=True)
    return s


def balls(t, num):
    s = Sheet(700, 185)
    r, x = 8.5, 18
    for i, many in enumerate(LAYERS, 1):
        wide = 2 * r * i
        for row in range(i):
            for k in range(row + 1):
                s.dot(x + wide / 2 + (k - row / 2) * 2 * r, 128 - (i - 1 - row) * r * 1.74, '#5b6470', r - .6)
        s.text(x + wide / 2, 24, f"{t['layer']} {i}", size=15)
        s.text(x + wide / 2, 160, many, bold=True, size=18)
        x += wide + 59 - 3.4 * i
        s.text(x - 29.5 + 1.7 * i, 160, '+' if i < 6 else '=', size=18)
    s.text(x + 2, 160, sum(LAYERS), ORANGE, 'start', 18, bold=True)
    return s


def seats(s, x, y, crew, helm):
    s.path(f'M{x - 14} {y - 22}H{x + 124}Q{x + 114} {y + 22} {x + 88} {y + 22}H{x + 22}Q{x - 4} {y + 22} {x - 14} {y - 22}Z', SAND, GREY)
    for i, r in enumerate(crew):
        s.dot(x + 18 + 37 * i, y - 3, ORANGE if r == helm else BLUE, 14, r)


def rudder(t, num):
    s = Sheet(700, 300)
    s.text(20, 28, t['first'] + ': 35 · 3', at='start', bold=True)
    s.text(380, 28, t['rudder'] + ': 7 · 15', at='start', bold=True)
    s.line(350, 14, 350, 286, GREY, 1.5, '6 5')
    seats(s, 30, 150, (2, 3, 7), None)
    for i, h in enumerate((2, 3, 7)):
        y = 82 + 68 * i
        s.arrow(162, 150, 192, y, GREY, 2)
        seats(s, 210, y, (2, 3, 7), h)
    s.text(20, 288, t['three'], at='start', size=15)
    s.dot(405, 150, ORANGE, 18, 7)
    s.arrow(430, 150, 456, 150, GREY, 2)
    pairs = [(a, b) for a in range(1, 7) for b in range(a + 1, 7)]
    for i, (a, b) in enumerate(pairs):
        x, y = 468 + 76 * (i % 3), 58 + 39 * (i // 3)
        here = (a, b) == (2, 3)
        s.cell(x, y, 68, 32, f'{a}  {b}', ORANGE if here else BLUE, .45 if here else .15, bold=here)
    s.text(380, 288, t['pairs'], at='start', size=15)
    return s


def banks(t, num):
    s = Sheet(700, 278)
    x = 40
    for k, crews in BY_BANK.items():
        rows, cols = comb(4, k), comb(3, 3 - k)
        s.text(x, 24, f'{rows} · {cols} = {len(crews)}', at='start', bold=True)
        for c in crews:
            uppers = sorted({tuple(r for r in d if r <= 4) for d in crews})
            lowers = sorted({tuple(r for r in d if r > 4) for d in crews})
            a, b = uppers.index(tuple(r for r in c if r <= 4)), lowers.index(tuple(r for r in c if r > 4))
            s.rect(x + b * 62, 38 + a * 33, 57, 28, [GREY, BLUE, ORANGE, BLUE][k], r=4, opacity=.2)
            s.text(x + b * 62 + 28, 38 + a * 33 + 20, ' '.join(map(str, c)), size=15)
        x += max(cols * 62, 95) + 18
    s.text(350, 266, t['side'], size=15)
    return s


def four(t, num):
    s = Sheet(700, 300)
    s.line(350, 10, 350, 290, GREY, 1.5, '6 5')
    s.line(14, 150, 686, 150, GREY, 1.5, '6 5')
    for (x, y), (head, foot) in zip(((24, 0), (374, 0), (24, 150), (374, 150)), t['four'], strict=True):
        s.text(x, y + 28, head, at='start', bold=True)
        s.text(x, y + 132, foot, at='start', size=15)
    seats(s, 100, 78, (2, 3, 7), 7)
    seats(s, 390, 78, (2, 3, 7), None)
    for i, r in enumerate((1, 4, 5, 6)):
        s.dot(556 + 34 * i, 75, GREY, 14, r)
    for i, r in enumerate((2, 3, 7)):
        for j, q in enumerate((2, 3, 7)):
            s.dot(48 + 104 * i + 29 * j, 222, ORANGE if q == r else BLUE, 13, q)
    s.rect(390, 194, 130, 50, BLUE, opacity=.13)
    s.rect(540, 194, 130, 50, ORANGE, opacity=.13)
    for x, r, c in ((437, 2, BLUE), (473, 3, BLUE), (605, 7, ORANGE)):
        s.dot(x, 219, c, 14, r)
    return s


def draw(lang, t, num):
    for n, picture in enumerate((stick, columns, balls, rudder, banks, four), 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
