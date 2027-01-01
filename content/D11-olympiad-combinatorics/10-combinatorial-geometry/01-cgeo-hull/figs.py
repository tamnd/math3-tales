"""The eight pictures of D11 10.1, drawn from the seven nails in sums.py."""
from kit import cat, person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import WALL

HADRISK = ('clara', dict(coat='#3f6f63', hair='#b9b2a6'))
LOOP = '#b5452c'
TEXT = {
    'en': dict(
        four=['farthest left', 'lowest', 'farthest right', 'highest'], missing='not on the list', line='straight line', up='this way is "up" now',
        hold=['held at A, turned to B', 'held at B, turned to C'], second='second string',
        steps=[('Seven nails', 'no order at all'), ('Four directions', 'broke at E'), ('One line', 'says yes'), ('One triangle', 'says no'), ('Turn the string', 'only left and right'), ('A second string', 'for the inside')],
        titles=['A wall of planks with seven nails A to G and a squared pattern. Beside it stands Hadrisk, who points with a string, and a black cat sits in front',
                'A tight string runs through A, B, C, D and E. A, B, C and D have a ring and a word each, E has no ring',
                'A straight slanted line goes through E, and all other nails are below it',
                'The triangle A C D with G in it, and three lines through G that go out through its sides',
                'The five-cornered loop with strings from A to C and from A to D. F and G lie in the middle triangle',
                'Two walls side by side. On the left the string is held at A and lies on B, on the right it is held at B and lies on C',
                'The loop with its five nails is pale, and a second string goes from F to G and back',
                'Six boxes joined by arrows: seven nails, four directions, one line, one triangle, turn the string, a second string']),
    'vi': dict(
        four=['xa nhất bên trái', 'thấp nhất', 'xa nhất bên phải', 'cao nhất'], missing='không có trong danh sách', line='đường thẳng', up='giờ "phía trên" là hướng này',
        hold=['giữ ở A, xoay đến B', 'giữ ở B, xoay đến C'], second='vòng dây thứ hai',
        steps=[('Bảy cây đinh', 'không có thứ tự'), ('Bốn hướng', 'hỏng ở E'), ('Một đường thẳng', 'nói "có"'), ('Một tam giác', 'nói "không"'), ('Xoay sợi dây', 'chỉ hỏi trái hay phải'), ('Vòng dây thứ hai', 'cho phần bên trong')],
        titles=['Bức tường ván có kẻ ô và bảy cây đinh từ A đến G. Bên cạnh là bà Hadrisk đang chỉ bằng sợi dây, phía trước có con mèo đen',
                'Sợi dây căng đi qua A, B, C, D và E. Bốn đinh A, B, C, D có vòng tròn và lời ghi, E thì không',
                'Một đường thẳng nghiêng đi qua E, mọi đinh khác đều ở phía dưới đường ấy',
                'Tam giác A C D có G ở trong, ba đường thẳng qua G đi ra ở các cạnh',
                'Vòng dây năm đỉnh có thêm dây từ A đến C và từ A đến D. F và G nằm trong tam giác ở giữa',
                'Hai bức tường đặt cạnh nhau. Bên trái, dây được giữ ở A và nằm sát B. Bên phải, dây được giữ ở B và nằm sát C',
                'Vòng dây năm đinh vẽ nhạt, vòng dây thứ hai đi từ F đến G rồi quay về',
                'Sáu ô nối bằng mũi tên: bảy cây đinh, bốn hướng, một đường thẳng, một tam giác, xoay sợi dây, vòng dây thứ hai']),
}
SIDE = dict(A=(-20, 6), B=(0, 26), C=(20, 6), D=(16, -12), E=(-16, -12), F=(0, -16), G=(0, -16))


