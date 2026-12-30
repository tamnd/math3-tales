"""The six pictures of A1 14.4, drawn from the numbers of the tale."""
from math import cos, radians, sin

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, Plane, Sheet, both
from sums import FIVE, LEAVES, PHOTOS, PIXELS, centred, layer, mean, svd

LEAF, PETAL = '#4f8a4c', '#7a5ea8'
TEXT = {
    'en': dict(
        machine=['turns', 'stretches', 'turns'], card=['recipes', 'strengths', 'places'], letter=['Wᵀ', 'Σ', 'U'], sub=['which mixtures', 'how much', 'who stands where'], table='the centred table Z', width='width', length='length', leaf='Leaf',
        size='size', shape='shape', x='sepal length', y='petal length', raw='raw table: the arrow', raw2='points to the cloud', own='centred table: the arrow', own2='lies along the cloud', middle='the average flower', origin='origin',
        whole='centred table', one='layer 1', two='layer 2', rest='layers 3 and 4', columns='columns: sepal length, sepal width, petal length, petal width', flower='flower',
        photos='the table', rows='100 rows', cols='4,096 columns', s='the matrix S', rs='4,096 rows', entries='409,600 entries', many='16,777,216 entries',
        road=[('Centre', 'average at the origin'), ('Turn', 'columns at right angles'), ('Measure', 'column lengths: strengths'), ('Divide', 'what is left: places'), ('Scores', 'place times strength'), ('Keep', 'the strong layers')],
        titles=['Three machines on wheels stand among irises. Their cards say recipes, strengths and places', 'The centred table of five leaves is the product of the places U, the strengths 6 and 2, and the recipes',
                'Five irises by sepal length and petal length. One arrow goes from the origin to the cloud, the other lies along the cloud',
                'The centred table of five irises is the sum of layer 1, layer 2 and a pale rest', 'A thin strip of 100 rows and a large square of 4,096 rows, both with 4,096 columns', 'Six steps: centre, turn, measure, divide, scores, keep']),
    'vi': dict(
        machine=['xoay', 'kéo giãn', 'xoay'], card=['công thức', 'độ mạnh', 'chỗ đứng'], letter=['Wᵀ', 'Σ', 'U'], sub=['pha thế nào', 'mạnh đến đâu', 'ai đứng ở đâu'], table='bảng đã định tâm Z', width='rộng', length='dài', leaf='Lá',
        size='cỡ', shape='dáng', x='chiều dài lá đài', y='chiều dài cánh hoa', raw='bảng chưa định tâm:', raw2='mũi tên chỉ tới đám mây', own='bảng đã định tâm:', own2='mũi tên nằm dọc đám mây', middle='bông hoa trung bình', origin='gốc',
        whole='bảng đã định tâm', one='lớp 1', two='lớp 2', rest='lớp 3 và lớp 4', columns='các cột: chiều dài lá đài, chiều rộng lá đài, chiều dài cánh, chiều rộng cánh', flower='bông',
        photos='bảng số', rows='100 hàng', cols='4096 cột', s='ma trận S', rs='4096 hàng', entries='409 600 ô', many='16 777 216 ô',
        road=[('Định tâm', 'trung bình về gốc'), ('Xoay', 'các cột vuông góc'), ('Đo', 'độ dài cột là độ mạnh'), ('Chia', 'còn lại là chỗ đứng'), ('Tọa độ mới', 'chỗ đứng nhân độ mạnh'), ('Giữ lại', 'những lớp mạnh')],
        titles=['Ba cỗ máy trên bánh xe đứng giữa những bông diên vĩ. Ba tấm thẻ ghi công thức, độ mạnh và chỗ đứng', 'Bảng đã định tâm của năm chiếc lá là tích của bảng chỗ đứng U, hai độ mạnh 6 và 2, và bảng công thức',
                'Năm bông diên vĩ theo chiều dài lá đài và chiều dài cánh. Một mũi tên đi từ gốc tới đám mây, mũi tên kia nằm dọc theo đám mây',
                'Bảng đã định tâm của năm bông diên vĩ là tổng của lớp 1, lớp 2 và một phần dư rất nhạt', 'Một dải mỏng có 100 hàng và một hình vuông lớn có 4096 hàng, cả hai đều có 4096 cột', 'Sáu bước: định tâm, xoay, đo, chia, tọa độ mới, giữ lại']),
}


