"""The eight pictures of D1 7.6. All shirts, orders and cards come from sums.py."""
import sys
from pathlib import Path

from sheet import GREY, INK, ORANGE, SAND, Sheet, both
from sums import NAMES, NINE, TOTALS, WRONG, E, matches, orders, rods, times

sys.path.append(str(Path(__file__).parents[1]))
from washing import washing

GREEN, WOOD = '#398d76', '#d8b98a'
SHIRTS = {'A': '#7fb0e0', 'B': '#e3b62f', 'C': '#8cc5a2', 'D': '#e79a86'}
CREW = {'A': 'Ada', 'B': 'Ben', 'C': 'Cora', 'D': 'Dirk'}
TEXT = {
    'en': dict(
        left='left rod', right='right rod', counts='counts', divide='divide by', cards='cards', one='E', two='E · E', back='times n!',
        all='all three', single='exactly one', none='none', minus='E(−x)', totals='totals',
        road=[('Two rods', 'choose who hangs left'), ('Divide by n!', 'the old product works'), ('One basket', 'the line E'),
              ('Turn the signs', 'E(x) · E(−x) = 1'), ('Right and wrong', 'E · W = 1/(1 − x)'), ('Four hooks', '9 of 24 orders')],
        titles=['Four hooks with the names Ada, Ben, Cora, Dirk. On them hang the shirts B, C, D, A. The shirt B is large and C is small',
                'Two rods with two shirts: AB or BA on the left, A left and B right, B left and A right, AB or BA on the right',
                'The counts 1, 1, 2, 6, 24 divided by 1, 1, 2, 6, 24 give the line of ones',
                'The line E with 1, 1, 1/2, 1/6, 1/24, its square with 1, 2, 2, 4/3, 2/3, and the counts 1, 2, 4, 8, 16',
                'Six orders of three shirts: one with all on their own hook, three with exactly one, two with none',
                'E(−x): 1, −1, 1/2, −1/6, 1/24. Running totals: 1, 0, 1/2, 1/3, 3/8. Times n!: 1, 0, 1, 2, 9',
                'The nine orders: ' + ', '.join(NINE),
                'Six steps: two rods, divide by n!, one basket, turn the signs, right and wrong, four hooks']),
    'vi': dict(
        left='sào trái', right='sào phải', counts='số đếm', divide='chia cho', cards='thẻ', one='E', two='E · E', back='nhân với n!',
        all='cả ba chiếc', single='đúng một chiếc', none='không chiếc nào', minus='E(−x)', totals='tổng dồn',
        road=[('Hai cây sào', 'chọn ai treo bên trái'), ('Chia cho n!', 'phép nhân cũ vẫn dùng'), ('Một cái giỏ', 'sợi dây E'),
              ('Đổi dấu', 'E(x) · E(−x) = 1'), ('Đúng và sai', 'E · W = 1/(1 − x)'), ('Bốn cái móc', '9 trong 24 thứ tự')],
        titles=['Bốn cái móc có tên Ada, Ben, Cora, Dirk. Trên đó treo các áo B, C, D, A. Áo B to, áo C nhỏ',
                'Hai cây sào với hai chiếc áo: AB hoặc BA bên trái, A trái và B phải, B trái và A phải, AB hoặc BA bên phải',
                'Các số đếm 1, 1, 2, 6, 24 chia cho 1, 1, 2, 6, 24 cho dây toàn số một',
                'Dây E với 1, 1, 1/2, 1/6, 1/24, bình phương của nó với 1, 2, 2, 4/3, 2/3, và các số đếm 1, 2, 4, 8, 16',
                'Sáu thứ tự của ba chiếc áo: một thứ tự có cả ba đúng móc, ba thứ tự có đúng một chiếc, hai thứ tự không có chiếc nào',
                'E(−x): 1, −1, 1/2, −1/6, 1/24. Tổng dồn: 1, 0, 1/2, 1/3, 3/8. Nhân với n!: 1, 0, 1, 2, 9',
                'Chín thứ tự: ' + ', '.join(NINE),
                'Sáu bước: hai cây sào, chia cho n!, một cái giỏ, đổi dấu, đúng và sai, bốn cái móc']),
}


def shirt(s, x, y, name, u=1.0, colour=None, width=1.3):
    """A shirt with the letter of its collar. The neck is at x, y."""
    p = [(-9, 0), (0, 5), (9, 0), (24, 13), (15, 24), (9, 20), (9, 46), (-9, 46), (-9, 20), (-15, 24), (-24, 13)]
    s.poly([(x + u * a, y + u * b) for a, b in p], colour or SHIRTS[name], INK, width, closed=True)
    s.text(x, y + u * 29 + 3, name, size=max(14, 17 * u), bold=True)


def hook(s, x, y):
    s.path(f'M{x} {y}v9a4 4 0 1 0 5 4', 'none', INK, 2)


def words(v):
    """A fraction with a true minus."""
    return str(v).replace('-', '−')


