"""The nine pictures of A1 12.2: two teapots in a muddle, two tunes, shadows, and the three steps."""
from math import cos, pi, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import P1, P2, K, X, dot, places, shadow, times, tunes

BROWN, SKY, GREEN, PLUM = '#a5744f', '#4f86ad', '#2f7d4f', '#8a5aa8'
TEXT = {
    'en': dict(
        brown='brown', blue='blue', time='time', right='to the right', mark='mark', slow='slow tune', quick='quick tune', sum='sum', difference='difference', both='on each teapot',
        shadows='shadows', arrow='the arrow', not_arrow='sum of the shadows', c=',', x1='steps of the brown teapot', x2='steps of the blue teapot', own='own spring', room='room', answer='answer to w',
        steps=['1. Drop the shadows', '2. Stretch each one', '3. Put them together'], lengths='lengths', und='and', one='times 1', three='times 3', free='dashed: 60°', chosen='in colour: 90°', first='first shadow', second='second shadow',
        boxes=[('Symmetric matrix', 'the same both ways'), ('Eigenvectors', 'cross at right angles'), ('Shadows', 'one for each line'), ('Own numbers', 'stretch each shadow'), ('Sum of shadows', 'the whole matrix'), ('Powers and tunes', 'change the numbers')],
        titles=['Two strips with the paths of the brown and the blue teapot over time: both swing in an irregular way',
                'Four curves: the slow tune, the quick tune, their sum on the brown teapot and their difference on the blue one',
                'The arrow (3, 1) with its shadows (2, 2) and (1, −1) on two perpendicular lines',
                'The arrow (3, 1) over two lines at 45 degrees with the shadows (3, 0) and (1, −1), whose sum is (4, 0)',
                'Three pictures: the shadows (2, 2) and (1, −1), the stretched shadows (2, 2) and (3, −3), and their sum (5, −1)',
                'An upright arrow q and a floor perpendicular to it, with an arrow w and its answer on the floor',
                'Three teapots in a ring with springs, and the plane of the eigenvalue 4 with a pair at 60 degrees and a pair at 90 degrees',
                'The matrix of the springs as 1 times the first shadow matrix plus 3 times the second',
                'The road from the symmetric matrix over perpendicular lines and shadows to powers and tunes']),
    'vi': dict(
        brown='ấm nâu', blue='ấm xanh', time='thời gian', right='sang phải', mark='vạch', slow='khúc chậm', quick='khúc nhanh', sum='tổng', difference='hiệu', both='ở mỗi ấm',
        shadows='bóng', arrow='mũi tên', not_arrow='tổng hai cái bóng', c=';', x1='số bước của ấm nâu', x2='số bước của ấm xanh', own='lò xo riêng', room='căn phòng', answer='lời đáp cho w',
        steps=['1. Đổ bóng', '2. Kéo giãn từng bóng', '3. Ghép lại'], lengths='độ dài', und='và', one='nhân 1', three='nhân 3', free='nét đứt: 60°', chosen='nét liền: 90°', first='cái bóng thứ nhất', second='cái bóng thứ hai',
        boxes=[('Ma trận đối xứng', 'hai chiều như nhau'), ('Các vector riêng', 'cắt nhau thành góc vuông'), ('Những cái bóng', 'mỗi đường một cái'), ('Trị riêng', 'kéo giãn từng bóng'), ('Tổng các bóng', 'được cả ma trận'), ('Lũy thừa, khúc nhạc', 'chỉ thay con số')],
        titles=['Hai dải ghi đường đi của ấm nâu và ấm xanh theo thời gian: cả hai lắc không đều',
                'Bốn đường cong: khúc chậm, khúc nhanh, tổng của chúng ở ấm nâu và hiệu của chúng ở ấm xanh',
                'Mũi tên (3; 1) cùng hai cái bóng (2; 2) và (1; −1) trên hai đường vuông góc',
                'Mũi tên (3; 1) trên hai đường cắt nhau 45 độ, hai cái bóng (3; 0) và (1; −1) cộng lại thành (4; 0)',
                'Ba hình: hai cái bóng (2; 2) và (1; −1), hai cái bóng sau khi kéo (2; 2) và (3; −3), rồi tổng (5; −1)',
                'Mũi tên q dựng đứng trên mặt sàn vuông góc với nó, mũi tên w và lời đáp đều nằm trên sàn',
                'Ba ấm trà xếp thành vòng nối bằng lò xo, và mặt phẳng của trị riêng 4 có một cặp 60 độ và một cặp 90 độ',
                'Ma trận của lò xo bằng 1 lần ma trận bóng thứ nhất cộng 3 lần ma trận bóng thứ hai',
                'Con đường từ ma trận đối xứng qua các đường vuông góc và những cái bóng đến lũy thừa và khúc nhạc']),
}


