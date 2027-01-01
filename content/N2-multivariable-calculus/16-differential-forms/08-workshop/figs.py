"""The nine pictures of the workshop of N2 Chapter 16, drawn from the numbers in sums.py."""
import math

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BOTTOM, CASES, FINGER, FRONT, MUG, NET, RIGHT, RODS, TOP, WAYS, add, corners, kept, string, turns, walk

TEXT = {
    'en': dict(
        tea='TEA', front='front', top='top', right='right', drawn='8 arrows drawn', keep='kept', hidden='?',
        cases=dict(one='the front', neighbours='front and right', opposite='front and back', corner='front, right, top', bow='front, top, back', open='all except the top'),
        lamp='lamp', dark='dark', square='one lamp here', two='two lamps', mug='mug', hut='HUT', left='left', knot='knot',
        titles=['A table with bread, a tea box, a pen, a mug, a spoon, a lamp and three books; Alice, Professor Abel and Oliver stand behind it, and the black cat lies on it',
                'A box seen from the front, the right and the top; only on the front run four arrows, counterclockwise',
                'A box one can look through, with the front and the right side coloured; the number of arrows that are kept is covered by a question mark',
                'Four closed ways A, B, C and D round or beside a mug, each with a spoon at its start that points at the mug',
                'Three lands from above: an L and a U with walls of books, and a table with a mug in the middle',
                'A string round two fingers, seen from above: four rounds with numbers, 1 and 3 round the left finger, 2 and 4 round the right one, and a knot below',
                'Six small boxes with coloured sides and the arrows that are kept: 4, 6, 8, 6, 8 and 4',
                'An L with an orange square at its corner, a U with a lamp in the left bar and a dark place in the right one, and a mug between two lamps with two dark corners',
                'A wooden hut in the snow below a mountain with closed shutters and one open window, through which an empty table can be seen; a mule looks in']),
    'vi': dict(
        tea='TRÀ', front='trước', top='trên', right='phải', drawn='đã vẽ 8 mũi tên', keep='còn lại', hidden='?',
        cases=dict(one='mặt trước', neighbours='trước và phải', opposite='trước và sau', corner='trước, phải, trên', bow='trước, trên, sau', open='mọi mặt trừ mặt trên'),
        lamp='đèn', dark='tối', square='một ngọn ở đây', two='hai ngọn đèn', mug='cốc', hut='NHÀ GỖ', left='trái', knot='nút buộc',
        titles=['Một chiếc bàn có bánh mì, hộp trà, cây bút, cái cốc, cái thìa, ngọn đèn và ba quyển sách; Alice, giáo sư Abel và Oliver đứng phía sau, con mèo đen nằm trên bàn',
                'Một cái hộp thấy được mặt trước, mặt phải và mặt trên; chỉ trên mặt trước có bốn mũi tên chạy ngược chiều kim đồng hồ',
                'Một cái hộp nhìn xuyên qua được, mặt trước và mặt phải được tô màu; số mũi tên còn lại bị che bằng dấu hỏi',
                'Bốn đường khép kín A, B, C và D đi quanh hoặc đi bên cạnh một cái cốc, ở đầu mỗi đường có một cái thìa chỉ vào cốc',
                'Ba vùng đất nhìn từ trên xuống: chữ L và chữ U có tường bằng sách, và một mặt bàn có cái cốc ở giữa',
                'Sợi dây quanh hai ngón tay, nhìn từ trên xuống: bốn vòng có đánh số, 1 và 3 quanh ngón trái, 2 và 4 quanh ngón phải, nút buộc ở dưới',
                'Sáu cái hộp nhỏ với các mặt được tô màu và những mũi tên còn lại: 4, 6, 8, 6, 8 và 4',
                'Chữ L với một ô vuông màu cam ở góc, chữ U với ngọn đèn trong thanh trái và chỗ tối trong thanh phải, và cái cốc giữa hai ngọn đèn với hai góc tối',
                'Một nhà gỗ trong tuyết dưới chân núi, cửa chớp đóng kín, chỉ một ô cửa sổ còn mở, qua đó thấy một chiếc bàn trống; một con la đang ngó vào']),
}
WOOD, LIGHT, NIGHT = '#8a5a2b', '#fbe6a8', '#4a5560'


