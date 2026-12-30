"""The seven pictures of T1 10.2, drawn from the gate, the marks and the carries in sums.py."""
from math import comb

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import DIGITS, carries, digits, layers, v

GOLD, STONE = '#b98a17', '#e9e4d8'
TEXT = {
    'en': dict(
        washed='washed away', every=['each 2nd stone', 'each 4th stone', 'each 8th stone', 'each 16th stone'], row='row',
        five='one five', two='two fives', none='no five', piece='piece', kept='kept', gives='gives', total='together',
        carry='carry', nothing='nothing is carried', three='three carries', odd='30,045,015 is odd', even='56 = 2 · 2 · 2 · 7',
        rows=['row 0', 'row 8', 'row 16', 'row 31'], cell='3 and 5: 56', is_odd='odd', is_even='even',
        road=[('The zeros', 'a two meets a five'), ('Exponent', 'products add it'), ('Marks in rows', 'n/p + n/p² + n/p³'),
              ('Pieces of n', 'n less its digit sum'), ('A choice', 'only digit sums stay'), ('Carries', 'one carry, one p')],
        titles=['An arch with the 158 digits of the number in five rows. The end of the last row is washed away',
                'The stones 1 to 30 with one to four marks above the even stones, in rows of 15, 7, 3 and 1',
                'A table of the numbers 1 to 100. The multiples of 5 are blue, and 25, 50, 75 and 100 are orange',
                'Four bars of length 16, 8, 4 and 2. Each is cut into halves, and a piece of length 1 stays over',
                'Two additions in base 2: 01010 plus 10100 without a carry, and 0101 plus 0011 with three carries',
                'A triangle of 32 rows in which the odd binomial coefficients are blue. It consists of smaller copies of itself',
                'Six steps: the zeros, the exponent, marks in rows, pieces, a choice, carries']),
    'vi': dict(
        washed='mưa rửa trôi', every=['cứ 2 mốc', 'cứ 4 mốc', 'cứ 8 mốc', 'cứ 16 mốc'], row='hàng',
        five='một thừa số 5', two='hai thừa số 5', none='không có', piece='mảnh', kept='giữ lại', gives='góp', total='cộng lại',
        carry='nhớ', nothing='cộng không nhớ', three='nhớ ba lần', odd='30 045 015 là số lẻ', even='56 = 2 · 2 · 2 · 7',
        rows=['hàng 0', 'hàng 8', 'hàng 16', 'hàng 31'], cell='3 và 5: 56', is_odd='số lẻ', is_even='số chẵn',
        road=[('Các chữ số 0', 'số 2 gặp số 5'), ('Số mũ', 'nhân thì cộng số mũ'), ('Đếm theo hàng', 'n/p + n/p² + n/p³'),
              ('Các mảnh của n', 'n trừ tổng chữ số'), ('Một cách chọn', 'chỉ còn tổng chữ số'), ('Số lần nhớ', 'mỗi lần nhớ, một p')],
        titles=['Vòm cổng có 158 chữ số xếp năm hàng. Khúc cuối của hàng dưới cùng đã bị rửa trôi',
                'Các mốc 1 đến 30, trên các mốc chẵn có từ một đến bốn dấu, thành các hàng 15, 7, 3 và 1 dấu',
                'Bảng các số từ 1 đến 100. Bội của 5 tô xanh, còn 25, 50, 75 và 100 tô cam',
                'Bốn thanh dài 16, 8, 4 và 2. Mỗi thanh cắt đôi dần, cuối cùng còn một mẩu dài 1',
                'Hai phép cộng trong cơ số 2: 01010 cộng 10100 không nhớ, 0101 cộng 0011 nhớ ba lần',
                'Tam giác 32 hàng, các hệ số nhị thức lẻ tô xanh. Tam giác ghép bằng những bản nhỏ của chính nó',
                'Sáu bước: các chữ số 0, số mũ, đếm theo hàng, các mảnh, một cách chọn, số lần nhớ']),
}


def gate(t, num):
    s = Sheet(700, 372)
    s.path('M34 356V120Q34 22 350 22Q666 22 666 120V356H576V236H124V356Z', STONE, INK, 2.5)
    for i in range(5):
        for j, d in enumerate(DIGITS[32 * i:32 * i + 32]):
            x, y = 71 + 18 * j, 92 + 30 * i
            if 32 * i + j < len(DIGITS) - 24:
                s.text(x, y, d, size=17)
    s.path('M172 200Q186 193 206 198T262 197T330 200T402 196T470 200T540 196T600 199Q622 200 624 212Q622 224 600 222T520 225T440 221T350 225T270 221T200 224Q170 222 172 200Z', '#d3ccba', GREY, 1)
    s.text(395, 260, t['washed'], size=15)
    s.add(kit.person('oliver', 210, 352, .8, 1, 58), kit.cat(470, 352, .75))
    s.rect(246, 326, 30, 26, '#d8d2c2', INK, 1.5, 3)
    s.rect(248, 326, 26, 7, '#f2c230')
    s.line(100, 354, 600, 354, INK, 2)
    return s


