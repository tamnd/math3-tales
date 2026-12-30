"""The eight pictures of A1 13.1: discs, a loaf, and the cross that stays a cross."""
from math import atan2, cos, degrees, hypot, pi, radians, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import FLAT, S1, S2, SLANT, TABLE, WIDE, A, corner, cross, go, gram

CRUST, DOUGH = '#8a5a24', '#f0d9ae'
DOUBLE = ((2, 0), (0, 2))
TEXT = {
    'en': dict(
        disc='The disc', before='In', after='Out', half1='half the length', half2='half the width', turned='turned by', right='right angle', narrow='too narrow',
        wide='too wide', eigen='eigenvectors: they keep their line', long='long half axis', short='short half axis', names=('wide', 'leaning', 'twice as large', 'flat: (0, 1) goes to 0'), all3='three singular values', two='2 and 0',
        machine='Machine', table='Squared lengths', eig='Its eigenvalues', sing='Singular values', roots='roots', lines='singular values', ball='ball', ell='ellipsoid',
        first='first arm', second='second arm', cols='columns with columns', sym='symmetric',
        shed='In the shed', paper='On paper', r=[('A cross on a disc', 'two arms, right angle'), ('Turn it', 'a little each time'), ('It stays a cross', 'too narrow, right, too wide')],
        q=[('Table of the machine', 'four numbers'), ('Squared lengths', 'symmetric table'), ('Eigenvalues', '45 and 5, take the roots')], end='Singular values', endline='6.71 and 2.24',
        titles=['A disc of radius 1, and what four machines make of it: a wide ellipse, a leaning ellipse, a larger disc and a line',
                'A round loaf with two arrows at a right angle, and the long loaf that comes out, with two arrows of length 5 close together',
                'Three crosses go in, turned by 0, 45 and 90 degrees. They come out with 36.9, 90 and 143.1 degrees between the arms',
                'The arms v1 and v2 of a disc go to the long and the short half axis of an ellipse',
                'An ellipse with its two axes, and two other lines on which the eigenvectors lie',
                'From the matrix 3 0 / 4 5 to the symmetric matrix 25 20 / 20 25, to 45 and 5, and to 6.71 and 2.24',
                'A disc becomes a line of length 4, and a ball becomes an ellipsoid with three half axes',
                'Two roads lead to the singular values: turning a cross, or the symmetric table and its eigenvalues']),
    'vi': dict(
        disc='Hình tròn', before='Đi vào', after='Đi ra', half1='nửa chiều dài', half2='nửa chiều rộng', turned='xoay', right='góc vuông', narrow='quá hẹp',
        wide='quá rộng', eigen='vector riêng: ở nguyên trên đường cũ', long='nửa trục dài', short='nửa trục ngắn', names=('rộng gấp ba', 'ngả sang phải', 'to gấp đôi', 'xẹp: (0; 1) thành 0'), all3='ba giá trị kỳ dị', two='2 và 0',
        machine='Cỗ máy', table='Bình phương độ dài', eig='Trị riêng', sing='Giá trị kỳ dị', roots='lấy căn', lines='giá trị kỳ dị', ball='quả cầu', ell='elipxoit',
        first='cánh thứ nhất', second='cánh thứ hai', cols='cột nhân cột', sym='đối xứng',
        shed='Trong nhà kho', paper='Trên giấy', r=[('Chữ thập trên bìa', 'hai cánh vuông góc'), ('Xoay dần', 'mỗi lần một chút'), ('Vẫn là chữ thập', 'hẹp, vuông, rồi rộng')],
        q=[('Bảng của cỗ máy', 'bốn con số'), ('Bình phương độ dài', 'bảng đối xứng'), ('Trị riêng', '45 và 5, rồi lấy căn')], end='Giá trị kỳ dị', endline='6,71 và 2,24',
        titles=['Hình tròn bán kính 1 và bốn hình mà bốn cỗ máy làm ra: elip nằm ngang, elip ngả sang phải, hình tròn lớn hơn và một đoạn thẳng',
                'Ổ bánh tròn có hai mũi tên vuông góc, và ổ bánh dài chui ra, có hai mũi tên dài 5 nằm sát nhau',
                'Ba chữ thập đi vào, xoay 0, 45 và 90 độ. Khi đi ra, góc giữa hai cánh là 36,9, 90 và 143,1 độ',
                'Hai cánh v1 và v2 của hình tròn biến thành nửa trục dài và nửa trục ngắn của elip',
                'Một elip cùng hai trục của nó, và hai đường thẳng khác chứa các vector riêng',
                'Từ ma trận 3 0 / 4 5 đến ma trận đối xứng 25 20 / 20 25, đến 45 và 5, rồi đến 6,71 và 2,24',
                'Hình tròn thành đoạn thẳng dài 4, và quả cầu thành elipxoit có ba nửa trục',
                'Hai con đường dẫn đến giá trị kỳ dị: xoay chữ thập, hoặc bảng đối xứng và trị riêng của nó']),
}
ONE = ((1, 0), (0, 1))


