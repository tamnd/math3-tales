"""The six pictures of N2 5.6, drawn from the hat, the fields, the balloon and the slopes in sums.py."""
from math import atan2, cos, pi, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Plane, Sheet, both
from sums import BALLOON, EAST, HAT, NORTH, SPOT, TURNS, TWELFTH, ball, field, place

GREEN, GRASS, SKY = '#398d76', '#dcebd6', '#eef4f8'
KEEPER = ('clara', dict(coat='#3f6f63', hair='#b9b2a4'))
TEXT = {
    'en': dict(
        sep=',', notes=[('hut', '100 m west', '173 m north'), ('keeper', '200 m', '1/3 turn left'), ('neighbour', '200 m', '2/3 turn right')],
        station='station', north='north', east='east', hat='hat', left='1/3 turn', right='2/3 turn', turn='turn θ', dist='distance r',
        book='the list', pasture='the pasture', ha='ha', shadow='shadow', balloon='balloon', up='straight up', outward='outwards', around='to the right',
        steep='gradient (10, 5)', to='',
        road=[('Three names', 'of one place'), ('Around', 'a step is r times as long'), ('Up', 'the polar step twice'), ('The slopes', 'get new numbers'),
              ('The gradient', 'stays the same arrow'), ('The model', 'equally steep on a circle')],
        titles=['Three notes on a board, three lunches on a table. Oliver has no hat, Alice and the keeper look on',
                'The map round the station. The hat lies at minus 1 and root 3. Three ways lead to it: west and north, a third of a turn to the left, two thirds to the right',
                'Left a grid of equal boxes with the distance and the turn as axes, two of them coloured. Right the rings and rays of the pasture with the same two fields, 0.79 and 1.83 hectares',
                'A balloon in space, its distance rho from the station, the turn phi from straight up, its shadow on the ground with the turn theta, and a small block of air',
                'The gradient at the place (3, 4) as a diagonal of two rectangles, one along east and north, one along the ray and square to it',
                'Six steps: three names, around, up, the slopes, the gradient, the model']),
    'vi': dict(
        sep=';', notes=[('nhà gỗ', 'tây 100 m', 'bắc 173 m'), ('bác giữ cáp', '200 m', 'trái 1/3 vòng'), ('láng giềng', '200 m', 'phải 2/3 vòng')],
        station='ga', north='bắc', east='đông', hat='mũ', left='1/3 vòng', right='2/3 vòng', turn='góc quay θ', dist='khoảng cách r',
        book='sổ ghi', pasture='bãi cỏ', ha='ha', shadow='cái bóng', balloon='khí cầu', up='thẳng đứng', outward='ra xa', around='sang phải',
        steep='gradient (10; 5)', to='về ',
        road=[('Ba cái tên', 'của một chỗ'), ('Vòng quanh', 'bước dài gấp r lần'), ('Lên cao', 'tọa độ cực hai lần'), ('Các độ dốc', 'nhận số mới'),
              ('Gradient', 'vẫn là mũi tên ấy'), ('Mô hình', 'dốc đều trên đường tròn')],
        titles=['Ba mẩu tin trên bảng, ba bữa trưa trên bàn. Oliver không có mũ, Alice và bác giữ cáp đứng nhìn',
                'Bản đồ quanh ga. Mũ nằm ở âm 1 và căn 3. Ba cách đi tới: tây rồi bắc, quay trái một phần ba vòng, quay phải hai phần ba vòng',
                'Bên trái là lưới các ô bằng nhau với hai trục khoảng cách và góc quay, hai ô tô màu. Bên phải là các vòng và tia trên bãi cỏ với cùng hai thửa ấy, 0,79 và 1,83 hécta',
                'Khí cầu trong không gian, khoảng cách rô đến ga, góc phi tính từ hướng thẳng đứng, cái bóng trên mặt đất với góc quay tê-ta, và một khối không khí nhỏ',
                'Gradient tại điểm (3; 4) là đường chéo của hai hình chữ nhật, một theo đông và bắc, một theo tia và phương vuông góc',
                'Sáu bước: ba cái tên, vòng quanh, lên cao, các độ dốc, gradient, mô hình']),
}


