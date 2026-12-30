"""The eight pictures of G1 3.3: a kingdom on a cylinder, a pond on the seam, the ring, four sheets, four worlds, two painters, and a way out."""
from math import cos, hypot, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import LATE, ring

LAND, WATER, GREEN, WOOD = '#eef1df', '#9cc7e6', '#3f7a4d', '#a9743f'
TEXT = {
    'en': dict(
        west='west', east='east', house='customs', seam='the seam', paper='on the paper', world='in the kingdom', half='half a pond', whole='two halves', dry='no room here', frog='room on all sides',
        string='the string [0, 1] with glue on 0 and 1', ring='the ring', late='0.95', names=['cylinder', 'Möbius strip', 'torus', 'Klein bottle'], free='free',
        flat='the strip laid flat', way='the way of a brush: two rounds in one line', alice='Alice', oliver='Oliver', white='still white', first='first round', second='second round',
        page='on paper: a crossing', room='in a room: one passes over', four='in four dimensions', wall='the wall: hour 0', tube='the tube: hour 1',
        road=[('Glue', 'x and y are one'), ('Seam', 'look on the paper'), ('Ring', '0 meets 1'), ('Arrows', 'four worlds'),
              ('Nose to nose', 'one side'), ('Next', 'two bowls')],
        titles=['A map with a customs house on its west border and on its east border, and the cylinder on which the two houses are one',
                'Half a pond on the east border with dry land behind it, and a pond made of two halves that meet at the seam',
                'A string with blue pieces at both ends, and a ring on which the two pieces are one blue arc round the glued point',
                'Four squares: one pair of sides with arrows alike, one pair with an arrow turned, two pairs alike, and two pairs with one arrow turned',
                'A cylinder, a Möbius strip, a torus and a Klein bottle in space, with the seams in the colours of the arrows and a red ring where the Klein bottle passes through itself',
                'A strip with the numbers 1 and 2 at crossed corners, and a long line of two rounds with a blue part, an orange part and a white part',
                'A figure eight that crosses itself, the same with one strand lifted, and a tube through a wall with two different hours',
                'Six steps: glue, seam, ring, arrows, nose to nose, and the question of the next tale']),
    'vi': dict(
        west='tây', east='đông', house='hải quan', seam='đường nối', paper='trên giấy', world='trong vương quốc', half='nửa cái ao', whole='hai nửa', dry='phía này hết chỗ', frog='còn chỗ ở mọi phía',
        string='sợi dây [0; 1] chấm hồ dán ở 0 và 1', ring='chiếc vòng', late='0,95', names=['mặt trụ', 'dải Möbius', 'mặt xuyến', 'chai Klein'], free='tự do',
        flat='dải giấy trải phẳng', way='đường đi của cây chổi: hai vòng kéo thẳng thành một hàng', alice='Alice', oliver='Oliver', white='còn trắng', first='vòng thứ nhất', second='vòng thứ hai',
        page='trên giấy: nét cắt nhau', room='trong phòng: bắc qua', four='trong bốn chiều', wall='vách ống: giờ 0', tube='đoạn ống: giờ 1',
        road=[('Dán', 'x và y là một'), ('Đường nối', 'cứ nhìn lên giấy'), ('Chiếc vòng', '0 gặp 1'), ('Mũi tên', 'bốn thế giới'),
              ('Mũi chạm mũi', 'chỉ một mặt'), ('Tiếp theo', 'hai cái bát')],
        titles=['Bản đồ có trạm hải quan ở biên giới phía tây và phía đông, và mặt trụ trên đó hai trạm là một',
                'Nửa cái ao ở biên giới phía đông, sau lưng là đất khô, và cái ao ghép từ hai nửa gặp nhau ở đường nối',
                'Sợi dây có đoạn màu xanh ở hai đầu, và chiếc vòng trên đó hai đoạn ấy thành một cung xanh quanh điểm vừa dán',
                'Bốn hình vuông: một cặp cạnh cùng hướng, một cặp có mũi tên quay ngược, hai cặp cùng hướng, và hai cặp trong đó một mũi tên quay ngược',
                'Mặt trụ, dải Möbius, mặt xuyến và chai Klein trong không gian, đường nối mang màu của mũi tên, vòng đỏ ở chỗ chai Klein chui qua chính mình',
                'Dải giấy có số 1 và số 2 ở các góc chéo nhau, và một hàng dài hai vòng với phần xanh, phần cam và phần trắng',
                'Số tám cắt chính mình, số tám có một đoạn được nhấc lên, và đoạn ống chui qua vách với hai giờ khác nhau',
                'Sáu bước: dán, đường nối, chiếc vòng, mũi tên, mũi chạm mũi, và câu hỏi của truyện sau']),
}


