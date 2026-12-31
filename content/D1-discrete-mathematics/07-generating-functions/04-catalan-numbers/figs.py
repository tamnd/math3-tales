"""The eight pictures of D1 7.4. Every way to hang the shirts is drawn from the lists of sums.py."""
import sys
from math import cos, pi, sin
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import CC, FOUR, C, D, derivative, signs, times, ways

sys.path.append(str(Path(__file__).parents[1]))
from washing import washing

GREEN, WHITE = '#398d76', '#ffffff'
TEXT = {
    'en': dict(
        first='the first shirt', inside='inside: a row of k shirts', right='right of it: a row of n − k shirts', left='{} inside, {} on the right:  {} · {} = {}',
        moved='1 + xC·C', square='D·D', names=['C', 'C·C'], out='one peg out, and a 1 in front', peg='times the peg', back='one peg back',
        rows=['shirts', 'hills', 'pentagon', 'product'],
        road=[('The first shirt', 'inside and to the right'), ('A sum of pairs', '1, 1, 2, 5, 14, 42'), ('One equation', 'C = 1 + xC·C'),
              ('Make a square', 'the root of 1 − 4x'), ('The derivative', 'a rule with one step'), ('The formula', 'one card, no walk')],
        titles=['Five ways to hang three shirts: three in a row, one full and one empty shirt in both orders, one shirt with two in it, three one inside the other',
                'A rope with a first shirt. A row of shirts hangs inside it, and another row hangs to its right',
                'Fourteen ways for four shirts in four groups, with 0, 1, 2 and 3 shirts inside the first one',
                'Three lines: 1, 1, 2, 5, 14, 42; then 1, 2, 5, 14, 42, 132; then 1, 1, 2, 5, 14, 42 again',
                'The line 1, −2, −2, −4, −10, −28 and its square 1, −4, 0, 0, 0, 0',
                'The cards 1, −2, −2, −4, −10 become 0, −2, −4, −12, −40 and move one peg back',
                'Five columns and four rows. Each column shows a way to hang three shirts, a path over hills, a pentagon cut into three triangles and a product of four letters with brackets',
                'Six steps: the first shirt, a sum of pairs, one equation, make a square, the derivative, the formula']),
    'vi': dict(
        first='chiếc áo đầu hàng', inside='bên trong: một hàng k chiếc', right='bên phải: một hàng n − k chiếc', left='{} chiếc bên trong, {} chiếc bên phải:  {} · {} = {}',
        moved='1 + xC·C', square='D·D', names=['C', 'C·C'], out='dời một kẹp, thêm số 1 ở đầu', peg='nhân với số của kẹp', back='lùi một kẹp',
        rows=['áo', 'đồi', 'ngũ giác', 'tích'],
        road=[('Chiếc áo đầu hàng', 'bên trong và bên phải'), ('Tổng các cặp', '1, 1, 2, 5, 14, 42'), ('Một phương trình', 'C = 1 + xC·C'),
              ('Tạo bình phương', 'căn của 1 − 4x'), ('Đạo hàm', 'chỉ cần một thẻ trước'), ('Công thức', 'đọc thẻ, khỏi đi bộ')],
        titles=['Năm cách treo ba chiếc áo: ba chiếc một hàng, một áo chứa một áo và một áo trống theo hai thứ tự, một áo chứa hai áo, ba áo lồng vào nhau',
                'Một sào áo có chiếc đầu hàng. Bên trong nó là một hàng áo, bên phải nó là một hàng áo khác',
                'Mười bốn cách treo bốn chiếc áo chia thành bốn nhóm, có 0, 1, 2 và 3 chiếc trong áo đầu hàng',
                'Ba sợi dây: 1, 1, 2, 5, 14, 42; rồi 1, 2, 5, 14, 42, 132; rồi lại 1, 1, 2, 5, 14, 42',
                'Dây 1, −2, −2, −4, −10, −28 và bình phương của nó 1, −4, 0, 0, 0, 0',
                'Các thẻ 1, −2, −2, −4, −10 thành 0, −2, −4, −12, −40 rồi lùi một kẹp',
                'Năm cột, bốn hàng. Mỗi cột có một cách treo ba chiếc áo, một đường qua đồi, một ngũ giác cắt thành ba tam giác và một tích bốn chữ có dấu ngoặc',
                'Sáu bước: chiếc áo đầu hàng, tổng các cặp, một phương trình, tạo bình phương, đạo hàm, công thức']),
}
GAP, SLEEVE = 5, 9