def marks(t, num):
    s = Sheet(700, 250)
    c = (BLUE, ORANGE, GREY, INK)
    for m in range(1, 31):
        x = 12 + 17.7 * m
        s.text(x, 226, m, size=14, bold=m % 2 == 0)
        for k in range(v(2, m)):
            s.rect(x - 7, 176 - 42 * k, 14, 26, c[k], r=3)
    s.line(18, 206, 554, 206, INK, 2)
    for k, count in enumerate(layers(2, 30)):
        y = 195 - 42 * k
        s.text(584, y, count, at='end', size=17, bold=True)
        s.text(592, y, t['every'][k], at='start', size=14)
    return s


def grid(t, num):
    s = Sheet(700, 392)
    for m in range(1, 101):
        i, j = divmod(m - 1, 10)
        k = v(5, m)
        s.cell(24 + 47 * j, 12 + 37 * i, 43, 33, m, (PALE, BLUE, ORANGE)[k], (.45, .3, .55)[k], bold=k > 0)
    for i, key in enumerate(('five', 'two', 'none')):
        s.cell(522, 60 + 52 * i, 43, 33, (5, 25, 1)[i], (BLUE, ORANGE, PALE)[i], (.3, .55, .45)[i], bold=i < 2)
        s.text(576, 82 + 52 * i, t[key], at='start', size=15)
    s.text(522, 250, '20 + 4 = 24', at='start', size=18, bold=True)
    return s


def pieces(t, num):
    s, u = Sheet(700, 300), 27
    for i, n in enumerate((16, 8, 4, 2)):
        y, x, w, k = 46 + 58 * i, 82, n // 2, 0
        s.text(60, y + 25, n, size=18, bold=True)
        while w:
            s.rect(x, y, w * u - 3, 38, (BLUE, ORANGE, GREY, INK)[k], r=4, opacity=.85)
            s.text(x + w * u / 2 - 1, y + 25, w, '#fff', size=16, bold=True)
            x, w, k = x + w * u, w // 2, k + 1
        s.rect(x + 1, y + 1, u - 5, 36, '#fff', INK, 1.5, 4)
        s.text(x + u / 2 - 1, y + 25, 1, size=16)
        s.text(x + u + 12, y + 25, f"{t['gives']} {n} \u2212 1 = {n - 1}", at='start', size=16)
    s.text(60, 30, t['piece'], size=15)
    s.rect(540, 232, 22, 26, '#fff', INK, 1.5, 4)
    s.text(572, 251, t['kept'], at='start', size=15)
    s.text(350, 288, '15 + 7 + 3 + 1 = 30 \u2212 4 = 26', size=17, bold=True)
    return s


def additions(t, num):
    s = Sheet(700, 290)
    for x0, (m, n), width, head, foot in ((40, (10, 20), 5, 'nothing', 'odd'), (400, (5, 3), 4, 'three', 'even')):
        w, sent = 46, carries(m, n, 2)
        right = x0 + 262
        s.text(x0 + 145, 30, t[head], size=17, bold=True)
        for r, value in enumerate((m, n, m + n)):
            y = 84 + 54 * r + (12 if r == 2 else 0)
            for k, d in enumerate((digits(value, 2) + [0] * 6)[:width]):
                s.cell(right - w * (k + 1), y, w - 5, 42, d, BLUE if d else PALE, .3 if d else .5, bold=bool(d))
            s.text(x0 + 6, y + 28, value, size=18)
        s.line(x0 - 8, 194, right, 194, INK, 2)
        for k in sent:
            x = right - w * (k + 1) + 20
            s.arrow(x, 76, x - w + 6, 76, ORANGE, 2.5, head=9)
            s.text(x - w / 2 + 2, 66, 1, size=15, bold=True)
        if sent:
            s.text(right - 8, 66, t['carry'], at='start', size=14)
        s.text(x0 + 145, 276, t[foot], size=17)
    return s


def triangle(t, num):
    s, a, h = Sheet(700, 440), 15, 13
    for n in range(32):
        for k in range(n + 1):
            x, y = 330 + (k - n / 2) * a, 12 + h * n
            s.rect(x - a / 2 + .7, y, a - 1.4, h - 1.4, BLUE if comb(n, k) % 2 else PALE, r=2)
    for n, w in zip((0, 8, 16, 31), t['rows'], strict=True):
        s.text(330 - n / 2 * a - 16, 23 + h * n, w, at='end', size=14)
    x, y = 330 - a, 12 + h * 8
    s.rect(x - a / 2 - 1, y - 2, a + 2, h + 2, 'none', ORANGE, 3, 3)
    s.line(x + a / 2 + 2, y + 5, 430, y + 5, ORANGE, 1.5)
    s.text(437, y + 10, t['cell'], at='start', size=15)
    s.rect(560, 60, 18, 16, BLUE, r=2)
    s.text(588, 74, t['is_odd'], at='start', size=15)
    s.rect(560, 90, 18, 16, PALE, r=2)
    s.text(588, 104, t['is_even'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((gate, marks, grid, pieces, additions, triangle, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
