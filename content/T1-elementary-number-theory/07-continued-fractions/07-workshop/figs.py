"""The five pictures of the workshop of T1 7: a cut sheet, two strips, a wheel for the moon, a bracelet and three fields."""
from math import cos, pi, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import SHEET, beads, tower, wheel

GREEN, PLUM = '#398d76', '#9670b5'
TINTS = ('#dbe8f4', '#f6dfc4', '#d9ebe2', '#e9dff0', '#f4ecd8', '#ffffff')
TEXT = {
    'en': dict(
        length='297 mm', width='210 mm', first='first strip', second='second strip, turned', long='1', short='0.41', small='0.17',
        teeth='teeth', days='error in days', little='too little', much='too much', wheels=['1 tooth', '2 teeth', '3 teeth'], tiny='6, 6, 3, 3',
        new='5 teeth', sum='3 + 2 = 5 teeth, and',
        front='front', back='back', plus='1 m² more', eq='9 = 4 + 4 + 1', sides=['3 m', '2 m', '2 m'],
        titles=['A sheet cut into one square of 210 mm, two of 87, two of 36, two of 15 and some tiny ones',
                'A long strip with a small strip in its lower left corner. One slanting line runs through the upper right corners of both',
                'A chart with a middle line. The dot for one tooth is far above it, the dot for two teeth is below it, the dot for three teeth is a little above it. An open dot below the line stands for five teeth, the sum of two and three',
                'Two rings with six beads each. From the 8 at the top one reads 2, 1, 3, 1, 2 on both rings',
                'A square field of three by three metres, two fields of two by two metres, and a single square metre with a chair']),
    'vi': dict(
        length='297 mm', width='210 mm', first='dải thứ nhất', second='dải thứ hai, đã xoay', long='1', short='0,41', small='0,17',
        teeth='số răng', days='sai số (ngày)', little='còn thiếu', much='quá tay', wheels=['1 răng', '2 răng', '3 răng'], tiny='6, 6, 3, 3',
        new='5 răng', sum='3 + 2 = 5 răng, và',
        front='mặt trước', back='mặt sau', plus='thêm 1 m²', eq='9 = 4 + 4 + 1', sides=['3 m', '2 m', '2 m'],
        titles=['Tờ giấy cắt thành một hình vuông cạnh 210 mm, hai hình cạnh 87, hai hình cạnh 36, hai hình cạnh 15 và vài hình tí hon',
                'Một dải dài, ở góc dưới bên trái có một dải nhỏ. Một đường chéo đi qua góc trên bên phải của cả hai',
                'Biểu đồ có một vạch ở giữa. Chấm của bánh 1 răng nằm cao phía trên, chấm của bánh 2 răng nằm dưới, chấm của bánh 3 răng nằm hơi cao hơn vạch. Chấm rỗng nằm dưới vạch là bánh 5 răng, tổng của bánh 2 răng và bánh 3 răng',
                'Hai chiếc vòng, mỗi chiếc sáu hạt. Từ hạt 8 ở trên cùng, cả hai vòng đều đọc là 2, 1, 3, 1, 2',
                'Thửa ruộng vuông ba nhân ba mét, hai thửa hai nhân hai mét, và một mét vuông lẻ có chiếc ghế']),
}


def cut(t, num):
    s, k, x, y = Sheet(700, 506), 2, 72, 54
    w, h = SHEET
    for n, (many, tint) in enumerate(zip(tower(*SHEET), TINTS, strict=True)):
        side = min(w, h)
        for _ in range(many):
            s.rect(x, y, side * k, side * k, tint, INK, 2 if n < 4 else 1)
            if side > 10:
                s.text(x + side * k / 2, y + side * k / 2 + (12 if n < 2 else 6), side, size=(40, 28, 20, 14)[n], bold=n < 2)
            if w >= h:
                x, w = x + side * k, w - side
            else:
                y, h = y + side * k, h - side
    s.line(660, 471, 660, 482, INK, 1.5)
    s.text(666, 498, t['tiny'], size=14, at='end')
    s.line(72, 38, 72 + 297 * k, 38, GREY, 1.5)
    s.text(72 + 297, 26, t['length'], size=16)
    s.text(36, 54 + 210, t['width'], size=16)
    return s


def strips(t, num):
    s, r, x, y, k = Sheet(700, 320), sqrt(2) - 1, 50, 278, 600
    s.rect(x, y - r * k, k, r * k, TINTS[0], BLUE, 2.5)
    s.rect(x, y - r * r * k, r * k, r * r * k, TINTS[1], ORANGE, 2.5)
    s.line(x, y, x + k, y - r * k, INK, 2, dash='8 6')
    s.dot(x, y, INK, 5)
    s.dot(x + k, y - r * k, INK, 5)
    s.dot(x + r * k, y - r * r * k, INK, 5)
    s.text(x + 20, y - r * k + 30, t['first'], BLUE, 'start', bold=True)
    s.text(x + r * k + 14, y - 40, t['second'], ORANGE, 'start', bold=True)
    s.text(x + k / 2, y - r * k - 9, t['long'], BLUE, size=18, bold=True)
    s.text(x + k + 10, y - r * k / 2 + 6, t['short'], BLUE, 'start', bold=True)
    s.text(x + r * k / 2, y + 24, t['short'], ORANGE, bold=True)
    s.text(x - 8, y - r * r * k / 2 + 6, t['small'], ORANGE, 'end', bold=True)
    return s