def blob(s, m, cx, cy, u, fill=DOUGH, stroke=CRUST, opacity=1):
    """What the machine m makes of the disc, with its middle at (cx, cy)."""
    points = [go(m, (cos(i * pi / 90), sin(i * pi / 90))) for i in range(180)]
    s.poly([(cx + x * u, cy - y * u) for x, y in points], fill, stroke, 2, opacity)


def ray(s, p, cx, cy, u, colour, width=3, dash=''):
    s.arrow(cx, cy, cx + p[0] * u, cy - p[1] * u, colour, width, dash)


def square(s, p, q, cx, cy, d=12):
    """The small square that marks a right angle between the directions p and q."""
    a, b = ((v[0] / hypot(*v) * d, -v[1] / hypot(*v) * d) for v in (p, q))
    s.poly([(cx + a[0], cy + a[1]), (cx + a[0] + b[0], cy + a[1] + b[1]), (cx + b[0], cy + b[1])], stroke=INK, width=1.5, closed=False)


def plate(s, m, x, y):
    s.matrix(x - 31, y, m, 28, 24, lambda i, j: (SAND, 1))


def machines(t, num):
    s, u = Sheet(700, 460), 36
    for m, x, y in ((ONE, 80, 100), (WIDE, 280, 100), (SLANT, 530, 100), (DOUBLE, 230, 300), (FLAT, 500, 300)):
        blob(s, m, x, y, u, SAND, INK)
        for p in ((1, 0), (0, 1)):
            q = go(m, p)
            if any(q):
                ray(s, q, x, y, u, ORANGE if p[0] else BLUE)
        if m == ONE:
            s.text(x, 182, t['disc'], bold=True)
        else:
            plate(s, m, x, 156 if y == 100 else 382)
            s.text(x + 44, 184 if y == 100 else 410, t['names'][(WIDE, SLANT, DOUBLE, FLAT).index(m)], at='start', size=15)
        if m == FLAT:
            s.dot(x, y, BLUE, 5)
    for x, y, c, w in ((30, 300, ORANGE, '(1, 0)'), (30, 326, BLUE, '(0, 1)')):
        s.arrow(x, y, x + 30, y, c, 3)
        s.text(x + 40, y + 5, w.replace(',', ';') if num(.5) == '0,5' else w, at='start', size=15)
    return s


def loaf(t, num):
    s, u, y = Sheet(700, 455), 26, 200
    blob(s, ONE, 100, y, u)
    ray(s, (1, 0), 100, y, u, ORANGE)
    ray(s, (0, 1), 100, y, u, BLUE)
    square(s, (1, 0), (0, 1), 100, y, 9)
    s.text(100, y + 58, t['before'], bold=True)
    s.arrow(165, y, 235, y, INK, 3)
    cx = 410
    blob(s, A, cx, y, u)
    p, q = go(A, (1, 0)), go(A, (0, 1))
    ray(s, p, cx, y, u, ORANGE)
    ray(s, q, cx, y, u, BLUE)
    s.text(cx + p[0] * u + 10, y - p[1] * u + 4, '5', at='start', size=17, bold=True)
    s.text(cx + q[0] * u - 12, y - q[1] * u - 4, '5', at='end', size=17, bold=True)
    s.arc(cx, y, 44, degrees(atan2(p[1], p[0])), 90)
    s.text(cx + 24, y - 52, num(corner(p, q), 1) + '°', size=14)
    s.text(cx - 92, y + 70, t['after'], bold=True, at='end')
    n = hypot(1, 3)                       # the long axis has the direction (1, 3), the short axis (3, -1)
    lx, ly, sx, sy = u * S1 / n, 3 * u * S1 / n, 3 * u * S2 / n, u * S2 / n
    ox, oy = 90, 30                       # both measuring lines stand beside the loaf
    s.size(cx + ox, y + oy, cx + ox + lx, y + oy - ly)
    s.text(cx + ox + lx / 2 + 14, y + oy - ly / 2 + 10, f"{num(S1, 2)}  {t['half1']}", at='start')
    dx, dy = -lx - 9, ly + 27
    s.size(cx + dx, y + dy, cx + dx + sx, y + dy + sy)
    s.text(cx + dx + sx + 14, y + dy + sy + 5, f"{num(S2, 2)}  {t['half2']}", at='start')
    return s


