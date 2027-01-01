"""The pictures of A2 2.4: the dials behind the curtains, two ways to one number, the scale, the book, the ramp."""
from math import cos, radians, sin

from kit import person
from sheet import BLUE, INK, ORANGE, PALE, SAND, Plane, Sheet, both
from sums import BUCKET, MOMENTS, RAMP, SPRING, TRUE, add, steps

STOKER, CLOTH = ('clara', dict(coat='#8a3b2a', hair='#5b5b5b')), '#b9b4ab'
TEXT = {
    'en': dict(cols=('no curtain', 'the first curtain', 'both curtains'), moment='moment', bare='the three dials', one='behind the first curtain',
               two='one number', stepone='forget U', steptwo='forget W/U', direct='forget W', hour='hour', scale='the scale shows',
               rows=('true', 'bucket', 'bucket and spring'), steps='steps', space='in space', above='from above', spine='the spine U', point='U is the point 0',
               ramp='ramp U', floor='floor W', height='height', line='level line',
               road=[('Two curtains', '3, then 2, then 1'), ('Third theorem', 'forget in steps'), ('Condition', 'U lies in W'),
                     ('The book', 'pages become lines'), ('The ramp', 'level lines and layers'), ('One method', 'map, kernel, image')],
               titles=['The three dials at three moments: bare, behind the first curtain, and behind both curtains, where only 7 is left',
                       'A triangle: from V to V/U and on to V/W, and straight from V to V/W, with the example (5, 4, 7), (4, 7), 7',
                       'What the scale shows in four hours: the true weights, with a bucket, and with a bucket and a tired spring',
                       'Three planes through the spine U in space, and the same planes from above as three lines through 0',
                       'A ramp and the level layers of steam. Each layer meets the ramp in one line across the ramp',
                       'Six steps from two curtains to one method']),
    'vi': dict(cols=('không che', 'màn thứ nhất', 'cả hai màn'), moment='lần ghi', bare='ba mặt số', one='sau màn thứ nhất',
               two='một con số', stepone='quên U', steptwo='quên W/U', direct='quên W', hour='giờ', scale='cân chỉ',
               rows=('cân đúng', 'có cái xô', 'cái xô và lò xo'), steps='mức tăng', space='trong không gian', above='nhìn từ trên', spine='gáy sách U', point='U là điểm 0',
               ramp='dốc U', floor='sàn W', height='độ cao', line='đường ngang',
               road=[('Hai lớp màn', '3, rồi 2, rồi 1'), ('Định lý thứ ba', 'quên từng bước'), ('Điều kiện', 'U nằm trong W'),
                     ('Cuốn sách', 'tờ giấy thành đường'), ('Con dốc', 'đường ngang và tầng'), ('Một cách làm', 'ánh xạ, hạt nhân, ảnh')],
               titles=['Ba mặt số trong ba lần ghi: không che, sau màn thứ nhất, và sau cả hai màn, khi chỉ còn số 7',
                       'Hình tam giác: từ V tới V/U rồi tới V/W, và đi thẳng từ V tới V/W, với ví dụ (5, 4, 7), (4, 7), 7',
                       'Số cân trong bốn giờ: cân đúng, có cái xô, và có cả cái xô lẫn lò xo mỏi',
                       'Ba mặt phẳng qua gáy sách U trong không gian, và cũng ba mặt phẳng ấy nhìn từ trên, thành ba đường thẳng qua 0',
                       'Con dốc và các tầng hơi nước nằm ngang. Mỗi tầng gặp dốc theo một đường vắt ngang dốc',
                       'Sáu bước từ hai lớp màn đến một cách làm']),
}


