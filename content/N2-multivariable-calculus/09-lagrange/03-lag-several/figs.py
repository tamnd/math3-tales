"""Pictures of N2 9.3: the tower with the slanted edge, the mixed arrow, the edge from above and unrolled, and the old board close against the wall."""
from math import cos, pi, radians, sin, sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Plane, Sheet, both
from sums import height

TURN = [k * pi / 60 for k in range(121)]


def tower(t, num):
    """Seen from the southeast: to the right is northeast, and to the back is northwest."""
    s = Sheet(700, 430)
    cx, cy, unit, back = 290, 270, 82, 26

    def q(x, y, z):
        return cx + unit * (x + y) / sqrt(2), cy - unit * z - back * (y - x) / sqrt(2)

    def turned(r, d, z):
        return q((r - d) / sqrt(2), (r + d) / sqrt(2), z)

    board = [turned(r, d, 1 - sqrt(2) * r) for r, d in ((-1.17, -1.7), (1.25, -1.7), (1.25, 1.7), (-1.17, 1.7))]
    s.poly(board, fill=BLUE, stroke=BLUE, width=1.5, opacity=.12)
    low = -1.35
    ring = [q(cos(a), sin(a), height(cos(a), sin(a))) for a in TURN]
    front = [q(cos(a), sin(a), height(cos(a), sin(a))) for a in (radians(225 + 3 * k) for k in range(61))]
    base = [q(cos(a), sin(a), low) for a in (radians(45 - 3 * k) for k in range(61))]
    s.poly(front + base, fill=SAND, stroke=INK, width=2)
    s.poly(ring, fill='#dfe8f2', stroke=ORANGE, width=5)
    a, b = q(-1 / sqrt(2), -1 / sqrt(2), 1 + sqrt(2)), q(1 / sqrt(2), 1 / sqrt(2), 1 - sqrt(2))
    s.add(kit.cat(a[0] - 2, a[1] - 3, .62))
    for X, Y in (a, b):
        s.dot(X, Y, INK, 7)
    s.text(a[0] - 38, a[1] + 8, t['high'], at='end', bold=True)
    s.text(b[0] + 32, b[1] + 6, t['low'], at='start', bold=True)
    s.text(a[0], 424, t['SW'], size=15)
    s.text(b[0], 424, t['NE'], size=15)
    s.text(cx, 330, t['wall'])
    s.text(cx, 352, 'x\u00b2 + y\u00b2 = 1', size=15)
    s.text(450, 190, t['board'], at='start')
    s.text(450, 212, 'x + y + z = 1', at='start', size=15)
    s.line(366, 200, 442, 188, GREY, 1.5)
    return s


def mixing(t, num):
    s = Sheet(700, 330)
    # left: spokes round an axle
    X, Y = 150, 170
    s.ring(X, Y, 62, 112, colour=GREY, width=1.5, dash='')
    for k in range(12):
        a = radians(30 * k + 15)
        s.arrow(X, Y, X + 62 * cos(a), Y - 112 * sin(a), '#bdbdbd', 1.8, head=8)
    s.line(X - 120, Y + 30, X, Y, ORANGE, 6)
    s.line(X + 62, Y - 15.5, X + 125, Y - 31, ORANGE, 6)
    s.line(X, Y, X + 62, Y - 15.5, ORANGE, 3, '7 6')
    s.dot(X, Y, INK, 7)
    s.text(X - 138, 30, t['ring'], at='start', size=15)
    s.line(X - 118, 40, X - 118, Y + 20, GREY, 1.2)
    s.text(X, 316, t['plane'], size=15)
    # right: the plane at the highest place, seen along the ring. To the left is southwest, outwards
    X, Y, k = 530, 250, 92
    r = sqrt(2)
    s.line(X - r * k, Y, X - r * k + r * k, Y - k, GREY, 1.5, '6 5')
    s.line(X + r * k, Y - k, X, Y - k, GREY, 1.5, '6 5')
    s.arrow(X, Y, X - 2 * k, Y, '#8a5a2b', 3)
    s.arrow(X, Y, X - r * k, Y, '#8a5a2b', 6, head=14)
    s.arrow(X, Y, X + r * k, Y - k, BLUE, 5, head=14)
    s.arrow(X, Y, X, Y - k, INK, 6, head=15)
    s.dot(X, Y, ORANGE, 8)
    s.text(X - 2 * k, Y + 28, t['aw'], at='start', size=15)
    s.text(X - 2 * k, Y + 50, num(.707, 3) + ' ' + t['of'], at='start', size=15, bold=True)
    s.text(X + 22, Y + 28, t['ab'], at='start', size=15)
    s.text(X + 22, Y + 50, '1 ' + t['of'], at='start', size=15, bold=True)
    s.text(X, Y - k - 14, t['ah'], bold=True)
    s.text(X, 28, t['at'], size=15)
    return s


