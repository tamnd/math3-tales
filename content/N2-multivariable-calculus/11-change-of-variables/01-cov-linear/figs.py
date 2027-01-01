"""The eight pictures of N2 11.1. All places come from the rule u = x + y, v = x - 2y in sums.py."""
from math import sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BACK, HALF_AXES, PAPER, STAGES, go
from sums import ICE as EXACT

ICE = [tuple(float(c) for c in p) for p in EXACT]
ICEBLUE, WOOD, MELT = '#dcecf5', '#b08a5b', '#bcd9ea'
TEXT = {
    'en': dict(
        north='north', east='east', door='door of the hut', field='the field', metres='metres',
        ice='on the ice', paper='on the paper', same='both at the same scale', areas=['area 1', 'area 3'],
        level='turned so that the side AB is level', saw='saw here', moved='the same piece',
        before='before', after='after', long='2 m', high='1 m',
        steps=['push', 'stretch by 3,', 'push'], over='turn over', area='area',
        disc='the disc', pond='the pond', stretch=['3 times to the east', '2 times to the north'],
        there='there: times 3', back='back: times 1/3',
        road=[('The leaning field', 'between four flags'), ('Two new numbers', 'u and v'), ('A rectangle', 'on the paper'),
              ('Push and stretch', 'each square times 3'), ('From ice to paper', 'the factor 3'), ('From paper to ice', 'the factor 1/3')],
        titles=['A map with north up. The door of the hut is at the corner A of a leaning field. Two cracks with orange flags run down to the right, four cracks with blue flags run up to the right',
                'On the left the leaning field with the corners A, B, C, D. On the right a rectangle, 1 wide and 3 high, with the same four letters',
                'The leaning field lies level. A small triangle is sawn off on the left. Below it the triangle stands at the right end, and the whole is a rectangle',
                'Two stacks of ten plates, seen from the side. The left one is upright. The right one leans to the right, and Oliver stands beside it',
                'A square with side 1, then the same square pushed to the right, then stretched three times downwards, then pushed upwards at its right side',
                'A disc on a net of squares, and an ellipse on the same net, stretched three times sideways and twice upwards',
                'The leaning field and the rectangle, with one arrow from the ice to the paper and one arrow back',
                'Six steps: the leaning field, two new numbers, a rectangle, push and stretch, the factor 3, the factor one third']),
    'vi': dict(
        north='bắc', east='đông', door='cửa nhà gỗ', field='khoảnh băng', metres='mét',
        ice='trên mặt băng', paper='trên giấy', same='hai hình vẽ cùng tỉ lệ', areas=['diện tích 1', 'diện tích 3'],
        level='xoay cho cạnh AB nằm ngang', saw='cưa ở đây', moved='vẫn mẩu băng ấy',
        before='lúc trước', after='lúc sau', long='2 m', high='1 m',
        steps=['đẩy', 'kéo gấp ba,', 'đẩy'], over='lật mặt', area='diện tích',
        disc='hình tròn', pond='cái ao', stretch=['gấp 3 về hướng đông', 'gấp 2 về hướng bắc'],
        there='lượt đi: nhân 3', back='lượt về: nhân 1/3',
        road=[('Khoảnh băng nghiêng', 'giữa bốn lá cờ'), ('Hai con số mới', 'u và v'), ('Hình chữ nhật', 'trên tờ giấy'),
              ('Đẩy và kéo giãn', 'ô nào cũng gấp 3'), ('Từ băng sang giấy', 'hệ số 3'), ('Từ giấy về băng', 'hệ số 1/3')],
        titles=['Bản đồ, phía bắc ở trên. Cửa nhà gỗ ở góc A của khoảnh băng nghiêng. Hai vết nứt cờ cam chạy chếch xuống bên phải, bốn vết nứt cờ xanh chạy chếch lên bên phải',
                'Bên trái là khoảnh băng nghiêng có bốn góc A, B, C, D. Bên phải là hình chữ nhật rộng 1, cao 3, mang cùng bốn chữ ấy',
                'Khoảnh băng nằm ngang. Một mẩu tam giác được cưa ra ở bên trái. Ở hình dưới, mẩu ấy nằm ở đầu bên phải, và cả khoảnh là một hình chữ nhật',
                'Hai chồng mười tấm băng nhìn từ bên cạnh. Chồng bên trái thẳng đứng. Chồng bên phải nghiêng sang phải, Oliver đứng cạnh đó',
                'Một ô vuông cạnh 1, rồi ô ấy bị đẩy sang phải, rồi bị kéo dài gấp ba xuống dưới, rồi bị đẩy lên ở cạnh bên phải',
                'Hình tròn trên lưới ô vuông, và elip trên cùng tấm lưới ấy sau khi kéo giãn gấp ba theo chiều ngang, gấp đôi theo chiều dọc',
                'Khoảnh băng nghiêng và hình chữ nhật, một mũi tên từ băng sang giấy, một mũi tên quay về',
                'Sáu bước: khoảnh băng nghiêng, hai con số mới, hình chữ nhật, đẩy và kéo giãn, hệ số 3, hệ số một phần ba']),
}
NAMES = 'ABCD'


