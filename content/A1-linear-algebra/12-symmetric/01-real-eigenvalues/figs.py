"""The nine pictures of A1 12.1: two teapots on springs, and what a symmetric matrix does to arrows."""
from math import atan2, cos, hypot, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import A3, TURN, B, K, X, Y, dot, times

BROWN, SKY, STEP = '#a5744f', '#6f9bbd', 58
TEXT = {
    'en': dict(
        brown='brown', blue='blue', one='spring 1', two='spring 2', three='spring 3', wall='wall', mark='mark', diagonal='diagonal',
        same='symmetric', not_same='not symmetric', push='push', answer='answer', crooked='crooked', straight='straight', steps='steps', forces='forces of the hands',
        right='right angle', turn='the quarter turn', springs='the springs', none='no arrow keeps its line', two_lines='two lines stay', dots='two ways to multiply',
        equal='equal', differ='not equal', real='real numbers', i='numbers with i', mirror='mirror image', own='its own mirror image', comma=',', x1='steps of the brown teapot', x2='steps of the blue teapot',
        boxes=[('Symmetric matrix', 'the same both ways'), ('Rule of two sides', 'A may change sides'), ('Real eigenvalues', 'no i can get in'), ('Right angles', 'if eigenvalues differ')],
        titles=['Two walls, two carts with teapots, and three springs between them',
                'Three matrices: two are symmetric about the diagonal, and one is not',
                'Three pushes of the two carts: steps 1 and 0 need the forces 2 and −1, steps 1 and 1 need 1 and 1, steps 1 and −1 need 3 and −3',
                'Sixteen pushes in a circle with the direction of their answers. Two perpendicular dashed lines show where both agree',
                'Two cards: the quarter turn has no line that stays, and the springs have two',
                'Two arrows x and y and four products: 3 and 3 for the symmetric matrix, 14 and 9 for the other',
                'The plane of complex numbers with a number, its mirror image below the real axis, and a real number on the axis',
                'Two lines of the matrix B that cross at 45 degrees',
                'From the symmetric matrix to the rule, and from the rule to real eigenvalues and to right angles']),
    'vi': dict(
        brown='nâu', blue='xanh', one='lò xo 1', two='lò xo 2', three='lò xo 3', wall='tường', mark='vạch', diagonal='đường chéo chính',
        same='đối xứng', not_same='không đối xứng', push='cú đẩy', answer='lời đáp', crooked='lệch', straight='thẳng', steps='số bước', forces='lực của đôi tay',
        right='góc vuông', turn='quay một phần tư vòng', springs='các lò xo', none='không mũi tên nào giữ đường của mình', two_lines='hai đường được giữ', dots='nhân theo hai cách',
        equal='bằng nhau', differ='khác nhau', real='trục số thực', i='các số có i', mirror='ảnh trong gương', own='trùng với ảnh của mình', comma=';', x1='số bước của ấm nâu', x2='số bước của ấm xanh',
        boxes=[('Ma trận đối xứng', 'hai chiều như nhau'), ('Quy tắc đổi bên', 'A đứng bên nào cũng được'), ('Giá trị riêng thực', 'không có i'), ('Góc vuông', 'nếu giá trị riêng khác nhau')],
        titles=['Hai bức tường, hai chiếc xe chở ấm trà và ba lò xo nối giữa chúng',
                'Ba ma trận: hai ma trận đối xứng qua đường chéo chính, một ma trận không đối xứng',
                'Ba cú đẩy hai chiếc xe: bước 1 và 0 cần lực 2 và −1, bước 1 và 1 cần lực 1 và 1, bước 1 và −1 cần lực 3 và −3',
                'Mười sáu cú đẩy xếp thành vòng tròn cùng phương của lời đáp. Hai đường đứt nét vuông góc là nơi chúng trùng nhau',
                'Hai tấm thẻ: phép quay một phần tư vòng không giữ đường nào, các lò xo giữ hai đường',
                'Hai mũi tên x và y cùng bốn tích: 3 và 3 với ma trận đối xứng, 14 và 9 với ma trận kia',
                'Mặt phẳng số phức có một số, ảnh của nó ở phía dưới trục thực, và một số thực nằm trên trục',
                'Hai đường của ma trận B cắt nhau 45 độ',
                'Từ ma trận đối xứng đến quy tắc, rồi từ quy tắc đến giá trị riêng thực và góc vuông']),
}


