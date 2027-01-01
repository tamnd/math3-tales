"""The six pictures of N2 7.2: bowls that are calculated from their formulas."""
import runpy
from math import cos, pi, sin
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import GROOVE, LEAK, SOUP, form

land = runpy.run_path(str(Path(__file__).parent.with_name('01-ext-critical') / 'land.py'))
Space, lines = land['Space'], land['lines']
BOX = (-1, 1, -1, 1)
TEXT = {
    'en': dict(
        first='first bowl', second='second bowl', third='third bowl', e='E', n='N', wa='walk from west to east', wb='walk from northwest to southeast', h='height', way='steps', ring='direction', names=['E', 'NE', 'N', 'NW', 'W', 'SW', 'S', 'SE', 'E'],
        moved='moved to the corner', total='x² + xy + y²', bowl='bowl', cap='cap', saddle='saddle', gutter='gutter',
        signs=['only +', 'only −', '+ and −', '+ and 0'],
        road=[('Level place', 'what shape is it?'), ('One circle', 'its values decide'), ('Two squares', 'do they help or fight?'), ('Two signs', 'of a and of ac − b²')],
        titles=['Three bowls in space and their contour maps. The second goes down to the southeast', 'Two cuts through the second bowl: one goes up on both sides, the other goes down', 'The heights of the three bowls on a circle of radius 1, for each direction',
                'The pieces of x² + xy + y² are laid together to one square, and three quarters of y² are left', 'A bowl, a cap, a saddle and a gutter in space, each with the signs of its heights', 'Four steps: level place, one circle, two squares, two signs']),
    'vi': dict(
        first='bát thứ nhất', second='bát thứ hai', third='bát thứ ba', e='Đ', n='B', wa='đi từ tây sang đông', wb='đi từ tây bắc xuống đông nam', h='độ cao', way='quãng đường', ring='hướng', names=['Đ', 'ĐB', 'B', 'TB', 'T', 'TN', 'N', 'ĐN', 'Đ'],
        moved='đã lắp vào góc', total='x² + xy + y²', bowl='cái bát', cap='cái mũ', saddle='cái yên', gutter='máng nước',
        signs=['chỉ có +', 'chỉ có −', 'có + và −', 'có + và 0'],
        road=[('Chỗ nằm ngang', 'hình dạng ra sao?'), ('Một đường tròn', 'giá trị trên đó quyết định'), ('Hai bình phương', 'cùng dấu hay trái dấu?'), ('Hai dấu', 'của a và của ac − b²')],
        titles=['Ba cái bát trong không gian và bản đồ đường mức. Bát thứ hai đi xuống về phía đông nam', 'Hai lát cắt của bát thứ hai: một lát đi lên ở cả hai bên, lát kia đi xuống', 'Độ cao của ba cái bát trên đường tròn bán kính 1, theo từng hướng',
                'Các mảnh của x² + xy + y² ghép lại thành một hình vuông, và còn thừa ba phần tư của y²', 'Cái bát, cái mũ, cái yên và máng nước trong không gian, kèm dấu của độ cao', 'Bốn bước: chỗ nằm ngang, một đường tròn, hai bình phương, hai dấu']),
}


def dish(s, f, cx, cy, unit, up, low, high, n=18):
    """The bowl over the disc of radius 1, in patches along circles and spokes."""
    sp = Space(cx, cy, unit, up, -28, 30)
    todo = []
    for i in range(6):
        for j in range(2 * n):
            r, u = [(i + k) / 6 for k in (0, 1)], [pi * (j + k) / n for k in (0, 1)]
            ring = [(r[0], u[0]), (r[1], u[0]), (r[1], u[1]), (r[0], u[1])]
            m = ((r[0] + r[1]) / 2, (u[0] + u[1]) / 2)
            todo.append((-sp.depth(m[0] * cos(m[1]), m[0] * sin(m[1])), m, ring))
    for _, (r, u), ring in sorted(todo):
        z = f(r * cos(u), r * sin(u))
        s.poly([sp(a * cos(b), a * sin(b), f(a * cos(b), a * sin(b))) for a, b in ring], land['tone']((z - low) / (high - low)), '#9a958a', .6)
    return sp


