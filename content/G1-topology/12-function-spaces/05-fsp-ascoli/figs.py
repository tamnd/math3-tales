"""The eight pictures of G1 12.5: the suitcase that does not close, the waves, one stretch for a family, the zigzags, the six posts and the milk."""
from math import exp

import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import STAY, member, milk, nearest, second, tame, wave

BRASS, DARK, GREEN = '#d8b25c', '#8a6a24', '#2f8f6b'
ASCOLI = ('dealer', dict(h=140, coat='#2f5a5a', hair='#3b3b44'))
TEXT = {
    'en': dict(
        always='always', far='always 1, 2, 3, ...', fast='the waves', inp='input', ans='answer', stretch='shorter and shorter', one='one stretch for all', error='allowed error 1/2',
        mach='machine', zig='its zigzag', paper=('1/2', '1/4', '1/10'), side='side', row='an infinite row', stay='infinitely many stay', count=('9 zigzags', '81 zigzags', '59,049 zigzags'),
        post='posts', move='steps 1, 2 and 3: at most 1/10 each', first='first machine', second='second machine', time='time', temp='temperature', steps=('1 step', '2 steps', '5 steps', 'the true curve'), room='room',
        road=[('The lamp', 'answers run away'), ('Rule 1', 'two bounds at each input'), ('The slit', 'waves too fast'),
              ('Rule 2', 'one stretch for all'), ('81 zigzags', 'part of a row crowds'), ('Lid closed', 'a limit exists')],
        titles=['Ascoli beside an open suitcase, from which machines with the answers 1 to 9 rise like stairs, and the ninth has broken the lamp', 'On the left horizontal lines at the heights 1 to 5, on the right three waves of equal height, each twice as fast as the last',
                'On the left three waves near 0 with three stretches, each half as long as the last, on the right a fan of straight lines that stays inside the error over one stretch', 'Squared paper with a smooth graph and a zigzag that goes up, up, level and down',
                'Three sheets of paper with finer and finer squares, with an arrow from each to the next', 'Two graphs over a line with six posts, and a path from an input to the post, across the gap and back',
                'Three graphs of straight pieces for the milk, and a smooth curve below them', 'Six steps: the lamp, rule 1, the slit, rule 2, the zigzags, the closed lid']),
    'vi': dict(
        always='luôn đáp', far='luôn đáp 1, 2, 3, ...', fast='dãy sóng', inp='số đưa vào', ans='câu trả lời', stretch='đoạn ngày càng ngắn', one='một đoạn cho tất cả', error='sai số cho phép 1/2',
        mach='cỗ máy', zig='đường gấp khúc của nó', paper=('1/2', '1/4', '1/10'), side='cạnh ô', row='một dãy vô hạn', stay='vô hạn máy ở lại', count=('9 đường', '81 đường', '59 049 đường'),
        post='các cây cọc', move='mỗi bước 1, 2, 3: nhiều nhất 1/10', first='máy thứ nhất', second='máy thứ hai', time='thời gian', temp='nhiệt độ', steps=('1 bước', '2 bước', '5 bước', 'đường cong thật'), room='căn phòng',
        road=[('Chiếc đèn', 'câu trả lời chạy mất'), ('Điều luật 1', 'mỗi số có hai mức chặn'), ('Đường cưa', 'sóng quá nhanh'),
              ('Điều luật 2', 'một đoạn cho tất cả'), ('81 đường gấp khúc', 'một phần dãy dồn lại'), ('Nắp đóng', 'giới hạn tồn tại')],
        titles=['Ông Ascoli đứng cạnh chiếc vali mở, từ đó các máy đáp 1 đến 9 xếp cao dần như bậc thang, máy thứ chín làm vỡ đèn trần', 'Bên trái là những đường nằm ngang ở độ cao 1 đến 5, bên phải là ba con sóng cao bằng nhau, sóng sau nhanh gấp đôi sóng trước',
                'Bên trái là ba con sóng ở gần 0 với ba đoạn, đoạn sau dài bằng nửa đoạn trước, bên phải là chùm đường thẳng ở trong mức sai số trên cùng một đoạn', 'Giấy kẻ ô có một đồ thị trơn và một đường gấp khúc đi lên, đi lên, đi ngang rồi đi xuống',
                'Ba tờ giấy có ô ngày càng nhỏ, có mũi tên từ tờ này sang tờ kia', 'Hai đồ thị trên một đoạn có sáu cây cọc, và lối đi từ số đưa vào đến cọc, qua chỗ lệch rồi quay về',
                'Ba đồ thị gồm những khúc thẳng cho cốc sữa, bên dưới là một đường cong trơn', 'Sáu bước: chiếc đèn, điều luật 1, đường cưa, điều luật 2, các đường gấp khúc, nắp đóng']),
}