def cap(s, x, y, k=1.0):
    """Oliver's hat."""
    s.path(f'M{x - 16 * k} {y}q{16 * k} {7 * k} {32 * k} 0l{-7 * k} {-3 * k}l{-2 * k} {-12 * k}q{-7 * k} {-5 * k} {-14 * k} 0l{-2 * k} {12 * k}z', '#c9503a', INK, 1.5)


def scene(t, num):
    s = Sheet(700, 340)
    s.rect(0, 0, 700, 340, '#f4ecdf')
    s.rect(0, 296, 700, 44, '#d8c3a0')
    s.rect(40, 30, 430, 134, '#b98a55', INK, 2, 6)
    for k, (who, a, b) in enumerate(t['notes']):
        x = 60 + 136 * k
        s.rect(x, 50, 120, 94, '#fff', INK, 1.5, 3)
        s.dot(x + 60, 56, ORANGE, 5)
        s.text(x + 60, 82, who, (BLUE, ORANGE, GREEN)[k], size=15, bold=True)
        s.text(x + 60, 106, a, size=15)
        s.text(x + 60, 129, b, size=15)
    s.rect(210, 236, 240, 10, '#7a5530', INK, 1.5)
    s.line(228, 246, 228, 312, '#7a5530', 7)
    s.line(432, 246, 432, 312, '#7a5530', 7)
    for k in range(3):
        x, c = 246 + 68 * k, (BLUE, ORANGE, GREEN)[k]
        s.poly([(x, 236), (x, 192), (x + 5, 197), (x + 10, 192), (x + 15, 197), (x + 20, 192), (x + 25, 197), (x + 30, 192), (x + 30, 236)], '#e3c896', INK, 1.5)
        s.rect(x + 1, 208, 28, 14, c)
        s.dot(x + 42, 228, '#c9503a', 7.5)
        s.line(x + 42, 221, x + 45, 215, INK, 1.5)
    s.add(kit.person('oliver', 150, 322, 1.2, 1, 30))
    s.add(kit.person('alice', 530, 322, 1.25, -1, 10), kit.person(KEEPER, 630, 322, 1.25, -1, -10))
    return s


def bend(s, x, y, r, a, b, colour, width=3, head=True):
    """A round arrow about (x, y) from the turn a to the turn b."""
    n = 60
    pts = [(x + r * cos(a + (b - a) * k / n), y - r * sin(a + (b - a) * k / n)) for k in range(n + 1)]
    s.curve(pts[:-2] if head else pts, colour, width)
    if head:
        s.arrow(*pts[-max(4, round(900 / abs(b - a) / r))], *pts[-1], colour, width, head=11)


def names(t, num):
    s = Sheet(700, 430)
    p = Plane(340, 236, 88, 88)
    for r in (1, 2):
        s.add(f'<circle cx="340" cy="236" r="{88 * r}" fill="none" stroke="{PALE}" stroke-width="2"/>')
    s.arrow(*p(0, 0), *p(2.7, 0), GREY, 1.5)
    s.line(*p(-2.6, 0), *p(0, 0), PALE, 1.5)
    s.arrow(*p(0, 0), *p(0, 2.5), GREY, 1.5)
    s.text(*[a + b for a, b in zip(p(2.7, 0), (8, 5), strict=True)], t['east'], at='start', size=15)
    s.text(p(0, 2.5)[0] + 10, p(0, 2.5)[1] + 10, t['north'], at='start', size=15)
    s.line(*p(0, 0), *p(*HAT), GREY, 3, '7 5')
    s.line(*p(0, 0), *p(-1, 0), BLUE, 4)
    s.arrow(*p(-1, 0), *p(-1, HAT[1] - .2), BLUE, 4, head=11)
    bend(s, *p(0, 0), 64, 0, TURNS['keeper'], ORANGE, 4)
    bend(s, *p(0, 0), 112, 0, TURNS['neighbour'], GREEN, 4)
    s.text(p(.52, 0)[0] + 24, p(0, .62)[1] - 8, t['left'], ORANGE, at='start', size=15, bold=True)
    s.text(p(0, 0)[0] + 66, p(0, -1.45)[1], t['right'], GREEN, at='start', size=15, bold=True)
    s.text(p(-.5, 0)[0], p(0, 0)[1] + 20, '1', BLUE, bold=True)
    s.text(p(-1, 0)[0] - 10, p(0, .8)[1], num(1.73), BLUE, at='end', bold=True)
    s.text(p(-.68, 0)[0], p(0, 1.36)[1], 'r = 2', at='start', size=15, bold=True)
    s.dot(*p(0, 0), INK, 6)
    s.text(p(0, 0)[0] + 10, p(0, 0)[1] + 22, t['station'], at='start', size=15)
    h = p(*HAT)
    cap(s, h[0], h[1] + 4, 1.2)
    s.text(h[0] - 26, h[1] - 2, t['hat'], at='end', bold=True)
    return s