def three(t, num, lang):
    s = Sheet(700, 440)
    for k, (f, key, b) in enumerate(((SOUP, 'first', ''), (LEAK, 'second', '3'), (GROOVE, 'third', '2'))):
        cx = 120 + 230 * k
        s.text(cx, 28, t[key], bold=True)
        s.text(cx, 50, f'x² + {b}xy + y²', size=15)
        sp = dish(s, f, cx, 168, 84, 34, -1.5, 1.5)
        s.dot(*sp(0, 0, 0), INK, 4)
        q = Sheet().plane(cx, 328, 72, xs=(0, 0), ys=(0, 0), grid=False, numbers=False)
        disc = [c for c in (-.4, -.25, -.1, 0, .1, .25, .5, 1, 1.5, 2)]
        for level in disc:
            for chain in land['contour'](f, level + 1e-9, BOX, 80):
                piece = []
                for p in [*chain[::2], chain[-1], None]:
                    if p and p[0] ** 2 + p[1] ** 2 <= 1:
                        piece.append(q(*p))
                    elif piece:
                        if len(piece) > 1:
                            s.curve(piece, INK if level == 0 else ORANGE if level > 0 else BLUE, 1.8)
                        piece = []
        if f is GROOVE:
            s.line(*q(-.5 ** .5, .5 ** .5), *q(.5 ** .5, -.5 ** .5), INK, 1.8)
        s.ring(*q(0, 0), 72, colour=GREY, dash='')
        s.dot(*q(0, 0), INK, 4)
        s.text(cx + 82, 333, t['e'], GREY, at='start', size=14)
        s.text(cx, 249, t['n'], GREY, size=14)
    s.line(182, 428, 212, 428, ORANGE, 3)
    s.text(220, 433, '+', at='start')
    s.line(312, 428, 342, 428, INK, 3)
    s.text(350, 433, '0', at='start')
    s.line(442, 428, 472, 428, BLUE, 3)
    s.text(480, 433, '−', at='start')
    s.save('01', lang, t['titles'][0])


def cuts(t, num, lang):
    s = Sheet(700, 300)
    for cx, k, key in ((180, 1, 'wa'), (530, -.5, 'wb')):
        p = s.plane(cx, 190, 105, xs=(-1, 1), ys=(0, 1), unit_y=100, grid=False, numbers=False)
        s.text(cx, 30, t[key], bold=True)
        for x in (-1, 0, 1):
            s.text(p(x, 0)[0] - (12 if x == 0 else 0), 190 + (20 if k > 0 else -10 if x else 20), num(x), GREY, size=14)
        s.curve([p(i / 20, k * (i / 20) ** 2) for i in range(-20, 21)], ORANGE if k > 0 else BLUE, 3.5)
        s.dot(*p(0, 0), INK, 5)
        for x in (-1, 1):
            s.dot(*p(x, k), ORANGE if k > 0 else BLUE, 5)
            s.text(p(x, k)[0], p(x, k)[1] + (-12 if k > 0 else 24), num(k, 1 if k < 0 else 0), bold=True)
    s.save('02', lang, t['titles'][1])


