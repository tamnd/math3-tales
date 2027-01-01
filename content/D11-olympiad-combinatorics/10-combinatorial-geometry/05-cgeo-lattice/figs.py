"""The nine pictures of D11 10.5. Every nail inside or on an edge is drawn because sums.py has found it there."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import cat, person
from sheet import BLUE, GREY, INK, SAND, Sheet, both
from sums import BOTH, BOX, CORNER, ELL, HALF, HALVES, LEFT, ONE, PIECES, RIGHT, RING, SEWN, SIX, SLANTED, STUBBORN, TWO, count, nails
from wall import HADRISK, LOOP, WALL

TEXT = {
    'en': dict(
        fields='{} fields', box='9 fields', four='4 times 1 field', rest='9 − 4 = 5 fields', two=['two patches', 'sewn together'],
        chain=['rectangle', 'half of it', 'triangle in its box', 'cut into triangles'], bend=['cut the box: 6 fields', 'sew 1, 2, 3: 3.5 fields', 'last seam: 2.5 fields'], up=['1 layer up', '2 layers up', '5 layers up'], vol=['1/6', '2/6', '5/6'],
        steps=[('Nails inside', 'too few'), ('Half the edge', 'one too many'), ('Rectangle', 'where the 1 comes from'), ('The seam', 'the sum stays right'), ('Triangles', 'half a rectangle'), ('All patches', 'sewn from triangles')],
        titles=['A board with nails in rows and columns. A slanted square of cloth has four nails on its edge and four nails inside. Hadrisk, Alice and Oliver stand beside the board',
                'Five patches on rows of nails: one field, two fields in a row, a rectangle of 3 by 2, a right triangle and a shape like an L',
                'The slanted patch in a square box of nine fields. Four right triangles are left over in the box',
                'Left: two patches side by side with a common edge. Right: the same patches sewn together. On the seam are four nails, and the two in the middle are inside now',
                'Four small boards: a rectangle, the rectangle cut from corner to corner, a triangle in its box, a patch cut into triangles',
                'Three small boards with the same triangle in a box of 4 by 3 fields. First the box is cut along the long side of the triangle. Then two right triangles and a small rectangle lie beside the triangle. Last they are one piece, and the seam to the triangle has a bend at a nail',
                'A large board with rows of nails. The string runs round A, B, C, D and E. Two lines cut the shape into three triangles. The cat sits on two nails',
                'Three tents in space, each on four pegs. The fourth peg is one, two and five layers above the ground',
                'Six boxes joined by arrows: nails inside, half the edge, rectangle, the seam, triangles, all patches']),
    'vi': dict(
        fields='{} ô', box='9 ô', four='4 lần 1 ô', rest='9 − 4 = 5 ô', two=['hai mảnh', 'sau khi may liền'],
        chain=['hình chữ nhật', 'một nửa', 'tam giác trong hộp', 'cắt thành tam giác'], bend=['cắt hộp: 6 ô', 'may 1, 2, 3: 3,5 ô', 'đường may cuối: 2,5 ô'], up=['lên 1 tầng', 'lên 2 tầng', 'lên 5 tầng'], vol=['1/6', '2/6', '5/6'],
        steps=[('Đinh bên trong', 'đếm thế thì thiếu'), ('Nửa số đinh ở mép', 'lại thừa đúng một'), ('Hình chữ nhật', 'số 1 từ đâu ra'), ('Đường may', 'cộng lại vẫn đúng'), ('Tam giác', 'nửa hình chữ nhật'), ('Mọi mảnh vải', 'may từ tam giác')],
        titles=['Tấm ván có đinh xếp thành hàng, thành cột. Mảnh vải vuông đặt chéo có bốn đinh ở mép và bốn đinh bên trong. Bà Hadrisk, Alice và Oliver đứng bên cạnh',
                'Năm mảnh vải trên những hàng đinh: một ô, hai ô liền nhau, hình chữ nhật 3 nhân 2, tam giác vuông và hình chữ L',
                'Mảnh vải chéo nằm trong cái hộp vuông chín ô. Trong hộp còn thừa bốn tam giác vuông',
                'Bên trái: hai mảnh vải đặt cạnh nhau có chung một cạnh. Bên phải: hai mảnh ấy đã may liền. Trên đường may có bốn đinh, hai đinh ở giữa nay nằm bên trong',
                'Bốn tấm ván nhỏ: hình chữ nhật, hình chữ nhật cắt từ góc đến góc, tam giác trong cái hộp, mảnh vải cắt thành tam giác',
                'Ba tấm ván nhỏ với cùng một tam giác trong cái hộp 4 nhân 3 ô. Đầu tiên hộp được cắt dọc theo cạnh dài của tam giác. Tiếp theo, bên cạnh tam giác có hai tam giác vuông và một hình chữ nhật nhỏ. Cuối cùng ba mảnh ấy đã liền thành một, và đường may với tam giác có chỗ gãy ở một cây đinh',
                'Tấm ván lớn có nhiều hàng đinh. Sợi dây chạy quanh A, B, C, D và E. Hai đường thẳng cắt hình thành ba tam giác. Con mèo ngồi lên hai cây đinh',
                'Ba cái lều trong không gian, mỗi lều có bốn cái cọc. Cọc thứ tư cao hơn mặt đất một, hai và năm tầng',
                'Sáu ô nối bằng mũi tên: đinh bên trong, nửa số đinh ở mép, hình chữ nhật, đường may, tam giác, mọi mảnh vải']),
}
CLOTH, EDGE = '#cfe0ea', '#3d6f8c'
TILT = [(0, 1), (5, 0), (2, 4)]                                                   # a triangle that needs its box
PATCH = [(0, 0), (4, 1), (6, 0), (5, 4), (3, 2), (1, 4)]
PATCH_CUTS = [((0, 0), (3, 2)), ((4, 1), (3, 2)), ((4, 1), (5, 4))]


class Board:
    """Rows and columns of nails on a wooden board. (x0, y0) is the place of the nail (0, 0)."""

    def __init__(self, s, x0, y0, unit, cols, rows, wood=True):
        self.s, self.x0, self.y0, self.u, self.cols, self.rows = s, x0, y0, unit, cols, rows
        if wood:
            s.rect(x0 - .55 * unit, y0 - (rows + .55) * unit, (cols + 1.1) * unit, (rows + 1.1) * unit, SAND, GREY, 1.2, r=4)

    def __call__(self, p):
        return self.x0 + p[0] * self.u, self.y0 - p[1] * self.u

    def cloth(self, patch, fill=CLOTH, stroke=EDGE, width=2.5):
        self.s.poly([self(p) for p in patch], fill=fill, stroke=stroke, width=width)

    def nails(self, *patches, r=5):
        """Full nails are inside, rings are on the edge, small grey dots are outside."""
        inside = [q for p in patches for q in nails(p)[0]]
        edge = [q for p in patches for q in nails(p)[1]]
        for x in range(self.cols + 1):
            for y in range(self.rows + 1):
                at = self((x, y))
                if (x, y) in edge:
                    self.s.dot(*at, '#ffffff', r)
                    self.s.ring(*at, r, colour=INK, width=2, dash='')
                elif (x, y) in inside:
                    self.s.dot(*at, INK, r)
                else:
                    self.s.dot(*at, '#b5ab96', .5 * r)

    def line(self, p, q, colour=LOOP, width=3, dash=''):
        self.s.line(*self(p), *self(q), colour, width, dash)


def scene(t):
    s = Sheet(700, 372)
    b = Board(s, 46, 318, 62, 5, 4)
    b.cloth([(x + 1, y) for x, y in SLANTED])
    b.nails([(x + 1, y) for x, y in SLANTED], r=7)
    s.add(person('alice', 455, 346, 1.15, -1, 20))
    s.add(person('oliver', 548, 346, 1.15, -1, 0))
    s.add(person(HADRISK, 640, 346, 1.35, -1, 30))
    return s


def five(t):
    s = Sheet(700, 226)
    x = 30
    for k, p in enumerate((ONE, TWO, SIX, HALVES, ELL)):
        wide, high = max(a[0] for a in p), max(a[1] for a in p)
        b = Board(s, x, 158, 35, wide, high)
        b.cloth(p)
        b.nails(p)
        s.dot(x + wide * 17.5, 206, BLUE, 11, k + 1)
        x += wide * 35 + 61
    return s


def boxed(t):
    s = Sheet(700, 300)
    b = Board(s, 90, 250, 70, 3, 3)
    b.cloth([(0, 0), (3, 0), (3, 3), (0, 3)], fill='#f2d8c9', stroke=LOOP, width=2)
    b.cloth(SLANTED)
    b.nails(SLANTED, r=6)
    for k, (words, colour) in enumerate(((t['box'], INK), (t['four'], LOOP), (t['rest'], EDGE))):
        y = 92 + 52 * k
        s.rect(392, y - 15, 20, 20, ('#ffffff', '#f2d8c9', CLOTH)[k], INK, 1.2)
        s.text(428, y + 2, words, colour, 'start', 18, bold=k == 2)
    return s


def seam(t):
    s = Sheet(700, 268)
    for k in (0, 1):
        b = Board(s, 30 + 354 * k, 206, 41, 7, 4)
        if k:
            b.cloth(BOTH)
            b.line((2, 0), (5, 3), LOOP, 2.5, '5 6')
            b.nails(BOTH)
        else:
            b.cloth(LEFT)
            b.cloth(RIGHT, fill='#e6dcf0', stroke='#6b4f8a')
            b.line((2, 0), (5, 3), LOOP, 4)
            b.nails(LEFT, RIGHT)
        s.text(30 + 354 * k + 143, 254, t['two'][k], size=16)
    return s


def chain(t):
    s = Sheet(700, 216)
    u = 24
    x = 28
    shapes = [(BOX, 4, 3), (CORNER, 4, 3), (TILT, 5, 4), (PATCH, 6, 4)]
    for k, (p, wide, high) in enumerate(shapes):
        b = Board(s, x, 160, u, wide, high)
        if k == 1:
            b.cloth(BOX, fill='#ffffff', stroke=GREY, width=1.5)
        if k == 2:
            b.cloth([(0, 0), (5, 0), (5, 4), (0, 4)], fill='#f2d8c9', stroke=LOOP, width=2)
        b.cloth(p)
        if k == 2:
            b.line((2, 4), (5, 4), LOOP, 2)
        if k == 3:
            for c in PATCH_CUTS:
                b.line(*c, width=2)
        b.nails(p, r=3.5)
        s.text(x + wide * u / 2, 204, t['chain'][k], size=14)
        x += wide * u + 48
    return s


def bent(t):
    s = Sheet(700, 246)
    for k in range(3):
        b = Board(s, 46 + 228 * k, 178, 38, 4, 3)
        if k == 0:
            b.cloth(BOX, fill='#ffffff', stroke=GREY, width=1.5)
            b.cloth(HALF, fill='#f2d8c9')
            b.cloth(STUBBORN)
            b.line((0, 0), (4, 3), LOOP, 4)
            b.nails(HALF, r=4.5)
        else:
            for p in PIECES if k == 1 else [SEWN]:
                b.cloth(p, fill='#f2d8c9', stroke=LOOP)
            b.cloth(STUBBORN)
            if k == 1:
                for p, words in (((2.3, .33), 1), ((3.5, .5), 2), ((3.72, 1.6), 3)):
                    x, y = b(p)
                    s.text(x, y + 5, words, INK, size=15, bold=True)
                b.nails(STUBBORN, r=4.5)
            else:
                b.line((0, 0), (3, 1), LOOP, 4.5)
                b.line((3, 1), (4, 3), LOOP, 4.5)
                b.nails(STUBBORN, r=4.5)
        s.dot(46 + 228 * k - 10, 22, GREY, 11, k + 1)
        s.text(46 + 228 * k + 76, 228, t['bend'][k], size=15)
    return s


def ring(t):
    s = Sheet(700, 430)
    b = Board(s, 116, 366, 52, 9, 6)
    b.cloth(RING, stroke=LOOP, width=3.5)
    b.line(WALL['B'], WALL['E'], LOOP, 2, '7 5')
    b.line(WALL['C'], WALL['E'], LOOP, 2, '7 5')
    b.nails(RING, r=5.5)
    for n, (dx, dy) in dict(A=(-17, 4), B=(0, 24), C=(18, 4), D=(16, -8), E=(-15, -9)).items():
        x, y = b(WALL[n])
        s.text(x + dx, y + dy, n, INK, size=18, bold=True)
    x, y = b((5, 2))
    s.add(cat(x, y + 7, 1.28))
    return s


def tents(t):
    s = Sheet(700, 316)
    for k, r in enumerate((1, 2, 5)):
        def at(x, y, z, x0=92 + 210 * k):
            return x0 + 62 * x + 34 * y, 252 - 30 * y - 41 * z
        for z in range(r + 1):
            for a, b in (((0, 0), (1, 0)), ((1, 0), (1, 1)), ((1, 1), (0, 1)), ((0, 1), (0, 0))):
                s.line(*at(*a, z), *at(*b, z), '#cfc8b8', 1)
        for x, y in ((0, 0), (1, 0), (0, 1), (1, 1)):
            s.line(*at(x, y, 0), *at(x, y, r), '#cfc8b8', 1)
        o, a, b, c = at(0, 0, 0), at(1, 0, 0), at(0, 1, 0), at(1, 1, r)
        s.poly([o, a, c, b], fill=CLOTH, opacity=.75)
        s.line(*b, *a, EDGE, 1.6, '5 4')
        for p, q in ((o, a), (o, b), (o, c), (a, c), (b, c)):
            s.line(*p, *q, EDGE, 2.4)
        for z in range(r + 1):
            for x, y in ((0, 0), (1, 0), (0, 1), (1, 1)):
                peg = (x, y, z) in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, r))
                s.dot(*at(x, y, z), INK if peg else '#b5ab96', 5.5 if peg else 3)
        s.text(140 + 210 * k, 282, t['up'][k], size=15)
        s.text(140 + 210 * k, 304, t['vol'][k], EDGE, size=17, bold=True)
    return s


def road(t):
    s = Sheet(700, 214)
    s.road(t['steps'])
    return s


def draw(lang, t, num):
    assert count(LEFT)[2] + count(RIGHT)[2] == count(BOTH)[2]
    count(TILT)
    count(PATCH)
    for k, picture in enumerate((scene, five, boxed, seam, chain, bent, ring, tents, road)):
        picture(t).save(f'{k + 1:02d}', lang, t['titles'][k])


both(draw, TEXT)
