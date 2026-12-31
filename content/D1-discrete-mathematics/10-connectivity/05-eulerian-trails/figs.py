"""The nine pictures of D1 10.5. The bridges, the walks and the numbers of the parts come from sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import BRIDGES, EIGHT, FIRST, OLIVER, RING, WALK, numbers, places

TEXT = {
    'en': dict(full=dict(M='Market Isle', G='Garden Isle', U='Upper Bank', L='Lower Bank'), short=dict(M='Market', G='Garden', U='Upper', L='Lower'), bead=dict(M='Market', G='Garden', U='Upper', L='Lower'), in_='in', out='out', left='left over',
               stuck='stuck', first='the first walk', rest='what is left', ring='the ring', sewn='sewn together', start='start', end='end',
               road=[('31 failures', 'one bridge always left'), ('In and out', 'a visit uses a pair'), ('More than two odd', '5, 3, 3, 3: impossible'), ('Exactly two odd', '5, 4, 4, 3: it works'), ('Walk until stuck', 'e, f, a, c, g'), ('Sew it in', 'b, h, d and then the walk')],
               titles=['The old town with the bridges a and b, c and d, e, f, g', 'Upper Bank with one pair and one bridge left over; Market Isle with two pairs and one bridge left over', 'The old town with the stones h; the numbers are Market 5, Upper 4, Lower 4, Garden 3',
                       "Oliver's way with the numbers 1 to 7; bridge e is dashed", 'Left: the way e, f, a, c, g. Right: the bridges b, d and h', 'Above: the first walk with the ring at its first place. Below: the walk with all eight bridges in one row', 'Two separate triangles, the number 2 at each corner',
                       'The old town with the numbers 1 to 8 on the bridges b, h, d, e, f, a, c, g', 'Six steps from the failures to the rule']),
    'vi': dict(full=dict(M='Đảo Chợ', G='Đảo Vườn', U='Bờ Trên', L='Bờ Dưới'), short=dict(M='Chợ', G='Vườn', U='Bờ Trên', L='Bờ Dưới'), bead=dict(M='Chợ', G='Vườn', U='Trên', L='Dưới'), in_='vào', out='ra', left='thừa',
               stuck='mắc kẹt', first='chuyến đi thứ nhất', rest='phần còn lại', ring='cái vòng', sewn='sau khi khâu', start='bắt đầu', end='kết thúc',
               road=[('31 lần thất bại', 'lần nào cũng sót một cây'), ('Vào và ra', 'mỗi lần ghé hết một đôi'), ('Hơn hai nơi lẻ', '5, 3, 3, 3: không thể'), ('Đúng hai nơi lẻ', '5, 4, 4, 3: làm được'), ('Đi đến khi mắc kẹt', 'e, f, a, c, g'), ('Khâu vào', 'b, h, d rồi đi tiếp')],
               titles=['Khu phố cổ với các cây cầu a và b, c và d, e, f, g', 'Bờ Trên có một đôi và một cây cầu thừa; Đảo Chợ có hai đôi và một cây cầu thừa', 'Khu phố cổ với hàng đá h; các số là Chợ 5, Bờ Trên 4, Bờ Dưới 4, Vườn 3',
                       'Đường của Oliver với các số từ 1 đến 7; cây cầu e vẽ nét đứt', 'Bên trái: đường e, f, a, c, g. Bên phải: các cây cầu b, d và h', 'Bên trên: chuyến đi thứ nhất với cái vòng ở nơi đầu tiên. Bên dưới: chuyến đi qua cả tám cây cầu trên một hàng', 'Hai tam giác rời nhau, mỗi góc ghi số 2',
                       'Khu phố cổ với các số từ 1 đến 8 trên các cây cầu b, h, d, e, f, a, c, g', 'Sáu bước từ những lần thất bại đến quy tắc']),
}
WATER, WOOD = '#dcecef', '#b98a55'
# both ends of each bridge, the first letter of its name in sums.py first
ENDS = dict(a=((165, 134), (165, 58)), b=((255, 134), (255, 58)), c=((165, 196), (165, 272)), d=((255, 196), (255, 272)), e=((302, 165), (438, 165)), f=((520, 132), (520, 58)), g=((520, 198), (520, 272)), h=((654, 58), (654, 272)))
SPOT = dict(M=(210, 165), G=(520, 165), U=(360, 30), L=(360, 300))


def town(s, t, k=1.0, dx=0, names=EIGHT, way=None, value=None, wide=700, tint=BLUE, words='full', dim=(), ky=None):
    """The old town. way is a walk (start, bridges): then each bridge of it is an arrow with its place in the walk."""
    ky = ky or k

    def p(q):
        return dx + q[0] * k, q[1] * ky
    s.rect(dx, 0, wide * k, 330 * ky, WATER)
    for y in (0, 272):
        s.rect(dx, y * ky, wide * k, 58 * ky, SAND)
        s.line(dx, (y or 58) * ky, dx + wide * k, (y or 58) * ky, INK, 1.4)
    for q, rx in (((210, 165), 96), ((520, 165), 86)):
        x, y = p(q)
        s.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx * k:.1f}" ry="{38 * ky:.1f}" fill="{SAND}" stroke="{INK}" stroke-width="1.4"/>')
    steps = {}
    if way:
        at = places(*way)
        steps = {n: (i + 1, at[i]) for i, n in enumerate(way[1])}
    for n in names:
        a, b = p(ENDS[n][0]), p(ENDS[n][1])
        if n == 'h' and n not in steps:
            for i in range(9):
                x, y = a[0] + (7 if i % 2 else -5) * k, a[1] + (b[1] - a[1]) * (i + .5) / 9
                s.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{17 * k:.1f}" ry="{8.5 * k:.1f}" fill="#a9a398" stroke="{INK}" stroke-width="1"/>')
        elif n in steps:
            if steps[n][1] != EIGHT[n][0]:
                a, b = b, a
            s.arrow(*a, *b, tint, 6 if k > .8 else 4.5, head=17 if k > .8 else 13)
        else:
            s.line(*a, *b, GREY if n in dim else WOOD, 4 if n in dim else 13 * k, '7 8' if n in dim else '')
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        r = 15 if k > .8 else 12
        if n in steps:
            s.dot(mx, my, INK, r, steps[n][0])
            s.text(mx + (r + 11 if a[0] == b[0] else 0), my + (6 if a[0] == b[0] else -r - 7), n, bold=True)
        else:
            s.add(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="1.3"/>')
            s.text(mx, my + 5.5, n, bold=True)
    for q, (x, y) in SPOT.items():
        x, y = p((x, y))
        s.text(x, y + 6, t[words][q] + (f': {value[q]}' if value else ''), bold=k > .8, size=17 if k > .8 else 14)


def bead(s, x, y, word, r=26, stroke=INK):
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="15" fill="{SAND}" stroke="{stroke}" stroke-width="1.6"/>')
    s.text(x, y + 5, word, size=14)


def draw(lang, t, num):
    s = Sheet(700, 330)
    town(s, t, names=BRIDGES)
    s.save('01', lang, t['titles'][0])

    s = Sheet(700, 280)
    cx, cy = 170, 100
    for n, x, way in (('a', 70, 'in_'), ('b', 170, 'out'), ('f', 270, 'left')):
        if way == 'left':
            s.line(cx + (x - cx) * .3, cy + 25, x, 220, ORANGE, 5, '9 8')
        else:
            q = [(x, 220), (cx + (x - cx) * .3, cy + 25)]
            s.arrow(*(q[0] if way == 'in_' else q[1]), *(q[1] if way == 'in_' else q[0]), BLUE, 5, head=15)
        s.text(x, 243, n, bold=True)
        s.text(x, 264, t[way], size=15)
    s.rect(80, 64, 180, 56, SAND, INK, 1.5, 12)
    s.text(cx, 98, t['full']['U'], bold=True)
    s.line(338, 16, 338, 264, '#b9b2a2', 1.2)
    cx, cy = 520, 145
    for n, (x1, y1), (x2, y2), way, col, lx, ly in (('a', (440, 46), (478, 114), 'in_', BLUE, 432, 38), ('b', (562, 114), (600, 46), 'out', BLUE, 608, 38), ('c', (440, 244), (478, 176), 'in_', '#3f8f5a', 432, 262), ('d', (562, 176), (600, 244), 'out', '#3f8f5a', 608, 262)):
        s.arrow(x1, y1, x2, y2, col, 5, head=15)
        s.text(lx, ly, n + ': ' + t[way], bold=True)
    s.line(610, 145, 672, 145, ORANGE, 5, '9 8')
    s.text(650, 130, 'e', bold=True)
    s.text(650, 172, t['left'], size=15)
    s.rect(436, 116, 172, 58, SAND, INK, 1.5, 12)
    s.text(cx, 151, t['full']['M'], bold=True)
    s.save('02', lang, t['titles'][1])

    s = Sheet(700, 330)
    town(s, t, value=numbers(EIGHT))
    s.save('03', lang, t['titles'][2])

    s = Sheet(700, 330)
    town(s, t, way=OLIVER, dim='e', tint=ORANGE)
    s.text(500, 36, t['start'] + ', ' + t['stuck'], size=15, italic=True)
    s.save('04', lang, t['titles'][3])

    s = Sheet(700, 300)
    town(s, t, .49, 2, names=FIRST[1], way=FIRST, words='short', ky=.8)
    town(s, t, .49, 355, names=sorted(RING[1]), words='short', value=numbers({n: EIGHT[n] for n in RING[1]}), ky=.8)
    s.text(173, 286, t['first'], bold=True)
    s.text(527, 286, t['rest'], bold=True)
    s.save('05', lang, t['titles'][4])

    s = Sheet(700, 330)
    at = places(*FIRST)
    xs = [110 + 108 * i for i in range(6)]
    ring = [(xs[0], 150), (xs[0] - 58, 60), (xs[0] + 58, 60)]
    for (a, b), n, (lx, ly) in zip(((0, 1), (1, 2), (2, 0)), RING[1], ((62, 118), (110, 50), (160, 118)), strict=False):
        s.line(*ring[a], *ring[b], ORANGE, 5)
        s.text(lx, ly, n, bold=True)
    bead(s, *ring[1], t['bead']['U'], 32)
    bead(s, *ring[2], t['bead']['L'], 32)
    s.text(110, 26, t['ring'], bold=True)
    for i in range(len(at)):
        if i:
            s.line(xs[i - 1], 150, xs[i], 150, BLUE, 5)
            s.text((xs[i - 1] + xs[i]) / 2, 140, FIRST[1][i - 1], bold=True)
    for i, q in enumerate(at):
        bead(s, xs[i], 150, t['bead'][q], 32)
    s.text(430, 108, t['first'], bold=True)
    s.arrow(350, 186, 350, 222, INK, 2.5)
    s.text(368, 210, t['sewn'], at='start', bold=True)
    at = places(*WALK)
    xs = [40 + 77.5 * i for i in range(9)]
    for i in range(1, 9):
        s.line(xs[i - 1], 280, xs[i], 280, ORANGE if i <= 3 else BLUE, 5)
        s.text((xs[i - 1] + xs[i]) / 2, 266, WALK[1][i - 1], bold=True)
    for i, q in enumerate(at):
        bead(s, xs[i], 280, t['bead'][q], 31)
    s.text(xs[0], 316, t['start'], size=15, italic=True)
    s.text(xs[8], 316, t['end'], size=15, italic=True)
    s.save('06', lang, t['titles'][5])

    s = Sheet(700, 190)
    for x in (200, 500):
        c = [(x - 85, 155), (x, 35), (x + 85, 155)]
        for i in range(3):
            s.line(*c[i], *c[(i + 1) % 3], BLUE, 5)
        for q in c:
            s.dot(*q, INK, 15, 2)
    s.save('07', lang, t['titles'][6])

    s = Sheet(700, 330)
    town(s, t, way=WALK)
    s.save('08', lang, t['titles'][7])

    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('09', lang, t['titles'][8])


both(draw, TEXT)