def three(t, num):
    s, u, r = Sheet(700, 462), 21, 34
    for k, turn in enumerate((0, 45, 90)):
        x = 105 + 228 * k
        c = radians(turn)
        a, b = (cos(c), sin(c)), (-sin(c), cos(c))
        s.text(x, 24, f"{t['turned']} {turn}°", bold=True)
        blob(s, ONE, x, 76, r, SAND, INK)
        ray(s, a, x, 76, r, ORANGE)
        ray(s, b, x, 76, r, BLUE)
        square(s, a, b, x, 76, 8)
        s.arrow(x, 120, x, 148, INK, 2.5)
        p, q = cross(A, turn)
        blob(s, A, x, 285, u, SAND, INK)
        ray(s, p, x, 285, u, ORANGE)
        ray(s, q, x, 285, u, BLUE)
        lo, hi = (degrees(atan2(v[1], v[0])) for v in (p, q))
        hi += 360 if hi < lo else 0
        if turn == 45:
            square(s, p, q, x, 285, 13)
        else:
            s.arc(x, 285, 24, lo, hi, width=2)
        angle = next(v[3] for v in TABLE if v[0] == turn)
        s.text(x + 60, 330, num(angle, 1) + '°', size=17, bold=True, at='start')
        s.text(x + 60, 352, (t['narrow'], t['right'], t['wide'])[k], at='start', size=15)
    for x, c, w in ((190, ORANGE, t['first']), (370, BLUE, t['second'])):
        s.arrow(x, 444, x + 30, 444, c, 3)
        s.text(x + 40, 449, w, at='start', size=15)
    return s


def special(t, num):
    s, u, y = Sheet(700, 400), 26, 200
    a, b = (sqrt(.5), sqrt(.5)), (-sqrt(.5), sqrt(.5))
    s.text(130, 24, t['before'], bold=True)
    blob(s, ONE, 130, y, 62, SAND, INK)
    ray(s, a, 130, y, 62, ORANGE, 4)
    ray(s, b, 130, y, 62, BLUE, 4)
    square(s, a, b, 130, y)
    s.text(188, y - 46, 'v₁', at='start', size=18, bold=True)
    s.text(74, y - 48, 'v₂', at='end', size=18, bold=True)
    s.arrow(210, y + 40, 270, y + 40, INK, 3)
    cx = 470
    s.text(cx + 40, 392, t['after'], bold=True, at='start')
    blob(s, A, cx, y, u, SAND, INK)
    p, q = go(A, a), go(A, b)
    ray(s, p, cx, y, u, ORANGE, 4)
    ray(s, q, cx, y, u, BLUE, 4)
    square(s, p, q, cx, y)
    s.text(cx + 92, y - p[1] * u + 34, f"σ₁u₁: {num(S1, 2)}", at='start', size=17, bold=True)
    s.text(cx + 92, y - p[1] * u + 56, t['half1'], at='start', size=15)
    s.text(cx + q[0] * u - 12, y - q[1] * u - 8, f"σ₂u₂: {num(S2, 2)}", at='end', size=17, bold=True)
    s.text(cx + q[0] * u - 12, y - q[1] * u + 14, t['half2'], at='end', size=15)
    return s


def famous(t, num):
    s, u, cx, y = Sheet(700, 430), 27, 210, 215
    blob(s, A, cx, y, u, SAND, INK)
    for (a, b), k in (((1, -2), 7.2), ((0, 1), 7)):
        n = hypot(a, b) / k
        s.line(cx - a / n * u, y + b / n * u, cx + a / n * u, y - b / n * u, GREY, 2.5, '8 6')
    a, b = (sqrt(.5), sqrt(.5)), (-sqrt(.5), sqrt(.5))
    ray(s, go(A, a), cx, y, u, ORANGE, 4)
    ray(s, go(A, b), cx, y, u, BLUE, 4)
    square(s, go(A, a), go(A, b), cx, y)
    s.text(cx - 100, y - 172, '(1, −2)' if num(.5) == '0.5' else '(1; −2)', at='end', size=15)
    s.text(cx - 12, y - 176, '(0, 1)' if num(.5) == '0.5' else '(0; 1)', at='end', size=15)
    for k, (c, w, d) in enumerate(((GREY, t['eigen'], '8 6'), (ORANGE, f"{t['long']}: {num(S1, 2)}", ''), (BLUE, f"{t['short']}: {num(S2, 2)}", ''))):
        yy = 180 + 36 * k
        if k == 0:
            s.line(385, yy, 420, yy, c, 2.5, d)
        else:
            s.arrow(385, yy, 420, yy, c, 4)
        s.text(432, yy + 5, w, at='start', size=15)
    return s