def pair(t, v):
    return '(' + f"{t['c']} ".join(str(n).replace('-', '−') for n in v) + ')'


def strip(s, y, high, f, colour, name, below=None, x0=150, end=24.0, wide=520):
    """One curve over time. The value 1 is high points above the middle line."""
    s.line(x0, y, x0 + wide, y, GREY, 1.2)
    s.curve([(x0 + wide * i / 400, y - high * f(end * i / 400)) for i in range(401)], colour, 3)
    s.text(16, y + (0 if below else 5), name, colour, 'start', bold=True, size=15)
    if below:
        s.text(16, y + 20, below, '#666', 'start', size=14)


def muddle(t, num):
    s = Sheet(700, 316)
    for y, i, colour, name in ((80, 0, BROWN, t['brown']), (210, 1, SKY, t['blue'])):
        s.rect(150, y - 56, 520, 112, '#f7f3ea', None, r=6)
        strip(s, y, 48, lambda u, i=i: places(u)[i], colour, name)
        s.text(142, y + 5, t['mark'], '#666', 'end', size=14)
        s.arrow(120, y - 24, 120, y - 56, GREY, 1.4, head=8)
        s.text(112, y - 36, t['right'], '#666', 'end', size=14)
    s.arrow(150, 290, 330, 290, GREY, 1.4, head=8)
    s.text(340, 295, t['time'], '#666', 'start', size=14)
    return s


def two_tunes(t, num):
    s = Sheet(700, 430)
    strip(s, 60, 72, lambda u: tunes(u)[0], GREEN, t['slow'], t['both'])
    strip(s, 150, 72, lambda u: tunes(u)[1], PLUM, t['quick'], t['both'])
    s.text(142, 60 - 36 + 5, '½', '#666', 'end', size=15)
    s.text(142, 150 - 36 + 5, '½', '#666', 'end', size=15)
    s.text(142, 270 - 44 + 5, '1', '#666', 'end', size=15)
    s.line(16, 210, 684, 210, PALE, 2)
    strip(s, 270, 44, lambda u: places(u)[0], BROWN, t['brown'], t['sum'])
    strip(s, 370, 44, lambda u: places(u)[1], SKY, t['blue'], t['difference'])
    s.arrow(490, 420, 670, 420, GREY, 1.4, head=8)
    s.text(480, 425, t['time'], '#666', 'end', size=14)
    return s


def square(s, p, corner, a, b, size=.22):
    """The small square of a right angle at a corner, with its sides along a and b."""
    la, lb = sqrt(a[0] ** 2 + a[1] ** 2) / size, sqrt(b[0] ** 2 + b[1] ** 2) / size
    q = [(corner[0] + a[0] / la, corner[1] + a[1] / la), (corner[0] + a[0] / la + b[0] / lb, corner[1] + a[1] / la + b[1] / lb), (corner[0] + b[0] / lb, corner[1] + b[1] / lb)]
    s.poly([p(*v) for v in q], stroke=INK, width=1.3, closed=False)