def fields(t, num):
    s = Sheet(700, 410)
    p = Plane(74, 340, 52, 26)
    marked = {(1, 2): BLUE, (3, 1): ORANGE}
    for (a, k), c in marked.items():
        s.rect(p(a, 0)[0], p(0, k + 1)[1], 52, 26, c, opacity=.55)
    for k in range(13):
        s.line(*p(0, k), *p(4, k), GREY, 1.2)
    for a in range(5):
        s.line(*p(a, 0), *p(a, 12), GREY, 1.2)
        s.text(p(a, 0)[0], 358, num(a), size=14)
    for k, words in ((0, '0'), (3, 'π/2'), (6, 'π'), (9, '3π/2'), (12, '2π')):
        s.text(64, p(0, k)[1] + 5, words, at='end', size=14)
    s.text(74, 18, t['turn'], size=15)
    s.text(p(4, 0)[0] + 10, 358, t['dist'], at='start', size=15)
    s.text(178, 396, t['book'], bold=True)
    x, y, u = 510, 192, 41
    s.add(f'<circle cx="{x}" cy="{y}" r="{4 * u}" fill="{GRASS}" stroke="none"/>')
    for (a, k), c in marked.items():
        b, e = k * TWELFTH, (k + 1) * TWELFTH
        pts = [place(a, b + (e - b) * j / 12) for j in range(13)] + [place(a + 1, e - (e - b) * j / 12) for j in range(13)]
        s.poly([(x + u * v, y - u * w) for v, w in pts], c, INK, 1.5, opacity=.55)
    for r in (1, 2, 3, 4):
        s.add(f'<circle cx="{x}" cy="{y}" r="{r * u}" fill="none" stroke="{GREY}" stroke-width="1.5"/>')
    for k in range(12):
        v = place(4, k * TWELFTH)
        s.line(x, y, x + u * v[0], y - u * v[1], GREY, 1.2)
    s.dot(x, y, INK, 5)
    s.line(*[x + u * 1.5 * cos(2.5 * TWELFTH), y - u * 1.5 * sin(2.5 * TWELFTH)], 590, 26, BLUE, 1.5)
    s.text(596, 24, f"{num(round(field(1, 2), 2))} {t['ha']}", BLUE, at='start', size=16, bold=True)
    v = place(3.5, 1.5 * TWELFTH)
    s.line(x + u * v[0], y - u * v[1], 626, 72, ORANGE, 1.5)
    s.text(618, 62, f"{num(round(field(3, 4), 2))} {t['ha']}", ORANGE, at='start', size=16, bold=True)
    s.text(x, 396, t['pasture'], bold=True)
    return s


def phi_sign(s, x, y, k=1.0, width=2.2):
    """The letter phi with its loop, as in the formulas of the text. Fonts draw it in two ways."""
    s.path(f'M{x - 5 * k:.1f} {y - 9 * k:.1f}c{-5 * k:.1f} {4 * k:.1f} {-4 * k:.1f} {12 * k:.1f} {3 * k:.1f} {12 * k:.1f}'
           f'c{6 * k:.1f} 0 {9 * k:.1f} {-5 * k:.1f} {8 * k:.1f} {-9 * k:.1f}c{-1 * k:.1f} {-5 * k:.1f} {-6 * k:.1f} {-4 * k:.1f} {-7 * k:.1f} {1 * k:.1f}'
           f'l{-3 * k:.1f} {14 * k:.1f}', stroke=INK, width=width)


