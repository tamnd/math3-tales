"""The six pictures of the workshop: the board on coins, three posts in the fog, the potato, the chart of a board, the balloon, and the cable."""
import os
import sys
from math import cos, hypot, pi, sin, sqrt

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
from mountain import SNOW, WOOD, Space, compass, hut
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import quotient

RED = '#b3261e'
TEXT = {
    'en': dict(
        N='N', E='E', corners=['0 cm', '2 cm', '4 cm', '?'], ask='Where is up?', water='water', card='card', pick='toothpick', side='from the side', above='from above', ratio='gap divided by distance',
        ways=['east', 'north', 'west', 'south', 'east'], before='before', after='after', hut='hut', top='summit',
        titles=['A leaning square board. One corner lies on the table, two stand on stacks of coins with 2 and 4 centimetres, and the fourth is in the air',
                'Three posts A, B and C in the fog, each with two measured directions and their slopes',
                'A half potato from the side with three heights of water and a card that touches it, and the same potato from above with rings',
                'A chart of the gap divided by the distance in all directions around the stake. It reaches about 2.24',
                'A large and a small square on rubber before and after. The large one gets bent sides, the small one is almost a parallelogram',
                'A cable with two cabins between the hut and the summit, a clock and a thermometer']),
    'vi': dict(
        N='bắc', E='đông', corners=['0 cm', '2 cm', '4 cm', '?'], ask='Lối nào lên dốc?', water='nước', card='bưu thiếp', pick='cây tăm', side='nhìn từ bên hông', above='nhìn từ trên xuống', ratio='khe hở chia cho khoảng cách',
        ways=['đông', 'bắc', 'tây', 'nam', 'đông'], before='trước', after='sau', hut='nhà gỗ', top='đỉnh',
        titles=['Tấm ván vuông kê nghiêng. Một góc nằm trên bàn, hai góc kê trên chồng đồng xu cao 2 và 4 xentimét, góc thứ tư lơ lửng',
                'Ba cây cọc A, B và C trong sương mù, mỗi cọc có hai hướng đã đo cùng độ dốc',
                'Nửa củ khoai tây nhìn từ bên hông với ba mức nước và tấm bưu thiếp chạm vào, và củ khoai ấy nhìn từ trên với các vòng',
                'Biểu đồ khe hở chia cho khoảng cách theo mọi hướng quanh cọc. Đường vẽ lên đến khoảng 2,24',
                'Một hình vuông lớn và một hình vuông nhỏ trên cao su, trước và sau. Hình lớn bị cong cạnh, hình nhỏ gần như hình bình hành',
                'Đường cáp có hai cabin nối căn nhà gỗ với đỉnh, một đồng hồ và một nhiệt kế']),
}


def one(s, t, num):
    q = Space(s, 262, 262, 12.5, 12.5, -28, 26)
    s.poly([q.at(x, y) for x, y in ((-3, -3), (24, -3), (24, 24), (-3, 24))], '#f3ece0', GREY, 1)
    s.poly([q.at(x, y) for x, y in ((0, 0), (20, 0), (20, 20), (0, 20))], '#e2d8c6')
    for x, y, z in ((0, 20, 4), (20, 0, 2)):
        for i in range(int(z / .5)):
            a, b = q.at(x, y, i * .5)
            s.add(f'<ellipse cx="{a:.1f}" cy="{b - 3:.1f}" rx="15" ry="6.5" fill="#d8b25a" stroke="{INK}" stroke-width=".8"/>')
    s.line(*q.at(20, 20, 0), *q.at(20, 20, 6), GREY, 1.5, '5 4')
    s.poly([q.at(0, 0, 0), q.at(20, 0, 2.4), q.at(20, 20, 6.4), q.at(0, 20, 4.4)], WOOD, '#6b4a2b', 2, .9)
    # the tape on the southwest corner
    s.poly([q.at(x, y, .1) for x, y in ((-2.6, .6), (.6, -2.6), (2.6, -.6), (-.6, 2.6))], '#f7f3da', GREY, 1, .9)
    # a pencil that lies from west to east, and the way in which it rolls

    def up(x, y):
        return q.at(x, y, .1 * x + .2 * y + .5)
    s.line(*up(7, 12), *up(14.6, 12), '#2a6fbb', 7)
    s.line(*up(14.6, 12), *up(16, 12), INK, 3)
    s.arrow(*up(11, 10.8), *up(11, 6), INK, 2, head=9)
    for (x, y, z), words, dx, dy, at in zip(((0, 0, 0), (20, 0, 2.4), (0, 20, 4.4), (20, 20, 6.4)), t['corners'], (-52, 24, -12, 16), (14, 14, -10, 2), ('end', 'start', 'end', 'start'), strict=True):
        a, b = q.at(x, y, z)
        s.text(a + dx, b + dy, words, at=at, bold=True, size=18 if words != '?' else 26)
    for end, words, dx, dy in (((3, -11), t['E'], 8, 8), ((-11, 3), t['N'], -4, -10)):
        a, b = q.at(*end)
        s.arrow(*q.at(-11, -11), a, b, GREY, 2)
        s.text(a + dx, b + dy, words, at='start' if dx > 0 else 'middle', bold=True)