def paper(t, num):
    s = Sheet(700, 190)
    s.text(76, 28, t['machine'], bold=True)
    s.matrix(32, 56, A, 42, 40, lambda i, j: (ORANGE if j == 0 else BLUE, .2))
    s.arrow(140, 98, 226, 98, INK, 2.5)
    s.text(183, 84, 'AᵀA', bold=True)
    s.text(302, 28, t['table'], bold=True)
    s.matrix(256, 56, gram(A), 44, 40, lambda i, j: (GREY, .3 if i != j else .12))
    s.text(306, 172, t['sym'], size=15)
    s.text(163, 172, t['cols'], size=14)
    s.arrow(368, 98, 416, 98, INK, 2.5)
    s.text(468, 28, t['eig'], bold=True)
    s.cell(434, 56, 66, 40, '45', ORANGE, .2)
    s.cell(434, 101, 66, 40, '5', BLUE, .2)
    for y in (76, 121):
        s.arrow(510, y, 580, y, INK, 2.5)
    s.text(545, 64, '√', size=18, bold=True)
    s.text(545, 109, '√', size=18, bold=True)
    s.text(627, 28, t['sing'], bold=True)
    s.cell(592, 56, 72, 40, num(S1, 2), ORANGE, .45, bold=True)
    s.cell(592, 101, 72, 40, num(S2, 2), BLUE, .45, bold=True)
    return s


def flat(t, num):
    s = Sheet(700, 250)
    s.line(350, 14, 350, 236, PALE, 1.5)
    blob(s, ONE, 60, 110, 34, SAND, INK)
    ray(s, (1, 0), 60, 110, 34, ORANGE, 3.5)
    ray(s, (0, 1), 60, 110, 34, BLUE, 3.5)
    s.arrow(108, 110, 150, 110, INK, 2.5)
    s.line(170, 110, 306, 110, INK, 6)
    s.arrow(238, 110, 306, 110, ORANGE, 4)
    s.dot(238, 110, BLUE, 5)
    s.size(170, 136, 306, 136, '4', gap=6)
    s.text(175, 214, f"{t['lines']}: {t['two']}", size=15)

    def ball(cx, cy, a, b, c, name, turn=0):
        s.add(f'<g transform="rotate({turn} {cx} {cy})">')
        s.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{a}" ry="{b}" fill="{SAND}" stroke="{INK}" stroke-width="2"/>')
        s.add(f'<path d="M{cx - a} {cy}A{a} {c} 0 0 0 {cx + a} {cy}" fill="none" stroke="{INK}" stroke-width="1.3"/>')
        s.add(f'<path d="M{cx - a} {cy}A{a} {c} 0 0 1 {cx + a} {cy}" fill="none" stroke="{INK}" stroke-width="1.3" stroke-dasharray="5 5"/>')
        s.arrow(cx, cy, cx + a, cy, ORANGE, 3.5)
        s.arrow(cx, cy, cx, cy - b, BLUE, 3.5)
        s.arrow(cx, cy, cx - c * .85, cy + c * .85, GREY, 3.5)
        s.add('</g>')
        s.text(cx, 190, name, size=15)

    ball(418, 110, 34, 34, 11, t['ball'])
    s.arrow(466, 110, 508, 110, INK, 2.5)
    ball(600, 110, 78, 46, 17, t['ell'], -18)
    s.text(520, 222, t['all3'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 354)
    w, h = 196, 68
    for row, (head, steps, colour) in enumerate(((t['shed'], t['r'], ORANGE), (t['paper'], t['q'], BLUE))):
        y = 34 + row * 212
        s.text(12, y - 12 if row == 0 else y + h + 24, head, at='start', bold=True)
        for i, (a, b) in enumerate(steps):
            x = 12 + i * 240
            s.rect(x, y, w, h, colour, INK, r=9, opacity=.12)
            s.text(x + w / 2, y + 29, a, bold=True)
            s.text(x + w / 2, y + 51, b, size=14)
            if i < 2:
                s.arrow(x + w + 4, y + h / 2, x + 236, y + h / 2, INK, 2)
        x = 12 + 480 + w / 2
        s.arrow(x, y + h + 4 if row == 0 else y - 4, x, 136 if row == 0 else 212, INK, 2)
    s.rect(492, 140, w, 68, SAND, INK, r=9)
    s.text(590, 169, t['end'], bold=True)
    s.text(590, 191, t['endline'], size=15)
    return s


def draw(lang, t, num):
    pictures = (machines, loaf, three, special, famous, paper, flat, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
