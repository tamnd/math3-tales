"""The eight pictures of G1 3.4: two bowls, a sphere, its cut, four seams, a hat, a road with two inns, two windows, and the road of the tale."""
from math import cos, hypot, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import PLACE, height

WHITE, WATER, RED = '#f7f4ec', '#9cc7e6', '#a33c3c'
SKY = '#c3d8ec'
TEXT = {
    'en': dict(
        white='the white bowl X', blue='the blue bowl Y', crumb='a crumb, or the sea', sew='sew', sphere='the sphere', upper='blue cloth: up', lower='white cloth: down', cloth='both cloths, pressed flat',
        rim='rim: height 0', eight='a point on a point', bag='the whole rim on one point', twice='the rim twice round a ring', strips='an edge on an edge',
        results=['figure eight', 'sphere', 'projective plane', 'Klein bottle'], tube='tube', hat='hat', flat='pressed flat', lantern='lantern', top='pull', bottom='pull both',
        maps=['first copy', 'second copy'], sewn='sewn', free='not sewn', road_new='the new road', inn1='blue inn', inn2='orange inn',
        keys=["Alice's piece", "Oliver's piece", 'in both'], rests='resting places 1, 1/2, 1/3, 1/4, ...',
        road=[('Side by side', 'one world of two'), ('Rim to rim', 'a sphere'), ('A seam', 'is a map f'), ('Party hat', 'a new tip'),
              ('Two inns', 'no room to part'), ('Next', 'a brass wheel')],
        titles=['A white bowl and a blue bowl side by side, with a dashed round piece in each and an ant in each piece',
                'A blue bowl upside down over a white bowl with dotted links from rim to rim, and the sphere that they make, with a pond on the seam',
                'A circle cut through the middle: over the place 0.6 the blue half has the height 0.8 and the white half has the height -0.8',
                'Four ways to sew: two rings at one point, a rim on one point, a rim twice round a ring, and two strips edge on edge',
                'A tube with a string at its upper rim, a party hat, a round cloth with the tip in the middle, and a lantern',
                'Two roads with links at each place but not at 0, and one road with a blue inn and an orange inn at 0',
                'A road that parts at 0 for two inns. The blue piece and the orange piece have a dark piece in common',
                'Six steps: side by side, rim to rim, a seam, a hat, two inns, and the question of the next tale']),
    'vi': dict(
        white='bát trắng X', blue='bát xanh Y', crumb='bánh, hay biển', sew='khâu', sphere='mặt cầu', upper='miếng xanh: đi lên', lower='miếng trắng: đi xuống', cloth='hai miếng vải ép phẳng',
        rim='mép: độ cao 0', eight='điểm khâu vào điểm', bag='cả mép về một điểm', twice='mép quấn hai vòng quanh vòng', strips='mép khâu vào mép',
        results=['hình số tám', 'mặt cầu', 'mặt phẳng xạ ảnh', 'chai Klein'], tube='cái ống', hat='chiếc mũ', flat='ấn bẹp', lantern='đèn lồng', top='rút', bottom='rút cả hai',
        maps=['bản thứ nhất', 'bản thứ hai'], sewn='khâu', free='không khâu', road_new='con đường mới', inn1='quán xanh', inn2='quán cam',
        keys=['quãng của Alice', 'quãng của Oliver', 'có trong cả hai'], rests='các chỗ nghỉ chân 1, 1/2, 1/3, 1/4, ...',
        road=[('Để cạnh nhau', 'hai thành một'), ('Miệng kề miệng', 'mặt cầu'), ('Đường nối', 'là ánh xạ f'), ('Chiếc mũ', 'thêm một chóp'),
              ('Hai quán trọ', 'không tách được'), ('Tiếp theo', 'bánh xe đồng')],
        titles=['Bát trắng và bát xanh để cạnh nhau, trong mỗi bát có một mảnh tròn viền nét đứt và một con kiến',
                'Bát xanh úp phía trên bát trắng, có nét chấm nối miệng với miệng, và mặt cầu ghép được với cái ao nằm trên đường nối',
                'Đường tròn bổ qua giữa: ở vị trí 0,6 nửa xanh có độ cao 0,8 và nửa trắng có độ cao -0,8',
                'Bốn cách khâu: hai chiếc vòng ở một điểm, mép về một điểm, mép quấn hai vòng, và hai dải giấy mép với mép',
                'Cái ống có sợi dây ở mép trên, chiếc mũ sinh nhật, miếng vải tròn có chóp ở giữa, và cái đèn lồng',
                'Hai con đường nối với nhau ở mọi chỗ trừ số 0, và một con đường có quán xanh và quán cam ở số 0',
                'Con đường tách ra ở số 0 cho hai quán trọ. Quãng xanh và quãng cam có chung một phần sẫm',
                'Sáu bước: để cạnh nhau, miệng kề miệng, đường nối, chiếc mũ, hai quán trọ, và câu hỏi của truyện sau']),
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


def moebius(u, v):
    a, w = 2 * pi * u - pi / 2, .42 * (2 * v - 1)
    return (1 + w * cos(a / 2)) * cos(a), (1 + w * cos(a / 2)) * sin(a), w * sin(a / 2)


def ant(s, x, y, colour=INK):
    for dx in (-7, 0, 7):
        s.add(f'<ellipse cx="{x+dx}" cy="{y}" rx="4.6" ry="3.8" fill="{colour}"/>')
        s.line(x + dx, y + 2, x + dx - 2, y + 8, colour, 1.2)
    s.line(x + 10, y - 3, x + 15, y - 9, colour, 1.2)


def bowl(s, cx, cy, r, colour, inside, over=False):
    """Half a ball with its rim at the height cy, open to the top, or upside down."""
    q = .3 * r
    if over:
        s.path(f'M{cx-r} {cy}A{r} {r} 0 0 1 {cx+r} {cy}A{r} {q} 0 0 1 {cx-r} {cy}z', colour, INK, 2)
    else:
        s.path(f'M{cx-r} {cy}A{r} {r} 0 0 0 {cx+r} {cy}z', colour, INK, 2)
        s.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{q}" fill="{inside}" stroke="{INK}" stroke-width="2"/>')


def inn(s, x, y, colour):
    s.rect(x - 14, y - 15, 28, 21, '#fff', colour, 2.4)
    s.poly([(x - 19, y - 15), (x, y - 31), (x + 19, y - 15)], colour, colour, 1.4)
    s.rect(x - 4, y - 6, 8, 12, colour)


def patch(s, x, y, rx, ry, colour=ORANGE):
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{colour}" fill-opacity=".25" stroke="{colour}" stroke-width="2" stroke-dasharray="6 5"/>')


def drape(cx, cy, r, turns, grow):
    """A line that goes round a ring several times, a little outside of it, and closes."""
    n = 60 * turns
    return [(cx + (r + grow * (1 - cos(2 * pi * k / n)) / 2) * cos(2 * pi * turns * k / n - pi / 2), cy + (r + grow * (1 - cos(2 * pi * k / n)) / 2) * sin(2 * pi * turns * k / n - pi / 2)) for k in range(n + 1)]


def draw(lang, t, num):
    # 1 two bowls side by side
    s = Sheet(700, 250)
    bowl(s, 170, 84, 118, WHITE, '#ebe5d6')
    bowl(s, 530, 84, 118, SKY, '#dfeaf5')
    patch(s, 150, 86, 48, 19)
    ant(s, 148, 85)
    patch(s, 566, 82, 40, 16)
    ant(s, 564, 81)
    s.dot(350, 190, '#c79a55', 6)
    s.dot(356, 193, '#c79a55', 4)
    s.text(350, 172, t['crumb'], size=15)
    s.line(278, 206, 422, 206, GREY, 1.4)
    s.text(170, 236, t['white'], bold=True)
    s.text(530, 236, t['blue'], bold=True)
    s.save('01', lang, t['titles'][0])

    # 2 rim to rim
    s = Sheet(700, 380)
    cx, r = 180, 120
    low, high = 222, 156
    bowl(s, cx, low, r, WHITE, '#ebe5d6')
    bowl(s, cx, high, r, SKY, None, over=True)
    q = .3 * r
    pond = 34
    s.path(f'M{cx-pond} {high+q-1.5}A{pond} {pond} 0 0 1 {cx+pond} {high+q-1.5}Q{cx} {high+q+1.5} {cx-pond} {high+q-1.5}z', WATER, ORANGE, 2, extra='stroke-dasharray="6 4"')
    s.path(f'M{cx-pond} {low+q-1.5}A{pond} {pond} 0 0 0 {cx+pond} {low+q-1.5}Q{cx} {low+q+1.5} {cx-pond} {low+q-1.5}z', WATER, ORANGE, 2, extra='stroke-dasharray="6 4"')
    for a in (180, 135, 90, 45, 0):
        x, dy = cx + r * cos(a * pi / 180), q * sin(a * pi / 180)
        s.line(x, high + dy, x, low + dy, INK, 1.6, '2 5')
        s.dot(x, high + dy, INK, 3.6)
        s.dot(x, low + dy, INK, 3.6)
    s.arrow(330, 190, 392, 190, INK, 2.5)
    s.text(361, 176, t['sew'])
    cx, cy = 540, 190
    s.path(f'M{cx-r} {cy}A{r} {r} 0 0 1 {cx+r} {cy}A{r} {q} 0 0 1 {cx-r} {cy}z', SKY)
    s.path(f'M{cx-r} {cy}A{r} {r} 0 0 0 {cx+r} {cy}A{r} {q} 0 0 1 {cx-r} {cy}z', WHITE)
    s.ring(cx, cy, r, r, INK, 2, '')
    s.add(f'<ellipse cx="{cx}" cy="{cy+q}" rx="{pond}" ry="{pond-3}" fill="{WATER}" stroke="{ORANGE}" stroke-width="2" stroke-dasharray="6 4"/>')
    s.path(f'M{cx-r} {cy}A{r} {q} 0 0 0 {cx+r} {cy}', stroke=INK, width=1.8, extra='stroke-dasharray="7 4"')
    s.path(f'M{cx-r} {cy}A{r} {q} 0 0 1 {cx+r} {cy}', stroke=GREY, width=1.2, extra='stroke-dasharray="3 5"')
    ant(s, cx, cy + q - 5)
    s.text(180, 366, t['white'].rsplit(' ', 1)[0] + ' + ' + t['blue'].rsplit(' ', 1)[0], bold=True)
    s.text(cx, 366, t['sphere'], bold=True)
    s.save('02', lang, t['titles'][1])

    # 3 the cut through the sphere
    s = Sheet(700, 340)
    cx, cy, u = 330, 170, 130
    s.line(cx - u - 50, cy, cx + u + 50, cy, GREY, 1.4)
    up = [(cx + u * cos(k * pi / 60), cy - u * sin(k * pi / 60)) for k in range(61)]
    down = [(x, 2 * cy - y) for x, y in up]
    s.curve(up, BLUE, 4)
    s.curve(down, '#b6aa8b', 4)
    s.line(cx - u, cy - 3, cx + u, cy - 3, BLUE, 4)
    s.line(cx - u, cy + 3, cx + u, cy + 3, '#b6aa8b', 4)
    x, h = cx + u * PLACE, u * height(PLACE)
    s.arrow(x, cy - 6, x, cy - h + 8, BLUE, 2.2)
    s.arrow(x, cy + 6, x, cy + h - 8, '#8d8160', 2.2)
    s.dot(x, cy - h, BLUE, 6)
    s.dot(x, cy + h, '#8d8160', 6)
    s.text(x + 16, cy - h, num(height(PLACE)), at='start', bold=True)
    s.text(x + 16, cy + h + 10, num(-height(PLACE)), at='start', bold=True)
    s.text(x - 8, cy + 26, num(PLACE), at='end')
    for sign in (-1, 1):
        s.dot(cx + sign * u, cy, INK, 5)
    s.text(cx + u + 14, cy + 24, '1', at='start')
    s.text(cx - u - 14, cy + 24, num(-1), at='end')
    s.text(cx + u + 58, cy + 5, t['rim'], at='start')
    s.text(cx - u * .72 - 14, cy - u * .72 - 6, t['upper'], BLUE, 'end', bold=True)
    s.text(cx - u * .72 - 14, cy + u * .72 + 18, t['lower'], '#7a6f4f', 'end', bold=True)
    s.save('03', lang, t['titles'][2])

    # 4 four seams
    s = Sheet(700, 470)
    for k, (name, result) in enumerate(zip((t['eight'], t['bag'], t['twice'], t['strips']), t['results'], strict=True)):
        x0, y0 = 350 * (k % 2), 235 * (k // 2)
        s.rect(x0 + 10, y0 + 10, 330, 215, '#fff', '#d9d9d9', 1.2, 8)
        s.text(x0 + 175, y0 + 34, name, bold=True)
        s.text(x0 + 175, y0 + 212, result, bold=True, colour=RED)
    # rings
    s.ring(80, 118, 42, colour='#8d8160', width=5, dash='')
    s.dot(122, 118, BLUE, 7)
    s.arrow(134, 118, 178, 118, INK, 2.2)
    s.ring(234, 118, 42, colour=INK, width=5, dash='')
    s.dot(192, 118, INK, 6)
    # a rim on one point
    s.dot(445, 118, '#efe7d3', 52)
    s.ring(445, 118, 52, colour=BLUE, width=5, dash='')
    for a in (30, 90, 150, 210, 270, 330):
        s.dot(445 + 52 * cos(a * pi / 180), 118 + 52 * sin(a * pi / 180), BLUE, 5)
    s.arrow(512, 118, 566, 118, INK, 2.2)
    s.dot(610, 118, INK, 7)
    # a rim twice round a ring
    s.dot(90, 353, '#efe7d3', 52)
    s.ring(90, 353, 52, colour=BLUE, width=5, dash='')
    s.arrow(156, 353, 192, 353, INK, 2.2)
    s.ring(262, 353, 32, colour=INK, width=5, dash='')
    laps = drape(262, 353, 41, 2, 15)
    s.curve(laps, BLUE, 4)
    # half way along the rim the line is over its first place again: the points above and below on the rim land on one point
    for x, y in ((90, 301), (90, 405), laps[0], laps[60], (262, 321)):
        s.dot(x, y, ORANGE, 6)
    # two strips
    rim = [(k / 60, 0) for k in range(61)], [(k / 60, 1) for k in range(61)]
    for cx, yaw in ((432, .3), (616, 2.2)):
        surface(s, cx, 353, 44, moebius, 36, 3, (yaw, .75), '#efe7d3', [(p, BLUE, 3.6) for p in rim])
    s.arrow(505, 353, 548, 353, INK, 2.2)
    s.save('04', lang, t['titles'][3])

    # 5 tube, hat, cloth and lantern
    s = Sheet(700, 290)
    top, low, r, q = 70, 214, 56, 15
    x = 80
    s.path(f'M{x-r} {top}V{low}A{r} {q} 0 0 0 {x+r} {low}V{top}z', '#efe7d3', INK, 2)
    s.add(f'<ellipse cx="{x}" cy="{top}" rx="{r}" ry="{q}" fill="#ddd3ba" stroke="{ORANGE}" stroke-width="4"/>')
    for y in (106, 142, 178):
        s.path(f'M{x-r} {y}A{r} {q} 0 0 0 {x+r} {y}', stroke=GREY, width=1.4)
    s.arrow(152, 146, 192, 146, INK, 2.2)
    s.text(172, 132, t['top'], size=15)
    x = 266
    s.path(f'M{x} {top-6}L{x-r} {low}A{r} {q} 0 0 0 {x+r} {low}z', '#efe7d3', INK, 2)
    for y in (106, 142, 178):
        w = r * (y - top + 6) / (low - top + 6)
        s.path(f'M{x-w:.1f} {y}A{w:.1f} {q*w/r:.1f} 0 0 0 {x+w:.1f} {y}', stroke=GREY, width=1.4)
    s.dot(x, top - 6, ORANGE, 7)
    s.arrow(334, 146, 374, 146, INK, 2.2)
    x = 440
    s.dot(x, 146, '#efe7d3', r)
    s.ring(x, 146, r, colour=INK, width=2, dash='')
    for k in (1, 2, 3):
        s.ring(x, 146, r * k / 4, colour=GREY, width=1.4, dash='')
    s.dot(x, 146, ORANGE, 7)
    x = 624
    s.line(526, 60, 526, 236, '#d9d9d9', 1.4)
    s.path(f'M{x} {top-6}C{x-r-24} {top+24} {x-r-24} {low-16} {x} {low+14}C{x+r+24} {low-16} {x+r+24} {top+24} {x} {top-6}z', '#f6d9a8', INK, 2)
    for y, w in ((104, 45), (142, 59), (182, 46)):
        s.path(f'M{x-w} {y}A{w} {q*w/r:.1f} 0 0 0 {x+w} {y}', stroke=GREY, width=1.4)
    s.dot(x, top - 6, ORANGE, 7)
    s.dot(x, low + 14, ORANGE, 7)
    for x, name in ((80, t['tube']), (266, t['hat']), (440, t['flat']), (624, t['lantern'])):
        s.text(x, 268, name, bold=True)
    s.text(624, 34, t['bottom'], size=15)
    s.save('05', lang, t['titles'][4])

    # 6 two copies and the new road
    s = Sheet(700, 400)
    cx, u = 370, 130
    marks = [k / 4 for k in range(-9, 10)]
    for y, name, colour in ((104, t['maps'][0], BLUE), (164, t['maps'][1], ORANGE)):
        s.line(cx - 2.35 * u, y, cx + 2.35 * u, y, INK, 3)
        s.text(cx - 2.35 * u, y - 10 if colour == BLUE else y + 22, name, colour, at='start', bold=True, size=15)
    for m in marks:
        if m:
            s.line(cx + m * u, 108, cx + m * u, 160, GREY, 1.8, '2 5')
    inn(s, cx, 92, BLUE)
    inn(s, cx, 200, ORANGE)
    s.dot(cx, 104, BLUE, 7)
    s.dot(cx, 164, ORANGE, 7)
    s.text(cx - 2.35 * u - 10, 139, t['sewn'], at='end', size=15)
    s.text(cx + 30, 204, t['free'], at='start', size=15)
    s.arrow(cx - 1.5 * u, 206, cx - 1.5 * u, 254, INK, 2.4)
    y = 312
    for sign in (-1, 1):
        s.line(cx + sign * 9, y, cx + sign * 2.35 * u, y, INK, 3)
        for m in (1, 2):
            s.line(cx + sign * m * u, y - 6, cx + sign * m * u, y + 6, INK, 2)
            s.text(cx + sign * m * u, y + 26, num(sign * m))
    s.dot(cx, y - 11, BLUE, 7)
    s.dot(cx, y + 11, ORANGE, 7)
    inn(s, cx, y - 28, BLUE)
    inn(s, cx, y + 53, ORANGE)
    s.text(cx + 26, y - 30, t['inn1'], BLUE, 'start', bold=True)
    s.text(cx + 26, y + 52, t['inn2'], ORANGE, 'start', bold=True)
    s.text(cx - 2.35 * u, y - 22, t['road_new'], at='start', bold=True)
    s.save('06', lang, t['titles'][5])

    # 7 two windows
    s = Sheet(700, 350)
    cx, y, u, gap = 330, 150, 300, 13
    def piece(reach, colour):
        s.path(f'M{cx-reach*u:.0f} {y}H{cx-gap}M{cx+gap} {y}H{cx+reach*u:.0f}', stroke=colour, width=17)
        for x in (cx - reach * u, cx + reach * u):
            s.line(x, y - 14, x, y + 14, colour, 2.4, '5 4')
    s.line(20, y, cx - gap, y, INK, 2)
    s.line(cx + gap, y, 680, y, INK, 2)
    piece(.72, BLUE)
    piece(.4, ORANGE)
    for sign in (-1, 1):
        s.line(cx + sign * gap, y, cx + sign * (.4 * u - 9), y, '#5b4a3a', 17)
    for n in range(1, 9):
        s.dot(cx + u / n, y, '#fff' if u / n < .4 * u else INK, 4)
    for n, name in ((1, '1'), (2, '1/2'), (3, '1/3')):
        s.text(cx + u / n, y + 34, name, size=15)
    s.dot(cx, y - 11, BLUE, 8)
    s.dot(cx, y + 11, ORANGE, 8)
    inn(s, cx, y - 30, BLUE)
    inn(s, cx, y + 55, ORANGE)
    s.add(kit.person('alice', cx - 60, y - 34, .55, 1))
    s.add(kit.person('oliver', cx - 60, y + 92, .55, 1))
    s.text(cx + 28, y - 36, t['inn1'], BLUE, 'start', bold=True)
    s.text(cx + 28, y + 56, t['inn2'], ORANGE, 'start', bold=True)
    s.text(cx + u + 20, y - 62, t['rests'], at='end', size=14)
    x = 60
    for name, colour in zip(t['keys'], (BLUE, ORANGE, '#5b4a3a'), strict=True):
        s.rect(x, 304, 34, 16, colour)
        s.text(x + 44, 318, name, at='start')
        x += 210
    s.save('07', lang, t['titles'][6])

    s = Sheet(700, 220)
    s.road(t['road'])
    s.save('08', lang, t['titles'][7])


both(draw, TEXT)
