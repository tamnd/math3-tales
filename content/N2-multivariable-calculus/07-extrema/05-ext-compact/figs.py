"""The seven pictures of N2 7.5: a round pasture, its fence and a goat."""
import runpy
from math import cos, hypot, pi, sin
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import QUARTERS, TOP, f, shrink

land = runpy.run_path(str(Path(__file__).parent.with_name('01-ext-critical') / 'land.py'))
dish, contour = land['dish'], land['contour']
WOOD = '#8a6d46'
TEXT = {
    'en': dict(
        x='100 m east', y='100 m north', map='the map', space='from the south', low='level board', angle='direction from the middle', height='height (10 m)', names=['E', 'N', 'W', 'S', 'E'], two='the two highest places', board='the board', outside='outside', cut='the first cut', again='the good quarter, cut again', middle='middle', fence='fence', way='from the middle (100 m)',
        fail=['no fence', 'the fence does not count', 'a ditch along the fence'], why=['up without end', 'near 2.25, never there', 'the jump spoils it'], circle='circle around (½, 0)', far='out here higher than 0.75', here='(0, 0), height 0', deep='(½, 0), height ',
        road=[('Level boards', 'put them on the list'), ('No board', 'the tip of a tent'), ('The fence', 'one letter is enough'), ('Compare the heights', 'largest and smallest')],
        titles=['A round pasture with contour lines and in space. The only level board is at the blue point', 'The height on a walk once round the fence, with two equal highest places', 'The goat at the fence: the board rises straight outward', 'A square around the pasture is cut into quarters. The good quarter is cut again and again, and the squares shrink to one place',
                'Three grounds without a highest place: one without end, one without its edge, one with a jump', 'A large circle: outside it everything is higher than at the place (0, 0)', 'Three lists and one comparison']),
    'vi': dict(
        x='100 m về đông', y='100 m về bắc', map='bản đồ', space='nhìn từ phía nam', low='ván nằm ngang', angle='hướng nhìn từ điểm giữa', height='độ cao (10 m)', names=['Đ', 'B', 'T', 'N', 'Đ'], two='hai chỗ cao nhất', board='tấm ván', outside='bên ngoài', cut='lần chia thứ nhất', again='phần tốt, chia tiếp', middle='điểm giữa', fence='hàng rào', way='tính từ điểm giữa (100 m)',
        fail=['không có rào', 'không tính hàng rào', 'có mương dọc hàng rào'], why=['lên mãi không hết', 'gần 2,25 mà không tới', 'bước nhảy làm hỏng'], circle='đường tròn quanh (½; 0)', far='ngoài này cao hơn 0,75', here='(0; 0), độ cao 0', deep='(½; 0), độ cao ',
        road=[('Ván nằm ngang', 'ghi vào danh sách'), ('Không có ván', 'như ở chóp lều'), ('Hàng rào', 'chỉ cần một ẩn'), ('So các độ cao', 'lớn nhất và nhỏ nhất')],
        titles=['Bãi chăn tròn với các đường mức và trong không gian. Chỉ ở chấm xanh tấm ván nằm ngang', 'Độ cao khi đi một vòng quanh hàng rào, có hai chỗ cao nhất bằng nhau', 'Con dê bên hàng rào: tấm ván dốc lên thẳng ra ngoài', 'Hình vuông bao quanh bãi chăn được chia làm bốn phần. Phần tốt lại được chia tiếp, và các hình vuông co về một điểm',
                'Ba mặt đất không có chỗ cao nhất: một nơi không có bờ, một nơi thiếu bờ, một nơi có bước nhảy', 'Một đường tròn lớn: ở ngoài nó mọi chỗ đều cao hơn điểm (0; 0)', 'Ba danh sách và một lần so sánh']),
}


def rounds(s, q, r, levels, colour, width=1.8, cut=1.0):
    """Contour lines inside a circle round the middle."""
    for level in levels:
        for chain in contour(f, level + 1e-9, (-r, r, -r, r), 120):
            piece = []
            for c in [*chain[::2], chain[-1], None]:
                if c and hypot(*c) <= cut:
                    piece.append(q(*c))
                elif piece:
                    if len(piece) > 1:
                        s.curve(piece, colour(level), width)
                    piece = []


