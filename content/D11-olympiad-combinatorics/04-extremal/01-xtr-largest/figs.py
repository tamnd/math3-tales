"""The pictures of D11 4.1: the round table, the two tries, the child with the most, the bench and the floor."""
from math import cos, radians, sin

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import BENCH, FLAT_HILL, HILL, MOST, STAIR, unhappy

WOOD = '#e9dcc3'
TEXT = {
    'en': dict(rule='left + right, and half of it', example='2 and 4 give 3', needs='needs', stair='the stair', hill='the hill', flat='the flat hill', most='the most', roof='nobody is above 12',
               step=['the most', 'after 1 step', 'after 2 steps', 'after 4 steps'], left='and so on', owes='owes', bench='the bench has no end', floor=['the smallest', 'its neighbours', 'and theirs'],
               road=[('Choose', 'the number of sweets'), ('Why it exists', 'only eight heaps'), ('Look there', 'no neighbour is above')],
               got='All eight heaps are equal.',
               titles=['A round table with eight plates. Three of them show the rule: 2, 3 and 4',
                       'Three rings of eight heaps. In the stair from 1 to 8 the chairs with 1 and 8 fail, in the hill the chairs with 1 and 5, and in the flat hill the 1 and the two outer 4s',
                       'Three columns of sweets, each as high as the line at 12', 'Four round tables: the number 12 spreads from one chair to all eight',
                       'A bench with the numbers from minus 3 to 5, a stair that goes on to both sides', 'A floor of square tiles. The number 7 spreads from one tile to its neighbours and on',
                       'Three boxes: choose, why it exists, look there']),
    'vi': dict(rule='trái + phải, rồi chia đôi', example='2 và 4 cho ra 3', needs='phải là', stair='cầu thang', hill='quả đồi', flat='đồi đỉnh phẳng', most='nhiều nhất', roof='không ai vượt quá 12',
               step=['đứa nhiều nhất', 'sau 1 bước', 'sau 2 bước', 'sau 4 bước'], left='cứ thế mãi', owes='nợ', bench='ghế dài không có đầu nào', floor=['số nhỏ nhất', 'bốn viên bên cạnh', 'rồi những viên kế tiếp'],
               road=[('Chọn', 'số kẹo'), ('Vì sao tồn tại', 'chỉ có tám đống'), ('Nhìn vào đó', 'bên cạnh không thể hơn')],
               got='Cả tám đống bằng nhau.',
               titles=['Bàn tròn có tám chiếc đĩa. Ba chiếc đĩa minh họa luật: 2, 3 và 4',
                       'Ba vòng tròn, mỗi vòng tám đống kẹo. Ở cầu thang từ 1 đến 8, ghế có 1 và ghế có 8 bị sai. Ở quả đồi, ghế có 1 và ghế có 5 bị sai. Ở đồi đỉnh phẳng, ghế có 1 và hai số 4 phía ngoài bị sai',
                       'Ba cột kẹo, cột nào cũng cao đúng đến vạch 12', 'Bốn chiếc bàn tròn: số 12 lan từ một ghế ra cả tám ghế',
                       'Chiếc ghế dài với các số từ âm 3 đến 5, như bậc thang kéo dài về hai phía', 'Nền gạch vuông. Số 7 lan từ một viên sang các viên bên cạnh rồi đi tiếp',
                       'Ba chiếc hộp: chọn, vì sao tồn tại, nhìn vào đó']),
}


def place(cx, cy, r, i):
    """Chair i of eight. Chair 1 is at the top, and the numbers run with the clock."""
    a = radians(90 - 45 * i)
    return cx + r * cos(a), cy - r * sin(a)


def table(s, cx, cy, r, heaps, plate=21, bad=(), strong=()):
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r - plate - 10}" fill="{WOOD}"/>')
    for i, h in enumerate(heaps):
        x, y = place(cx, cy, r, i)
        fill = BLUE if i in strong else ('#fff' if h == '' else SAND)
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{plate}" fill="{fill}" stroke="{ORANGE if i in bad else GREY}" stroke-width="{5 if i in bad else 1.2}"/>')
        s.text(x, y + 6, h, '#fff' if i in strong else INK, size=18 if plate > 16 else 15, bold=True)


def problem(t, num):
    s = Sheet(700, 330)
    table(s, 200, 165, 125, ['', '', 2, 3, 4, '', '', ''], 24)
    s.add('<circle cx="200" cy="165" r="1" fill="none"/>')
    s.path('M176 190C160 150 184 146 190 138L212 138C218 146 242 150 226 190z', '#d8c39a', INK, 1.5)
    s.line(188, 140, 214, 140, INK, 2.5)
    x, y = 430, 150
    for k, (v, strong) in enumerate(((2, False), (3, True), (4, False))):
        s.dot(x + 85 * k, y, BLUE if strong else SAND, 26)
        s.text(x + 85 * k, y + 7, v, '#fff' if strong else INK, size=20, bold=True)
    s.arrow(x + 27, y, x + 57, y, GREY, 2)
    s.arrow(x + 143, y, x + 113, y, GREY, 2)
    s.text(x + 85, y - 50, t['rule'], size=17, bold=True)
    s.text(x + 85, y + 62, t['example'], size=17)
    return s