def good_shadows(t, num):
    s = Sheet(700, 380)
    p = s.plane(210, 210, 68, (-2, 5), (-2, 2), numbers=False)
    s.text(p(5, 0)[0] + 12, p(0, 0)[1] - 12, t['x1'], '#666', size=14)
    s.text(p(0, 2.5)[0] - 10, p(0, 2.4)[1], t['x2'], '#666', 'end', size=14)
    s.line(*p(-2, -2), *p(2.8, 2.8), GREEN, 1.6, '7 6')
    s.line(*p(-2, 2), *p(2.3, -2.3), PLUM, 1.6, '7 6')
    one, two = shadow(X, (1, 1)), shadow(X, (1, -1))
    for v in (one, two):
        s.line(*p(*X), *p(*v), GREY, 1.6, '3 4')
    s.arrow(*p(0, 0), *p(*one), GREEN, 5)
    s.arrow(*p(0, 0), *p(*two), PLUM, 5)
    s.arrow(*p(0, 0), *p(*X), INK, 3)
    square(s, p, one, (-1, -1), (1, -1))
    square(s, p, two, (-1, 1), (1, 1))
    x, y = p(*X)
    s.text(x + 12, y + 2, f"{t['arrow']} {pair(t, X)}", at='start', bold=True)
    x, y = p(*one)
    s.text(x - 14, y + 2, pair(t, (2, 2)), GREEN, 'end', bold=True)
    x, y = p(*two)
    s.text(x - 10, y + 16, pair(t, (1, -1)), PLUM, 'end', bold=True)
    return s


def bad_shadows(t, num):
    s = Sheet(700, 320)
    p = s.plane(170, 170, 78, (-1, 5), (-1, 1), numbers=False)
    s.line(*p(-1, 0), *p(5.2, 0), GREEN, 1.6, '7 6')
    s.line(*p(-1, 1), *p(1.7, -1.7), PLUM, 1.6, '7 6')
    one, two = shadow(X, (1, 0)), shadow(X, (1, -1))
    for v in (one, two):
        s.line(*p(*X), *p(*v), GREY, 1.6, '3 4')
    s.arrow(*p(0, 0), *p(4, 0), ORANGE, 9, head=18)
    s.arrow(*p(0, 0), *p(*one), GREEN, 4)
    s.arrow(*p(0, 0), *p(*two), PLUM, 5)
    s.arrow(*p(0, 0), *p(*X), INK, 3)
    square(s, p, one, (-1, 0), (0, 1), .16)
    square(s, p, two, (-1, 1), (1, 1), .16)
    x, y = p(*X)
    s.text(x + 12, y - 2, f"{t['arrow']} {pair(t, X)}", at='start', bold=True)
    s.text(p(2.56, 0)[0], p(0, .15)[1], pair(t, (3, 0)), GREEN, bold=True)
    x, y = p(*two)
    s.text(x - 10, y + 16, pair(t, (1, -1)), PLUM, 'end', bold=True)
    x, y = p(4, 0)
    s.text(x, y + 30, f"{t['not_arrow']} {pair(t, (4, 0))}", ORANGE, bold=True, size=15)
    s.text(p(.62, -.2)[0], p(0, -.24)[1], '45°', size=14)
    return s


