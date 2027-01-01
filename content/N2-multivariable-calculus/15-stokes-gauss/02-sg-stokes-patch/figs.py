"""The eight pictures of N2 15.2. The labels of the net come from sums.py."""
from math import cos, hypot, pi, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import MESHES, S, T, drain, net

TEXT = {
    'en': dict(
        beam='beam', alice='Alice', oliver='Oliver', space='in space', plan='the flat map, from above', hoop='hoop', n='n', east='east', north='north', top='top',
        rings=('top ring', 'second ring', 'third ring', 'lowest ring'), around='round from the east, over the north', total='all 32 labels together:', first='first mesh', second='second mesh', common='common thread',
        rect='laid flat', rib='east rib', back='the same rib, walked back', point='top point', whole='all four', hole='hole', line='line without values',
        road=[('The side first', 'above plus, below minus'), ('Two neighbours', 'one thread, two walks'), ('Only the hoop', 'inner threads fall out'),
              ('Four rings', '1 + 3 + 5 + 7 sixteenths'), ('The bell laid flat', 'Green, and then the curl'), ('The hole', 'one mesh without a label')],
        titles=['Oliver has his head in a bell of net that hangs from a beam and counts −3.10. Alice stands on a stool on a table, looks from above and counts +3.10',
                'The net over its hoop in space and on a flat map, with the east, the top and the walk round the hoop against the clock',
                'The 32 labels in four rows and eight columns. Four of them are negative. Together they make 3.10',
                'Two neighbouring meshes with the walks round them. On the common thread the arrows go in opposite directions, +0.12 and −0.12',
                'Four rings with an outer walk and an inner walk back: 1, 3, 5 and 7 sixteenths of π. Together they are one disc with the walk π round its edge',
                'A rectangle with the sides top point, east rib, hoop and east rib back, and beside it the bell with the cut along the east rib',
                'A flat net over a hole: every mesh has the sum 0, the middle mesh has a question mark, and the walk round the hoop gives 2π. Beside it a bell crossed by the upright line over the hole',
                'Six boxes: the side first, two neighbours, only the hoop, four rings, the bell laid flat, the hole']),
    'vi': dict(
        beam='xà nhà', alice='Alice', oliver='Oliver', space='trong không gian', plan='bản đồ phẳng, nhìn từ trên', hoop='vành', n='n', east='đông', north='bắc', top='đỉnh',
        rings=('vòng trên cùng', 'vòng thứ hai', 'vòng thứ ba', 'vòng dưới cùng'), around='đi một vòng từ phía đông, qua phía bắc', total='cả 32 nhãn cộng lại:', first='mắt thứ nhất', second='mắt thứ hai', common='sợi chung',
        rect='trải phẳng', rib='gân phía đông', back='vẫn gân ấy, đi ngược lại', point='điểm đỉnh', whole='cả bốn', hole='lỗ', line='không có giá trị',
        road=[('Chọn phía trước', 'trên cộng, dưới trừ'), ('Hai mắt cạnh nhau', 'một sợi, hai lượt đi'), ('Chỉ còn cái vành', 'sợi trong triệt tiêu'),
              ('Bốn vòng', '1 + 3 + 5 + 7 phần 16'), ('Trải phẳng quả chuông', 'Green, rồi tới rot'), ('Cái lỗ', 'một mắt không có nhãn')],
        titles=['Oliver chui đầu vào quả chuông lưới treo trên xà nhà và đếm được −3,10. Alice đứng trên chiếc ghế đẩu đặt trên bàn, nhìn từ trên xuống và đếm được +3,10',
                'Tấm lưới trên vành trong không gian và trên bản đồ phẳng, có phía đông, đỉnh và lối đi quanh vành ngược chiều kim đồng hồ',
                'Ba mươi hai nhãn xếp thành bốn hàng, tám cột. Bốn nhãn có dấu trừ. Cộng lại được 3,10',
                'Hai mắt lưới cạnh nhau và các lối đi quanh chúng. Trên sợi chung, hai mũi tên ngược chiều nhau, +0,12 và −0,12',
                'Bốn vòng, mỗi vòng có lối đi ở ngoài và lối về ở trong: 1, 3, 5 và 7 phần mười sáu của π. Cộng lại thành một hình tròn với lối đi π quanh mép',
                'Một hình chữ nhật có các cạnh là điểm đỉnh, gân phía đông, vành và gân phía đông đi ngược lại, bên cạnh là quả chuông có vết rạch dọc gân phía đông',
                'Một tấm lưới phẳng trên cái lỗ: mắt nào cũng có tổng bằng 0, mắt giữa có dấu hỏi, lối đi quanh vành cho 2π. Bên cạnh là quả chuông bị đường thẳng đứng trên lỗ xuyên qua',
                'Sáu ô: chọn phía trước, hai mắt cạnh nhau, chỉ còn cái vành, bốn vòng, trải phẳng quả chuông, cái lỗ']),
}
CIRCLE = [2 * pi * k / 72 for k in range(73)]


