"""The eight pictures of N2 2.3: the herd of the dream, the folded map with its rings, and the meadows that let a bell get away, from sums.py."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import COUNTS, NEST, PICKED, RINGS, SHEET, inside

GRASS, WOOD, PALE = '#dcebd0', '#8a6237', '#f6e3c8'
DEEPER = ['#fdf4e6', '#fae8cd', PALE, '#f2d3a6', '#edc283', '#e6b061']
TEXT = {
    'en': dict(sep=',', steps='200 steps', half='1/2 step', diag='0.71 step', dots='rings 1 to 100', east='east', rows=['first place', 'of the goat'], other=['second place', 'of the goat'], hay=['where', 'the hay is'], strip='first the east', then='then the north',
               sets=['with its fence', 'without its fence', 'no end to the east', 'a curved hedge', 'one post'], verdict=['compact', 'not compact'], limit='limit', all='all the discs', few='only four of them', bare='not covered',
               road=[('The dream', '2 sheep must be near'), ('Folding', 'a busy quarter remains'), ('One from each', 'the rings have a limit'), ('Is it in the set?', 'yes, if it is closed'), ('Compact', 'no bell gets away'), ('Heine and Borel', 'closed and bounded')],
               titles=['A meadow in a square of 200 steps, and nine small squares of half a step with four sheep in them', 'A hundred rings in the round meadow, and the same map with two folds and the number of rings in each quarter',
                       'Five squares in a row. In each a quarter is coloured, and the next square shows this quarter', 'Squares inside each other with six picked rings, and the third square enlarged',
                       'The hay at a place between two places of the goat, and a strip with a small square in it', 'Five sets. From three of them a bell gets away', 'Discs that grow towards the fence, and four discs that leave a ring of grass', 'Six steps from the dream to the compact set']),
    'vi': dict(sep=';', steps='200 bước', half='1/2 bước', diag='0,71 bước', dots='tiếng 1 đến tiếng 100', east='phía đông', rows=['nơi thứ nhất', 'của con dê'], other=['nơi thứ hai', 'của con dê'], hay=['chỗ đặt', 'cỏ khô'], strip='phía đông trước', then='phía bắc sau',
               sets=['kể cả rào', 'không kể rào', 'dài vô tận', 'bờ giậu cong', 'một cây cọc'], verdict=['compact', 'không compact'], limit='giới hạn', all='tất cả các hình', few='chỉ giữ bốn hình', bare='không được phủ',
               road=[('Giấc mơ', 'phải có 2 con gần nhau'), ('Gấp bản đồ', 'còn phần tư nhộn nhịp'), ('Mỗi hình một tiếng', 'dãy này có giới hạn'), ('Có thuộc tập hợp?', 'có, nếu tập hợp đóng'), ('Tập compact', 'chuông không thoát ra'), ('Heine-Borel', 'đóng và bị chặn')],
               titles=['Đồng cỏ trong hình vuông cạnh 200 bước, và chín ô nhỏ cạnh nửa bước, trong đó có bốn con cừu', 'Một trăm tiếng chuông trong đồng cỏ tròn, và bản đồ ấy với hai nếp gấp cùng số tiếng chuông trong mỗi phần tư',
                       'Năm hình vuông thành một hàng. Mỗi hình có một phần tư được tô màu, hình tiếp theo vẽ lớn phần tư ấy', 'Các hình vuông lồng nhau với sáu tiếng chuông được chọn, và hình thứ ba phóng to',
                       'Cỏ khô ở một chỗ nằm giữa hai nơi của con dê, và một dải đất với một hình vuông nhỏ bên trong', 'Năm tập hợp. Chuông thoát ra được từ ba tập', 'Những hình tròn lớn dần về phía hàng rào, và bốn hình tròn để sót một vành cỏ', 'Sáu bước từ giấc mơ đến tập compact']),
}


def sheep(s, x, y, k=1.0, dark='#4b423b'):
    """A small sheep that looks to the right; (x, y) is her middle."""
    legs = ''.join(f'<path d="M{a} 5V13" stroke="{dark}" stroke-width="2.6" stroke-linecap="round"/>' for a in (-6, -2, 4, 8))
    wool = ''.join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="#fffdf6" stroke="#8f8672" stroke-width="1.1"/>' for a, b, r in ((-8, 0, 6), (-3, -5, 6), (4, -5, 6), (8, 1, 6), (0, 3, 7)))
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({k})">{legs}{wool}<ellipse cx="1" cy="-1" rx="9" ry="5" fill="#fffdf6"/><ellipse cx="15" cy="-5" rx="5" ry="6.5" fill="{dark}"/><circle cx="16.5" cy="-7" r="1.1" fill="#fff"/></g>')


def meadow(s, x, y, r, dash=''):
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{GRASS}"/>')
    s.ring(x, y, r, colour=WOOD, width=3, dash=dash)


def post(s, x, y):
    s.rect(x - 3, y - 7, 6, 14, WOOD, r=1)


def small_squares(t, num):
    s = Sheet(700, 352)
    s.rect(40, 30, 260, 260, '#fff', INK, 2, r=0)
    meadow(s, 170, 160, 129)
    post(s, 170, 160)
    s.size(40, 312, 300, 312, t['steps'])
    s.rect(224, 84, 8, 8, '#fff', ORANGE, 2, r=0)
    for y, end in ((84, 24), (92, 300)):
        s.line(232, y, 400, end, ORANGE, 1.3, '4 4')
    s.rect(400, 24, 276, 276, GRASS, r=0)
    for j in range(4):
        s.line(400 + 92 * j, 24, 400 + 92 * j, 300, INK, 1.6)
        s.line(400, 24 + 92 * j, 676, 24 + 92 * j, INK, 1.6)
    for n, spot in enumerate(((16, 24), None, (68, 30), None, None, None, (26, 66), None, (72, 70))):
        if spot:
            sheep(s, 400 + 92 * (n % 3) + spot[0], 24 + 92 * (n // 3) + spot[1], .9)
    s.line(492, 208, 584, 116, ORANGE, 3)
    s.dot(492, 208, ORANGE, 5)
    s.dot(584, 116, ORANGE, 5)
    s.add(f'<text x="534" y="156" font-size="15" font-weight="700" text-anchor="middle" fill="{ORANGE}" transform="rotate(-45 534 156)">{t["diag"]}</text>')
    s.size(400, 322, 492, 322, t['half'])
    return s


def hundred(t, num):
    s, u = Sheet(700, 350), 300 / SHEET
    for n, x0 in enumerate((20, 380)):
        cx, cy = x0 + 150, 165
        s.rect(x0, 15, 300, 300, '#fffdf6', INK, 1.8, r=0)
        meadow(s, cx, cy, 100 * u)
        for x, y in RINGS[:100]:
            s.dot(cx + x * u, cy - y * u, INK, 2.6)
        if n == 0:
            s.text(cx, 338, t['dots'], size=15)
            post(s, cx, cy)
            continue
        s.line(x0, cy, x0 + 300, cy, ORANGE, 2.5, '9 6')
        s.line(cx, 15, cx, 315, ORANGE, 2.5, '9 6')
        for name, a, b in (('NW', x0 + 24, 42), ('NE', x0 + 276, 42), ('SW', x0 + 24, 302), ('SE', x0 + 276, 302)):
            s.text(a, b, COUNTS[name], ORANGE, size=20, bold=True)
    s.arrow(328, 165, 372, 165, INK, 2.5)
    return s


def zoom(t, num):
    s, w = Sheet(700, 190), 116
    for j in range(5):
        x0, y0, (a, b, side) = 14 + 139 * j, 20, NEST[j]
        u = w / float(side)
        s.rect(x0, y0, w, w, '#fffdf6', INK, 1.8, r=0)
        c, d, half = NEST[j + 1]
        s.rect(x0 + float(c - a) * u, y0 + w - float(d + half - b) * u, w / 2, w / 2, PALE, r=0)
        s.line(x0, y0 + w / 2, x0 + w, y0 + w / 2, ORANGE, 1.6, '6 5')
        s.line(x0 + w / 2, y0, x0 + w / 2, y0 + w, ORANGE, 1.6, '6 5')
        here = [p for p in RINGS if inside(p, NEST[j])][:70]
        for x, y in here:
            s.dot(x0 + (x - float(a)) * u, y0 + w - (y - float(b)) * u, INK, 2)
        s.rect(x0, y0, w, w, 'none', INK, 1.8, r=0)
        s.text(x0 + w / 2, y0 + w + 24, int(side), bold=True)
        if j < 4:
            s.arrow(x0 + w + 2, y0 + w / 2, x0 + w + 21, y0 + w / 2, INK, 2, head=8)
    return s


def nested(t, num):
    s = Sheet(700, 400)

    def panel(x0, y0, w, start, last, marks):
        a, b, side = NEST[start]
        u = w / float(side)
        for j in range(start, last + 1):
            c, d, e = NEST[j]
            s.rect(x0 + float(c - a) * u, y0 + w - float(d + e - b) * u, float(e) * u, float(e) * u, DEEPER[j - 1], ORANGE, 2, r=0)
        for k, place in marks.items():
            x, y = RINGS[k - 1]
            px, py = x0 + (x - float(a)) * u, y0 + w - (y - float(b)) * u
            s.dot(px, py, INK, 5)
            if place:
                s.text(px + place[0], py + place[1], k, size=15, bold=True)
    panel(14, 20, 340, 1, 5, dict(zip(PICKED, [(16, 5), (-14, 5), (-14, 4), None, None, None], strict=True)))
    panel(396, 50, 288, 3, 6, dict(zip(PICKED[2:], [(22, 6), (18, 14), (-20, 5), (24, 5)], strict=True)))
    a, b, side = NEST[3]
    u = 340 / 128
    x, y = 14 + float(a) * u, 360 - float(b + side) * u
    s.line(x + float(side) * u, y, 396, 50, GREY, 1.2, '4 4')
    s.line(x + float(side) * u, y + float(side) * u, 396, 338, GREY, 1.2, '4 4')
    s.text(184, 384, '128', bold=True)
    s.text(540, 362, '32', bold=True)
    return s


def coordinates(t, num):
    s = Sheet(700, 330)
    u, cx, cy = 2.3, 165, 155
    s.line(cx - 130, cy, cx + 130, cy, GREY, 1.3)
    s.line(cx, cy - 100, cx, cy + 100, GREY, 1.3)
    a, b, h = (cx + 40 * u, cy - 30 * u), (cx - 40 * u, cy + 30 * u), (cx + 40 * u, cy + 30 * u)
    s.line(*a, *h, BLUE, 2.2, '6 5')
    s.line(*b, *h, BLUE, 2.2, '6 5')
    s.text(a[0] + 12, cy + 6, '60', BLUE, at='start', bold=True)
    s.text(cx + 14, h[1] - 9, '80', BLUE, bold=True)
    for p, words, dy in ((a, [*t['rows'], f"({num(40)}{t['sep']} {num(30)})"], -56), (b, [*t['other'], f"({num(-40)}{t['sep']} {num(-30)})"], 24), (h, [*t['hay'], f"({num(40)}{t['sep']} {num(-30)})"], 24)):
        s.dot(*p, ORANGE if p == h else INK, 6)
        for i, word in enumerate(words):
            s.text(p[0], p[1] + dy + 18 * i, word, ORANGE if p == h else INK, size=15, bold=True)
    post(s, cx, cy)
    x0, y0, v = 410, 20, 1.02
    s.rect(x0, y0, 256, 256, '#fffdf6', INK, 1.6, r=0)
    s.rect(x0 + (128 + 34) * v, y0, 16 * v, 256, '#dbe7f5', BLUE, 1.6, r=0)
    s.rect(x0 + (128 + 34) * v, y0 + (128 - 62) * v, 16 * v, 16 * v, PALE, ORANGE, 2.2, r=0)
    for x, y in RINGS[:160]:
        good = 34 <= x <= 50
        s.dot(x0 + (128 + x) * v, y0 + (128 - y) * v, ORANGE if good and 46 <= y <= 62 else BLUE if good else '#b9b3a4', 2.6)
    s.text(x0 + 172 * v, 298, t['strip'], BLUE, size=15, bold=True)
    s.line(x0 + 162 * v, y0 + 64 * v, x0 + 124, y0 + 36, GREY, 1.2)
    s.text(x0 + 126, y0 + 26, t['then'], ORANGE, at='end', size=15, bold=True)
    return s


def five_sets(t, num):
    s = Sheet(700, 210)
    for j, name in enumerate(t['sets']):
        x0, cy = 8 + 138 * j, 78
        cx = x0 + 66
        if j < 2:
            meadow(s, cx, cy, 54, '' if j == 0 else '7 6')
            s.dot(cx, cy, WOOD, 3)
        if j == 1:
            for k in range(1, 12):
                x, y = 60 - 60 / k, 80 - 80 / 2 ** k
                s.dot(cx + x * .54, cy - y * .54, INK, 3)
            s.add(f'<circle cx="{cx + 32.4:.1f}" cy="{cy - 43.2:.1f}" r="5" fill="#fff" stroke="{ORANGE}" stroke-width="2.5"/>')
        if j == 2:
            s.arrow(x0 + 6, cy, x0 + 130, cy, WOOD, 4)
            for k in range(1, 5):
                s.dot(x0 + 6 + 24 * k, cy, INK, 5)
                s.text(x0 + 6 + 24 * k, cy - 14, k, size=14, bold=True)
        if j == 3:
            s.line(x0 + 8, 132, x0 + 130, 132, GREY, 1.2)
            s.line(x0 + 8, 132, x0 + 8, 16, GREY, 1.2)
            s.curve([(x0 + 8 + 3 * q, 132 - 300 / q) for q in [2.7 + i * .5 for i in range(76)]], WOOD, 3.5)
            for k in (1, 2, 3, 4):
                q = 9 * k
                s.dot(x0 + 8 + 3 * q, 132 - 300 / q, INK, 5)
                s.text(x0 + 8 + 3 * q + 4, 132 - 300 / q - 12, k, size=14, bold=True)
        if j == 4:
            s.rect(cx - 5, cy - 28, 10, 56, WOOD, r=2)
        s.text(cx, 164, name, size=15)
        good = j in (0, 4)
        s.text(cx, 190, t['verdict'][0 if good else 1], BLUE if good else ORANGE, size=15, bold=True)
    return s


def growing(t, num):
    s, R = Sheet(700, 330), 140
    for n, cx in enumerate((170, 520)):
        cy = 155
        s.add(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{"#f3c9a0" if n else GRASS}"/>')
        radii = [R * (1 - 1 / k) for k in range(2, 6 if n else 30)]
        for r in reversed(radii):
            s.add(f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="{GRASS}"/>')
        for r in radii:
            s.ring(cx, cy, r, colour=BLUE, width=1.6 if r < 120 else .8, dash='')
        s.ring(cx, cy, R, colour=WOOD, width=3, dash='8 6')
        post(s, cx, cy)
        s.text(cx + 8, cy - R / 2 + 18, 50, BLUE, at='start', size=14, bold=True)
        s.text(cx, 322, t['few'] if n else t['all'], bold=True)
    s.line(520 - 126 * cos(pi / 5), 155 - 126 * sin(pi / 5), 372, 46, GREY, 1.2)
    s.text(366, 38, t['bare'], ORANGE, size=15, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    pictures = (small_squares, hundred, zoom, nested, coordinates, five_sets, growing, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
