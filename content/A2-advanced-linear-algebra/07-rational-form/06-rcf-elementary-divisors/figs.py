"""The pictures of A2 7.6, drawn from the numbers of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import EIGHT, KNOCK, SPREAD, THREE, TWO, apply, beats, use

GREEN, TEAL = '#2f8a57', '#7a5aa6'
KINDS = [('x³', ORANGE), ('x² + 1', BLUE), ('x² + x + 1', GREEN)]
TEXT = {
    'en': dict(
        doubles='only doubles', triples='only triples', knock='knock', cut='can be cut', whole='cannot be cut', beat='one beat', before='before', after='after', size='size',
        kind='kind', prev='block before', last='last block', two=['Number Eight', 'the machine with five dials'], beats='beats', stair='stair of 3', step='stair of 1', quarter='quarter turn', third='three places', home='home', gone='gone',
        real='real numbers', compl='complex numbers', pieces=['4 pieces', '6 pieces'], note='ω and ω̄: the two roots of x² + x + 1',
        road=[('Cut', '(x − 2) − (x − 3) = 1'), ('Refused', '(x − 2)² has no such 1'), ('Pieces', 'x,  x³,  x² + 1,  x² + x + 1'), ('Stairs', 'x³: 3 steps,  x: 1 step'), ('The tray', 'x³ and x in two blocks'), ('Listen', 'after 3 beats: every 12')],
        titles=['The arrow (1, 1) as the sum of (1, 0) on the axis of dial 1 and (0, 1) on the axis of dial 2, each with its next beat',
                'Left two boxes, each with a loop, and a dashed line between them, right two boxes v and u joined by an arrow',
                'A strip of 1 and 7 cells, and below it strips of 1, 3, 2 and 2 cells',
                'Two trays: for Number Eight the columns x and m, for the other machine the columns (x − 2)(x − 3) and (x − 2)²(x − 3)',
                'Four rows over the beats 0 to 15: the stairs end after 1 and 3 beats, the rings come home every 4 and every 3 beats, both at 12',
                'Above four pieces x, x³, x² + 1, x² + x + 1, below six pieces x, x³, x − i, x + i, x − ω, x − ω̄',
                'The steps of the tale, each with its example: cut, refused, pieces, stairs, the tray, listen']),
    'vi': dict(
        doubles='chỉ nhân đôi', triples='chỉ nhân ba', knock='cú gõ', cut='cắt được', whole='không cắt được', beat='một nhịp', before='trước', after='sau', size='cỡ',
        kind='loại', prev='khối trước đó', last='khối cuối', two=['Số Tám', 'máy năm mặt số'], beats='số nhịp', stair='cầu thang 3 nấc', step='cầu thang 1 nấc', quarter='một phần tư vòng', third='ba chỗ', home='về chỗ cũ', gone='hết',
        real='số thực', compl='số phức', pieces=['4 mảnh', '6 mảnh'], note='ω và ω̄: hai nghiệm của x² + x + 1',
        road=[('Kéo cắt', '(x − 2) − (x − 3) = 1'), ('Kéo chê', '(x − 2)² không ghép ra 1'), ('Các mảnh', 'x,  x³,  x² + 1,  x² + x + 1'), ('Cầu thang', 'x³: 3 nấc,  x: 1 nấc'), ('Cái khay', 'x³ và x ở hai khối'), ('Lắng nghe', 'sau 3 nhịp: cứ 12 là lặp')],
        titles=['Mũi tên (1, 1) là tổng của (1, 0) trên trục mặt số 1 và (0, 1) trên trục mặt số 2, mỗi mũi tên kèm nhịp kế tiếp',
                'Bên trái là hai ô, ô nào có vòng lặp của ô ấy, giữa có đường đứt nét, bên phải là hai ô v và u có mũi tên nối',
                'Một dải gồm 1 ô và 7 ô, bên dưới là các dải 1, 3, 2 và 2 ô',
                'Hai cái khay: của Số Tám có cột x và cột m, của máy kia có cột (x − 2)(x − 3) và cột (x − 2)²(x − 3)',
                'Bốn hàng theo nhịp 0 đến 15: các cầu thang hết sau 1 và 3 nhịp, hai vòng quay về chỗ cũ sau mỗi 4 và mỗi 3 nhịp, cùng về ở 12',
                'Trên là bốn mảnh x, x³, x² + 1, x² + x + 1, dưới là sáu mảnh x, x³, x − i, x + i, x − ω, x − ω̄',
                'Các bước của truyện, mỗi bước một ví dụ: kéo cắt, kéo chê, các mảnh, cầu thang, cái khay, lắng nghe']),
}


def parts(t, num):
    s = Sheet(700, 340)
    p = s.plane(170, 290, 76, xs=(0, 3), ys=(0, 3), num=num)
    a = tuple(-c for c in apply(THREE, SPREAD, KNOCK))
    b = apply(TWO, SPREAD, KNOCK)
    for v, colour, dx, dy in ((a, BLUE, 0, -12), (b, ORANGE, 12, 0)):
        (x1, y1), (x2, y2) = p(*v), p(*use(SPREAD, v))
        s.arrow(x1 + dx, y1 + dy, x2 + dx, y2 + dy, colour, 2, '6 4')
        s.line(*p(*v), *p(*KNOCK), GREY, 1.5, '5 4')
    s.arrow(*p(0, 0), *p(*a), BLUE, 4)
    s.arrow(*p(0, 0), *p(*b), ORANGE, 4)
    s.arrow(*p(0, 0), *p(*KNOCK), INK, 4)
    s.text(p(*KNOCK)[0] + 12, p(*KNOCK)[1] - 8, f"(1, 1) {t['knock']}", at='start', size=17, bold=True)
    for y, v, name, colour in ((110, b, t['triples'], ORANGE), (170, a, t['doubles'], BLUE)):
        w = use(SPREAD, v)
        s.text(440, y, f'({v[0]}, {v[1]}) → ({w[0]}, {w[1]})', colour, at='start', size=18, bold=True)
        s.text(440, y + 22, name, colour, at='start', size=16)
    return s


def loop(s, x, y, colour, words):
    s.path(f'M{x - 20} {y}C{x - 52} {y - 62} {x + 52} {y - 62} {x + 22} {y - 8}', stroke=colour, width=3)
    s.poly([(x + 18, y), (x + 15, y - 14), (x + 30, y - 9)], fill=colour)
    s.text(x, y - 56, words, colour, size=18, bold=True)


def shears(t, num):
    s = Sheet(700, 270)
    for x, title in ((175, t['cut']), (525, t['whole'])):
        s.text(x, 30, title, size=18, bold=True)
    s.line(350, 20, 350, 250, GREY, 1)
    for x, words, colour, factor in ((90, '(1, 0)', BLUE, '2'), (260, '(0, 1)', ORANGE, '3')):
        s.rect(x - 52, 130, 104, 56, colour, INK, 1.5, r=8, opacity=.3)
        s.text(x, 165, words, size=19, bold=True)
        loop(s, x, 128, colour, factor)
    s.line(175, 64, 175, 236, INK, 2, '8 6')
    for x, words, colour in ((440, 'v', ORANGE), (610, 'u', BLUE)):
        s.rect(x - 52, 130, 104, 56, colour, INK, 1.5, r=8, opacity=.3)
        s.text(x, 165, words, size=20, bold=True)
        loop(s, x, 128, colour, '2')
    s.arrow(496, 158, 554, 158, INK, 3.5)
    s.text(525, 148, '1', size=18, bold=True)
    s.text(525, 222, f"{t['beat']}: v → 2v + u,  u → 2u", size=17)
    return s


def strips(t, num):
    s = Sheet(700, 290)
    u = 54
    for y, name, runs in ((40, t['before'], [('x', GREY, 1), ('m', ORANGE, 7)]), (160, t['after'], [('x', GREY, 1), *((n, c, k) for (n, c), k in zip(KINDS, (3, 2, 2), strict=True))])):
        s.text(20, y + 34, name, at='start', size=17, bold=True)
        x = 110
        for words, colour, k in runs:
            for c in range(k):
                s.rect(x + u * c, y, u, 54, colour, INK, 1.2, opacity=.35)
            s.text(x + u * k / 2, y + 78, words, colour if colour != GREY else INK, size=18, bold=True)
            s.text(x + u * k / 2, y + 100, f"{t['size']} {k}", size=14)
            x += u * k + (22 if name == t['after'] else 22)
    return s


def tray(t, num):
    s = Sheet(700, 320)
    sets = [[('x', ['x', 'x³'], ORANGE), ('x² + 1', ['', 'x² + 1'], BLUE), ('x² + x + 1', ['', 'x² + x + 1'], GREEN), ('', ['x', 'm'], INK)],
            [('x − 2', ['x − 2', '(x − 2)²'], ORANGE), ('x − 3', ['x − 3', 'x − 3'], BLUE), ('', ['(x−2)(x−3)', '(x−2)²(x−3)'], INK)]]
    for x0, rows, title in ((10, sets[0], t['two'][0]), (360, sets[1], t['two'][1])):
        s.text(x0 + 165, 28, title, size=17, bold=True)
        s.text(x0 + 42, 62, t['kind'], GREY, size=14)
        for j, head in enumerate((t['prev'], t['last'])):
            s.text(x0 + 148 + 122 * j, 62, head, GREY, size=14)
        for i, (kind, cells, colour) in enumerate(rows):
            y = 74 + 52 * i + (14 if not kind else 0)
            s.text(x0 + 42, y + 30, kind, colour, size=16, bold=True)
            for j, c in enumerate(cells):
                s.rect(x0 + 90 + 122 * j, y, 116, 46, 'none' if not c else colour if kind else SAND, INK if c else GREY, 1.3, r=6, opacity=.35 if kind else 1)
                s.text(x0 + 148 + 122 * j, y + 30, c, size=17, bold=True)
        y = 74 + 52 * (len(rows) - 1) + 6
        s.line(x0 + 90, y, x0 + 328, y, INK, 2)
    return s


def rhythm(t, num):
    s = Sheet(700, 300)
    run = beats(EIGHT, (0, 0, 1, 1, 1, 0, 1, 0), 15)
    left, w = 176, 31
    rows = [(t['step'], 'x', GREY, slice(3, 4)), (t['stair'], 'x³', ORANGE, slice(0, 3)), (t['quarter'], 'x² + 1', BLUE, slice(4, 6)), (t['third'], 'x² + x + 1', GREEN, slice(6, 8))]
    for i, (name, recipe, colour, dials) in enumerate(rows):
        y = 30 + 54 * i
        s.text(166, y + 15, recipe, colour if colour != GREY else INK, at='end', size=16, bold=True)
        s.text(166, y + 33, name, at='end', size=14)
        for k, r in enumerate(run):
            part = r[dials]
            alive, home = any(part), part == run[0][dials]
            s.rect(left + w * k, y, w - 3, 38, colour if alive else 'none', INK if alive else GREY, 1.1, r=4, opacity=.75 if alive and home else .22 if alive else 1)
    for k in range(16):
        s.text(left + w * k + 14, 262, num(k), ORANGE if k == 12 else INK, size=15, bold=k in (3, 12))
    s.rect(left + 12 * w - 4, 130, w + 5, 104, 'none', INK, 2.5, r=6)
    s.text(left + 8 * w, 288, t['beats'], size=15)
    return s


def pockets(t, num):
    s = Sheet(700, 290)
    s.text(20, 62, t['real'], at='start', size=16, bold=True)
    s.text(20, 84, t['pieces'][0], at='start', size=15)
    s.text(20, 182, t['compl'], at='start', size=16, bold=True)
    s.text(20, 204, t['pieces'][1], at='start', size=15)
    x = 184
    for w, top, low, colour in ((52, 'x', ['x'], GREY), (96, 'x³', ['x³'], ORANGE), (156, 'x² + 1', ['x − i', 'x + i'], BLUE), (156, 'x² + x + 1', ['x − ω', 'x − ω̄'], GREEN)):
        s.rect(x, 40, w, 54, colour, INK, 1.4, r=7, opacity=.35)
        s.text(x + w / 2, 73, top, size=18, bold=True)
        k = len(low)
        for i, words in enumerate(low):
            cell = (w - 8 * (k - 1)) / k
            left = x + i * (cell + 8)
            s.arrow(x + w / 2 + (i - (k - 1) / 2) * 24, 100, left + cell / 2, 152, colour, 2.5)
            s.rect(left, 160, cell, 54, colour, INK, 1.4, r=7, opacity=.35)
            s.text(left + cell / 2, 193, words, size=18, bold=True)
        x += w + 12
    s.text(528, 250, t['note'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


PICTURES = [parts, shears, strips, tray, rhythm, pockets, road]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
