"""The eight pictures of N2 13.5: fields with one fence, strips from a wall, five corners, the rim, and the wheel that slides, drawn from sums.py."""
import sys
from math import hypot, sqrt
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
from fields import EARTH, GRASS, WATER, walk
from sheet import BLUE, GREY, INK, ORANGE, Plane, Sheet, both
from sums import ARM, FENCED, FIELD, RIM, books

TEXT = {
    'en': dict(
        fence='fence', area='area', wall='wall, x = 0', up='up: x dy is added', down='down: taken away', left='left: the strip inside', sum='sum: 20', cranes='cranes', km='55 km²',
        push=['straight on', 'sideways', 'slanting'], counts='counts', ruler='ruler', elbow='elbow', stick='stick, 10 cm', pointer='pointer with wheel', along='1 along the stick', turned='a quarter turn: the wind', rise='y/10 up', west='y/10 west',
        road=[('One fence, three fields', 'areas 9, 16 and 25'), ('A wind of curl 1', 'its round is the area'), ('Five corners', 'middle of x times rise'),
              ('Shoelaces', 'from the corners alone'), ('The boot', 'no print when it slides'), ('The wheel', 'a tenth of the area')],
        titles=['Three rectangles of 9 by 1, 8 by 2 and 5 by 5, each with a fence of 20',
                'A field with five corners and a wall at x = 0. Left the strip from the wall to the eastern fence, in the middle the part up to the western fence, right the strip inside',
                'The field with five corners on a grid. At the sides stand 0, 13 and a half, 7, minus 1 and a half, and 1',
                'The same field cut into three triangles from the corner (0, 0), with the areas 6, 9 and a half, and 4 and a half',
                'Eight stones joined by straight lines on a grid of kilometres, with two cranes in the middle',
                'A wheel seen from above and three pushes: straight on counts 5, sideways 0, slanting 3',
                'A stick of length 10. Its elbow lies on a ruler, its pointer on the edge of the field with five corners, at the height y. Below, a step of 1 along the stick that goes up by y/10, and the same step turned, which goes west by y/10',
                'Six steps: one fence, a wind of curl one, five corners, shoelaces, the boot, the wheel']),
    'vi': dict(
        fence='hàng rào', area='diện tích', wall='tường, x = 0', up='đi lên: cộng x dy', down='đi xuống: trừ bớt', left='còn lại: dải bên trong', sum='tổng: 20', cranes='sếu', km='55 km²',
        push=['đẩy thẳng', 'đẩy ngang', 'đẩy chéo'], counts='đếm được', ruler='thước', elbow='khuỷu', stick='que, 10 cm', pointer='đầu dò và bánh xe', along='đi 1 dọc theo que', turned='xoay một phần tư vòng: gió', rise='lên y/10', west='sang tây y/10',
        road=[('Ba thửa, rào dài 20', 'diện tích 9, 16 và 25'), ('Gió có rot bằng 1', 'số của vòng là diện tích'), ('Năm góc', 'x giữa nhân độ tăng của y'),
              ('Buộc dây giày', 'chỉ cần tọa độ các góc'), ('Chiếc ủng', 'trượt ngang thì không có dấu'), ('Bánh xe', 'một phần mười diện tích')],
        titles=['Ba hình chữ nhật 9 nhân 1, 8 nhân 2 và 5 nhân 5, hình nào cũng có hàng rào dài 20',
                'Thửa ruộng năm góc và bức tường x = 0. Bên trái là dải từ tường đến rào phía đông, ở giữa là phần từ tường đến rào phía tây, bên phải là dải nằm trong ruộng',
                'Thửa ruộng năm góc trên lưới ô vuông. Ở các cạnh ghi 0, 13 rưỡi, 7, trừ 1 rưỡi và 1',
                'Cũng thửa ruộng ấy chia thành ba tam giác từ góc (0; 0), diện tích 6, 9 rưỡi và 4 rưỡi',
                'Tám tảng đá nối với nhau bằng đoạn thẳng trên lưới ki lô mét, ở giữa có hai con sếu',
                'Bánh xe nhìn từ trên xuống và ba lần đẩy: đẩy thẳng đếm được 5, đẩy ngang 0, đẩy chéo 3',
                'Một cái que dài 10. Khuỷu nằm trên thước, đầu dò nằm trên bờ của thửa ruộng năm góc, ở độ cao y. Bên dưới là một bước dài 1 dọc theo que, lên được y/10, và cũng bước ấy sau khi xoay, sang tây y/10',
                'Sáu bước: ba ruộng một độ dài rào, gió có rot bằng 1, năm góc, buộc dây giày, chiếc ủng, bánh xe']),
}