def above(t, num):
    s = Sheet(700, 424)
    p = Plane(250, 212, 118)
    r = sqrt(2)
    for z, wide, colour in ((1 - r, 3.5, BLUE), (0, 1.3, GREY), (1, 1.3, GREY), (2, 1.3, GREY), (1 + r, 3.5, BLUE)):
        c = 1 - z  # the line x + y = c
        a, b = max(-1.6, c - 1.6), min(1.6, c + 1.6)
        s.line(*p(a, c - a), *p(b, c - b), colour, wide)
        X, Y = p(b, c - b)
        s.text(X + (10 if b > 1.59 else 0), Y + (5 if b > 1.59 else 20), num(z, 3) if wide > 2 else num(z), at='start' if b > 1.59 else 'middle', bold=wide > 2, size=15)
    s.curve([p(cos(a), sin(a)) for a in TURN], ORANGE, 5)
    for sign, words, at, dx, dy in ((-1, t['high'], 'end', -12, 30), (1, t['low'], 'start', 14, -14)):
        X, Y = p(sign / r, sign / r)
        s.dot(X, Y, INK, 7)
        s.text(X + dx, Y + dy, words, at=at, bold=True)
    s.text(560, 190, t['num'], size=15)
    s.text(560, 210, t['num2'], size=15)
    s.arrow(628, 104, 628, 62, INK, 2)
    s.text(628, 52, t['N'], bold=True)
    return s


def unrolled(t, num):
    s = Sheet(700, 330)
    left, wide, zero, unit = 70, 580, 238, 76

    def q(a, z):
        return left + wide * a / 360, zero - unit * z

    for z in (0, 1, 2):
        s.line(left, zero - unit * z, left + wide, zero - unit * z, PALE if z else GREY, 1.3)
        s.text(left - 12, zero - unit * z + 5, num(z), GREY, at='end', size=14)
    s.curve([q(a, height(cos(radians(a)), sin(radians(a)))) for a in range(0, 361, 3)], ORANGE, 4)
    for k in range(5):
        s.text(left + wide * k / 4, 314, t['EN'][k], size=15)
        s.line(left + wide * k / 4, zero + 46, left + wide * k / 4, zero + 54, GREY, 1.5)
    for a, words, dy in ((45, num(1 - sqrt(2), 3), 24), (225, num(1 + sqrt(2), 3), -14)):
        X, Y = q(a, height(cos(radians(a)), sin(radians(a))))
        s.dot(X, Y, INK, 7)
        s.text(X, Y + dy, words, bold=True)
    for a in (0, 90, 180, 270):
        s.dot(*q(a, height(round(cos(radians(a))), round(sin(radians(a))))), ORANGE, 6)
    s.text(20, 24, t['height'], GREY, at='start', size=14)
    return s


