from math import cos, hypot, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import BOATS, CAT, LEVELS, ROWS, A, B, H, W, cat, shade, to

TEXT = {
    'en': dict(black='black', white='white', shade='shade', way='the way of the finger', edge='edge', sea='one grey', cm='cm', gap='still missing: 1/4', fair='on the water: no edge',
               boat='boat {}', lost='the shore is missing', here='What shade here?', road='road y = 0, black', coast='coast y = 1/x, white', never='always a gap', inside='everything here is darker than 1/2',
               key1='closed: the shore belongs to the island', key2='open: the edge does not belong to the set',
               road_=[('One grey', 'two edges'), ('The cat', 'one distance, one edge'), ('Two distances', 'the share of black'), ('A small step', 'a small change'), ('Closed, not meeting', 'the sum is never 0'), ('Outlines', 'darker than r')],
               titles=['A map with a black and a white island in a grey sea, and a graph with two leaps', 'Paw prints that fade from black, and a graph that ends at 3/4 with a leap',
                       'Four boats with lines to the nearest shores of the two islands', 'The sea with all greys from black to white, and a graph without a leap',
                       'A black disc without its shore touches a white one, and a white coast comes down to a black road', 'Three dashed outlines with the numbers 1/4, 1/2 and 3/4 and the four boats', 'Six steps of the tale']),
    'vi': dict(black='đen', white='trắng', shade='sắc độ', way='đường ngón tay đi', edge='chỗ gợn', sea='một màu xám', cm='cm', gap='còn thiếu 1/4', fair='trên biển: không gợn',
               boat='thuyền {}', lost='bờ đã bị bỏ đi', here='Chỗ này sắc độ nào?', road='con đường y = 0, đen', coast='bờ biển y = 1/x, trắng', never='luôn còn khoảng hở', inside='mọi chỗ trong này đậm hơn 1/2',
               key1='tập đóng: bờ thuộc về đảo', key2='tập mở: đường viền không thuộc về tập',
               road_=[('Một màu xám', 'hai chỗ gợn'), ('Con mèo', 'đo một đầu, còn chỗ gợn'), ('Hai khoảng cách', 'phần của phía đen'), ('Bước nhỏ', 'sắc độ đổi ít'), ('Đóng, không gặp nhau', 'tổng không bằng 0'), ('Đường viền', 'sắc độ nhỏ hơn r')],
               titles=['Bản đồ có đảo đen và đảo trắng giữa biển xám, và đồ thị có hai bước nhảy', 'Dấu chân mèo phai dần, và đồ thị dừng ở 3/4 rồi nhảy',
                       'Bốn con thuyền với đường nối đến điểm gần nhất trên bờ của hai đảo', 'Vùng biển có đủ màu xám từ đen đến trắng, và đồ thị không có bước nhảy',
                       'Hình tròn đen mất bờ chạm vào hình tròn trắng, và bờ biển trắng sà xuống con đường đen', 'Ba đường viền nét đứt mang số 1/4, 1/2 và 3/4 cùng bốn con thuyền', 'Sáu bước của câu chuyện']),
}
U, X0, Y0 = 24, 14, 12  # one centimetre of the map on the sheet, and the corner
WET, PAPER = '#dfe9f2', '#fff'


def grey(v):
    k = round(28 + 222 * v)
    return f'#{k:02x}{k:02x}{k:02x}'


def at(x, y):
    return X0 + U * x, Y0 + U * (H - y)


def near(island, x, y):
    a, b, r = min(island, key=lambda d: hypot(x - d[0], y - d[1]) - d[2])
    L = hypot(x - a, y - b)
    return a + r * (x - a) / L, b + r * (y - b) / L


def land(s, island, colour, edge=INK):
    for a, b, r in island:
        s.add(f'<circle cx="{at(a, b)[0]:.1f}" cy="{at(a, b)[1]:.1f}" r="{r * U:.1f}" fill="{colour}" stroke="{edge}" stroke-width="3"/>')
    for a, b, r in island:
        s.add(f'<circle cx="{at(a, b)[0]:.1f}" cy="{at(a, b)[1]:.1f}" r="{r * U - 1:.1f}" fill="{colour}"/>')


