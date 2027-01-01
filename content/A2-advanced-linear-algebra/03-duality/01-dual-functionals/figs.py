"""The six pictures of A2 3.1: a machine with two handles, and a gauge drawn as a stack of lines."""
from math import cos, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import GAUGE, read, times

READER = ('officer', dict(coat='#4a5560', hair='#777777'))
GREEN = '#398d76'
TEXT = {
    'en': dict(
        gauge='gauge 19', shows='shows 3', left='left handle', right='right handle', whole='Counted in notches', half='Right handle in half notches',
        thepush='the push', thegauge='the gauge', reading='reading', same='Adding two gauges', twice='Gauge 19 and twice gauge 19',
        name='(1, 1)', other='(3, 0)', blind='(2, −1)', first='gauge 19 shows 3', second='x − y shows 0', cross='(1, 1)',
        road=[('Two pushes', '(1, 0) gives 1, (0, 1) gives 2'), ('Fair to sums', 'φ(u + v) = φ(u) + φ(v)'), ('A function', '(1, 1) goes to 3'),
              ('A stack of lines', 'x + 2y = 0, 1, 2, 3'), ('The kernel', '(2, −1) goes to 0'), ('The dual space', 'gauge 19 = α + 2β')],
        titles=['The machine with two handles, both one notch forward, and above it a dial whose hand stands at 3. The meter reader stands beside it',
                'Two tables of numbers: the push (1, 1) and the row (1 2), then the push (1, 2) and the row (1 1). Both give 3',
                'The parallel lines x + 2y = 0, 1, 2, 3, 4 with three arrows from the origin',
                'Left the lines of x, of y and of x + y on one grid, right the lines of gauge 19 and between them the lines of twice gauge 19',
                'The line x + 2y = 3 and the line x − y = 0 cross at (1, 1)',
                'Six steps with an example each: two pushes, fair to sums, a function, a stack of lines, the kernel, the dual space']),
    'vi': dict(
        gauge='đồng hồ 19', shows='chỉ 3', left='tay gạt trái', right='tay gạt phải', whole='Đếm bằng nấc', half='Tay phải đếm bằng nửa nấc',
        thepush='cú đẩy', thegauge='đồng hồ', reading='số chỉ', same='Cộng hai đồng hồ', twice='Đồng hồ 19 và bản gấp đôi',
        name='(1; 1)', other='(3; 0)', blind='(2; −1)', first='đồng hồ 19 chỉ 3', second='x − y chỉ 0', cross='(1; 1)',
        road=[('Hai cú đẩy', '(1; 0) cho 1, (0; 1) cho 2'), ('Công bằng với tổng', 'φ(u + v) = φ(u) + φ(v)'), ('Một hàm số', '(1; 1) cho 3'),
              ('Chồng đường thẳng', 'x + 2y = 0, 1, 2, 3'), ('Hạt nhân', '(2; −1) cho 0'), ('Không gian đối ngẫu', 'đồng hồ 19 = α + 2β')],
        titles=['Cỗ máy có hai tay gạt cùng ở nấc 1, phía trên là mặt số có kim chỉ số 3. Bác ghi số đứng bên cạnh',
                'Hai bảng số: cú đẩy (1; 1) với hàng (1 2), rồi cú đẩy (1; 2) với hàng (1 1). Cả hai đều cho 3',
                'Các đường song song x + 2y = 0, 1, 2, 3, 4 và ba mũi tên từ gốc tọa độ',
                'Bên trái là các đường của x, của y và của x + y trên cùng một lưới, bên phải là các đường của đồng hồ 19 và của đồng hồ gấp đôi',
                'Đường thẳng x + 2y = 3 và đường thẳng x − y = 0 cắt nhau tại (1; 1)',
                'Sáu bước, mỗi bước một ví dụ: hai cú đẩy, công bằng với tổng, một hàm số, chồng đường thẳng, hạt nhân, không gian đối ngẫu']),
}


def ends(a, b, k, xs, ys):
    """The two points where the line ax + by = k leaves the box."""
    out = []
    if b:
        out += [(x, (k - a * x) / b) for x in xs]
    if a:
        out += [((k - b * y) / a, y) for y in ys]
    inside = sorted({(round(x, 6), round(y, 6)) for x, y in out if xs[0] - 1e-9 <= x <= xs[1] + 1e-9 and ys[0] - 1e-9 <= y <= ys[1] + 1e-9})
    return inside[0], inside[-1]


def level(s, p, gauge, k, xs, ys, colour=BLUE, width=2, dash=''):
    (x1, y1), (x2, y2) = ends(*gauge, k, xs, ys)
    s.line(*p(x1, y1), *p(x2, y2), colour, width, dash)
    return p(x2, y2)


def dial(s, x, y, r, shown, top, num):
    """A brass gauge from 0 to top."""
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SAND}" stroke="#a9873a" stroke-width="7"/>')
    for k in range(top + 1):
        a = radians(210 - 240 * k / top)
        s.line(x + (r - 8) * cos(a), y - (r - 8) * sin(a), x + (r - 16) * cos(a), y - (r - 16) * sin(a), INK, 1.5)
        s.text(x + (r - 28) * cos(a), y - (r - 28) * sin(a) + 5, num(k), size=14)
    a = radians(210 - 240 * shown / top)
    s.arrow(x, y, x + (r - 40) * cos(a), y - (r - 40) * sin(a), ORANGE, 4)
    s.dot(x, y, INK, 5)