class Wall:
    """The squared wall on a sheet. (x0, y0) is the place of the corner with the numbers 0 and 0."""

    def __init__(self, s, x0, y0, unit, grid=True):
        self.s, self.x0, self.y0, self.u = s, x0, y0, unit
        if grid:
            s.rect(x0 - .7 * unit, y0 - 6.7 * unit, 10.4 * unit, 7.4 * unit, SAND, GREY, 1.2, r=4)
            for i in range(10):
                s.line(x0 + i * unit, y0 - 6.5 * unit, x0 + i * unit, y0 + .5 * unit, '#dcd5c4', 1)
            for j in range(7):
                s.line(x0 - .5 * unit, y0 - j * unit, x0 + 9.5 * unit, y0 - j * unit, '#dcd5c4', 1)

    def __call__(self, p):
        x, y = WALL[p] if isinstance(p, str) else p
        return self.x0 + x * self.u, self.y0 - y * self.u

    def nails(self, names='ABCDEFG', colour=INK, r=6, shift=None):
        for n in names:
            x, y = self(n)
            self.s.dot(x, y, colour, r)
            dx, dy = (shift or {}).get(n, SIDE[n])
            self.s.text(x + dx, y + dy, n, colour, size=17, bold=True)

    def loop(self, names, colour=LOOP, width=3.5, fill='none', opacity=1):
        self.s.poly([self(n) for n in names], fill=fill, stroke=colour, width=width, opacity=opacity)


def scene(t, num):
    s = Sheet(700, 392)
    w = Wall(s, 226, 330, 44)
    for i in range(10):
        s.text(w((i, 0))[0], 378, i, GREY, size=14)
    for j in range(7):
        s.text(w((9.95, j))[0] + 4, w((0, j))[1] + 5, j, GREY, 'start', 14)
    w.nails(shift=dict(B=(18, -8), C=(-4, -14)))
    s.add(person(HADRISK, 92, 356, 1.55, 1, 28))
    hand = (92 + 1.55 * (7 + 42 * .883), 356 - 1.55 * (124 - 42 + 42 * .469))
    x, y = w('A')
    s.path(f'M{hand[0]:.1f} {hand[1]:.1f}C{hand[0] + 18:.1f} {hand[1] + 56:.1f} {x - 42:.1f} {y - 30:.1f} {x - 12:.1f} {y - 6:.1f}', stroke=LOOP, width=3)
    s.add(cat(566, 358, .8, look=-1))
    return s


def tight(t, num):
    s = Sheet(700, 380)
    w = Wall(s, 158, 316, 42)
    w.loop('ABCDE', fill='#fff', opacity=.6)
    w.nails(shift=dict(A=(22, -8), B=(0, -16), C=(-22, -10), D=(-20, 20), E=(18, 22), F=(0, -14), G=(0, -14)))
    for n in 'ABCD':
        x, y = w(n)
        s.ring(x, y, 14, colour=BLUE, width=2.5, dash='')
    (ax, ay), (bx, by), (cx, cy), (dx, dy) = (w(n) for n in 'ABCD')
    s.text(62, ay + 72, t['four'][0], BLUE, size=15)
    s.line(ax - 11, ay + 10, 72, ay + 54, BLUE, 1.5)
    s.text(bx, by + 52, t['four'][1], BLUE, size=15)
    s.line(bx, by + 16, bx, by + 36, BLUE, 1.5)
    s.text(634, cy + 72, t['four'][2], BLUE, size=15)
    s.line(cx + 11, cy + 10, 622, cy + 54, BLUE, 1.5)
    s.text(dx, 20, t['four'][3], BLUE, size=15)
    s.line(dx, dy - 16, dx, 27, BLUE, 1.5)
    ex, ey = w('E')
    s.text(ex - 30, 20, t['missing'], LOOP, size=15)
    s.line(ex - 6, ey - 12, ex - 26, 27, LOOP, 1.5)
    return s


