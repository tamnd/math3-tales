"""The six pictures of N2 16.6, drawn from the numbers in sums.py."""
import math

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import NET, RODS, add, walk

TEXT = {
    'en': dict(
        gone='the middle goes', inside='inside', edge='edge', left='+ right end, − left end',
        corner='lifted by 1', walked='t = 1, walked backwards',
        tray='the tray', disc='outside', names=('r', 'θ'), sides=('r = 1', 'θ = 2π', 'r = 0', 'θ = 0'), cancel='cancel', point='r = 0: a point', circle='r = 1: the circle',
        front='in front', back='behind',
        rods='24 entries, 12 rods', out='seen from outside',
        road=[('Rows', 'only the ends remain'), ('One pair of sides', 'at a time'), ('Six signs', '(−1)^(i + a)'), ('Bent things', 'proved on flat paper'), ('The whole piece', 'no place missing'), ('Twelve rods', 'there and back')],
        titles=['Left a square with five rows, each with a minus at its left end and a plus at its right end; right the edge of the square, walked counterclockwise, with one half on the right side and 0 on the others',
                'On the left a cube with the three sides in front, x = 1 with plus, y = 1 with minus and z = 1 with plus; on the right the same cube without them, and inside it the sides x = 0 with minus, y = 0 with plus and z = 0 with minus',
                'A square net bent in space with one corner lifted; its edge has arrows, and the edge at the back is coloured',
                'Left a rectangle with four sides in different colours, right a disc: the right side becomes the circle, bottom and top lie on one spoke with two arrows, the left side is the middle point',
                'The unfolded cube: six squares with four arrows each, walked counterclockwise, and the numbers 1 to 12, each of them on two squares with opposite arrows',
                'Six boxes: rows, one pair of sides, six signs, bent things, the whole piece, twelve rods']),
    'vi': dict(
        gone='khúc giữa mất đi', inside='phía trong', edge='biên', left='+ đầu phải, − đầu trái',
        corner='được nâng lên 1', walked='t = 1, đi ngược',
        tray='cái khay', disc='ngoài kia', names=('r', 'θ'), sides=('r = 1', 'θ = 2π', 'r = 0', 'θ = 0'), cancel='triệt tiêu', point='r = 0: một điểm', circle='r = 1: đường tròn',
        front='phía trước', back='phía sau',
        rods='24 dòng, 12 cạnh', out='nhìn từ ngoài vào',
        road=[('Từng hàng', 'chỉ còn lại hai đầu'), ('Từng cặp mặt', 'mỗi lần một cặp'), ('Sáu dấu', '(−1)^(i + a)'), ('Vật cong', 'chứng minh trên giấy phẳng'), ('Cả mảnh', 'không thiếu chỗ nào'), ('Mười hai cạnh', 'một lượt đi, một lượt về')],
        titles=['Bên trái là hình vuông với năm hàng, mỗi hàng có dấu trừ ở đầu trái và dấu cộng ở đầu phải; bên phải là biên của hình vuông, đi ngược chiều kim đồng hồ, với một phần hai ở cạnh phải và 0 ở các cạnh khác',
                'Bên trái là khối lập phương với ba mặt phía trước, x = 1 dấu cộng, y = 1 dấu trừ và z = 1 dấu cộng; bên phải là khối ấy khi đã bỏ ba mặt này, bên trong thấy các mặt x = 0 dấu trừ, y = 0 dấu cộng và z = 0 dấu trừ',
                'Tấm lưới vuông uốn cong trong không gian với một góc được nâng lên; biên có các mũi tên, và cạnh phía sau được tô màu',
                'Bên trái là hình chữ nhật với bốn cạnh khác màu, bên phải là đĩa tròn: cạnh phải thành đường tròn, cạnh dưới và cạnh trên nằm trên một nan hoa với hai mũi tên, cạnh trái là điểm giữa',
                'Khối lập phương trải phẳng: sáu hình vuông, mỗi hình có bốn mũi tên đi ngược chiều kim đồng hồ, và các số từ 1 đến 12, mỗi số nằm ở hai hình vuông với mũi tên ngược nhau',
                'Sáu ô: từng hàng, một cặp mặt, sáu dấu, vật cong, cả mảnh, mười hai cạnh']),
}
GREEN = '#5d8a4e'


