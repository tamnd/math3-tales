"""The six pictures of N2 16.1, drawn from the numbers in sums.py."""
import math

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import CORNERS, ROPE, SIDES, height

TEXT = {
    'en': dict(
        less='minus', plus='plus', east='east', north='north', hollow='hollow', top='summit', hut='hut', turn='inside: y', hoop='hoop', net='net', out='out {}', nothing='through the three hidden sides: 0',
        words=[['rope', 'at the edge the heights', 'inside the climbs', '800'], ['bed', 'at the edge the wind along', 'inside the turning', '1'],
               ['net', 'at the edge the wind along', 'inside the turning', 'π'], ['box', 'at the edge the stream', 'inside the sources', '3']],
        along='along', across='across', zero='together 0', more='together more than 0',
        road=[('Four things', 'each with an edge'), ('Two sums', 'at the edge and inside'), ('Along or across', 'the form tells'), ('One machine', 'one more step each time'), ('One sentence', 'inside = edge'), ('The edge’s edge', 'one arrives, one leaves')],
        titles=['Left the map of the hut with contour lines and a rope from the hollow to the summit, the ends marked with minus 800 and plus 1600 and four climbs of 200. Right the bed 2 by 1 with wind arrows and the sums 0, 3, minus 2 and 0 at its sides',
                'Left a net in the form of a cap on its hoop with arrows along the hoop and the turning through the net. Right a box with the amount 1 going out through each of three sides',
                'A table with four lines, and a black cat lying on it that covers the names on the left and the numbers on the right',
                'Two pictures of the same arrows that point away from the middle: on the left a round path whose direction is square to them, on the right a round fence through which they go',
                'The four sides of the bed drawn apart as arrows counterclockwise, with plus where a side arrives at a corner and minus where one leaves',
                'Six boxes: four things, two sums, along or across, one machine, one sentence, the edge of the edge']),
    'vi': dict(
        less='trừ', plus='cộng', east='đông', north='bắc', hollow='chỗ trũng', top='đỉnh', hut='nhà gỗ', turn='ở trong: y', hoop='vành', net='lưới', out='ra {}', nothing='qua ba mặt khuất: 0',
        words=[['dây thừng', 'ở biên: độ cao', 'ở trong: các đoạn lên', '800'], ['luống rau', 'ở biên: gió dọc theo', 'ở trong: độ xoáy', '1'],
               ['tấm lưới', 'ở biên: gió dọc theo', 'ở trong: độ xoáy', 'π'], ['cái hộp', 'ở biên: nước băng qua', 'ở trong: các nguồn', '3']],
        along='dọc theo', across='băng qua', zero='cộng lại: 0', more='cộng lại: lớn hơn 0',
        road=[('Bốn món đồ', 'món nào cũng có biên'), ('Hai tổng', 'ở biên và ở trong'), ('Dọc hay băng qua', 'xem nó là dạng nào'), ('Một cỗ máy', 'mỗi lần thêm một bước'), ('Một câu', 'ở trong = ở biên'), ('Biên của biên', 'một tới, một đi')],
        titles=['Bên trái là bản đồ quanh nhà gỗ với các đường mức và sợi dây từ chỗ trũng tới đỉnh, hai đầu ghi trừ 800 và cộng 1600, bốn đoạn lên 200. Bên phải là luống rau 2 nhân 1 với mũi tên gió và các tổng 0, 3, trừ 2, 0 ở bốn cạnh',
                'Bên trái là tấm lưới hình chỏm trên vành với mũi tên dọc vành và độ xoáy qua lưới. Bên phải là cái hộp, qua mỗi mặt trong ba mặt có 1 đi ra',
                'Một bảng bốn dòng, có con mèo đen nằm lên trên, che các tên ở bên trái và các con số ở bên phải',
                'Hai hình có cùng những mũi tên chỉ từ giữa ra ngoài: bên trái là con đường tròn vuông góc với chúng, bên phải là hàng rào tròn bị chúng băng qua',
                'Bốn cạnh của luống rau vẽ tách rời thành mũi tên ngược chiều kim đồng hồ, dấu cộng ở chỗ cạnh tới góc và dấu trừ ở chỗ cạnh rời góc',
                'Sáu ô: bốn món đồ, hai tổng, dọc hay băng qua, một cỗ máy, một câu, biên của biên']),
}


def contour(f, level, x0, x1, y0, y1, n):
    """Short pieces of the line f = level, from a fine net of squares."""
    out, hx, hy = [], (x1 - x0) / n, (y1 - y0) / n
    for i in range(n):
        for j in range(n):
            q = [(x0 + (i + a) * hx, y0 + (j + b) * hy) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]
            v = [f(*p) - level for p in q]
            cut = []
            for k in range(4):
                a, b = v[k], v[(k + 1) % 4]
                if (a < 0) != (b < 0):
                    t = a / (a - b)
                    cut.append(tuple(q[k][m] + t * (q[(k + 1) % 4][m] - q[k][m]) for m in (0, 1)))
            out += [(cut[m], cut[m + 1]) for m in range(0, len(cut) - 1, 2)]
    return out