class Space:
    """A view from above and from the south: east goes right, north goes back, up goes up."""

    def __init__(self, x0, y0, unit, az=28, el=24):
        self.o, self.u, self.a, self.e = (x0, y0), unit, radians(az), radians(el)

    def __call__(self, x, y, z=0):
        x, y, z = float(x), float(y), float(z)
        right, back = x * cos(self.a) + y * sin(self.a), y * cos(self.a) - x * sin(self.a)
        return self.o[0] + self.u * right, self.o[1] - self.u * (z * cos(self.e) + back * sin(self.e))


def bell(s, q, colour=GREY, width=1.4, ribs=T[:-1]):
    for r in S[1:-1]:
        s.curve([q(*net(r, t)) for t in CIRCLE], colour, width)
    for t in ribs:
        s.curve([q(*net(k / 20, t)) for k in range(21)], colour, width)


def way(s, points, colour=ORANGE, width=3.5, head=13, heads=(1,)):
    """A curve with arrow heads at the given parts of its length."""
    s.curve(points if 1 not in heads else points[:-1], colour, width)
    for part in heads:
        k = max(2, round(part * (len(points) - 1)))
        j = k - 1
        while j and hypot(points[k][0] - points[j][0], points[k][1] - points[j][1]) < 1.4 * head:
            j -= 1
        (a, b), (c, d) = points[j], points[k]
        size = hypot(c - a, d - b)
        u, v = (c - a) / size * head, (d - b) / size * head
        s.poly([(c, d), (c - u - .45 * v, d - v + .45 * u), (c - u + .45 * v, d - v - .45 * u)], colour)


def round_mark(s, x, y, r, against=True, colour=INK):
    pts = [(x + r * cos(a), y - r * sin(a)) for a in (radians(20 + 290 * k / 24) for k in range(25))]
    way(s, pts if against else [(2 * x - a, b) for a, b in pts], colour, 2.2, 9)


def kitchen(t, num):
    s = Sheet(700, 400)
    s.rect(20, 22, 660, 16, SAND, INK), s.text(40, 62, t['beam'], at='start', size=14)
    s.line(20, 380, 680, 380, INK, 2)
    x0, y0, a, high = 215, 283, 105, 105
    side = lambda r: (r, high * (1 - (r / a)**2))  # noqa: E731
    s.line(x0, 38, x0, y0 - high, INK, 2)
    s.add(kit.person('oliver', x0 - 4, 380, 1.35, 1, 150))
    dome = [(x0 + r, y0 - side(r)[1]) for r in (a * (k / 20 - 1) for k in range(41))]
    s.poly(dome, BLUE, None, opacity=.07), s.curve(dome, GREY, 2)
    for f in (-.7, -.38, 0, .38, .7):
        s.curve([(x0 + f * a * k / 20, y0 - high * (1 - (k / 20)**2)) for k in range(21)], GREY, 1.2)
    for r in (.25, .5, .75):
        s.ring(x0, y0 - high * (1 - r * r), r * a, r * a * .16, GREY, 1.2, '')
    s.ring(x0, y0, a, a * .16, INK, 4, '')
    for x, y in ((x0 - 62, y0 - 38), (x0 + 60, y0 - 40)):
        s.rect(x - 16, y - 16, 32, 32, '#ffffff', INK, 1.2, r=4), round_mark(s, x, y, 9, x > x0)
    s.rect(350, 296, 190, 10, SAND, INK), s.line(368, 306, 368, 380, INK, 4), s.line(522, 306, 522, 380, INK, 4)
    s.rect(365, 248, 70, 8, SAND, INK), s.line(374, 256, 370, 296, INK, 3), s.line(426, 256, 430, 296, INK, 3)
    s.line(382, 146, x0 + 74, y0 - 50, GREY, 1.6, '5 5')
    s.add(kit.person('alice', 400, 248, 1.3, -1, -25), kit.cat(600, 380, .9, INK, -1))
    s.text(470, 140, t['alice'], at='start', size=15), s.text(470, 166, num(3.10, 2, True), at='start', size=20, bold=True)
    s.text(70, 330, t['oliver'], size=15), s.text(70, 356, num(-3.10, 2), size=20, bold=True)
    return s