def three_steps(t, num):
    s = Sheet(700, 312)
    one, two = (round(dot(X, v) / sqrt(2), 2) for v in ((1, 1), (1, -1)))
    lengths = ((one, two), (one, round(3 * dot(X, (1, -1)) / sqrt(2), 2)), (0, 0))
    panels = (((2, 2), (1, -1), None), ((2, 2), (3, -3), None), ((2, 2), (3, -3), (5, -1)))
    for i, ((one, two, whole), title, name) in enumerate(zip(panels, t['steps'], ('Qᵀ', 'Λ', 'Q'), strict=True)):
        x0 = 12 + 232 * i
        s.rect(x0, 40, 212, 210, '#fbf9f4', '#cbbf9f', 1.2, 6)
        s.text(x0 + 106, 26, title, bold=True, size=15)
        s.text(x0 + 106, 276, name, bold=True, size=20)
        a, b = lengths[i]
        s.text(x0 + 106, 302, f"{t['lengths']}: {num(a)} {t['und']} {num(b)}" if i < 2 else f"{pair(t, (2, 2))} + {pair(t, (3, -3))}", '#555', size=14)

        def p(x, y, x0=x0):
            return x0 + 18 + 34 * x, 126 - 34 * y
        s.line(*p(-.4, -.4), *p(2.4, 2.4), GREEN, 1.2, '6 5')
        s.line(*p(-.4, .4), *p(3.5, -3.5), PLUM, 1.2, '6 5')
        if whole:
            s.line(*p(*one), *p(*whole), PLUM, 2, '3 4')
            s.line(*p(*two), *p(*whole), GREEN, 2, '3 4')
        s.arrow(*p(0, 0), *p(*one), GREEN, 4)
        s.arrow(*p(0, 0), *p(*two), PLUM, 4)
        if whole:
            s.arrow(*p(0, 0), *p(*whole), INK, 3)
            s.text(p(2.9, 0)[0], p(0, -1.45)[1], pair(t, whole), at='middle', bold=True, size=15)
        else:
            if i == 0:
                s.arrow(*p(0, 0), *p(*X), INK, 2.5)
                s.text(p(*X)[0] + 8, p(*X)[1] + 5, pair(t, X), at='start', bold=True, size=15)
            words = ('', '') if i == 0 else (t['one'], t['three'])
            s.text(p(*one)[0] + 12, p(*one)[1] + 8, words[0] or pair(t, one), GREEN, 'start', bold=True, size=15)
            q = p(*two)
            if i:
                s.text(q[0] + 12, q[1], words[1], PLUM, 'start', bold=True, size=15)
            else:
                s.text(q[0] - 2, q[1] + 24, pair(t, two), PLUM, 'end', bold=True, size=15)
    for x in (229, 461):
        s.arrow(x - 4, 145, x + 14, 145, INK, 3)
    return s


def perpendicular_room(t, num):
    s = Sheet(700, 300)
    s.poly([(80, 270), (220, 156), (680, 156), (540, 270)], '#dfe8ee', '#9fb6c6', 1.5)
    ox, oy = 350, 212
    s.arrow(ox, oy, ox, 34, ORANGE, 5)
    s.text(ox + 16, 50, 'q', ORANGE, 'start', bold=True, size=20)
    s.poly([(ox, oy - 20), (ox + 24, oy - 20), (ox + 24, oy)], stroke=INK, width=1.4, closed=False)
    s.arrow(ox, oy, ox + 96, oy + 18, GREEN, 4)
    s.text(ox + 104, oy + 30, 'w', GREEN, 'start', bold=True, size=19)
    s.arrow(ox, oy, ox + 128, oy - 32, BLUE, 4)
    s.text(ox + 132, oy - 28, f"{t['answer']}: Aw", BLUE, 'start', bold=True, size=15)
    s.text(118, 260, t['room'], '#4c6675', 'start', size=15)
    return s


def pot(s, x, y, colour, k=.62):
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><path d="M22 6C36 4 34 -14 45 -17" fill="none" stroke="{INK}" stroke-width="9"/><path d="M22 6C36 4 34 -14 45 -17" fill="none" stroke="{colour}" stroke-width="6"/>'
          f'<path d="M-24 -10C-46 -14 -44 16 -22 10" fill="none" stroke="{INK}" stroke-width="5"/><path d="M-14 20C-34 14 -32 -18 -12 -20H12C32 -18 34 14 14 20z" fill="{colour}" stroke="{INK}" stroke-width="2"/>'
          f'<path d="M-13 -20C-10 -30 10 -30 13 -20z" fill="{colour}" stroke="{INK}" stroke-width="2"/></g>')


