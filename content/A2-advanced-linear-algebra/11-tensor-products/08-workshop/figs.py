"""The six pictures of the workshop of A2 11. The numbers come from sums.py."""
import math

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import HONEST, LIAR, PICTURES, STRIPS, TARGETS, WALK, cross, outer

GREEN, RED, WOOD = '#398d76', '#c2410c', '#c9a57a'
PORTER = ('bernard', dict(coat='#4d6b57', hair='#5a4632'))
TEXT = {
    'en': dict(
        before='before', after='after', goal='to be made', yours='your table', beat='beat {}', home='home', left='left lid', right='right lid',
        ticket='the ticket', swapped='left and right exchanged',
        names=['block', 'chessboard', 'cross', 'frame', 'staircase'],
        titles=['Two sets of four saucers with beans. Left 2, 4, 3, 6, right 2, 4, 4, 5, and below them the crosswise products',
                'Two tables. Left 2, −1 and 4, −2, right 2, 1 and 2, 1 with the numbers of the pair at the sides',
                'Two lids with 4 and 6 marks at beat 0 and at beat 4. They turn clockwise. After 4 beats only the left red mark is at the top',
                'A sheet of 4 rows and 6 columns. The squares 0 to 4 stand on a diagonal, and the bean is on square 4 in the top row',
                'Five pictures of 6 by 6 squares. The block has its two strips at the sides',
                'The porter in the back door with a bundle of sticks. Next to him two tables, 2, 6, 1, 3 and 2, 1, 6, 3']),
    'vi': dict(
        before='lúc đầu', after='sau đó', goal='bảng phải làm', yours='bảng của bạn', beat='nhịp {}', home='về chỗ cũ', left='nắp trái', right='nắp phải',
        ticket='tấm phiếu', swapped='đổi chỗ trái và phải',
        names=['khối', 'bàn cờ', 'chữ thập', 'khung', 'cầu thang'],
        titles=['Hai bộ bốn đĩa đậu. Bên trái 2, 4, 3, 6, bên phải 2, 4, 4, 5, bên dưới là hai tích nhân chéo',
                'Hai cái bảng. Bên trái 2; −1 và 4; −2, bên phải 2; 1 và 2; 1, các số của cặp ghi ở cạnh',
                'Hai cái nắp có 4 và 6 vạch ở nhịp 0 và nhịp 4, xoay theo chiều kim đồng hồ. Sau 4 nhịp chỉ vạch đỏ bên trái ở phía trên',
                'Tờ giấy 4 hàng 6 cột. Các ô 0 đến 4 nằm theo đường chéo, hạt đậu ở ô số 4 trên hàng đầu',
                'Năm bức tranh 6 nhân 6 ô. Khối có hai dải giấy ở cạnh',
                'Bác khuân hàng ở cửa sau ôm một bó thanh gỗ. Bên cạnh là hai bảng 2; 6; 1; 3 và 2; 1; 6; 3'])}


def show(n):
    return str(n).replace('-', '−')


def bean(s, x, y, turn=0, r=8, colour='#fdfaf0'):
    s.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r}" ry="{r * .66:.1f}" fill="{colour}" stroke="{INK}" stroke-width="1.4" transform="rotate({turn} {x:.1f} {y:.1f})"/>')


def saucer(s, x, y, n):
    for r, fill in ((41, '#e7eef4'), (30, '#f6f9fb')):
        s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{GREY}" stroke-width="1.5"/>')
    for k in range(n):
        far = 0 if n == 1 or (n > 4 and k == n - 1) else 17
        a = 2 * math.pi * k / (n - 1 if n > 4 else n) + .4
        bean(s, x + far * math.cos(a), y + far * math.sin(a), 40 * k)
    s.text(x + 46, y + 38, n, size=16, bold=True)


def saucers(t, num):
    s = Sheet(700, 272)
    for x, table, key in ((110, HONEST, 'before'), (440, LIAR, 'after')):
        s.text(x + 52, 22, t[key], GREY, size=16)
        for i in (0, 1):
            for j in (0, 1):
                saucer(s, x + 106 * j, 76 + 98 * i, table[i][j])
        p, q = cross(table)
        (a, b), (c, d) = table
        s.text(x + 52, 256, f'{a} · {d} = {p}{"," if num(.5) == "0.5" else ";"}  {b} · {c} = {q}', GREEN if p == q else RED, size=17, bold=True)
    return s


def pair_table(t, num):
    s = Sheet(700, 262)
    goal, (u, v) = TARGETS[0], ((1, 1), (2, 1))
    mine = outer(u, v)
    for x, table, key in ((90, goal, 'goal'), (430, mine, 'yours')):
        s.text(x + 75, 24, t[key], GREY, size=16)
        for i in (0, 1):
            for j in (0, 1):
                right = key == 'goal' or table[i][j] == goal[i][j]
                s.cell(x + 78 * j, 72 + 78 * i, 73, 73, show(table[i][j]), (BLUE if key == 'goal' else GREEN) if right else '#ffffff', .25 if right else 1, bold=True)
    for i in (0, 1):
        for j in (0, 1):
            s.rect(430 + 78 * j, 72 + 78 * i, 73, 73, 'none', GREY, 1.2, 3)
    for k in (0, 1):
        s.text(430 + 78 * k + 36, 60, show(v[k]), ORANGE, size=18, bold=True)
        s.text(408, 72 + 78 * k + 43, show(u[k]), ORANGE, size=18, bold=True)
    return s