def iris(s, x, y, h):
    """An iris that stands at (x, y) and is h high."""
    s.line(x, y, x, y - h * .62, LEAF, max(1.5, h * .03))
    s.path(f'M0 0C{h*.03:.1f} {-h*.2:.1f} {h*.1:.1f} {-h*.35:.1f} {h*.16:.1f} {-h*.42:.1f}C{h*.12:.1f} {-h*.2:.1f} {h*.06:.1f} {-h*.05:.1f} 0 0z', LEAF, opacity=.7, extra=f'transform="translate({x:.1f} {y:.1f})"')
    for side in (-1, 1):
        s.path(f'M0 {-h*.68:.1f}C{side*h*.16:.1f} {-h*.76:.1f} {side*h*.26:.1f} {-h*.62:.1f} {side*h*.2:.1f} {-h*.46:.1f}C{side*h*.1:.1f} {-h*.5:.1f} {side*h*.03:.1f} {-h*.58:.1f} 0 {-h*.68:.1f}z',
               PETAL, opacity=.75, extra=f'transform="translate({x:.1f} {y:.1f})"')
    s.path(f'M0 {-h*.62:.1f}C{-h*.16:.1f} {-h*.76:.1f} {-h*.1:.1f} {-h*.96:.1f} 0 {-h:.1f}C{h*.1:.1f} {-h*.96:.1f} {h*.16:.1f} {-h*.76:.1f} 0 {-h*.62:.1f}z', PETAL, opacity=.55, extra=f'transform="translate({x:.1f} {y:.1f})"')


def machines(t, num):
    s, w, top, ground = Sheet(700, 330), 140, 78, 300
    s.line(10, ground, 690, ground, GREY, 1.5)
    s.add(person('alice', 46, ground, 1.15, 1, 20))
    for x, h in ((108, 74), (124, 58), (308, 66), (322, 82), (506, 78), (520, 60), (690, 70)):
        iris(s, x, ground, h)
    for k, x in enumerate((144, 342, 538)):
        cx, colour = x + w / 2, (BLUE, ORANGE, BLUE)[k]
        s.rect(x, top, w, 196, colour, INK, 2, 10, .13)
        for dx in (28, w - 28):
            s.dot(x + dx, ground - 13, INK, 13)
            s.dot(x + dx, ground - 13, '#fff', 5)
        s.text(cx, 36, t['machine'][k], size=17, bold=True)
        s.text(cx, 62, t['letter'][k], size=17, bold=True, colour=colour)
        cy = top + 52
        if k == 1:
            s.arrow(cx - 40, cy + 30, cx + 46, cy + 30, ORANGE, 4)
            s.arrow(cx - 40, cy + 30, cx - 40, cy - 26, BLUE, 4)
        else:
            s.ring(cx, cy, 36, 36, INK, 2, '')
            for a in range(0, 360, 30):
                s.line(cx + 30 * cos(radians(a)), cy - 30 * sin(radians(a)), cx + 36 * cos(radians(a)), cy - 36 * sin(radians(a)), GREY, 1.5)
            s.arrow(cx, cy, cx + 28 * cos(radians(40 + 80 * k)), cy - 28 * sin(radians(40 + 80 * k)), INK, 3)
        s.rect(x + 8, top + 106, w - 16, 58, '#fff', INK, 1.5, 4)
        s.text(cx, top + 130, t['card'][k], bold=True)
        s.text(cx, top + 152, t['sub'][k], size=14, colour=GREY)
    return s


def factors(t, num):
    s = Sheet(700, 330)
    z = centred(LEAVES)
    u, d, w = svd(z)
    if w[1][1] < 0:
        u[1], w[1] = [-x for x in u[1]], [-x for x in w[1]]
    y, h = 70, 36
    two = lambda v: num(round(v, 2) + 0, 2) if abs(v) > 1e-9 else '0'
    shade = lambda m, top: lambda i, j: (ORANGE if m[i][j] > 0 else BLUE, .4 * abs(m[i][j]) / top)
    places = [(u[0][i], u[1][i]) for i in range(5)]
    s.matrix(62, y, [[num(a), num(b)] for a, b in z], 50, h, shade(z, 3))
    s.text(187, y + 106, '=', size=22)
    s.matrix(210, y, [[two(a), two(b)] for a, b in places], 60, h, shade(places, .71))
    s.text(354, y + 106, '·', size=26)
    s.matrix(376, y + 61, [['6', '0'], ['0', '2']], 42, h, lambda i, j: (LEAF, .45 if i == j == 0 else .18 if i == j else 0))
    s.text(484, y + 106, '·', size=26)
    s.matrix(556, y + 61, [[two(a) for a in r] for r in w], 60, h, shade(w, .71))
    for i in range(5):
        s.text(48, y + 23 + (h + 5) * i, f"{t['leaf']} {i + 1}", at='end', size=14, colour=GREY)
    for x, word in ((87, t['width']), (142, t['length']), (240, t['size']), (305, t['shape'])):
        s.text(x, y - 12, word, size=14, colour=GREY)
    for x, word in ((586, t['width']), (651, t['length'])):
        s.text(x, y + 49, word, size=14, colour=GREY)
    for i, word in enumerate((t['size'], t['shape'])):
        s.text(542, y + 61 + 23 + (h + 5) * i, word, at='end', size=14, colour=GREY)
    for x, top, sub in ((114, 'Z', t['table']), (272, 'U', t['card'][2]), (420, 'Σ', t['card'][1]), (618, 'Wᵀ', t['card'][0])):
        s.text(x, 26, top, size=18, bold=True)
        s.text(x, 304, sub, size=15)
    return s


