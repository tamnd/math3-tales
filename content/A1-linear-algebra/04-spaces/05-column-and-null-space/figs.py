"""The seven pictures of A1 4.5, drawn from the numbers in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import BAD, FAMILY, GOOD, LOST, SEEN, A, T, mul

TEXT = {
    'en': dict(
        front='three slots', back='two outlets', rule=['first plus third', 'second plus third'], a='machine A', b='old machine B', all='everything can be made', only='only this line can be made',
        ins='inputs', outs='output', every='and all others on this line', lost='gives (0, 0)', gives='gives (3, 6)', slot1='first slot', slot2='second slot', plane='all outputs of the tall machine', order='the order', axes=['first', 'middle', 'last'],
        high='2 steps', above='from above', before='from the front', loses=['the height is lost', 'the depth is lost'], east='east', north='north', up='up',
        road=[('One machine', 'inputs and outputs'), ('Column space', 'what it can build'), ('Null space', 'what gives zero'),
              ('Same output?', 'difference is in N(A)'), ('All solutions', 'one of them plus N(A)'), ('Two cameras', 'only 0 lost by both')],
        titles=['A machine with three slots in which two different triples give 3 and 2', 'Left: three arrows and the whole plane. Right: a single line with the point (3, 6) on it and (3, 5) beside it',
                'Four triples of numbers in a column, with arrows to the one pair (3, 2)', 'Two parallel lines in the plane, one of them through zero',
                'A leaning plane in space with two arrows in it, and a point above it', 'Left: a photograph from above, cat and cock in one place. Right: a photograph from the front, the cock high above the cat',
                'Six steps from a machine to two cameras']),
    'vi': dict(
        front='ba khe vào', back='hai cửa ra', rule=['số thứ nhất cộng số thứ ba', 'số thứ hai cộng số thứ ba'], a='máy A', b='máy cũ B', all='đơn hàng nào cũng làm được', only='chỉ làm được đường này',
        ins='đầu vào', outs='đầu ra', every='và mọi điểm khác trên đường này', lost='cho ra (0; 0)', gives='cho ra (3; 6)', slot1='khe thứ nhất', slot2='khe thứ hai', plane='mọi đầu ra của máy cao', order='đơn hàng', axes=['số đầu', 'số giữa', 'số cuối'],
        high='2 bước', above='nhìn từ trên xuống', before='nhìn từ phía trước', loses=['mất độ cao', 'mất độ sâu'], east='đông', north='bắc', up='lên cao',
        road=[('Một cỗ máy', 'đầu vào và đầu ra'), ('Không gian cột', 'máy xây được gì'), ('Không gian nghiệm', 'thứ gì cho ra vector 0'),
              ('Ra giống nhau?', 'hiệu nằm trong N(A)'), ('Mọi nghiệm', 'một nghiệm cộng N(A)'), ('Hai máy ảnh', 'chỉ mất chung vector 0')],
        titles=['Cỗ máy có ba khe, hai bộ ba số khác nhau cùng cho ra 3 và 2', 'Bên trái: ba mũi tên và cả mặt phẳng. Bên phải: một đường thẳng đi qua điểm (3; 6), còn (3; 5) nằm ngoài',
                'Bốn bộ ba số xếp thành cột, mũi tên từ mỗi bộ đi tới cặp số (3; 2)', 'Hai đường thẳng song song trong mặt phẳng, một đường đi qua điểm 0',
                'Một mặt phẳng nghiêng trong không gian với hai mũi tên, và một điểm ở phía trên', 'Bên trái: ảnh chụp từ trên, mèo và gà ở cùng một chỗ. Bên phải: ảnh chụp từ phía trước, gà ở cao hơn mèo nhiều',
                'Sáu bước từ một cỗ máy đến hai máy ảnh']),
}


def row(num, v):
    return '(' + ('; ' if num(.5) == '0,5' else ', ').join(num(x) for x in v) + ')'


def shed(t, num):
    s = Sheet(700, 320)
    s.rect(262, 60, 210, 190, '#cfd8dc', INK, 2.5, 8)
    s.rect(275, 122, 184, 66, '#e2b23b', INK, 1.5, 4)
    s.text(367, 150, t['rule'][0], size=14)
    s.text(367, 174, t['rule'][1], size=14)
    s.text(367, 96, 'A', size=24, bold=True)
    for k in range(3):
        s.rect(250, 84 + 52 * k, 16, 38, '#5a6b72', INK, 1.5, 3)
    for k in range(2):
        s.rect(468, 102 + 62 * k, 16, 42, '#5a6b72', INK, 1.5, 3)
    s.text(148, 36, t['front'], bold=True)
    s.text(530, 36, t['back'], bold=True)
    for j, v in enumerate(FAMILY[1:3]):
        x = 60 + 78 * j
        for k in range(3):
            s.cell(x, 84 + 52 * k, 58, 38, num(v[k]), (BLUE, ORANGE)[j], .2, bold=True)
    for k in range(3):
        s.arrow(202, 103 + 52 * k, 244, 103 + 52 * k, INK, 2)
    for k in range(2):
        s.arrow(488, 123 + 62 * k, 520, 123 + 62 * k, INK, 2)
        s.cell(526, 104 + 62 * k, 58, 38, num(SEEN[k]), SAND, 1, bold=True)
    s.add(kit.person('edmund', 648, 262, 1.25, -1))
    return s


def orders(t, num):
    s = Sheet(700, 370)
    for k in range(2):
        s.text(175 + 350 * k, 26, t['ab'[k]], bold=True, size=18)
        if not k:
            s.rect(60, 62, 230, 230, BLUE, r=0, opacity=.16)
        p = s.plane(60 + 350 * k, 292, 38, (0, 6), (0, 6), numbers=True)
        if k:
            s.line(*p(0, 0), *p(3.2, 6.4), BLUE, 6)
            s.arrow(*p(0, 0), *p(1, 2), INK, 3.5)
            s.arrow(*p(0, 0), *p(2, 4), INK, 3.5)
            s.text(p(2.3, 0)[0], p(0, 4)[1] + 8, row(num, (2, 4)), at='start', size=15)
            s.text(p(1.3, 0)[0], p(0, 2)[1] + 8, row(num, (1, 2)), at='start', size=15)
        else:
            for col in zip(*A, strict=True):
                s.arrow(*p(0, 0), *p(*col), INK, 3.5)
            s.text(p(1.25, 0)[0], p(0, 1.1)[1], row(num, (1, 1)), at='start', size=15)
        for v, good in ((GOOD, True), (BAD, not k)):
            s.dot(*p(*v), '#4d8c57' if good else ORANGE, 8)
            s.text(p(v[0], 0)[0] + 16, p(0, v[1])[1] + 5, row(num, v), at='start', bold=True, size=16)
        s.text(175 + 350 * k, 350, t[('all', 'only')[k]], size=16)
    return s


def confused(t, num):
    s = Sheet(700, 330)
    s.text(150, 28, t['ins'], bold=True)
    s.text(570, 28, t['outs'], bold=True)
    for k, v in enumerate(FAMILY):
        y = 48 + 58 * k
        s.cell(80, y, 140, 40, row(num, v), BLUE, .16, bold=True)
        s.arrow(228, y + 20, 500, 156 - 18 + 12 * k, GREY, 2)
        if k:
            s.path(f'M72 {y - 36}C44 {y - 24} 44 {y + 4} 70 {y + 16}', stroke=ORANGE, width=3)
            s.path(f'M70 {y + 16}l-12 -2l7 -9z', ORANGE, ORANGE, 1)
    s.cell(508, 128, 124, 56, row(num, SEEN), SAND, 1, bold=True)
    s.text(40, 306, row(num, LOST), ORANGE, at='start', bold=True)
    s.text(156, 306, t['every'], at='start', size=15)
    return s


def shifted(t, num):
    s = Sheet(700, 374)
    p = s.plane(212, 248, 50, (-3, 7), (-2, 4), names=(t['slot1'], t['slot2']), numbers=True)
    s.line(*p(-3, 1.5), *p(4, -2), INK, 5)
    s.line(*p(-3, 3), *p(7, -2), BLUE, 5)
    for v in ((-1, 2), (1, 1), (3, 0), (5, -1)):
        s.dot(*p(*v), BLUE, 8)
        s.text(p(v[0], 0)[0] + (8 if v[0] > 0 else 3), p(0, v[1])[1] - 13, row(num, v), at='start', size=14, bold=True)
    for v in ((-2, 1), (0, 0), (2, -1)):
        s.dot(*p(*v), INK, 8)
        s.arrow(*p(v[0] + .1, v[1] + .1), *p(v[0] + .88, v[1] + .88), ORANGE, 3)
    s.text(p(3.4, 0)[0], p(0, 2.3)[1], 'x + 2y = 3', BLUE, at='start', bold=True, size=17)
    s.text(p(3.4, 0)[0], p(0, 2.3)[1] + 24, t['gives'], at='start', size=16)
    s.text(p(.2, 0)[0], p(0, -1.62)[1], 'x + 2y = 0', at='start', bold=True, size=17)
    s.text(p(.2, 0)[0], p(0, -1.62)[1] + 23, t['lost'], at='start', size=16)
    return s


def tall(t, num):
    s, u = Sheet(700, 400), 82
    x0, y0 = 330, 192

    def at(v):
        """first to the front and left, middle to the right, last up"""
        return x0 - .5 * u * v[0] + u * v[1], y0 + .42 * u * v[0] - u * v[2]

    far = [mul(T, v) for v in ((-.5, -1.5), (2.4, -1.5), (2.4, 1.6), (-.5, 1.6))]
    s.poly([at(v) for v in far], BLUE, BLUE, 1.5, opacity=.22)
    for v, words, dx, dy in (((2, 0, 0), t['axes'][0], -8, 18), ((0, 3.2, 0), t['axes'][1], 6, 24), ((0, 0, 2.05), t['axes'][2], 0, -8)):
        s.arrow(x0, y0, *at(v), GREY, 1.5, head=8)
        s.text(at(v)[0] + dx, at(v)[1] + dy, words, size=15)
    for col, words, dx, dy in ((mul(T, (1, 0)), row(num, (1, 1, 0)), 34, 24), (mul(T, (0, 1)), row(num, (0, 1, 1)), 44, -8)):
        s.arrow(x0, y0, *at(col), INK, 4)
        s.text(at(col)[0] + dx, at(col)[1] + dy, words, bold=True, size=16)
    want, below = (1, 0, 1), mul(T, (1, -1))
    s.add(f'<ellipse cx="{at(below)[0]:.1f}" cy="{at(below)[1]:.1f}" rx="16" ry="7" fill="{INK}" opacity=".3"/>')
    s.line(*at(want), *at(below), ORANGE, 2.5, '5 5')
    s.dot(*at(below), INK, 4)
    s.text(at(want)[0] - 10, at(want)[1] + 36, t['high'], ORANGE, at='end', bold=True, size=15)
    s.text(at(below)[0] + 22, at(below)[1] + 5, row(num, below), at='start', size=15)
    s.dot(*at(want), ORANGE, 9)
    s.text(at(want)[0] - 18, at(want)[1] - 4, f"{t['order']} {row(num, want)}", at='end', bold=True, size=16)
    s.dot(x0, y0, INK, 5)
    s.text(676, 40, t['plane'], at='end', size=16)
    return s


def cock(s, x, y, k=1.0):
    s.path(f'M{x - 16 * k} {y}q{4 * k} {-16 * k} {16 * k} {-10 * k}q{8 * k} 0 {8 * k} {-12 * k}q{10 * k} {-4 * k} {10 * k} {6 * k}l{6 * k} {3 * k}l{-6 * k} {3 * k}q{0} {14 * k} {-18 * k} {14 * k}q{-10 * k} 0 {-16 * k} {-4 * k}z', '#b3372f', INK, 1.5)


def cameras(t, num):
    s = Sheet(700, 360)
    for k in range(2):
        x = 30 + 340 * k
        s.rect(x, 44, 300, 260, '#fbfaf6', INK, 2.5, 4)
        s.text(x + 150, 28, t[('above', 'before')[k]], bold=True)
        s.text(x + 150, 346, t['loses'][k], size=16)
    s.rect(32, 46, 296, 256, '#dfe8d2', r=2)
    s.add(kit.cat(180, 212, 2.1))
    cock(s, 180, 180, 1.5)
    s.rect(372, 262, 296, 40, '#dfe8d2', r=2)
    s.line(520, 270, 520, 98, INK, 5)
    cock(s, 516, 96, 1.5)
    s.add(kit.cat(520, 284, 1.2))
    for k, (up, right) in enumerate(((t['north'], t['east']), (t['up'], t['east']))):
        x = 48 + 340 * k
        s.arrow(x, 290, x + 54, 290, INK, 2)
        s.arrow(x, 290, x, 236, INK, 2)
        s.text(x + 60, 295, right, at='start', size=14)
        s.text(x - 6, 228, up, at='start', size=14)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = [shed, orders, confused, shifted, tall, cameras, road]
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