def yard(t, num):
    s = Sheet(700, 204)
    s.rect(80, 48, 540, 14, WOOD, INK, 1.2, 3)
    for k, letter in enumerate('BCDA'):
        x = 146 + k * 136
        s.text(x, 34, CREW[NAMES[k]], bold=True)
        hook(s, x, 62)
        shirt(s, x, 78, letter, {'A': 1.8, 'B': 2.5, 'C': 1.3, 'D': 2.0}[letter])
    return s


def two_rods(t, num):
    s = Sheet(700, 236)
    groups = sorted(rods(2), key=lambda r: -len(r[0]))
    for i, (left, right) in enumerate(groups):
        x, y = 24 + (i // 2) * 224, 16 + (i % 2) * 106
        s.rect(x, y, 206, 96, SAND, None, 0, 8)
        for j, (part, name) in enumerate(((left, t['left']), (right, t['right']))):
            a = x + 6 + j * 102
            s.text(a + 46, y + 20, name, size=14)
            s.line(a, y + 36, a + 92, y + 36, INK, 4)
            for m, letter in enumerate(part):
                shirt(s, a + 46 + (m - (len(part) - 1) / 2) * 46, y + 38, letter, .92)
    return s


def one_rod(t, num):
    s = Sheet(700, 260)
    at = washing(s, 200, 46, [1, 1, 2, 6, 24], 92, name=t['counts'], w=50)
    s.text(146, 127, t['divide'], at='end', bold=True)
    for k, f in enumerate(('0! = 1', '1! = 1', '2! = 2', '3! = 6', '4! = 24')):
        s.cell(at(k) - 36, 104, 72, 34, f, ORANGE, .2)
        s.arrow(at(k), 140, at(k), 160, GREY, 2, head=8)
    washing(s, 200, 190, [1] * 5, 92, name=t['cards'], w=50, colour=GREEN, hot=range(5))
    return s


def squares(t, num):
    s = Sheet(700, 330)
    washing(s, 200, 46, [words(c) for c in E[:5]], 92, name=t['one'], w=50)
    double = times(E, E)[:5]
    at = washing(s, 200, 146, [words(c) for c in double], 92, name=t['two'], w=50, colour=GREEN, hot=range(5))
    s.text(146, 284, t['back'], at='end', bold=True)
    for k in range(5):
        s.arrow(at(k), 194, at(k), 258, GREY, 2, head=9)
        s.text(at(k) + 9, 230, f'× {[1, 1, 2, 6, 24][k]}', at='start', size=14)
        s.cell(at(k) - 27, 262, 54, 34, 2 ** k, ORANGE, .25, bold=True)
    return s


def group(s, x, y, p, u=.9, gap=46, mark=True):
    """One order of shirts on its hooks."""
    s.line(x - 24, y, x + 24 + gap * (len(p) - 1), y, INK, 3)
    right = matches(p)
    for i, k in enumerate(p):
        a = x + gap * i
        s.text(a, y - 9, NAMES[i], size=14)
        own = mark and i in right
        shirt(s, a, y + 3, NAMES[k], u, '#8cc5a2' if own else '#fff', 2.2 if own else 1.2)


def six(t, num):
    s = Sheet(700, 316)
    y = 14
    for right, name in ((3, t['all']), (1, t['single']), (0, t['none'])):
        s.rect(12, y, 676, 90, SAND, None, 0, 8)
        s.text(24, y + 50, name, at='start', bold=True, size=15)
        for k, p in enumerate(orders(3, right)):
            group(s, 212 + k * 170, y + 34, p)
        y += 99
    return s


def running(t, num):
    s = Sheet(700, 330)
    signed = [words(c * (-1) ** k) for k, c in enumerate(E[:5])]
    at = washing(s, 200, 46, signed, 92, name=t['minus'], w=50)
    washing(s, 200, 146, [words(c) for c in TOTALS[:5]], 92, name=t['totals'], w=50, colour=ORANGE)
    s.text(146, 284, t['back'], at='end', bold=True)
    for k in range(5):
        s.arrow(at(k), 194, at(k), 258, GREY, 2, head=9)
        s.text(at(k) + 9, 230, f'× {[1, 1, 2, 6, 24][k]}', at='start', size=14)
        s.cell(at(k) - 27, 262, 54, 34, WRONG[k], GREEN, .5 if k == 4 else .2, bold=True)
    return s


def nine(t, num):
    s = Sheet(700, 316)
    for k, p in enumerate(orders(4, 0)):
        x, y = 14 + (k % 3) * 228, 12 + (k // 3) * 100
        s.rect(x, y, 216, 90, SAND, None, 0, 8)
        s.line(x + 14, y + 34, x + 202, y + 34, INK, 3)
        for i, c in enumerate(p):
            s.text(x + 39 + 46 * i, y + 25, NAMES[i], size=14)
            shirt(s, x + 39 + 46 * i, y + 37, NAMES[c], .9)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (yard, two_rods, one_rod, squares, six, running, nine, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
