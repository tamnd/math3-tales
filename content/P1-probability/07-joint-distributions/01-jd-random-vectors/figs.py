"""The seven pictures of P1 7.1, drawn from the kites in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import CORNERS, INVENTED, KITES, MINUS, VALUES

MAKER = ('clara', dict(coat='#2f7a78', hair='#4a3528'))

TEXT = {
    'en': dict(
        cards='the cards', brown='heights', blue='pulls',
        ways=['Laid in the first way', 'Laid in the second way'], high='36 high kites', gentle='70 gentle kites', both=['6 are both', '36 are both'],
        x='height X, in hundreds of metres', y='pull Y (kg)', order='the order: 15 kites',
        corner=[['height and pull', 'at most 3'], ['height', 'at most 1'], ['pull', 'at most 1'], ['both', 'at most 1'], ['both', 'more than 1']], axes='height X to the right, pull Y upward',
        top='Oliver’s “at most” table', inside='the kites in the cells', row=['pull 3', 'pull 1 or 2'], col=['height 1 or 2', 'height 3'],
        rows=['pull at most 3', 'pull at most 2'], cols=['height at most 2', 'height at most 3'],
        goat='post with the goat', gfield='chance: area of the quarter disc', rfield='F(0.5, 0.6) = 0.5 · 0.6 = 0.3',
        road=[('Two lists', '36 and 70'), ('One table', '15 kites for the pier'), ('One point', 'the pair (X, Y)'),
              ('Each region', 'joint distribution'), ('A corner', 'F(x, y), “at most”'), ('Four corners', 'a rectangle, never below 0')],
        titles=['The kite loft. The kite maker stands between a brown and a blue book. On the left the cards burn in the stove, on the right are Alice and Oliver',
                'Two rows of a hundred marks. Above, 36 marked from the left and 70 from the right overlap in 6. Below, both are marked from the left and overlap in 36',
                'A plane with nine groups of dots, 100 in all. Most dots lie on the line from low left to high right. The region height 3, pull at most 2 is marked and holds 15 dots',
                'Four small squares with regions and the numbers 100, 27, 25 and 17, and a fifth with the result 65',
                'Oliver’s four numbers 60, 70, 20, 50 and beside them the cells 40, minus 20, 20 and 30',
                'Two square fields. On the left a quarter disc round a post, on the right a rectangle from the corner to the point (0.5, 0.6)',
                'Six steps: two lists, one table, one point, each region, a corner, four corners']),
    'vi': dict(
        cards='những tấm thẻ', brown='độ cao', blue='sức kéo',
        ways=['Xếp theo cách thứ nhất', 'Xếp theo cách thứ hai'], high='36 con bay cao', gentle='70 con kéo nhẹ', both=['6 con có cả hai', '36 con có cả hai'],
        x='độ cao X, tính bằng trăm mét', y='sức kéo Y (kg)', order='đơn hàng: 15 con',
        corner=[['cao và kéo', 'nhiều nhất 3'], ['cao', 'nhiều nhất 1'], ['kéo', 'nhiều nhất 1'], ['cả hai', 'nhiều nhất 1'], ['cả hai', 'hơn 1']], axes='độ cao X tính sang phải, sức kéo Y tính lên trên',
        top='Bảng “nhiều nhất” của Oliver', inside='số diều trong các ô', row=['kéo 3', 'kéo 1 hoặc 2'], col=['cao 1 hoặc 2', 'cao 3'],
        rows=['kéo nhiều nhất 3', 'kéo nhiều nhất 2'], cols=['cao nhiều nhất 2', 'cao nhiều nhất 3'],
        goat='cọc buộc dê', gfield='xác suất: diện tích phần tư hình tròn', rfield='F(0,5; 0,6) = 0,5 · 0,6 = 0,3',
        road=[('Hai danh sách', '36 và 70'), ('Một cái bảng', '15 con cho cầu tàu'), ('Một điểm', 'cặp (X; Y)'),
              ('Mỗi vùng', 'phân phối đồng thời'), ('Một cái góc', 'F(x; y), “nhiều nhất”'), ('Bốn góc', 'hình chữ nhật, không âm')],
        titles=['Gác diều. Bác thợ diều đứng giữa cuốn sổ nâu và cuốn sổ xanh. Bên trái các tấm thẻ cháy trong lò, bên phải là Alice và Oliver',
                'Hai hàng, mỗi hàng một trăm dấu. Hàng trên: 36 dấu tính từ trái và 70 dấu tính từ phải chung nhau 6. Hàng dưới: cả hai tính từ trái, chung nhau 36',
                'Mặt phẳng có chín nhóm chấm, tổng cộng 100 chấm. Phần lớn nằm từ góc trái dưới lên góc phải trên. Vùng cao 3, kéo nhiều nhất 2 được khoanh lại và có 15 chấm',
                'Bốn hình vuông nhỏ có các vùng và các số 100, 27, 25, 17, và hình thứ năm có kết quả 65',
                'Bốn số 60, 70, 20, 50 của Oliver, bên cạnh là các ô 40, âm 20, 20 và 30',
                'Hai bãi cỏ hình vuông. Bên trái là phần tư hình tròn quanh cọc, bên phải là hình chữ nhật từ góc đến điểm (0,5; 0,6)',
                'Sáu bước: hai danh sách, một cái bảng, một điểm, mỗi vùng, một cái góc, bốn góc']),
}


def kite(s, x, y, c, size=26, tail=1):
    s.poly([(x, y - size), (x + size * .7, y - size * .2), (x, y + size), (x - size * .7, y - size * .2)], c, INK, 1.5, .9)
    s.line(x, y - size, x, y + size, INK, 1)
    s.line(x - size * .7, y - size * .2, x + size * .7, y - size * .2, INK, 1)
    if tail:
        s.path(f'M{x} {y + size}q{size * .5:.0f} {size * .4:.0f} 0 {size * .8:.0f}t0 {size * .8:.0f}', stroke=INK, width=1.5)


def loft(t, num):
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 285, '#f3ead8')
    s.rect(0, 285, 700, 45, '#c9a77c')
    s.line(0, 34, 700, 34, '#8a6a45', 7)
    for x, y, c in ((60, 92, BLUE), (204, 78, ORANGE), (560, 82, BLUE), (645, 92, '#e3c982')):
        s.line(x, 34, x, y - 26, GREY, 1.5)
        kite(s, x, y, c)
    # the stove with the cards
    s.rect(86, 170, 104, 116, '#4a4a4a', INK, 2, 6)
    s.rect(124, 34, 24, 136, '#5b5b5b')
    s.rect(100, 198, 76, 58, '#2b2b2b', r=4)
    s.path('M108 256q4 -34 16 -26q2 -26 16 -10q14 -20 18 8q12 -4 10 28z', fill=ORANGE)
    s.path('M122 256q4 -18 14 -14q10 -16 16 14z', fill='#f2d98a')
    for x, y, turn in ((112, 240, -18), (142, 236, 14), (128, 250, 4)):
        s.add(f'<rect x="{x}" y="{y}" width="22" height="14" fill="#fff" stroke="{INK}" transform="rotate({turn} {x} {y})"/>')
    s.text(138, 312, t['cards'], size=15)
    # the kite maker between her two books
    s.add(kit.person(MAKER, 360, 292, 1.15, 1, 20))
    for x, c, w in ((222, '#8a5a33', t['brown']), (418, BLUE, t['blue'])):
        s.rect(x, 128, 92, 62, c, INK, 2, 5)
        s.rect(x + 8, 134, 36, 50, '#fff', r=2)
        s.rect(x + 48, 134, 36, 50, '#fff', r=2)
        for k in range(5):
            s.line(x + 13, 142 + 8 * k, x + 38, 142 + 8 * k, GREY, 1)
            s.line(x + 53, 142 + 8 * k, x + 78, 142 + 8 * k, GREY, 1)
        s.text(x + 46, 116, w, size=15, bold=True)
    s.add(kit.person('alice', 556, 294, 1.1, -1), kit.person('oliver', 636, 294, 1.1, -1))
    return s


def books(t, num):
    s = Sheet(700, 330)
    x0, u = 50, 6
    for k, (a, b) in enumerate(((30, 100), (0, 70))):  # the place of the 70 gentle kites
        y = 62 + 160 * k
        s.text(x0, y - 30, t['ways'][k], at='start', bold=True)
        s.rect(x0, y, 36 * u, 26, ORANGE, r=3, opacity=.8)
        s.rect(x0 + a * u, y + 32, (b - a) * u, 26, BLUE, r=3, opacity=.8)
        for i in range(101):
            s.line(x0 + i * u, y, x0 + i * u, y + 58, '#fff', .8)
        s.rect(x0, y, 600, 26, stroke=GREY, width=1, r=3)
        s.rect(x0, y + 32, 600, 26, stroke=GREY, width=1, r=3)
        s.text(x0 + 36 * u + 10, y + 19, t['high'], at='start', size=15)
        if k == 0:
            s.text(x0 + a * u - 8, y + 51, t['gentle'], at='end', size=15)
        else:
            s.text(x0 + b * u + 8, y + 51, t['gentle'], at='start', size=15)
        lo = max(a, 0) if k == 0 else 0
        s.path(f'M{x0 + lo * u} {y + 64}v8H{x0 + 36 * u}v-8', stroke=INK, width=2)
        s.text(x0 + (lo + 36) / 2 * u, y + 92, t['both'][k], bold=True)
    return s


def cloud(s, p, count, step=9.5, r=3.6, colour=INK):
    """count dots in a neat group round the point p."""
    wide = 5
    for i in range(count):
        row, k = divmod(i, wide)
        rows = (count - 1) // wide + 1
        here = min(wide, count - row * wide)
        s.dot(p[0] + (k - (here - 1) / 2) * step, p[1] + (row - (rows - 1) / 2) * step, colour, r)


def points(t, num):
    s = Sheet(700, 400)
    p = s.plane(150, 345, 120, (0, 4), (0, 3), unit_y=100, grid=False, names=('', t['y']))
    s.text(p(2, 0)[0], 384, t['x'], size=15)
    s.rect(p(3, 0)[0] - 42, p(0, 2)[1] - 38, 108, 183, ORANGE, ORANGE, 2, 10, .16)
    for y in VALUES:
        for x in VALUES:
            suits = x == 3 and y <= 2
            cloud(s, p(x, y), KITES[y][x], colour=ORANGE if suits else BLUE)
            s.text(p(x, y)[0] + 33, p(x, y)[1] - 12, KITES[y][x], at='start', size=15)
    s.text(p(3, 0)[0] - 42, p(0, 1)[1] + 64, t['order'], at='start', size=15, bold=True)
    return s


def corners(t, num):
    s = Sheet(700, 278)
    a, regions = 34, ((3, 3), (1, 3), (3, 1), (1, 1))
    for k, (i, j) in enumerate(regions):
        x, y = 16 + k * 140, 70
        s.rect(x, y + (3 - j) * a, i * a, j * a, (BLUE, ORANGE, ORANGE, BLUE)[k], r=2, opacity=.35)
        for v in range(4):
            s.line(x, y + v * a, x + 3 * a, y + v * a, GREY, 1)
            s.line(x + v * a, y, x + v * a, y + 3 * a, GREY, 1)
        s.text(x + 1.5 * a, 48, CORNERS[k], size=20, bold=True)
        s.text(x + 3 * a + 19, y + 1.5 * a + 8, ('−', '−', '+', '=')[k], size=26, bold=True)
        for n, part in enumerate(t['corner'][k]):
            s.text(x + 1.5 * a, 200 + 20 * n, part, size=14)
    x, y = 576, 70
    for v in range(4):
        s.line(x, y + v * a, x + 3 * a, y + v * a, GREY, 1)
        s.line(x + v * a, y, x + v * a, y + 3 * a, GREY, 1)
    for h in (2, 3):
        for q in (2, 3):
            s.cell(x + (h - 1) * a, y + (3 - q) * a, a, a, KITES[q][h], BLUE, .35)
    s.text(x + 1.5 * a, 48, CORNERS[0] - CORNERS[1] - CORNERS[2] + CORNERS[3], size=20, bold=True)
    for n, part in enumerate(t['corner'][4]):
        s.text(x + 1.5 * a, 200 + 20 * n, part, size=14)
    s.text(350, 262, t['axes'], size=14)
    return s


def minus(t, num):
    s = Sheet(700, 250)
    s.text(240, 30, t['top'], bold=True)
    s.text(565, 30, t['inside'], bold=True)
    for j, y in enumerate((3, 2)):
        s.text(118, 118 + 66 * j, t['rows'][j], at='end', size=14)
        for i, x in enumerate((2, 3)):
            s.cell(130 + 116 * i, 84 + 66 * j, 110, 58, num(INVENTED[x, y]), BLUE, .18, bold=True)
    for i in (0, 1):
        s.text(185 + 116 * i, 70, t['cols'][i], size=14)
        s.text(518 + 100 * i, 70, t['col'][i], size=14)
        s.text(458, 118 + 66 * i, t['row'][i], at='end', size=14)
    inside = ((INVENTED[2, 3] - INVENTED[2, 2], MINUS), (INVENTED[2, 2], INVENTED[3, 2] - INVENTED[2, 2]))
    for j in (0, 1):
        for i in (0, 1):
            bad = inside[j][i] < 0
            s.cell(470 + 100 * i, 84 + 66 * j, 94, 58, num(inside[j][i]), ORANGE if bad else SAND, .85 if bad else 1, '#fff' if bad else INK, bold=bad)
    return s


def field(t, num):
    s, a = Sheet(700, 340), 220
    for k, x in enumerate((80, 410)):
        y = 270
        s.rect(x, y - a, a, a, '#e6efdc', INK, 2)
        if k == 0:
            s.path(f'M{x} {y}V{y - a}A{a} {a} 0 0 1 {x + a} {y}Z', fill=BLUE, opacity=.35)
            s.path(f'M{x} {y - a}A{a} {a} 0 0 1 {x + a} {y}', stroke=BLUE, width=2.5)
            s.dot(x, y, INK, 7)
            s.text(x + 12, y - 12, t['goat'], at='start', size=15)
            s.text(x + a / 2, 30, t['gfield'], size=15, bold=True)
        else:
            s.rect(x, y - .6 * a, .5 * a, .6 * a, ORANGE, ORANGE, 2, opacity=.35)
            s.dot(x + .5 * a, y - .6 * a, INK, 6)
            s.text(x + .5 * a, y + 22, num(.5), size=15)
            s.text(x - 10, y - .6 * a + 5, num(.6), at='end', size=15)
            s.text(x + a / 2, 30, t['rfield'], size=15, bold=True)
        s.text(x - 10, y + 22, '0', at='end', size=15)
        s.text(x + a, y + 22, '1', size=15)
        s.text(x - 10, y - a + 5, '1', at='end', size=15)
        s.text(x + a / 2, y + 50, 'x', size=16, italic=True)
        s.text(x - 34, y - a / 2 + 5 if k == 0 else y - .3 * a, 'y', size=16, italic=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((loft, books, points, corners, minus, field, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