def ring(centre, inside):
    """The outline round a centre: on each ray the last place that is inside, or the frame of the map."""
    cx, cy = centre
    from math import atan2
    turns = sorted([2 * pi * k / 240 for k in range(240)] + [atan2(y - cy, x - cx) % (2 * pi) for x in (0, W) for y in (0, H)])
    out = []
    for t in turns:
        c, d = cos(t), sin(t)
        far = min([(W - cx) / c if c > 1e-9 else 1e9, -cx / c if c < -1e-9 else 1e9, (H - cy) / d if d > 1e-9 else 1e9, -cy / d if d < -1e-9 else 1e9])
        lo, hi = 0, far
        if inside(cx + far * c, cy + far * d):
            lo = far
        else:
            for _ in range(24):
                m = (lo + hi) / 2
                lo, hi = (m, hi) if inside(cx + m * c, cy + m * d) else (lo, m)
        out.append((cx + lo * c, cy + lo * d))
    return out


DARK = {k: ring(A[0][:2], lambda x, y, k=k: shade(x, y) < k / 32) for k in range(1, 16)}
PALEST = {k: ring(B[0][:2], lambda x, y, k=k: shade(x, y) >= k / 32) for k in range(17, 32)}


def paint(s, step=1):
    """All greys: the dark half in rings round the black island, the pale half in rings round the white one."""
    x, y = at(0, H)
    s.rect(x, y, W * U, H * U, grey(.5))
    for k in sorted(DARK, reverse=True):
        s.poly([at(*p) for p in DARK[k]], fill=grey((k - .5) / 32))
    for k in sorted(PALEST):
        s.poly([at(*p) for p in PALEST[k]], fill=grey((k + .5) / 32))


def frame(s):
    x, y = at(0, H)
    s.rect(x, y, W * U, H * U, 'none', INK, 1.5)


def names(s, t):
    s.text(*at(5, 5.2), t['black'], '#fff', bold=True)
    s.text(*at(22, 5.2), t['white'], INK, bold=True)


def walk(s, y=6):
    s.arrow(*at(4, y), *at(23.4, y), ORANGE, 3)


def graph(s, t, top, f, leaps):
    """The shade along the line y = 6 of the map, under the map."""
    y0, high = top + 110, 100
    s.line(at(1, 0)[0], y0, at(27, 0)[0], y0, GREY, 1.5)
    s.line(at(1, 0)[0], y0, at(1, 0)[0], top - 4, GREY, 1.5)
    for v, name in ((0, '0'), (.5, '1/2'), (1, '1')):
        s.line(at(1, 0)[0], y0 - high * v, at(27, 0)[0], y0 - high * v, PALE, 1)
        s.text(at(1, 0)[0] - 6, y0 - high * v + 5, name, at='end', size=14)
    for a, b in f:
        s.curve([(at(x, 0)[0], y0 - high * v) for x, v in zip(a, b, strict=False)], ORANGE, 3.5)
    for x, v, w in leaps:
        s.line(at(x, 0)[0], y0 - high * v, at(x, 0)[0], y0 - high * w, ORANGE, 2, '3 5')
    return y0, high


def grey_sea(t, num):
    s = Sheet(700, 450)
    s.rect(*at(0, H), W * U, H * U, grey(.5))
    land(s, A, grey(0))
    land(s, B, PAPER)
    names(s, t)
    walk(s)
    s.text(*at(13, 6.5), t['way'], '#fff', size=16, bold=True)
    frame(s)
    a, b = 7, 19
    y0, high = graph(s, t, 322, [((3, a), (0, 0)), ((a, b), (.5, .5)), ((b, 25), (1, 1))], [(a, 0, .5), (b, .5, 1)])
    s.text(at(a, 0)[0] + 10, y0 - 20, t['edge'], at='start', bold=True)
    s.text(at(b, 0)[0] - 10, y0 - 72, t['edge'], at='end', bold=True)
    s.text(at(1.4, 0)[0], y0 - high + 18, t['shade'], at='start', size=15)
    return s