def view(x0, y0, unit, az=-35, el=28):
    a, e = math.radians(az), math.radians(el)

    def at(x, y, z):
        right, near = y * math.cos(a) - x * math.sin(a), x * math.cos(a) + y * math.sin(a)
        return x0 + unit * right, y0 - unit * (z * math.cos(e) - near * math.sin(e))
    return at


def rope_and_bed(t, num):
    s = Sheet(700, 360)
    p = s.plane(165, 190, 88, (-1, 1), (-1, 1), grid=False, names=(t['east'], t['north']), numbers=False)
    for level in range(900, 1600, 100):
        for a, b in contour(height, level, -1.35, 1.35, -1.35, 1.35, 30):
            s.line(*p(*a), *p(*b), '#c9c9c9', 1.3)
    s.curve([p(*q) for q in ROPE], ORANGE, 5)
    for a, b in zip(ROPE, ROPE[1:], strict=False):
        x, y = p((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        flat = a[1] == b[1]
        s.text(x + (0 if flat else 8), y + (-10 if flat and a[1] else 22 if flat else 5), '+200', at='middle' if flat else 'start', bold=True, size=15)
    for q in ROPE[1:-1]:
        s.dot(*p(*q), INK, 4)
    s.dot(*p(-1, -1), BLUE, 9), s.dot(*p(1, 1), BLUE, 9)
    s.text(p(-1, -1)[0] + 16, p(-1, -1)[1] + 22, f"{t['hollow']}: {t['less']} 800", at='start', bold=True)
    s.text(p(1, 1)[0] + 6, p(1, 1)[1] - 16, f"{t['top']}: {t['plus']} 1600", at='middle', bold=True)
    s.text(p(0, 0)[0] + 8, p(0, 0)[1] - 8, t['hut'], at='start', size=15)
    u, x0, y0 = 128, 400, 250

    def q(x, y):
        return x0 + u * x, y0 - u * y
    for k in range(8):
        s.rect(*q(0, (k + 1) / 8), 2 * u, u / 8, ORANGE, opacity=.05 + .055 * k)
    for i in range(5):
        for j in range(4):
            x, y = .2 + .4 * i, .125 + .25 * j
            a, b = y * y, 3 * x * y
            s.arrow(q(x, y)[0] - 6 * a, q(x, y)[1] + 6 * b, q(x, y)[0] + 6 * a, q(x, y)[1] - 6 * b, GREY, 1.4, head=6)
    for a, b in zip(CORNERS, CORNERS[1:] + CORNERS[:1], strict=True):
        s.arrow(*q(*a), *q(*b), BLUE, 4, head=14)
    for (x, y), value, at in zip(((q(1, 0)[0], y0 + 26), (q(2, 0)[0] + 10, q(0, .5)[1] + 5), (q(1, 0)[0], q(0, 1)[1] - 14), (x0 - 10, q(0, .5)[1] + 5)), SIDES, ('middle', 'start', 'middle', 'end'), strict=True):
        s.text(x, y, num(float(value), sign=True), at=at, bold=True, size=19)
    s.text(q(1, 0)[0], y0 + 62, f"{t['turn']}", size=16)
    s.text(q(1, 0)[0], q(0, 1)[1] - 52, '0 + 3 − 2 + 0 = 1', bold=True)
    s.text(x0 - 4, y0 + 18, '(0; 0)' if num(.5) == '0,5' else '(0, 0)', at='end', size=14)
    return s


def net_and_box(t, num):
    s = Sheet(700, 330)
    at = view(170, 225, 108)
    for r in (.25, .5, .75):
        s.curve([at(r * math.cos(w / 30 * math.pi), r * math.sin(w / 30 * math.pi), 1 - r * r) for w in range(61)], '#e9b98a', 1.5)
    for k in range(12):
        w = k * math.pi / 6
        s.curve([at(i / 12 * math.cos(w), i / 12 * math.sin(w), 1 - (i / 12)**2) for i in range(13)], '#e9b98a', 1.5)
    s.curve([at(math.cos(w / 30 * math.pi), math.sin(w / 30 * math.pi), 0) for w in range(61)], BLUE, 5)
    for w in (20, 110, 200, 290):
        a, b = math.radians(w), math.radians(w + 14)
        s.arrow(*at(math.cos(a), math.sin(a), 0), *at(math.cos(b), math.sin(b), 0), BLUE, 5, head=17)
    for x, y in ((.45, 0), (-.25, .4), (-.2, -.45)):
        z = 1 - x * x - y * y
        s.arrow(*at(x, y, z), *at(x + .32, y + .32, z + .32), ORANGE, 4, head=12)
    s.text(170, 318, f"{t['hoop']}: π", bold=True)
    s.text(70, 60, f"{t['net']}: π", bold=True)
    faces = {'x': [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)], 'y': [(0, 1, 0), (1, 1, 0), (1, 1, 1), (0, 1, 1)], 'z': [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)]}
    at = view(470, 205, 125, az=32, el=26)
    for name in 'xyz':
        s.poly([at(*q) for q in faces[name]], BLUE, BLUE, 3, opacity=.16)
    for m, d in (((1, .5, .5), (1, 0, 0)), ((.5, 1, .5), (0, 1, 0)), ((.5, .5, 1), (0, 0, 1))):
        tip = tuple(m[i] + (1.15 if d[0] else .62) * d[i] for i in range(3))
        s.arrow(*at(*m), *at(*tip), ORANGE, 5, head=14)
        x, y = at(*tip)
        s.text(x + (10 if d[1] else -10 if d[0] else 0), y + (-10 if d[2] else 5), t['out'].format(1), at='start' if d[1] else 'end' if d[0] else 'middle', bold=True)
    s.text(510, 318, t['nothing'], size=15)
    return s


