"""The pictures of the workshop of A1 13: the two still plays, the shirt with two crosses, and an H of beans."""
from math import acos, cos, degrees, hypot, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import GLASS, LETTERS, LONG, PIECES, SHED, SHORT, dot, go

DOUGH, CRUST = '#f0d9ae', '#8a5a24'
TEXT = {
    'en': dict(
        into='goes in', out='comes out', turned='turned by 20°', corner=lambda n: f'corner {n[0]}°, arms {n[1]} and {n[2]}', threads=['cross along the threads', 'cross turned by 45°'], shirt=['the circle', 'pulled to the sides', 'pulled at a slant'], goal='the letter', left='left strip', top='upper strip', first='first piece', second='second piece',
        titles=['A disc with a cross that is turned by 20 degrees, and the ellipse with two arms that do not meet at right angles',
                'A circle with two crosses. Pulled to the sides it is a flat ellipse, and the orange cross stays square. Pulled at a slant the blue cross stays square',
                'The letter H in a table of five times five places, and beside it a table with a left strip 11111, an upper strip 10001 and beans on both posts',
                'Two posts of beans, plus a bar of three beans, make the letter H']),
    'vi': dict(
        into='đi vào', out='đi ra', turned='xoay 20°', corner=lambda n: f'góc {n[0]}°, hai cánh dài {n[1]} và {n[2]}', threads=['chữ thập dọc theo sợi vải', 'chữ thập xoay 45°'], shirt=['vòng tròn', 'kéo sang hai bên', 'kéo chéo'], goal='chữ cần ghép', left='dải bên trái', top='dải phía trên', first='mảnh thứ nhất', second='mảnh thứ hai',
        titles=['Đĩa tròn có chữ thập xoay 20 độ, và hình elip có hai cánh không vuông góc với nhau',
                'Vòng tròn với hai chữ thập. Kéo sang hai bên thì thành elip nằm ngang, chữ thập cam vẫn vuông. Kéo chéo thì chữ thập xanh vẫn vuông',
                'Chữ H trong bảng năm hàng năm cột, bên cạnh là bảng có dải bên trái 11111, dải phía trên 10001 và những hạt đậu ở hai nét đứng',
                'Hai nét đứng bằng đậu, thêm một nét ngang ba hạt, thành chữ H']),
}


def turner(t, num):
    s, a = Sheet(700, 346), pi / 9
    arms = ((cos(a), sin(a), ORANGE), (-sin(a), cos(a), BLUE))
    for x, k, f, name in ((130, 76, lambda p: p, t['into']), (490, 19, lambda p: go(SHED, p), t['out'])):
        y = 170
        s.text(x, 22, name, bold=True)
        s.poly([(x + k * u, y - k * v) for u, v in (f((cos(i * pi / 60), sin(i * pi / 60))) for i in range(120))], DOUGH, CRUST, 2)
        for u, v, colour in arms:
            p, q = f((u, v))
            s.line(x, y, x - k * p, y + k * q, colour, 1.6, '5 4')
            s.arrow(x, y, x + k * p, y - k * q, colour, 3.5)
    s.arrow(252, 170, 330, 170, INK, 2.5)
    p, q = (go(SHED, (u, v)) for u, v, _ in arms)
    s.text(130, 330, t['turned'], size=15)
    s.text(490, 330, t['corner']([num(round(degrees(acos(dot(p, q) / hypot(*p) / hypot(*q))), 1)), num(round(hypot(*p), 2)), num(round(hypot(*q), 2))]), size=15)
    return s


def shirt(t, num):
    s, r, y = Sheet(700, 306), 62, 160
    a, b = LONG / GLASS, SHORT / GLASS
    mean, half = (a + b) / 2, (a - b) / 2                   # the pull at a slant of 45 degrees has these numbers
    for n, m in enumerate((((1, 0), (0, 1)), ((a, 0), (0, b)), ((mean, half), (half, mean)))):
        x = (92, 322, 580)[n]
        s.text(x, 22, t['shirt'][n], bold=True)
        s.poly([(x + r * u, y - r * v) for u, v in (go(m, (cos(i * pi / 60), sin(i * pi / 60))) for i in range(120))], SAND, INK, 2)
        for k in range(8):
            p, q = go(m, (cos(k * pi / 4), sin(k * pi / 4)))
            s.line(x, y, x + r * p, y - r * q, BLUE if k % 2 else ORANGE, 3)
        if n:
            c, e = ((1, 0), (cos(pi / 4), sin(pi / 4)))[n - 1]
            for sign in (1, -1):
                s.arrow(x + sign * c * (r * a + 6), y - sign * e * (r * a + 6), x + sign * c * (r * a + 32), y - sign * e * (r * a + 32), GREY, 4)
    for x, colour, name in ((110, ORANGE, t['threads'][0]), (390, BLUE, t['threads'][1])):
        s.line(x, 284, x + 34, 284, colour, 4)
        s.text(x + 44, 289, name, at='start', size=15)
    return s


def beans(s, x, y, c, rows, colour=CRUST):
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            s.rect(x + c * j, y + c * i, c, c, '#fff', GREY, 1)
            if v == '1':
                s.dot(x + c * j + c / 2, y + c * i + c / 2, colour, c * .3)


def strips(s, x, y, c, left, top):
    for k in range(5):
        for v, u, w in ((left[k], x - c - 10, y + c * k), (top[k], x + c * k, y - c - 10)):
            s.rect(u + 1, w + 1, c - 2, c - 2, ORANGE if v == '1' else '#fff', ORANGE, 1.2, r=3)
            s.text(u + c / 2, w + c / 2 + 5, v, '#fff' if v == '1' else INK, size=15)


def laid(left, top):
    return [''.join('1' if a == b == '1' else '0' for b in top) for a in left]


def letter(t, num):
    s, c = Sheet(700, 270), 36
    s.text(140, 40, t['goal'], bold=True)
    for i, row in enumerate(LETTERS['H']):
        for j, v in enumerate(row):
            s.rect(75 + 26 * j, 74 + 26 * i, 26, 26, INK if v == '1' else '#fff', GREY, 1)
    left, top = PIECES['H'][0]
    strips(s, 400, 74, c, left, top)
    beans(s, 400, 74, c, laid(left, top))
    s.text(400 + 5 * c + 14, 52, t['top'], at='start', size=15)
    s.text(342, 74 + 2.5 * c + 5, t['left'], at='end', size=15)
    return s


def posts(t, num):
    s, c, y = Sheet(700, 246), 28, 86
    for n, (left, top) in enumerate(PIECES['H']):
        x = 58 + 226 * n
        s.text(x + 2.5 * c, 24, (t['first'], t['second'])[n], bold=True)
        strips(s, x, y, c, left, top)
        beans(s, x, y, c, laid(left, top))
    beans(s, 520, y, c, LETTERS['H'])
    s.text(222, y + 2.5 * c + 8, '+', size=26, bold=True)
    s.text(472, y + 2.5 * c + 8, '=', size=26, bold=True)
    s.text(520 + 2.5 * c, 24, 'H', bold=True)
    return s


def draw(lang, t, num):
    pictures = (turner, shirt, letter, posts)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