def curtains(t, num):
    s = Sheet(700, 384)
    for k, head in enumerate(t['cols']):
        s.text(196 + 202 * k, 26, head, size=17, bold=True)
    for j, v in enumerate(MOMENTS):
        y = 88 + 112 * j
        s.text(14, y + 6, f"{t['moment']} {j + 1}", at='start', size=16)
        for k in range(3):
            x0 = 102 + 202 * k
            s.rect(x0, y - 46, 188, 100, SAND, INK, 1.4, r=8)
            for i, a in enumerate(v):
                x = x0 + 36 + 58 * i
                if i < k:
                    s.path(f'M{x - 26} {y - 40} H{x + 26} V{y + 44} q-6.5 7 -13 0 q-6.5 -7 -13 0 q-6.5 7 -13 0 q-6.5 -7 -13 0 Z', CLOTH, INK, 1.2)
                    for d in (-13, 0, 13):
                        s.line(x + d, y - 36, x + d, y + 40, '#9b958b', 1.2)
                    continue
                s.dot(x, y - 10, '#fff', 24)
                s.ring(x, y - 10, 24, colour=INK, width=1.6, dash='')
                w = radians(225 - 27 * a)
                moved = j and MOMENTS[j - 1][i] != a
                s.arrow(x, y - 10, x + 20 * cos(w), y - 10 - 20 * sin(w), ORANGE if moved else INK, 2.6, head=8)
                s.text(x, y + 39, a, size=18, bold=True)
    return s


def ways(t, num):
    s = Sheet(700, 330)
    for x, y, head, small, ex, fill in ((30, 180, 'V', t['bare'], '(5, 4, 7)', SAND), (250, 24, 'V/U', t['one'], '(4, 7)', '#e8eff8'), (490, 180, 'V/W', t['two'], '7', '#fbeadb')):
        s.rect(x, y, 200, 104, fill, INK, 1.8, r=8)
        s.text(x + 100, y + 32, head, size=20, bold=True)
        s.text(x + 100, y + 58, small, size=15)
        s.text(x + 100, y + 86, ex, size=18)
    s.arrow(130, 174, 244, 90, BLUE, 3)
    s.text(172, 116, t['stepone'], at='end', size=16, bold=True)
    s.arrow(456, 90, 586, 174, BLUE, 3)
    s.text(538, 116, t['steptwo'], at='start', size=16, bold=True)
    s.arrow(236, 232, 482, 232, ORANGE, 3)
    s.text(359, 262, t['direct'], size=16, bold=True)
    return s


def scale(t, num):
    s, p = Sheet(700, 400), Plane(110, 340, 92, 21)
    for y in range(0, 15, 2):
        s.line(*p(0, y), *p(3.2, y), PALE, 1)
        s.text(p(0, y)[0] - 14, p(0, y)[1] + 5, y, at='end', size=15)
    s.text(110, 24, t['scale'], size=16)
    for x in range(4):
        s.text(p(x, 0)[0], p(0, 0)[1] + 28, f"{t['hour']} {x + 1}", size=15)
    b = add(TRUE, BUCKET)
    for row, word, colour, dash in zip((TRUE, b, add(b, SPRING)), t['rows'], (INK, BLUE, ORANGE), ('', '9 5', '3 4'), strict=True):
        pts = [p(x, y) for x, y in enumerate(row)]
        for a, c in zip(pts, pts[1:], strict=False):
            s.line(*a, *c, colour, 2.6, dash)
        for q in pts:
            s.dot(*q, colour, 6)
        s.text(pts[-1][0] + 18, pts[-1][1] - 3, word, at='start', size=16, bold=True)
        s.text(pts[-1][0] + 18, pts[-1][1] + 17, f"{t['steps']} " + ', '.join(map(str, steps(row))), at='start', size=15)
    return s


