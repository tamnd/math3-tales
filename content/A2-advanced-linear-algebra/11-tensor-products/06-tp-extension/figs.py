"""The six pictures of A2 11.6. The numbers come from sums.py."""
import math

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import ANGLE, DIALS, KEPT, TURN, TX, TY, VALUE, X, Y, conj, put, rows

GREEN, PLUM = '#398d76', '#8a5aa0'
TEXT = {
    'en': dict(
        machine='machine', times='times i', one='row of 1', eye='row of i', dial='dial {}', beat='beat {}', real='as they are', rods='measured with x and y',
        mirror='mirror', turn='{}°',
        road=[('Sent back', 'no line is kept'), ('Two rows', 'a push x + iy'), ('Same plate', 'and same size'),
              ('Over which field?', 'only reals may cross'), ('A plane', 'turn and stretch'), ('The mirror', 'and other fields')],
        titles=['A plane with numbered axes. Three arrows, and each of them turned by a right angle',
                'A table with the rows 1, 0 and 0, −1. The arrow of the machine and the arrow of times i end at the same table 0, 1 and 1, 0',
                'Five pairs of dials for the beats 0 to 4. Each pointer turns by a quarter at each beat',
                'Two planes with numbered axes. Left x, y, Tx and Ty as they are, right the same four measured with the rods x and y',
                'The plane of the complex numbers with 1 + 2i above the mirror line and 1 − 2i below it',
                'The road of the tale in six boxes']),
    'vi': dict(
        machine='cỗ máy', times='nhân với i', one='hàng của 1', eye='hàng của i', dial='mặt số {}', beat='nhịp {}', real='như vốn có', rods='đo bằng x và y',
        mirror='gương', turn='{}°',
        road=[('Máy bị trả về', 'không giữ đường nào'), ('Hai hàng', 'cú đẩy x + iy'), ('Vẫn tấm biển ấy', 'và số chiều ấy'),
              ('Trên trường nào?', 'chỉ số thực qua quầy'), ('Một mặt phẳng', 'quay và kéo dài'), ('Tấm gương', 'và trường khác')],
        titles=['Mặt phẳng có trục ghi số. Ba mũi tên, mỗi mũi tên được quay đi một góc vuông',
                'Bảng có hai hàng 1; 0 và 0; −1. Mũi tên của cỗ máy và mũi tên nhân với i cùng dẫn tới bảng 0; 1 và 1; 0',
                'Năm cặp mặt số cho các nhịp 0 đến 4. Mỗi nhịp, kim nào cũng quay một phần tư vòng',
                'Hai mặt phẳng có trục ghi số. Bên trái là x, y, Tx và Ty như vốn có, bên phải là bốn mũi tên ấy đo bằng hai thanh x và y',
                'Mặt phẳng số phức, 1 + 2i ở trên đường gương và 1 − 2i ở dưới',
                'Con đường của truyện trong sáu ô'])}


def show(n):
    return str(n).replace('-', '−')


def pair(v, num):
    return f'({show(v[0])}{";" if num(.5) == "0,5" else ","} {show(v[1])})'


def sweep(s, p, a, b, r, colour=GREY):
    """A round arrow about the middle of the plane p, from the direction a to the direction b, r in pixels."""
    (x, y), d = p(0, 0), 1 if b > a else -1
    near = b - d * math.degrees(9 / r)
    start, base, tip = ((x + r * math.cos(math.radians(c)), y - r * math.sin(math.radians(c))) for c in (a, near, b))
    s.path(f'M{start[0]:.1f} {start[1]:.1f} A{r} {r} 0 0 {0 if d > 0 else 1} {base[0]:.1f} {base[1]:.1f}', 'none', colour, 1.8)
    u, v = (tip[0] - base[0]) * .45, (tip[1] - base[1]) * .45
    s.poly([tip, (base[0] - v, base[1] + u), (base[0] + v, base[1] - u)], fill=colour)


def quarter(t, num):
    s = Sheet(700, 372)
    p = s.plane(350, 204, 46, (-4, 4), (-3, 3), numbers=False)
    for n in (-4, -3, -2, -1, 1, 2, 3, 4):
        s.text(350 + 46 * n, 224, show(n), GREY, size=14)
    for n in (-3, -2, 2, 3):
        s.text(340, 209 - 46 * n, show(n), GREY, 'end', size=14)
    for n, y in ((1, 163), (0, 227), (-1, 256)):    # on the right, because arrows cover the left side here
        s.text(358, y, show(n), GREY, 'start', size=14)
    for v, colour, r in (((3, 1), BLUE, 74), ((-2, 2), GREEN, 60), ((-1, -2), ORANGE, 36)):
        w = put(TURN, v)
        s.arrow(*p(0, 0), *p(*v), colour, 3.2)
        s.arrow(*p(0, 0), *p(*w), colour, 2.6, '6 5')
        a = math.degrees(math.atan2(v[1], v[0]))
        sweep(s, p, a, a + 90, r, colour)
    return s


def grid(s, x, y, table, colour):
    for j, line in enumerate(table):
        for k, n in enumerate(line):
            s.cell(x + 52 * k, y + 44 * j, 48, 40, show(n), colour[j], .25, bold=True)


