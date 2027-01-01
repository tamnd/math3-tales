"""The six pictures of the workshop of N2 Chapter 2: the rice, the two lakes, the four ways, the meadow without the fog and the path, from sums.py."""
from math import hypot, sqrt

from sheet import BLUE, GREY, INK, ORANGE, Plane, Sheet, both
from sums import SHEET, alice, along, barn, foil, heaps, thrown, well

GRASS, WOOD, THORN, WATER = '#dcebd0', '#8a6237', '#c9b3d6', '#cfe0f3'
TEXT = {
    'en': dict(rice=["Alice's seven", "Oliver's nine", '4 cm: 25 grains'], level='water at', lakes=['two lakes', 'one place in common', 'one lake'], ways=['x = y', 'x = y²', 'x = y³', 'x = y⁴'], north='y', east='x', height='height', demand='demand', ditch='ditch', grounds=['behind the barn', 'at the well'], straight='the way x = y',
               house='house', wall='old wall', goat='goat', post='middle post', brook='brook', barsev='Perhaps',
               titles=['A square sheet with seven grains of rice, with nine, and with twenty-five in rows', 'Sixty grains in nine small squares, and a table of their numbers, the largest number is eleven', 'Two hollows with a pass, in a cut and from above, with the water at one half, at 1 and at five quarters',
                       'Four ways to a post and the heights on the straight way for both grounds, with the strip of the demand', 'The round meadow from above with fence, thistles, brook, goat, sheep, house, old wall and ditch', 'A path in zigzags that disappears behind a rock and comes out again, with a mule at its foot']),
    'vi': dict(rice=['bảy hạt của Alice', 'chín hạt của Oliver', '4 cm: 25 hạt'], level='mực nước', lakes=['hai hồ', 'chung nhau một chỗ', 'một hồ'], ways=['x = y', 'x = y²', 'x = y³', 'x = y⁴'], north='y', east='x', height='độ cao', demand='mức bác đưa ra', ditch='rãnh', grounds=['sau kho cỏ', 'bên giếng'], straight='lối x = y',
               house='nhà', wall='bờ đất', goat='con dê', post='cọc giữa', brook='con suối', barsev='Perhaps',
               titles=['Tờ giấy vuông với bảy hạt gạo, với chín hạt, và với hai mươi lăm hạt xếp hàng', 'Sáu mươi hạt gạo trong chín ô vuông nhỏ và bảng số hạt mỗi ô, số lớn nhất là mười một', 'Hai chỗ trũng và một cái đèo, cắt ngang và nhìn từ trên xuống, với mực nước một phần hai, 1 và năm phần tư',
                       'Bốn lối đến một cây cọc và độ cao trên lối thẳng ở cả hai mảnh đất, cùng dải của mức bác đưa ra', 'Đồng cỏ tròn nhìn từ trên xuống, có hàng rào, cây kế, con suối, con dê, đàn cừu, ngôi nhà, bờ đất cũ và cái rãnh', 'Con đường chữ chi khuất sau một tảng đá rồi hiện ra, dưới chân núi có một con la']),
}


def sheep(s, x, y, k=1.0, dark='#4b423b'):
    """A small sheep that looks to the right; (x, y) is her middle."""
    legs = ''.join(f'<path d="M{a} 5V13" stroke="{dark}" stroke-width="2.6" stroke-linecap="round"/>' for a in (-6, -2, 4, 8))
    wool = ''.join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="#fffdf6" stroke="#8f8672" stroke-width="1.1"/>' for a, b, r in ((-8, 0, 6), (-3, -5, 6), (4, -5, 6), (8, 1, 6), (0, 3, 7)))
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({k})">{legs}{wool}<ellipse cx="1" cy="-1" rx="9" ry="5" fill="#fffdf6"/><ellipse cx="15" cy="-5" rx="5" ry="6.5" fill="{dark}"/><circle cx="16.5" cy="-7" r="1.1" fill="#fff"/></g>')


def goat(s, x, y, k=1.0, look=1):
    """The goat lies or stands; (x, y) is between her feet."""
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({k * look} {k})"><path d="M-7 -2V7M-3 -2V7M4 -2V7M8 -2V7" stroke="#5a5147" stroke-width="2.6" stroke-linecap="round"/>'
          '<path d="M-10 0C-12 -12 -4 -17 4 -16L9 -25C12 -28 18 -25 20 -20L13 -16C12 -8 11 -3 9 0Z" fill="#cfc4ae" stroke="#5a5147" stroke-width="1.3"/>'
          '<path d="M10 -26C8 -32 4 -34 1 -33M13 -27C12 -33 9 -36 6 -37" fill="none" stroke="#5a5147" stroke-width="1.8" stroke-linecap="round"/>'
          '<path d="M17 -18l-1 6" stroke="#5a5147" stroke-width="1.6"/><circle cx="14" cy="-22" r="1.2" fill="#3b3a36"/><path d="M7 -11l6 1-1 6h-6z" fill="#d6a531" stroke="#5a5147" stroke-width=".8"/></g>')


