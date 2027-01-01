"""The six pictures of A2 4.5, drawn from the plates and rods in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ONE, RODS, THREE, TURN, V1, V2, apply, plate

GREEN = '#3f7f5f'
WOOD = '#c99b5f'
TEXT = {
    'en': dict(
        sep=', ', plan='as Oliver had planned', left='as the carrier left them', first='find a line', second='close it, find the next', third='the last rod',
        point='the point 0', line='V1, the line', plane='V2, the plane', space='V3, the whole space', start='at the start', beat='beat',
        road=[('A real root?', 'of the polynomial'), ('A line', 'a cupboard for one rod'), ('A plane', 'a cupboard for two rods'), ('Close it', 'it counts no more'),
              ('All stored', 'only yes: triangle')],
        yes='yes', no='no', again='go on with the smaller machine',
        titles=['A plane with the falling line of v1 = (1, −1), which goes to 2v1, and v2 = (1, 0), which goes to 2v2 + v1 = (3, −1)',
                'On the left two cupboards side by side with one rod each, and Oliver; on the right a small cupboard V1 inside a large one V2',
                'Three plates: in the first the corner 2 for the first rod is marked, in the second the remaining two by two plate with 2, 1, 0, 2, in the third the whole triangle 2 0 1, 0 2 −1, 0 0 2',
                'A flag in space: a point, a vertical line through it, a pale plane that contains the line, and a frame for the space',
                'A plane with a rod that stands at right angles to its old place after every beat, back at the start after four',
                'The question whether there is a real root, with two exits: yes leads to a line, no to a plane; both lead to the box close it, from there one arrow goes back to the question and one to the end, all rods stored']),
    'vi': dict(
        sep='; ', plan='dự định của Oliver', left='cách người chở hàng để lại', first='tìm một đường', second='đóng lại, tìm đường tiếp', third='thanh cuối cùng',
        point='điểm 0', line='V1, đường thẳng', plane='V2, mặt phẳng', space='V3, cả không gian', start='lúc đầu', beat='nhịp',
        road=[('Có nghiệm thực?', 'của đa thức'), ('Một đường thẳng', 'tủ cho một thanh'), ('Một mặt phẳng', 'tủ cho hai thanh'), ('Đóng lại', 'không tính nữa'),
              ('Cất xong', 'toàn có: tam giác')],
        yes='có', no='không', again='làm tiếp với cỗ máy nhỏ hơn',
        titles=['Mặt phẳng với đường thẳng đi xuống của v1 = (1; −1), thanh này sang 2v1, và v2 = (1; 0) sang 2v2 + v1 = (3; −1)',
                'Bên trái là hai chiếc tủ cạnh nhau, mỗi tủ một thanh, và Oliver; bên phải là tủ nhỏ V1 nằm trong tủ lớn V2',
                'Ba tấm biển: tấm đầu đánh dấu số 2 ở góc cho thanh thứ nhất, tấm thứ hai là phần còn lại hai nhân hai với 2, 1, 0, 2, tấm thứ ba là cả tam giác 2 0 1, 0 2 −1, 0 0 2',
                'Một lá cờ trong không gian: một điểm, một đường thẳng đứng đi qua điểm, một mặt phẳng nhạt màu chứa đường thẳng, và khung của không gian',
                'Mặt phẳng với một thanh, sau mỗi nhịp lại vuông góc với vị trí cũ, sau bốn nhịp thì về chỗ ban đầu',
                'Câu hỏi có nghiệm thực hay không, với hai lối ra: có thì sang một đường thẳng, không thì sang một mặt phẳng; cả hai dẫn tới ô đóng lại, từ đó một mũi tên trở về câu hỏi và một mũi tên tới đích, cất xong mọi thanh']),
}


def minus(v):
    return str(v).replace('-', '\u2212')


def band(s, a, b, c, d, colour, width):
    s.path(f'M{a:.1f} {b:.1f}L{c:.1f} {d:.1f}', stroke=colour, width=width, extra='stroke-opacity=".25"')


def one_line(t, num):
    s = Sheet(700, 350)
    p = s.plane(215, 90, 82, (-1, 4), (-2, 0), num=minus, numbers=False)
    band(s, *p(-.6, .6), *p(2.6, -2.6), BLUE, 12)
    s.arrow(*p(0, 0), *p(*apply(ONE, V1)), BLUE, 3)
    s.arrow(*p(0, 0), *p(*V1), INK, 4)
    s.arrow(*p(2, 0), *p(*apply(ONE, V2)), GREY, 2, '3 5')
    s.arrow(*p(0, 0), *p(*apply(ONE, V2)), ORANGE, 3, '7 5')
    s.arrow(*p(0, 0), *p(*V2), ORANGE, 4.5)
    x, y = p(*V1)
    s.text(x - 12, y + 16, 'v1', at='end', bold=True, size=18)
    x, y = p(2, -2)
    s.text(x - 14, y + 16, '2v1', at='end', bold=True, size=18)
    x, y = p(*V2)
    s.text(x, y - 14, 'v2', bold=True, size=18)
    x, y = p(3, -1)
    s.text(x + 12, y + 20, 'v1 + 2v2', bold=True, size=18)
    return s


def cupboard(s, x, y, w, h, words):
    """A cupboard with a base line at y."""
    s.rect(x, y - h, w, h, WOOD, INK, 2, 5, .28)
    s.rect(x - 5, y - h - 9, w + 10, 9, WOOD, INK, 2, 3, .6)
    s.text(x + w / 2, y - h + 24, words, bold=True)


def rod(s, x, y, h, colour, words):
    s.line(x, y, x, y - h, colour, 7)
    s.text(x + 11, y - h / 2 + 5, words, at='start', bold=True)


def cupboards(t, num):
    s = Sheet(700, 290)
    s.line(20, 250, 680, 250, GREY, 2)
    for k, c in enumerate((BLUE, ORANGE)):
        cupboard(s, 130 + 110 * k, 250, 88, 130, '')
        rod(s, 166 + 110 * k, 244, 84, c, f'v{k + 1}')
    s.add(kit.person('oliver', 72, 250, .8, look=1))
    cupboard(s, 440, 250, 200, 178, 'V2')
    cupboard(s, 456, 248, 96, 126, 'V1')
    rod(s, 496, 242, 74, BLUE, 'v1')
    rod(s, 590, 244, 110, ORANGE, 'v2')
    s.text(230, 278, t['plan'], size=16)
    s.text(540, 278, t['left'], size=16)
    return s


def steps(t, num):
    s = Sheet(700, 250)
    full = plate(THREE, RODS)
    w, h = 54, 46
    for k, (x0, words) in enumerate(((30, t['first']), (269, t['second']), (508, t['third']))):
        for i in range(3):
            for j in range(3):
                known = j <= k
                mine = i == j and known
                old = j < k
                c = (BLUE, GREEN, ORANGE)[j]
                s.cell(x0 + j * w, 50 + i * h, w, h, minus(full[i][j]) if known else '', PALE if i > j and known else c if known else SAND, .9 if i > j and known else .16 if old and not mine else .38 if mine else .2, bold=mine or (i > j and known))
        if k < 2:
            s.rect(x0 + (k + 1) * w, 50 + (k + 1) * h, (2 - k) * w, (2 - k) * h, 'none', INK, 2, 3)
            s.arrow(x0 + 3 * w + 12, 50 + 1.5 * h, x0 + 239 - 12, 50 + 1.5 * h, GREY, 2.5)
        s.text(x0 + 1.5 * w, 30, f'v{k + 1}', bold=True, size=18)
        s.text(x0 + 1.5 * w, 222, words, size=16)
    return s


def flag(t, num):
    s = Sheet(700, 412)
    x0, y0, u = 265, 316, 74

    def p(x, y, z):
        """Oblique view: x to the right, y up to the right, z upwards."""
        return x0 + u * (x + .55 * y), y0 - u * (z + .32 * y)
    a, b = (-3.2, -.3, -1), (2.4, 2, 3.4)  # wide enough that no dashed line of the box runs through a label
    c = [[(a[0], b[0])[i], (a[1], b[1])[j], (a[2], b[2])[k]] for i in (0, 1) for j in (0, 1) for k in (0, 1)]
    for m in range(8):
        for n in range(m + 1, 8):
            if sum(x != y for x, y in zip(c[m], c[n], strict=True)) == 1:
                s.line(*p(*c[m]), *p(*c[n]), GREY, 1, '4 5')
    s.poly([p(0, 0, 0), p(1.9, 1.9, 0), p(1.9, 1.9, 3), p(0, 0, 3)], GREEN, GREEN, 1.5, .2)
    s.line(*p(0, 0, -.5), *p(0, 0, 3.4), BLUE, 4)
    v = RODS
    for r, c2, words, dx, dy, at in ((v[0], INK, 'v1', -12, 4, 'end'), (v[1], GREEN, 'v2', 10, 18, 'start'), (v[2], ORANGE, 'v3', 10, 16, 'start')):
        s.arrow(*p(0, 0, 0), *p(*r), c2, 4)
        x, y = p(*r)
        s.text(x + dx, y + dy, words, at=at, bold=True, size=17)
    s.dot(*p(0, 0, 0), INK, 7)
    s.text(p(0, 0, 0)[0] - 14, p(0, 0, 0)[1] - 4, t['point'], at='end')
    s.text(p(0, 0, 2.4)[0] - 14, p(0, 0, 2.4)[1], t['line'], at='end', bold=True)
    s.text(p(1, 1, 2.3)[0] - 26, p(1, 1, 2)[1], t['plane'], bold=True)
    s.text(p(2.4, 2, 0)[0] + 12, p(2.4, 2, 1.6)[1], t['space'], at='start', size=15)
    return s


def quarter(t, num):
    s = Sheet(700, 330)
    p = s.plane(350, 165, 44, (-4, 4), (-3, 3), num=minus, numbers=False)
    v = (3, 1)
    for k in range(4):
        x, y = p(*v)
        s.arrow(*p(0, 0), x, y, ORANGE if not k else BLUE, 4 if not k else 2.8)
        s.text(x + (v[0] > 0) * 12 - (v[0] < 0) * 12, y + (16 if v[1] < 0 else -6), t['start'] if not k else f"{t['beat']} {k}", at='start' if v[0] > 0 else 'end', bold=True)
        v = apply(TURN, v)
    for k in range(4):
        a = 18.43 + 90 * k
        s.arc(*p(0, 0), 30, a + 8, a + 82, GREY, 2)
    return s


def road(t, num):
    s = Sheet(700, 250)
    mid = 145
    for (x, y, w), (title, line) in zip(((8, mid, 138), (194, mid - 48, 168), (194, mid + 48, 168), (396, mid, 126), (566, mid, 126)), t['road'], strict=True):
        s.rect(x, y - 33, w, 66, SAND, INK, r=9)
        s.text(x + w / 2, y - 5, title, bold=True)
        s.text(x + w / 2, y + 17, line, size=14)
    for g, word, colour in ((-1, t['yes'], BLUE), (1, t['no'], ORANGE)):
        s.arrow(150, mid + 12 * g, 190, mid + 40 * g, colour, 2.5)
        s.text(166, mid + 26 * g + (-10 if g < 0 else 22), word, colour, at='end', bold=True, size=15)
        s.arrow(366, mid + 40 * g, 392, mid + 14 * g, INK, 2)
    s.arrow(526, mid, 562, mid, INK, 2)
    s.line(459, mid - 37, 459, 34, INK, 2)
    s.line(459, 34, 77, 34, INK, 2)
    s.arrow(77, 34, 77, mid - 37, INK, 2)
    s.text(268, 24, t['again'], size=15)
    return s


def draw(lang, t, num):
    for k, (make, title) in enumerate(zip((one_line, cupboards, steps, flag, quarter, road), t['titles'], strict=True), 1):
        make(t, num).save(f'{k:02}', lang, title)


both(draw, TEXT)
