"""The eight pictures of N2 11.2. All places come from the net x = u^2 - v^2, y = 2uv in sums.py and from the net of rings."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CORNERS, POND, factor, place, slopes

MELT, WOOD = '#bcd9ea', '#b08a5b'
TEXT = {
    'en': dict(
        paper='on the paper', ice='on the ice', metre='metres', mesh='the mesh', box='the leaning box',
        boxes=['1 box', '4 boxes', '16 boxes'], sums=['sum 10', 'sum 10.5', 'sum 10.625'],
        step='step 1 m', turn='turn 1/4', way='way 8 · 1/4 = 2 m', far='r = 8 m', middle='middle', pond='the pond',
        rounds=['first round', 'second round'], twice='twice the same pond', r='r', t='t',
        ray='this ray is met twice', centre='the middle', sides=['t = 0', 't = 2π', 'r = 0'],
        road=[('A bent net', 'the meshes are unequal'), ('Four slopes', 'at one place'), ('A leaning box', 'determinant = factor'),
              ('Add the boxes', 'the mistakes go away'), ('Watch: once', 'no second round'), ('Watch: the edge', 'it may meet itself')],
        titles=['On the left a square on paper, cut into sixteen equal squares. On the right a field with bent sides, cut into sixteen bent meshes, which are larger on the right',
                'A bent mesh around the place (2, 3/2), and over it a leaning box with two arrows as its sides, one to the right and up, one to the left and up',
                'Sixteen squares with the numbers from 5.125 to 17.125, which grow to the upper right corner',
                'Three pictures of the same bent field, covered with one leaning box, with four, and with sixteen',
                'Two rings and two rays from the middle of the pond cut out a mesh with a step of one metre outwards and two metres along the ring',
                'On the left two rectangles side by side, the first and the second round. Two arrows lead from them to two equal discs, which lie one above the other over the same pond',
                'On the left a rectangle with three marked sides. On the right a pond with one marked ray and a marked middle',
                'Six steps: a bent net, four slopes, a leaning box, add the boxes, watch that each place is met once, watch the edge']),
    'vi': dict(
        paper='trên giấy', ice='trên mặt băng', metre='mét', mesh='mắt lưới', box='cái hộp nghiêng',
        boxes=['1 hộp', '4 hộp', '16 hộp'], sums=['tổng 10', 'tổng 10,5', 'tổng 10,625'],
        step='bước 1 m', turn='góc quay 1/4', way='dài 8 · 1/4 = 2 m', far='r = 8 m', middle='giữa ao', pond='cái ao',
        rounds=['vòng đầu', 'vòng thứ hai'], twice='hai lần cùng một cái ao', r='r', t='t',
        ray='tia này được tính hai lần', centre='điểm giữa ao', sides=['t = 0', 't = 2π', 'r = 0'],
        road=[('Tấm lưới cong', 'mắt to, mắt nhỏ'), ('Bốn độ dốc', 'tại một chỗ'), ('Cái hộp nghiêng', 'định thức là hệ số'),
              ('Cộng các hộp', 'chỗ sai mất dần'), ('Canh chừng: một lần', 'không đi vòng thứ hai'), ('Canh chừng: mép', 'mép trùng nhau không sao')],
        titles=['Bên trái là một ô vuông trên giấy chia thành mười sáu ô bằng nhau. Bên phải là khoảnh băng cạnh cong chia thành mười sáu mắt lưới cong, càng sang phải càng to',
                'Một mắt lưới cong quanh chỗ (2; 3/2), đè lên đó là cái hộp nghiêng có hai cạnh là hai mũi tên, một mũi tên chếch lên bên phải, một mũi tên chếch lên bên trái',
                'Mười sáu ô vuông mang các số từ 5,125 đến 17,125, lớn dần về góc trên bên phải',
                'Ba hình vẽ cùng một khoảnh băng cong, phủ bằng một hộp nghiêng, bốn hộp và mười sáu hộp',
                'Hai vòng tròn và hai tia từ giữa ao cắt ra một mắt lưới, bước ra ngoài một mét, dọc theo vòng tròn hai mét',
                'Bên trái là hai hình chữ nhật cạnh nhau, vòng đầu và vòng thứ hai. Hai mũi tên dẫn từ đó tới hai hình tròn bằng nhau, chồng lên nhau phía trên cùng một cái ao',
                'Bên trái là hình chữ nhật có ba cạnh được tô đậm. Bên phải là cái ao có một tia được tô đậm và điểm giữa được đánh dấu',
                'Sáu bước: tấm lưới cong, bốn độ dốc, cái hộp nghiêng, cộng các hộp, canh chừng mỗi chỗ chỉ một lần, canh chừng cái mép']),
}


def walk(u0, v0, u1, v1, n=24):
    """The places on the ice of a straight way on the paper."""
    return [place(u0 + (u1 - u0) * i / n, v0 + (v1 - v0) * i / n) for i in range(n + 1)]


def edge(a, b, s):
    """The edge of the mesh over the square with the corner (a, b) and side s."""
    return walk(a, b, a + s, b) + walk(a + s, b, a + s, b + s) + walk(a + s, b + s, a, b + s) + walk(a, b + s, a, b)


def leaning(u, v, s):
    """The corners of the leaning box whose middle is the place of (u, v)."""
    (a, b), (c, d) = slopes(u, v)
    x, y = place(u, v)
    return [(x + s / 2 * (a * i + b * j), y + s / 2 * (c * i + d * j)) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]


def first(t, num):
    s = Sheet(700, 400)
    pp, pi_ = s.plane(60, 330, 110, (0, 2), (0, 1), grid=False, names=('u', 'v')), None
    for i in range(4):
        for j in range(4):
            x, y = pp(1 + i / 4, (j + 1) / 4)
            s.rect(x, y, 27.5, 27.5, ORANGE if (i, j) == (3, 3) else SAND, INK, 1.2, 0, .5 if (i, j) == (3, 3) else 1)
    for (u, v), name, dx, dy in zip(CORNERS, 'ABCD', (-12, 14, 14, -12), (-6, -6, -4, -4), strict=True):
        s.text(pp(u, v)[0] + dx, pp(u, v)[1] + dy, name, bold=True)
    s.text(pp(1.5, 0)[0], 386, t['paper'], bold=True)
    pi_ = s.plane(380, 330, 66, (0, 4), (0, 4), names=('x', 'y'))
    s.poly([pi_(*q) for q in edge(1, 0, 1)], MELT)
    s.poly([pi_(*q) for q in edge(1.75, .75, .25)], ORANGE, opacity=.6)
    for k in range(5):
        s.curve([pi_(*q) for q in walk(1 + k / 4, 0, 1 + k / 4, 1)], INK, 2.4 if k in (0, 4) else 1.2)
        s.curve([pi_(*q) for q in walk(1, k / 4, 2, k / 4)], INK, 2.4 if k in (0, 4) else 1.2)
    for c, name, dx, dy in zip(CORNERS, 'ABCD', (-12, 12, 16, -14), (-8, -8, 0, -20), strict=True):
        x, y = pi_(*place(*c))
        s.text(x + dx, y + dy, name, bold=True)
    s.text(pi_(2, 0)[0], 386, f"{t['ice']} ({t['metre']})", bold=True)
    return s


def one_box(t, num):
    s, u = Sheet(700, 430), 128
    p = lambda q: (70 + u * q[0], 420 - u * q[1])
    s.poly([p(q) for q in edge(1.25, .25, .5)], MELT, INK, 2.5)
    box = leaning(1.5, .5, .5)
    s.poly([p(q) for q in box], ORANGE, ORANGE, 2, .18)
    s.arrow(*p(box[0]), *p(box[1]), ORANGE, 4, head=16)
    s.arrow(*p(box[0]), *p(box[3]), BLUE, 4, head=16)
    s.dot(*p((2, 1.5)), INK, 5)
    s.text(p((2, 1.5))[0], p((2, 1.5))[1] - 12, f"(2{';' if t['metre'] == 'mét' else ','} 3/2)", size=16)
    x, y = p(((box[0][0] + box[1][0]) / 2, (box[0][1] + box[1][1]) / 2))
    s.text(x + 60, y + 34, '(3s, s)' if t['metre'] != 'mét' else '(3s; s)', at='start', bold=True)
    x, y = p(((box[0][0] + box[3][0]) / 2, (box[0][1] + box[3][1]) / 2))
    s.text(x - 14, y + 6, '(−s, 3s)' if t['metre'] != 'mét' else '(−s; 3s)', at='end', bold=True)
    s.rect(510, 60, 30, 20, MELT, INK, 2)
    s.text(552, 76, t['mesh'], at='start')
    s.rect(510, 100, 30, 20, ORANGE, ORANGE, 2, 0, .18)
    s.text(552, 116, t['box'], at='start')
    s.text(510, 156, 's = 1/2', at='start')
    return s


def factors(t, num):
    s, w = Sheet(700, 360), 72
    x0, y0 = 200, 310
    for i in range(4):
        for j in range(4):
            k = factor(1 + (2 * i + 1) / 8, (2 * j + 1) / 8)
            s.rect(x0 + w * i, y0 - w * (j + 1), w, w, BLUE, '#fff', 2, 0, .06 + .5 * (k - 4) / 16)
            s.text(x0 + w * (i + .5), y0 - w * (j + .5) + 6, num(k, 3), size=17)
    for name, x, y in (('A', x0 - 14, y0 + 6), ('B', x0 + 4 * w + 14, y0 + 6), ('C', x0 + 4 * w + 14, y0 - 4 * w + 10), ('D', x0 - 14, y0 - 4 * w + 10)):
        s.text(x, y, name, bold=True, size=18)
    for i in range(5):
        s.text(x0 + w * i, y0 + 24, num(1 + i / 4), GREY, size=14)
    s.text(x0 + 4 * w + 36, y0 + 25, 'u', size=16)
    for j in range(1, 4):
        s.text(x0 - 10, y0 - w * j + 5, num(j / 4), GREY, at='end', size=14)
    s.text(x0 - 52, y0 - 2 * w + 5, 'v', size=16)
    return s


def boxes(t, num):
    s, u = Sheet(700, 316), 52
    for k, n in enumerate((1, 2, 4)):
        p = lambda q, x0=14 + 234 * k: (x0 + u * q[0], 236 - u * q[1])
        s.poly([p(q) for q in edge(1, 0, 1)], MELT, INK, 2)
        for i in range(n):
            for j in range(n):
                s.poly([p(q) for q in leaning(1 + (i + .5) / n, (j + .5) / n, 1 / n)], ORANGE, ORANGE, 1.5, .22)
        s.text(p((2, 0))[0], 284, t['boxes'][k], bold=True)
        s.text(p((2, 0))[0], 306, t['sums'][k], size=15)
    return s


def round_(s, cx, cy, u, r0, r1, a, b, n=40):
    """The edge of a mesh of rings, from the distance r0 to r1 and from the turn a to b."""
    turns = [a + (b - a) * i / n for i in range(n + 1)]
    return [(cx + u * r0 * cos(w), cy - u * r0 * sin(w)) for w in turns] + [(cx + u * r1 * cos(w), cy - u * r1 * sin(w)) for w in reversed(turns)]


def ring_mesh(t, num):
    s, u, cx, cy = Sheet(700, 330), 56, 50, 290
    a, b = .12, .37
    for r in range(1, 11):
        s.curve(round_(s, cx, cy, u, r, r, 0, pi / 2 if r < 5 else .62 if r < 9 else .5)[:41], PALE if r not in (8, 9) else GREY, 1.5)
    s.poly(round_(s, cx, cy, u, 8, 9, a, b), ORANGE, INK, 2, .45)
    for w in (a, b):
        s.line(cx, cy, cx + u * 8 * cos(w), cy - u * 8 * sin(w), BLUE, 2)
    s.dot(cx, cy, INK, 5)
    s.text(cx - 6, cy + 26, t['middle'], at='start', size=15)
    m = 4.2
    s.arc(cx, cy, u * 2.6, a * 180 / pi, b * 180 / pi, INK, 2)
    s.text(cx + u * 3.9 * cos(.245), cy - u * 3.9 * sin(.245) + 5, t['turn'])
    s.text(cx + u * m * cos(b), cy - u * m * sin(b) - 14, t['far'], at='end', bold=True)
    x, y = cx + u * 8.5 * cos(a), cy - u * 8.5 * sin(a)
    s.text(x, cy + 26, t['step'])
    s.line(x, y + 8, x, cy + 8, GREY, 1)
    s.text(cx + u * 8 * cos(.245) - 12, cy - u * 8 * sin(.245) + 5, t['way'], at='end')
    return s


def two_rounds(t, num):
    s = Sheet(700, 330)
    wide, high = 140, 140
    for k in (0, 1):
        s.rect(50 + wide * k, 70, wide, high, ORANGE if k else BLUE, INK, 2, 0, .3)
        s.text(50 + wide * (k + .5), 146, t['rounds'][k], bold=True)
    for k, name in enumerate(('0', '2π', '4π')):
        s.text(50 + wide * k, 232, name, GREY, size=15)
    s.text(50 + 2 * wide + 22, 232, 't', size=16)
    s.text(40, 76, num(POND), GREY, at='end', size=15)
    s.text(40, 52, 'r', at='end', size=16)
    cx, rx, ry = 570, 105, 32
    for x in (cx - rx, cx + rx):
        s.line(x, 66, x, 232, GREY, 1.5, '5 5')
    for y, fill, opacity in ((232, MELT, 1), (149, BLUE, .4), (66, ORANGE, .4)):
        s.add(f'<ellipse cx="{cx}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" fill-opacity="{opacity}" stroke="{INK}" stroke-width="2"/>')
    for y, name in ((66, t['rounds'][1]), (149, t['rounds'][0]), (232, t['pond'])):
        s.text(cx, y + 6, name, bold=True, size=16)
    s.arrow(330, 100, 456, 76, ORANGE, 3)
    s.path('M120 242C150 292 370 292 448 166', stroke=BLUE, width=3)
    s.poly([(456, 153), (456, 171), (441, 163)], BLUE)
    s.text(190, 312, t['paper'], bold=True)
    s.text(cx, 290, t['ice'], bold=True)
    s.text(cx, 312, t['twice'], size=15)
    return s


def seam(t, num):
    s = Sheet(700, 320)
    x, y, w, h = 90, 60, 210, 150
    s.rect(x, y, w, h, SAND, None)
    s.line(x, y, x + w, y, INK, 2)
    s.line(x, y, x, y + h, ORANGE, 5)
    s.line(x + w, y, x + w, y + h, ORANGE, 5)
    s.line(x, y + h, x + w, y + h, BLUE, 5)
    s.text(x - 12, y + h / 2, t['sides'][0], at='end')
    s.text(x + w + 12, y + h / 2, t['sides'][1], at='start')
    s.text(x + w / 2, y + h + 26, t['sides'][2])
    s.text(x + w / 2, 290, t['paper'], bold=True)
    cx, cy, r = 520, 140, 105
    s.dot(cx, cy, MELT, r)
    s.ring(cx, cy, r, r, INK, 2, '')
    for k in (1, 2, 3):
        s.ring(cx, cy, r * k / 4, r * k / 4, '#fff', 1.5, '')
    for k in range(1, 8):
        s.line(cx, cy, cx + r * cos(pi * k / 4), cy - r * sin(pi * k / 4), '#fff', 1.5)
    s.line(cx, cy, cx + r, cy, ORANGE, 5)
    s.dot(cx, cy, BLUE, 8)
    s.line(cx - 4, cy + 4, cx - 90, 256, GREY, 1)
    s.text(cx - 70, 272, t['centre'], at='end', size=15)
    s.line(cx + 70, cy + 4, cx + 100, 256, GREY, 1)
    s.text(cx + 168, 272, t['ray'], at='end', size=15)
    s.text(cx, 300, t['ice'], bold=True)
    return s


def draw(lang, t, num):
    road = Sheet(700, 210)
    road.road(t['road'])
    pictures = [first(t, num), one_box(t, num), factors(t, num), boxes(t, num), ring_mesh(t, num), two_rounds(t, num), seam(t, num), road]
    for i, (s, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        s.save(f'{i:02}', lang, title)


both(draw, TEXT)