def goat(s, x, y, k=1.0, nose=0, turn=0):
    """A goat that looks to the right. (x, y) is the place of its front foot, and nose lifts its head. turn tilts it, in degrees against the clock."""
    s.add(f'<g transform="rotate({-turn} {x:.1f} {y:.1f})">')
    body = '#cfc8ba'
    for d in (-44, -36, -6, 2):
        s.line(x + d * k, y - 24 * k, x + d * k, y, INK, 3 * k)
    s.ring(x - 22 * k, y - 32 * k, 29 * k, 13 * k, INK, 1.5, '')
    s.path(f'M{x - 51 * k} {y - 32 * k}a{29 * k} {13 * k} 0 1 0 {58 * k} 0a{29 * k} {13 * k} 0 1 0 {-58 * k} 0z', body, INK, 1.5)
    hx, hy = x + 16 * k, y - (58 + nose) * k
    s.poly([(x - 6 * k, y - 40 * k), (x + 5 * k, y - 30 * k), (hx + 2 * k, hy + 6 * k), (hx - 9 * k, hy + 1 * k)], body, INK, 1.5)
    s.poly([(hx - 10 * k, hy - 6 * k), (hx + 4 * k, hy - 8 * k), (hx + 19 * k, hy + 2 * k), (hx + 16 * k, hy + 8 * k), (hx - 6 * k, hy + 7 * k)], body, INK, 1.5)
    s.curve([(hx - 6 * k, hy - 6 * k), (hx - 12 * k, hy - 16 * k), (hx - 22 * k, hy - 18 * k)], INK, 3 * k)
    s.curve([(hx + 11 * k, hy + 8 * k), (hx + 9 * k, hy + 18 * k)], INK, 3 * k)
    s.dot(hx + 3 * k, hy - 2 * k, INK, 1.8 * k)
    s.line(x - 50 * k, y - 36 * k, x - 58 * k, y - 43 * k, INK, 3 * k)
    s.add('</g>')


def pasture(t, num, lang):
    s = Sheet(700, 380)
    s.text(185, 26, t['map'], bold=True)
    s.text(530, 26, t['space'], bold=True)
    q = Sheet().plane(185, 190, 120, xs=(0, 0), ys=(0, 0), grid=False, numbers=False)
    for v in (-1, 0, 1):
        s.line(*q(v, -1.1), *q(v, 1.1), PALE, 1)
        s.line(*q(-1.1, v), *q(1.1, v), PALE, 1)
        s.text(q(v, 0)[0], 342, num(v), GREY, size=14)
        s.text(44, q(0, v)[1] + 5, num(v), GREY, at='end', size=14)
    rounds(s, q, 1, (-.2, -.1, .1, .25, .5, .75, 1, 1.25, 1.5, 1.75, 2), lambda z: land['tone']((z + .6) / 2.85, 0) if z > .8 else BLUE)
    s.ring(*q(0, 0), 120, colour=WOOD, width=5, dash='')
    for k in range(24):
        s.dot(*q(cos(k * pi / 12), sin(k * pi / 12)), WOOD, 5)
    s.dot(*q(.5, 0), BLUE, 6)
    s.text(185, 368, t['x'], size=15)
    s.text(20, 50, t['y'], at='start', size=15)
    sp = dish(s, f, 530, 240, 130, 42, -.25, 2.25, tilt=34, bare=2)
    s.curve([sp(cos(k * pi / 60), sin(k * pi / 60), f(cos(k * pi / 60), sin(k * pi / 60))) for k in range(121)], WOOD, 3.5)
    s.dot(*sp(.5, 0, -.25), BLUE, 6)
    s.dot(440, 362, BLUE, 6)
    s.text(454, 367, t['low'], at='start', size=15)
    s.save('01', lang, t['titles'][0])


def walk(t, num, lang):
    s = Sheet(700, 320)

    def q(u, z):
        return 80 + 570 * u / (2 * pi), 250 - 72 * z
    for z in (0, 1, 2):
        s.line(*q(0, z), *q(2 * pi, z), PALE if z else GREY, 1.2)
        s.text(70, q(0, z)[1] + 5, num(z), GREY, at='end', size=14)
    for k, name in enumerate(t['names']):
        s.line(*q(k * pi / 2, 0), *q(k * pi / 2, 2.4), PALE, 1)
        s.text(q(k * pi / 2, 0)[0], 274, name, GREY, size=15)
    s.curve([q(k * pi / 90, f(cos(k * pi / 90), sin(k * pi / 90))) for k in range(181)], WOOD, 4)
    for u in (2 * pi / 3, 4 * pi / 3):
        s.dot(*q(u, 2.25), ORANGE, 7)
    s.text(q(pi, 0)[0], 48, t['two'] + ': ' + num(2.25), bold=True, size=15)
    s.text(365, 306, t['angle'], size=15)
    s.text(24, 30, t['height'], at='start', size=15)
    s.save('02', lang, t['titles'][1])