def first(t, num):
    s = Sheet(700, 250)
    for (w, h), x0 in zip(FENCED, (24, 284, 524), strict=True):
        p = Plane(x0, 166, 26 if w > 5 else 28)
        u = 26 if w > 5 else 28
        for i in range(w):
            for j in range(h):
                (x, y) = p(i, j + 1)
                s.rect(x, y, u, u, GRASS, '#b9cba6', 1)
        (x, y) = p(0, h)
        s.rect(x, y, w * u, h * u, 'none', BLUE, 3.5)
        m = x0 + w * u / 2
        s.text(m, 196, f"{t['fence']}: {num(20)}", size=15)
        s.text(m, 220, f"{t['area']}: {num(w * h)}", bold=True)
    return s


def second(t, num):
    s = Sheet(700, 270)
    # the strip between y = 3.1 and y = 3.6: the eastern fence runs from (5, 3) to (2, 5), the western one from (2, 5) to (-1, 2); the field is moved to the east by 2
    low, high, move = 3.1, 3.6, 2
    east = [(5 - 1.5 * (y - 3) + move, y) for y in (low, high)]
    west = [(y - 3 + move, y) for y in (low, high)]
    for k, x0 in enumerate((34, 264, 494)):
        p = Plane(x0, 206, 26)
        s.poly([p(x + move, y) for x, y in FIELD], fill=GRASS, stroke=GREY, width=1.5)
        s.line(*p(0, -.4), *p(0, 6), '#8a5a2b', 5)
        strip = [[(0, low), east[0], east[1], (0, high)], [(0, low), west[0], west[1], (0, high)], [west[0], east[0], east[1], west[1]]][k]
        s.poly([p(*c) for c in strip], fill=(BLUE, ORANGE, '#4d7c5a')[k], opacity=.75)
        if k == 0:
            s.arrow(*p(*east[0]), *p(east[1][0] - .15, east[1][1] + .1), INK, 3, head=10)
        if k == 1:
            s.arrow(*p(*west[1]), *p(west[0][0] - .1, west[0][1] - .1), INK, 3, head=10)
        s.text(x0 + 91, 244, t[('up', 'down', 'left')[k]], size=15)
    s.text(44, 46, t['wall'], at='start', size=14)
    return s


def grid_field(s, num):
    return s.plane(150, 350, 58, (-1, 6), (0, 5), num=num, names=('x', 'y'))


def half(v, num):
    w = abs(v)
    whole = int(w)
    words = (str(whole) if whole else '') + ('½' if w != whole else '')
    return ('−' if v < 0 else '+' if v > 0 else '') + (words or '0')


def third(t, num):
    s = Sheet(700, 400)
    p = grid_field(s, num)
    s.poly([p(*c) for c in FIELD], fill=GRASS, opacity=.8)
    walk(s, [p(*c) for c in FIELD], BLUE, 3.5)
    for (_, _, v), (x, y), at in zip(books(FIELD), ((2, .18), (4.3, 1.6), (3.35, 3.65), (.75, 3.25), (-.3, 1.05)), ('middle', 'end', 'end', 'start', 'start'), strict=True):
        s.text(*p(x, y), half(v, num), at=at, bold=True, size=18)
    for c in FIELD:
        s.dot(*p(*c), INK, 4.5)
    s.text(560, 200, t['sum'], at='start', bold=True, size=18)
    return s


def fourth(t, num):
    s = Sheet(700, 400)
    p = grid_field(s, num)
    for k, (c, d) in enumerate(zip(FIELD[1:4], FIELD[2:], strict=True)):
        s.poly([p(0, 0), p(*c), p(*d)], fill=(WATER, GRASS, EARTH)[k], stroke=INK, width=1.5)
    walk(s, [p(*c) for c in FIELD], BLUE, 3.5)
    for x, y, v in ((3.05, .85, 6), (2.45, 2.55, 9.5), (.4, 2.5, 4.5)):
        s.text(*p(x, y), half(v, num)[1:], bold=True, size=18)
    s.text(560, 200, t['sum'], at='start', bold=True, size=18)
    return s


