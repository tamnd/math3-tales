"""The six pictures of A2 12.5, drawn from the labels, the way back and the test in sums.py."""
from math import sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import CHANGES, LONELY, U3, U4, V3, V4, label, mix, test

COPPER, GREEN = '#d98a5b', '#398d76'
PORTER = ('edmund', dict(coat='#5f7565', hair='#8c8c8c'))
TEXT = {
    'en': dict(
        lift='LIFT', factor='factor', edges='edges', label='label', must='must be', says='says', ok='a sheet', no='no sheet',
        road=[('A lonely label', 'six numbers, no sheet'), ('One plane', 'many sheets, one ratio'), ('The way back', 'tidy edges'),
              ('The sixth number', 'has no choice'), ('Three products', 'the relation of Plücker'), ('No common edge', 'two sheets stay two')],
        titles=['An open lift with a label on a string. The porter searches the shelf, the cat sits on top of it',
                'Three sheets in one plane with the factors 1, 1 and minus 2',
                'Two rows of four numbers and the label below them. The numbers 1, 3, 1, 2 go from the label into the edges, the sixth is compared',
                'Four dots joined in pairs in three ways, with the signs plus, minus, plus',
                'Two sheets with a common edge s like an open book, and the sheet of s and x plus y between them',
                'Six steps: a lonely label, one plane, the way back, the sixth number, three products, no common edge']),
    'vi': dict(
        lift='THANG MÁY', factor='số nhân', edges='cạnh', label='nhãn', must='phải là', says='ghi', ok='có tấm', no='không có tấm',
        road=[('Cái nhãn lẻ loi', 'sáu số, không có tấm'), ('Một mặt phẳng', 'nhiều tấm, một tỉ lệ'), ('Đường về', 'cạnh gọn gàng'),
              ('Con số thứ sáu', 'không được lựa chọn'), ('Ba phép nhân', 'hệ thức Plücker'), ('Không cạnh chung', 'hai tấm vẫn là hai')],
        titles=['Thang máy mở cửa, bên trong treo một cái nhãn. Bác gác kho lục giá, con mèo ngồi trên nóc giá',
                'Ba tấm trong cùng một mặt phẳng, với các số nhân 1, 1 và trừ 2',
                'Hai hàng bốn con số và cái nhãn bên dưới. Các số 1, 3, 1, 2 đi từ nhãn vào các cạnh, số thứ sáu thì đem so',
                'Bốn chấm nối thành hai cặp theo ba cách, với các dấu cộng, trừ, cộng',
                'Hai tấm chung cạnh s như cuốn sách mở, và tấm dựng trên s và x cộng y ở giữa',
                'Sáu bước: cái nhãn lẻ loi, một mặt phẳng, đường về, con số thứ sáu, ba phép nhân, không cạnh chung']),
}


def search(t, num):
    s = Sheet(700, 340)
    s.rect(0, 0, 700, 340, '#e9e6df')
    s.rect(0, 302, 700, 38, '#cfc8b8')
    s.rect(34, 50, 232, 254, '#4a4f55', INK, 3, 6)
    s.rect(46, 62, 208, 240, '#2f3338')
    s.rect(86, 18, 128, 28, SAND, INK, 1.5, 5)
    s.text(150, 38, t['lift'], bold=True, size=16)
    s.path('M150 64C146 88 154 104 150 128', stroke='#e3c982', width=3)
    s.poly([(58, 144), (74, 126), (226, 126), (242, 144), (242, 192), (58, 192)], '#fbf4df', INK, 2)
    s.dot(150, 137, '#2f3338', 5)
    s.text(150, 174, ', '.join(map(str, LONELY)), size=19, bold=True)
    s.rect(430, 104, 236, 200, '#a9773f', INK, 2, 3)
    for j in range(3):
        y = 116 + 62 * j
        s.rect(440, y, 216, 52, '#6f4a26')
        for i in range(5):
            if (i + j) % 4 != 3:
                s.poly([(452 + 40 * i, y + 52), (466 + 40 * i, y + 10), (480 + 40 * i, y + 10), (466 + 40 * i, y + 52)], COPPER, INK, 1.2, .9)
    s.add(kit.person(PORTER, 372, 322, 1.6, 1))
    s.add(kit.cat(560, 104, 1.2, look=-1))
    return s


def plane(t, num):
    """True shapes: a = (length of U, 0), and V by its scalar product with U."""
    s = Sheet(700, 340)
    uu, uv, vv = (sum(x * y for x, y in zip(a, b, strict=True)) for a, b in ((U3, U3), (U3, V3), (V3, V3)))
    unit = 30

    def flat(c, x0, y0):
        x, y = c[0] * sqrt(uu) + c[1] * uv / sqrt(uu), c[1] * sqrt(vv - uv * uv / uu)
        return x0 + unit * x, y0 - unit * y
    shown = (CHANGES[0], CHANGES[1], CHANGES[3])
    for k, ((c, d), x0, y0) in enumerate(zip(shown, (52, 240, 500), (220, 220, 146), strict=True)):
        det = c[0] * d[1] - c[1] * d[0]
        assert label(mix(c, U3, V3), mix(d, U3, V3)) == tuple(det * x for x in (1, 3, 6))
        o, a, b = flat((0, 0), x0, y0), flat(c, x0, y0), flat(d, x0, y0)
        end = flat((c[0] + d[0], c[1] + d[1]), x0, y0)
        s.poly([o, a, end, b], COPPER if det > 0 else BLUE, INK, 1.5, .55)
        s.arrow(*o, *a, ORANGE, 4, head=14)
        s.arrow(*o, *b, BLUE, 4, head=14)
        names = (('u', 'v'), ('u + v', 'v'), ('u + v', 'u − v'))[k]
        pos = ((a[0] + 14, a[1] + 6), (b[0] - 6, b[1] - 10)) if k == 0 else ((a[0] + 34, a[1] + 14), (b[0] - 12, b[1] - 10)) if k == 1 else ((a[0] - 4, a[1] - 12), (b[0] + 6, b[1] + 26))
        for (x, y), w in zip(pos, names, strict=True):
            s.text(x, y, w, size=17, bold=True)
        mid = (110, 330, 560)[k]
        s.text(mid, 300, f"{t['factor']} {num(det)}", bold=True, size=17)
        s.text(mid, 324, ', '.join(num(det * x) for x in (1, 3, 6)), size=16)
    return s