def view(x0, y0, unit, az=35, el=26):
    a, e = math.radians(az), math.radians(el)

    def at(x, y, z):
        right, near = y * math.cos(a) - x * math.sin(a), x * math.cos(a) + y * math.sin(a)
        return x0 + unit * right, y0 - unit * (z * math.cos(e) - near * math.sin(e))
    return at


def rows(t, num):
    s = Sheet(700, 330)
    a, x, y = 200, 80, 270
    s.rect(x, y - a, a, a, PALE, GREY, 1.2)
    for k in range(5):
        h = y - a * (.1 + .2 * k)
        s.line(x + 14, h, x + a - 14, h, BLUE, 3, dash='2 7')
        s.add(f'<circle cx="{x}" cy="{h}" r="11" fill="#fff" stroke="{INK}"/><circle cx="{x + a}" cy="{h}" r="11" fill="{ORANGE}" stroke="{INK}"/>')
        s.text(x, h + 6, '−', bold=True, size=18), s.text(x + a, h + 6, '+', '#fff', bold=True, size=18)
    s.text(x + a / 2, 46, t['inside'], bold=True, size=18), s.text(x + a / 2, y - a * .2 + 5, t['gone'], GREY, size=15), s.text(x + a / 2, 306, t['left'], size=15)
    x = 430
    s.text(x + a / 2, 46, t['edge'], bold=True, size=18), s.rect(x, y - a, a, a, PALE)
    c = ((x, y), (x + a, y), (x + a, y - a), (x, y - a))
    for k in range(4):
        (p, q), (u, v) = c[k], c[(k + 1) % 4]
        s.arrow(p, q, u, v, ORANGE if k == 1 else BLUE, 6 if k == 1 else 3.5, head=16 if k == 1 else 12)
    for w, p, q in (('0', x + a / 2, y + 26), ('1/2', x + a + 28, y - a / 2 + 6), ('0', x + a / 2, y - a + 26), ('0', x - 18, y - a / 2 + 6)):
        s.text(p, q, w, ORANGE if w != '0' else INK, bold=True, size=20)
    return s


def lump(t, num):
    s = Sheet(700, 330)
    for x0, a, name in ((190, 1, 'front'), (510, 0, 'back')):
        at = view(x0, 205, 165)
        for i in range(3):
            corner, u, v = NET[i, a]
            q = [add(corner, w) for w in ((0, 0, 0), u, add(u, v), v)]
            plus = (i + a) % 2 == 1
            s.poly([at(*p) for p in q], '#fbe6d2' if plus else '#dfe9f2', INK, 2)
            m = at(*(sum(p[j] for p in q) / 4 for j in range(3)))
            s.text(m[0], m[1] - 2, f"{'xyz'[i]} = {a}", bold=True, size=18), s.text(m[0], m[1] + 24, '+' if plus else '−', ORANGE if plus else BLUE, bold=True, size=28)
        s.text(x0 + 10, 26, t[name], bold=True, size=18)
    return s


def bent(t, num):
    s = Sheet(700, 330)
    at = view(250, 210, 215, az=-35, el=24)
    n = 8
    for i in range(n):
        for j in range(n - 1, -1, -1):
            q = [(a / n, b / n) for a, b in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))]
            s.poly([at(a, b, a * b) for a, b in q], '#dfe9f2', '#9db4c4', 1)
    s.line(*at(1, 1, 0), *at(1, 1, 1), GREY, 1.5, dash='5 5'), s.line(*at(1, 0, 0), *at(1, 1, 0), GREY, 1.5, dash='5 5'), s.line(*at(0, 1, 0), *at(1, 1, 0), GREY, 1.5, dash='5 5')
    edges = ((lambda w: (w, 0, 0)), (lambda w: (1, w, w)), (lambda w: (1 - w, 1, 1 - w)), (lambda w: (0, 1 - w, 0)))
    for k, e in enumerate(edges):
        s.arrow(*at(*e(0)), *at(*e(1)), ORANGE if k == 2 else BLUE, 6 if k == 2 else 3.5, head=16 if k == 2 else 12)
    x, y = at(1, 1, 1)
    s.dot(x, y, INK, 5), s.text(x + 14, y + 6, t['corner'], at='start')
    x, y = at(.5, 1, .5)
    s.text(x - 14, y - 24, t['walked'], ORANGE, at='end', bold=True)
    for w, p, dx, dy, where in (('(0, 0, 0)', (0, 0, 0), -10, 8, 'end'), ('(1, 0, 0)', (1, 0, 0), 0, 26, 'middle')):
        x, y = at(*p)
        s.text(x + dx, y + dy, w.replace(',', ';') if num(.5) == '0,5' else w, at=where, size=15)
    return s


