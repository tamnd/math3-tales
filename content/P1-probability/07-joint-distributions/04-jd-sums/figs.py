"""The six pictures of P1 7.4, drawn from the two kites and the flat pulls in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import BLUE as SMALL
from sums import RED, roof

TEXT = {
    'en': dict(
        plate='3 kilograms', red='red kite', blue='blue kite', pull='pull X of the red kite', other='pull Y', marked=['the diagonal', 'with the sum 3'], add='0.15 + 0.12 + 0.04 = 0.31',
        rows=['red kite, forward', 'blue kite, backward', 'multiply'], total='add: 0.31', chance='chance', kilo='pull',
        square='thickness 1 everywhere', roof='density of the sum S', half=['the sum is at most', 'a half: area 1/8'], flat='Oliver: flat',
        ways=['same wind', 'opposite winds', 'separate winds'], rule=['Y = X', 'Y = 1 − X', 'independent'], law='the sum S', always='always 1',
        road=[('Two kites', 'one hook'), ('A diagonal', 'all ways to the sum 3'), ('Two strips', 'convolution'),
              ('Flat and flat', 'a roof'), ('Other winds', 'other sums'), ('Poisson, Poisson', 'stay in the family')],
        titles=['A harbour wall with a hook and a plate, 3 kilograms. A red kite and a higher blue kite hang on it. Oliver points up, Alice holds her head',
                'A table of twelve cells. The three cells with the sum 3 are marked: 0.15, 0.12 and 0.04',
                'Two paper strips. The upper one holds 0.1, 0.2, 0.4, 0.3 for the pulls 0 to 3, the lower one 0.2, 0.3, 0.5 for the pulls 2, 1, 0. Below are the products 0.04, 0.12, 0.15',
                'On the left a square with slanted lines and a marked corner triangle. On the right the roof from 0 over 1 to 2 and a flat dashed line at one half',
                'Three squares with the pairs: a rising diagonal, a falling diagonal, and the full square. Below them the laws of the sum: flat, a single peak at 1, a roof',
                'Six steps: two kites, a diagonal, two strips, flat and flat, other winds, Poisson and Poisson']),
    'vi': dict(
        plate='3 kilôgam', red='diều đỏ', blue='diều xanh', pull='sức kéo X của diều đỏ', other='sức kéo Y', marked=['đường chéo', 'có tổng là 3'], add='0,15 + 0,12 + 0,04 = 0,31',
        rows=['diều đỏ, viết xuôi', 'diều xanh, viết ngược', 'nhân'], total='cộng: 0,31', chance='xác suất', kilo='sức kéo',
        square='chỗ nào cũng dày 1', roof='hàm mật độ của tổng S', half=['tổng nhiều nhất là', 'một nửa: diện tích 1/8'], flat='Oliver: phẳng',
        ways=['cùng một ngọn gió', 'hai ngọn gió ngược', 'hai ngọn gió riêng'], rule=['Y = X', 'Y = 1 − X', 'độc lập'], law='tổng S', always='luôn bằng 1',
        road=[('Hai con diều', 'một cái móc'), ('Một đường chéo', 'mọi cách có tổng 3'), ('Hai băng giấy', 'tích chập'),
              ('Phẳng cộng phẳng', 'mái nhà'), ('Gió khác', 'tổng khác'), ('Poisson, Poisson', 'vẫn trong họ')],
        titles=['Bức tường bến cảng có cái móc và tấm biển 3 kilôgam. Con diều đỏ và con diều xanh bay cao hơn cùng buộc vào móc. Oliver và Alice đứng nhìn lên',
                'Bảng mười hai ô. Ba ô có tổng là 3 được đánh dấu: 0,15; 0,12 và 0,04',
                'Hai băng giấy. Băng trên ghi 0,1; 0,2; 0,4; 0,3 cho sức kéo 0 đến 3, băng dưới ghi 0,2; 0,3; 0,5 cho sức kéo 2, 1, 0. Bên dưới là các tích 0,04; 0,12; 0,15',
                'Bên trái là hình vuông có các đường nghiêng và một tam giác ở góc được tô. Bên phải là mái nhà từ 0 qua 1 đến 2 và một đường ngang nét đứt ở độ cao một nửa',
                'Ba hình vuông của cặp số: đường chéo đi lên, đường chéo đi xuống, và cả hình vuông. Bên dưới là phân phối của tổng: phẳng, chỉ một giá trị 1, và mái nhà',
                'Sáu bước: hai con diều, một đường chéo, hai băng giấy, phẳng cộng phẳng, gió khác, Poisson cộng Poisson']),
}
CRIMSON = '#c8452f'


def kite(s, x, y, c, size=30, side=1):
    s.poly([(x, y - size), (x + size * .7, y - size * .2), (x, y + size), (x - size * .7, y - size * .2)], c, INK, 1.5, .95)
    s.line(x, y - size, x, y + size, INK, 1)
    s.line(x - size * .7, y - size * .2, x + size * .7, y - size * .2, INK, 1)
    s.path(f'M{x + side * size * .7:.0f} {y - size * .2:.0f}q{18 * side} -10 {26 * side} 4t{24 * side} 6', stroke=INK, width=1.5)


def hook(t, num):
    s = Sheet(700, 350)
    s.rect(0, 0, 700, 350, '#e9f0f5')
    s.path('M0 276H470V350H0z', fill='#5d93c6')
    for y in (296, 322):
        s.path(f'M10 {y}' + 'q14 -9 28 0' + 't28 0' * 14, stroke='#fff', width=2.5)
    s.rect(440, 170, 260, 180, '#c3b8a8', INK, 2)
    for y in (206, 242, 278, 314):
        s.line(440, y, 700, y, '#a89c8b', 1.5)
    for k, y in enumerate((170, 206, 242, 278, 314)):
        for x in range(470 + 26 * (k % 2), 700, 52):
            s.line(x, y, x, y + 36, '#a89c8b', 1.5)
    s.rect(462, 246, 106, 30, '#fffdf7', INK, 1.5, 4)
    s.text(515, 266, t['plate'], size=15, bold=True)
    s.path('M440 200h-18q-16 0 -16 14q0 12 12 12q9 0 10 -9', stroke=INK, width=6)
    s.path('M408 218Q310 212 184 182', stroke=INK, width=1.5)
    s.path('M408 218Q350 160 284 92', stroke=INK, width=1.5)
    kite(s, 184, 148, CRIMSON, 34, -1)
    kite(s, 284, 58, BLUE, 34, -1)
    s.text(110, 206, t['red'], size=15, bold=True)
    s.text(334, 44, t['blue'], at='start', size=15, bold=True)
    s.add(kit.person('oliver', 560, 170, .95, -1, 30), kit.person('alice', 636, 170, .95, -1), kit.cat(486, 169, .8, INK, -1))
    return s


def cells(t, num):
    s = Sheet(700, 320)
    x0, y0, w, h = 130, 210, 84, 54
    for i, q in enumerate(SMALL):
        s.text(x0 - 12, y0 - i * (h + 4) + h / 2 + 5, i, at='end', size=16, bold=True)
        for j, p in enumerate(RED):
            three = i + j == 3
            s.cell(x0 + j * (w + 4), y0 - i * (h + 4), w, h, num(float(p * q), 2), ORANGE if three else BLUE, .75 if three else .14, bold=three)
    for j in range(4):
        s.text(x0 + j * (w + 4) + w / 2, y0 + h + 24, j, size=16, bold=True)
    s.text(x0 + 2 * (w + 4), y0 + h + 48, t['pull'], size=15)
    s.text(x0 - 44, y0 - h / 2 - 2, t['other'], at='end', size=15)
    a, b = x0 + w + 4 + w / 2, y0 - 2 * (h + 4) + h / 2
    s.line(a - 1.05 * (w + 4), b - 1.05 * (h + 4), a + 3.05 * (w + 4), b + 3.05 * (h + 4), INK, 2)
    for i, q in enumerate(SMALL):
        x, y = x0 + (3 - i) * (w + 4) + w / 2, y0 - i * (h + 4) + h / 2
        s.rect(x - 25, y - 14, 50, 28, '#fffdf7', ORANGE, 1.5, 4)
        s.text(x, y + 6, num(float(RED[3 - i] * q), 2), size=16, bold=True)
    s.text(520, 120, t['marked'][0], at='start', size=16, bold=True)
    s.text(520, 142, t['marked'][1], at='start', size=16, bold=True)
    s.text(502, 176, t['add'], at='start', size=14)
    return s


def strips(t, num):
    s = Sheet(700, 316)
    x0, w = 210, 100
    for y, law, c, name, first in ((50, RED, CRIMSON, t['rows'][0], 0), (134, SMALL[::-1], BLUE, t['rows'][1], 1)):
        n = len(law)
        s.rect(x0 + first * w, y, n * w, 48, '#fffdf7', INK, 2, 3)
        s.text(x0 - 16, y + 30, name, at='end', size=15, bold=True)
        for k, v in enumerate(law):
            x = x0 + (first + k) * w
            if k:
                s.line(x, y, x, y + 48, GREY, 1)
            s.text(x + w / 2, y + 31, num(float(v)), size=18, bold=True)
            s.text(x + w / 2, y - 10, f'{k if first == 0 else n - 1 - k} kg', c, size=15)
    s.text(x0 - 16, 240, t['rows'][2], at='end', size=15, bold=True)
    for j in (1, 2, 3):
        x = x0 + j * w + w / 2
        s.line(x, 188, x, 212, GREY, 1.5)
        s.cell(x - 40, 216, 80, 40, num(float(RED[j] * SMALL[3 - j]), 2), ORANGE, .7, bold=True)
    s.text(x0 + 2.5 * w, 292, t['total'], size=18, bold=True)
    return s


def roofs(t, num):
    s = Sheet(700, 330)
    x, y, a = 70, 262, 200
    s.rect(x, y - a, a, a, BLUE, INK, 2, 0, .14)
    s.poly([(x, y), (x + a / 2, y), (x, y - a / 2)], ORANGE, opacity=.6)
    for k in range(1, 8):
        v = k / 4
        lo, hi = max(0, v - 1), min(1, v)
        s.line(x + lo * a, y - (v - lo) * a, x + hi * a, y - (v - hi) * a, INK if k != 2 else ORANGE, 1.3 if k != 2 else 3)
    s.text(x + a / 2, 40, t['square'], size=15, bold=True)
    for v in (0, .5, 1):
        s.text(x + v * a, y + 20, num(v), size=14)
        if v:
            s.text(x - 8, y - v * a + 5, num(v), at='end', size=14)
    s.text(x + a / 2, y + 46, 'x', size=15, italic=True)
    s.text(x - 48, y - a / 2 + 5, 'y', size=15, italic=True)
    x, u, h = 400, 120, 150
    s.poly([(x, y), (x + u, y - h), (x + 2 * u, y)], BLUE, INK, 2.5, .2)
    s.poly([(x, y), (x + u / 2, y), (x + u / 2, y - roof(.5) * h)], ORANGE, opacity=.7)
    s.line(x, y - h / 2, x + 2 * u, y - h / 2, GREY, 2, '7 5')
    s.text(x + 1.5 * u + 14, y - h / 2 - 10, t['flat'], at='start', size=14)
    s.line(x, y, x + 2 * u + 14, y, GREY, 1.5)
    s.line(x, y, x, y - h - 14, GREY, 1.5)
    for v in (0, .5, 1, 1.5, 2):
        s.text(x + v * u, y + 20, num(v), size=14)
    for v in (.5, 1):
        s.text(x - 8, y - v * h + 5, num(v), at='end', size=14)
    s.text(x + u, 40, t['roof'], size=15, bold=True)
    s.text(x + u, y + 46, 's', size=15, italic=True)
    s.text(x + 14, 78, t['half'][0], at='start', size=14)
    s.text(x + 14, 96, t['half'][1], at='start', size=14)
    s.line(x + 34, 102, x + 44, 236, INK, 1.3)
    return s


def three(t, num):
    s, a = Sheet(700, 372), 120
    for k in range(3):
        x, y = 76 + 216 * k, 184
        s.text(x + a / 2, 30, t['ways'][k], size=15, bold=True)
        s.text(x + a / 2, 51, t['rule'][k], size=15)
        s.rect(x, y - a, a, a, BLUE if k == 2 else '#fff', INK, 1.5, 0, .3 if k == 2 else 1)
        if k == 0:
            s.line(x, y, x + a, y - a, ORANGE, 5)
        if k == 1:
            s.line(x, y - a, x + a, y, ORANGE, 5)
        s.text(x + a / 2, y + 18, 'X', size=14, italic=True)
        s.text(x - 10, y - a / 2 + 5, 'Y', at='end', size=14, italic=True)
        b, w = 326, 78
        x -= 18
        if k == 0:
            s.rect(x, b - 40, 2 * w, 40, ORANGE, INK, 1.5, 0, .5)
        elif k == 1:
            s.line(x + w, b, x + w, b - 88, ORANGE, 7)
            s.text(x + w + 10, b - 70, t['always'], at='start', size=14)
        else:
            s.poly([(x, b), (x + w, b - 80), (x + 2 * w, b)], ORANGE, INK, 1.5, .5)
        s.line(x - 6, b, x + 2 * w + 6, b, GREY, 1.5)
        for v in (0, 1, 2):
            s.text(x + v * w, b + 18, v, size=14)
        s.text(x + w, b + 38, t['law'], size=14)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((hook, cells, strips, roofs, three, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