# surfaces in space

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


def cylinder(u, v):
    a = 2 * pi * u - pi / 2
    return .8 * cos(a), .8 * sin(a), 1.5 * v - .75


def moebius(u, v):
    a, w = 2 * pi * u - pi / 2, .42 * (2 * v - 1)
    return (1 + w * cos(a / 2)) * cos(a), (1 + w * cos(a / 2)) * sin(a), w * sin(a / 2)


def torus(u, v):
    a, b = 2 * pi * u - pi / 2, 2 * pi * v
    return (1 + .42 * cos(b)) * cos(a), (1 + .42 * cos(b)) * sin(a), .42 * sin(b)


def klein(u, v):
    """The bottle: for u up to 1/2 the neck bends over the top into the body, after that the body narrows and goes up inside as the neck. (1, v) is (0, 1 - v)."""
    a, b = 2 * pi * u, 2 * pi * v + pi / 2
    r = 4 * (1 - cos(a) / 2)
    if u < .5:
        return 6 * cos(a) * (1 + sin(a)) + r * cos(a) * cos(b), -r * sin(b), 12 * sin(a) + .75 * r * sin(a) * cos(b)
    return 6 * cos(a) * (1 + sin(a)) - r * cos(b), -r * sin(b), 12 * sin(a)


def passes():
    """Where the bottle passes through itself: at the same height the round body and the round neck, both of them circles, meet in two points."""
    front = []
    for k in range(301):
        a = pi / 2 * k / 300                                 # the height is -12 sin a for both
        x1, r1 = -6 * cos(a) * (1 - sin(a)), 4 * (1 + cos(a) / 2)
        x2, r2 = 6 * cos(a) * (1 - sin(a)), 4 * (1 - cos(a) / 2)
        gap = x2 - x1
        if gap and r1 - r2 <= gap <= r1 + r2:
            along = (gap * gap + r1 * r1 - r2 * r2) / (2 * gap)
            front.append((x1 + along, -max(r1 * r1 - along * along, 0) ** .5, -12 * sin(a)))
    return front + [(x, -y, z) for x, y, z in reversed(front)] + front[:1]


def mids(s, x1, y1, x2, y2, colour, heads=1):
    """A side of a sheet with its arrow heads in the middle."""
    s.line(x1, y1, x2, y2, colour, 5)
    long = hypot(x2 - x1, y2 - y1)
    dx, dy = (x2 - x1) / long, (y2 - y1) / long
    for k in range(heads):
        mx, my = (x1 + x2) / 2 + dx * (12 - 15 * k), (y1 + y2) / 2 + dy * (12 - 15 * k)
        s.poly([(mx, my), (mx - 19 * dx - 11 * dy, my - 19 * dy + 11 * dx), (mx - 19 * dx + 11 * dy, my - 19 * dy - 11 * dx)], colour)


def customs(s, x, y, k=1.0):
    s.rect(x - 11 * k, y - 12 * k, 22 * k, 17 * k, '#fff', INK, 1.4)
    s.poly([(x - 15 * k, y - 12 * k), (x, y - 24 * k), (x + 15 * k, y - 12 * k)], '#a33c3c', INK, 1.4)


def frog(s, x, y):
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="6.5" fill="{GREEN}"/>')
    for dx in (-4.5, 4.5):
        s.dot(x + dx, y - 6, GREEN, 3.4)
        s.dot(x + dx, y - 6.5, '#fff', 1.6)


def figure_eight(cx, cy, w, h, n=80):
    return [(cx + w * sin(2 * pi * k / n), cy - h * sin(4 * pi * k / n)) for k in range(n + 1)]


