"""The pictures of A2 10.7: turning pointers, mirror images, and two meters in one box."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import FOUR, ONE, SWAP, TWO, A, new

TEXT = {
    'en': dict(
        turns=['no turn', 'an eighth', 'a quarter'], foot='both feet', dial='reading', left='left foot', right='right foot', mirror='in the mirror', prod='product',
        same='the same as before the turn', real='real numbers', total='sum −4', im='part with i',
        rods=['(1, 0), (0, 1)', '(1, i), (1, −i)', '(1, 0), (−i/2, 1)'], clear=['not cleared', 'two pluses', 'two pluses'],
        c='c =', floors=['2, i over −i, 2', '0, i over −i, 0'], show='reading of (1, c)', dot='dot product 4', area='area 2', part='4 + 2i',
        u='u = (3, 1)', v='v = (1, 1)', iu='iu = (−1, 3)',
        road=[('Old rule', 'a turn flips the plus'), ('Mirror', 'left foot conjugated'), ('Real readings', 'the i cancels'),
              ('New rods', 'mirror and transpose'), ('Inertia', 'plus and minus stay'), ('Two meters', 'dot product and area')],
        titles=['Three positions of a pointer and the three readings 4, 4i and −4 of the old rule',
                'A pointer turned to the left, its mirror image turned to the right, and a product that has not turned',
                'The numbers −2 + 2i and −2 − 2i in the plane of the complex numbers and their sum −4',
                'Three plates of one Hermitian form',
                'Two curves of readings: one between 2 and 6, one between −2 and 2',
                'Two arrows with their dot product and with their area, and one arrow after a quarter turn',
                'Six steps from a plus that turns over to a symmetric and an alternating part']),
    'vi': dict(
        turns=['chưa quay', 'một phần tám vòng', 'một phần tư vòng'], foot='hai chân', dial='số chỉ', left='chân trái', right='chân phải', mirror='trong gương', prod='tích',
        same='y như trước khi quay', real='số thực', total='tổng −4', im='phần có i',
        rods=['(1; 0), (0; 1)', '(1; i), (1; −i)', '(1; 0), (−i/2; 1)'], clear=['chưa dọn', 'hai dấu cộng', 'hai dấu cộng'],
        c='c =', floors=['2, i trên −i, 2', '0, i trên −i, 0'], show='số chỉ của (1; c)', dot='tích vô hướng 4', area='diện tích 2', part='4 + 2i',
        u='u = (3; 1)', v='v = (1; 1)', iu='iu = (−1; 3)',
        road=[('Quy tắc cũ', 'quay là mất dấu cộng'), ('Tấm gương', 'chân trái lấy liên hợp'), ('Số chỉ thực', 'phần có i triệt tiêu'),
              ('Bộ thước mới', 'chuyển vị và liên hợp'), ('Quán tính', 'dấu cộng, trừ giữ nguyên'), ('Hai máy đo', 'tích vô hướng, diện tích')],
        titles=['Ba vị trí của cái que và ba số chỉ 4, 4i, −4 theo quy tắc cũ',
                'Cái que quay sang trái, ảnh trong gương quay sang phải, và tích không hề quay',
                'Hai số −2 + 2i và −2 − 2i trên mặt phẳng phức và tổng −4 của chúng',
                'Ba tấm biển của cùng một dạng Hermite',
                'Hai đường cong số chỉ: một đường nằm giữa 2 và 6, một đường nằm giữa −2 và 2',
                'Hai mũi tên với tích vô hướng, với diện tích, và một mũi tên sau khi quay một phần tư vòng',
                'Sáu bước từ dấu cộng bị lật đến phần đối xứng và phần thay phiên']),
}


def disc(s, x, y, r, angle, colour, width=4, ghost=None):
    s.ring(x, y, r, colour=INK, width=1.5, dash='')
    s.line(x - r, y, x + r, y, GREY, 1)
    if ghost is not None:
        s.line(x, y, x + .8 * r * cos(ghost), y - .8 * r * sin(ghost), GREY, 2, dash='5 4')
    s.arrow(x, y, x + .85 * r * cos(angle), y - .85 * r * sin(angle), colour, width, head=13)
    s.dot(x, y, INK, 3.5)


def turning(t, num):
    s = Sheet(700, 350)
    s.text(18, 130, t['foot'], at='start', bold=True)
    s.text(18, 285, t['dial'], at='start', bold=True)
    for k, words in enumerate(('4', '4i', '−4')):
        x = 190 + 195 * k
        s.text(x, 30, t['turns'][k], size=17)
        disc(s, x, 110, 55, k * pi / 4, BLUE)
        disc(s, x, 265, 55, k * pi / 2, ORANGE)
        s.text(x, 343, words, bold=True, size=20)
    return s


def mirrored(t, num):
    s = Sheet(700, 250)
    a = pi * 7 / 36
    disc(s, 110, 110, 60, -a, BLUE, ghost=a)
    s.text(110, 200, t['left'], bold=True)
    s.text(110, 222, t['mirror'])
    s.text(218, 118, '·', size=34, bold=True)
    disc(s, 325, 110, 60, a, INK)
    s.text(325, 200, t['right'], bold=True)
    s.text(433, 118, '=', size=28, bold=True)
    disc(s, 540, 110, 60, 0, ORANGE)
    s.text(540, 200, t['prod'], bold=True)
    s.text(540, 222, t['same'])
    return s


def cross(t, num):
    s = Sheet(700, 330)
    def q(x, y):
        return 470 + 75 * x, 160 - 55 * y
    s.arrow(*q(-5.2, 0), *q(2.2, 0), GREY, 1.5)
    s.arrow(*q(0, -2.8), *q(0, 2.7), GREY, 1.5)
    for k in (-5, -4, -3, -2, -1, 1):
        s.line(q(k, 0)[0], 156, q(k, 0)[0], 164, GREY, 1.5)
    for k in (-2, -1, 1, 2):
        s.line(466, q(0, k)[1], 474, q(0, k)[1], GREY, 1.5)
        s.text(484, q(0, k)[1] + 5, {1: 'i', -1: '−i'}.get(k, f'{k}i'.replace('-', '−')), at='start', size=15)
    s.line(*q(-2, 2), *q(-4, 0), GREY, 1.5, dash='5 4')
    s.line(*q(-2, -2), *q(-4, 0), GREY, 1.5, dash='5 4')
    s.arrow(*q(0, 0), *q(-4, 0), ORANGE, 5, head=15)
    s.arrow(*q(0, 0), *q(-2, 2), BLUE, 4, head=14)
    s.arrow(*q(0, 0), *q(-2, -2), INK, 4, head=14)
    s.text(q(-2, 2)[0], q(-2, 2)[1] - 10, '−2 + 2i', bold=True, size=18)
    s.text(q(-2, -2)[0], q(-2, -2)[1] + 24, '−2 − 2i', bold=True, size=18)
    s.text(q(-4, 0)[0] - 8, 140, t['total'], bold=True, size=18, at='end')
    s.text(640, 192, t['real'])
    s.text(484, 22, t['im'], at='start')
    return s


def plates(t, num):
    s = Sheet(700, 210)
    rows = ([['2', 'i'], ['−i', '2']], [['2', '0'], ['0', '6']], [['2', '0'], ['0', '3/2']])
    for k, m in enumerate(rows):
        x = 62 + 232 * k
        s.text(x + 56, 34, t['rods'][k], bold=True)
        s.matrix(x, 62, m, fill=lambda i, j, k=k: (ORANGE, .3) if i == j and k else (BLUE, .12))
        s.text(x + 56, 175, t['clear'][k])
    return s


def readings(t, num):
    s = Sheet(700, 360)
    x0, wide, y0, unit = 70, 400, 240, 34
    def q(a, v):
        return x0 + wide * a / (2 * pi), y0 - unit * v
    for v in range(-2, 7):
        s.line(x0, q(0, v)[1], x0 + wide, q(0, v)[1], GREY, 2 if v == 0 else .6)
        if v % 2 == 0:
            s.text(x0 - 12, q(0, v)[1] + 5, num(v), at='end')
    for k, words in enumerate(('1', 'i', '−1', '−i', '1')):
        x = x0 + wide * k / 4
        s.line(x, q(0, 6)[1], x, q(0, -2)[1], GREY, .6)
        s.text(x, 334, words, bold=True)
    s.text(x0 - 12, 334, t['c'], at='end')
    s.text(x0 - 30, 18, t['show'], at='start')
    for plate, colour, y, words in ((A, BLUE, 4, t['floors'][0]), (SWAP, ORANGE, 0, t['floors'][1])):
        points = []
        for k in range(97):
            a = 2 * pi * k / 96
            points.append(q(a, y - 2 * sin(a)))
        s.curve(points, colour, 4)
        for k in range(4):
            c = ((1, 0), (0, 1), (-1, 0), (0, -1))[k]
            value = new(plate, ((1, 0), c), ((1, 0), c))
            assert value[1] == 0 and abs(float(value[0]) - (y - 2 * sin(pi * k / 2))) < 1e-9
            s.dot(*q(pi * k / 2, float(value[0])), colour, 6)
        s.text(x0 + wide + 18, q(0, y)[1] + 6, words, at='start', bold=True)
    assert len(FOUR) == 4
    return s


def box(t, num):
    s = Sheet(700, 360)
    a, b = tuple(map(int, ONE)), tuple(map(int, TWO))
    dot, area = a[0] * b[0] + a[1] * b[1], a[0] * b[1] - a[1] * b[0]
    assert (dot, area) == (4, 2)
    s.text(350, 34, t['part'], bold=True, size=24)
    s.line(325, 48, 175, 76, INK, 1.5)
    s.line(375, 48, 525, 76, INK, 1.5)
    s.text(175, 98, t['dot'], bold=True, size=18)
    s.text(525, 98, t['area'], bold=True, size=18)
    for x0, kind in ((110, 0), (440, 1)):
        def q(x, y, x0=x0):
            return x0 + 56 * x, 320 - 56 * y
        for k in range(-1, 5):
            s.line(*q(k, 0), *q(k, 3), GREY, .6)
            if 0 <= k <= 3:
                s.line(*q(-1, k), *q(4, k), GREY, .6)
        s.rect(q(1, 1)[0] - 46, q(1, 1)[1] - 30, 78, 21, 'white')
        if kind:
            s.poly([q(0, 0), q(*a), q(a[0] + b[0], a[1] + b[1]), q(*b)], ORANGE, ORANGE, 1.2, opacity=.3)
            s.arrow(*q(0, 0), *q(-a[1], a[0]), BLUE, 3, dash='7 5', head=13)
            s.text(q(-1, 3)[0] - 12, q(-1, 3)[1] - 12, t['iu'], at='start', bold=True)
        s.arrow(*q(0, 0), *q(*a), BLUE, 4, head=14)
        s.arrow(*q(0, 0), *q(*b), INK, 4, head=14)
        s.dot(*q(0, 0), INK, 4)
        s.text(q(3, 0)[0], 342, t['u'], bold=True)
        s.text(q(1, 1)[0] - 8, q(1, 1)[1] - 14, t['v'], bold=True)
    return s


def draw(lang, t, num):
    road = Sheet(700, 210)
    road.road(t['road'])
    for k, picture in enumerate((turning(t, num), mirrored(t, num), cross(t, num), plates(t, num), readings(t, num), box(t, num), road)):
        picture.save(f'{k + 1:02d}', lang, t['titles'][k])


if __name__ == '__main__':
    both(draw, TEXT)
