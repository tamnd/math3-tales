"""The seven pictures of A2 4.3, drawn from the marks in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ABOVE, OLIVER, ON_FLOOR, ON_LINE, T, knock, marks, room

LAMP = '#e8c24a'
TEXT = {
    'en': dict(
        sep=', ', beat='beat', beats='after beat', lamp='lamp', first='first number', height='height', door='the sheet', floor='the floor', line='the line of (1, 1, 2)', forward='forward', right='right',
        size='size', bag='in the bag', mix='from the bag:', whole='the whole space', fine='the first two', out='outside',
        deg=['constants', 'degree up to 1', 'degree up to 2', 'degree up to 3'], dial='dial',
        road=[('Follow a mark', 'does it get out?'), ('The rods', 'do all arrive inside?'), ('Invariant', 'close the door'), ('One rod', 'an eigenvector'),
              ('The smallest room', 'fill the bag'), ('Restriction', 'a smaller machine')],
        titles=['The floor from above: a mark goes from (1, 0) to (1, 1), (0, 2) and (−2, 2), always farther from the lamp',
                'The hall from the front: a mark at first number 0 and height 1 goes to height 2 in the same sheet and then to first number 1 and height 4, out of the sheet',
                'The space with the floor as a pale plane, a turning mark on it, and a line that rises through the lamp with a mark at (1, 1, 2) and one at (2, 2, 4)',
                'Three bags: the mark (1, 1, 2) fills one place, the mark (1, 0, 0) two places, the mark (0, 0, 1) three places',
                'Four boxes, one inside the other, with x³, 3x², 6x and 6, and arrows that lead inwards',
                'Eight dials in five rows for the beats 0 to 4: only the dials 5 and 6 show something, 1, 1, −1, −1, 1 in turn',
                'Six boxes: follow a mark, the rods, invariant, one rod, the smallest room, restriction']),
    'vi': dict(
        sep='; ', beat='nhịp', beats='sau nhịp', lamp='đèn', first='số thứ nhất', height='độ cao', door='tấm phẳng', floor='mặt sàn', line='đường thẳng theo (1; 1; 2)', forward='tới trước', right='sang phải',
        size='cỡ', bag='trong túi', mix='pha từ túi:', whole='cả không gian', fine='hai chỗ đầu', out='bên ngoài',
        deg=['hằng số', 'bậc không quá 1', 'bậc không quá 2', 'bậc không quá 3'], dial='mặt số',
        road=[('Theo vết phấn', 'có ra khỏi phòng?'), ('Các thanh', 'có về hết trong phòng?'), ('Bất biến', 'đóng cửa được'), ('Một thanh', 'vector riêng'),
              ('Phòng nhỏ nhất', 'bỏ dần vào túi'), ('Thu hẹp', 'cỗ máy nhỏ hơn')],
        titles=['Mặt sàn nhìn từ trên xuống: vết phấn đi từ (1; 0) sang (1; 1), (0; 2) và (−2; 2), mỗi lúc một xa đèn',
                'Gian hầm nhìn từ phía trước: vết phấn ở số thứ nhất 0, độ cao 1, lên độ cao 2 trong cùng tấm phẳng, rồi sang số thứ nhất 1, độ cao 4, ra ngoài tấm phẳng',
                'Không gian với mặt sàn là một mặt phẳng nhạt màu, trên đó có vết phấn quay vòng, và một đường thẳng đi lên qua đèn với hai vết phấn ở (1; 1; 2) và (2; 2; 4)',
                'Ba cái túi: vết phấn (1; 1; 2) cần một chỗ, vết phấn (1; 0; 0) cần hai chỗ, vết phấn (0; 0; 1) cần ba chỗ',
                'Bốn ô lồng vào nhau với x³, 3x², 6x và 6, các mũi tên đều hướng vào trong',
                'Tám mặt số, năm hàng cho các nhịp từ 0 đến 4: chỉ mặt số 5 và 6 có số, lần lượt 1, 1, −1, −1, 1',
                'Sáu ô: theo vết phấn, các thanh, bất biến, một thanh, phòng nhỏ nhất, thu hẹp']),
}


def name(t, v):
    return '(' + t['sep'].join(str(x).replace('-', '\u2212') for x in v) + ')'


def lamp(s, x, y, r=9):
    s.dot(x, y, LAMP, r)
    s.ring(x, y, r + 4, colour=LAMP, width=2, dash='2 4')


def from_above(t, num):
    s = Sheet(700, 330)
    p = s.plane(350, 255, 95, (-2, 2), (0, 2), numbers=False)
    for i in (-2, -1, 1, 2):
        s.text(p(i, 0)[0], 275, str(i).replace('-', '\u2212'), GREY, size=14)
    for j, dy in ((1, 5), (2, 22)):  # the 2 stands lower, the dashed way runs at its height
        s.text(340, p(0, j)[1] + dy, j, GREY, at='end', size=14)
    way = marks(T, ON_FLOOR, 3)
    for a, b in zip(way, way[1:], strict=False):
        s.arrow(*p(*a[:2]), *p(*b[:2]), GREY, 2, '6 5')
    for k, (v, dx, dy, at) in enumerate(zip(way, (22, 22, 24, -4), (-14, 6, -16, -22), ('start', 'start', 'start', 'middle'), strict=True)):
        x, y = p(*v[:2])
        s.dot(x, y, ORANGE, 13, str(k))
        s.text(x + dx, y + dy, name(t, v), at=at, bold=True)
    lamp(s, *p(0, 0))
    s.text(p(2, 0)[0] + 26, 260, t['right'], at='start', size=15)
    s.text(p(0, 1)[0] - 14, p(0, 2.42)[1], t['forward'], at='end', size=15)
    return s


def bang(t, num):
    s = Sheet(700, 360)
    x0, y0, u, h = 300, 300, 150, 62

    def p(x, z):
        return x0 + u * x, y0 - h * z
    for x in range(-1, 3):
        s.line(*p(x, 0), *p(x, 4.3), PALE, 1)
        s.text(p(x, 0)[0], y0 + 28, str(x).replace('-', '\u2212'), size=14)
    for z in range(5):
        s.line(*p(-1, z), *p(2, z), PALE, 1)
        s.text(p(-1, z)[0] - 14, p(0, z)[1] + 5, z, size=14)
    s.rect(p(0, 0)[0] - 22, p(0, 4.4)[1], 44, 4.4 * h, BLUE, BLUE, 2, 4, .12)
    s.text(p(0, 0)[0], p(0, 4.4)[1] - 10, t['door'], bold=True)
    s.text(p(2, 0)[0], y0 + 50, t['first'], at='end', size=15)
    s.text(p(-1, 4)[0] - 14, p(0, 4.4)[1] - 10, t['height'], at='middle', size=15)
    way = [(v[0], v[2]) for v in marks(T, OLIVER, 2)]
    for a, b in zip(way, way[1:], strict=False):
        s.arrow(*p(*a), *p(*b), ORANGE, 3, head=13)
    for k, (v, full) in enumerate(zip(way, marks(T, OLIVER, 2), strict=True)):
        s.dot(*p(*v), INK, 12, str(k))
        s.text(p(*v)[0] + (-34 if k < 2 else 24), p(*v)[1] + 6, name(t, full), at='end' if k < 2 else 'start', bold=True)
    x, y = p(.3, 2.6)
    s.path(f'M{x} {y - 22} l5 12 l12 -6 l-5 12 l13 4 l-13 5 l5 12 l-12 -5 l-5 12 l-5 -12 l-12 5 l5 -12 l-13 -5 l13 -4 l-5 -12 l12 6 Z', LAMP, INK, 1.2)
    lamp(s, *p(0, 0))
    return s


def rooms(t, num):
    s = Sheet(700, 390)

    def at(v):
        x, y, z = v
        return 292 + 92 * x + 46 * y, 320 - 32 * y - 45 * z
    s.poly([at((-2.4, -1.2, 0)), at((2.8, -1.2, 0)), at((2.8, 2.5, 0)), at((-2.4, 2.5, 0))], BLUE, BLUE, 1.5, .1)
    s.line(*at((-.45, -.45, -.9)), *at((0, 0, 0)), ORANGE, 2, '4 5')
    s.line(*at((0, 0, 0)), *at((2.25, 2.25, 4.5)), ORANGE, 4)
    way = marks(T, ON_FLOOR, 3)
    for a, b in zip(way, way[1:], strict=False):
        s.arrow(*at(a), *at(b), BLUE, 2.5, head=11)
    for k, v in enumerate(way):
        x, y = at(v)
        s.dot(x, y, BLUE, 11, str(k))
        s.text(x + (0 if k == 3 else 17), y + (28 if k == 3 else 6), name(t, v), at='middle' if k == 3 else 'start', size=15)
    for k, v in enumerate(marks(T, ON_LINE, 1)):
        x, y = at(v)
        s.dot(x, y, ORANGE, 11, str(k))
        s.text(x + 18, y + 8, name(t, v), at='start', bold=True, size=15)
    lamp(s, *at((0, 0, 0)))
    x, y = at((2.25, 2.25, 4.5))
    s.text(x - 18, y + 8, t['line'], at='end', bold=True)
    s.text(*at((-2.0, -1.05, 0)), t['floor'], at='start', bold=True)
    return s


def bags(t, num):
    s = Sheet(700, 330)
    for i, (v, colour, word) in enumerate(((ON_LINE, ORANGE, t['size'] + ' 1'), (ON_FLOOR, BLUE, t['size'] + ' 2'), (ABOVE, INK, t['size'] + ' 3'))):
        x, bag = 20 + 226 * i, room(T, v)
        s.rect(x, 44, 208, 160, SAND, INK, 2, 14)
        s.text(x + 104, 28, word, bold=True, size=18)
        for k, w in enumerate(bag):
            s.cell(x + 34, 56 + 48 * k, 140, 40, name(t, w), colour, .2, bold=True)
        nxt = marks(T, bag[-1], 1)[1]
        if len(bag) < 3:
            how = ['2 · ' + name(t, bag[-1])] + ['\u2212 2 · ' + name(t, w) for w in bag[:-1]]
            s.text(x + 104, 236, f'{name(t, nxt)} =', bold=True)
            for k, line in enumerate(how):
                s.text(x + 104, 262 + 24 * k, line)
        else:
            s.text(x + 104, 236, t['whole'], bold=True)
    return s


def nested(t, num):
    s = Sheet(700, 300)
    boxes = ((20, 14, 660, 272, '1x³'), (190, 34, 476, 232, '3x²'), (350, 54, 302, 192, '6x'), (500, 74, 138, 152, '6'))
    for (x, y, w, h, _), op in zip(boxes, (.05, .12, .2, .3), strict=True):
        s.rect(x, y, w, h, BLUE, BLUE, 2, 12, op)
        s.rect(x, y, w, h, 'none', BLUE, 1.5, 12)
    mids = [105, 270, 425, 542]
    for (x, y, _, h, word), m, note in zip(boxes, mids, reversed(t['deg']), strict=True):
        s.text(x + 14, y + h - 10, note, at='start', size=14)
        s.text(m, 152, word.replace('1x', 'x'), bold=True, size=22)
    for a, b in zip(mids, mids[1:], strict=False):
        s.arrow(a + 26, 145, b - 28, 145, ORANGE, 3, head=13)
    s.arrow(558, 145, 596, 145, ORANGE, 3, head=13)
    s.text(609, 152, '0', bold=True, size=20)
    return s


def dials(t, num):
    s = Sheet(700, 350)
    s.text(104, 28, t['dial'], at='end', size=15)
    for d in range(8):
        s.text(150 + 70 * d, 28, d + 1, bold=True)
    for k, row in enumerate(knock(5, 4)):
        y = 68 + 60 * k
        s.text(104, y + 5, f"{t['beat']} {k}", at='end', size=15)
        for d, value in enumerate(row):
            on = d in (4, 5)
            s.add(f'<circle cx="{150 + 70 * d}" cy="{y}" r="24" fill="{BLUE if on else "none"}" fill-opacity=".18" stroke="{BLUE if on else GREY}" stroke-width="{2 if on else 1.2}"/>')
            s.text(150 + 70 * d, y + 5, num(value, 2) if not value else str(value).replace('-', '\u2212'), size=16 if value else 14, bold=bool(value))
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (from_above, bang, rooms, bags, nested, dials, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