def tray(t, num):
    s = Sheet(700, 340)
    x, y, w, h = 80, 290, 130, 220
    s.text(x + w / 2, 30, t['tray'], bold=True, size=18), s.rect(x, y - h, w, h, PALE)
    colours = (GREEN, ORANGE, GREEN, GREY)
    c = ((x, y), (x + w, y), (x + w, y - h), (x, y - h))
    for k in range(4):
        s.arrow(*c[k], *c[(k + 1) % 4], colours[k], 5, head=14)
    for k, (p, q, at) in enumerate(((x + w + 12, y - h / 2, 'start'), (x + w / 2, y - h - 14, 'middle'), (x - 12, y - h / 2, 'end'), (x + w / 2, y + 28, 'middle'))):
        s.text(p, q, t['sides'][k], (ORANGE, GREEN, GREY, GREEN)[k], at=at, bold=True)
    s.arrow(292, 180, 352, 180, GREY, 3), s.text(322, 168, 'P', GREY, bold=True, italic=True, size=19)
    cx, cy, r = 490, 180, 110
    s.text(cx, 30, t['disc'], bold=True, size=18)
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{PALE}"/>')
    pts = [(cx + r * math.cos(a), cy - r * math.sin(a)) for a in (math.radians(4 + 353 * k / 90) for k in range(91))]
    s.curve(pts[:-2], ORANGE, 5), s.arrow(*pts[-4], *pts[-1], ORANGE, 5, head=14)
    s.arrow(cx + 8, cy - 6, cx + r - 6, cy - 6, GREEN, 4, head=11), s.arrow(cx + r - 6, cy + 8, cx + 8, cy + 8, GREEN, 4, head=11)
    s.dot(cx, cy, GREY, 7)
    s.text(cx + 54, cy + 32, t['cancel'], GREEN, bold=True, size=15), s.text(cx - 10, cy - 16, t['point'], GREY, at='middle', bold=True, size=15)
    s.text(cx, cy + r + 30, t['circle'], ORANGE, bold=True)
    return s


def slips(t, num):
    s = Sheet(700, 400)
    a, x0, y0 = 118, 20, 136
    place = {(1, 0): (0, 1), (0, 1): (1, 1), (1, 1): (2, 1), (0, 0): (3, 1), (2, 1): (1, 0), (2, 0): (1, 2)}
    for side, (col, row) in place.items():
        x, y = x0 + a * col, y0 + a * row
        y -= a
        s.rect(x, y, a, a, '#fffdf5', INK, 1.6)
        s.text(x + a / 2, y + a / 2 + 6, f"{'xyz'[side[0]]} = {side[1]}", size=16, bold=True)
        c = ((0, 1), (1, 1), (1, 0), (0, 0))
        for k, (p, q) in enumerate(walk(side)):
            m = 9
            (u, v), (g, h) = (c[k], c[(k + 1) % 4])
            u, v, g, h = (x + m + (a - 2 * m) * u, y + m + (a - 2 * m) * v, x + m + (a - 2 * m) * g, y + m + (a - 2 * m) * h)
            dx, dy = (g - u) * .16, (h - v) * .16
            s.arrow(u + dx, v + dy, g - dx, h - dy, ORANGE if p < q else BLUE, 3.5, head=10)
            mx, my = (u + g) / 2, (v + h) / 2
            s.text(mx + (k == 3) * 14 - (k == 1) * 14, my + 5 + (k == 2) * 15 - (k == 0) * 14, str(RODS.index((min(p, q), max(p, q))) + 1), size=14)
    s.text(385, 60, t['rods'], at='start', bold=True, size=19), s.text(385, 86, t['out'], at='start', size=16)
    at = view(590, 312, 92)
    for p, q in RODS:
        hidden = (0, 0, 0) in (p, q)
        s.line(*at(*p), *at(*q), GREY if hidden else INK, 1.3 if hidden else 2, dash='4 4' if hidden else '')
    for k, (p, q) in enumerate(RODS):
        w = {0: .3, 1: .74}.get(k, .5)
        x, y = at(*(b + w * (c - b) for b, c in zip(p, q, strict=True)))
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="#fff"/>'), s.text(x, y + 5, str(k + 1), GREY if (0, 0, 0) in (p, q) else INK, size=14, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((rows, lump, bent, tray, slips, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
