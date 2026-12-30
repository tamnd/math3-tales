"""The seven pictures of G1 3.5: two turns, half-open pieces, a tape on a rim, a tiled floor, a clock without a tip, spilled glue, and the road of the tale."""
from math import cos, hypot, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CLOCK, DOUBLED, NEXT, OTHER, PUSH, ROOT, SHIFT, START, TURN

BRASS = '#ead9a3'
TEXT = {
    'en': dict(
        wheel='the brass wheel', all='the circle of all turns', near='close to 30°', none='0°: do nothing',
        room='room on the right', wrong='nothing on the right of 0', piece='[0, 1) is open', turned='(−1, 0] is not open', undo='undo: x goes to −x',
        tape='the tape', marks=['−0.7', '0.3', '1.3', '2.3'], rim='the rim', one='all four are here', zero='0, 1, 2, 3',
        floor='the floor has no end', tile='one tile', torus='the torus', step='one step', clock='2 or 8?', hours='all positions, once round in six hours', lunch='Lunch?',
        close='the blue piece under a lens', pushes=['1/3 + 0.17', '√2 − 0.91'], land=['0.5033...', '0.5042...'], ends=['0.50', '0.51'], plain=['0', '0.5', '1', '1.5'],
        road=[('Turns', 'add and undo'), ('A small error', 'stays small'), ('Orbit', 'under one finger'), ('Rim and torus', 'from line and plane'),
              ('Spilled glue', 'no pieces left'), ('Next', 'a cut in the middle')],
        titles=['A wheel whose chalk dot goes from the top by 30 degrees and by 60 degrees more, and the circle of all turns with a blue arc round 30 degrees',
                'The piece from 0 to 1 with room on the right of 0, and below it the same piece turned over with nothing on the right of 0',
                'A tape with four marks and four blue pieces, and a rim on which the four marks are one place and the pieces are one arc',
                'A floor of square tiles with one dot in each tile and a cat, one tile with arrows on its sides, and a torus',
                'A clock whose hand goes equally far to 2 and to 8, Oliver, and a circle with the six pairs of hours that look alike',
                'A tape on which one third and the root of 2 are pushed into a short piece near 0.5, and the piece under a lens',
                'Six steps: turns, small errors, orbits, rim and torus, spilled glue, and the question of the next page']),
    'vi': dict(
        wheel='bánh xe đồng', all='đường tròn của mọi cái xoay', near='sát bên 30°', none='0°: không làm gì',
        room='còn chỗ ở bên phải', wrong='bên phải số 0 không còn gì', piece='[0; 1) mở', turned='(−1; 0] không mở', undo='gỡ lại: x đến −x',
        tape='cuộn thước', marks=['−0,7', '0,3', '1,3', '2,3'], rim='vành bánh xe', one='cả bốn nằm ở đây', zero='0, 1, 2, 3',
        floor='sàn nhà vô tận', tile='một viên gạch', torus='mặt xuyến', step='một bước', clock='2 giờ hay 8 giờ?', hours='mọi vị trí, sáu giờ là một vòng', lunch='Cơm trưa?',
        close='mảnh xanh nhìn qua kính lúp', pushes=['1/3 + 0,17', '√2 − 0,91'], land=['0,5033...', '0,5042...'], ends=['0,50', '0,51'], plain=['0', '0,5', '1', '1,5'],
        road=[('Những cái xoay', 'gộp và gỡ lại'), ('Sai một chút', 'thì chỉ lệch một chút'), ('Quỹ đạo', 'dưới một ngón tay'), ('Vành và xuyến', 'từ thước và sàn'),
              ('Lọ hồ đổ', 'chẳng còn mảnh nào'), ('Tiếp theo', 'cắt dọc chính giữa')],
        titles=['Bánh xe có chấm phấn đi từ đỉnh thêm 30 độ rồi thêm 60 độ, và đường tròn của mọi cái xoay với cung xanh quanh 30 độ',
                'Mảnh từ 0 đến 1 còn chỗ ở bên phải số 0, và bên dưới là mảnh ấy lật ngược, bên phải số 0 không còn gì',
                'Cuộn thước có bốn dấu và bốn mảnh xanh, và vành bánh xe trên đó bốn dấu là một chỗ, bốn mảnh là một cung',
                'Sàn gạch vuông có một chấm trong mỗi viên và một con mèo, một viên gạch có mũi tên trên các cạnh, và mặt xuyến',
                'Đồng hồ có kim dài đều về phía số 2 và số 8, Oliver, và đường tròn với sáu cặp giờ trông giống nhau',
                'Cuộn thước trên đó một phần ba và căn bậc hai của 2 được đẩy vào một mảnh ngắn gần 0,5, và mảnh ấy qua kính lúp',
                'Sáu bước: cái xoay, sai một chút, quỹ đạo, vành và xuyến, lọ hồ đổ, và câu hỏi của trang sau']),
}