def tries(t, num):
    s = Sheet(700, 300)
    for cx, heaps, name in ((125, STAIR, t['stair']), (355, HILL, t['hill']), (580, FLAT_HILL, t['flat'])):
        wrong = unhappy(heaps)
        table(s, cx, 138, 82, heaps, 18, bad=[c - 1 for c, _, _ in wrong])
        for chair, _, want in wrong:
            x, y = place(cx, 138, 82, chair - 1)
            dx, dy = {1: (0, -28), 8: (-22, -27), 5: (0, 38), 4: (20, 38), 6: (-20, 38)}[chair]
            s.text(x + dx, y + dy, f"{t['needs']} {num(float(want))}", size=15)
        s.text(cx, 288, name, size=17, bold=True)
    return s


def most(t, num):
    s = Sheet(700, 345)
    base, unit = 262, 18
    roof = base - MOST * unit
    for x, strong in ((190, False), (330, True), (470, False)):
        for k in range(MOST):
            s.rect(x - 32, base - (k + 1) * unit + 2, 64, unit - 4, ORANGE if strong else BLUE, r=6, opacity=.85 if strong else .45)
        s.text(x, base + 28, MOST, size=18, bold=True)
    s.line(110, roof, 550, roof, INK, 2.5)
    s.text(560, roof + 5, '12', at='start', bold=True)
    s.text(330, roof - 18, t['roof'])
    s.text(330, base + 48, t['most'], size=15)
    s.path(f'M190 {base + 38}V{base + 66}H278M382 {base + 66}H470V{base + 38}', stroke=GREY, width=1.8)
    s.text(330, base + 72, '12 + 12 = 24', size=17, bold=True)
    return s


def spread(t, num):
    s = Sheet(700, 225)
    for k, steps in enumerate((0, 1, 2, 4)):
        known = {i for i in range(8) if min(i, 8 - i) <= steps}
        table(s, 92 + 172 * k, 95, 62, [MOST if i in known else '' for i in range(8)], 15, strong=known)
        s.text(92 + 172 * k, 200, t['step'][k], size=15)
    return s


def bench(t, num):
    s = Sheet(700, 300)
    x0, w, base, unit = 62, 64, 200, 22
    s.line(20, base, 680, base, INK, 2)
    for i, v in enumerate(BENCH):
        x = x0 + i * w
        if v > 0:
            s.rect(x + 8, base - v * unit, w - 16, v * unit, BLUE, r=3, opacity=.6)
        elif v < 0:
            s.rect(x + 8, base, w - 16, -v * unit, ORANGE, r=3, opacity=.55)
        s.text(x + w / 2, base - v * unit - 9 if v >= 0 else base - v * unit + 20, num(v), size=17, bold=True)
    s.text(30, base - 12, '. . .', size=20)
    s.text(668, base - 12, '. . .', size=20)
    s.text(x0 + 1.5 * w, 120, t['owes'], size=15)
    s.text(470, 290, t['bench'], size=15)
    s.arrow(x0 + 1.5 * w, 128, x0 + 1.5 * w, base - 8, GREY, 1.5, head=8)
    return s


def floor(t, num):
    s = Sheet(700, 330)
    c, x0, y0 = 44, 40, 11
    for i in range(7):
        for j in range(7):
            d = abs(i - 3) + abs(j - 3)
            x, y = x0 + j * c, y0 + i * c
            fill, op = (ORANGE, .8) if d == 0 else (BLUE, .6) if d == 1 else (BLUE, .25) if d == 2 else (SAND, 1)
            s.rect(x, y, c - 3, c - 3, fill, r=3, opacity=op)
            if d <= 2:
                s.text(x + (c - 3) / 2, y + 27, 7, size=18, bold=True)
    for k, (fill, op) in enumerate(((ORANGE, .8), (BLUE, .6), (BLUE, .25))):
        y = 90 + 55 * k
        s.rect(410, y, 30, 30, fill, r=3, opacity=op)
        s.text(455, y + 21, t['floor'][k], at='start', size=17)
    return s


def road(t, num):
    s = Sheet(700, 150)
    s.road(t['road'], w=204)
    s.text(350, 128, t['got'], size=17, bold=True)
    return s


def draw(lang, t, num):
    for k, make in enumerate((problem, tries, most, spread, bench, floor, road)):
        make(t, num).save(f'{k + 1:02}', lang, t['titles'][k])


both(draw, TEXT)
