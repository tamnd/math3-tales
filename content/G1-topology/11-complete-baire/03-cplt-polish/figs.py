"""The seven pictures of G1 11.3: tickets, two trees, squares from a strip, stairs that stop, intervals and a guidebook."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import EIGHTHS, room

TEXT = {
    'en': dict(
        floor='floor', apart='here they part', two='two doors', many='endless corridors', compact='compact', open='complete, not compact', nothing='nothing is left',
        rest='same shape again', air='no more stairs', soft='cushion', door='door', large='door 2 in large', page='page 1', page2='the page for region 2', region='region',
        boxes=[('Catalogue', 'a list near each place'), ('Ruler', 'each walk arrives'), ('Polish space', 'both together'),
               ('Tree', 'a door on each floor'), ('Strips', 'tickets for numbers'), ('Guidebook', 'the tree leads anywhere')],
        titles=['A tree of doors. Two tickets go through door 3 and door 1 together and then through doors 4 and 5',
                'Two trees: one with two doors on each floor, one with corridors that do not end',
                'Two strips of paper cut into squares: 8 by 3 into 2, 1 and 2 squares, and 1 by 0.4142 into 2, 2, 2 and more squares',
                'Three flights of stairs with the doors 2, 1 and 2, and then empty air. Oliver is falling towards a cushion',
                'The road from 0 to 1 divided at 1/2, 1/3, 1/4, 1/5, and the part from 1/3 to 1/2 in large, divided at 2/5, 3/7, 4/9',
                'A land covered by four regions, and region 2 in large, covered by four smaller ones. Region 3 of these is shaded',
                'Six steps: catalogue, ruler, Polish space, tree, strips, guidebook']),
    'vi': dict(
        floor='tầng', apart='rẽ hai ngả ở đây', two='hai cửa', many='hành lang vô tận', compact='compact', open='đầy đủ, không compact', nothing='không còn gì',
        rest='vẫn hình dạng cũ', air='hết bậc thang', soft='đệm', door='cửa', large='cửa 2 phóng to', page='trang 1', page2='trang dành cho vùng 2', region='vùng',
        boxes=[('Mục lục', 'danh sách gần mọi chỗ'), ('Thước', 'chuyến nào cũng tới'), ('Không gian Ba Lan', 'có cả hai'),
               ('Cây vé', 'mỗi tầng một cửa'), ('Băng giấy', 'vé cho các số'), ('Sách chỉ đường', 'cây vé dẫn khắp nơi')],
        titles=['Một cây gồm các cửa. Hai tấm vé cùng vào cửa 3 và cửa 1, rồi một vé vào cửa 4, một vé vào cửa 5',
                'Hai cây: một cây có hai cửa ở mỗi tầng, một cây có hành lang dài vô tận',
                'Hai băng giấy cắt thành hình vuông: băng 8 nhân 3 thành 2, 1 và 2 hình, băng 1 nhân 0,4142 thành 2, 2, 2 hình và còn nữa',
                'Ba đoạn cầu thang có cửa 2, 1 và 2, sau đó là khoảng không. Oliver đang rơi xuống tấm đệm',
                'Con đường từ 0 đến 1 chia tại 1/2, 1/3, 1/4, 1/5, và phần từ 1/3 đến 1/2 phóng to, chia tại 2/5, 3/7, 4/9',
                'Một xứ được phủ bằng bốn vùng, và vùng 2 phóng to được phủ bằng bốn vùng nhỏ hơn. Vùng số 3 trong đó được tô đậm',
                'Sáu bước: mục lục, thước, không gian Ba Lan, cây vé, băng giấy, sách chỉ đường']),
}


def landing(s, x, y, doors, step, first=1, mark=(), more=True):
    """A row of doors on a landing. It returns the places of the doors."""
    at = [x + k * step for k in range(doors)]
    s.line(x - 24, y, at[-1] + (52 if more else 24), y, INK, 2)
    for k, u in enumerate(at):
        n = k + first
        s.rect(u - 15, y - 40, 30, 40, ORANGE if n in mark else SAND, INK, 1.5, r=3, opacity=.35 if n in mark else 1)
        s.text(u, y - 14, str(n), bold=n in mark, size=15)
    if more:
        for k in range(3):
            s.dot(at[-1] + 27 + 9 * k, y - 18, INK, 2)
    return at


def tickets(t, num):
    s = Sheet(700, 400)
    a = landing(s, 210, 370, 5, 58, mark=(3,))
    b = landing(s, 210, 250, 5, 58, mark=(1,))
    c = landing(s, 210, 130, 5, 58, mark=(4, 5))
    for k, y in enumerate((370, 250, 130)):
        s.text(150, y - 14, f"{t['floor']} {k + 1}", at='end', size=15)
    for shift, colour, last in ((-4, ORANGE, 3), (4, BLUE, 4)):
        s.line(a[2] + shift, 328, b[0] + shift, 256, colour, 3)
        s.line(b[0] + shift, 208, c[last] + shift, 136, colour, 3)
        s.arrow(c[last] + shift, 88, c[last] + shift, 48, colour, 3)
    s.text(c[3] - 6, 36, '3, 1, 4, ...' if t['floor'] == 'floor' else '3; 1; 4; ...', bold=True, at='end', size=15)
    s.text(c[4] + 6, 36, '3, 1, 5, ...' if t['floor'] == 'floor' else '3; 1; 5; ...', bold=True, at='start', size=15)
    s.text(c[4] + 72, 116, t['apart'], at='start', size=14)
    return s


def trees(t, num):
    s = Sheet(700, 330)

    def grow(x, y, wide, depth, sides, top):
        if depth == 0:
            return
        if depth == 1 and sides > 2:  # the third floor only as a hint: three short lines for each door
            for k in (-1, 0, 1):
                s.line(x, y, x + 4 * k, y - 40, ORANGE, 1.1)
            return
        for k in range(sides):
            if sides == 2:
                u = x + (-.5 + k) * wide
                next_wide = wide / 2
            else:
                u, next_wide = x - wide / 2 + wide * k / 4.5, wide / 5.3
            s.line(x, y, u, y - top, BLUE if sides == 2 else ORANGE, 2 if depth > 1 else 1.4)
            s.dot(u, y - top, INK, 3 if depth > 1 else 2)
            grow(u, y - top, next_wide, depth - 1, sides, top)
        if sides > 2 and wide > 40:
            for j in range(3):
                s.dot(x + wide / 2 - 14 + 7 * j, y - top, ORANGE, 2)

    grow(170, 270, 150, 4, 2, 58)
    grow(510, 270, 300, 3, 5, 77)
    for x in (170, 510):
        s.dot(x, 270, INK, 5)
    s.text(170, 24, t['two'], size=15)
    s.text(510, 24, t['many'], size=15)
    s.text(170, 304, t['compact'], bold=True)
    s.text(510, 304, t['open'], bold=True)
    return s


def strips(t, num):
    s = Sheet(700, 270)

    def cut(x, y, w, h, turns):
        whole = (x, y, w, h)
        for turn in range(turns):
            side, colour = min(w, h), (BLUE, ORANGE)[turn % 2]
            for k in range(int(max(w, h) / side + 1e-6)):
                s.rect(x, y, side, side, colour, INK, 1.4, opacity=.22)
                if side > 24:
                    s.text(x + side / 2, y + side / 2 + 6, str(k + 1), bold=True, size=16 if side > 40 else 14)
                if w > h:
                    x, w = x + side, w - side
                else:
                    y, h = y + side, h - side
        s.rect(*whole, 'none', INK, 2.5)

    x, y, w, h = 30, 60, 288, 108
    cut(x, y, w, h, 3)
    s.text(x + w / 2, y - 14, '8', size=15)
    s.text(x - 14, y + h / 2 + 5, '3', size=15)
    s.text(x + w / 2, y + h + 32, '3/8:  2, 1, 2' if num(.5) == '0.5' else '3/8:  2; 1; 2', bold=True)
    s.text(x + w / 2, y + h + 56, t['nothing'], size=15)
    x, w = 380, 290
    h = w * (2**.5 - 1)
    cut(x, y, w, h, 5)
    s.text(x + w / 2, y - 14, '1', size=15)
    s.text(x - 8, y + h / 2 + 5, 'x', size=15, italic=True, at='end')
    s.text(x + w / 2, y + h + 32 - 12, '√2 − 1:  2, 2, 2, ...' if num(.5) == '0.5' else '√2 − 1:  2; 2; 2; ...', bold=True)
    s.text(x + w / 2, y + h + 44, t['rest'], size=15)
    return s


def stairs(t, num):
    s = Sheet(700, 400)
    x, y = 40, 370
    for floor, door in enumerate(EIGHTHS):
        pts = [(x, y)]
        for _ in range(4):
            pts += [(pts[-1][0], pts[-1][1] - 21), (pts[-1][0] + 22, pts[-1][1] - 21)]
        s.curve(pts, INK, 3)
        x, y = pts[-1]
        s.line(x, y, x + 74, y, INK, 3)
        s.rect(x + 22, y - 54, 34, 54, ORANGE, INK, 1.5, r=3, opacity=.3)
        s.text(x + 39, y - 20, str(door), bold=True, size=17)
        s.text(x + 39, y + 22, f"{t['floor']} {floor + 1}", size=14)
        x += 74
    s.line(x, y, x, y + 40, GREY, 2, '4 5')
    s.add(kit.person('oliver', x + 40, y + 92, .85, 1))
    s.arrow(x + 40, y + 110, x + 40, y + 176, GREY, 2, '5 5')
    s.rect(x - 14, 332, 108, 26, BLUE, INK, 1.5, r=12, opacity=.35)
    s.text(x + 40, 379, t['soft'], size=14)
    s.text(x + 16, y - 34, t['air'], at='start', size=15)
    return s


def intervals(t, num):
    s, x0, wide = Sheet(700, 330), 40, 620
    X = lambda v: x0 + float(v) * wide
    s.line(X(0), 102, X(1), 102, INK, 2)
    for a in range(1, 16):
        lo, hi = room([a])
        s.rect(X(lo), 58, X(hi) - X(lo), 44, ORANGE if a == 2 else BLUE, '#fff', 2, opacity=.35 if a % 2 == 0 else .18)
        if a < 6:
            s.text((X(lo) + X(hi)) / 2, 86, str(a), bold=True, size=17 if a < 4 else 14)
    for v, w in ((1, '1'), (1 / 2, '1/2'), (1 / 3, '1/3'), (1 / 4, '1/4'), (1 / 5, '1/5')):
        s.text(X(v), 124, w, size=14)
    s.text(X(0), 124, '0', size=14)
    s.text(X(.75), 44, f"{t['door']} 1", size=15)
    s.text(X(5 / 12), 44, f"{t['door']} 2", size=15)
    lo, hi = room([2])
    Z = lambda v: x0 + float((v - lo) / (hi - lo)) * wide
    s.poly([(X(lo), 132), (X(hi), 132), (Z(hi), 214), (Z(lo), 214)], ORANGE, opacity=.12)
    s.line(Z(lo), 260, Z(hi), 260, INK, 2)
    for b in range(1, 18):
        c, d = room([2, b])
        s.rect(Z(c), 216, Z(d) - Z(c), 44, BLUE, '#fff', 2, opacity=.35 if b % 2 == 0 else .18)
        if b < 7:
            s.text((Z(c) + Z(d)) / 2, 244, f'2, {b}' if num(.5) == '0.5' and b < 4 else f'2; {b}' if b < 4 else str(b), bold=True, size=16 if b < 4 else 14)
    for v, w in ((lo, '1/3'), (room([2, 1])[1], '2/5'), (room([2, 2])[1], '3/7'), (room([2, 3])[1], '4/9'), (hi, '1/2')):
        s.text(Z(v), 282, w, size=14)
    s.text(350, 312, t['large'], size=15)
    return s


def guide(t, num):
    s = Sheet(700, 330)

    def blob(x, y, rx, ry, turn, words, colour, opacity, bold=False, inside=''):
        s.add((f'<g clip-path="url(#{inside})">' if inside else '') + f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{colour}" fill-opacity="{opacity}" stroke="{colour}" stroke-width="2.5" transform="rotate({turn} {x} {y})"/>' + ('</g>' if inside else ''))
        if words:
            s.text(x, y + 6, words, bold=bold, size=17)

    land = 'M52 160C36 74 110 44 196 62C280 34 356 90 342 160C348 244 256 280 194 254C108 280 58 240 52 160Z'
    s.add(f'<clipPath id="land-g113"><path d="{land}"/></clipPath><clipPath id="part-g113"><ellipse cx="520" cy="152" rx="150" ry="106" transform="rotate(12 520 152)"/></clipPath>')
    s.path(land, fill=PALE, opacity=.6)
    for x, y, rx, ry, turn, n in ((116, 110, 100, 66, -12, 1), (110, 214, 104, 64, 14, 3), (268, 218, 104, 62, -12, 4)):
        blob(x, y, rx, ry, turn, str(n), BLUE, .12, inside='land-g113')
    blob(252, 126, 82, 58, 12, '2', ORANGE, .2, True)
    s.path(land, stroke=INK, width=2.5)
    s.text(190, 300, t['page'], size=15)
    s.line(300, 78, 500, 44, GREY, 1.2, '5 5')
    s.line(292, 178, 430, 246, GREY, 1.2, '5 5')
    for x, y, rx, ry, turn, n in ((430, 100, 100, 74, -20, 1), (446, 206, 100, 68, 20, 2), (606, 222, 110, 66, -12, 4)):
        blob(x, y, rx, ry, turn, '', BLUE, .1, inside='part-g113')
        s.text(x + (-4 if y > 150 and x < 500 else 12 if x < 500 else -16), y + (14 if y < 150 else 2), f'2, {n}' if num(.5) == '0.5' else f'2; {n}', size=17)
    blob(586, 116, 96, 72, 18, '', ORANGE, .42, inside='part-g113')
    s.text(580, 124, '2, 3' if num(.5) == '0.5' else '2; 3', bold=True, size=17)
    s.add(f'<ellipse cx="520" cy="152" rx="150" ry="106" fill="none" stroke="{ORANGE}" stroke-width="3" transform="rotate(12 520 152)"/>')
    s.text(520, 300, t['page2'], size=15)
    return s


def way(t, num):
    s = Sheet(700, 204)
    s.road(t['boxes'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((tickets, trees, strips, stairs, intervals, guide, way)):
        make(t, num).save(f'0{i + 1}', lang, t['titles'][i])


both(draw, TEXT)