def turn(p, yaw, pitch):
    """Seen from the front: (right, up, towards the reader)."""
    x, y, z = p
    x, y = x * cos(yaw) - y * sin(yaw), x * sin(yaw) + y * cos(yaw)
    return x, z * cos(pitch) + y * sin(pitch), -y * cos(pitch) + z * sin(pitch)


def tint(colour, k):
    """The colour with the light k from 0 (dark) to 1 (light)."""
    rgb = [int(colour[i:i + 2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{int(c * (.62 + .38 * k)):02x}' for c in rgb)


def surface(s, cx, cy, size, f, nu, nv, view, colour, seams=(), opacity=1.0, centre=(0, 0, 0), before=.2):
    """The map f of the unit square, as small patches from the far ones to the near ones. A seam is (list of (u, v), colour, arrow)."""
    def at(u, v):
        p = f(u, v)
        return turn([a - b for a, b in zip(p, centre, strict=True)], *view)
    things = []
    for i in range(nu):
        for j in range(nv):
            c = [at((i + a) / nu, (j + b) / nv) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]
            d, e = [[c[k + 2][m] - c[k][m] for m in range(3)] for k in (0, 1)]
            n = (d[1] * e[2] - d[2] * e[1], d[2] * e[0] - d[0] * e[2], d[0] * e[1] - d[1] * e[0])
            size_n = hypot(*n) or 1
            light = abs(n[0] * -.35 + n[1] * .55 + n[2] * .76) / size_n
            points = 'M' + 'L'.join(f'{cx + size * p[0]:.1f} {cy - size * p[1]:.1f}' for p in c) + 'z'
            fill = tint(colour, light)
            things.append((sum(p[2] for p in c) / 4, f'<path d="{points}" fill="{fill}" stroke="{fill}"/>'))
    for way, c, width in seams:
        p = [at(u, v) for u, v in way]
        for a, b in zip(p, p[1:], strict=False):
            x1, y1, x2, y2 = cx + size * a[0], cy - size * a[1], cx + size * b[0], cy - size * b[1]
            things.append(((a[2] + b[2]) / 2 + before, f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{width}" stroke-opacity="1"/>'))
    s.add(f'<g stroke-width=".6" fill-opacity="{opacity}" stroke-opacity="{opacity if opacity == 1 else opacity / 2}" stroke-linejoin="round" stroke-linecap="round">' + ''.join(t for _, t in sorted(things, key=lambda t: t[0])) + '</g>')


def torus(u, v):
    a, b = 2 * pi * u - pi / 2, 2 * pi * v
    return (1 + .42 * cos(b)) * cos(a), (1 + .42 * cos(b)) * sin(a), .42 * sin(b)


def mids(s, x1, y1, x2, y2, colour, heads=1):
    """A side of a sheet with its arrow heads in the middle."""
    s.line(x1, y1, x2, y2, colour, 5)
    long = hypot(x2 - x1, y2 - y1)
    dx, dy = (x2 - x1) / long, (y2 - y1) / long
    for k in range(heads):
        mx, my = (x1 + x2) / 2 + dx * (12 - 15 * k), (y1 + y2) / 2 + dy * (12 - 15 * k)
        s.poly([(mx, my), (mx - 19 * dx - 11 * dy, my - 19 * dy + 11 * dx), (mx - 19 * dx + 11 * dy, my - 19 * dy - 11 * dx)], colour)


def spot(x, y, r, degrees):
    """The point of a clock face at an angle from the top, with the clock."""
    a = degrees * pi / 180
    return x + r * sin(a), y - r * cos(a)


def bend(s, x, y, r, start, end, colour, width=3):
    """An arc with the clock, with a head at its end."""
    back = 12 / r * 180 / pi
    s.arc(x, y, r, 90 - start, 90 - end + back, colour, width)
    s.poly([spot(x, y, r, end), spot(x, y, r + 6, end - back), spot(x, y, r - 6, end - back)], colour)


def draw(lang, t, num):
    names = iter(range(1, 8))

    def done(s):
        k = next(names)
        s.save(f'{k:02d}', lang, t['titles'][k - 1])

    # 1 two turns, and the circle of all turns
    s = Sheet(700, 300)
    x, y, r = 175, 160, 92
    s.dot(x, y, BRASS, r)
    s.ring(x, y, r, colour=INK, width=2, dash='')
    s.dot(x, y, INK, 5)
    for a in (0, TURN, TURN + NEXT):
        s.line(x, y, *spot(x, y, r, a), GREY, 1.4, '4 4')
    bend(s, x, y, 58, 0, TURN, BLUE)
    bend(s, x, y, 58, TURN, TURN + NEXT, ORANGE)
    bend(s, x, y, 112, 0, TURN + NEXT, INK, 2.4)
    for a in (0, TURN, TURN + NEXT):
        s.dot(*spot(x, y, r, a), '#fff', 7)
        s.ring(*spot(x, y, r, a), 7, colour=INK, width=2, dash='')
    s.text(*spot(x + 1, y + 5, 74, 15), '30°', BLUE, size=14, bold=True)
    s.text(*spot(x + 3, y + 5, 36, 62), '60°', ORANGE, size=14, bold=True)
    s.text(*spot(x + 12, y + 2, 122, 48), '90°', INK, bold=True, at='start')
    s.text(x, 288, t['wheel'], bold=True)
    x = 515
    s.ring(x, y, r, colour=INK, width=2.4, dash='')
    s.arc(x, y, r, 90 - TURN + 14, 90 - TURN - 14, BLUE, 9)
    for a, c in ((0, INK), (TURN, BLUE), (90, INK), (359, ORANGE)):
        s.dot(*spot(x, y, r, a if a != 359 else 350), c, 6)
    s.text(x, y - r - 15, t['none'], at='start', size=14)
    s.text(x - 22, y - r - 5, '359°', ORANGE, at='end', bold=True)
    s.text(*spot(x + 12, y + 2, r, 34), t['near'], BLUE, at='start', bold=True)
    s.text(x + r + 13, y + 5, '90°', at='start', bold=True)
    s.text(x, 288, t['all'], bold=True)
    done(s)

    # 2 half-open pieces
    s = Sheet(700, 270)
    x0, u = 350, 220
    for k, y in enumerate((70, 200)):
        s.line(x0 - 1.35 * u, y, x0 + 1.35 * u, y, INK, 2)
        for n in (-1, 0, 1):
            s.line(x0 + n * u, y - 7, x0 + n * u, y + 7, INK, 2)
        s.line(x0, y, x0 + (u if not k else -u), y, BLUE, 9)
    for q in (.25, .5, .75):
        s.line(x0 + q * u, 78, x0 - q * u, 186, GREY, 1.4, '5 5')
        s.arrow(x0 - q * u * .9, 181, x0 - q * u, 190, GREY, 1.4, head=9)
    s.line(x0, 78, x0, 188, GREY, 1.4, '5 5')
    for n, y, lift in ((-1, 70, 30), (0, 70, 30), (1, 70, 30), (-1, 200, 30), (0, 200, 30), (1, 200, 30)):
        s.text(x0 + n * u, y + (lift if y > 100 else -17), str(n).replace('-', '−'))
    s.dot(x0, 70, BLUE, 8)
    s.dot(x0, 200, BLUE, 8)
    for xx, y in ((x0 + u, 70), (x0 - u, 200)):
        s.dot(xx, y, '#fff', 8)
        s.ring(xx, y, 8, colour=BLUE, width=2.6, dash='')
    s.text(x0 + u / 2, 30, t['room'], BLUE, bold=True)
    s.arrow(x0 + 12, 46, x0 + 70, 46, BLUE, 2.4)
    s.text(x0 + 14, 180, t['wrong'], ORANGE, at='start', bold=True)
    s.arrow(x0 + 12, 217, x0 + 70, 217, ORANGE, 2.4)
    s.text(x0 - 1.35 * u, 28, t['piece'], at='start', bold=True)
    s.text(x0 - 1.35 * u, 175, t['turned'], at='start', bold=True)
    s.text(x0 + u * .62, 128, t['undo'], GREY, at='start')
    done(s)

    # 3 the tape and the rim
    s = Sheet(700, 390)
    x0, u, y = 222, 125, 62
    s.rect(20, y - 17, 660, 34, BRASS, INK, 1.6)
    for n in (-1, 0, 1, 2, 3):
        s.line(x0 + n * u, y - 17, x0 + n * u, y + 17, INK, 2)
        s.text(x0 + n * u, y - 25, str(n).replace('-', '−'), bold=True)
    cx, cy, r = 350, 268, 88
    tip = (cx + r * cos(2 * pi * float(START)), cy - r * sin(2 * pi * float(START)))
    for k, name in zip((-1, 0, 1, 2), t['marks'], strict=True):
        m = x0 + (float(START) + k) * u
        s.rect(m - .1 * u, y - 15, .2 * u, 30, BLUE, None, opacity=.55 if k == 0 else .3)
        s.dot(m, y, ORANGE, 5)
        s.text(m, y + 36, name, ORANGE, bold=True)
        dx, dy = tip[0] - m, tip[1] - y - 44
        s.arrow(m, y + 44, m + .9 * dx, y + 44 + .9 * dy, GREY, 1.6)
    s.dot(cx, cy, BRASS, r)
    s.ring(cx, cy, r, colour=INK, width=2, dash='')
    s.arc(cx, cy, r, 72, 144, BLUE, 9)
    s.dot(*tip, ORANGE, 7)
    s.dot(cx, cy, INK, 5)
    s.line(cx + r - 8, cy, cx + r + 8, cy, INK, 3)
    s.text(cx + r + 15, cy + 5, t['zero'], at='start', bold=True)
    s.text(cx, cy - 38, t['one'], ORANGE, size=14, bold=True)
    s.text(676, y + 36, t['tape'], at='end', bold=True)
    s.text(cx, 382, t['rim'], bold=True)
    done(s)

    # 4 the floor, a tile, the torus
    s = Sheet(700, 290)
    q, left, top = 62, 22, 30
    for i in range(5):
        for j in range(4):
            if i < 4 and j < 3:
                s.rect(left + i * q + 18, top + j * q + 18, q, q, SAND if (i + j) % 2 else '#fff', INK, 1.4, r=0)
    for i in range(5):
        s.line(left + 18 + i * q, top, left + 18 + i * q, top + 3 * q + 36, INK, 1.4)
    for j in range(4):
        s.line(left, top + 18 + j * q, left + 4 * q + 36, top + 18 + j * q, INK, 1.4)
    fx, fy = .3, .35
    for i in range(4):
        for j in range(3):
            s.dot(left + 18 + (i + fx) * q, top + 18 + (j + fy) * q, BLUE, 5)
    s.arrow(left + 18 + (1 + fx) * q + 7, top + 18 + (1 + fy) * q, left + 18 + (2 + fx) * q - 8, top + 18 + (1 + fy) * q, ORANGE, 2.4)
    s.add(kit.cat(left + 18 + 3.7 * q, top + 18 + 2.93 * q, .62))
    s.text(left + 142, 280, t['floor'], bold=True)
    s.arrow(318, 135, 350, 135, INK, 2.4)
    a, b, w = 368, 77, 116
    s.rect(a, b, w, w, SAND, None, r=0)
    mids(s, a, b + w, a, b, ORANGE)
    mids(s, a + w, b + w, a + w, b, ORANGE)
    mids(s, a, b, a + w, b, BLUE, 2)
    mids(s, a, b + w, a + w, b + w, BLUE, 2)
    s.dot(a + fx * w, b + fy * w, BLUE, 6)
    s.text(a + w / 2, 280, t['tile'], bold=True)
    s.arrow(496, 135, 524, 135, INK, 2.4)
    ring = [(k / 60, .25) for k in range(61)]
    pipe = [(.12, k / 40) for k in range(41)]
    surface(s, 612, 137, 54, torus, 64, 28, (0, .85), '#dcd6c2', [(ring, BLUE, 3.4), (pipe, ORANGE, 3.4)])
    s.text(612, 280, t['torus'], bold=True)
    done(s)

    # 5 the clock without a tip
    s = Sheet(700, 330)
    x, y, r = 135, 160, 105
    s.dot(x, y, '#fff', r)
    s.ring(x, y, r, colour=INK, width=5, dash='')
    for h in range(1, 13):
        a, b = spot(x, y, r - 20, 30 * h)
        s.text(a, b + 6, str(h), BLUE if h in (2, 8) else INK, bold=h in (2, 8), size=18 if h in (2, 8) else 16)
    a, b = spot(x, y, r - 38, 60), spot(x, y, r - 38, 240)
    s.add(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>')
    s.dot(x, y, BRASS, 5)
    s.text(x, 313, t['clock'], BLUE, bold=True)
    s.add(kit.person('oliver', 300, 268, 1.0, -1))
    s.text(300, 313, t['lunch'], bold=True)
    x, y, r = 530, 155, 78
    s.ring(x, y, r, colour=INK, width=2.4, dash='')
    for (one, two), angle in zip(CLOCK, DOUBLED, strict=True):
        a, b = spot(x, y, r, angle)
        chosen = one == 2
        s.dot(a, b, '#fff', 17)
        s.ring(a, b, 17, colour=BLUE if chosen else INK, width=2.6 if chosen else 1.6, dash='')
        p, q = spot(a, b, 11, 30 * one), spot(a, b, 11, 30 * one + 180)
        s.add(f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
        a, b = spot(x, y, r + 44, angle)
        s.text(a, b + 5, f'{one or 12}, {two}', BLUE if chosen else INK, bold=True)
    bend(s, x, y, 42, 12, 330, ORANGE, 2.6)
    s.text(x, 313, t['hours'], bold=True)
    done(s)

    # 6 fractions push numbers into the short piece
    s = Sheet(700, 300)
    x0, u, y = 60, 380, 110
    s.rect(30, y - 15, 640, 30, BRASS, INK, 1.6)
    for n, name in zip((0, .5, 1, 1.5), t['plain'], strict=True):
        s.line(x0 + n * u, y - 15, x0 + n * u, y + 15, INK, 1.6)
        s.text(x0 + n * u + (-6 if n == .5 else 6), y + 6, name, at='end' if n == .5 else 'start')
    goal = x0 + .505 * u
    s.line(goal, y - 15, goal, y + 15, BLUE, 5)
    for place, push, words, c in ((OTHER, PUSH, t['pushes'][0], ORANGE), (ROOT, -SHIFT, t['pushes'][1], INK)):
        a = x0 + place * u
        b = x0 + (place + push) * u
        s.dot(a, y, c, 6)
        h = 40 if c == ORANGE else 62
        s.path(f'M{a:.1f} {y-8}C{a:.1f} {y-h-12} {b:.1f} {y-h-12} {b:.1f} {y-24}', stroke=c, width=2)
        s.poly([(b, y - 15), (b - 6, y - 27), (b + 6, y - 27)], c)
        s.text(*((a - 4, y - 36) if c == ORANGE else ((a + b) / 2 + 20, y - 64)), words, c, at='end' if c == ORANGE else 'middle', bold=True)
    y2, l, w = 235, 130, 440
    s.poly([(goal - 3, y + 15), (goal + 3, y + 15), (l + w, y2 - 19), (l, y2 - 19)], PALE)
    s.rect(l, y2 - 19, w, 38, BLUE, None, opacity=.28, r=0)
    s.path(f'M{l} {y2-19}v38M{l+w} {y2-19}v38', stroke=BLUE, width=2.4, extra='stroke-dasharray="6 4"')
    for value, name, c in ((OTHER + PUSH, t['land'][0], ORANGE), (ROOT - SHIFT, t['land'][1], INK)):
        a = l + (value - .5) * 100 * w
        s.dot(a, y2, c, 6)
        s.text(a, y2 + 40, name, c, at='end' if c == ORANGE else 'start', bold=True)
    s.text(l - 10, y2 + 6, t['ends'][0], BLUE, at='end', bold=True)
    s.text(l + w + 10, y2 + 6, t['ends'][1], BLUE, at='start', bold=True)
    s.text(350, 206, t['close'], BLUE)
    done(s)

    # 7 the road of the tale
    s = Sheet(700, 220)
    s.road(t['road'])
    done(s)


both(draw, TEXT)