def trail(t, num):
    s = Sheet(700, 450)
    s.rect(*at(0, H), W * U, H * U, WET)
    land(s, A, grey(0))
    land(s, B, PAPER)
    names(s, t)
    for k in range(9):
        x = 7.6 + 1.33 * k
        px, py = at(x, 6 + (.38 if k % 2 else -.38))
        s.add(f'<g transform="rotate(90 {px:.1f} {py:.1f})">', kit.paw(px, py, 1.25, grey(cat(x, 6))), '</g>')
    s.add(kit.cat(at(18.2, 0)[0] + 10, at(0, 8.1)[1], 1.05))
    frame(s)
    y0, high = graph(s, t, 322, [((3, 7, 19), (0, 0, .75)), ((19, 25), (1, 1))], [(19, .75, 1)])
    s.text(at(19, 0)[0] - 12, y0 - 90, t['gap'], at='end', bold=True)
    s.text(at(14.6, 0)[0], y0 - 18, t['fair'], at='start', size=15)
    s.text(at(1.4, 0)[0], y0 - high + 18, t['shade'], at='start', size=15)
    s.line(at(7, 0)[0], y0 - 5, at(7, 0)[0], y0 + 5, INK, 1.5)
    s.line(at(19, 0)[0], y0 - 5, at(19, 0)[0], y0 + 5, INK, 1.5)
    s.text(at(7, 0)[0], y0 + 18, f'0 {t["cm"]}', size=14)
    s.text(at(19, 0)[0], y0 + 18, f'{round(.75 * CAT)} {t["cm"]}', size=14)
    return s


def boats(t, num):
    s = Sheet(700, 312)
    s.rect(*at(0, H), W * U, H * U, WET)
    land(s, A, grey(0))
    land(s, B, PAPER)
    names(s, t)
    spot = {(0, 0): (12, 8, .5), (0, 1): (4, -10, .22), (1, 0): (0, -8, .5), (1, 1): (0, -8, .42), (2, 0): (8, 20, .55), (2, 1): (6, -10, .5)}
    for i, (p, row) in enumerate(zip(BOATS[:3], ROWS, strict=False)):
        for j, (island, colour, d) in enumerate(((A, INK, row[0]), (B, ORANGE, row[1]))):
            q = near(island, *p)
            s.line(*at(*p), *at(*q), colour, 2.2, '7 5' if j else '')
            s.dot(*at(*q), colour, 4)
            dx, dy, k = spot[i, j]
            m = at(p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k)
            s.text(m[0] + dx, m[1] + dy, num(d), at='start' if (i, j) == (0, 0) else 'middle', size=15, bold=True)
    # boat 4 is on the same line as boat 2, so its distances stand below the line
    for x in (7, 17, 19):
        s.line(*at(x, 5.8), *at(x, 3.9), GREY, 1.2)
    for x, colour, dash, d in ((7, INK, '', ROWS[3][0]), (19, ORANGE, '7 5', ROWS[3][1])):
        s.line(*at(x, 4.1), *at(17, 4.1), colour, 2.2, dash)
        s.text(at((x + 17) / 2, 0)[0], at(0, 3.2)[1], num(d), size=15, bold=True)
    for i, p in enumerate(BOATS):
        s.dot(*at(*p), BLUE, 12, str(i + 1))
    frame(s)
    return s


def finished(t, num):
    s = Sheet(700, 450)
    paint(s)
    land(s, A, grey(0), grey(0))
    land(s, B, PAPER, PAPER)
    names(s, t)
    walk(s)
    frame(s)
    xs = [3 + 22 * k / 220 for k in range(221)]
    y0, high = graph(s, t, 322, [(xs, [shade(x, 6) for x in xs])], [])
    s.text(at(1.4, 0)[0], y0 - high + 18, t['shade'], at='start', size=15)
    return s