def teapot(s, x, y, colour, k=1.0):
    """A teapot that stands on the point (x, y)."""
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({k})">'
          f'<path d="M22 -14C36 -16 34 -34 45 -37" fill="none" stroke="{INK}" stroke-width="9"/><path d="M22 -14C36 -16 34 -34 45 -37" fill="none" stroke="{colour}" stroke-width="6"/>'
          f'<path d="M-24 -30C-46 -34 -44 -4 -22 -10" fill="none" stroke="{INK}" stroke-width="7"/><path d="M-24 -30C-46 -34 -44 -4 -22 -10" fill="none" stroke="{colour}" stroke-width="4"/>'
          f'<path d="M-14 0C-34 -6 -32 -38 -12 -40H12C32 -38 34 -6 14 0z" fill="{colour}" stroke="{INK}" stroke-width="1.6"/>'
          f'<path d="M-13 -40C-10 -50 10 -50 13 -40z" fill="{colour}" stroke="{INK}" stroke-width="1.6"/><circle cx="0" cy="-51" r="4" fill="{colour}" stroke="{INK}" stroke-width="1.6"/></g>')


def spring(s, x1, x2, y, n=9):
    step, points = (x2 - x1 - 16) / n, [(x1, y), (x1 + 8, y)]
    points += [(x1 + 8 + step * (i + .5), y + (8 if i % 2 else -8)) for i in range(n)]
    s.curve([*points, (x2 - 8, y), (x2, y)], '#777', 2)


def rail(s, y, moved=(0, 0), names=None):
    """The rail with its three springs. The marks are at 240 and 460. Returns the places of the two carts."""
    marks, places = (240, 460), tuple(m + STEP * d for m, d in zip((240, 460), moved, strict=True))
    for x in (30, 658):
        s.rect(x, y - 52, 12, 66, '#d8cfba', INK, 1.2)
    s.line(42, y + 14, 658, y + 14, INK, 2)
    for x in marks:
        s.line(x, y + 14, x, y + 26, INK, 1.5)
    a, b = places
    for x1, x2 in ((42, a - 30), (a + 30, b - 30), (b + 30, 658)):
        spring(s, x1, x2, y - 8)
    for x, colour in ((a, BROWN), (b, SKY)):
        s.rect(x - 30, y - 16, 60, 18, '#e9dcc0', INK, 1.4, 3)
        for dx in (-16, 16):
            s.dot(x + dx, y + 8, INK, 6)
        teapot(s, x, y - 16, colour)
    if names:
        for x, name in zip(places, names, strict=True):
            s.text(x, y - 82, name, bold=True, size=15)
    return places


def carts(t, num):
    s = Sheet(700, 210)
    rail(s, 120, names=(t['brown'], t['blue']))
    for x, name in ((126, t['one']), (350, t['two']), (574, t['three'])):
        s.text(x, 92, name, size=14)
    for x in (240, 460):
        s.text(x, 166, t['mark'], '#666', size=14)
    s.text(62, 172, t['wall'], '#666', size=14)
    s.text(640, 172, t['wall'], '#666', size=14)
    s.arrow(300, 190, 400, 190, INK, 1.5, head=9)
    s.text(290, 195, '+', at='end', size=17, bold=True)
    return s


def folded(t, num):
    s = Sheet(700, 316)
    pairs = ['#8fbf8a', '#e2b45c', '#b79bd0']

    def colour(m):
        def fill(i, j):
            if i == j:
                return '#8d8d8d', .22
            k = {(0, 1): 0, (0, 2): 1, (1, 2): 2}[min(i, j), max(i, j)]
            return (pairs[k], .6) if m[i][j] == m[j][i] else ((ORANGE, .5) if i < j else (BLUE, .4))
        return fill

    for x, m, w, word in ((40, K, 58, t['same']), (258, A3, 58, t['same']), (530, B, 58, t['not_same'])):
        rows = [[num(v, 0) for v in r] for r in m]
        y = 66 + (3 - len(m)) * 32
        wide, high = s.matrix(x, y, rows, w, 58, fill=colour(m))
        s.line(x - 14, y - 14, x + wide + 14, y + high + 14, INK, 1.6, '6 5')
        for i, r in enumerate(rows):
            s.dot(x + w / 2 + i * (w + 5), y + 29 + i * 63, '#f1f1f1', 15)
            s.text(x + w / 2 + i * (w + 5), y + 34 + i * 63, r[i])
        s.text(x + wide / 2, 34, word, bold=True)
    s.line(40, 288, 90, 288, INK, 1.6, '6 5')
    s.text(100, 293, t['diagonal'], at='start', size=14)
    return s