def map_net(s, x0, y0, R, labels=False, colour=GREY):
    for r in S[1:-1]:
        s.ring(x0, y0, r * R, colour=colour, width=1.4, dash='')
    for t in T[:-1]:
        s.line(x0, y0, x0 + R * cos(t), y0 - R * sin(t), colour, 1.4)


def two_views(t, num):
    s = Sheet(700, 360)
    q = Space(185, 245, 135)
    s.text(185, 24, t['space'], bold=True), s.text(520, 24, t['plan'], bold=True)
    s.poly([q(cos(a), sin(a)) for a in CIRCLE], BLUE, opacity=.07)
    bell(s, q)
    way(s, [q(cos(a), sin(a)) for a in CIRCLE], heads=(.12, .45, .72))
    at, n = net(.6, -2.5), (1.2 * cos(-2.5), 1.2 * sin(-2.5), 1)
    size = sum(c * c for c in n)**.5
    s.dot(*q(*at), INK, 4), s.arrow(*q(*at), *q(*(a + .62 * c / size for a, c in zip(at, n, strict=True))), INK, 3.5, head=13)
    tip = q(*(a + .62 * c / size for a, c in zip(at, n, strict=True)))
    s.text(tip[0] - 8, tip[1] - 6, t['n'], bold=True, at='end')
    for p, name, dx, dy in (((1, 0, 0), t['east'], 10, 20), ((0, 0, 1), t['top'], 0, -12)):
        x, y = q(*p)
        s.dot(x, y, INK, 4.5), s.text(x + dx, y + dy, name, size=14)
    x0, y0, R = 520, 190, 128
    s.ring(x0, y0, R, colour=BLUE, dash=''), map_net(s, x0, y0, R)
    way(s, [(x0 + R * cos(a), y0 - R * sin(a)) for a in CIRCLE], heads=(.12, .45, .72))
    s.dot(x0 + R, y0, INK, 4.5), s.dot(x0, y0, INK, 4.5)
    s.text(x0 + R + 26, y0 + 5, t['east'], at='middle', size=14), s.text(x0, y0 - R - 10, t['north'], size=14)
    s.text(x0, y0 + R + 26, t['hoop'], size=15), s.text(185, 342, t['hoop'], size=15)
    return s


def labels(t, num):
    s = Sheet(700, 282)
    x0, y0, w, h = 128, 50, 62, 40
    s.text(x0 + 4 * (w + 4), 30, t['around'], size=15)
    for i, row in enumerate(MESHES):
        s.text(x0 - 10, y0 + i * (h + 5) + 26, t['rings'][i], at='end', size=14)
        for j, m in enumerate(row):
            s.cell(x0 + j * (w + 4), y0 + i * (h + 5), w, h, num(m, 2, True), ORANGE if m < -.005 else BLUE, max(.05, min(.55, abs(m))))
    total = sum(round(m, 2) for row in MESHES for m in row)
    s.text(x0 + 4 * (w + 4), 262, f"{t['total']} {num(total, 2, True)}", bold=True)
    return s