def two(s, t, num):
    d = sqrt(.5)
    for i, (name, pair) in enumerate((('A', ((1, 0, 120), (0, 1, 160))), ('B', ((1, 0, 50), (-d, d, 0))), ('C', ((1, 0, 0), (.6, .8, -80))))):
        x, y = 122 + 228 * i, 132
        s.dot(x, y, '#e6ebef', 96)
        s.ring(x, y, 96, 96, GREY, 1, '')
        for u, v, slope in pair:
            s.arrow(x, y, x + 80 * u, y - 80 * v, BLUE, 2.5, head=9)
            a, b = x + 52 * u + (26 if v > .9 else 0) + (36 if .7 < v < .9 and u > 0 else 0) + (24 if u < 0 else 0), y - 52 * v + (22 if v == 0 else 0) + (12 if .7 < v < .9 and u > 0 else 0)
            s.text(a, b + 2, num(slope), bold=True)
        s.dot(x, y, RED, 6)
        s.text(x - 16, y + 20, name, bold=True, size=18)
        s.text(x, 256, t['ask'], size=15)
    compass(s, 350, 300, t, 14)


def three(s, t, num):
    x0, y0, a, b = 180, 230, 140, 130
    s.curve([(x0 - 172, y0 - 110), (x0 - 160, y0 + 6), (x0 + 160, y0 + 6), (x0 + 172, y0 - 110)], GREY, 3)
    s.poly([(x0 + a * cos(w), y0 - b * sin(w)) for w in (pi * i / 60 for i in range(61))], '#e7c98f', '#7a5a2b', 2)
    for j in (1, 2, 3):
        w = 33 * j
        r = a * sqrt(1 - (w / b) ** 2)
        s.line(x0 - 168, y0 - w, x0 - r, y0 - w, BLUE, 1.5)
        s.line(x0 + r, y0 - w, x0 + 168, y0 - w, BLUE, 1.5)
        s.line(x0 - r, y0 - w, x0 + r, y0 - w, '#7a5a2b', 1.5, '5 4')
    s.text(x0 - 168, y0 - 128, t['water'], INK, at='start', size=15)
    # the card touches the ellipse at the angle v, and the line along the card is its tangent
    v = pi * .3
    px, py = x0 + a * cos(v), y0 - b * sin(v)
    tx, ty = -a * sin(v), -b * cos(v)
    n = hypot(tx, ty)
    s.line(px + 64 * tx / n, py + 64 * ty / n, px - 64 * tx / n, py - 64 * ty / n, INK, 5)
    s.dot(px, py, RED, 6)
    s.text(px - 66, py - 42, t['card'], at='end')
    # the toothpick is square to the card
    s.line(px, py, px - 62 * ty / n, py + 62 * tx / n, INK, 3)
    s.text(px + 42, py - 50, t['pick'], at='start')
    s.text(x0, 268, t['side'], bold=True)
    x1, y1 = 530, 130
    s.ring(x1, y1, 118, 104, '#7a5a2b', 2, '')
    s.add(f'<ellipse cx="{x1}" cy="{y1}" rx="118" ry="104" fill="#e7c98f"/>')
    for j in (1, 2, 3):
        r = sqrt(1 - (33 * j / b) ** 2)
        s.ring(x1, y1, 118 * r, 104 * r, '#7a5a2b', 1.5, '')
    s.line(x1 + 118 * cos(v), y1, x1 + 118 * (cos(v) - 62 * ty / n / a), y1, INK, 3)
    s.dot(x1 + 118 * cos(v), y1, RED, 6)
    s.text(x1, 268, t['above'], bold=True)


def four(s, t, num):
    x, y, w, h = 90, 250, 520, 72
    for j in range(4):
        s.line(x, y - h * j, x + w, y - h * j, GREY if j == 0 else '#dde2e6', 1.5)
        s.text(x - 10, y - h * j + 5, num(j), GREY, at='end', size=14)
    for i, words in enumerate(t['ways']):
        s.text(x + w * i / 4, y + 24, words, GREY, size=15)
    s.curve([(x + w * i / 120, y - h * quotient(0, 0, .01 * cos(pi * i / 60), .01 * sin(pi * i / 60))) for i in range(121)], ORANGE, 3.5)
    s.text(x - 20, 18, t['ratio'], at='start', size=15)