def view(x0, y0, unit, az=35, el=26):
    a, e = math.radians(az), math.radians(el)

    def at(x, y, z):
        right, near = y * math.cos(a) - x * math.sin(a), x * math.cos(a) + y * math.sin(a)
        return x0 + unit * right, y0 - unit * (z * math.cos(e) - near * math.sin(e))
    return at


def cup(s, x, y, k=1.):
    s.path(f'M{x + 20 * k} {y - 36 * k} c{20 * k} {-4 * k} {20 * k} {28 * k} {-1 * k} {24 * k}', stroke=INK, width=4)
    s.path(f'M{x - 20 * k} {y - 44 * k} L{x - 18 * k} {y} L{x + 18 * k} {y} L{x + 20 * k} {y - 44 * k} Z', BLUE, INK, 2)


def spoon(s, x, y, angle, k=1.):
    """A spoon seen from above: the tip of the bowl is at (x, y), and the spoon points to the angle."""
    c = math.cos(math.radians(angle)), -math.sin(math.radians(angle))
    s.line(x - 20 * k * c[0], y - 20 * k * c[1], x - 62 * k * c[0], y - 62 * k * c[1], GREY, 5 * k)
    s.add(f'<ellipse cx="{x - 12 * k * c[0]:.1f}" cy="{y - 12 * k * c[1]:.1f}" rx="{13 * k}" ry="{8 * k}" fill="#d8d8d8" stroke="{INK}" stroke-width="1.5" '
          f'transform="rotate({-angle} {x - 12 * k * c[0]:.1f} {y - 12 * k * c[1]:.1f})"/>')


def bulb(s, x, y, r=7):
    for k in range(8):
        a = math.pi * k / 4
        s.line(x + (r + 3) * math.cos(a), y + (r + 3) * math.sin(a), x + (r + 8) * math.cos(a), y + (r + 8) * math.sin(a), ORANGE, 2)
    s.dot(x, y, ORANGE, r)


def breakfast(t, num):
    s = Sheet(700, 330)
    for who, x, look in (('alice', 120, 1), ('abel', 330, 1), ('oliver', 470, -1)):
        s.add(kit.person(who, x, 296, 1.55, look, -20))
    s.rect(14, 206, 672, 20, '#c98b4b', WOOD, 2)
    for x in (46, 640):
        s.rect(x, 226, 16, 92, '#c98b4b', WOOD, 2)
    s.path('M22 206 C20 176 80 176 78 206 Z', '#d9a25c', WOOD, 2)
    for x in (38, 50, 62):
        s.line(x - 4, 190, x + 2, 198, WOOD, 2)
    s.rect(160, 146, 62, 60, '#e9d9bd', INK, 2), s.poly([(160, 146), (174, 132), (236, 132), (222, 146)], '#f4ead6', INK, 2), s.poly([(222, 146), (236, 132), (236, 192), (222, 206)], '#d3bf9a', INK, 2)
    s.text(191, 182, t['tea'], bold=True, size=18)
    s.line(246, 203, 292, 203, INK, 4), s.line(292, 203, 300, 204, ORANGE, 4)
    cup(s, 384, 205), spoon(s, 420, 200, 180, .8)
    for k, c in enumerate(('#5d8a4e', '#b8501e', '#26365e')):
        s.rect(498 + 4 * k, 192 - 13 * k, 62, 13, c, INK, 1.2)
    s.rect(516, 160, 32, 6, INK), s.path('M520 160 L518 138 C518 124 546 124 546 138 L544 160 Z', LIGHT, INK, 2), s.path('M522 126 C524 112 540 112 542 126', stroke=INK, width=2)
    s.add(kit.cat(612, 206, 1.05, -1))
    return s