def book(t, num):
    s = Sheet(700, 400)
    u, ox, oy, h = 62, 190, 330, 3.2

    def q(x, y, z):   # x is the height along the spine, y goes to the right, z goes back
        return ox + u * (y + .42 * z), oy - u * (.86 * x + .36 * z)

    halves = [((-1, 1), '#cfe0f2'), ((1, 1), '#fbd9b8'), ((-1, 0), '#ddd6c6'), ((1, 0), '#ddd6c6'), ((-1, -1), '#fbd9b8'), ((1, -1), '#cfe0f2')]
    for (y, z), fill in halves:
        r = 2 if z == 0 else 1.55
        s.poly([q(0, 0, 0), q(0, r * y, r * z), q(h, r * y, r * z), q(h, 0, 0)], fill, INK, 1.3, .82)
    s.line(*q(0, 0, 0), *q(h + .85, 0, 0), INK, 5)
    s.text(q(h + .85, 0, 0)[0], q(h + .85, 0, 0)[1] - 12, t['spine'], size=16, bold=True)
    s.text(190, 26, t['space'], size=17, bold=True)
    s.text(q(0, 2, 0)[0] - 22, q(0, 2, 0)[1] + 20, 'z = 0', at='middle', size=16)
    s.text(q(0, -1.55, -1.55)[0] + 26, q(0, -1.55, -1.55)[1] + 20, 'y = z', at='middle', size=16)
    s.text(q(0, 1.55, -1.55)[0], q(0, 1.55, -1.55)[1] + 20, 'y = \u2212z', at='middle', size=16)
    for (a, b), name, dx, dy in (((0, -44), 'x', 11, 2), ((44, 0), 'y', 10, 5), ((24, -21), 'z', 9, -2)):   # the three directions
        s.arrow(338, 346, 338 + a, 346 + b, INK, 1.6, head=8)
        s.text(338 + a + dx, 346 + b + dy, name, size=16, italic=True)
    p = Plane(540, 200, 62)
    s.text(540, 26, t['above'], size=17, bold=True)
    s.arrow(*p(0, -1.9), *p(0, 2.1), INK, 1.4, head=8)
    s.arrow(*p(-2.1, 0), *p(2.35, 0), INK, 1.4, head=8)
    s.text(p(0, 2.1)[0] - 14, p(0, 2.1)[1] + 10, 'z', size=16, italic=True)
    s.text(p(2.35, 0)[0] - 2, p(0, 0)[1] + 20, 'y', size=16, italic=True)
    for (y, z), c, w in (((1.6, 1.6), ORANGE, 4), ((-1.6, 1.6), BLUE, 4), ((2, 0), '#a39a84', 5)):
        s.line(*p(-y, -z), *p(y, z), c, w)
    s.dot(*p(0, 0), INK, 9)
    s.text(p(2, 0)[0] - 4, p(0, 0)[1] - 12, 'z = 0', size=16)
    s.text(p(1.6, 1.6)[0] - 28, p(1.6, 1.6)[1] + 2, 'y = z', at='end', size=16)
    s.text(p(1.6, -1.6)[0] - 28, p(1.6, -1.6)[1] + 4, 'y = \u2212z', at='end', size=16)
    s.text(540, 366, t['point'], size=16, bold=True)
    return s


def ramp(t, num):
    s = Sheet(700, 440)
    u, ox, oy, deep = 78, 60, 390, 6

    def q(x, y, z):   # x along the ramp, y across it and back, z up
        return ox + u * (x + .36 * y), oy - u * (.9 * z + .2 * y)

    def level(z, a, b, fill, opacity):
        s.poly([q(a, 0, z), q(b, 0, z), q(b, deep, z), q(a, deep, z)], fill, '#9fb4c9', 1, opacity)

    s.poly([q(0, 0, 0), q(4.6, 0, 0), q(4.6, deep, 0), q(0, deep, 0)], '#e9e3d4', INK, 1.4)
    for z in (1, 2, 3):
        level(z, z, 4.6, '#dbe7f3', .75)
    s.poly([q(0, 0, 0), q(3.5, 0, 3.5), q(3.5, deep, 3.5), q(0, deep, 0)], '#f6dcc0', INK, 1.6, .9)
    for z in (1, 2, 3):
        s.line(*q(z, 0, z), *q(z, deep, z), ORANGE, 4)
        s.text(q(4.6, deep, z)[0] + 10, q(4.6, deep, z)[1] + 8, f"{t['height']} {z}", at='start', size=16)
    s.line(*q(0, 0, 0), *q(0, deep, 0), ORANGE, 4)
    for v in RAMP:
        s.dot(*q(*v), INK, 7)
    for v, dx, dy, at in zip(RAMP, (-12, 16), (-8, 20), ('end', 'start'), strict=True):
        s.text(q(*v)[0] + dx, q(*v)[1] + dy, '(' + ', '.join(map(str, v)) + ')', at=at, size=16, bold=True)
    s.text(q(4.6, 0, 0)[0] - 10, q(0, .5, 0)[1] + 2, t['floor'], at='end', size=17, bold=True)
    x, y = q(3.5, 3, 3.5)
    s.text(x - 60, y - 18, t['ramp'], at='end', size=17, bold=True)
    s.add(person(STOKER, 652, 396, .8, -1))
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((curtains, ways, scale, book, ramp, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