def rubber(x, y):
    """What the blowing does to the place (x, y), in centimetres: a growth that is larger far from the middle, and a small turn."""
    r = 1 + .05 * (x * x + y * y)
    return 1.7 * r * x + .25 * y + .1 * y * y, 1.5 * r * y - .15 * x + .12 * x * x


def five(s, t, num):
    def frame(at, sides, fill, n=10):
        x, y, a = sides
        edge = [(x + a * i / n, y) for i in range(n)] + [(x + a, y + a * i / n) for i in range(n)] + [(x + a - a * i / n, y + a) for i in range(n)] + [(x, y + a - a * i / n) for i in range(n)]
        s.poly([at(*q) for q in edge], fill, INK, 2)
    for i, (x0, y0, u, f) in enumerate(((130, 150, 28, lambda x, y: (x, y)), (450, 160, 28, rubber))):
        def at(x, y, x0=x0, y0=y0, u=u, f=f):
            a, b = f(x, y)
            return x0 + u * a, y0 - u * b
        if i:
            s.add(f'<ellipse cx="{x0 + 6}" cy="{y0 - 10}" rx="176" ry="142" fill="#f5d9cf" stroke="{GREY}"/>')
        else:
            s.add(f'<ellipse cx="{x0}" cy="{y0 - 10}" rx="88" ry="72" fill="#f5d9cf" stroke="{GREY}"/>')
        frame(at, (-1.5, -1.5, 3), SAND)
        frame(at, (1.75, -.2, .4), BLUE)
        s.text(x0, 324, t['after' if i else 'before'], bold=True)
    s.arrow(232, 150, 266, 150, GREY, 3)


def six(s, t, num):
    s.poly([(0, 290), (0, 262), (110, 250), (190, 236), (300, 214), (400, 168), (480, 108), (540, 58), (600, 84), (650, 140), (700, 180), (700, 290)], SNOW, '#9aa4ac', 1.5)
    hut(s, 110, 250, 1.6)
    s.text(110, 278, t['hut'], size=15)
    a, b = (110, 196), (540, 38)
    s.line(540, 58, *b, INK, 4)
    s.line(110, 216, *a, INK, 4)
    s.line(*a, *b, INK, 2)
    s.text(566, 46, t['top'], at='start', size=15)
    for f in (.28, .68):
        x, y = a[0] + f * (b[0] - a[0]), a[1] + f * (b[1] - a[1])
        s.line(x, y, x, y + 14, INK, 2)
        s.rect(x - 26, y + 14, 52, 42, '#9c4a32', INK, 1.5, r=5)
        s.rect(x - 21, y + 18, 42, 25, '#fff', INK, 1, r=2)
        if f < .5:
            # Oliver, as much of him as the window shows
            s.add(f'<clipPath id="window"><rect x="{x - 20:.1f}" y="{y + 18.5:.1f}" width="40" height="24"/></clipPath><g clip-path="url(#window)">{kit.person("oliver", round(x, 1), round(y + 64, 1), .36)}</g>')
    # the clock and the thermometer
    s.dot(150, 62, INK, 37)
    s.dot(150, 62, '#fff', 33)
    for i in range(12):
        c, d = cos(pi * i / 6), sin(pi * i / 6)
        s.line(150 + 27 * c, 62 + 27 * d, 150 + 31 * c, 62 + 31 * d, INK, 2)
    # half past five, before sunrise
    s.line(150, 62, 150, 87, INK, 3)
    s.line(150, 62, 150 + 17 * sin(pi * 11 / 12), 62 - 17 * cos(pi * 11 / 12), INK, 4)
    s.rect(236, 22, 16, 66, '#fff', INK, 2, r=8)
    s.rect(241, 56, 6, 34, RED)
    s.dot(244, 94, INK, 13)
    s.dot(244, 94, RED, 11)
    for i in range(4):
        s.line(256, 34 + 14 * i, 264, 34 + 14 * i, INK, 1.5)


def draw(lang, t, num):
    for name, size, picture in (('01', 340, one), ('02', 340, two), ('03', 284, three), ('04', 286, four), ('05', 340, five), ('06', 292, six)):
        s = Sheet(700, size)
        picture(s, t, num)
        s.save(name, lang, t['titles'][int(name) - 1])


both(draw, TEXT)