def crane(s, x, y, look=1):
    """A crane on two long legs."""
    s.line(x, y, x - 2, y - 22, INK, 1.6)
    s.line(x + 5, y, x + 3, y - 22, INK, 1.6)
    s.add(f'<ellipse cx="{x}" cy="{y - 28}" rx="14" ry="7" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
    s.poly([(x - 10 * look, y - 31), (x - 25 * look, y - 22), (x - 12 * look, y - 24)], fill=INK)
    s.curve([(x + 11 * look, y - 31), (x + 19 * look, y - 42), (x + 15 * look, y - 54), (x + 19 * look, y - 62)], INK, 2.5)
    s.dot(x + 20 * look, y - 63, '#c0392b', 3.5)
    s.line(x + 22 * look, y - 62, x + 33 * look, y - 59, INK, 1.8)


def fifth(t, num):
    s = Sheet(700, 445)
    p = s.plane(130, 408, 40, (0, 10), (0, 9), num=num, names=('x', 'y'))
    s.poly([p(*c) for c in RIM], fill=GRASS, opacity=.8)
    walk(s, [p(*c) for c in RIM], BLUE, 3)
    for c in RIM:
        x, y = p(*c)
        s.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="9" ry="7" fill="#b8b2a7" stroke="{INK}" stroke-width="1.5"/>')
    crane(s, *p(3.6, 3.6))
    crane(s, *p(5.9, 4.2), look=-1)
    s.text(590, 200, t['km'], at='start', bold=True, size=18)
    return s


def top_wheel(s, x, y):
    """The wheel seen from above: it can roll up and down the sheet."""
    s.rect(x - 7, y - 24, 14, 48, '#555', INK, 1.5, r=5)
    for d in (-16, -8, 0, 8, 16):
        s.line(x - 6, y + d, x + 6, y + d, '#ddd', 1.2)


def sixth(t, num):
    s = Sheet(700, 246)
    unit = 27
    for k, ((dx, dy), x0) in enumerate((((0, 5), 120), ((5, 0), 290), ((4, 3), 520))):
        y0 = 156
        if k == 2:
            s.line(x0, y0, x0, y0 - 3 * unit, BLUE, 7)
            s.line(x0, y0 - 3 * unit, x0 + 4 * unit, y0 - 3 * unit, GREY, 1.5, '6 5')
            s.text(x0 + 2 * unit, y0 - 3 * unit - 10, num(4), size=15)
            s.text(x0 - 14, y0 - 1.9 * unit, num(3), size=15, bold=True, at='end')
        if k == 0:
            s.line(x0, y0, x0, y0 - 5 * unit + 12, BLUE, 7)
        top_wheel(s, x0, y0)
        s.arrow(x0, y0, x0 + dx * unit, y0 - dy * unit, ORANGE, 3)
        m = x0 + (67 if k == 1 else 54 if k == 2 else 0)
        s.text(m, 208, t['push'][k])
        s.text(m, 230, f"{t['counts']} {num((5, 0, 3)[k])}", bold=True)
    return s


def seventh(t, num):
    s = Sheet(700, 452)
    p = Plane(410, 222, 36)
    s.rect(20, 222, 640, 18, '#f0e2b8', INK, 1.2)
    for k in range(-10, 7):
        s.line(p(k, 0)[0], 222, p(k, 0)[0], 228, INK, 1)
    s.text(600, 264, t['ruler'], size=15)
    s.poly([p(*c) for c in FIELD], fill=GRASS)
    walk(s, [p(*c) for c in FIELD], BLUE, 3)
    for (x, y), strong in (((4.5, 1.5), False), ((2.9, 4.4), True)):
        e = (x - sqrt(ARM * ARM - y * y), 0)
        a, b = p(*e), p(x, y)
        s.line(*a, *b, '#8a5a2b' if strong else '#cdb79b', 5 if strong else 3, '' if strong else '9 6')
        n = hypot(b[0] - a[0], b[1] - a[1])
        c, d = (b[0] - a[0]) / n, (b[1] - a[1]) / n
        s.dot(*a, INK if strong else GREY, 7 if strong else 5)
        if strong:
            s.line(*b, b[0], 222, INK, 2, '4 4')
            s.poly([(b[0], 210), (b[0] - 12, 210), (b[0] - 12, 222)], stroke=INK, width=1.5, closed=False)
            s.text(b[0] + 10, 150, 'y', at='start', bold=True)
            s.poly([(b[0] + i * 5 * c + j * 15 * d, b[1] + i * 5 * d - j * 15 * c) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))], fill='#555', stroke=INK, width=1)
            s.arrow(b[0] + 18 * d, b[1] - 18 * c, b[0] + 46 * d, b[1] - 46 * c, ORANGE, 3)
            s.arrow(b[0] - 18 * d, b[1] + 18 * c, b[0] - 46 * d, b[1] + 46 * c, ORANGE, 3)
            s.text((a[0] + b[0]) / 2 - 14, (a[1] + b[1]) / 2 - 16, t['stick'], at='end')
            s.text(a[0], 264, t['elbow'], size=15)
            s.text(b[0] + 30, b[1] - 20, t['pointer'], at='start', size=15)
    # one step of length 1 along the stick, and the same step after a quarter turn to the left
    up, east, k = 4.4 / ARM, sqrt(1 - (4.4 / ARM) ** 2), 120
    x, y = 90, 404
    s.line(x, y, x + k * east, y, GREY, 2)
    s.line(x + k * east, y, x + k * east, y - k * up, '#4d7c5a', 3)
    s.arrow(x, y, x + k * east, y - k * up, '#8a5a2b', 4)
    s.text(x + k * east + 10, y - k * up / 2 + 5, t['rise'], at='start', size=15)
    s.text(x + k / 2, 438, t['along'], bold=True, size=15)
    x = 480
    s.line(x, y, x, y - k * east, GREY, 2)
    s.line(x, y - k * east, x - k * up, y - k * east, '#4d7c5a', 3)
    s.arrow(x, y, x - k * up, y - k * east, ORANGE, 4)
    s.text(x - k * up - 12, y - k * east + 5, t['west'], at='end', size=15)
    s.text(x, 438, t['turned'], bold=True, size=15)
    return s


def eighth(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


PICTURES = (first, second, third, fourth, fifth, sixth, seventh, eighth)


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