def draw(lang, t, num):
    # 1 the kingdom flat and rolled
    s = Sheet(700, 306)
    x0, y0, w, h = 60, 50, 330, 190
    s.rect(x0, y0, w, h, LAND)
    s.path(f'M{x0+90} {y0}C{x0+130} {y0+60} {x0+60} {y0+110} {x0+118} {y0+h}', stroke=WATER, width=8)
    for x, y in ((190, 40), (206, 54), (178, 58), (255, 140), (272, 150), (244, 156)):
        s.poly([(x0 + x - 9, y0 + y + 8), (x0 + x, y0 + y - 12), (x0 + x + 9, y0 + y + 8)], '#9dbb8a')
    s.line(x0, y0, x0 + w, y0, GREY, 2)
    s.line(x0, y0 + h, x0 + w, y0 + h, GREY, 2)
    for x in (x0, x0 + w):
        mids(s, x, y0 + h, x, y0, ORANGE)
    cy = y0 + 142
    for x in (x0, x0 + w):
        customs(s, x, cy)
    s.line(x0 + 215, cy + 2, x0 + w - 20, cy + 2, BLUE, 2.4, '3 5')
    s.arrow(x0 + 17, cy + 2, x0 + 78, cy + 2, BLUE, 2.4)
    s.text(x0, 34, t['west'], bold=True)
    s.text(x0 + w, 34, t['east'], bold=True)
    s.text(x0, y0 + h + 28, t['house'])
    s.text(x0 + w, y0 + h + 28, t['house'])
    s.arrow(424, 145, 470, 145, INK, 2.5)
    cx, r = 580, 78
    s.path(f'M{cx-r} {y0+10}V{y0+h-10}A{r} 22 0 0 0 {cx+r} {y0+h-10}V{y0+10}z', LAND, GREY, 2)
    s.ring(cx, y0 + 10, r, 22, GREY, 2, '')
    s.add(f'<ellipse cx="{cx}" cy="{y0+10}" rx="{r-1}" ry="21" fill="#d9dec4"/>')
    s.path(f'M{cx-r} {y0+h-10}A{r} 22 0 0 1 {cx+r} {y0+h-10}', stroke=GREY, width=1.2, extra='stroke-dasharray="4 5"')
    mids(s, cx, y0 + h + 12, cx, y0 + 32, ORANGE)
    s.path(f'M{cx-r+6} {cy-10}Q{cx-40} {cy+7} {cx-18} {cy+8}', stroke=BLUE, width=2.4, extra='stroke-dasharray="3 5"')
    s.arrow(cx + 18, cy + 8, cx + 62, cy, BLUE, 2.4)
    customs(s, cx, cy + 6)
    s.text(cx, y0 + h + 40, t['seam'], bold=True)
    s.save('01', lang, t['titles'][0])

    # 2 the pond on the border
    s = Sheet(700, 420)
    for k, (name, halves) in enumerate(((t['half'], 1), (t['whole'], 2))):
        x0 = 40 + 350 * k
        w, h, y0, r = 270, 130, 48, 40
        s.rect(x0, y0, w, h, LAND)
        mid = y0 + 76
        s.path(f'M{x0+w} {mid-r}A{r} {r} 0 0 0 {x0+w} {mid+r}z', WATER)
        s.path(f'M{x0+w} {mid-r}A{r} {r} 0 0 0 {x0+w} {mid+r}', stroke=BLUE, width=2.2, extra='stroke-dasharray="7 5"')
        if halves == 2:
            s.path(f'M{x0} {mid-r}A{r} {r} 0 0 1 {x0} {mid+r}z', WATER)
            s.path(f'M{x0} {mid-r}A{r} {r} 0 0 1 {x0} {mid+r}', stroke=BLUE, width=2.2, extra='stroke-dasharray="7 5"')
        for x in (x0, x0 + w):
            s.line(x, y0, x, y0 + h, ORANGE, 4)
        s.line(x0, y0, x0 + w, y0, GREY, 2)
        s.line(x0, y0 + h, x0 + w, y0 + h, GREY, 2)
        frog(s, x0 + w, mid)
        s.text(x0 + w / 2, 30, f"{t['paper']}: {name}", bold=True)
        s.text(x0 + w / 2, y0 + 20, t['west'] + ' ← → ' + t['east'], size=14, colour='#666')
        # after the glue
        cx, cy, big = x0 + w / 2, 306, 60
        s.rect(cx - 135, cy - 74, 270, 148, LAND)
        if halves == 2:
            s.dot(cx, cy, WATER, big)
            s.ring(cx, cy, big, colour=BLUE, width=2.2)
        else:
            s.path(f'M{cx} {cy-big}A{big} {big} 0 0 0 {cx} {cy+big}z', WATER)
            s.path(f'M{cx} {cy-big}A{big} {big} 0 0 0 {cx} {cy+big}', stroke=BLUE, width=2.2, extra='stroke-dasharray="7 5"')
        s.line(cx, cy - 74, cx, cy + 74, ORANGE, 4)
        frog(s, cx, cy)
        s.arrow(cx + 16, cy, cx + 46, cy, '#a33c3c' if halves == 1 else GREEN, 2.4)
        s.text(cx, cy - 86, t['world'], bold=True)
        s.text(cx, cy + 102, t['dry'] if halves == 1 else t['frog'], bold=True, colour='#a33c3c' if halves == 1 else GREEN)
    s.save('02', lang, t['titles'][1])

    # 3 the string and the ring
    s = Sheet(700, 286)
    x0, x1, y, cx, cy, r = 48, 348, 150, 540, 152, 92
    s.text((x0 + x1) / 2, 74, t['string'], bold=True)
    s.line(x0, y, x1, y, INK, 4)
    a = 1 - LATE + .05
    for u0, u1 in ((0, a), (1 - a, 1)):
        s.line(x0 + (x1 - x0) * u0, y, x0 + (x1 - x0) * u1, y, BLUE, 9)
    for u in (a, 1 - a):
        s.add(f'<circle cx="{x0+(x1-x0)*u}" cy="{y}" r="7" fill="#fff" stroke="{BLUE}" stroke-width="3"/>')
    for u in (0, 1):
        s.dot(x0 + (x1 - x0) * u, y, ORANGE, 9)
        s.text(x0 + (x1 - x0) * u, y + 38, u)
    s.dot(x0 + (x1 - x0) * LATE, y, INK, 5)
    s.text(x0 + (x1 - x0) * LATE - 4, y - 20, t['late'])
    s.arrow(384, y, 424, y, INK, 2.5)
    s.text(cx, 30, t['ring'], bold=True)
    s.ring(cx, cy, r, colour=INK, width=4, dash='')
    arc = [(cx + r * ring(k / 200 * 2 * a - a)[0], cy - r * ring(k / 200 * 2 * a - a)[1]) for k in range(201)]
    s.curve(arc, BLUE, 9)
    for p in (arc[0], arc[-1]):
        s.add(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="7" fill="#fff" stroke="{BLUE}" stroke-width="3"/>')
    s.dot(cx + r, cy, ORANGE, 9)
    s.text(cx + r + 18, cy + 5, '0 ~ 1', at='start')
    px, py = ring(LATE)
    s.dot(cx + r * px, cy - r * py, INK, 5)
    s.text(cx + r * px + 14, cy - r * py + 12, t['late'], at='start')
    s.save('03', lang, t['titles'][2])

    # 4 four sheets
    s = Sheet(700, 218)
    for k, name in enumerate(t['names']):
        x0, y0, w = 38 + 168 * k, 26, 120
        s.rect(x0, y0, w, w, SAND)
        if k < 2:
            for y in (y0, y0 + w):
                s.line(x0, y, x0 + w, y, GREY, 2)
        else:
            for y in (y0, y0 + w):
                mids(s, x0, y, x0 + w, y, BLUE, 2)
        mids(s, x0, y0 + w, x0, y0, ORANGE)
        if k in (0, 2):
            mids(s, x0 + w, y0 + w, x0 + w, y0, ORANGE)
        else:
            mids(s, x0 + w, y0, x0 + w, y0 + w, ORANGE)
        s.text(x0 + w / 2, y0 + w + 36, name, bold=True)
    s.save('04', lang, t['titles'][3])

    # 5 four worlds
    s = Sheet(700, 520)
    skin = '#f0dfbd'
    line = [k / 40 for k in range(41)]
    cross = [(0, v) for v in line]
    surface(s, 175, 118, 92, cylinder, 30, 3, (.35, .42), skin, [(cross, ORANGE, 5), ([(u, 0) for u in line], INK, 1.6), ([(u, 1) for u in line], INK, 1.6)])
    surface(s, 520, 118, 96, moebius, 40, 4, (.5, .75), skin, [(cross, ORANGE, 5), ([(k / 60, 0) for k in range(61)], INK, 1.8), ([(k / 60, 1) for k in range(61)], INK, 1.8)])
    surface(s, 175, 372, 84, torus, 36, 16, (.45, .8), skin, [(cross, ORANGE, 5), ([(u, .25) for u in line], BLUE, 5)])
    view, middle, size = (-.55, .25), (-2, 0, 1.6), 7.2
    surface(s, 530, 372, size, klein, 72, 24, view, '#e9d3a4', [([(k / 90, 0) for k in range(91)], BLUE, 3.6), (cross, ORANGE, 4)], .42, middle, .5)
    ring_at = [turn([a - b for a, b in zip(p, middle, strict=True)], *view) for p in passes()]
    s.curve([(530 + size * p[0], 372 - size * p[1]) for p in ring_at], '#a33c3c', 3.4)
    for (x, y), name in zip(((175, 246), (520, 246), (175, 500), (520, 500)), t['names'], strict=True):
        s.text(x, y, name, bold=True)
    s.save('05', lang, t['titles'][4])

    # 6 the painters
    s = Sheet(700, 446)
    x0, y0, w, h = 150, 50, 400, 74
    s.text(350, 28, t['flat'], bold=True)
    s.rect(x0, y0, w, h, SAND)
    for y in (y0, y0 + h):
        s.line(x0, y, x0 + w, y, GREY, 2)
    mids(s, x0, y0 + h, x0, y0, ORANGE)
    mids(s, x0 + w, y0, x0 + w, y0 + h, ORANGE)
    for x, y, words in ((x0 - 22, y0 + 8, 2), (x0 - 22, y0 + h + 4, 1), (x0 + w + 22, y0 + 8, 1), (x0 + w + 22, y0 + h + 4, 2)):
        s.text(x, y, words, bold=True)
    x0, y0, w, h = 50, 330, 600, 46
    s.text(350, 170, t['way'], bold=True)
    s.rect(x0, y0, w, h, '#fff')
    s.rect(x0, y0, w / 4, h, BLUE, None, opacity=.75)
    s.rect(x0 + w / 4, y0, w / 4, h, ORANGE, None, opacity=.75)
    s.rect(x0, y0, w, h, 'none', INK, 1.6)
    s.line(x0 + w / 2, y0 - 34, x0 + w / 2, y0 + h + 14, INK, 1.6, '7 5')
    s.text(x0 + 3 * w / 4, y0 + h / 2 + 6, t['white'])
    m = x0 + w / 4
    for who, side, colour, tall in (('alice', 1, BLUE, 104), ('oliver', -1, ORANGE, 118)):
        x, hand = m - 17 * side, (m - 17 * side - side * 6, y0 - .92 * (tall - 36) + 34)
        s.line(hand[0], hand[1], hand[0] - 13 * side, y0 - 9, WOOD, 4)
        s.poly([(hand[0] - 9 * side, y0 - 12), (hand[0] - 18 * side, y0 - 9), (hand[0] - 21 * side, y0), (hand[0] - 8 * side, y0)], colour)
        s.add(kit.person(who, x, y0, .92, side, -112))
    s.text(m - 56, y0 - 74, t['alice'], at='end')
    s.text(m + 50, y0 - 74, t['oliver'], at='start')
    s.arrow(x0 + 6, y0 - 14, x0 + 84, y0 - 14, BLUE, 3)
    s.arrow(x0 + w / 2 - 8, y0 - 14, x0 + w / 2 - 86, y0 - 14, ORANGE, 3)
    s.text(m, y0 + h + 40, t['first'])
    s.text(x0 + 3 * w / 4, y0 + h + 40, t['second'])
    s.save('06', lang, t['titles'][5])

    # 7 the way out
    s = Sheet(700, 280)
    s.rect(24, 40, 190, 150, SAND, GREY, 1.2)
    s.curve(figure_eight(119, 115, 76, 44), INK, 4)
    s.ring(119, 115, 15, colour='#a33c3c', width=2.4, dash='')
    s.poly([(258, 190), (420, 190), (452, 80), (290, 80)], SAND, GREY, 1.2)
    n = 80
    flat = figure_eight(355, 142, 66, 32, n)
    a, b = flat[n // 2 - 7], flat[n // 2 + 7]
    s.curve(flat[n // 2 + 7:] + flat[:n // 2 - 6], INK, 4)
    s.curve(flat[-7:] + flat[:8], INK, 4)
    s.line(355, 101, 355, 138, GREY, 1.6, '3 4')
    bridge = f'M{a[0]:.1f} {a[1]:.1f}C{a[0] - 4:.1f} 78 {b[0] + 4:.1f} 66 {b[0]:.1f} {b[1]:.1f}'
    s.path(bridge, stroke=SAND, width=10)
    s.path(bridge, stroke=BLUE, width=4.5)
    # the wall and the tube
    s.poly([(560, 60), (600, 40), (600, 170), (560, 190)], '#cfd9e6', GREY, 1.4, .9)
    s.path('M486 98H580A9 17 0 0 1 580 132H486z', '#f6c79a', ORANGE, 2)
    s.path('M580 98H668V132H580A9 17 0 0 0 580 98z', '#f6c79a', ORANGE, 2)
    s.ring(668, 115, 9, 17, ORANGE, 2, '')
    s.add(f'<ellipse cx="668" cy="115" rx="8" ry="16" fill="{PALE}"/>')
    s.ring(580, 115, 9, 17, '#a33c3c', 2.6, '')
    for x, name in ((119, t['page']), (355, t['room']), (580, t['four'])):
        s.text(x, 222, name, bold=True, size=15 if lang == 'en' else 14)
    s.text(580, 246, t['wall'], size=15)
    s.text(580, 268, t['tube'], size=15)
    s.save('07', lang, t['titles'][6])

    s = Sheet(700, 220)
    s.road(t['road'])
    s.save('08', lang, t['titles'][7])


both(draw, TEXT)
