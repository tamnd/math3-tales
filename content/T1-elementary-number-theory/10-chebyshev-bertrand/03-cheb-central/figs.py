"""The six pictures of T1 10.3, drawn from the row, the floors and the exponents in sums.py."""
from math import comb

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import LARGE, PRIMES, SMALL, factors

LIGHT, STONE = '#f6c945', '#e9e4d8'
TEXT = {
    'en': dict(
        sep=',',
        lamps='lamps that burn', up='upstairs', down='downstairs', n='n', m='m', end='end', two='up to 2n',
        in_it='in it, as many times as the lamp says', out='not in it', zone=['power at most 2n', 'once or not at all', 'not in it', 'in it, exactly once'],
        marks=['1', '√2n', '2n/3', 'n', '2n'], left='Its size', right='Its primes', mid='the number in the middle',
        a=['at least 4ⁿ/(2n)', 'less than 4ⁿ'], b=['n to 2n: each once', '2n/3 to n: none', 'powers: at most 2n'],
        titles=['Bars for the 21 numbers of row 20. The largest is 184,756 in the middle',
                'A house with the numbers 1 to 20 upstairs and twice 1 to 10 downstairs. 11, 13, 17 and 19 are orange',
                'Two equal roads with whole pieces and an end each, and below them the two ends together',
                'A row of lamps for the primes up to 60 with the exponents in the binomial coefficient of 60 and 30',
                'A road with four parts: up to the root of 2n, up to 2n/3, up to n, up to 2n',
                'A number with its size on the left and its primes on the right']),
    'vi': dict(
        sep='\u2009',
        lamps='số đèn sáng', up='tầng trên', down='tầng dưới', n='n', m='m', end='thừa', two='đến 2n',
        in_it='có mặt, số lần ghi trong đèn', out='không có mặt', zone=['lũy thừa không quá 2n', 'một lần hoặc vắng', 'vắng mặt', 'có mặt đúng một lần'],
        marks=['1', '√2n', '2n/3', 'n', '2n'], left='Độ lớn', right='Các số nguyên tố', mid='số ở giữa',
        a=['ít nhất 4ⁿ/(2n)', 'nhỏ hơn 4ⁿ'], b=['n đến 2n: mỗi số một lần', '2n/3 đến n: không có', 'lũy thừa: không quá 2n'],
        titles=['Các cột của 21 số ở hàng 20. Số lớn nhất là 184 756 ở giữa',
                'Tòa lầu có các số 1 đến 20 ở tầng trên và hai lần 1 đến 10 ở tầng dưới. Các số 11, 13, 17 và 19 tô cam',
                'Hai con đường bằng nhau có các khúc trọn và một mẩu thừa, bên dưới là hai mẩu thừa ghép lại',
                'Một hàng đèn cho các số nguyên tố đến 60, ghi số mũ trong hệ số nhị thức của 60 và 30',
                'Con đường chia bốn khúc: đến căn của 2n, đến 2n/3, đến n, đến 2n',
                'Một con số, bên trái là độ lớn, bên phải là các số nguyên tố']),
}


def row(t, num):
    s = Sheet(700, 330)
    top = comb(2 * SMALL, SMALL)
    for k in range(2 * SMALL + 1):
        c, x = comb(2 * SMALL, k), 24 + 31 * k
        h = 230 * c / top
        s.rect(x, 270 - h, 26, max(h, 1), ORANGE if k == SMALL else BLUE, opacity=.9)
        s.text(x + 13, 290, k, size=14, bold=k == SMALL)
    s.line(16, 270, 684, 270, INK, 2)
    s.text(347, 28, f'{top:,}'.replace(',', t['sep']), size=18, bold=True)
    s.text(347, 318, t['lamps'], size=15)
    return s


def floors(t, num):
    s = Sheet(700, 372)
    s.poly([(20, 92), (350, 14), (680, 92)], fill='#cfc8b6', stroke=INK)
    s.rect(40, 92, 620, 132, STONE, INK, 2)
    s.rect(40, 224, 310, 118, '#fff', INK, 2)
    s.rect(350, 224, 310, 118, '#fff', INK, 2)
    s.text(350, 72, t['up'], size=16, bold=True)

    def number(m, x, y):
        fill, op = (ORANGE, .65) if m > SMALL and m in PRIMES else (BLUE, .4) if m % 7 == 0 else (PALE, .55)
        s.cell(x, y, 46, 40, m, fill, op, bold=op != .55)
    for m in range(1, 21):
        i, j = divmod(m - 1, 10)
        number(m, 62 + 58 * j, 112 + 54 * i)
        if m == 15:
            s.add(f'<rect x="{59 + 58 * j}" y="{109 + 54 * i}" width="52" height="46" rx="8" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="5 4"/>')
    for x0 in (40, 350):
        for m in range(1, 11):
            i, j = divmod(m - 1, 5)
            number(m, x0 + 14 + 58 * j, 236 + 50 * i)
    s.text(350, 363, t['down'], size=16, bold=True)
    return s