def first(t, num):
    s = Sheet(700, 330)
    at = view(350, 204, 184)
    for side, fill in ((FRONT, '#dfe9f2'), (RIGHT, SAND), (TOP, '#fffdf5')):
        s.poly([at(*p) for p in corners(side)], fill, INK, 2)
    mid = at(1, .5, .5)
    c = [at(*p) for p in corners(FRONT)]
    c = [(x + .13 * (mid[0] - x), y + .13 * (mid[1] - y)) for x, y in c]
    for k in range(4):
        (x, y), (u, v) = c[k], c[(k + 1) % 4]
        s.arrow(x + .06 * (u - x), y + .06 * (v - y), u - .06 * (u - x), v - .06 * (v - y), BLUE, 5, head=15)
    s.text(mid[0], mid[1] + 6, t['front'], bold=True, size=19)
    for side, word in ((RIGHT, 'right'), (TOP, 'top')):
        x, y = (sum(at(*p)[j] for p in corners(side)) / 4 for j in (0, 1))
        s.text(x, y + 6, t[word], size=18)
    return s


def glass(s, at, sides, arrows, wide):
    """A box one can look through: the chosen sides are coloured, and the given arrows are drawn on the rods."""
    order = sorted(sides, key=lambda q: q not in ((0, 0), (1, 0), BOTTOM))
    for q in order:
        s.poly([at(*p) for p in corners(q)], BLUE, opacity=.2)
    for p, q in RODS:
        far = (0, 0, 0) in (p, q)
        s.line(*at(*p), *at(*q), GREY if far else INK, 1.2 if far else 1.8, dash='5 5' if far else '')
    for p, q in arrows:
        s.arrow(*at(*p), *at(*q), ORANGE, wide, head=2.6 * wide)


def riddle(t, num):
    s = Sheet(700, 320)
    sides = CASES['neighbours']
    at = view(230, 196, 150)
    glass(s, at, sides, [], 5)
    assert sum(len(walk(q)) for q in sides) == 8
    s.text(540, 84, t['drawn'], size=18), s.text(540, 126, t['keep'], bold=True, size=18)
    s.rect(478, 142, 124, 80, '#f6f1e6', GREY, 1.5, r=8), s.text(540, 202, t['hidden'], GREY, bold=True, size=56)
    return s


def ways(t, num):
    s = Sheet(700, 460)
    place = {'A': (165, 125, 62), 'B': (470, 125, 62), 'C': (215, 345, 62), 'D': (518, 345, 62)}
    s.line(350, 20, 350, 440, PALE, 1.5), s.line(20, 232, 680, 232, PALE, 1.5)
    for name, (x, y, u) in place.items():
        way = WAYS[name]
        pts = [(x + u * p, y - u * q) for p, q in (way(k / 240) for k in range(241))]
        s.curve(pts, BLUE, 3.5)
        for k in ((60, 180) if name != 'D' else (40, 100, 160, 215)):
            (p, q), (v, w) = pts[k], pts[k + 2]
            far = 24 / math.hypot(v - p, w - q)
            s.arrow(p, q, p + far * (v - p), q + far * (w - q), BLUE, 3.5, head=19)
        s.add(f'<circle cx="{x}" cy="{y}" r="{MUG * u:.1f}" fill="#cfe0f0" stroke="{INK}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="{MUG * u * .72:.1f}" fill="#7a4a2b"/>')
        p, q = way(0)
        spoon(s, *pts[0], math.degrees(math.atan2(-q, -p)), .85)
        s.text({'A': 40, 'B': 380, 'C': 40, 'D': 380}[name], {'A': 50, 'B': 50, 'C': 272, 'D': 272}[name], name, bold=True, size=24)
    return s


def books(s, x, y, u, points):
    """The walls of a land as thick brown bars along the closed line through the given corners."""
    pts = [(x + u * p, y - u * q) for p, q in points]
    s.poly(pts, '#fffdf5', WOOD, 9)
    return pts


ELL = ((0, 0), (2, 0), (2, 1), (1, 1), (1, 2), (0, 2))
CUP = ((0, 0), (3, 0), (3, 3), (2, 3), (2, 1), (1, 1), (1, 3), (0, 3))


