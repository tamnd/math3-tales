"""The eight pictures of G1 12.4: the machine with two slots, the rider on the mountain, the factory and the film of a rope."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import FRAMES, axes

BRASS, DARK = '#d8b25c', '#8a6a24'
TEXT = {
    'en': dict(
        wide='wide slot: a machine', narrow='narrow slot: a number', answer='answer', sq='x · x', gate='stretch with a gate', watch='watched by a gate', q='q', frac='watched by no gate',
        two='two slots', factory='factory', add='add 9', first='x', second='y', post='post', pull='flat on the ground, it cannot leave the post', other='another piece', above='seen from above', time='t =',
        road=[('Two slots', 'a machine, a number'), ('The rider', 'pointwise it jumps'), ('Gate', 'it holds both slots'),
              ('Factory', 'machines make machines'), ('Film', 'one rope per moment'), ('Path', 'in a space of functions')],
        titles=['Oliver beside a large machine with a wide slot on the top, in which there is a small machine, and a narrow slot on the side with a 3. The window shows 9',
                'Four mountains of height 1 with the tops at 1, 1/2, 1/5 and 1/10, and a rider on each top', 'The graph of the squares near 3 and another graph, both inside the opening from 8 to 10 over the stretch from 2.9 to 3.1',
                'A line of grey and blue dots. The blue ones are watched. A narrow mountain stands on a grey dot', 'Above a machine with the inputs 3 and 5 and the answer 14, below a factory that turns 3 into the machine add 9, which turns 5 into 14',
                'Five closed curves from a circle to a flat ellipse', 'Seen from above: a ring of rope round a post, and a second ring beside it. The way from the one to the other is crossed out',
                'Six steps: two slots, the rider, gate, factory, film, path']),
    'vi': dict(
        wide='khe rộng: một cỗ máy', narrow='khe hẹp: một con số', answer='câu trả lời', sq='x · x', gate='đoạn có cổng', watch='có cổng canh', q='q', frac='không cổng nào canh',
        two='hai khe', factory='nhà máy', add='cộng 9', first='x', second='y', post='cây cột', pull='nằm sát đất thì không rời được cột', other='một mảnh khác', above='nhìn từ trên xuống', time='t =',
        road=[('Hai khe', 'một máy, một số'), ('Người cưỡi núi', 'từng điểm: có cú nhảy'), ('Cánh cổng', 'giữ được cả hai khe'),
              ('Nhà máy', 'máy làm ra máy'), ('Cuốn phim', 'mỗi lúc một sợi dây'), ('Con đường', 'trong không gian hàm')],
        titles=['Oliver đứng cạnh một cỗ máy lớn có khe rộng trên nóc, trong khe là một cỗ máy nhỏ, và khe hẹp bên hông có số 3. Ô cửa hiện số 9',
                'Bốn ngọn núi cao 1 có đỉnh ở 1, 1/2, 1/5 và 1/10, trên mỗi đỉnh có một người cưỡi', 'Đồ thị bình phương ở gần 3 và một đồ thị khác, cả hai nằm trong lòng cổng từ 8 đến 10 trên đoạn từ 2,9 đến 3,1',
                'Một hàng chấm xám và xanh. Chấm xanh là chỗ được canh. Một ngọn núi hẹp dựng trên một chấm xám', 'Bên trên là cỗ máy nhận 3 và 5 và đáp 14, bên dưới là nhà máy biến 3 thành máy cộng 9, máy này biến 5 thành 14',
                'Năm đường cong khép kín từ đường tròn đến đường elip dẹt', 'Nhìn từ trên xuống: một vòng dây quanh cây cột và một vòng dây thứ hai ở bên cạnh. Lối đi từ vòng này sang vòng kia bị gạch chéo',
                'Sáu bước: hai khe, người cưỡi núi, cánh cổng, nhà máy, cuốn phim, con đường']),
}


def box(s, x, y, w, h, words='', out=None, size=17):
    """A brass machine, a rectangle with its left upper corner at (x, y)."""
    s.rect(x, y, w, h, BRASS, DARK, 2.5, r=9)
    if words:
        s.text(x + (w - (46 if out else 0)) / 2, y + h / 2 + 6, words, bold=True, size=size)
    if out:
        s.rect(x + w - 52, y + h / 2 - 20, 42, 40, '#fff', DARK, 2, r=4)
        s.text(x + w - 31, y + h / 2 + 7, out, bold=True, size=19)


def one(t, num):
    s = Sheet(700, 370)
    s.rect(40, 330, 620, 12, '#b98a55')
    s.rect(270, 322, 26, 8, DARK)
    s.rect(484, 322, 26, 8, DARK)
    box(s, 240, 180, 300, 142, 'ev(f, x) = f(x)', '9')
    s.path('M286 122H494L456 180H324z', '#efd79a', DARK)
    box(s, 330, 78, 120, 66, t['sq'])
    s.path('M206 224L244 238V268L206 282z', '#efd79a', DARK)
    s.dot(222, 253, '#fff', 14)
    s.text(222, 259, '3', bold=True, size=18)
    s.add(kit.person('oliver', 110, 330, 1.3, 1, 8))
    s.text(390, 60, t['wide'])
    s.text(40, 124, t['narrow'], at='start')
    s.line(176, 134, 214, 226, GREY, 1.5)
    s.text(552, 257, t['answer'], at='start')
    return s


def two(t, num):
    s = Sheet(700, 340)
    x, y = lambda v: 70 + 570 * v, lambda v: 280 - 170 * v
    s.arrow(70, 280, 672, 280, GREY, 1.5, head=8)
    s.arrow(70, 280, 70, 40, GREY, 1.5, head=8)
    s.line(70, y(1), 640, y(1), GREY, 1.2, '4 6')
    s.text(60, y(1) + 5, '1', at='end')
    s.text(60, 296, '0', at='end')
    for n, c in ((1, '#9db9dc'), (2, '#6b9bd2'), (5, BLUE), (10, '#174a8a')):
        pts = [(x(0), y(0)), (x(1 / n), y(1))] + ([(x(2 / n), y(0))] if n > 1 else [])
        s.curve(pts, c, 3)
        s.line(x(1 / n), y(1), x(1 / n), 280, GREY, 1, '3 5')
        s.text(x(1 / n), 302, '1' if n == 1 else f'1/{n}')
        s.add(kit.person(('oliver', dict(h=74)), x(1 / n), y(1), .75, -1, 0))
    s.arrow(600, 322, 300, 322, ORANGE, 2.5)
    return s


def three(t, num):
    s = Sheet(700, 360)
    x, y = lambda v: 350 + 850 * (v - 3), lambda v: 300 - 62 * (v - 7)
    s.arrow(80, 300, 660, 300, GREY, 1.5, head=8)
    s.arrow(80, 300, 80, 40, GREY, 1.5, head=8)
    a, b = x(2.9), x(3.1)
    s.rect(a, y(10), b - a, y(8) - y(10), BLUE, opacity=.13)
    for v in (8, 10):
        s.line(80, y(v), b, y(v), GREY, 1.5, '6 5')
    s.rect(a, y(10) - 52, b - a, 52, '#c9a26b', '#8a5a2b', 1.5)
    s.rect(a, y(8), b - a, 46, '#c9a26b', '#8a5a2b', 1.5)
    for v in (8, 9, 10):
        s.text(70, y(v) + 5, v, at='end', size=15)
        s.line(76, y(v), 84, y(v), INK, 1.5)
    xs = [2.74 + i * .0065 for i in range(81)]
    s.curve([(x(v), y(v * v)) for v in xs], BLUE, 3.5)
    s.curve([(x(v), y(9.05 + .45 * sin(18 * (v - 3)))) for v in xs], ORANGE, 3)
    s.dot(x(3), y(9), BLUE, 7)
    s.line(a, 300, b, 300, INK, 7)
    for v in (2.9, 3, 3.1):
        s.text(x(v), 324, num(v), size=15)
    s.text(350, 350, t['gate'], size=15)
    s.text(x(3.26) + 6, y(10.45), 'x²', at='start', colour=BLUE, bold=True)
    return s


def four(t, num):
    s = Sheet(700, 290)
    base = 190
    s.line(40, base, 660, base, '#dcdcdc', 1.2)
    # the watched fractions come in groups that thin out towards a hole, and in each stretch some are left over
    free = {3, 4, 5, 8, 11, 12, 13, 16, 20, 21, 22, 23, 26, 29, 30, 31, 32, 35, 39, 40, 41, 44, 47, 48, 52, 53, 54, 58, 59}
    q = 48 + 31 * 10
    for i in range(1, 62):
        s.dot(48 + i * 10, base, GREY if i in free else BLUE, 3 if i in free else 4)
    s.dot(48, base, INK, 6)
    s.text(48, base + 32, '0')
    s.poly([(q - 13, base), (q, 60), (q + 13, base)], ORANGE, ORANGE, 2.5, .3)
    s.dot(q, base, ORANGE, 6)
    s.line(q, 60, 70, 60, GREY, 1.2, '4 6')
    s.text(60, 65, '1', at='end')
    s.text(q, base + 32, t['q'], italic=True, bold=True, size=18)
    for i in range(3):
        s.dot(88 + 10 * i, 252, BLUE, 4)
        s.dot(398 + 10 * i, 252, GREY, 3)
    s.text(120, 257, t['watch'], at='start')
    s.text(430, 257, t['frac'], at='start')
    return s


def five(t, num):
    s = Sheet(700, 330)

    def ball(x, y, v):
        s.dot(x, y, ORANGE, 16)
        s.text(x, y + 6, v, bold=True, colour='#fff', size=18)
    s.text(20, 84, t['two'], at='start', bold=True)
    ball(200, 52, '3')
    ball(200, 104, '5')
    s.arrow(220, 52, 276, 62)
    s.arrow(220, 104, 276, 96)
    box(s, 282, 36, 170, 86, 'x² + y')
    s.arrow(456, 79, 516, 79)
    ball(540, 79, '14')
    s.line(20, 150, 680, 150, '#dcdcdc', 1.5)
    s.text(20, 220, t['factory'], at='start', bold=True)
    ball(200, 214, '3')
    s.arrow(220, 214, 276, 214)
    s.path('M282 262V184L310 166V184L338 166V184L366 166V184H392V262z', '#d9d2c4', INK, 2.5)
    s.text(337, 230, t['factory'], size=15, bold=True)
    s.arrow(396, 214, 446, 214)
    box(s, 452, 186, 110, 56, t['add'])
    ball(507, 292, '5')
    s.arrow(507, 274, 507, 246)
    s.arrow(566, 214, 616, 214)
    ball(640, 214, '14')
    return s


def ring_points(cx, cy, a, b, k=100):
    return [(cx + a * cos(2 * pi * i / k), cy - b * sin(2 * pi * i / k)) for i in range(k + 1)]


def six(t, num):
    s = Sheet(700, 214)
    names = ('0', '1/4', '1/2', '3/4', '1')
    for i, (time, name) in enumerate(zip(FRAMES, names, strict=True)):
        cx = 75 + i * 137.5
        s.rect(cx - 65, 16, 130, 122, '#fff', INK, 1.5, r=6)
        a, b = axes(time)
        s.curve(ring_points(cx, 77, 38 * float(a), 38 * float(b)), BLUE, 4)
        s.dot(cx, 77, GREY, 2.5)
        k = pi / 3
        s.dot(cx + 38 * float(a) * cos(k), 77 - 38 * float(b) * sin(k), ORANGE, 6)
        s.text(cx, 164, f"{t['time']} {name}")
        if i in (0, 2, 4):
            s.text(cx, 192, f'{num(float(a))} × {num(float(b))}', size=14, colour=GREY)
    return s


def seven(t, num):
    s = Sheet(700, 300)
    s.rect(20, 16, 660, 240, '#e4eedb', '#b9cda6', 1.5, r=8)
    s.text(34, 40, t['above'], at='start', size=15)
    s.curve(ring_points(230, 140, 130, 84), BLUE, 6)
    # the top of the post, with its tree rings
    s.dot(230, 140, '#6b4423', 20)
    s.dot(230, 140, '#c99a63', 17)
    s.ring(230, 140, 11, 11, colour='#8a5a2b', width=1.5, dash='')
    s.ring(230, 140, 5, 5, colour='#8a5a2b', width=1.5, dash='')
    s.text(260, 146, t['post'], at='start')
    s.curve(ring_points(560, 140, 74, 60), ORANGE, 6)
    s.arrow(372, 140, 474, 140, GREY, 2.5, '6 6')
    s.line(410, 126, 436, 154, '#c0392b', 4)
    s.line(436, 126, 410, 154, '#c0392b', 4)
    s.text(230, 284, t['pull'])
    s.text(560, 284, t['other'])
    return s


def eight(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, (pic, title) in enumerate(zip((one, two, three, four, five, six, seven, eight), t['titles'], strict=True), 1):
        pic(t, num).save(f'{i:02d}', lang, title)


both(draw, TEXT)