def size(shirt, u=1.0):
    """Width with the sleeves and height of a shirt with all that is in it."""
    if not shirt:
        return (22 + 2 * SLEEVE) * u, 30 * u
    parts = [size(c, u) for c in shirt]
    return sum(w for w, _ in parts) + (len(parts) - 1) * 2 * u + (12 + 2 * SLEEVE) * u, max(h for _, h in parts) + 20 * u


def shirt_at(s, x, y, shirt, u=1.0, fill=WHITE, inner=WHITE):
    """One shirt with its left end at x and its collar at y."""
    w, h = size(shirt, u)
    a, b = x + SLEEVE * u, x + w - SLEEVE * u
    m, n = (a + b) / 2, 6 * u
    s.path(f'M{a:.1f} {y:.1f}H{m - n:.1f}Q{m:.1f} {y + 8 * u:.1f} {m + n:.1f} {y:.1f}H{b:.1f}L{x + w:.1f} {y + 11 * u:.1f}L{x + w - 5 * u:.1f} {y + 17 * u:.1f}L{b:.1f} {y + 13 * u:.1f}V{y + h:.1f}H{a:.1f}V{y + 13 * u:.1f}'
           f'L{x + 5 * u:.1f} {y + 17 * u:.1f}L{x:.1f} {y + 11 * u:.1f}Z', fill, INK, 1.3)
    at = a + 6 * u
    for c in shirt:
        shirt_at(s, at, y + 14 * u, c, u, inner, inner)
        at += size(c, u)[0] + 2 * u


def rope(s, x, y, shirts, u=1.0, colours=(WHITE, WHITE, WHITE), width=None):
    """Shirts on a rope whose middle is at x. The first shirt, those in it, and those to its right have their colours."""
    total = sum(size(c, u)[0] for c in shirts) + GAP * u * (len(shirts) - 1)
    half = (width or total + 16) / 2
    s.line(x - half, y, x + half, y, GREY, 2)
    at = x - total / 2
    for k, c in enumerate(shirts):
        shirt_at(s, at, y - 1, c, u, colours[2] if k else colours[0], colours[2] if k else colours[1])
        at += size(c, u)[0] + GAP * u


CUT = ('#a9c8ec', '#f2cda4', '#c9e0d8')


def five(t, num):
    s = Sheet(700, 128)
    for k, shirts in enumerate(ways(3)):
        x = 72 + k * 139
        s.rect(x - 66, 8, 132, 112, SAND, None, 0, 6)
        rope(s, x, 28, shirts, .92, width=122)
    return s


def split(t, num):
    s = Sheet(700, 230)
    s.line(30, 40, 670, 40, GREY, 2.5)
    shirt_at(s, 60, 39, ((), (), ()), 1.9, CUT[0], CUT[1])
    x = 372
    for shirt in ((), ((),), ()):
        shirt_at(s, x, 39, shirt, 1.5, CUT[2], CUT[2])
        x += size(shirt, 1.5)[0] + 10
    s.text(200, 26, t['first'], bold=True, size=15)
    s.text(200, 168, t['inside'], size=15)
    s.text(505, 168, t['right'], size=15)
    s.text(200, 200, 'C', size=20, bold=True)
    s.text(505, 200, 'C', size=20, bold=True)
    s.text(213, 205, 'k', size=14, italic=True)
    s.text(526, 205, 'n − k', size=14, italic=True)
    s.text(352, 198, '·', size=24, bold=True)
    return s


def fourteen(t, num):
    s = Sheet(700, 420)
    spots = {0: (10, 0, 5), 1: (10, 1, 2), 2: (353, 1, 2), 3: (10, 2, 5)}
    for k, group in enumerate(FOUR):
        x0, row, _ = spots[k]
        y = 24 + row * 132
        a, b = C[k], C[3 - k]
        s.text(x0 + 2, y, t['left'].format(k, 3 - k, a, b, a * b), at='start', size=14, bold=True)
        for i, shirts in enumerate(group):
            wide = 132 if row != 1 else 164
            x = x0 + i * (wide + 5) + wide / 2
            s.rect(x - wide / 2, y + 10, wide, 104 if k == 3 else 92, SAND, None, 0, 6)
            rope(s, x, y + 28, shirts, .74, CUT, width=wide - 12)
    return s