def arrows(t, num):
    s = Sheet(700, 400)
    p = Plane(70, 350, 48)
    s.arrow(*p(0, 0), *p(7.6, 0), GREY, 1.5, head=9)
    s.arrow(*p(0, 0), *p(0, 6.7), GREY, 1.5, head=9)
    for v in range(1, 8):
        s.line(*p(v, 0), p(v, 0)[0], 355, GREY, 1.2)
        s.text(p(v, 0)[0], 371, num(v), GREY, size=14)
        if v < 7:
            s.line(65, p(0, v)[1], 70, p(0, v)[1], GREY, 1.2)
            s.text(58, p(0, v)[1] + 5, num(v), GREY, at='end', size=14)
    s.text(p(7.6, 0)[0], 392, t['x'], at='end', size=15)
    s.text(82, 26, t['y'], at='start', size=15)
    s.text(54, 372, t['origin'], size=15)
    two = [(r[0], r[2]) for r in FIVE]
    m, raw, own = mean(two), svd(two)[2][0], svd(centred(two))[2][0]
    s.arrow(*p(0, 0), *p(5.4 * raw[0], 5.4 * raw[1]), BLUE, 4)
    s.line(*p(5.4 * raw[0], 5.4 * raw[1]), *p(8.6 * raw[0], 8.6 * raw[1]), BLUE, 1.5, '5 5')
    s.line(*p(m[0] - 2.8 * own[0], m[1] - 2.8 * own[1]), *p(m[0] + 2.9 * own[0], m[1] + 2.9 * own[1]), ORANGE, 1.5, '5 5')
    s.arrow(*p(*m), *p(m[0] + 1.6 * own[0], m[1] + 1.6 * own[1]), ORANGE, 4)
    for q in two:
        s.dot(*p(*q), PETAL, 6)
    s.dot(*p(*m), INK, 5)
    s.line(p(*m)[0] + 7, p(*m)[1] + 3, 452, p(*m)[1] + 18, GREY, 1.2)
    s.text(458, p(*m)[1] + 24, t['middle'], at='start', size=15)
    s.text(458, 70, t['own'], ORANGE, at='start', bold=True)
    s.text(458, 92, t['own2'], ORANGE, at='start', bold=True)
    s.text(458, 280, t['raw'], BLUE, at='start', bold=True)
    s.text(458, 302, t['raw2'], BLUE, at='start', bold=True)
    return s


def layers(t, num):
    s, w, h, y = Sheet(700, 254), 37, 30, 52
    z, a, b = centred(FIVE), layer(FIVE, 0), layer(FIVE, 1)
    c = [[p + q for p, q in zip(x, k, strict=True)] for x, k in zip(layer(FIVE, 2), layer(FIVE, 3), strict=True)]
    for k, (m, name) in enumerate(((z, t['whole']), (a, t['one']), (b, t['two']), (c, t['rest']))):
        x = 26 + 173 * k
        s.text(x + 2 * w, 32, name, bold=True, size=15)
        for i in range(5):
            for j in range(4):
                v = round(m[i][j], 1) + 0.
                s.rect(x + w * j, y + h * i, w, h, ORANGE if m[i][j] > 0 else BLUE, '#fff', 1, opacity=.06 + .7 * min(1, abs(m[i][j]) / 2.3) if v else 0)
                s.text(x + w * j + w / 2, y + h * i + 20, num(v, 1) if v else '0', size=14)
        if k:
            s.text(x - 12, y + 2.5 * h + 6, '=' if k == 1 else '+', size=18)
    for i in range(5):
        s.text(14, y + h * i + 20, num(i + 1), size=14, colour=GREY)
    s.text(26, 234, t['columns'], at='start', size=14, colour=GREY)
    return s


def sizes(t, num):
    s, k = Sheet(700, 330), 250 / PIXELS
    s.rect(60, 46, 250, PHOTOS * k, ORANGE, opacity=.9)
    s.text(185, 32, t['cols'], size=15)
    s.text(185, 78, t['rows'], size=15)
    s.text(185, 180, t['photos'], bold=True, size=18)
    s.text(185, 206, t['entries'])
    s.rect(400, 46, 250, 250, BLUE, opacity=.3)
    s.text(525, 32, t['cols'], size=15)
    s.text(525, 316, t['rs'], size=15)
    s.text(525, 166, t['s'], bold=True, size=18)
    s.text(525, 192, t['many'])
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((machines, factors, arrows, layers, sizes, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