def machine(t, num):
    s = Sheet(700, 400)
    s.line(20, 385, 680, 385, GREY, 2)
    dial(s, 350, 98, 78, read(GAUGE, (1, 1)), 6, num)
    s.text(446, 60, t['gauge'], at='start', bold=True)
    s.text(446, 84, t['shows'], at='start')
    s.line(350, 180, 350, 212, '#a9873a', 6)
    s.rect(190, 212, 320, 173, SAND, INK, 2, r=10)
    for x, name, colour in ((270, 'left', ORANGE), (430, 'right', ORANGE)):
        s.line(x, 236, x, 336, INK, 6)
        for k in range(-1, 3):
            y = 311 - 25 * k
            s.line(x + 10, y, x + 20, y, GREY, 2)
            s.text(x + 28, y + 5, num(k), at='start', size=14)
        s.rect(x - 22, 311 - 25 - 7, 44, 14, colour, INK, 1.5, r=6)
        s.text(x, 368, t[name])
    s.add(kit.person(READER, 590, 385, 1.0, -1, 40), kit.person('oliver', 110, 385, 1.0, 1, 20))
    return s


def scales(t, num):
    s = Sheet(700, 250)
    for x0, title, push, gauge in ((40, 'whole', (1, 1), GAUGE), (380, 'half', (1, 2), (1, 1))):
        s.text(x0 + 140, 28, t[title], bold=True)
        s.text(x0 + 46, 66, t['thegauge'])
        s.matrix(x0, 118, [[num(a) for a in gauge]], w=44, fill=lambda i, j: (BLUE, .16))
        s.text(x0 + 145, 66, t['thepush'])
        s.matrix(x0 + 123, 96, [[num(a)] for a in push], w=44, fill=lambda i, j: (ORANGE, .2))
        s.text(x0 + 200, 144, '=', size=20)
        s.text(x0 + 247, 66, t['reading'])
        s.cell(x0 + 223, 114, 48, 44, num(read(gauge, push)), SAND, 1, bold=True)
        a, b, c, d = *gauge, *push
        s.text(x0 + 140, 222, f'{a} · {c} + {b} · {d} = {read(gauge, push)}')
    s.line(350, 20, 350, 230, GREY, 1.5, '5 5')
    return s


def stack(t, num):
    s = Sheet(700, 400)
    xs, ys = (-1, 5), (-1, 2)
    p = s.plane(150, 260, 85, xs, ys, names=('x', 'y'), num=num)
    for k in range(5):
        x, y = level(s, p, GAUGE, k, xs, (-1.35, 2.35), BLUE, 3 if k == 0 else 2)
        s.text(x + 8, y + (18 if k < 4 else 6), num(k), size=16, bold=True, at='start')
    s.arrow(*p(0, 0), *p(1, 1), ORANGE, 4)
    s.arrow(*p(0, 0), *p(3, 0), ORANGE, 4)
    s.arrow(*p(0, 0), *p(2, -1), GREEN, 4)
    for (x, y), key, dx, dy in (((1, 1), 'name', 14, -10), ((3, 0), 'other', 14, -12), ((2, -1), 'blind', -46, 20)):
        a, b = p(x, y)
        wide = 7.4 * len(t[key])
        s.rect(a + dx - 4, b + dy - 15, wide, 21, '#fff', opacity=.85)
        s.text(a + dx, b + dy, t[key], at='start', bold=True)
    s.text(20, 26, t['gauge'] + ': x + 2y', at='start', bold=True)
    return s


def together(t, num):
    s = Sheet(700, 370)
    s.text(175, 26, t['same'], bold=True)
    s.text(525, 26, t['twice'], bold=True)
    box = ((0, 3), (0, 3))
    p = s.plane(50, 300, 78, *box, grid=False, num=num)
    for k in range(1, 4):
        level(s, p, (1, 0), k, *box, BLUE, 1.5)
        level(s, p, (0, 1), k, *box, GREEN, 1.5)
    for k in range(1, 6):
        level(s, p, (1, 1), k, *box, ORANGE, 3)
    for y0, colour, name in ((345, BLUE, 'x'), (345, GREEN, 'y'), (345, ORANGE, 'x + y')):
        x0 = {'x': 60, 'y': 130, 'x + y': 200}[name]
        s.line(x0, y0, x0 + 24, y0, colour, 3)
        s.text(x0 + 30, y0 + 5, name, at='start')
    p = s.plane(400, 300, 78, *box, grid=False, num=num)
    for k in range(1, 18):
        if k % 2 == 0:
            level(s, p, GAUGE, k // 2, *box, BLUE, 4)
        level(s, p, times(2, GAUGE), k, *box, ORANGE, 1.8, '5 4')
    s.line(400, 345, 424, 345, BLUE, 4)
    s.text(430, 350, 'x + 2y', at='start')
    s.line(510, 345, 534, 345, ORANGE, 2, '5 4')
    s.text(540, 350, '2x + 4y', at='start')
    return s


def crossing(t, num):
    s = Sheet(700, 330)
    xs, ys = (-1, 4), (-1, 2)
    p = s.plane(190, 210, 80, xs, ys, names=('x', 'y'), num=lambda v: '' if v == 0 else num(v))
    x, y = level(s, p, GAUGE, 3, xs, (-1, 2), BLUE, 3)
    s.rect(x - 64, y + 26, 8 * len(t['first']) + 8, 22, '#fff')
    s.text(x - 60, y + 42, t['first'], at='start', bold=True)
    x, y = level(s, p, (1, -1), 0, (-1, 2), (-1, 2.2), ORANGE, 3)
    s.text(x + 10, y + 4, t['second'], at='start', bold=True)
    a, b = p(1, 1)
    s.dot(a, b, INK, 7)
    s.text(a + 20, b + 6, t['cross'], at='start', bold=True)
    return s


def way(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((machine, scales, stack, together, crossing, way), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