def flag(s, x, y, number, colour):
    s.line(x, y, x, y - 34, WOOD, 3)
    s.rect(x, y - 36, 26, 19, colour)
    s.text(x + 13, y - 21, number, '#fff', size=15, bold=True)


def first(t, num):
    s, u = Sheet(700, 470), 190
    p = lambda x, y: (150 + u * x, 205 - u * y)
    s.rect(0, 0, 700, 470, '#f3f8fb')
    for k in (1, 2):
        s.line(*p(-.1, (-.1 - k) / 2), *p(2.35, (2.35 - k) / 2), BLUE, 1.2, '3 6')
    s.poly([p(*c) for c in ICE], MELT, opacity=.8)
    for k in (0, 1):
        a, b = (-.55 + k * .75, .55 + k * .25), (1.22 + k, -1.22)
        s.line(*p(*a), *p(*b), ORANGE, 3)
        flag(s, *p(*a), k, ORANGE)
    for k in (0, 1, 2, 3):
        end = 2.35 if k else 1.5
        if k in (0, 3):
            s.line(*p(-.5 if k == 0 else .6, (-.5 if k == 0 else .6 - 3) / 2), *p(end, (end - k) / 2), BLUE, 3)
        flag(s, *p(end, (end - k) / 2), k, BLUE)
    for c, name, dx, dy in zip(ICE, NAMES, (0, -24, 30, 0), (26, 24, 14, -18), strict=True):
        x, y = p(*c)
        s.dot(x, y, INK, 5)
        s.text(x + dx, y + dy + 5, name, bold=True, size=18)
    s.text(*p(.9, -.3), t['field'], bold=True)
    x, y = p(0, 0)
    s.text(x - 34, y + 5, t['door'], at='end', size=14)
    s.arrow(600, 440, 600, 392, GREY, 2)
    s.text(600, 384, t['north'], size=14)
    s.arrow(600, 440, 648, 440, GREY, 2)
    s.text(652, 445, t['east'], at='start', size=14)
    s.line(40, 440, 40 + u, 440, INK, 2)
    s.line(40, 434, 40, 446)
    s.line(40 + u, 434, 40 + u, 446)
    s.text(40 + u / 2, 430, '1 m', size=14)
    return s


def leaning(s, x0, y0, u, letters=True):
    p = lambda x, y: (x0 + u * x, y0 - u * y)
    s.poly([p(*c) for c in ICE], MELT, INK, 2)
    for k in (1, 2):
        s.line(*p(*map(float, go(BACK, (0, k)))), *p(*map(float, go(BACK, (1, k)))), BLUE, 1.5, '4 5')
    if letters:
        for c, name, dx, dy in zip(ICE, NAMES, (-14, -4, 16, 6), (-4, 22, 10, -12), strict=True):
            s.text(p(*c)[0] + dx, p(*c)[1] + dy + 4, name, bold=True)
    return p