def shoreless(t, num):
    s = Sheet(700, 300)
    s.rect(14, 14, 320, 230, WET)
    s.add(f'<circle cx="112" cy="125" r="72" fill="{grey(0)}"/><circle cx="112" cy="125" r="74" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="5 6"/>')
    s.add(f'<circle cx="248" cy="125" r="64" fill="{PAPER}" stroke="{INK}" stroke-width="3"/>')
    s.text(104, 131, t['black'], '#fff', bold=True)
    s.text(256, 131, t['white'], bold=True)
    s.dot(185, 125, ORANGE, 7)
    s.line(185, 135, 185, 212, ORANGE, 2)
    s.text(185, 232, t['here'], bold=True)
    s.text(112, 34, t['lost'], size=15)
    s.text(174, 280, '0/0', size=22, bold=True)
    x0, y0, u, v = 372, 220, 30, 130
    s.rect(360, 14, 326, 230, WET)
    pts = [(x0 + u * (.72 + k * .049), y0 - v / (.72 + k * .049)) for k in range(200)]
    s.path('M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + ' L686 14 L394 14 Z', PAPER)
    s.curve([p for p in pts if p[0] <= 686], INK, 3)
    s.line(360, y0 + 3, 686, y0 + 3, grey(0), 7)
    s.text(676, 60, t['coast'], at='end', size=15, bold=True)
    s.text(676, y0 + 20, t['road'], at='end', size=14)
    s.arrow(600, 135, 600, 196, ORANGE, 2)
    s.text(600, 126, t['never'], size=15, bold=True)
    s.text(523, 280, '1/x > 0', size=22, bold=True)
    return s


def outlines(t, num):
    s = Sheet(700, 348)
    paint(s)
    land(s, A, grey(0))
    land(s, B, PAPER)
    for r in LEVELS:
        if r < .5:
            pts = open_part(DARK[8], 0)
        elif r > .5:
            pts = open_part(PALEST[24], W)
        else:
            pts = [at(cut(y / 4), y / 4) for y in range(4 * H + 1)]
        for colour, width in ((PAPER, 6), (ORANGE, 3)):
            s.add(f'<{"polyline"} points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{colour}" stroke-width="{width}"'
                  + (' stroke-dasharray="9 6"' if colour == ORANGE else '') + '/>')
    for name, x, y in (('1/4', 7.6, 1.6), ('1/2', 12.9, 1.6), ('3/4', 18.6, 10.5)):
        px, py = at(x, y)
        s.rect(px - 20, py - 16, 40, 23, '#fff', r=5)
        s.text(px, py + 1, name, bold=True)
    names(s, t)
    for i, p in enumerate(BOATS):
        s.dot(*at(*p), BLUE, 12, str(i + 1))
    frame(s)
    s.line(20, 322, 62, 322, INK, 3)
    s.text(70, 327, t['key1'], at='start', size=15)
    s.line(352, 322, 394, 322, ORANGE, 3, '9 6')
    s.text(402, 327, t['key2'], at='start', size=15)
    return s


def open_part(ring_, side):
    """The part of the outline that is not the frame of the map, from top to bottom."""
    pts = [p for p in ring_ if abs(p[0] - side) > .01 and .01 < p[1] < H - .01]
    pts.sort(key=lambda p: p[1])
    lo, hi = pts[0], pts[-1]
    a, b = pts[1], pts[-2]
    first = (lo[0] - (a[0] - lo[0]) / (a[1] - lo[1]) * lo[1], 0)
    last = (hi[0] + (hi[0] - b[0]) / (hi[1] - b[1]) * (H - hi[1]), H)
    return [at(*p) for p in [first, *pts, last]]


def cut(y):
    lo, hi = 7, 19
    for _ in range(30):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if shade(m, y) < .5 else (lo, m)
    return lo


def road(t, num):
    s = Sheet(700, 208)
    s.road(t['road_'])
    return s


def draw(lang, t, num):
    assert to(A, 5, 6) == 0
    for n, picture in enumerate((grey_sea, trail, boats, finished, shoreless, outlines, road), 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