def circle(t, num, lang):
    s = Sheet(700, 360)
    x0, y0, u, v = 90, 250, 1.3, 72
    for z in (-.5, 0, .5, 1, 1.5, 2, 2.5):
        s.line(x0, y0 - v * z, x0 + 360 * u, y0 - v * z, GREY if z == 0 else PALE, 1.6 if z == 0 else 1)
        s.text(x0 - 10, y0 - v * z + 5, num(z), GREY, at='end', size=14)
    for i, name in enumerate(t['names']):
        x = x0 + 45 * i * u
        s.line(x, y0 - 2.5 * v, x, y0 + .5 * v, PALE, 1)
        s.text(x, y0 + .5 * v + 24, name, size=14)
    for f, colour, width, dash in ((SOUP, ORANGE, 3, 0), (LEAK, BLUE, 3, 0), (GROOVE, GREY, 2.5, 1)):
        pts = [(x0 + 3 * i * u, y0 - v * f(cos(pi * i / 60), sin(pi * i / 60))) for i in range(121)]
        if dash:
            for a, b in zip(pts[::2], pts[1::2], strict=False):
                s.line(*a, *b, INK, 2)
        else:
            s.curve(pts, colour, width)
    for y, key, colour, dash in ((90, 'second', BLUE, ''), (125, 'third', INK, '6 5'), (160, 'first', ORANGE, '')):
        s.line(566, y, 592, y, colour, 3, dash)
        s.text(600, y + 5, t[key], at='start', size=14)
    s.text(x0 - 40, 34, t['h'], at='start', size=15)
    s.text(x0 + 180 * u, 344, t['ring'], size=15)
    s.save('03', lang, t['titles'][2])


def pieces(t, num, lang):
    s = Sheet(700, 290)
    x, y = 130, 84  # the lengths x and y on the sheet
    half = y / 2
    a, b = 50, 60
    s.rect(a, b, x, x, ORANGE, INK, opacity=.35)
    s.text(a + x / 2, b + x / 2 + 5, 'x²')
    for dx, dy, w, h in ((x, 0, half, x), (0, x, x, half)):
        s.rect(a + dx, b + dy, w, h, SAND, INK)
        s.text(a + dx + w / 2, b + dy + h / 2 + 5, '½xy', size=14)
    s.rect(a + x, b + x, half, half, BLUE, INK, opacity=.35)
    s.text(a + x + half / 2, b + x + half / 2 + 5, '¼y²', size=14)
    s.text(a + (x + half) / 2, b - 14, 'x + ½y')
    s.text(a + (x + half) / 2, b + x + half + 30, '(x + ½y)²', bold=True)
    s.text(280, b + 92, '+', size=26)
    a = 360
    s.rect(a, b + half, y, y, BLUE, INK, opacity=.35)
    s.rect(a + half, b + half, half, half, '#fff', INK)
    s.text(a + half * 1.5, b + half * 1.5 + 5, '¼y²', GREY, size=14)
    s.arrow(a + half * 1.5, b + half - 4, a + half * 1.5, b + half - 26, GREY, 1.5)
    s.text(a + half * 1.5, b + half - 34, t['moved'], size=14)
    s.line(a + half, b + 2 * half, a + half, b + 3 * half, INK, 1)
    s.line(a, b + 2 * half, a + half, b + 2 * half, INK, 1)
    s.text(a + y / 2, b + x + half + 30, '¾y²', bold=True)
    s.text(a - 14, b + 92, 'y')
    s.text(a + y + 22, b + 92, '=', size=22)
    s.text(a + y + 44, b + 90, t['total'], at='start', bold=True)
    s.save('04', lang, t['titles'][3])


def kinds(t, num, lang):
    s = Sheet(700, 250)
    for k, (key, f) in enumerate((('bowl', form(1, .25, 1)), ('cap', form(-1, -.25, -1)), ('saddle', form(1, 0, -1)), ('gutter', form(1, 0, 0)))):
        cx = 92 + 172 * k
        s.text(cx, 30, t[key], bold=True)
        sp = dish(s, f, cx, (140, 105, 122, 140)[k], 68, 46, -1.3, 1.3)
        s.dot(*sp(0, 0, 0), INK, 4)
        s.text(cx, 228, t['signs'][k], size=15)
    s.save('05', lang, t['titles'][4])


def draw(lang, t, num):
    three(t, num, lang)
    cuts(t, num, lang)
    circle(t, num, lang)
    pieces(t, num, lang)
    kinds(t, num, lang)
    s = Sheet(700, 210)
    s.road(t['road'], each=2, w=230)
    s.save('06', lang, t['titles'][5])


both(draw, TEXT)
