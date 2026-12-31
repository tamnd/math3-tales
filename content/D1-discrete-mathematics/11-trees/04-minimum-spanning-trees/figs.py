"""The seven pictures of D1 11.4, drawn from the prices and the steps in sums.py."""
from math import cos, pi, sin

from sheet import GREY, INK, ORANGE, SAND, Sheet, both
from sums import GROWN, ISLES, NET, PRICE, STEPS

GOLD, WOOD, SEA = '#f6c945', '#cfc4ae', '#2a6fbb'
AT = dict(A=(60, 50), B=(230, 40), C=(420, 40), D=(90, 190), E=(270, 180), F=(410, 170), G=(580, 110))
TEXT = {
    'en': dict(
        three='3 coins', two='2 coins', price='price {}', border='border', first='the net for 36', ring='E to F as well: 45', then='without C to E: 33', walk='by the cables: 1800 m', direct='by the bridge: 1100 m',
        road=[('A greedy rule', 'fails with the bun'), ('Price list', 'the smallest sum'), ('Kruskal', 'cheapest without a ring'), ('The border', 'exchange proves it'),
              ('Prim', 'one net that grows'), ('No short ways', 'only a small sum')],
        titles=['Six as 4 + 1 + 1 with three coins, and as 3 + 3 with two coins',
                'The map with the prices 2 to 12 on the eleven bridges',
                'Six small maps with the purchases for 2, 3, 5, 6, 8 and 9 crowns',
                'Three maps with a border round C, F and G. First the net with C to E, then the ring E, F, C after E to F is hung, then the net without C to E',
                'Six small maps: the net grows from A with the prices 8, 3, 2, 9, 5, 6',
                'From C to B: by the bridge 1100 metres, by the cables over F and E 1800 metres',
                'Six steps: greedy rule, price list, Kruskal, border, Prim, no short ways']),
    'vi': dict(
        three='3 chiếc xu', two='2 chiếc xu', price='giá {}', border='đường biên', first='tấm lưới giá 36', ring='thêm E đến F: 45', then='gỡ C đến E: 33', walk='theo cáp: 1800 m', direct='đi thẳng qua cầu: 1100 m',
        road=[('Quy tắc tham lam', 'hỏng với chiếc bánh'), ('Bảng giá', 'tổng nhỏ nhất'), ('Kruskal', 'rẻ nhất, tránh vòng'), ('Đường biên', 'đổi sợi để chứng minh'),
              ('Prim', 'một tấm lưới lớn dần'), ('Không phải lối ngắn', 'chỉ có tổng là nhỏ')],
        titles=['Sáu bằng 4 + 1 + 1 với ba chiếc xu, và bằng 3 + 3 với hai chiếc xu',
                'Bản đồ có ghi giá từ 2 đến 12 trên mười một chiếc cầu',
                'Sáu bản đồ nhỏ với các lần mua giá 2, 3, 5, 6, 8 và 9',
                'Ba bản đồ có đường biên quanh C, F và G. Đầu tiên là tấm lưới có sợi C đến E, rồi vòng E, F, C khi treo thêm sợi E đến F, rồi tấm lưới không còn sợi C đến E',
                'Sáu bản đồ nhỏ: tấm lưới lớn dần từ A với các giá 8, 3, 2, 9, 5, 6',
                'Từ C đến B: đi thẳng qua cầu 1100 mét, theo cáp qua F và E 1800 mét',
                'Sáu bước: quy tắc tham lam, bảng giá, Kruskal, đường biên, Prim, không phải lối ngắn']),
}


def isle(s, x, y, word='', fill=GOLD, r=16):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>')
    if word:
        s.text(x, y + 5.5, word, bold=True)


def net(s, cables, x=0, y=0, k=1.0, r=16, hot=(), dashed=(), tall=1.0, wood=tuple(PRICE), wide=9, thick=3, plain=()):
    """The islands, the bridges as broad pale strips, and the cables. hot is orange, dashed is a cable that is not used, plain islands are white."""
    p = {v: (x + k * a, y + k * tall * b) for v, (a, b) in AT.items()}
    for a, b in wood:
        s.line(*p[a], *p[b], WOOD, wide)
    for a, b in cables:
        s.line(*p[a], *p[b], ORANGE if a + b in hot else INK, thick * 2 if a + b in hot else thick)
    for a, b in dashed:
        s.line(*p[a], *p[b], GREY, thick, '6 6')
    for v in p:
        isle(s, *p[v], v, '#fff' if v in plain else GOLD, r)
    return p


def tag(s, x, y, words, r=12):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="1"/>')
    s.text(x, y + 5, words, size=15 if r > 11 else 14, bold=True)