def ends(t, num):
    s, m, q, e, u = Sheet(700, 270), 78, 3, 60, 32
    for i in range(2):
        x0 = u + i * (q * m + e)
        for k in range(q):
            s.rect(x0 + k * m, 62, m - 3, 36, BLUE, r=3, opacity=.75)
            s.text(x0 + k * m + m / 2 - 1, 86, t['m'], '#fff', size=16, bold=True)
        s.rect(x0 + q * m, 62, e - 3, 36, ORANGE, r=3, opacity=.8)
        s.text(x0 + q * m + e / 2 - 1, 86, t['end'], size=14, bold=True)
        s.size(x0, 126, x0 + q * m + e - 3, 126, t['n'], gap=18)
    x = 250
    s.arrow(u + q * m + 30, 104, x + 24, 186, GREY, 1.5)
    s.arrow(u + 2 * q * m + e + 26, 104, x + e + 38, 186, GREY, 1.5)
    s.rect(x, 192, e - 1, 36, ORANGE, r=3, opacity=.8)
    s.rect(x + e, 192, e - 1, 36, ORANGE, r=3, opacity=.8)
    s.rect(x, 192, m, 36, 'none', INK, 2.5, 3)
    s.text(x + m / 2, 250, t['m'], size=16, bold=True)
    s.text(350, 34, t['two'], size=16, bold=True)
    return s


def lamps(t, num):
    s, big = Sheet(700, 260), factors(LARGE)
    for i, p in enumerate(q for q in PRIMES if q <= 2 * LARGE):
        x, k = 34 + 39 * i, big.get(p, 0)
        if p in (23, 29):
            s.rect(x - 19.6, 34, 39.2, 142, BLUE, opacity=.16)
        if p > LARGE:
            s.rect(x - 19.6, 34, 39.2, 142, ORANGE, opacity=.16)
        s.line(x, 96, x, 140, INK, 3)
        s.dot(x, 78, LIGHT if k else '#fff', 17)
        s.add(f'<circle cx="{x}" cy="78" r="17" fill="none" stroke="{INK}" stroke-width="2"/>')
        if k:
            s.text(x, 84, k, size=17, bold=True)
        s.text(x, 164, p, size=16, bold=p > LARGE)
    s.line(14, 140, 686, 140, INK, 2)
    s.text(365, 24, t['zone'][2], size=15)
    s.text(541, 24, t['zone'][3], size=15)
    for x, k, key in ((90, '4', 'in_it'), (470, '', 'out')):
        s.dot(x, 218, LIGHT if k else '#fff', 15)
        s.add(f'<circle cx="{x}" cy="218" r="15" fill="none" stroke="{INK}" stroke-width="2"/>')
        s.text(x, 224, k, size=16, bold=True)
        s.text(x + 26, 223, t[key], at='start', size=15)
    return s


def parts(t, num):
    s = Sheet(700, 230)
    xs = (30, 160, 243, 350, 670)
    fills = ((BLUE, .35), (BLUE, .15), (SAND, .45), (ORANGE, .55))
    for i, (fill, op) in enumerate(fills):
        s.rect(xs[i], 92, xs[i + 1] - xs[i], 46, fill, opacity=op)
    s.line(30, 138, 670, 138, INK, 2.5)
    for i, x in enumerate(xs):
        s.line(x, 84, x, 146, INK, 2, '5 4' if i == 1 else '')
        s.text(x, 168, t['marks'][i], size=16, bold=True)
    for i, (x, y) in enumerate(((95, 40), (201, 206), (296, 66), (510, 66))):
        s.text(x, y, t['zone'][i], size=15)
    s.line(95, 48, 95, 88, GREY, 1.5)
    s.line(201, 190, 201, 142, GREY, 1.5)
    s.line(296, 72, 296, 88, GREY, 1.5)
    s.line(510, 72, 510, 88, GREY, 1.5)
    return s


def sides(t, num):
    s = Sheet(700, 250)
    s.rect(250, 84, 200, 74, SAND, INK, 2, 8, .5)
    s.text(350, 116, t['mid'], size=15)
    s.text(350, 144, f'{comb(2 * SMALL, SMALL):,}'.replace(',', t['sep']), size=20, bold=True)
    s.text(110, 36, t['left'], size=18, bold=True)
    s.text(578, 36, t['right'], size=18, bold=True)
    for i, w in enumerate(t['a']):
        s.rect(20, 66 + 64 * i, 180, 44, BLUE, r=6, opacity=.18)
        s.text(110, 93 + 64 * i, w, size=16)
        s.arrow(204, 88 + 64 * i, 244, 106 + 30 * i, GREY, 2)
    for i, w in enumerate(t['b']):
        s.rect(488, 56 + 56 * i, 200, 42, ORANGE, r=6, opacity=.22)
        s.text(588, 82 + 56 * i, w, size=15)
        s.arrow(484, 77 + 56 * i, 456, 100 + 21 * i, GREY, 2)
    s.add(kit.cat(350, 232, .7))
    s.line(240, 233, 460, 233, INK, 2)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((row, floors, ends, lamps, parts, sides), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