def chin(t, num, lang):
    s = Sheet(700, 380)
    q = Sheet().plane(190, 268, 180, xs=(0, 0), ys=(0, 0), grid=False, numbers=False)
    box = (-1.03, .35, -.15, 1.3)
    for z in (.1, .25, .5, 1, 1.5, 2, 2.25, 2.5, 3, 3.5):
        for chain in contour(f, z + 1e-9, box, 120):
            s.curve([q(*c) for c in [*chain[::2], chain[-1]]], ORANGE if z == 2.25 else '#c9c2b4', 3 if z == 2.25 else 1.5)
    s.curve([q(cos(k * pi / 180), sin(k * pi / 180)) for k in range(70, 181)], WOOD, 5)
    s.line(*q(0, 0), *q(*TOP), GREY, 1.5, '5 5')
    s.arrow(*q(*TOP), *q(TOP[0] * 1.4, TOP[1] * 1.4), INK, 3)
    s.dot(*q(*TOP), ORANGE, 7)
    s.dot(*q(0, 0), GREY, 4)
    s.text(q(0, 0)[0] + 10, q(0, 0)[1] + 18, t['middle'], at='start', size=14)
    s.text(135, 340, t['map'], bold=True)
    s.rect(4, 4, 250, 20, '#fff')

    def p(r, z):
        return 360 + 235 * r, 290 - 62 * z

    def g(r):
        return f(r * TOP[0], r * TOP[1])
    ground = [p(r / 50, g(r / 50)) for r in range(63)]
    s.poly([*ground, (p(1.24, 0)[0], 314), (p(0, 0)[0], 314)], SAND)
    s.curve(ground, INK, 2.5)
    a, b = p(1, 2.25)
    s.line(*p(.72, 2.25 - .28 * 4), *p(1.24, 2.25 + .24 * 4), ORANGE, 2.5, '7 5')
    s.line(a + 4, b, a + 4, b - 50, WOOD, 6)
    goat(s, a - 1, p(0, g(1 - 1 / 235))[1] - 1, .92, nose=3, turn=35)
    for r in (0, .5, 1):
        s.text(p(r, 0)[0], 338, num(r), GREY, size=14)
    s.text(p(.6, 0)[0], 362, t['way'], size=15)
    s.text(a + 4, b - 70, t['fence'], size=14)
    s.text(p(.72, 0)[0] + 6, p(0, 1.13)[1] + 24, t['board'], at='start', size=14)
    s.save('03', lang, t['titles'][2])


def quarters(t, num, lang):
    """The square around the pasture, and the good quarter three times larger."""
    s = Sheet(700, 360)
    for x0, y0, unit, key in ((175, 185, 125, 'cut'), (655, 335, 250, 'again')):
        def q(x, y, x0=x0, y0=y0, unit=unit):
            return x0 + unit * x, y0 - unit * y
        whole = key == 'cut'
        s.text(q(0 if whole else -.5, 0)[0], 30, t[key], bold=True)
        boxes = shrink(5)[0 if whole else 1:2 if whole else 6]
        for k, (a, b, side) in enumerate(boxes):
            if k or not whole:
                s.rect(*q(a, b + side), unit * side, unit * side, ORANGE, opacity=.16)
            if k + 1 < len(boxes):
                s.line(*q(a, b + side / 2), *q(a + side, b + side / 2), INK, 1.5)
                s.line(*q(a + side / 2, b), *q(a + side / 2, b + side), INK, 1.5)
        a, b, side = boxes[0]
        s.rect(*q(a, b + side), unit * side, unit * side, stroke=INK, width=2)
        s.curve([q(cos(k * pi / 180), sin(k * pi / 180)) for k in (range(361) if whole else range(90, 181))], WOOD, 4)
        s.dot(*q(*TOP), ORANGE, 6)
        if whole:
            for (a, b), z in QUARTERS.items():
                x, y = q(.42 * a, .42 * b)
                s.text(x, y + 6, num(z), size=18, bold=True)
    s.arrow(310, 110, 392, 110, INK, 2)
    s.save('04', lang, t['titles'][3])