def lid(s, x, y, n, beat, r=52):
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PALE}" stroke="{INK}" stroke-width="2.5"/>')
    for k in range(n):
        a = math.radians(90 - 360 * (k + beat) / n)
        c, d = math.cos(a), math.sin(a)
        s.line(x + (r - 17) * c, y - (r - 17) * d, x + (r - 2) * c, y - (r - 2) * d, INK if k else RED, 3 if k else 7)
    s.poly([(x, y - r - 5), (x - 7, y - r - 17), (x + 7, y - r - 17)], fill=GREY)


def turning(s, x, y, r):
    """A short round arrow outside a lid: the lid turns with the clock."""
    c, d, e, f = (g(math.radians(a)) * r for a in (62, 26) for g in (math.cos, math.sin))
    s.path(f'M{x + c:.1f} {y - d:.1f} A{r} {r} 0 0 1 {x + e:.1f} {y - f:.1f}', 'none', GREY, 2.2)
    s.poly([(x + e + 4, y - f + 11), (x + e - 6, y - f + 1), (x + e + 6, y - f - 4)], fill=GREY)


def lids(t, num):
    s = Sheet(700, 236)
    for x, beat in ((96, 0), (440, 4)):
        s.text(x + 74, 24, t['beat'].format(beat), size=16, bold=True)
        lid(s, x, 124, 4, beat)
        lid(s, x + 148, 124, 6, beat)
        turning(s, x, 124, 62)
        turning(s, x + 148, 124, 62)
        s.text(x, 206, t['left'], GREY, size=15)
        s.text(x + 148, 206, t['right'], GREY, size=15)
    s.arrow(315, 124, 362, 124, INK, 2.5)
    return s


def sheet(t, num):
    s = Sheet(700, 262)
    c, x, y = 54, 190, 24
    number = {q: k for k, q in enumerate(WALK[:5])}
    for i in range(4):
        for j in range(6):
            k = number.get((i, j))
            s.cell(x + c * j, y + c * i, c - 4, c - 4, '' if k is None else k, '#ffffff' if k is None else BLUE, 1 if k is None else .2, bold=True)
            if k is None:
                s.rect(x + c * j, y + c * i, c - 4, c - 4, 'none', GREY, 1, 3)
    i, j = WALK[4]
    bean(s, x + c * j + 37, y + c * i + 38, -20, 10)
    return s


def pictures(t, num):
    s = Sheet(700, 196)
    c = 17
    for k, (table, name) in enumerate(zip(PICTURES, t['names'], strict=True)):
        x, y = 42 + 133 * k, 46
        for i in range(6):
            for j in range(6):
                s.rect(x + c * j, y + c * i, c, c, INK if table[i][j] else '#fff', GREY, .8)
        s.text(x + 3 * c, 178, name, size=15, bold=True)
    (u, v), = STRIPS[0]
    for k in range(6):
        s.rect(18, 46 + c * k, c, c, ORANGE if u[k] else '#fff', GREY, .8)
        s.rect(42 + c * k, 22, c, c, ORANGE if v[k] else '#fff', GREY, .8)
    return s


def door(t, num):
    s = Sheet(700, 282)
    s.rect(60, 18, 168, 236, '#3d4560', INK, 3)
    s.rect(228, 18, 46, 236, WOOD, INK, 2)
    s.dot(238, 140, INK, 4)
    s.line(20, 254, 680, 254, INK, 2.5)
    s.add(kit.person(PORTER, 138, 254, 1.25, 1, 20))
    for k, (dx, dy) in enumerate(((84, -26), (88, -8), (80, 10))):
        s.line(122, 146 + 8 * k, 122 + dx, 146 + 8 * k + dy, (WOOD, '#e0bd8f', '#a8835a')[k], 7)
    one = outer((2, 1), (1, 3))
    two = tuple(zip(*one, strict=True))
    for x, table, key in ((330, one, 'ticket'), (526, two, 'swapped')):
        s.text(x + 54, 52, t[key], GREY, size=15)
        for i in (0, 1):
            for j in (0, 1):
                s.cell(x + 56 * j, 70 + 56 * i, 52, 52, table[i][j], (PALE, ORANGE)[i != j], 1 if i == j else .3, bold=True)
    s.arrow(456, 124, 510, 124, INK, 2.5)
    return s


def draw(lang, t, num):
    for i, make in enumerate((saucers, pair_table, lids, sheet, pictures, door)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