def lands(t, num):
    s = Sheet(700, 250)
    books(s, 50, 215, 85, ELL), books(s, 275, 215, 57, CUP)
    s.rect(495, 45, 180, 170, '#fffdf5', GREY, 1.5)
    s.add(f'<circle cx="585" cy="130" r="26" fill="#cfe0f0" stroke="{INK}" stroke-width="2"/><circle cx="585" cy="130" r="19" fill="#7a4a2b"/>')
    s.text(585, 180, t['mug'], size=16)
    return s


def fingers(t, num):
    s = Sheet(700, 400)
    x0, y0, u = 350, 172, 128

    def at(p):
        return x0 + u * p[0], y0 - u * p[1]
    for side, word in ((-1, 'left'), (1, 'right')):
        x, y = at((side * FINGER, 0))
        s.add(f'<circle cx="{x}" cy="{y}" r="27" fill="#f0c9a4" stroke="{INK}" stroke-width="2"/>')
        s.text(x, y + 6, t[word], bold=True, size=16)
    # each part is drawn over the earlier ones, with a white edge, as the string lies
    line = [p for part in string() for p in part]
    for k in range(0, len(line) - 1, 25):
        pts = line[max(0, k - 14):k + 26]
        s.curve([at(p) for p in line[k:k + 26]], '#ffffff', 14)
        for side, colour in ((-1, BLUE), (1, ORANGE)):
            half = [at(p) for p in pts if side * p[0] >= -.02]
            if len(half) > 1:
                s.curve(half, colour, 5)
    for k, (side, high) in enumerate(((-1, .5), (1, .5), (-1, .86), (1, .86))):
        x, y = at((side * FINGER, high))
        way = -1 if k < 2 else 1
        s.arrow(x + 4 * way, y, x + 34 * way, y, (BLUE, ORANGE)[k % 2], 5, head=19)
        s.dot(x - 12 * way, y, INK, 12, str(k + 1))
    a, b = at(line[0]), at(line[-1])
    s.line(*a, *b, INK, 5), s.dot((a[0] + b[0]) / 2, a[1], INK, 9), s.text(b[0] + 16, b[1] + 6, t['knot'], at='start', size=17)
    return s


