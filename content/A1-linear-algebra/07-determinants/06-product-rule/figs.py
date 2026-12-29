"""The eight pictures of A1 7.6, drawn from the turf and the two gates."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import AB, BA, A, B, times

GRASS, GREEN, RED, EARTH = '#7fa65a', '#4f8a3c', '#b8442f', '#a9825a'
UNIT = [[1, 0], [0, 1]]
TEXT = {
    'en': dict(tray='1 square metre', place='a place for 8', area='area', first='first', second='then', out='out', home='home', start='from above', once='one mirror', twice='two mirrors', grass='the grass', roots='the roots',
               hall='the hall: 32 m by 32 m', times='doublings', times2='area', m='m²', sheet='on the sheet', space='in space', lost='The thickness is lost.', same='Nothing is lost.', side1='first side', side2='second side',
               road=[('One gate', 'has one number'), ('Two gates', 'multiply the numbers'), ('Other order', 'same area, new shape'), ('Way home', 'one over the number'), ('Zero', 'no way home')],
               titles=['Oliver with a square of turf on a tray, two gates with the numbers 6 and 2, and a place for eight squares',
                       'A square of area 1, a rectangle of six squares, and a leaning field of six pieces with area 2, together 12',
                       'Two parallelograms with area 12: sides (2, 0) and (3, 6), and sides (2, 0) and (2, 6)', 'The square goes out through a gate with 6 and becomes a rectangle, and it comes home through a gate with 1/6',
                       'The turf from above, after one mirror with the roots up, and after a second mirror with the grass up and a quarter turn', 'Rectangles that double ten times inside the square of the hall, up to 1,024 square metres',
                       'Drawing, space, drawing gives the number 1. Block, sheet, flat block gives the number 0', 'Five steps: one gate, two gates, other order, way home, zero']),
    'vi': dict(tray='1 mét vuông', place='khoảnh đất 8 ô', area='diện tích', first='qua', second='rồi qua', out='đi ra', home='trở về', start='nhìn từ trên', once='một tấm gương', twice='hai tấm gương', grass='mặt cỏ', roots='mặt rễ',
               hall='sảnh: 32 m × 32 m', times='số lần', times2='diện tích', m='m²', sheet='trên giấy', space='trong không gian', lost='Mất bề dày.', same='Không mất gì.', side1='cạnh thứ nhất', side2='cạnh thứ hai',
               road=[('Một cánh cổng', 'có một con số'), ('Hai cánh cổng', 'nhân hai con số'), ('Đổi thứ tự', 'hình khác, đất bằng'), ('Đường về', 'một chia cho số ấy'), ('Số không', 'không có đường về')],
               titles=['Oliver bê khay có tấm cỏ vuông, hai cánh cổng đề số 6 và số 2, và khoảnh đất cho tám ô',
                       'Ô vuông diện tích 1, hình chữ nhật sáu ô, và mảnh nghiêng gồm sáu miếng diện tích 2, tất cả là 12',
                       'Hai hình bình hành diện tích 12: cạnh (2, 0) và (3, 6), cạnh (2, 0) và (2, 6)', 'Ô vuông đi ra qua cổng số 6 thành hình chữ nhật, rồi trở về qua cổng số 1/6',
                       'Tấm cỏ nhìn từ trên, sau một tấm gương thì rễ ngửa lên, sau tấm gương thứ hai thì cỏ lại ngửa lên và quay một phần tư vòng', 'Các hình chữ nhật gấp đôi mười lần trong hình vuông của sảnh, đến 1.024 mét vuông',
                       'Hình vẽ, không gian, hình vẽ cho số 1. Khối đất, tờ giấy, khối bẹp cho số 0', 'Năm bước: một cánh cổng, hai cánh cổng, đổi thứ tự, đường về, số không']),
}


def go(m, p):
    return tuple(sum(a * b for a, b in zip(r, p, strict=True)) for r in m)


def grid(x0, y0, k):
    return lambda x, y: (x0 + k * x, y0 - k * y)


def turf(s, at, m, cells=(1, 1), arrows=True, fill=GRASS):
    """The image under m of the field with the given cells, each cell drawn."""
    for i in range(cells[0]):
        for j in range(cells[1]):
            s.poly([at(*go(m, p)) for p in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))], fill, INK, 1.3, .5)
    if arrows:
        for p, colour in (((cells[0], 0), BLUE), ((0, cells[1]), ORANGE)):
            s.arrow(*at(0, 0), *at(*go(m, p)), colour, 4, head=11)


def gate(s, x, y, number, name, w=64, h=120):
    s.path(f'M{x} {y} v-{h - w / 2} a{w / 2} {w / 2} 0 0 1 {w} 0 v{h - w / 2}', 'none', INK, 5)
    s.text(x + w / 2, y - h - 10, number, bold=True, size=22)
    if name:
        s.text(x + w / 2, y - h / 2 + 8, name, GREY, bold=True, size=20)


def start(t, num):
    s = Sheet(700, 250)
    s.line(20, 210, 680, 210, GREY, 1.5)
    s.add(kit.person('oliver', 70, 205, 1, 1))
    s.poly([(112, 130), (172, 130), (190, 112), (130, 112)], GRASS, INK, 1.5, .8)
    s.rect(112, 130, 60, 8, EARTH, INK, 1.5)
    s.line(100, 141, 186, 141, INK, 4)
    s.text(152, 98, t['tray'], size=15)
    gate(s, 235, 210, '6', 'A')
    gate(s, 345, 210, '2', 'B')
    for i in range(4):
        for j in range(2):
            s.rect(455 + 40 * i, 118 + 40 * j, 40, 40, EARTH, INK, 1.2, opacity=.35)
    s.text(535, 104, t['place'], size=16)
    s.text(655, 170, '?', bold=True, size=40, colour=RED)
    s.text(350, 238, '6 + 2 = 8 ?', bold=True, size=18)
    return s


def twice(t, num):
    s = Sheet(700, 330)
    k, y = 40, 276
    turf(s, grid(40, y, k), UNIT)
    turf(s, grid(230, y, k), A, (1, 1), False)
    turf(s, grid(230, y, k), UNIT, (2, 3))
    turf(s, grid(460, y, k), B, (2, 3))
    at = grid(460, y, k)
    s.poly([at(*go(B, p)) for p in ((0, 0), (1, 0), (1, 1), (0, 1))], ORANGE, INK, 1.3, .35)
    s.rect(230, y - k, k, k, ORANGE, INK, 1.3, opacity=.35)
    for p, colour in (((2, 0), BLUE), ((0, 3), ORANGE)):
        s.arrow(*at(0, 0), *at(*go(B, p)), colour, 4, head=11)
        s.arrow(230, y, 230 + k * p[0], y - k * p[1], colour, 4, head=11)
    for x1, x2, word in ((108, 200, 'A'), (332, 430, 'B')):
        s.arrow(x1, 210, x2, 210, INK, 2.5, head=11)
        s.text((x1 + x2) / 2, 198, word, bold=True, size=20)
        s.text((x1 + x2) / 2, 234, '× 6' if word == 'A' else '× 2', size=17)
    for x, v in ((60, '1'), (270, '6'), (520, '12')):
        s.text(x, 312, f"{t['area']} {v}", bold=True, size=17)
    s.text(605, 180, '6 × 2 = 12', at='start', size=17, bold=True)
    s.rect(605, 204, 18, 18, ORANGE, INK, 1.3, opacity=.4)
    s.text(630, 219, '1 → 2', at='start', size=16)
    return s


def order(t, num):
    s, k, y = Sheet(700, 320), 40, 270
    for x, m, names in ((60, BA, 'AB'), (400, AB, 'BA')):
        turf(s, grid(x, y, k), m)
        a, b = m[0][1], m[1][1]
        s.text(x + k * (a + 1) - 40, 306, f"{t['area']} 12", bold=True, size=17)
        s.text(x + 2 * k + 14, y + 4, '(2, 0)', BLUE, at='start', size=16)
        s.text(x + k * a - 12, y - k * b + 8, f'({a}, {b})', ORANGE, at='end', size=16)
        for n, (name, word) in enumerate(zip(names, (t['first'], t['second']), strict=True)):
            s.text(x + k * (a + 2) + 18, y - 110 + 26 * n, f'{word} {name}', at='start', size=17)
    return s


def home(t, num):
    s, k, y = Sheet(700, 250), 44, 200
    turf(s, grid(120, y, k), UNIT)
    turf(s, grid(500, y, k), UNIT, (2, 3), False)
    turf(s, grid(500, y, k), A, (1, 1))
    s.text(142, 232, f"{t['area']} 1", bold=True, size=17)
    s.text(544, 232, f"{t['area']} 6", bold=True, size=17)
    s.arrow(200, 90, 470, 90, INK, 3, head=12)
    s.arrow(470, 160, 200, 160, INK, 3, head=12)
    s.text(335, 78, f"{t['out']}: A, × 6", size=18)
    s.text(335, 148, f"{t['home']}: A⁻¹, × 1/6", size=18)
    s.text(335, 204, '6 × 1/6 = 1', bold=True, size=18)
    return s


def mirrors(t, num):
    s = Sheet(700, 270)
    first, second = [[-1, 0], [0, 1]], [[0, 1], [1, 0]]
    k = 92
    for x, y, m, up, word in ((40, 170, UNIT, True, 'start'), (350, 170, first, False, 'once'), (500, 78, times(second, first), True, 'twice')):
        at = grid(x, y, k)
        s.poly([at(*go(m, p)) for p in ((0, 0), (1, 0), (1, 1), (0, 1))], GRASS if up else EARTH, INK, 1.5, .5)
        for px, py in ((.3, .62), (.68, .78), (.72, .3)):
            cx, cy = at(*go(m, (px, py)))
            if up:
                s.path(f'M{cx - 5} {cy} q1 -8 -3 -13 M{cx} {cy} v-15 M{cx + 5} {cy} q-1 -8 3 -13', 'none', GREEN, 2)
            else:
                s.path(f'M{cx} {cy - 12} q6 6 0 12 q-6 6 0 12 M{cx} {cy} l8 6 M{cx} {cy + 2} l-8 5', 'none', '#6d4c2f', 2)
        for p, colour in (((1, 0), BLUE), ((0, 1), ORANGE)):
            s.arrow(*at(0, 0), *at(*go(m, p)), colour, 4.5, head=12)
        cx = at(*go(m, (.5, .5)))[0]
        s.text(cx, 206, t[word], bold=True, size=16)
        s.text(cx, 230, t['grass'] if up else t['roots'], size=16)
        s.text(cx, 256, {'start': '1', 'once': '−1', 'twice': '(−1) × (−1) = 1'}[word], bold=True, size=18)
    s.line(196, 70, 196, 176, INK, 2, '7 5')
    s.arrow(164, 122, 230, 122, INK, 2.5, head=10)
    s.line(385, 166, 473, 78, INK, 2, '7 5')
    s.arrow(392, 122, 466, 122, INK, 2.5, head=10)
    for y, colour, word in ((34, BLUE, t['side1']), (58, ORANGE, t['side2'])):
        s.rect(20, y - 8, 16, 5, colour)
        s.text(44, y, word, at='start', size=15)
    return s


def big(n, num):
    words = f'{2 ** n:,}'
    return words.replace(',', '.') if num(2.5) == '2,5' else words


def hall(t, num):
    s, k, x0, y0 = Sheet(700, 370), 10, 40, 345
    w, h = 1, 1
    shapes = []
    for n in range(11):
        shapes.append((n, w, h))
        w, h = (2 * w, h) if n % 2 == 0 else (w, 2 * h)
    for n, w, h in reversed(shapes):
        s.rect(x0, y0 - h * k, w * k, h * k, '#dfead2' if n % 2 == 0 else '#bcd3a0', INK, 1.2)
    for n, w, h in shapes[5:]:
        if n % 2:
            s.text(x0 + w * k - 12, y0 - h * k + 24, str(2 ** n), at='end', bold=True, size=17)
        else:
            s.text(x0 + 12, y0 - h * k + 24, big(n, num), at='start', bold=True, size=17)
    s.rect(x0, y0 - 320, 320, 320, 'none', INK, 5)
    s.text(410, 40, t['hall'], at='start', bold=True, size=17)
    s.text(500, 84, t['times'], GREY, at='end', size=16)
    s.text(640, 84, t['times2'], GREY, at='end', size=16)
    s.line(410, 94, 640, 94, GREY, 1)
    for i, n in enumerate((0, 1, 2, 3, 5, 8, 10)):
        s.text(500, 120 + 32 * i, str(n), at='end', size=17, bold=n == 10)
        s.text(640, 120 + 32 * i, f"{big(n, num)} {t['m']}", at='end', size=17, bold=n == 10)
    return s


def block(s, x, y, w, d, h, fill, opacity=.6):
    dx, dy = d * .7, d * .45
    s.poly([(x, y), (x + w, y), (x + w + dx, y - dy), (x + dx, y - dy)], fill, INK, 1.4, opacity)
    if h:
        s.poly([(x, y), (x + w, y), (x + w, y - h), (x, y - h)], EARTH, INK, 1.4, .6)
        s.poly([(x + w, y), (x + w + dx, y - dy), (x + w + dx, y - dy - h), (x + w, y - h)], EARTH, INK, 1.4, .8)
        s.poly([(x, y - h), (x + w, y - h), (x + w + dx, y - dy - h), (x + dx, y - dy - h)], fill, INK, 1.4, opacity)


def narrow(t, num):
    s = Sheet(700, 330)

    def sheet(x, y):
        s.rect(x, y, 104, 84, '#ffffff', INK, 1.5)
        s.rect(x + 22, y + 14, 60, 56, GRASS, INK, 1.4, opacity=.45)
        s.text(x + 52, y + 106, t['sheet'], size=15)

    def solid(x, y, h):
        block(s, x, y + 78, 70, 50, h, GRASS)
        s.text(x + 52, y + 106, t['space'], size=15)
    for y, names, last, word, value in ((14, 'DC', sheet, t['same'], 'det(CD) = 1'), (178, 'CD', None, t['lost'], 'det(DC) = 0')):
        if last:
            sheet(20, y)
            solid(210, y, 0)
            sheet(400, y)
        else:
            solid(20, y, 40)
            sheet(210, y)
            solid(400, y, 0)
        for x, name in ((140, names[0]), (332, names[1])):
            s.arrow(x, y + 46, x + 52, y + 46, INK, 2.5, head=11)
            s.text(x + 24, y + 34, name, bold=True, size=19)
        s.text(530, y + 38, word, at='start', size=16)
        s.text(530, y + 68, value, at='start', bold=True, size=18)
    s.line(20, 152, 680, 152, GREY, 1)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (start, twice, order, home, mirrors, hall, narrow, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