def one(t, num):
    s = Sheet(700, 430)
    s.rect(30, 400, 640, 12, '#b98a55')
    s.line(612, 0, 612, 44, INK, 2.5)
    s.path('M572 92Q612 14 652 92z', '#f6e3a1', DARK, 2.5)
    s.path('M596 64L606 74L600 82L614 92', 'none', INK, 2)
    # the open case, cut away in front: the lid stands behind, the rim is at the height 290
    s.path('M150 290L176 222H678L664 290z', '#c98f62', '#5a3820', 3)
    s.path('M150 290V390Q150 400 160 400H654Q664 400 664 390V290', '#f0dfc6', '#5a3820', 9)
    for i in range(9):
        x, y = 164 + 47 * i, 358 - 33 * i
        s.line(x + 32, y + 34, x + 32, 394, '#cdb994', 2)
    for i in range(9):
        x, y = 164 + 47 * i, 358 - 33 * i
        s.rect(x, y, 66, 34, BRASS, DARK, 2, r=6)
        s.rect(x + 34, y + 5, 26, 24, '#fff', DARK, 1.5, r=3)
        s.text(x + 47, y + 23, i + 1, bold=True, size=17)
    s.text(238, 60, t['always'] + ' 9', at='start', size=17)
    s.arrow(330, 66, 530, 88, GREY, 1.5)
    s.add(kit.person(ASCOLI, 88, 400, 1.35, 1, 20))
    return s


def frame(s, x0, y0, w, h, t):
    s.arrow(x0, y0, x0 + w + 18, y0, GREY, 1.5, head=8)
    s.text(x0 + w + 14, y0 + 24, t['inp'], at='end', size=15)


def two(t, num):
    s = Sheet(700, 350)
    s.text(170, 30, t['far'], bold=True)
    s.arrow(60, 300, 60, 46, GREY, 1.5, head=8)
    frame(s, 60, 300, 230, 250, t)
    for k in range(1, 6):
        y = 300 - 42 * k
        s.line(60, y, 280, y, BLUE, 3.2)
        s.text(50, y + 5, k, at='end', size=15)
    s.arrow(300, 120, 300, 56, ORANGE, 2.5)
    s.text(520, 30, t['fast'], bold=True)
    for k, c in ((1, BLUE), (2, ORANGE), (3, GREEN)):
        y0 = 90 + 92 * (k - 1)
        s.line(400, y0, 640, y0, '#d5d5d5', 1.2)
        s.line(400, y0 - 34, 640, y0 - 34, GREY, 1, '4 5')
        s.line(400, y0 + 34, 640, y0 + 34, GREY, 1, '4 5')
        s.curve([(400 + 240 * i / 400, y0 - 34 * wave(k, i / 400)) for i in range(401)], c, 3)
        s.text(388, y0 - 29, '1', at='end', size=15)
        s.text(388, y0 + 39, num(-1), at='end', size=15)
        s.text(650, y0 + 6, 's', at='start', colour=c, bold=True, size=20)
        s.text(662, y0 + 12, k, at='start', colour=c, bold=True, size=15)
    s.text(400, 338, '0', size=15)
    s.text(640, 338, '1', size=15)
    return s