def upright(s, x0, y0, u, letters=True):
    s.rect(x0, y0 - 3 * u, u, 3 * u, SAND, INK, 2)
    for k in (1, 2):
        s.line(x0, y0 - k * u, x0 + u, y0 - k * u, BLUE, 1.5, '4 5')
    if letters:
        for c, name, dx, dy in zip(PAPER, NAMES, (16, 16, 16, 16), (-16, 20, 20, -6), strict=True):
            s.dot(x0 + u * c[0], y0 - u * c[1], INK, 4)
            s.text(x0 + u * c[0] + dx, y0 - u * c[1] + dy, name, bold=True)


def paper(t, num):
    s, u = Sheet(700, 430), 105
    leaning(s, 70, 170, u)
    s.text(70 + u * .85, 325, t['ice'], bold=True)
    s.arrow(300, 190, 400, 190, GREY, 3)
    pl = s.plane(470, 385, u, (0, 1), (0, 3), grid=False, names=('u', 'v'))
    upright(s, 470, 385, u)
    assert pl(1, 3) == (575, 70)
    s.text(590, 235, t['paper'], at='start', bold=True)
    s.text(70 + u * .85, 352, t['same'], size=14)
    return s


def sawn(t, num):
    s, u = Sheet(700, 400), 210
    lean, high, long = sqrt(2) / 6, sqrt(.5), sqrt(2)
    assert abs(lean ** 2 + high ** 2 - (ICE[3][0] ** 2 + ICE[3][1] ** 2)) < 1e-12
    x0 = 150
    for k, base in enumerate((185, 378)):
        a, b, c, d = (x0, base), (x0 + u * long, base), (x0 + u * (long + lean), base - u * high), (x0 + u * lean, base - u * high)
        foot, last = (x0 + u * lean, base), (x0 + u * (long + lean), base)
        if k == 0:
            s.poly([a, b, c, d], MELT, INK, 2)
            s.poly([a, foot, d], ORANGE, INK, 2, .55)
            s.line(*foot, *d, INK, 2, '6 5')
            for q, name, dx, dy in zip((a, b, c, d), NAMES, (-15, 14, 15, -15), (5, 5, 6, 6), strict=True):
                s.text(q[0] + dx, q[1] + dy, name, bold=True)
            s.text(x0 + u * lean + 12, base - 62, t['saw'], at='start', size=15)
        else:
            s.poly([foot, last, c, d], MELT, INK, 2)
            s.poly([b, last, c], ORANGE, INK, 2, .55)
            s.size(foot[0], base - u * high - 14, last[0], base - u * high - 14, '')
            s.text((foot[0] + last[0]) / 2, base - u * high - 22, f"√2 ≈ {num(sqrt(2), 2)}", size=15)
            s.size(last[0] + 18, base, last[0] + 18, base - u * high, f"√½ ≈ {num(sqrt(.5), 2)}")
    s.text(x0 + u * long / 2 + 20, 24, t['level'], size=14)
    return s


def stacks(t, num):
    s, m = Sheet(700, 250), 120
    for k, x in enumerate((66, 376)):
        for i in range(10):
            s.rect(x + k * i * .6 * m / 9, 190 - 12 * (i + 1), 2 * m, 12, MELT if i % 2 else ICEBLUE, INK, 1.3)
        s.text(x + m + 30 * k, 226, t['before'] if k == 0 else t['after'], bold=True)
    s.size(66, 54, 66 + 2 * m, 54, '')
    s.text(66 + m, 44, t['long'], size=15)
    s.size(50, 190, 50, 190 - m, '')
    s.text(40, 135, t['high'], at='end', size=15)
    s.add(kit.person('oliver', 338, 192, 1.1, 1, 8))
    s.line(20, 191, 680, 191, GREY, 2)
    return s


