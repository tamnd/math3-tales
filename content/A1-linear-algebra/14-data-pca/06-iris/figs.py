"""The seven pictures of A1 14.6, drawn from the numbers of the tale."""

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Plane, Sheet, both
from sums import BORDER, EVEN, IRIS, KINDS, MAP, MILLI, SHARE

GREEN = '#4f8a4c'
COLOURS = (BLUE, ORANGE, GREEN)
NAMES = ('setosa', 'versicolor', 'virginica')
SEPAL, PETAL = '#8a86c4', '#c58a2b'
TEXT = {
    'en': dict(
        before='before', after='after', names='the names', metre='1 m', first='first score', second='second score', label='label', string='string', wrong='on the wrong side', sheet='the map, seen from its edge', apart='on the map: 0.20 cm', real='over all four measurements: 1.17 cm', wide='petal width', sepal='sepal', petal='petal',
        maps=['all in centimetres', 'standardized', 'sepal width in mm'], shares='shares',
        road=[('Take off names', 'keep them for the end'), ('Centre', 'and choose the units'), ('Directions', 'and the share of each'), ('Draw', 'same scale on both axes'), ('Read weights', 'what is right, what is up'), ('Ask the garden', 'names and near labels')],
        titles=['A label with the number 71 and the name versicolor, then the same label without its lower half, and an envelope with the names', 'A map of 150 dots. Fifty stand alone on the left and a hundred make one large cloud on the right',
                'Six flowers drawn at their places. To the right the petals are longer and wider, and upwards the sepals are longer and wider', 'The same map with three kinds of marks and an upright string at 1.15. Eight marks have a ring',
                'Labels 115 and 135 on two sides of the map, near each other on it, and beside them their sepals and petals', 'Three maps of the same garden in three choices of units', 'Six steps: take off the names, centre, find directions, draw, read the weights, ask the garden']),
    'vi': dict(
        before='trước', after='sau', names='những cái tên', metre='1 m', first='tọa độ thứ nhất', second='tọa độ thứ hai', label='nhãn', string='sợi dây', wrong='đứng nhầm bên', sheet='tấm bản đồ, nhìn từ mép', apart='trên bản đồ: 0,20 cm', real='theo cả bốn số đo: 1,17 cm', wide='chiều rộng cánh', sepal='lá đài', petal='cánh',
        maps=['tất cả bằng xen-ti-mét', 'đã chuẩn hóa', 'chiều rộng lá đài bằng mm'], shares='các phần',
        road=[('Cất tên đi', 'để dành đến cuối'), ('Định tâm', 'và chọn đơn vị'), ('Tìm phương', 'và phần của mỗi phương'), ('Vẽ', 'hai trục cùng một tỉ lệ'), ('Đọc hệ số', 'nghĩa của từng trục'), ('Hỏi lại khu vườn', 'tên của các nhãn gần')],
        titles=['Một chiếc nhãn ghi số 71 và tên versicolor, rồi cũng chiếc nhãn ấy khi đã cắt nửa dưới, và một phong bì đựng tên', 'Bản đồ có 150 chấm. Năm mươi chấm đứng riêng bên trái, một trăm chấm hợp thành một đám mây lớn bên phải',
                'Sáu bông hoa vẽ tại chỗ của chúng. Càng sang phải cánh càng dài và rộng, càng lên trên lá đài càng dài và rộng', 'Cũng bản đồ ấy với ba loại dấu và một sợi dây dọc ở vị trí 1,15. Tám dấu được khoanh tròn',
                'Nhãn 115 và nhãn 135 ở hai phía của tấm bản đồ, trên bản đồ thì gần nhau, bên cạnh là lá đài và cánh của chúng', 'Ba bản đồ của cùng một khu vườn với ba cách chọn đơn vị', 'Sáu bước: cất tên, định tâm, tìm phương, vẽ, đọc hệ số, hỏi lại khu vườn']),
}