def under_the_cat(t, num):
    s = Sheet(700, 340)
    s.rect(14, 62, 672, 266, SAND, INK, 1.5, r=6)
    cols = (46, 206, 448, 658)
    for i, row in enumerate(t['words']):
        y = 110 + 56 * i
        for j, w in enumerate(row):
            s.text(cols[j], y, w, at='middle' if j == 3 else 'start', bold=j in (0, 3), size=17)
        s.text(430, y, '=', size=20)
        if i < 3:
            s.line(24, y + 22, 676, y + 22, '#d9d2c2', 1)
    c = '#1f1f1f'
    s.path('M150 318C188 240 196 130 168 92C140 66 60 66 34 96C14 150 12 262 28 318C40 330 138 330 150 318Z', c)
    s.path('M92 311C240 334 420 322 560 314C630 308 672 282 660 226C652 180 650 140 658 98', stroke=c, width=42, extra='stroke-linecap="round"')
    s.add(f'<circle cx="100" cy="62" r="39" fill="{c}"/>')
    s.poly([(63, 52), (66, 6), (96, 26)], c), s.poly([(104, 26), (134, 6), (137, 52)], c)
    s.path('M78 62q8 8 16 0M106 62q8 8 16 0M96 77l8 0l-4 5z', stroke='#fff', width=2)
    return s


def along_across(t, num):
    s = Sheet(700, 372)
    for x0, kind in ((180, 'along'), (520, 'across')):
        y0, r = 190, 92

        def at(x, y, x0=x0, y0=y0):
            return x0 + 62 * x, y0 - 62 * y
        for i in range(-2, 3):
            for j in range(-2, 3):
                if i or j:
                    s.arrow(*at(i - .15 * i, j - .15 * j), *at(i + .15 * i, j + .15 * j), GREY, 2, head=8)
        s.text(x0, 22, t[kind], bold=True, size=18)
        for k in range(12):
            w, v = math.radians(30 * k), math.radians(30 * k + 24)
            a, b = (x0 + r * math.cos(w), y0 - r * math.sin(w)), (x0 + r * math.cos(v), y0 - r * math.sin(v))
            if kind == 'along':
                s.arrow(*a, *b, BLUE, 4.5, head=13)
            else:
                s.line(*a, *b, BLUE, 5)
                m = (w + v) / 2
                s.arrow(x0 + .8 * r * math.cos(m), y0 - .8 * r * math.sin(m), x0 + 1.24 * r * math.cos(m), y0 - 1.24 * r * math.sin(m), ORANGE, 3.5, head=11)
        s.text(x0, 360, t['zero' if kind == 'along' else 'more'], bold=True)
    return s


def corners(t, num):
    s = Sheet(700, 330)
    u, x0, y0, gap = 190, 160, 260, 26

    def q(x, y):
        return x0 + u * x, y0 - u * y
    s.rect(*q(0, 1), 2 * u, u, SAND)
    for k, (a, b) in enumerate(zip(CORNERS, CORNERS[1:] + CORNERS[:1], strict=True)):
        (ax, ay), (bx, by) = q(*a), q(*b)
        dx, dy = (bx - ax) / math.dist((ax, ay), (bx, by)), (by - ay) / math.dist((ax, ay), (bx, by))
        ax, ay, bx, by = ax + gap * dx, ay + gap * dy, bx - gap * dx, by - gap * dy
        s.arrow(ax, ay, bx, by, BLUE, 5, head=16)
        ox, oy = (0, 24) if k == 0 else (22, 5) if k == 1 else (0, -14) if k == 2 else (-22, 5)
        s.text(ax + ox + (14 if k == 0 else -14 if k == 2 else 0), ay + oy + (-10 if k == 1 else 10 if k == 3 else 0), '−1', bold=True, size=18)
        s.text(bx + ox - (14 if k == 0 else -14 if k == 2 else 0), by + oy + (14 if k == 1 else -12 if k == 3 else 0), '+1', bold=True, size=18)
    sep = '; ' if num(.5) == '0,5' else ', '
    for (x, y), (ox, oy, side) in zip(CORNERS, ((-20, 32, 'end'), (20, 32, 'start'), (20, -22, 'start'), (-20, -22, 'end')), strict=True):
        s.dot(*q(x, y), INK, 7)
        s.text(q(x, y)[0] + ox, q(x, y)[1] + oy, f'({x}{sep}{y}): 0', at=side, size=16)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((rope_and_bed, net_and_box, under_the_cat, along_across, corners, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