def leaning(t, num):
    s = Sheet(700, 330)
    p = Plane(200, 172, 112)
    s.poly([p(cos(a), sin(a)) for a in TURN], fill=SAND, stroke='#8a5a2b', width=5)
    s.line(*p(1.03, -1.3), *p(1.03, 1.3), BLUE, 5)
    X, Y = p(1, 0)
    s.arrow(X, Y - 7, X + 200, Y - 7, '#8a5a2b', 4)
    s.arrow(X, Y + 7, X + 100, Y + 7, BLUE, 4)
    s.arrow(X, Y, X, Y - 92, INK, 4)
    s.dot(X, Y, ORANGE, 9)
    s.text(X + 110, Y - 20, t['aw'], at='start', size=15)
    s.text(X + 110, Y + 28, t['ab'], at='start', size=15)
    s.text(X + 14, Y - 82, t['af'], at='start', size=15, bold=True)
    s.text(p(0, 0)[0] - 20, p(0, 0)[1] + 6, t['wall'])
    s.text(X + 18, p(0, -1.25)[1], t['lean'], at='start')
    s.text(24, 26, t['top'], GREY, at='start', size=14)
    s.arrow(640, 90, 640, 48, INK, 2)
    s.text(640, 38, t['N'], bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


TEXT = {
    'en': {'high': 'highest place', 'low': 'lowest place', 'SW': 'southwest', 'NE': 'northeast', 'wall': 'wall', 'board': 'slanted board', 'ring': 'a small piece of the ring', 'plane': 'all arrows square to the ring', 'aw': 'arrow of the wall',
           'ab': 'arrow of the board', 'ah': 'arrow of the height', 'of': 'times', 'at': 'at the highest place, seen along the ring', 'num': 'The numbers at the lines', 'num2': 'are the heights 1 \u2212 x \u2212 y.', 'N': 'N',
           'EN': ['east', 'north', 'west', 'south', 'east'], 'height': 'height z', 'af': 'arrow of f = y', 'lean': 'old board', 'top': 'seen from above',
           'road': [('the edge', 'two rules at once'), ('one rule', 'gives no answer'), ('a mixed arrow', 'so much wall and board'), ('the best place', '2.414, in the southwest'), ('two prices', 'one for each rule'), ('the old board', 'no mixture')],
           'titles': ['A round tower cut by a slanted board; the cat sits at the highest place of the ring, in the southwest', 'A wave: the height of the edge from east through north, west and south back to east', 'Left: arrows like spokes round the ring. Right: the upright arrow is the sum of 0.707 times the arrow of the wall and the arrow of the board',
                      'A circle from above with five straight contour lines; the lines -0.414 and 2.414 only touch it',
                      'From above: a circle, a board that touches it in the east, two arrows to the east and one to the north', 'Six boxes with the steps of the tale']},
    'vi': {'high': 'chỗ cao nhất', 'low': 'chỗ thấp nhất', 'SW': 'tây nam', 'NE': 'đông bắc', 'wall': 'tường', 'board': 'ván nghiêng', 'ring': 'một đoạn ngắn của vòng', 'plane': 'mọi mũi tên vuông góc với vòng', 'aw': 'mũi tên của tường',
           'ab': 'mũi tên của ván', 'ah': 'mũi tên của độ cao', 'of': 'lần', 'at': 'tại chỗ cao nhất, nhìn dọc theo vòng', 'num': 'Số ghi ở mỗi đường', 'num2': 'là độ cao 1 \u2212 x \u2212 y.', 'N': 'B',
           'EN': ['đông', 'bắc', 'tây', 'nam', 'đông'], 'height': 'độ cao z', 'af': 'mũi tên của f = y', 'lean': 'tấm ván cũ', 'top': 'nhìn từ trên xuống',
           'road': [('mép tháp', 'hai quy định một lúc'), ('một quy định', 'không có câu trả lời'), ('mũi tên pha', 'mấy phần tường và ván'), ('chỗ cao nhất', '2,414, ở phía tây nam'), ('hai cái giá', 'mỗi quy định một giá'), ('tấm ván cũ', 'không pha được')],
           'titles': ['Cái tháp tròn bị cắt bởi tấm ván nghiêng; con mèo ngồi ở chỗ cao nhất của chiếc vòng, phía tây nam', 'Một đường sóng: độ cao của mép tháp từ đông qua bắc, tây, nam rồi trở về đông', 'Bên trái: các mũi tên như nan hoa quanh chiếc vòng. Bên phải: mũi tên thẳng đứng là tổng của 0,707 lần mũi tên của tường và mũi tên của ván',
                      'Đường tròn nhìn từ trên xuống với năm đường mức thẳng; hai đường -0,414 và 2,414 chỉ chạm vào nó',
                      'Nhìn từ trên xuống: đường tròn, tấm ván chạm nó ở phía đông, hai mũi tên chỉ về đông và một mũi tên chỉ về bắc', 'Sáu ô ghi các bước của truyện']},
}


def draw(lang, t, num):
    for n, picture in enumerate((tower, unrolled, mixing, above, leaning, road), 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