def polar(x0, y0, R):
    return lambda r, a: (x0 + R * r * cos(a), y0 - R * r * sin(a))


def neighbours(t, num):
    s = Sheet(700, 360)
    p = polar(190, 342, 318)
    for j in (0, 1):
        ring = [p(1, T[j] + k * pi / 80) for k in range(21)] + [p(.62, T[j + 1] - k * pi / 80) for k in range(21)]
        s.poly(ring, SAND if j else BLUE, GREY, 1.5, opacity=1 if j else .1)
        lo, hi, a, b = .655, .965, T[j] + .055, T[j + 1] - .055
        side = [[p(hi, a + (b - a) * k / 20) for k in range(21)], [p(lo, b + (a - b) * k / 20) for k in range(21)]]
        other = {0: [(p(lo, a), p(hi, a), GREY), (p(hi, b), p(lo, b), ORANGE)], 1: [(p(lo, a), p(hi, a), ORANGE), (p(hi, b), p(lo, b), GREY)]}[j]
        for pts in side:
            way(s, pts, GREY, 2.5, 11)
        for u, v, colour in other:
            s.arrow(*u, *v, colour, 4.5 if colour == ORANGE else 2.5, head=15 if colour == ORANGE else 11)
        x, y = p(.81, (a + b) / 2)
        s.text(x, y - 4, t['first'] if j == 0 else t['second'], size=14), s.text(x, y + 20, num(MESHES[3][j], 2, True), bold=True, size=18)
    x, y = p(1.05, pi / 4)
    s.line(x, y, 470, 92, GREY, 1.2)
    s.text(478, 72, t['common'], at='start', bold=True)
    s.text(478, 98, f"{num(.1226, 2, True)}   {t['first']}", at='start', size=15), s.text(478, 122, f"{num(-.1226, 2)}   {t['second']}", at='start', size=15)
    s.text(545, 330, t['hoop'], at='start', size=15), s.line(540, 325, p(1, .1)[0] + 6, p(1, .1)[1] + 2, GREY, 1.2)
    return s


def rings(t, num):
    s = Sheet(700, 230)
    R, y0 = 58, 104
    for i in range(5):
        x0 = 72 + 139 * i
        a, b = (S[i], S[i + 1]) if i < 4 else (0, 1)
        s.ring(x0, y0, R, colour=PALE, width=1.5, dash='')
        d = ''.join(f'M{x0 - r:.1f} {y0}a{r:.1f} {r:.1f} 0 1 0 {2 * r:.1f} 0a{r:.1f} {r:.1f} 0 1 0 {-2 * r:.1f} 0Z' for r in (b * R, a * R) if r)
        s.path(d, BLUE, opacity=.16, extra='fill-rule="evenodd"')
        way(s, [(x0 + b * R * cos(c), y0 - b * R * sin(c)) for c in CIRCLE], ORANGE, 3, 11, heads=(.3, .8))
        if a:
            way(s, [(x0 + a * R * cos(c), y0 + a * R * sin(c)) for c in CIRCLE], BLUE, 3, 11, heads=(.3, .8))
        s.text(x0, 198, ('', '3', '5', '7')[i] + 'π/16' if i < 4 else 'π', bold=True, size=18)
        s.text(x0 + 69, y0 + 7, ('+', '+', '+', '=', '')[i], bold=True, size=20)
        s.text(x0, 26, t['rings'][i] if i < 4 else t['whole'], size=14)
    return s


