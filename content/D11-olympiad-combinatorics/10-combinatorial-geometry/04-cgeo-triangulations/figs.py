"""The eight pictures of D11 10.4. Rooms, strings, colours and lit places all come from sums.py."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import cat, person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import COMB, COMB_LAMPS, FIRST, LAMPS, ORDER, PAINT, ROOM, THIRDS, WAY, light, strings
from wall import HADRISK, LOOP

TEXT = {
    'en': dict(
        corners='lamps in {}, {}, {}, {}', marks='RBY', step=['one triangle', 'over the string 3, 5', 'over the string 2, 5'], clear='nothing in the way', push='corner 1 in the way',
        steps=[('Every third corner', 'dark spots are left'), ('Triangle', 'one lamp lights it'), ('Strings', 'ten triangles'), ('Three colours', 'in each triangle'), ('Rarest colour', 'at most four'), ('The comb', 'needs four')],
        titles=['The plan of a room with twelve numbered corners. A lamp in corner 4 lights a small part in the upper right. Hadrisk, Alice and Oliver stand below the plan',
                'The room three times, with lamps in every third corner. Each time a dark spot is left: between corners 2 and 5, along the wall from 12 to 1, and at corner 7',
                'The plan with nine red strings between the corners and ten triangles',
                'Two parts of the plan. Left: a string from corner 3 to corner 5 cuts off corner 4. Right: corner 1 lies in the triangle of 7, 8 and 9, and a string goes from 8 to 1',
                'The first three steps of the painting. First the triangle 3, 4, 5, then corner 2, then corner 6',
                'The plan with all corners painted in three colours. The lamps hang in the yellow corners 5, 7 and 9, and the whole room is lit',
                'A room like a comb with four teeth and twelve corners. Lamps in the corners 1, 4, 7 and 10 light everything. Each tooth is shaded',
                'Six boxes joined by arrows: every third corner, triangle, strings, three colours, rarest colour, the comb']),
    'vi': dict(
        corners='đèn ở {}, {}, {}, {}', marks='ĐXV', step=['một tam giác', 'qua sợi dây 3, 5', 'qua sợi dây 2, 5'], clear='không vướng gì', push='vướng góc 1',
        steps=[('Ba góc một ngọn', 'còn chỗ tối'), ('Tam giác', 'một đèn là đủ sáng'), ('Các sợi dây', 'mười tam giác'), ('Ba màu', 'trong mỗi tam giác'), ('Màu hiếm nhất', 'không quá bốn góc'), ('Cái lược', 'cần bốn đèn')],
        titles=['Bản vẽ gian phòng có mười hai góc được đánh số. Ngọn đèn ở góc 4 chỉ soi sáng một phần nhỏ phía trên bên phải. Bà Hadrisk, Alice và Oliver đứng bên dưới bản vẽ',
                'Gian phòng vẽ ba lần, cứ ba góc có một ngọn đèn. Lần nào cũng còn chỗ tối: giữa góc 2 và góc 5, dọc tường từ góc 12 đến góc 1, và ở góc 7',
                'Bản vẽ với chín sợi dây đỏ nối các góc và mười tam giác',
                'Hai phần của bản vẽ. Bên trái: sợi dây từ góc 3 đến góc 5 cắt góc 4 ra. Bên phải: góc 1 nằm trong tam giác 7, 8, 9, và sợi dây đi từ 8 đến 1',
                'Ba bước sơn đầu tiên. Đầu tiên là tam giác 3, 4, 5, rồi góc 2, rồi góc 6',
                'Bản vẽ với mọi góc đã sơn ba màu. Đèn treo ở các góc vàng 5, 7 và 9, cả phòng đều sáng',
                'Gian phòng hình cái lược có bốn răng và mười hai góc. Đèn ở các góc 1, 4, 7 và 10 soi sáng mọi chỗ. Mỗi răng được tô màu',
                'Sáu ô nối bằng mũi tên: cứ ba góc một ngọn, tam giác, các sợi dây, ba màu, màu có ít góc nhất, cái lược']),
}
DARK, LIT, WALLS = '#77736b', '#fff1bd', '#3b3935'
SHADE = ['#c0392b', BLUE, '#e0a800']
# where the number of each corner stands, in points from the corner
OUT = {1: (2, -14), 2: (24, 18), 3: (-4, 20), 4: (17, -3), 5: (-3, -13), 6: (-8, -11), 7: (-17, 5), 8: (-14, 15), 9: (4, 21), 10: (16, 12), 11: (17, -2), 12: (-15, -10)}
SMALL = {1: (3, -12), 2: (16, 18), 3: (-10, 17), 4: (-2, -11), 5: (-2, -12), 6: (-2, -11), 7: (-14, 5), 8: (-6, 18), 9: (4, 19), 10: (4, 18), 11: (-2, -11), 12: (14, 12)}


class Plan:
    """The room, or another polygon, on a sheet."""

    def __init__(self, s, x0, y0, unit, room=ROOM, fill=SAND, width=4):
        self.s, self.x0, self.y0, self.u, self.room = s, x0, y0, unit, room
        self.fill, self.width = fill, width
        s.poly([self(p) for p in room], fill=fill)

    def __call__(self, p):
        x, y = self.room[p - 1] if isinstance(p, int) else p
        return self.x0 + x * self.u, self.y0 - y * self.u

    def grid(self, cols, rows, colour='#dcd5c4'):
        for i in range(cols + 1):
            self.s.line(self.x0 + i * self.u, self.y0, self.x0 + i * self.u, self.y0 - rows * self.u, colour, 1)
        for j in range(rows + 1):
            self.s.line(self.x0, self.y0 - j * self.u, self.x0 + cols * self.u, self.y0 - j * self.u, colour, 1)

    def light(self, lamps):
        for k in lamps:
            shape = [self(p) for p in light(self.room, k - 1)]
            self.s.poly(shape, fill=LIT, stroke=LIT, width=.6)

    def walls(self):
        self.s.poly([self(p) for p in self.room], fill='none', stroke=WALLS, width=self.width)

    def numbers(self, size=16, scale=1, names=range(1, 13), out=OUT):
        for k in names:
            x, y = self(k)
            dx, dy = out[k]
            self.s.text(x + dx * scale, y + dy * scale, k, INK, size=size, bold=True)

    def lamp(self, k, r=7):
        x, y = self(k)
        for a, b in ((0, 1), (1, 0), (.7, .7), (.7, -.7)):
            self.s.line(x - 1.9 * r * a, y - 1.9 * r * b, x + 1.9 * r * a, y + 1.9 * r * b, ORANGE, 2)
        self.s.dot(x, y, '#ffd34d', r)
        self.s.ring(x, y, r, colour=INK, width=1.5, dash='')

    def string(self, a, b, width=3, dash=''):
        self.s.line(*self(a), *self(b), LOOP, width, dash)

    def paint(self, k, mark, r=10):
        x, y = self(k)
        c = PAINT[k - 1]
        if c == 0:
            self.s.dot(x, y, SHADE[0], r)
        elif c == 1:
            self.s.rect(x - r, y - r, 2 * r, 2 * r, SHADE[1], 'none', r=0)
        else:
            self.s.poly([(x, y - 1.35 * r), (x + 1.3 * r, y + .9 * r), (x - 1.3 * r, y + .9 * r)], fill=SHADE[2], stroke=INK, width=1)
        self.s.text(x, y + .5 * r, mark, INK if c == 2 else '#ffffff', size=14, bold=True)


def first(t):
    s = Sheet(700, 512)
    p = Plan(s, 90, 324, 37, fill=DARK)
    p.light([FIRST])
    p.grid(14, 8, '#b9b2a2')
    p.walls()
    p.numbers()
    p.lamp(FIRST)
    s.add(cat(182, 318, .62))
    s.add(person('alice', 226, 504, 1, 1, 20))
    s.add(person('oliver', 320, 504, 1, 1, -10))
    s.add(person(HADRISK, 440, 504, 1.15, -1, 30))
    return s


def thirds(t):
    s = Sheet(700, 210)
    for k, lamps in enumerate(THIRDS):
        p = Plan(s, 18 + 233 * k, 146, 14, fill=DARK, width=2.5)
        p.light(lamps)
        p.walls()
        p.numbers(14, out=SMALL)
        for n in lamps:
            p.lamp(n, 4.5)
        s.text(22 + 233 * k + 98, 194, t['corners'].format(*lamps), size=15)
    return s


def cut(t):
    s = Sheet(700, 400)
    p = Plan(s, 76, 360, 40)
    p.grid(14, 8)
    for a, b in strings(WAY):
        p.string(a + 1, b + 1)
    p.walls()
    for k in range(1, 13):
        s.dot(*p(k), INK, 6)
    p.numbers()
    return s


def part(t):
    """Two cut-outs of the plan: the corners that matter and the walls beside them."""
    s = Sheet(700, 280)
    at = Plan(s, -28, 296, 33, room=ROOM, fill='none')
    s.poly([at(p) for p in (2, 3, 4, 5)] + [at((3, 6.5))], fill=SAND)
    s.poly([at(k) for k in (3, 4, 5)], fill=BLUE, opacity=.22)
    for a, b in ((2, 3), (3, 4), (4, 5), (5, (3, 6.5))):
        s.line(*at(a), *at(b), WALLS, 4)
    at.string(3, 5, 4)
    for k in (2, 3, 4, 5):
        s.dot(*at(k), INK, 6)
    at.numbers(names=(2, 3, 4, 5), out=OUT | {2: (4, 22), 3: (14, 18), 5: (-4, -14)})
    s.text(190, 264, t['clear'], size=16)
    at = Plan(s, 346, 206, 24, room=ROOM, fill='none')
    s.poly([at(k) for k in (7, 8, 9, 10, 12, 1, 2)], fill=SAND)
    s.poly([at(k) for k in (7, 8, 9)], fill=BLUE, opacity=.22)
    s.line(*at(7), *at(9), GREY, 2, '6 5')
    for a, b in ((7, 8), (8, 9), (9, 10), (12, 1), (1, 2)):
        s.line(*at(a), *at(b), WALLS, 4)
    at.string(8, 1, 4)
    for k in (1, 2, 7, 8, 9, 10, 12):
        s.dot(*at(k), INK, 6)
    at.numbers(names=(1, 2, 7, 8, 9, 10, 12), out=OUT | {1: (9, 18), 2: (16, 0), 12: (4, -14), 10: (2, -14)})
    s.text(530, 264, t['push'], size=16)
    return s


def painting(t):
    s = Sheet(700, 234)
    for k in range(3):
        p = Plan(s, 26 + 233 * k, 174, 14, width=2.5)
        for tri in ORDER[:k + 1]:
            s.poly([p(c + 1) for c in tri], fill=BLUE, opacity=.16)
        for a, b in strings(WAY):
            p.string(a + 1, b + 1, 1.3)
        if k:
            shared = sorted({c + 1 for c in ORDER[k]} & {c + 1 for tri in ORDER[:k] for c in tri})
            p.string(*shared, 4.5)
        p.walls()
        done = {c + 1 for tri in ORDER[:k + 1] for c in tri}
        for c in done:
            p.paint(c, t['marks'][PAINT[c - 1]], 9)
        p.numbers(14, 1, done, {2: (25, 19), 3: (-8, -17), 4: (19, 6), 5: (-2, -15), 6: (16, -12)})
        s.text(26 + 233 * k + 98, 218, t['step'][k], size=15)
        s.dot(26 + 233 * k, 22, GREY, 11, k + 1)
    return s


def painted(t):
    s = Sheet(700, 400)
    p = Plan(s, 76, 360, 40, fill=DARK)
    p.light(LAMPS)
    for a, b in strings(WAY):
        p.string(a + 1, b + 1, 1.5)
    p.walls()
    for k in range(1, 13):
        if k in LAMPS:
            p.lamp(k, 13)
        p.paint(k, t['marks'][PAINT[k - 1]])
    p.numbers(out=OUT | {1: (0, 27), 2: (27, 20), 3: (-4, 27), 5: (-4, -30), 6: (-8, -17), 7: (-32, 6), 8: (-20, 12), 9: (28, 22), 10: (22, 12), 11: (22, 4), 12: (-20, -12), 4: (22, 2)})
    return s


def comb(t):
    s = Sheet(700, 290)
    p = Plan(s, 70, 248, 40, room=COMB, fill=LIT)
    for tooth in ((2, 3, 4), (5, 6, 7), (8, 9, 10), (1, 12, 11)):
        s.poly([p(k) for k in tooth], fill='#ffcf66')
    p.walls()
    for k in COMB_LAMPS:
        p.lamp(k)
    for k in range(1, 13):
        if k not in COMB_LAMPS:
            s.dot(*p(k), INK, 5)
    up = {k: (0, -14) for k in (3, 6, 9, 12)}
    p.numbers(out=up | {1: (-18, 6), 2: (18, 6), 4: (-10, -15), 5: (12, -13), 7: (-12, -15), 8: (12, -13), 10: (-12, -15), 11: (12, -13)})
    return s


def road(t):
    s = Sheet(700, 214)
    s.road(t['steps'])
    return s


def draw(lang, t, num):
    for k, picture in enumerate((first, thirds, cut, part, painting, painted, comb, road)):
        picture(t).save(f'{k + 1:02d}', lang, t['titles'][k])


both(draw, TEXT)