def steps(t, num):
    s, u, zero = Sheet(700, 400), 62, 152
    x = [36, 176, 360, 540]
    for k, (shape, x0) in enumerate(zip(STAGES, x, strict=True)):
        p = lambda q, x0=x0: (x0 + u * q[0], zero - u * q[1])
        s.line(x0 - 14, zero, x0 + u * (1.15 if k == 0 else 2.15), zero, PALE, 2)
        s.poly([p(q) for q in shape], ORANGE if k > 1 else BLUE, INK, 2, .28)
        a, b, c, d = shape
        for i in (1, 2, 3):
            g = i / 4
            if k < 2:   # level strips
                e, f = (a[0] + g * (d[0] - a[0]), a[1] + g * (d[1] - a[1])), (b[0] + g * (c[0] - b[0]), b[1] + g * (c[1] - b[1]))
                s.line(*p(e), *p(f), GREY, 1)
            else:       # upright strips: the same first number
                left, hits = 2 * g, []
                for q, r in zip(shape, shape[1:] + shape[:1], strict=True):
                    if (q[0] - left) * (r[0] - left) <= 0 and q[0] != r[0]:
                        hits.append(q[1] + (left - q[0]) / (r[0] - q[0]) * (r[1] - q[1]))
                s.line(*p((left, min(hits))), *p((left, max(hits))), GREY, 1)
        s.dot(*p(shape[0]), INK, 4)
        s.text(x0 + u * (.5 if k == 0 else 1), 382, f"{t['area']} {1 if k < 2 else 3}", bold=True)
    for k, (x1, x2) in enumerate(((104, 160), (312, 346), (494, 530))):
        s.arrow(x1, 26, x2, 26, INK, 2)
        mid = (x1 + x2) / 2
        if k == 1:
            s.text(mid, 46, t['steps'][1], size=14)
            s.text(mid, 63, t['over'], size=14)
        else:
            s.text(mid, 46, t['steps'][k], size=14)
    return s


def pond(t, num):
    s, u, n = Sheet(700, 370), 68, 5
    a, b = HALF_AXES
    for cx, sx, sy, name in ((88, 1, 1, 'disc'), (440, a, b, 'pond')):
        cy = 175
        for i in range(-n, n):
            for j in range(-n, n):
                far = max(abs(i), abs(i + 1)) ** 2 + max(abs(j), abs(j + 1)) ** 2
                near = min(abs(i), abs(i + 1)) ** 2 + min(abs(j), abs(j + 1)) ** 2
                if near < n * n:
                    s.rect(cx + i * u * sx / n, cy - (j + 1) * u * sy / n, u * sx / n, u * sy / n, BLUE, GREY, .8, 0, .45 if far <= n * n else .12)
        s.ring(cx, cy, u * sx, u * sy, INK, 2.5, '')
        s.text(cx - (100 if name == 'pond' else 0), cy + u * sy + 32, t[name], bold=True)
    s.arrow(166, 175, 228, 175, INK, 2.5)
    s.text(40, 40, t['stretch'][0], at='start', size=15)
    s.text(40, 62, t['stretch'][1], at='start', size=15)
    s.size(440, 340, 440 + a * u, 340, '')
    s.text(440 + a * u / 2, 362, f'{a} m', size=15)
    s.size(440 + a * u + 12, 175, 440 + a * u + 12, 175 - b * u, '')
    s.text(440 + a * u + 20, 112, f'{b} m', at='start', size=15)
    return s


def both_ways(t, num):
    s, u = Sheet(700, 300), 82
    leaning(s, 50, 130, u, False)
    upright(s, 560, 272, u, False)
    s.text(118, 240, t['ice'], bold=True)
    s.text(118, 264, t['areas'][0], size=15)
    s.text(550, 60, t['paper'], at='end', bold=True)
    s.text(550, 84, t['areas'][1], at='end', size=15)
    s.arrow(230, 132, 530, 132, BLUE, 4, head=16)
    s.text(380, 118, t['there'], bold=True)
    s.arrow(530, 190, 230, 190, ORANGE, 4, head=16)
    s.text(380, 218, t['back'], bold=True)
    return s


def draw(lang, t, num):
    pictures = [first(t, num), paper(t, num), sawn(t, num), stacks(t, num), steps(t, num), pond(t, num), both_ways(t, num)]
    road = Sheet(700, 210)
    road.road(t['road'])
    for i, (s, title) in enumerate(zip([*pictures, road], t['titles'], strict=True), 1):
        s.save(f'{i:02}', lang, title)


both(draw, TEXT)