def fails(t, num, lang):
    s = Sheet(700, 290)
    for k in range(3):
        x0 = 30 + 230 * k

        def p(r, z, x0=x0):
            return x0 + 145 * r, 220 - 56 * z

        def g(r):
            return 1.75 * r * r + .5 * r
        end = 1.14 if k == 0 else 1
        s.text(x0 + 88, 28, t['fail'][k], bold=True, size=15)
        s.line(x0, 220, x0 + 178, 220, GREY, 1.5)
        pts = [p(r / 60 * end, g(r / 60 * end)) for r in range(61)]
        s.curve(pts, INK, 3)
        if k == 0:
            s.arrow(*p(1.14, g(1.14)), *p(1.2, g(1.2)), INK, 3, head=12)
        else:
            s.line(*p(0, 2.25), *p(1.1, 2.25), ORANGE, 1.5, '6 5')
            s.add(f'<circle cx="{p(1, 0)[0]:.1f}" cy="{p(0, 2.25)[1]:.1f}" r="6" fill="#fff" stroke="{INK}" stroke-width="2.5"/>')
            s.text(x0 + 4, p(0, 2.25)[1] - 9, num(2.25), at='start', size=14)
        if k == 2:
            s.line(p(1, 0)[0], p(0, 2.05)[1], p(1, 0)[0], p(0, .15)[1], GREY, 1.5, '4 5')
            s.dot(*p(1, 0), INK, 6)
        s.text(p(0, 0)[0], 240, '0', GREY, size=14)
        s.text(p(1, 0)[0], 240, num(1), GREY, size=14)
        s.text(x0 + 184, 225, 's', size=15, italic=True)
        s.text(x0 + 88, 270, t['why'][k], size=15)
    s.save('05', lang, t['titles'][4])


def far(t, num, lang):
    s = Sheet(700, 360)
    q = Sheet().plane(220, 180, 92, xs=(0, 0), ys=(0, 0), grid=False, numbers=False)
    box = (-1.85, 2.1, -1.6, 1.6)
    s.rect(*q(box[0], box[3]), 92 * 3.95, 92 * 3.2, ORANGE, opacity=.14)
    s.dot(*q(.5, 0), '#fff', 92)
    for z in (-.15, 0, .25, .75, 1.5, 2.5, 4, 6):
        for chain in contour(f, z + 1e-9, box, 120):
            s.curve([q(*c) for c in [*chain[::2], chain[-1]]], BLUE if z < .01 else '#c9a27c', 1.8)
    s.rect(*q(box[0], box[3]), 92 * 3.95, 92 * 3.2, stroke=GREY)
    s.ring(*q(.5, 0), 92, colour=INK, width=2.5, dash='')
    s.dot(*q(.5, 0), BLUE, 6)
    s.dot(*q(0, 0), INK, 5)
    x = 440
    s.ring(x + 12, 105, 11, colour=INK, width=2.5, dash='')
    s.text(x + 34, 110, t['circle'], at='start', size=15)
    s.rect(x, 135, 26, 18, ORANGE, GREY, opacity=.14)
    s.text(x + 34, 150, t['far'], at='start', size=15)
    s.dot(x + 12, 184, INK, 5)
    s.text(x + 34, 190, t['here'], at='start', size=15)
    s.dot(x + 12, 224, BLUE, 6)
    s.text(x + 34, 230, t['deep'] + num(-.25), at='start', size=15)
    s.save('06', lang, t['titles'][5])


def draw(lang, t, num):
    pasture(t, num, lang)
    walk(t, num, lang)
    chin(t, num, lang)
    quarters(t, num, lang)
    fails(t, num, lang)
    far(t, num, lang)
    s = Sheet(700, 210)
    for k, (title, line) in enumerate(t['road'][:3]):
        x = 20 + 226 * k
        s.rect(x, 14, 208, 68, SAND, INK, r=9)
        s.text(x + 104, 43, title, bold=True)
        s.text(x + 104, 65, line, size=14)
        s.arrow(x + 104, 88, 350 + 60 * (k - 1), 126, INK, 2)
    s.rect(226, 130, 248, 68, SAND, INK, r=9)
    s.text(350, 159, t['road'][3][0], bold=True)
    s.text(350, 181, t['road'][3][1], size=14)
    s.save('07', lang, t['titles'][6])


both(draw, TEXT)