def balloon(t, num):
    s = Sheet(700, 470)
    look, tilt, u, cx, cy = radians(-32), radians(24), 33, 250, 346

    def see(x, y, z):
        right, near = -x * sin(look) + y * cos(look), x * cos(look) + y * sin(look)
        return cx + u * right, cy + u * (near * sin(tilt) - z * cos(tilt))
    rho, phi, w = BALLOON['rho'], BALLOON['phi'], atan2(SPOT[1], SPOT[0])
    s.poly([see(*place(7.2, pi * k / 30), 0) for k in range(60)], GRASS, GREEN, 1.5)
    s.curve([see(*place(5, pi * k / 30), 0) for k in range(61)], GREY, 1.5)
    s.arrow(*see(0, 0, 0), *see(8, 0, 0), GREY, 2)
    s.text(see(8, 0, 0)[0] + 4, see(8, 0, 0)[1] + 20, t['east'], size=15)
    s.arrow(*see(0, 0, 0), *see(0, 8.2, 0), GREY, 2)
    s.text(see(0, 8.2, 0)[0] + 10, see(0, 8.2, 0)[1] + 5, t['north'], at='start', size=15)
    s.arrow(*see(0, 0, 0), *see(0, 0, 11), GREY, 2)
    s.text(see(0, 0, 11)[0] - 10, see(0, 0, 11)[1] + 12, t['up'], at='end', size=15)
    b, f, o = ball(rho, phi, w), ball(rho, phi, w)[:2] + (0,), (0, 0, 0)
    s.curve([see(*ball(rho, phi * k / 20, w)) for k in range(21)], PALE, 2)
    s.line(*see(*o), *see(*f), BLUE, 4)
    s.line(*see(*f), *see(*b), GREY, 2, '6 5')
    s.line(*see(*o), *see(*b), ORANGE, 4)
    s.curve([see(*ball(4, phi * k / 20, w)) for k in range(21)], INK, 2.5)
    v = see(*ball(4.9, phi / 2, w))
    phi_sign(s, v[0], v[1] + 2, 1.1)
    s.curve([see(*place(2.1, w * k / 20), 0) for k in range(21)], INK, 2.5)
    v = see(*place(2.9, w / 2), 0)
    s.text(v[0], v[1] + 6, 'θ', size=19, bold=True, italic=True)
    v = see(*ball(6.6, phi, w))
    s.text(v[0] - 12, v[1] - 4, 'ρ = 10', ORANGE, at='end', size=17, bold=True, italic=True)
    v = see(*place(3.4, w), 0)
    s.text(v[0] + 4, v[1] - 12, 'r = 5', BLUE, size=17, bold=True, italic=True)
    v = see(b[0], b[1], 3.6)
    s.text(v[0] + 10, v[1], num(8.66), at='start', size=15)
    s.add(f'<ellipse cx="{see(*f)[0]:.1f}" cy="{see(*f)[1]:.1f}" rx="13" ry="6" fill="{INK}" opacity=".45"/>')
    s.text(see(*f)[0] + 17, see(*f)[1] + 5, t['shadow'], at='start', size=14)
    v = see(*b)
    s.path(f'M{v[0]:.1f} {v[1]:.1f}c-22 -18 -18 -46 0 -46s22 28 0 46z', '#e8846a', INK, 1.5)
    s.text(v[0] + 24, v[1] - 24, t['balloon'], at='start', size=15, bold=True)
    s.dot(*see(*o), INK, 6)
    s.text(see(*o)[0] - 12, see(*o)[1] + 20, t['station'], at='end', size=15)
    # the block of air, drawn apart, with the sides as 10, 10 and 5 metres
    x, y, k = 572, 176, 8.4
    e1, e2, e3 = (k * 10 * .5, -k * 10 * .866), (k * 10 * .866, k * 10 * .5), (-k * 5 * .8, k * 5 * .45)

    def q(a, c, d):
        return x + a * e1[0] + c * e2[0] + d * e3[0], y + a * e1[1] + c * e2[1] + d * e3[1]
    s.poly([q(0, 0, 1), q(1, 0, 1), q(1, 1, 1), q(0, 1, 1)], '#fff', INK, 2)
    s.poly([q(1, 0, 0), q(1, 1, 0), q(1, 1, 1), q(1, 0, 1)], SAND, INK, 2)
    s.poly([q(0, 1, 0), q(1, 1, 0), q(1, 1, 1), q(0, 1, 1)], PALE, INK, 2)
    s.line(*q(0, 0, 1), *q(1, 0, 1), ORANGE, 4)
    s.line(*q(0, 0, 1), *q(0, 1, 1), INK, 4)
    s.line(*q(0, 1, 0), *q(0, 1, 1), BLUE, 4)
    v = q(.5, 0, 1)
    s.text(v[0] - 10, v[1], 'Δρ = 10 m', ORANGE, at='end', size=15, bold=True)
    v = q(0, .5, 1)
    s.text(v[0] - 6, v[1] + 24, '= 10 m', at='end', size=15, bold=True)
    phi_sign(s, v[0] - 67, v[1] + 22, .8, 2)
    s.text(v[0] - 76, v[1] + 24, 'ρΔ', at='end', size=15, bold=True)
    v = q(0, 1, .5)
    s.text(v[0] - 4, v[1] + 26, 'rΔθ = 5 m', BLUE, at='middle', size=15, bold=True)
    return s