def three(t, num):
    s = Sheet(700, 370)
    s.text(190, 26, t['stretch'], bold=True)
    x0, y0, u, v = 60, 190, 2800, 220
    s.rect(x0, y0 - v / 2, 270, v, BLUE, opacity=.08)
    s.line(x0, y0, x0 + 270, y0, GREY, 1.5)
    for k, c in ((3, GREEN), (2, ORANGE), (1, BLUE)):
        end = 1 / (6 * 2**k)
        pts = [(x0 + u * i * .12 / 600, y0 - v * wave(k, i * .12 / 600)) for i in range(601)]
        top = next(i for i, p in enumerate(pts) if p[1] < y0 - v / 2 - 9)
        s.curve(pts[:top + 1], c, 3.2)
        s.line(x0 + u * end, y0 - v / 2, x0 + u * end, 300, c, 1.2, '4 5')
        s.dot(x0 + u * end, y0 - v / 2, c, 5)
        s.line(x0, 334 - 14 * k, x0 + u * end, 334 - 14 * k, c, 6)
        s.text(x0 + u * end, 356, f'1/{6 * 2**k}', size=15, colour=c, bold=True)
    s.text(x0, 356, '0', size=15)
    s.text(525, 26, t['one'], bold=True)
    x1, w = 525, 460
    s.rect(x1 - 145, y0 - v / 2, 290, v, BLUE, opacity=.08)
    s.line(x1 - 145, y0, x1 + 145, y0, GREY, 1.5)
    for a in (-2, -1.5, -1, -.5, .5, 1, 1.5, 2):
        s.line(x1 - w * .25, y0 + a * v * .25, x1 + w * .25, y0 - a * v * .25, BLUE, 2.4)
    for q in (-1, 1):
        s.line(x1 + q * w * .25, y0 - v / 2, x1 + q * w * .25, 326, ORANGE, 1.2, '4 5')
    s.line(x1 - w * .25, 326, x1 + w * .25, 326, ORANGE, 6)
    for q, name in ((-1, num(-1) + '/4'), (0, '0'), (1, '1/4')):
        s.text(x1 + q * w * .25, 356, name, size=15)
    s.text(340, y0 - v / 2 + 5, '1/2', at='start', size=15)
    s.text(340, y0 + v / 2 + 5, num(-1) + '/2', at='start', size=15)
    s.text(400, 56, t['error'], size=15, colour=GREY)
    return s


def four(t, num):
    s = Sheet(700, 420)
    x, y = lambda v: 84 + 360 * v, lambda v: 300 - 360 * v
    for k in range(5):
        s.line(x(k / 4), y(.75), x(k / 4), y(-.25), '#c9d3df', 1.3)
    for k in range(-1, 4):
        s.line(x(0), y(k / 4), x(1), y(k / 4), GREY if k == 0 else '#c9d3df', 1.6 if k == 0 else 1.3)
        s.text(72, y(k / 4) + 5, num(-1) + '/4' if k < 0 else ('0', '1/4', '1/2', '3/4')[k], at='end', size=15)
    z = nearest(tame, 4)
    s.curve([(x(k / 4), y(v / 4)) for k, v in enumerate(z)], ORANGE, 4)
    s.curve([(x(i / 200), y(tame(i / 200))) for i in range(201)], BLUE, 4)
    for k, v in enumerate(z):
        s.line(x(k / 4), y(v / 4), x(k / 4), y(tame(k / 4)), INK, 2)
        s.dot(x(k / 4), y(v / 4), ORANGE, 7)
        s.text(x(k / 4), 412, ('0', '1/4', '1/2', '3/4', '1')[k], size=15)
    s.line(470, 150, 504, 150, BLUE, 4)
    s.text(514, 155, t['mach'], at='start', size=15)
    s.line(470, 184, 504, 184, ORANGE, 4)
    s.text(514, 189, t['zig'], at='start', size=15)
    return s


def five(t, num):
    s = Sheet(700, 330)
    s.text(350, 28, t['row'], bold=True)
    s.arrow(330, 40, 160, 62)
    for i, m in enumerate((2, 4, 10)):
        x0, y0, w = 40 + 225 * i, 72, 170
        s.rect(x0, y0, w, w, '#fff', INK, 2)
        for k in range(1, m):
            s.line(x0 + w * k / m, y0, x0 + w * k / m, y0 + w, '#c9d3df', 1)
            s.line(x0, y0 + w * k / m, x0 + w, y0 + w * k / m, '#c9d3df', 1)

        def at(px, py, x0=x0, y0=y0, w=w):
            return x0 + w * px, y0 + w * (1 - py)
        for q in range(STAY[m]):
            s.curve([at(j / 60, member(q)(j / 60)) for j in range(61)], BLUE, 1.6)
        z = nearest(member(0), m)
        s.curve([at(k / m, v / m) for k, v in enumerate(z)], ORANGE, 3)
        s.text(x0 + w / 2, 268, f"{t['side']} {t['paper'][i]}", size=15)
        s.text(x0 + w / 2, 290, t['count'][i], size=15, bold=True)
        if i < 2:
            s.arrow(x0 + w + 8, y0 + w / 2, x0 + w + 48, y0 + w / 2, INK, 2.5)
    s.text(350, 320, t['stay'], size=15, colour=BLUE, bold=True)
    return s