def sixth(t, num):
    s = Sheet(700, 330)
    places = ('12', '13', '14', '23', '24', '34')
    colours = {1: GREEN, 2: GREEN, 3: ORANGE, 4: ORANGE}
    for k, (p, last) in enumerate(((label(U4, V4), -5), (LONELY, 0))):
        x0 = 30 + 350 * k
        a, b, c, d = -p[3], -p[4], p[1], p[2]
        for i, (v, w) in enumerate(zip(p, places, strict=True)):
            s.text(x0 + 52 * i + 24, 26, w, GREY, size=14)
            s.cell(x0 + 52 * i, 34, 46, 40, num(v), colours.get(i, GREY if not i else BLUE), .35 if i else .15, bold=True)
        s.text(x0 + 153, 104, '↓', size=24, colour=GREY)
        rows = (((1, 0), (0, 1), (a, 3), (b, 4)), ((0, 0), (1, 1), (c, 1), (d, 2)))
        for j, row in enumerate(rows):
            for i, (v, source) in enumerate(row):
                s.cell(x0 + 50 + 52 * i, 120 + 46 * j, 46, 40, num(v), colours.get(source, GREY) if i > 1 else GREY, .35 if i > 1 else .12, bold=i > 1)
        need = a * d - b * c
        assert need == last
        plus = f"{num(a)} · {num(d)} − {num(b)} · {num(c)} = {num(need)}"
        s.text(x0 + 153, 244, f"{t['must']}  {plus}", size=16)
        s.text(x0 + 153, 270, f"{t['says']}  {num(p[5])}", size=16, colour=BLUE, bold=True)
        good = need == p[5]
        assert good == (test(p) == 0)
        s.text(x0 + 153, 306, t['ok'] if good else t['no'], bold=True, size=18, colour=GREEN if good else '#b5482e')
    s.line(350, 20, 350, 312, GREY, 1, '5 5')
    return s


def pairs(t, num):
    s = Sheet(700, 250)
    dots = {1: (0, 130), 2: (0, 0), 3: (130, 0), 4: (130, 130)}
    for k, (sign, one, two, words) in enumerate((('+', (1, 2), (3, 4), 'p₁₂ p₃₄'), ('−', (1, 3), (2, 4), 'p₁₃ p₂₄'), ('+', (1, 4), (2, 3), 'p₁₄ p₂₃'))):
        x0, y0 = 70 + 220 * k, 36
        for (a, b), colour in ((one, ORANGE), (two, BLUE)):
            s.line(x0 + dots[a][0], y0 + dots[a][1], x0 + dots[b][0], y0 + dots[b][1], colour, 7)
        for n, (x, y) in dots.items():
            s.dot(x0 + x, y0 + y, INK, 16, str(n))
        s.text(x0 - 42, y0 + 76, sign, size=34, bold=True)
        s.text(x0 + 65, 226, words, size=20, bold=True)
    return s


def book(t, num):
    s = Sheet(700, 330)
    x0, y0 = 200, 250

    def p(a, x, y):
        """The spine s goes to the right and a little back, x is flat to the front, y stands up."""
        return x0 + 250 * a - 105 * x, y0 - 40 * a + 48 * x - 150 * y
    s.poly([p(0, 0, 0), p(1, 0, 0), p(1, 0, 1), p(0, 0, 1)], BLUE, INK, 1.5, .28)
    s.poly([p(0, 0, 0), p(1, 0, 0), p(1, 1, 1), p(0, 1, 1)], ORANGE, INK, 1.8, .5)
    s.poly([p(0, 0, 0), p(1, 0, 0), p(1, 1, 0), p(0, 1, 0)], BLUE, INK, 1.5, .28)
    for a, b in ((p(0, 1, 0), p(0, 1, 1)), (p(0, 0, 1), p(0, 1, 1))):
        s.line(*a, *b, GREY, 1.5, '5 5')
    s.arrow(*p(0, 0, 0), *p(1, 0, 0), INK, 4.5, head=15)
    s.arrow(*p(0, 0, 0), *p(0, 1, 0), BLUE, 4, head=14)
    s.arrow(*p(0, 0, 0), *p(0, 0, 1), BLUE, 4, head=14)
    s.arrow(*p(0, 0, 0), *p(0, 1, 1), ORANGE, 4, head=14)
    for (x, y), w, dx, dy in ((p(1, 0, 0), 's', 16, 6), (p(0, 1, 0), 'x', -14, 8), (p(0, 0, 1), 'y', -6, -12), (p(0, 1, 1), 'x + y', -32, 4)):
        s.text(x + dx, y + dy, w, size=19, bold=True)
    for j, (w, c) in enumerate((('s ∧ x', BLUE), ('+ s ∧ y', BLUE), ('= s ∧ (x + y)', ORANGE))):
        s.text(510, 110 + 38 * j, w, size=21, bold=True, colour=c, at='start')
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'], w=200)
    return s


def draw(lang, t, num):
    for n, (title, one) in enumerate(zip(t['titles'], (search, plane, sixth, pairs, book, road), strict=True), 1):
        one(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