def past(t, num):
    s = Sheet(700, 402)
    w = Wall(s, 140, 352, 46)
    (x1, y1), (x2, y2) = w((-.5, 2.5)), w((3.5, 6.5))
    s.poly([(x1, y1), (x2, y2), w((9.5, 6.5)), w((9.5, -.5)), w((-.5, -.5))], fill=BLUE, opacity=.1)
    s.line(x1, y1, x2, y2, BLUE, 3.5)
    w.nails(shift=dict(E=(20, 16)))
    ex, ey = w('E')
    s.arrow(ex - 10, ey - 10, ex - 76, ey - 76, GREY, 2.5)
    s.text(ex - 76, 32, t['up'], size=15)
    s.text(x2 + 14, y2 + 16, t['line'], BLUE, 'start', 15)
    return s


def triangle(t, num):
    s = Sheet(700, 372)
    w = Wall(s, 116, 322, 46)
    w.loop('ACD', ORANGE, 3, ORANGE, .16)
    gx, gy = WALL['G']
    for dx, dy in ((4, 1), (1, 1.6), (-1, 1.15)):
        a = next(k / 100 for k in range(600) if not (-.5 <= gx + k / 100 * dx <= 9.5 and -.5 <= gy + k / 100 * dy <= 6.5))
        b = next(k / 100 for k in range(600) if not (-.5 <= gx - k / 100 * dx <= 9.5 and -.5 <= gy - k / 100 * dy <= 6.5))
        s.line(*w((gx + a * dx, gy + a * dy)), *w((gx - b * dx, gy - b * dy)), BLUE, 2, '7 5')
    w.nails(shift=dict(G=(25, -9), C=(18, 18), A=(0, 26)))
    return s


def fan(t, num):
    s = Sheet(700, 372)
    w = Wall(s, 116, 322, 46)
    for names, colour, o in (('ABC', GREY, .2), ('ACD', ORANGE, .2), ('ADE', BLUE, .16)):
        w.loop(names, 'none', 1, colour, o)
    w.loop('ABCDE')
    for n in 'CD':
        s.line(*w('A'), *w(n), BLUE, 3, '8 5')
    w.nails(shift=dict(F=(0, 24), G=(0, 24)))
    return s


def turning(t, num):
    s = Sheet(700, 290)
    for k, (here, to) in enumerate(('AB', 'BC')):
        w = Wall(s, 34 + 350 * k, 226, 31)
        (x, y), (u, v) = WALL[here], WALL[to]
        if k:
            s.line(*w('A'), *w('B'), LOOP, 3)
        m = 1.08 if k else 1.45
        end = (x + m * (u - x), y + m * (v - y))
        s.line(*w(here), *w(end), LOOP, 3)
        first = ((.35, -.45) if k == 0 else (6, -.5))
        s.line(*w(here), *w(first), GREY, 2, '5 5')
        w.nails(shift=dict(A=(-1, -14), B=(-16 if k == 0 else -18, -12), C=(0, -14), E=(0, -14), D=(17, 6)))
        x, y = w(here)
        s.ring(x, y, 12, colour=BLUE, width=2.5, dash='')
        s.text(34 + 350 * k + 140, 282, t['hold'][k], size=16)
    return s


def second(t, num):
    s = Sheet(700, 372)
    w = Wall(s, 116, 322, 46)
    w.loop('ABCDE', '#d9b3a6', 2)
    w.nails('ABCDE', GREY, 5)
    (x1, y1), (x2, y2) = w('F'), w('G')
    s.path(f'M{x1} {y1 - 10}H{x2}A10 10 0 0 1 {x2} {y2 + 10}H{x1}A10 10 0 0 1 {x1} {y1 - 10}z', '#fff', LOOP, 3.5)
    w.nails('FG', shift=dict(F=(0, -20), G=(0, -20)))
    s.text((x1 + x2) / 2, y1 + 34, t['second'], LOOP, size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['steps'])
    return s


def draw(lang, t, num):
    for k, picture in enumerate((scene, tight, past, triangle, fan, turning, second, road)):
        picture(t, num).save(f'{k + 1:02d}', lang, t['titles'][k])


both(draw, TEXT)