def cases(t, num):
    s = Sheet(700, 440)
    for k, (name, sides) in enumerate(CASES.items()):
        x, y = 125 + 225 * (k % 3), 110 + 212 * (k // 3)
        left = kept(sides)
        glass(s, view(x, y, 92), sides, left, 4.5)
        s.text(x, y + 92, t['cases'][name] + ': ' + str(len(left)), size=15, bold=True)
    return s


def shadows(t, num):
    s = Sheet(700, 290)
    x, y, u = 50, 225, 85
    pts = books(s, x, y, u, ELL)
    s.poly(pts, LIGHT, WOOD, 9), s.rect(x + 5, y - u, u - 5, u - 5, ORANGE, None, opacity=.55)
    s.text(x + 85, y + 36, t['square'], size=15)
    # the U: a lamp at (1/2, 1/2); its light passes the corner (2, 1) and meets the right wall at the height 4/3
    x, u = 275, 57
    pts = books(s, x, y, u, CUP)
    a = .5
    high = a + (1 - a) / (2 - a) * (3 - a)
    s.poly(pts, LIGHT, WOOD, 9), s.poly([(x + 2 * u + 4, y - u - 2), (x + 3 * u - 4, y - high * u), (x + 3 * u - 4, y - 3 * u + 4), (x + 2 * u + 4, y - 3 * u + 4)], NIGHT)
    s.line(x + a * u, y - a * u, x + 3 * u - 5, y - high * u, ORANGE, 1.5, dash='5 4')
    bulb(s, x + a * u, y - a * u), s.text(x + 2.5 * u, y - 2.1 * u, t['dark'], '#ffffff', bold=True, size=15), s.text(x + 85, y + 36, t['lamp'], size=15)
    # the mug between two lamps at 1.8 radii: the dark corner lies between the mug and the two tangents
    x, y, r, d = 588, 128, 46, 1.8
    s.rect(x - 102, 28, 204, 200, LIGHT, GREY, 1.5)
    touch = math.acos(1 / d)
    for sign in (1, -1):
        arc = [(x + r * math.cos(w), y - sign * r * math.sin(w)) for w in (touch + (math.pi - 2 * touch) * k / 20 for k in range(21))]
        tip = (x, y - sign * r * d / math.sqrt(d * d - 1))
        s.poly([*arc, tip], NIGHT)
        for side in (1, -1):
            s.line(x + side * d * r, y, *tip, ORANGE, 1.5, dash='5 4')
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#cfe0f0" stroke="{INK}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="{r - 10}" fill="#7a4a2b"/>')
    bulb(s, x + d * r, y, 6), bulb(s, x - d * r, y, 6)
    s.text(x + 14, y - r * d / math.sqrt(d * d - 1) - 6, t['dark'], at='start', size=15), s.text(x, 261, t['two'], size=15)
    return s


def noon(t, num):
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#dcebf3'), s.dot(600, 52, '#f4c542', 24)
    s.poly([(0, 250), (90, 150), (170, 200), (330, 34), (430, 130), (480, 104), (640, 240), (700, 210), (700, 300), (0, 300)], '#a9b8c4')
    s.poly([(262, 104), (330, 34), (404, 105), (372, 96), (344, 118), (318, 92), (290, 112)], '#ffffff')
    s.path('M0 262 C160 232 360 252 700 244 L700 360 L0 360 Z', '#ffffff')
    s.rect(190, 176, 300, 130, '#b47b45', WOOD, 2)
    for y in range(194, 300, 18):
        s.line(190, y, 490, y, WOOD, 1)
    s.poly([(164, 182), (222, 112), (458, 112), (516, 182)], '#ffffff', INK, 2), s.rect(408, 90, 26, 42, '#8d8a86', INK, 2)
    s.rect(212, 212, 56, 94, '#6d4522', INK, 2), s.dot(258, 262, '#f4c542', 4)
    # a closed shutter and the open window with the table
    s.rect(290, 208, 54, 54, '#5d8a4e', INK, 2), s.line(317, 208, 317, 262, INK, 2)
    for y in range(216, 260, 9):
        s.line(295, y, 312, y, INK, 1), s.line(322, y, 339, y, INK, 1)
    s.rect(372, 202, 96, 66, '#fdf3d3', INK, 3), s.rect(354, 202, 17, 66, '#5d8a4e', INK, 2), s.rect(469, 202, 17, 66, '#5d8a4e', INK, 2)
    s.rect(376, 236, 88, 7, '#c98b4b', WOOD, 1.5), s.rect(386, 243, 6, 23, '#c98b4b', WOOD, 1), s.rect(448, 243, 6, 23, '#c98b4b', WOOD, 1)
    # the mule from the right, with its head at the window
    c = '#7b6a58'
    for x in (566, 582, 632, 648):
        s.line(x, 284, x, 332, c, 9), s.line(x, 330, x, 336, INK, 9)
    s.path('M548 262 C552 236 600 242 640 240 C668 240 668 292 650 296 C610 302 566 300 554 290 Z', c, INK, 2)
    s.path('M552 284 C546 262 524 250 520 236 L542 222 C556 232 574 242 578 250 Z', c, INK, 2)
    s.path('M544 222 C530 214 516 222 496 238 C488 246 496 256 508 252 L540 244 Z', c, INK, 2)
    s.path('M534 220 L528 192 L542 216 Z', c, INK, 2), s.path('M543 222 L546 192 L553 222 Z', c, INK, 2)
    s.dot(522, 231, INK, 3), s.dot(497, 245, INK, 2), s.path('M656 250 C674 262 668 288 674 300', stroke=INK, width=3)
    s.path('M212 306 C240 330 160 340 150 360 L210 360 C214 344 280 332 268 306 Z', PALE)
    return s


def draw(lang, t, num):
    assert [round(turns(WAYS[k])) for k in 'ABCD'] == [1, 0, 1, 2] and add((1, 0, 0), (0, 1, 0)) in corners(FRONT) and len(NET) == 6
    for i, make in enumerate((breakfast, first, riddle, ways, lands, fingers, cases, shadows, noon)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