def again(t, num):
    s = Sheet(700, 340)
    at = washing(s, 170, 46, C[:6], 76, name=t['names'][0], hot=(0,), w=46)
    washing(s, 170, 146, CC[:6], 76, name=t['names'][1], colour=ORANGE, w=46)
    washing(s, 170, 264, [1] + CC[:5], 76, name=t['moved'], colour=ORANGE, hot=(0,), hot_colour=BLUE, w=46)
    for k in range(5):
        s.arrow(at(k) + 8, 192, at(k + 1) - 8, 238, GREY, 1.8, head=9)
    s.text(395, 334, t['out'], size=15, italic=True)
    return s


def minus(v):
    return str(v).replace('-', '−')


def root(t, num):
    s = Sheet(700, 250)
    square = times(D, D)[:6]
    washing(s, 160, 46, [minus(v) for v in D[:6]], 80, name='D', w=48)
    s.arrow(360, 104, 360, 132, GREY, 2)
    washing(s, 160, 166, [minus(v) for v in square], 80, name=t['square'], colour=GREEN, hot=(0, 1), w=48)
    return s


def trick(t, num):
    s = Sheet(700, 370)
    line = D[:6]
    at = washing(s, 150, 46, [minus(v) for v in line], 82, name='D', w=50)
    scaled = [n * v for n, v in enumerate(line)]
    for n, v in enumerate(scaled):
        s.arrow(at(n), 94, at(n), 142, GREY, 1.8, head=9)
        s.text(at(n) + 9, 120, f'· {n}', at='start', size=15, bold=True)
        s.rect(at(n) - 27, 148, 54, 32, WHITE, ORANGE, 1.6, 3)
        s.text(at(n), 170, minus(v), GREY if n == 0 else INK, bold=n > 0)
        if n:
            s.arrow(at(n) - 8, 186, at(n - 1) + 10, 252, INK, 1.8, head=9)
    s.line(at(0) - 32, 188, at(0) + 32, 140, GREY, 2.5)
    washing(s, 150, 280, [minus(v) for v in derivative(line)], 82, name='D′', colour=GREEN, w=50)
    s.text(360, 356, f"{t['peg']}, {t['back']}", size=15, italic=True)
    return s


def triangles(shirts, low, high):
    """The triangle on the edge from low to high, and then the triangles on both sides of it. Each comes with its side: 0, 1 inside, 2 right."""
    if not shirts:
        return []
    third = low + len(signs(shirts[0])) // 2 + 1
    inside, right = triangles(shirts[0], low, third), triangles(shirts[1:], third, high)
    return [((low, third, high), 0)] + [(tri, 1) for tri, _ in inside] + [(tri, 2) for tri, _ in right]


def brackets(shirts, letters):
    if not shirts:
        return letters
    k = len(signs(shirts[0])) // 2 + 1
    return f'({brackets(shirts[0], letters[:k])}{brackets(shirts[1:], letters[k:])})'


def relatives(t, num):
    s = Sheet(700, 372)
    for j, y in enumerate((52, 150, 256, 344)):
        s.text(12, y + 4, t['rows'][j], at='start', size=15, bold=True)
    for k, shirts in enumerate(ways(3)):
        x = 150 + k * 121
        s.rect(x - 58, 10, 116, 352, SAND, None, 0, 8, .75)
        rope(s, x, 28, shirts, .8, CUT, width=106)
        height, u = 0, 16
        word = signs(shirts)
        first = len(signs(shirts[:1])) - 1
        s.line(x - 52, 164, x + 52, 164, GREY, 1.5)
        for i, c in enumerate(word):
            new = height + (1 if c == '(' else -1)
            s.line(x + (i - 3) * u, 164 - height * u, x + (i - 2) * u, 164 - new * u, BLUE if i in (0, first) else ORANGE if i < first else GREEN, 3)
            height = new
        corner = [(x + 46 * sin(pi + pi / 5 + 2 * pi * i / 5), 262 - 46 * cos(pi + pi / 5 + 2 * pi * i / 5)) for i in range(5)]
        for tri, side in triangles(shirts, 0, 4):
            s.poly([corner[v] for v in tri], CUT[side], INK, 1.5, 1, True)
        for px, py in corner:
            s.dot(px, py, INK, 3)
        s.text(x, 348, brackets(shirts, 'abcd'), size=15)
        s.text(x, 189, word, size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (five, split, fourteen, again, root, trick, relatives, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