def leaf(s, x, y, length, width, colour, opacity=.45):
    h = width * .667
    s.path(f'M0 0C{length * .3:.1f} {-h:.1f} {length * .85:.1f} {-h:.1f} {length:.1f} 0C{length * .85:.1f} {h:.1f} {length * .3:.1f} {h:.1f} 0 0z', colour, colour, opacity=opacity, extra=f'transform="translate({x:.1f} {y:.1f})"')


def mark(s, kind, x, y, r=4):
    """A disc, an open square or a triangle, so that the kinds do not depend on colour alone."""
    c = COLOURS[kind]
    if kind == 0:
        s.dot(x, y, c, r)
    elif kind == 1:
        s.rect(x - r + .5, y - r + .5, 2 * r - 1, 2 * r - 1, '#fff', c, 2)
    else:
        s.poly([(x, y - r - 1), (x + r + 1, y + r), (x - r - 1, y + r)], c)


def tag(s, x, y, number, name, cut):
    s.line(x, y, x, y + 122, '#9a8a6c', 5)
    s.rect(x - 48, y, 96, 34 if cut else 66, '#fff', INK, 2)
    s.text(x, y + 25, number, bold=True, size=19)
    if not cut:
        s.line(x - 48, y + 34, x + 48, y + 34, GREY, 1.5, '4 4')
        s.text(x, y + 56, name, size=15)


def scissors(t, num):
    s = Sheet(700, 270)
    s.line(20, 232, 680, 232, GREY, 1.5)
    tag(s, 90, 100, 71, NAMES[1], False)
    s.text(90, 74, t['before'], size=15)
    s.arrow(168, 150, 222, 150, GREY, 2, head=9)
    tag(s, 300, 100, 71, NAMES[1], True)
    s.text(300, 74, t['after'], size=15)
    s.add(person('alice', 420, 232, 1.2, 1, 30))
    for dx, dy, name in ((0, 16, NAMES[0]), (34, 38, NAMES[2]), (12, 60, NAMES[1])):
        s.rect(500 + dx, 44 + dy, 100, 30, '#fff', INK, 1.5)
        s.text(550 + dx, 64 + dy, name, size=15)
    s.rect(478, 126, 190, 96, SAND, INK, 2)
    s.poly([(478, 126), (573, 178), (668, 126)], stroke=INK, width=2, closed=False)
    s.text(573, 206, t['names'], bold=True)
    return s


def lawn(s, t, u=80, y0=150, axes=True, below=22):
    p = Plane(318, y0, u)
    if axes:
        s.arrow(*p(-3.7, 0), *p(4.55, 0), GREY, 1.5, head=8)
        s.arrow(*p(0, -1.55), *p(0, 1.7), GREY, 1.5, head=8)
        s.text(p(4.55, 0)[0], p(0, 0)[1] + below, t['first'], at='end', size=14, colour=GREY)
        s.text(p(0, 1.7)[0] + 12, p(0, 1.7)[1] + 12, t['second'], at='start', size=14, colour=GREY)
    return p


def nameless(t, num):
    s = Sheet(700, 310)
    p = lawn(s, t)
    for q in MAP:
        s.dot(*p(*q[:2]), INK, 3.6)
    for i, dx, dy in ((1, -26, -30), (57, -4, -44)):
        x, y = p(*MAP[i - 1][:2])
        s.ring(x, y, 8, 8, ORANGE, 2.5, '')
        s.line(x, y - 9, x + dx * .8, y + dy + 6, ORANGE, 1.5)
        s.text(x + dx, y + dy, f"{t['label']} {i}", ORANGE, bold=True, size=15)
    s.size(*p(3, -1.45), *p(4, -1.45))
    s.text(p(3.5, 0)[0], p(0, -1.45)[1] + 22, t['metre'], size=15)
    return s