def three_pushes(t, num):
    s = Sheet(700, 560)
    for r, push in enumerate(((1, 0), (1, 1), (1, -1))):
        y, force = 140 + 170 * r, times(K, push)
        places = rail(s, y, push)
        word = t['crooked'] if r == 0 else t['straight']
        c = t['comma']
        s.text(30, y - 104, f"{t['push']} ({num(push[0], 0)}{c} {num(push[1], 0)}), {t['answer']} ({num(force[0], 0)}{c} {num(force[1], 0)}): {word}", at='start', bold=True, size=15)
        for mark, x, d, f in zip((240, 460), places, push, force, strict=True):
            if d:
                s.arrow(mark, y + 32, x, y + 32, ORANGE, 3, head=10)
            length = 24 * f
            s.arrow(x - length / 2, y - 80, x + length / 2, y - 80, BLUE, 4, head=11)
            s.text(x + (length / 2 + 14 if f > 0 else -length / 2 + 14), y - 75, num(f, 0), BLUE, 'start', bold=True)
    s.arrow(200, 548, 240, 548, ORANGE, 3, head=10)
    s.text(250, 553, t['steps'], at='start', size=14)
    s.arrow(370, 548, 410, 548, BLUE, 4, head=11)
    s.text(420, 553, t['forces'], at='start', size=14)
    return s


def card(s, cx, cy, r, m, lines=(), n=16, tail=.42):
    """Arrows all round, each with the direction of its answer at the tip."""
    for a in lines:
        x, y = cos(a) * r * 1.62, sin(a) * r * 1.62
        s.line(cx - x, cy + y, cx + x, cy - y, INK, 1.6, '7 6')
    for i in range(n):
        a = 2 * pi * i / n
        x, y = cos(a), sin(a)
        u, v = times(m, (x, y))
        long = hypot(u, v)
        s.arrow(cx, cy, cx + r * x, cy - r * y, ORANGE, 2, head=8)
        s.arrow(cx + r * x, cy - r * y, cx + r * (x + tail * u / long), cy - r * (y + tail * v / long), BLUE, 3, head=9)


def compass(t, num):
    s, cx, cy, r = Sheet(700, 470), 300, 235, 130
    card(s, cx, cy, r, K, (pi / 4, 3 * pi / 4))
    s.arrow(60, cy, 556, cy, GREY, 1, head=8)
    s.arrow(cx, 462, cx, 8, GREY, 1, head=8)
    s.text(694, cy + 26, t['x1'], '#666', 'end', size=14)
    s.text(cx + 12, 18, t['x2'], '#666', 'start', size=14)
    c = t['comma']
    s.text(476, 74, f"(1{c} 1): {t['answer']} = {t['push']}", at='start', bold=True, size=15)
    s.text(476, 416, f"(1{c} −1): {t['answer']} = 3 × {t['push']}", at='start', bold=True, size=15)
    s.arrow(560, 330, 600, 330, ORANGE, 2, head=8)
    s.text(610, 335, t['push'], at='start', size=14)
    s.arrow(560, 356, 600, 356, BLUE, 3, head=9)
    s.text(610, 361, t['answer'], at='start', size=14)
    return s


def turn_and_springs(t, num):
    s = Sheet(700, 370)
    for cx, m, lines, name, word in ((180, TURN, (), t['turn'], t['none']), (520, K, (pi / 4, 3 * pi / 4), t['springs'], t['two_lines'])):
        card(s, cx, 185, 85, m, lines, n=12 if m is TURN else 16)
        s.text(cx, 24, name, bold=True)
        s.text(cx, 358, word, size=15)
    s.line(350, 40, 350, 330, PALE, 2)
    return s