def thistle(s, cx, cy, r, step=13):
    """A disc of thistles."""
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="{THORN}"/>')
    n = int(r // step) + 1
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            x, y = step * (i + .5 * (j % 2)), step * j
            if hypot(x, y) < r - 5:
                s.path(f'M{cx + x - 3:.1f} {cy + y - 3:.1f}l6 6M{cx + x + 3:.1f} {cy + y - 3:.1f}l-6 6M{cx + x:.1f} {cy + y - 4:.1f}v8', stroke='#7a4f93', width=1.1)


def grass(s, cx, cy, r, edge=3.0):
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{GRASS}"/>')
    s.ring(cx, cy, r, colour=WOOD, width=edge, dash='')


def grain(s, x, y, k=0, size=1.0):
    """A grain of rice."""
    s.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{5.5 * size:.1f}" ry="{2.6 * size:.1f}" fill="#fffdf6" stroke="#5a5147" stroke-width="1.2" transform="rotate({37 * k % 180} {x:.1f} {y:.1f})"/>')


def page(s, x, y, side, folds=3):
    """The sheet of paper with its folds; (x, y) is the lower left corner."""
    s.rect(x, y - side, side, side, '#f2ead9', INK, 1.5, r=0)
    for k in range(1, folds):
        s.line(x + side * k / folds, y - side, x + side * k / folds, y, GREY, 1.3, '5 5')
        s.line(x, y - side * k / folds, x + side, y - side * k / folds, GREY, 1.3, '5 5')


def rows(apart):
    n = SHEET // apart + 1
    return [(apart * i, apart * j) for i in range(n) for j in range(n)]


def rice(t, num):
    s, side = Sheet(700, 265), 190
    for j, grains in enumerate((alice(), rows(8), rows(4))):
        x0 = 25 + 230 * j
        page(s, x0, 210, side, 3 if j < 2 else 1)
        for k, (x, y) in enumerate(grains):
            grain(s, x0 + side * x / SHEET, 210 - side * y / SHEET, k, 1.25)
        s.text(x0 + side / 2, 245, t['rice'][j], bold=True)
    return s


def busy(t, num):
    s, side = Sheet(700, 330), 300
    x0, y0, counts = 40, 315, heaps(thrown())
    left, low, cell = 420, 285, 80
    page(s, x0, y0, side)
    most = max(map(max, counts))
    for j, row in enumerate(counts):
        for i, n in enumerate(row):
            if n == most:
                s.rect(x0 + 100 * i, y0 - 100 * (j + 1), 100, 100, '#fbe9d3', ORANGE, 3, r=0)
                s.rect(left + cell * i, low - cell * (j + 1), cell, cell, '#fbe9d3', ORANGE, 3, r=0)
    s.rect(left, low - 3 * cell, 3 * cell, 3 * cell, 'none', INK, 1.5, r=0)
    for k in (1, 2):
        s.line(left + cell * k, low - 3 * cell, left + cell * k, low, GREY, 1.3, '5 5')
        s.line(left, low - cell * k, left + 3 * cell, low - cell * k, GREY, 1.3, '5 5')
    for j, row in enumerate(counts):
        for i, n in enumerate(row):
            s.text(left + cell * (i + .5), low - cell * (j + .5) + 10, n, ORANGE if n == most else INK, bold=True, size=28)
    for k, (x, y) in enumerate(thrown()):
        grain(s, x0 + side * x / SHEET, y0 - side * y / SHEET, k, 1.1)
    return s


def shore(c, side):
    """The shore of the lake with the height c, as a closed line: the whole lake, or the left or the right one."""
    a, b = 1 - sqrt(c) if c < 1 else 0, 1 + sqrt(c)
    lo, hi = (sqrt(a), sqrt(b)) if c <= 1 else (-sqrt(b), sqrt(b))
    xs = [lo + (hi - lo) * k / 200 for k in range(201)]
    up = [(x, sqrt(max(0, c - foil(x, 0)))) for x in xs]
    return [(side * x, y) for x, y in up] + [(side * x, -y) for x, y in reversed(up)]


def lakes(t, num):
    s = Sheet(700, 330)
    for j, c in enumerate((.5, 1, 1.25)):
        cx = 120 + 230 * j
        p = Plane(cx, 135, 62, 52)
        for side in ((1, -1) if c <= 1 else (1,)):
            edge = [(x, foil(x, 0)) for x in (k / 100 for k in range(-160, 161)) if foil(x, 0) <= c and (c > 1 or x * side >= 0)]
            s.poly([p(*q) for q in edge], WATER)
        ends = [q[0] for q in shore(c, 1)]
        for lo, hi in ([(min(ends), max(ends))] if c > 1 else [(min(ends), max(ends)), (-max(ends), -min(ends))]):
            s.line(*p(lo, c), *p(hi, c), BLUE, 2.5)
        s.curve([p(k / 100, foil(k / 100, 0)) for k in range(-165, 166)], WOOD, 3.5)
        s.text(cx, 20, f'{t["level"]} {("1/2", "1", "5/4")[j]}', BLUE, bold=True)
        q = Plane(cx, 232, 62)
        s.rect(cx - 104, 232 - 76, 208, 152, '#eee7db', WOOD, 1.5, r=10)
        for side in ((1, -1) if c <= 1 else (1,)):
            s.poly([q(x, y) for x, y in shore(c, side)], WATER, BLUE, 2.5)
        s.line(*q(0, -1.2), *q(0, 1.2), GREY, 1.5, '5 5')
        if c == 1:
            s.dot(*q(0, 0), ORANGE, 5)
        s.text(cx, 326, t['lakes'][j], bold=True, size=15)
    return s


def bends(t, num):
    s = Sheet(700, 330)
    p = Plane(60, 285, 240)
    s.rect(60, 45, 240, 240, GRASS, r=0)
    for k, colour in zip((1, 2, 3, 4), (INK, BLUE, ORANGE, '#7a4f93'), strict=True):
        s.curve([p((j / 80) ** k, j / 80) for j in range(81)], colour, 3)
    for k, colour, y in ((1, INK, .5), (2, BLUE, .64), (3, ORANGE, .78), (4, '#7a4f93', .92)):
        s.line(*p(y ** k, y), 312, p(0, y)[1], colour, 1)
        s.text(318, p(0, y)[1] + 5, t['ways'][k - 1], colour, bold=True, at='start')
    for z in (0, .5, 1):
        s.text(p(z, 0)[0], 304, num(z), size=14)
        if z:
            s.text(52, p(0, z)[1] + 5, num(z), size=14, at='end')
    s.rect(57, 278, 6, 14, WOOD, r=1)
    s.text(180, 324, t['east'], italic=True)
    s.text(28, 110, t['north'], italic=True)
    q = Plane(455, 225, 220, 320)
    s.rect(455, q(0, .1)[1], 220, 64, '#dbe7f5', r=0)
    for h in (-.1, 0, .1, .5):
        s.line(455, q(0, h)[1], 675, q(0, h)[1], GREY if h == 0 else '#c9d8ea' if h < .5 else '#e6e6e6', 1.3)
        s.text(447, q(0, h)[1] + 5, num(h), size=14, at='end')
    for rule, colour, name, dy in ((barn, ORANGE, t['grounds'][0], -12), (well, BLUE, t['grounds'][1], 20)):
        s.curve([q(j / 60, along(rule, 1, j / 60)) for j in range(1, 61)], colour, 3)
        s.dot(*q(.5, along(rule, 1, .5)), colour, 5)
        s.dot(*q(.05, along(rule, 1, .05)), colour, 5)
        s.line(470, 64 + dy, 490, 64 + dy, colour, 3)
        s.text(498, 69 + dy, name, colour, at='start', bold=True, size=15)
    for z in (0, .5, 1):
        s.text(q(z, 0)[0], 278, num(z), size=14)
    s.text(565, 312, t['straight'], bold=True, size=15)
    s.text(620, 278, t['north'], italic=True)
    s.text(565, 20, t['height'], size=15)
    s.text(668, 251, t['demand'], BLUE, at='end', size=15)
    return s


def clear(t, num):
    s, u = Sheet(700, 400), 1.72
    cx, cy = 270, 205
    s.rect(0, 0, 700, 400, '#eef4e6', r=0)
    s.add(f'<clipPath id="field"><circle cx="{cx}" cy="{cy}" r="{100 * u}"/></clipPath>')
    grass(s, cx, cy, 100 * u, 5)
    thistle(s, cx, cy, 20 * u)
    s.path(f'M{cx} 0C{cx - 14} 90 {cx + 14} 130 {cx - 8} 200C{cx - 14} 260 {cx + 14} 300 {cx} 400', stroke='#8fb4dc', width=4)
    s.rect(cx - 3, cy - 9, 6, 18, WOOD, r=1)
    herd = ((-62, 30), (-50, 0), (-70, -18), (-30, 62), (-22, 48), (-38, -50), (-20, -72), (-46, 40), (-80, 8), (50, 0), (30, 40), (38, 52), (62, 22), (66, -28), (34, -62), (20, -40), (48, -44))
    for x, y in herd:
        sheep(s, cx + x * u, cy - y * u, .7)
    x, y = cx + 60 * u, cy - 80 * u
    s.rect(x - 4, y - 12, 8, 26, WOOD, r=1)
    goat(s, x - 1, y - 20, .9)
    s.text(x + 30, y - 22, t['goat'], at='start', bold=True, size=15)
    s.line(cx + 6, cy + 2, cx - 120, 384, GREY, 1.1)
    s.text(cx - 124, 392, t['post'], at='end', size=15)
    s.text(cx + 12, 394, t['brook'], BLUE, at='start', size=15)
    # the house, the garden post behind it, the old wall to the east of the post and the ditch to the west
    s.poly([(520, 190), (600, 190), (600, 245), (520, 245)], '#c79f6c', INK, 1.5)
    s.poly([(510, 190), (560, 152), (610, 190)], '#9b4f3a', INK, 1.5)
    s.rect(551, 212, 18, 33, BLUE, r=1)
    s.rect(580, 205, 12, 13, '#fbf3cf', INK, 1, r=0)
    s.text(560, 266, t['house'], bold=True, size=15)
    px, py = 560, 118
    for way, colour in ((1, '#cf9a52'), (-1, '#8aa08f')):
        for side in (1, -1):
            pts = [(px + way * 72 * (k / 20) ** 2, py - side * 58 * k / 20) for k in range(21)]
            for a, b, k in zip(pts, pts[1:], range(20), strict=False):
                s.line(*a, *b, colour, .8 + .45 * k)
    s.rect(px - 3, py - 8, 6, 16, WOOD, r=1)
    s.text(px + 22, py + 5, t['wall'], WOOD, bold=True, size=15, at='start')
    s.text(px - 22, py + 5, t['ditch'], '#4f6b57', bold=True, size=15, at='end')
    return s


def mule(s, x, y, k=1.0):
    """A mule with two long poles on the saddle; (x, y) is between her feet."""
    s.add(f'<g transform="translate({x} {y}) scale({k})"><path d="M-22 -22V0M-15 -20V0M12 -20V0M19 -22V0" stroke="#4b423b" stroke-width="4.5" stroke-linecap="round"/>'
          '<path d="M-27 -32C-27 -42 -10 -41 8 -41L24 -62L29 -74L32 -63L35 -74L36 -61L48 -51L44 -45L32 -47L25 -29C20 -18 -24 -18 -27 -32Z" fill="#8c7864" stroke="#4b423b" stroke-width="1.5" stroke-linejoin="round"/>'
          '<path d="M-27 -34C-33 -28 -32 -20 -33 -13" fill="none" stroke="#4b423b" stroke-width="2.5" stroke-linecap="round"/><circle cx="36" cy="-55" r="1.6" fill="#1f1b18"/>'
          f'<path d="M-12 -43H9V-30H-12Z" fill="{ORANGE}"/><path d="M-58 -44L52 -40M-58 -49L52 -45" stroke="{WOOD}" stroke-width="3.5" stroke-linecap="round"/></g>')


def path(t, num):
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#eaf1f8', r=0)
    s.poly([(0, 360), (0, 230), (110, 170), (230, 90), (330, 40), (420, 62), (520, 28), (640, 110), (700, 140), (700, 360)], '#cfd9c6')
    way = 'M240 345C330 330 470 322 520 300C556 284 530 268 490 264C400 256 300 262 262 242C236 226 262 212 300 208C380 200 470 210 500 188C522 170 490 160 450 156C400 150 350 152 340 134C334 118 360 108 396 102C440 94 470 84 492 62'
    s.path(way, stroke=WOOD, width=11)
    s.path(way, stroke='#f4e6c8', width=7)
    s.poly([(412, 232), (418, 196), (442, 176), (470, 184), (486, 206), (482, 232)], '#a9a59a', INK, 1.5)
    s.line(440, 178, 448, 204, INK, 1)
    s.line(448, 204, 438, 230, INK, 1)
    s.poly([(0, 288), (70, 292), (170, 302), (225, 322), (262, 360), (0, 360)], '#a9c191')
    mule(s, 110, 318, 1)
    s.text(110, 346, t['barsev'], bold=True, size=15)
    return s


def draw(lang, t, num):
    pictures = (rice, busy, lakes, bends, clear, path)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
