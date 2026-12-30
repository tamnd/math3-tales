"""The five pictures of the workshop of A1 7. The first and the third stand where the plays are in the web book."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import CX, CY, FIELD, LAST, PONDS, R, cells, det, send

GRASS, STRAW, WATER, RED = '#7fa65a', '#e3bd62', '#8fb8d8', '#b8442f'
TEXT = {
    'en': dict(area='area', still='the same area', edge='20 hands', height='height', push='push', gate='gate 5', before='80 square hands', after='400 square hands', small='2 or 3 rows', easy='add all products, or ad − bc', zeros='a row or column with many 0', expand='expand along it',
               large='many rows, few 0', elim='elimination', chain='a product of known gates', times='multiply the numbers', what='The matrix', do='A good way', turned='turned', same='the same direction', into='before', out='after',
               titles=['A leaning field with the sides (3, 1) and (1, 2) on squared paper', 'A pack of cards is pushed and keeps its area. A frame of straws leans from the height 6 to 3 and 0',
                       'A round pond on a square board, and the ellipse that it becomes', 'Four kinds of matrices and a good way to find the determinant of each', 'Four arrows before and after the gate with the rows (2, 1) and (1, 2)']),
    'vi': dict(area='diện tích', still='diện tích vẫn thế', edge='20 gang', height='cao', push='đẩy', gate='cổng số 5', before='80 gang vuông', after='400 gang vuông', small='2 hoặc 3 hàng', easy='cộng đủ các tích, hoặc ad − bc', zeros='một hàng hay cột nhiều số 0', expand='khai triển theo hàng, cột ấy',
               large='nhiều hàng, ít số 0', elim='phép khử', chain='tích của những cổng đã biết', times='nhân các con số', what='Ma trận', do='Cách nên dùng', turned='bị xoay', same='vẫn hướng cũ', into='trước khi qua cổng', out='sau khi qua cổng',
               titles=['Thửa ruộng nghiêng có hai cạnh (3, 1) và (1, 2) trên giấy kẻ ô', 'Cỗ bài bị đẩy mà diện tích vẫn thế. Khung ống hút nghiêng dần từ độ cao 6 xuống 3 và 0',
                       'Cái ao tròn trên tấm ván vuông, và hình elip sau khi qua cổng', 'Bốn loại ma trận và cách nên dùng để tìm định thức của từng loại', 'Bốn mũi tên trước và sau cánh cổng có hai hàng (2, 1) và (1, 2)']),
}


def field(t, num):
    s = Sheet(700, 270)
    at = s.plane(220, 235, 52, (0, 5), (0, 4), num=num)
    u, v = zip(*FIELD, strict=True)
    s.poly([at(0, 0), at(*u), at(u[0] + v[0], u[1] + v[1]), at(*v)], GRASS, INK, 1.4, .4)
    s.arrow(*at(0, 0), *at(*u), BLUE, 5, head=13)
    s.arrow(*at(0, 0), *at(*v), ORANGE, 5, head=13)
    s.text(*at(2, 1.4), '?', INK, bold=True, size=30)
    return s


def kitchen(t, num):
    s, n, w, h = Sheet(700, 370), 12, 150, 9
    for x0, lean in ((90, 0), (390, 7)):
        for i in range(n):
            s.rect(x0 + lean * i, 150 - h * (i + 1), w, h, '#fbf5e4' if i % 2 else '#f0d9d2', INK, 1, 1)
        s.line(x0 + lean * (n - 1) + w if lean else x0 + w, 150 - h * n, x0 + w, 150, RED, 3)
        s.text(x0 + w / 2 + (38 if lean else 0), 180, t['area'] if not lean else t['still'], size=16)
    s.arrow(275, 100, 345, 100, INK, 3, head=12)
    s.text(310, 86, t['push'], size=16)
    k, y0 = 14, 330
    for x0, height, area in ((30, 6, 60), (225, 3, 30), (450, 0, 0)):
        run = (36 - height ** 2) ** .5
        p = [(x0, y0), (x0 + 10 * k, y0), (x0 + (10 + run) * k, y0 - height * k), (x0 + run * k, y0 - height * k)]
        if height:
            s.poly(p, GRASS, None, 0, .3)
        for i in range(4):
            (a, b), (c, d) = p[i], p[(i + 1) % 4]
            off = -5 if not height and i in (2, 3) else 0
            s.line(a, b + off, c, d + off, STRAW if i % 2 == 0 else ORANGE, 7)
        s.text(x0 + (5 + run / 2) * k if height else x0 + 8 * k, 360, f"{t['height']} {height}, {t['area']} {area}", size=16)
    return s


def pond(t, num):
    s, m = Sheet(700, 330), PONDS[0]
    for x0, y0, k, f in ((40, 270, 150, lambda x, y: (x, y)), (330, 270, 78, lambda x, y: send(m, x, y))):
        def at(x, y, x0=x0, y0=y0, k=k, f=f):
            u, v = f(x, y)
            return x0 + k * u, y0 - k * v
        s.poly([at(0, 0), at(1, 0), at(1, 1), at(0, 1)], '#eef4e0', INK, 1.5, 1)
        for a, b, whole in cells(20):
            s.poly([at(a / 20, b / 20), at((a + 1) / 20, b / 20), at((a + 1) / 20, (b + 1) / 20), at(a / 20, (b + 1) / 20)], WATER, INK, .5, .95 if whole else .3)
        s.poly([at(CX + R * cos(i * pi / 40), CY + R * sin(i * pi / 40)) for i in range(80)], 'none', '#123a6b', 2.6, 1)
        s.arrow(*at(0, 0), *at(1, 0), BLUE, 4, head=11)
        s.arrow(*at(0, 0), *at(0, 1), ORANGE, 4, head=11)
    s.arrow(222, 195, 290, 195, INK, 3, head=12)
    s.text(256, 180, t['gate'], size=16)
    s.text(115, 289, t['edge'], BLUE, size=14)
    s.text(115, 312, t['before'], size=16)
    s.text(490, 312, t['after'], size=16)
    return s


def ways(t, num):
    s = Sheet(700, 250)
    s.text(180, 28, t['what'], bold=True, size=17)
    s.text(520, 28, t['do'], bold=True, size=17)
    for i, (a, b, fill) in enumerate(((t['small'], t['easy'], STRAW), (t['zeros'], t['expand'], WATER), (t['large'], t['elim'], GRASS), (t['chain'], t['times'], ORANGE))):
        y = 44 + 51 * i
        s.rect(30, y, 300, 38, fill, INK, 1.2, 8, .3)
        s.text(180, y + 25, a, size=16)
        s.arrow(338, y + 19, 372, y + 19, INK, 2.4, head=10)
        s.rect(380, y, 290, 38, '#fbf5e4', INK, 1.2, 8, 1)
        s.text(525, y + 25, b, size=16)
    return s


def last(t, num):
    s = Sheet(700, 330)
    colours, arrows = (BLUE, ORANGE, GREY, RED), ((1, 0), (0, 1), (2, 1), (1, 1))
    left = s.plane(60, 285, 46, (0, 3), (0, 3), num=num)
    right = s.plane(330, 285, 46, (0, 6), (0, 5), num=num)
    for v, colour in zip(arrows, colours, strict=True):
        w = send(LAST, *v)
        s.arrow(*left(0, 0), *left(*v), colour, 4.5, head=12)
        s.arrow(*right(0, 0), *right(*w), colour, 4.5, head=12)
    s.arrow(228, 200, 290, 200, INK, 3, head=12)
    s.text(130, 40, t['into'], bold=True, size=17)
    s.text(440, 40, t['out'], bold=True, size=17)
    s.text(right(3, 3)[0] + 6, right(3, 3)[1] - 12, t['same'], RED, at='end', size=16, bold=True)
    return s


def draw(lang, t, num):
    assert det(FIELD) == 5
    for n, (picture, title) in enumerate(zip((field, kitchen, pond, ways, last), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