def two_rows(t, num):
    s = Sheet(700, 250)
    table = rows(KEPT)
    after = tuple(put(TURN, line) for line in table)
    grid(s, 120, 82, table, (BLUE, ORANGE))
    for j, key in enumerate(('one', 'eye')):
        s.text(108, 107 + 44 * j, t[key], (BLUE, ORANGE)[j], 'end', 15, True)
    grid(s, 500, 20, after, (BLUE, ORANGE))
    grid(s, 500, 146, after, (ORANGE, BLUE))
    s.arrow(238, 108, 488, 62, INK, 2.5)
    s.arrow(238, 142, 488, 188, INK, 2.5)
    s.text(352, 64, t['machine'], size=16, bold=True)
    s.text(352, 198, t['times'], size=16, bold=True)
    s.text(550, 130, '=', size=22, bold=True)
    for j, (top, low) in enumerate(((f'T {pair(table[0], num)}', f'−{pair(table[1], num)}'), (f'T {pair(table[1], num)}', pair(table[0], num)))):
        s.text(612, 45 + 44 * j, top, (BLUE, ORANGE)[j], 'start', 15, True)
        s.text(612, 171 + 44 * j, low, (ORANGE, BLUE)[j], 'start', 15, True)
    return s


def dials(t, num):
    s = Sheet(700, 262)
    words = {(1, 0): '1', (0, 1): 'i', (-1, 0): '−1', (0, -1): '−i'}
    for k, state in enumerate(DIALS):
        x = 150 + 122 * k
        s.text(x, 26, t['beat'].format(k), GREY, size=15)
        for j, z in enumerate(state):
            y, colour = 84 + 112 * j, (BLUE, ORANGE)[j]
            s.add(f'<circle cx="{x}" cy="{y}" r="36" fill="#fff" stroke="{INK}" stroke-width="2.5"/>')
            for a, b in words:
                s.line(x + 31 * a, y - 31 * b, x + 36 * a, y - 36 * b, INK, 2)
            s.arrow(x, y, x + 28 * z[0], y - 28 * z[1], colour, 3.5)
            s.dot(x, y, INK, 3.5)
            s.text(x, y + 56, words[z], colour, size=16, bold=True)
    for j in (0, 1):
        s.text(52, 90 + 112 * j, t['dial'].format(j + 1), (BLUE, ORANGE)[j], size=15, bold=True)
    return s


def planes(t, num):
    s = Sheet(700, 372)
    s.text(185, 24, t['real'], size=16, bold=True)
    p = s.plane(64, 262, 54, (-1, 4), (-1, 3), num=num)
    for v, name, colour, dash, dx, dy in ((X, 'x', BLUE, '', 12, 14), (Y, 'y', GREEN, '', 16, 6), (TX, 'Tx', BLUE, '6 5', -4, -12), (TY, 'Ty', GREEN, '6 5', 4, -12)):
        s.arrow(*p(0, 0), *p(*v), colour, 3.2, dash)
        q = p(*v)
        s.text(q[0] + dx, q[1] + dy, name, colour, size=17, bold=True)
    s.text(525, 24, t['rods'], size=16, bold=True)
    a, b = VALUE
    p = s.plane(480, 190, 54, (-1, 3), (-3, 2), num=num)
    for v, name, colour, dash, dx, dy in (((1, 0), 'x', BLUE, '', 8, -12), ((0, 1), 'y', GREEN, '', 14, -8),
                                          ((a, -b), 'Tx', BLUE, '6 5', 18, 6), ((b, a), 'Ty', GREEN, '6 5', 14, -10)):
        s.arrow(*p(0, 0), *p(*v), colour, 3.2, dash)
        q = p(*v)
        s.text(q[0] + dx, q[1] + dy, name, colour, size=17, bold=True)
    sweep(s, p, 0, -ANGLE, 36)
    q = p(0, 0)
    s.text(q[0] + 58, q[1] + 38, t['turn'].format(num(round(ANGLE, 1))), INK, size=15)
    return s


def mirror(t, num):
    s = Sheet(700, 312)
    p = s.plane(310, 156, 52, (-2, 3), (-2, 2), num=num)
    s.line(*p(-2.5, 0), *p(3.5, 0), PLUM, 5)
    s.text(p(3.7, 0)[0] + 12, p(3.7, 0)[1] + 6, t['mirror'], PLUM, 'start', 16, True)
    for z, name, colour in ((VALUE, '1 + 2i', BLUE), (conj(VALUE), '1 − 2i', ORANGE)):
        s.arrow(*p(0, 0), *p(*z), colour, 3.2)
        q = p(*z)
        s.text(q[0] + 14, q[1] + 6, name, colour, 'start', 17, True)
    s.line(*p(1, 1.75), *p(1, -1.75), GREY, 1.8, '5 5')
    q = p(1, 0)
    s.rect(q[0] - 8, q[1] + 7, 16, 17, '#fff', None)
    s.text(q[0], q[1] + 20, 1, GREY, size=14)
    return s


def road(t, num):
    s = Sheet(700, 226)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    for i, make in enumerate((quarter, two_rows, dials, planes, mirror, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