def flat(t, num):
    s = Sheet(700, 350)
    x0, y0, w, h = 120, 290, 210, 220
    s.text(x0 + w / 2, 24, t['rect'], bold=True), s.text(545, 24, t['space'], bold=True)
    s.rect(x0, y0 - h, w, h, BLUE, opacity=.07)
    for k in range(1, 4):
        s.line(x0 + w * k / 4, y0, x0 + w * k / 4, y0 - h, GREY, 1.2)
    for k in range(1, 8):
        s.line(x0, y0 - h * k / 8, x0 + w, y0 - h * k / 8, GREY, 1.2)
    s.arrow(x0, y0, x0 + w, y0, BLUE, 4.5, head=15), s.arrow(x0 + w, y0 - h, x0, y0 - h, BLUE, 4.5, head=15)
    s.arrow(x0 + w, y0, x0 + w, y0 - h, ORANGE, 4.5, head=15), s.line(x0, y0 - h, x0, y0, GREY, 4, '4 7')
    s.text(x0 + w / 2, y0 + 24, t['rib'], size=15), s.text(x0 + w / 2, y0 - h - 12, t['back'], size=15)
    s.text(x0 + w + 12, y0 - h / 2 + 5, t['hoop'], at='start', size=15), s.text(x0 - 12, y0 - h / 2 + 5, t['point'], at='end', size=15)
    s.text(x0 + w, y0 + 48, 's', italic=True), s.text(x0 - 14, y0 - h - 12, 'θ', italic=True)
    s.arrow(x0 + w / 2 + 20, y0 + 43, x0 + w - 12, y0 + 43, GREY, 1.5, head=8), s.arrow(x0 - 14, y0 - h + 40, x0 - 14, y0 - h - 2, GREY, 1.5, head=8)
    q = Space(545, 235, 120)
    bell(s, q, ribs=T[1:-1])
    way(s, [q(cos(a), sin(a)) for a in CIRCLE], heads=(.12, .45, .72))
    for turn in (-.05, .05):
        s.curve([q(*net(k / 20, turn)) for k in range(21)], BLUE, 3.5)
    s.dot(*q(0, 0, 1), GREY, 6)
    s.text(q(0, 0, 1)[0], q(0, 0, 1)[1] - 14, t['point'], size=15), s.text(694, 130, t['rib'], at='end', size=15), s.line(645, 138, q(*net(.72, 0))[0] + 8, q(*net(.72, 0))[1] - 6, GREY, 1.2)
    s.text(530, 320, t['hoop'], size=15)
    return s


def hole(t, num):
    s = Sheet(700, 360)
    x0, y0, R = 190, 190, 140
    s.text(x0, 26, t['plan'], bold=True), s.text(540, 26, t['space'], bold=True)
    s.ring(x0, y0, R * .25, colour=GREY, width=1.4, dash='')
    for r in (.5, .75):
        s.ring(x0, y0, r * R, colour=GREY, width=1.4, dash='')
    for a in T[:-1]:
        s.line(x0 + R / 4 * cos(a), y0 - R / 4 * sin(a), x0 + R * cos(a), y0 - R * sin(a), GREY, 1.4)
        for r in (.375, .625, .875):
            b = a + pi / 8
            x, y = r * cos(b), r * sin(b)
            assert abs(sum(u * v for u, v in zip(drain(x, y), (x, y), strict=True))) < 1e-9
            s.text(x0 + R * x, y0 - R * y + 5, '0', size=15)
    way(s, [(x0 + R * cos(a), y0 - R * sin(a)) for a in CIRCLE], heads=(.12, .45, .72))
    s.ring(x0, y0, 9, colour=INK, width=4, dash=''), s.text(x0 + 21, y0 + 6, '?', bold=True)
    s.text(x0 - R - 12, y0 - 90, '2π', bold=True, size=20)
    q = Space(540, 255, 125)
    bell(s, q)
    way(s, [q(cos(a), sin(a)) for a in CIRCLE], heads=(.12, .45, .72))
    s.line(*q(0, 0, -.45), *q(0, 0, 1.5), INK, 3, '9 7')
    s.dot(*q(0, 0, 1), INK, 5), s.text(q(0, 0, 1)[0] + 12, q(0, 0, 1)[1] - 10, '?', bold=True, at='start')
    s.text(q(0, 0, 1.45)[0] + 12, q(0, 0, 1.45)[1] + 4, t['line'], at='start', size=14)
    return s


def draw(lang, t, num):
    for i, make in enumerate((kitchen, two_views, labels, neighbours, rings, flat, hole)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])
    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('08', lang, t['titles'][7])


both(draw, TEXT)