def flowers(t, num):
    s = Sheet(700, 350)
    p = lawn(s, t, 74, 178, below=40)
    for q in MAP:
        s.dot(*p(*q[:2]), '#cfd3d8', 3)
    for i in (16, 42, 61, 57, 132, 119):
        x, y = p(*MAP[i - 1][:2])
        a, b, c, d = (11 * v for v in IRIS[i - 1])
        s.dot(x, y, INK, 4)
        left = min(x - a / 2, 690 - a)
        leaf(s, left, y - 6 - b / 2, a, b, SEPAL, .6)
        leaf(s, left, y + 8 + d / 2, c, d, PETAL, .75)
    for x, colour, word in ((250, SEPAL, t['sepal']), (350, PETAL, t['petal'])):
        s.rect(x, 328, 16, 14, colour, r=3, opacity=.7)
        s.text(x + 24, 341, word, at='start', size=15)
    return s


def ribbons(t, num):
    s = Sheet(700, 350)
    p = lawn(s, t, axes=False)
    s.line(*p(BORDER, -1.6), *p(BORDER, 1.55), INK, 2)
    s.text(p(BORDER, 0)[0], 18, t['string'], size=15)
    for k, kind in enumerate(KINDS):
        for i in kind:
            x, y = p(*MAP[i][:2])
            mark(s, k, x, y)
            if k and (MAP[i][0] > BORDER) != (k == 2):
                s.ring(x, y, 10, 10, INK, 1.6, '')
    for x, k in ((60, 0), (180, 1), (320, 2)):
        mark(s, k, x, 325, 5)
        s.text(x + 14, 330, NAMES[k], at='start', size=15)
    s.ring(470, 325, 10, 10, INK, 1.6, '')
    s.text(488, 330, t['wrong'], at='start', size=15)
    return s


def side(t, num):
    s, u = Sheet(700, 290), 150
    y0 = 150
    s.line(30, y0, 330, y0, ORANGE, 5)
    s.text(30, y0 + 24, t['sheet'], ORANGE, at='start', size=14)
    a, b = (240, y0 - .674 * u), (240 + .2 * u, y0 + .484 * u)
    for x, y in (a, b):
        s.line(x, y0, x, y, BLUE, 2, '5 4')
    s.line(*a, *b, INK, 2.5)
    for (x, y), i in ((a, 115), (b, 135)):
        s.dot(x, y, INK, 7)
        s.text(x - 14, y + 6, f"{t['label']} {i}", at='end', bold=True)
    s.text(40, 254, t['apart'], ORANGE, at='start', bold=True, size=15)
    s.text(40, 278, t['real'], at='start', bold=True, size=15)
    for i, y in ((115, 74), (135, 214)):
        v = IRIS[i - 1]
        a, b, c, d = (18 * x for x in v)
        s.text(385, y - 38, f"{t['label']} {i}", at='start', bold=True, size=15)
        leaf(s, 385, y, a, b, SEPAL, .6)
        leaf(s, 520, y, c, d, PETAL, .75)
        s.line(636, y - d / 2, 636, y + d / 2, INK, 3)
        s.text(646, y + 5, num(v[3]), at='start', bold=True)
    s.text(585, 144, t['wide'], size=14)
    return s


def units(t, num):
    s = Sheet(700, 330)
    for k, (points, share, u) in enumerate(((MAP, SHARE, 28), (EVEN[0], EVEN[2], 32), (MILLI[0], MILLI[2], 8.4))):
        mid = 120 + 230 * k
        xs, ys = [q[0] for q in points], [q[1] for q in points]
        p = Plane(mid - u * (min(xs) + max(xs)) / 2, 140 + u * (min(ys) + max(ys)) / 2, u)
        s.rect(mid - 110, 40, 220, 204, '#fff', GREY, 1.2)
        s.text(mid, 26, t['maps'][k], bold=True, size=15)
        for j, kind in enumerate(KINDS):
            for i in kind:
                mark(s, j, *p(*points[i][:2]), 2.8)
        s.text(mid, 268, f"{num(100 * share[0], 1)}  +  {num(100 * share[1], 1)}  %", size=15)
    for x, k in ((190, 0), (310, 1), (450, 2)):
        mark(s, k, x, 305, 5)
        s.text(x + 14, 310, NAMES[k], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((scissors, nameless, flowers, ribbons, side, units, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