def change_sides(t, num):
    s, c = Sheet(700, 300), t['comma']
    p = s.plane(36, 218, 46, (0, 4), (0, 3), numbers=False)
    for v, name, colour in ((X, 'x', ORANGE), (Y, 'y', BLUE)):
        s.arrow(*p(0, 0), *p(*v), colour, 3.5)
        q = p(*v)
        s.text(q[0] + 14, q[1] - 6, f"{name} = ({v[0]}{c} {v[1]})", colour, 'start', bold=True, size=15)
    for r, (m, name, fine) in enumerate(((K, 'K', t['same']), (B, 'B', t['not_same']))):
        y0 = 24 + r * 146
        s.text(300, y0 + 2, f"{name}: {fine}", at='start', bold=True, size=15)
        one, two = times(m, X), times(m, Y)
        for i, (left, a, b) in enumerate(((f'{name}x · y', one, Y), (f'x · {name}y', X, two))):
            y = y0 + 14 + 40 * i
            sums = [p * q for p, q in zip(a, b, strict=True)]
            s.rect(300, y, 386, 34, '#f3efe6', '#cbbf9f', 1.2, 6)
            s.text(312, y + 22, left, at='start', size=15, bold=True)
            v = f"({num(a[0], 0)}{c} {num(a[1], 0)}) · ({num(b[0], 0)}{c} {num(b[1], 0)}) = {num(sums[0], 0)} {'+' if sums[1] >= 0 else '−'} {num(abs(sums[1]), 0)} ="
            s.text(640, y + 22, v, at='end', size=15)
            s.text(662, y + 22, num(dot(a, b), 0), '#2f7d4f' if m is K else ORANGE, bold=True, size=18)
        s.text(686, y0 + 112, t['equal'] if m is K else t['differ'], '#2f7d4f' if m is K else ORANGE, 'end', bold=True, size=15)
    return s


def mirror(t, num):
    s = Sheet(700, 340)
    ox, oy, u = 180, 170, 62
    s.rect(40, 160, 600, 20, '#dfe8ee', None, r=0, opacity=.8)
    s.arrow(40, oy, 650, oy, INK, 1.8)
    s.arrow(ox, 330, ox, 12, GREY, 1.5, head=9)
    s.text(645, oy + 32, t['real'], at='end', size=15, bold=True)
    s.text(ox - 12, 24, t['i'], '#666', 'end', size=14)
    x, y = ox + 2 * u, oy - 1.7 * u
    s.line(x, y, x, 2 * oy - y, BLUE, 1.6, '6 5')
    s.dot(x, y, ORANGE, 8)
    s.dot(x, 2 * oy - y, BLUE, 8)
    s.text(x + 18, y + 6, 'λ', ORANGE, 'start', bold=True, size=20)
    s.text(x + 18, 2 * oy - y + 6, 'λ', BLUE, 'start', bold=True, size=20)
    s.line(x + 17, 2 * oy - y - 13, x + 30, 2 * oy - y - 13, BLUE, 2)
    s.text(x + 42, 2 * oy - y + 5, t['mirror'], BLUE, 'start', size=15)
    x = ox + 5 * u
    s.dot(x, oy, ORANGE, 8)
    s.ring(x, oy, 15, 15, BLUE, 2.2, None)
    s.text(x, oy - 28, t['own'], size=15)
    for k, name in ((1, 'i'), (-1, '−i')):
        s.dot(ox, oy - k * u, INK, 5)
        s.text(ox - 14, oy - k * u + 5, name, at='end', bold=True)
    return s


def slanted(t, num):
    s, cx, cy, r = Sheet(700, 380), 400, 190, 105
    card(s, cx, cy, r, B, (0, -pi / 4))
    points = [(cx + 178 * cos(a * pi / 180), cy + 178 * sin(a * pi / 180)) for a in range(2, 44)]
    s.curve(points, INK, 2)
    s.text(cx + 200, cy + 84, '45°', at='start', bold=True, size=18)
    c = t['comma']
    s.text(cx - 184, cy - 12, f"(1{c} 0): {t['answer']} = 2 × {t['push']}", at='end', bold=True, size=15)
    s.text(cx - 132, cy - 118, f"(1{c} −1): {t['answer']} = {t['push']}", at='end', bold=True, size=15)
    s.arrow(560, 330, 600, 330, ORANGE, 2, head=8)
    s.text(610, 335, t['push'], at='start', size=14)
    s.arrow(560, 356, 600, 356, BLUE, 3, head=9)
    s.text(610, 361, t['answer'], at='start', size=14)
    return s


def road(t, num):
    s = Sheet(700, 200)
    spots = [(12, 66), (246, 66), (480, 14), (480, 118)]
    for (x, y), (title, line) in zip(spots, t['boxes'], strict=True):
        s.rect(x, y, 208, 66, '#f3efe6', INK, 1.5, 8)
        s.text(x + 104, y + 28, title, bold=True)
        s.text(x + 104, y + 50, line, size=14)
    s.arrow(220, 99, 244, 99, INK, 2)
    s.arrow(454, 90, 478, 56, INK, 2)
    s.arrow(454, 108, 478, 142, INK, 2)
    return s


def draw(lang, t, num):
    pictures = (carts, folded, three_pushes, compass, turn_and_springs, change_sides, mirror, slanted, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


assert round(atan2(1, 1) / pi, 2) == .25
both(draw, TEXT)