def six(t, num):
    # one unit is 500 long in both directions, so the picture is to scale
    s = Sheet(700, 390)
    x, y = lambda v: 50 + 500 * v, lambda v: 310 - 500 * v
    f, g = lambda v: y(tame(v)), lambda v: y(second(v))
    s.line(x(0), 310, x(1), 310, GREY, 2)
    for k in range(6):
        s.line(x(k / 5), 310, x(k / 5), f(k / 5), '#cbb59c', 1.5, '4 5')
        s.rect(x(k / 5) - 5, 304, 10, 26, '#b07a45', '#6b4423', 1.5)
        s.text(x(k / 5), 350, ('0', '1/5', '2/5', '3/5', '4/5', '1')[k], size=15)
    s.curve([(x(i / 200), f(i / 200)) for i in range(201)], BLUE, 3.5)
    s.curve([(x(i / 200), g(i / 200)) for i in range(201)], ORANGE, 3.5)
    a, p = .49, .4
    s.line(x(a), 310, x(a), f(a), GREY, 1, '3 5')
    s.dot(x(a), 310, INK, 6)
    s.arrow(x(a), f(a) - 11, x(p), f(p) - 11, GREEN, 3)
    s.arrow(x(p), f(p), x(p), g(p), GREEN, 3)
    s.arrow(x(p), g(p) + 13, x(a), g(a) + 13, GREEN, 3)
    s.text(x(.44), f(.44) - 22, '1', bold=True, colour=GREEN)
    s.text(x(p) - 10, (f(p) + g(p)) / 2 + 6, '2', at='end', bold=True, colour=GREEN)
    s.text(x(.455), g(.44) + 40, '3', bold=True, colour=GREEN)
    s.text(50, 40, t['move'], at='start', colour=GREEN, bold=True, size=15)
    s.text(x(1) + 10, f(1) + 2, t['first'], at='start', colour=BLUE, bold=True, size=15)
    s.text(x(1) + 10, g(1) + 12, t['second'], at='start', colour=ORANGE, bold=True, size=15)
    s.text(x(.5), 378, t['post'], size=15)
    return s


def seven(t, num):
    s = Sheet(700, 370)
    x, y = lambda v: 110 + 420 * v, lambda v: 310 - 250 * v
    s.arrow(110, 310, 570, 310, GREY, 1.5, head=8)
    s.arrow(110, 310, 110, 30, GREY, 1.5, head=8)
    s.line(110, y(1), 545, y(1), GREY, 1.2, '4 6')
    s.text(120, 32, t['temp'], at='start', size=15)
    s.text(340, 354, t['time'], size=15)
    s.text(98, y(1) + 5, '1', at='end', size=15)
    s.text(98, y(0) + 5, '0', at='end', size=15)
    s.text(x(1), 334, '1', size=15)
    for n, c, w in ((1, '#9db9dc', 3), (2, BLUE, 3), (5, GREEN, 3)):
        s.curve([(x(k / n), y(v)) for k, v in enumerate(milk(n))], c, w)
        for k, v in enumerate(milk(n)):
            s.dot(x(k / n), y(v), c, 4)
    s.curve([(x(i / 100), y(1 - exp(-i / 100))) for i in range(101)], ORANGE, 3.5)
    ends = (y(1), y(.75), y(.672) + 2, y(.632) + 14)
    for name, yy, c in zip(t['steps'], ends, ('#5f86b8', BLUE, GREEN, ORANGE), strict=True):
        s.text(x(1) + 14, yy + (22 if yy == y(1) else 5), name, at='start', size=15, colour=c, bold=True)
    s.text(x(1) + 14, y(1) - 8, t['room'], at='start', size=15, colour=GREY)
    return s


def eight(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, (pic, title) in enumerate(zip((one, two, three, four, five, six, seven, eight), t['titles'], strict=True), 1):
        pic(t, num).save(f'{i:02d}', lang, title)


both(draw, TEXT)