def zigzag(s, a, b, n=7, high=6):
    (x1, y1), (x2, y2) = a, b
    dx, dy = x2 - x1, y2 - y1
    long = sqrt(dx * dx + dy * dy)
    nx, ny = -dy / long * high, dx / long * high
    pts = [a] + [(x1 + dx * (i + .5) / n + nx * (-1) ** i, y1 + dy * (i + .5) / n + ny * (-1) ** i) for i in range(n)] + [b]
    s.curve(pts, '#777', 1.8)


def ring(t, num):
    s = Sheet(700, 330)
    cx, cy, r = 170, 178, 92
    spots = [(cx + r * cos(a), cy - r * sin(a)) for a in (pi / 2, pi * 7 / 6, -pi / 6)]
    s.ring(cx, cy, r, r, '#d8cfba', 10, None)
    for i in range(3):
        zigzag(s, spots[i], spots[(i + 1) % 3])
    for (x, y), colour in zip(spots, (BROWN, SKY, '#7fa66a'), strict=True):
        ux, uy = (x - cx) / r, (y - cy) / r
        post = (x + 52 * ux, y + 52 * uy)
        zigzag(s, (x, y), post, 4)
        s.dot(*post, INK, 6)
        pot(s, x, y, colour)
    s.text(cx + 14, 30, t['own'], '#666', 'start', size=14)
    ox, oy, k = 500, 222, 68
    s.rect(350, 16, 340, 262, '#f3efe6', '#cbbf9f', 1.2, 8)

    def p(v):
        """A place in the plane of the numbers with the sum 0, with (1, −1, 0) to the right."""
        a, b, c = v
        return ox + k * (a - b) / sqrt(2), oy - k * (a + b - 2 * c) / sqrt(6)
    for v, colour, dash, name in (((1, 0, -1), GREY, '7 5', (1, 0, -1)), ((1, -1, 0), GREEN, None, (1, -1, 0)), ((1, 1, -2), PLUM, None, (1, 1, -2))):
        x, y = p(v)
        s.arrow(ox, oy, x, y, colour, 4 if dash is None else 2.5, dash)
        dx, dy, at = {-1: (10, 6, 'start'), 0: (10, 4, 'start'), 1: (-14, 10, 'end')}[v[1]]
        s.text(x + dx, y + dy, pair(t, name), '#666' if dash else colour, at, bold=True, size=15)
    s.poly([(ox + 16, oy), (ox + 16, oy - 16), (ox, oy - 16)], stroke=INK, width=1.4, closed=False)
    s.text(ox - 130, 306, t['free'], '#666', 'start', size=14)
    s.text(ox + 20, 306, t['chosen'], at='start', size=14)
    return s


def shadow_sum(t, num):
    s = Sheet(700, 200)
    half = {.5: '½', -.5: '−½'}

    def fill(m, colour):
        return lambda i, j: (colour, .16 + .16 * abs(m[i][j]) if m[i][j] < 0 else .28 + .2 * abs(m[i][j]))
    s.matrix(28, 56, [[num(v, 0) for v in r] for r in K], 58, 44, fill=fill(K, '#8d8d8d'))
    s.text(186, 110, '= 1 ·', bold=True, size=20)
    s.matrix(242, 56, [[half[v] for v in r] for r in P1], 58, 44, fill=fill(P1, GREEN))
    s.text(410, 110, '+ 3 ·', bold=True, size=20)
    s.matrix(468, 56, [[half[v] for v in r] for r in P2], 58, 44, fill=fill(P2, PLUM))
    s.text(88, 30, 'K', bold=True, size=18)
    s.text(302, 30, t['first'], GREEN, bold=True)
    s.text(528, 30, t['second'], PLUM, bold=True)
    s.text(302, 180, pair(t, (1, 1)), GREEN, size=15)
    s.text(528, 180, pair(t, (1, -1)), PLUM, size=15)
    return s


def road(t, num):
    s = Sheet(700, 216)
    s.road(t['boxes'])
    return s


def draw(lang, t, num):
    pictures = (muddle, two_tunes, good_shadows, bad_shadows, three_steps, perpendicular_room, ring, shadow_sum, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


assert times(K, X) == (5, -1)
both(draw, TEXT)