def moon(t, num):
    s, x0, y0, kx, ky = Sheet(700, 330), 74, 160, 9.9, 10.5
    s.rect(x0, y0 - 12 * ky, 60 * kx, 12 * ky, TINTS[0], None, opacity=0.6)
    s.rect(x0, y0, 60 * kx, 12 * ky, TINTS[1], None, opacity=0.6)
    for v in (-10, -5, 5, 10):
        s.line(x0, y0 - v * ky, x0 + 60 * kx, y0 - v * ky, '#ffffff', 1.5)
        s.text(x0 - 10, y0 - v * ky + 5, num(v, sign=True), at='end', size=15)
    s.line(x0, y0, x0 + 60 * kx, y0, INK, 2.5)
    s.text(x0 - 10, y0 + 5, 0, at='end', size=15)
    for q in range(10, 61, 10):
        s.text(x0 + q * kx, y0 + 12 * ky + 22, q, size=15)
    s.text(x0 + 35 * kx, y0 + 12 * ky + 38, t['teeth'], size=15)
    s.text(x0, 22, t['days'], at='start', size=15)
    s.text(x0 + 60 * kx - 12, y0 - 90, t['little'], BLUE, 'end', size=18, bold=True)
    s.text(x0 + 60 * kx - 12, y0 + 100, t['much'], ORANGE, 'end', size=18, bold=True)
    for q, words in zip((1, 2, 3), t['wheels'], strict=True):
        e = wheel(q)[1]
        x, y = x0 + q * kx, y0 - e * ky
        s.line(x, y0, x, y, BLUE if e > 0 else ORANGE, 2)
        s.dot(x, y, BLUE if e > 0 else ORANGE, 6)
        s.text(x + 14, y + 5, f'{words}: {num(round(e, 2), sign=True)}', at='start', size=16)
    e = wheel(5)[1]
    x, y = x0 + 5 * kx, y0 - e * ky
    s.dot(x, y, '#ffffff', 6)
    s.ring(x, y, 6, 6, ORANGE, 2.5, dash='')
    s.text(x + 14, y + 5, f"{t['new']}: {num(round(e, 2), sign=True)}", ORANGE, 'start', size=16, bold=True)
    s.text(x0 + 24 * kx, y0 + 74, t['sum'], ORANGE, 'start', size=16)
    s.text(x0 + 24 * kx, y0 + 95, f"{num(3.09, sign=True)} {num(-7.78, sign=True)} = {num(-4.69, sign=True)}", ORANGE, 'start', size=16)
    return s


def rings(t, num):
    s, row = Sheet(700, 350), beads(19)
    row = row[-1:] + row[:-1]
    for side, (cx, words) in enumerate(((180, t['front']), (520, t['back']))):
        s.ring(cx, 206, 96, 96, GREY, 3, dash='')
        s.line(cx, 40, cx, 92, INK, 3)
        s.poly([(cx - 42, 12), (cx + 42, 12), (cx + 42, 46), (cx - 42, 46)], SAND, INK, 2)
        s.text(cx, 36, '4', size=22, bold=True)
        for i, a in enumerate(row):
            turn = 2 * pi * i / 6 * (-1 if side else 1) - pi / 2
            x, y = cx + 96 * cos(turn), 206 + 96 * sin(turn)
            s.dot(x, y, ORANGE if i == 0 else {1: BLUE, 2: GREEN, 3: PLUM}[a], 27 if i == 0 else 21)
            s.text(x, y + 8, a, '#ffffff', size=22, bold=True)
        s.text(cx, 212, words, size=17, italic=True)
    s.text(350, 34, '√19', size=26, bold=True)
    return s


def fields(t, num):
    s, k, base = Sheet(700, 300), 62, 236
    def field(x, n, tint):
        s.rect(x, base - n * k, n * k, n * k, tint, INK, 2.5)
        for i in range(1, n):
            s.line(x + i * k, base - n * k, x + i * k, base, GREY, 1, dash='4 5')
            s.line(x, base - i * k, x + n * k, base - i * k, GREY, 1, dash='4 5')
    field(30, 3, TINTS[2])
    s.text(232, base - 80, '=', size=30, bold=True)
    field(258, 2, TINTS[4])
    s.text(400, base - 50, '+', size=30, bold=True)
    field(420, 2, TINTS[4])
    s.text(566, base - 22, '+', size=30, bold=True)
    field(594, 1, TINTS[1])
    s.path(f'M614 {base - 48} V{base - 8} M614 {base - 26} H636 V{base - 8}', 'none', INK, 4)
    for x, n, words in zip((30, 258, 420), (3, 2, 2), t['sides'], strict=True):
        s.text(x + n * k / 2, base + 24, words)
    s.text(625, base + 24, t['plus'], ORANGE, bold=True)
    s.text(458, 40, t['eq'], size=24, bold=True)
    s.line(30, base, 690, base, PALE, 1)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((cut, strips, moon, rings, fields), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