def arrows(t, num):
    s = Sheet(700, 450)
    u = 42
    p = Plane(70, 400, u, u)
    a, b = SPOT
    s.arrow(*p(0, 0), *p(4, 0), GREY, 1.5)
    s.text(p(4, 0)[0] + 8, p(0, 0)[1] + 5, t['east'], at='start', size=15)
    s.arrow(*p(0, 0), *p(0, 4), GREY, 1.5)
    s.text(p(0, 4)[0], p(0, 4)[1] - 8, t['north'], size=15)
    s.line(*p(0, 0), *p(a * 1.02, b * 1.02), GREY, 1.5, '6 5')
    k = .62
    s.curve([p(*place(5, pi * j / 60)) for j in range(4, 27)], PALE, 2)
    top = (a + EAST * k, b + NORTH * k)
    e, f = (a + EAST * k, b), (a + 6 * k, b + 8 * k)
    s.line(*p(*e), *p(*top), BLUE, 1.5, '5 5')
    s.line(*p(a, b + NORTH * k), *p(*top), BLUE, 1.5, '5 5')
    s.line(*p(*f), *p(*top), ORANGE, 1.5, '5 5')
    s.line(*p(a + 4 * k, b - 3 * k), *p(*top), ORANGE, 1.5, '5 5')
    s.arrow(*p(a, b), *p(*e), BLUE, 4, head=12)
    s.arrow(*p(a, b), *p(a, b + NORTH * k), BLUE, 4, head=12)
    s.arrow(*p(a, b), *p(*f), ORANGE, 4, head=12)
    s.arrow(*p(a, b), *p(a + 4 * k, b - 3 * k), ORANGE, 4, head=12)
    s.arrow(*p(a, b), *p(*top), INK, 5, head=14)
    s.dot(*p(a, b), INK, 7)
    s.text(p(a, b)[0] - 12, p(a, b)[1] + 2, f"(3{t['sep']} 4)", at='end', size=15, bold=True)
    s.text(p(*e)[0] + 8, p(*e)[1] + 18, f"10 {t['to']}{t['east']}", BLUE, at='middle', size=16, bold=True)
    s.text(p(a, 0)[0] - 10, p(0, b + NORTH * k)[1] + 8, f"5 {t['to']}{t['north']}", BLUE, at='end', size=16, bold=True)
    s.text(p(*f)[0] + 12, p(*f)[1], f"10 {t['outward']}", ORANGE, at='start', size=16, bold=True)
    s.text(p(a + 4 * k, 0)[0] + 12, p(0, b - 3 * k)[1] + 10, f"5 {t['around']}", ORANGE, at='start', size=16, bold=True)
    s.text(p(*top)[0] + 12, p(*top)[1] + 4, t['steep'], at='start', size=15, bold=True)
    s.dot(*p(0, 0), INK, 5)
    s.text(p(0, 0)[0] - 8, p(0, 0)[1] + 22, t['station'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((scene, names, fields, balloon, arrows, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