def coins(t, num):
    s = Sheet(700, 210)
    for y, row, words in ((58, (4, 1, 1), t['three']), (152, (3, 3), t['two'])):
        x = 60
        for c in row:
            w = 62 * c
            s.rect(x, y - 24, w - 6, 48, '#f3dcc0', INK, 1.5, r=20)
            s.text(x + w / 2 - 3, y + 7, c, size=20, bold=True)
            x += w
        s.text(470, y + 6, words, at='start', bold=True)
    for i in range(7):
        s.line(57 + 62 * i, 104, 57 + 62 * i, 110, GREY, 1.5)
    s.line(57, 107, 57 + 372, 107, GREY, 1.5)
    s.text(470, 112, '6', at='start')
    return s


def prices(t, num):
    s = Sheet(700, 240)
    p = net(s, [], x=20)
    for (a, b), w in PRICE.items():
        tag(s, (p[a][0] + p[b][0]) / 2, (p[a][1] + p[b][1]) / 2, w, 13)
    return s


def purchases(t, num):
    s = Sheet(700, 424)
    have, left, i = [], [], 0
    for cable, price, new, _ in STEPS:
        if not new:
            left.append(cable)
            continue
        if i == 6:
            break
        have.append(cable)
        x, y = 8 + 232 * (i % 3), 8 + 206 * (i // 3)
        s.rect(x, y, 220, 196, SAND, r=9)
        net(s, have, x + 6, y + 8, .325, 12, [cable], left, 2.1, wood=[])
        s.text(x + 110, y + 184, t['price'].format(price))
        i += 1
    return s


def border(s, p, k, words, at):
    """A dashed line round C, F and G."""
    x, y = p['C'][0], p['F'][1]
    s.path(f'M{x - 62 * k} {p["C"][1] - 42 * k}C{x - 95 * k} {y - 60 * k} {x - 92 * k} {y + 10 * k} {x - 70 * k} {y + 52 * k}', stroke=SEA, width=3, extra='stroke-dasharray="8 6"')
    s.text(*at, words, at='middle', size=15)


def crossing(t, num):
    s = Sheet(700, 270)
    first = [c for c in NET if c != 'EF'] + ['CE']
    for x, cables, hot, words in ((8, first, [], t['first']), (240, [*NET, 'CE'], ['EF', 'CE', 'CF'], t['ring']), (472, [*NET], [], t['then'])):
        s.rect(x, 8, 220, 254, SAND, r=9)
        p = net(s, cables, x - 6, 60, .36, 12, hot, (), 2.2, wide=6)
        border(s, p, .42, t['border'], (p['F'][0] - 34, 246))
        for c, dx, dy in (('EF', 0, 16), ('BC', -8, 0), ('CE', -8, 2)):
            a, b = c
            tag(s, (p[a][0] + p[b][0]) / 2 + dx, (p[a][1] + p[b][1]) / 2 + dy, PRICE[c], 11)
        s.text(x + 110, 34, words, bold=True)
    return s


def hull(points, r=19):
    """The path round some places: the convex hull of circles round them."""
    cloud = sorted({(x + r * cos(pi * a / 12), y + r * sin(pi * a / 12)) for x, y in points for a in range(24)})

    def half(cloud):
        out = []
        for p in cloud:
            while len(out) > 1 and (out[-1][0] - out[-2][0]) * (p[1] - out[-2][1]) - (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0]) <= 0:
                out.pop()
            out.append(p)
        return out[:-1]
    return 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in half(cloud) + half(cloud[::-1])) + 'z'


def growing(t, num):
    s = Sheet(700, 424)
    have = []
    for i, (inside, _, cable) in enumerate(GROWN):
        have.append(cable)
        x, y = 8 + 232 * (i % 3), 8 + 206 * (i // 3)
        s.rect(x, y, 220, 196, SAND, r=9)
        after = set(inside) | set(cable)
        p = {v: (x + 6 + .325 * a, y + 8 + .325 * 2.1 * b) for v, (a, b) in AT.items()}
        # G hangs on F alone: two hulls, so that C stays outside.
        parts = [hull([p[v] for v in part]) for part in ([v for v in inside if v != 'G'], [v for v in inside if v in 'FG'] if 'G' in inside else []) if part]
        for d in parts:
            s.path(d, stroke=SEA, width=5, extra='stroke-dasharray="7 5"')
        for d in parts:
            s.path(d, fill='#dbe8f4')
        net(s, have, x + 6, y + 8, .325, 12, [cable], (), 2.1, wood=[], plain=[v for v in ISLES if v not in after])
        s.text(x + 110, y + 184, t['price'].format(PRICE[cable]))
    return s


def walk(t, num):
    s = Sheet(700, 240)
    p = net(s, NET, x=20, hot=['CF', 'EF', 'BE'])
    s.line(p['B'][0] + 18, p['B'][1], p['C'][0] - 18, p['C'][1], SEA, 4, '9 8')
    s.text((p['B'][0] + p['C'][0]) / 2, 24, t['direct'], bold=True)
    s.text((p['E'][0] + p['F'][0]) / 2, 222, t['walk'], bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip([coins, prices, purchases, crossing, growing, walk, road], t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
