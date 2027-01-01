"""The eight pictures of N2 13.4: the fence with a hundred bends, the ways out of it, and the wind round a pole, drawn from sums.py."""
import sys
from math import cos, hypot, pi, sin
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
from fields import GRASS, WATER, bend, tip, vane
from sheet import BLUE, GREY, INK, ORANGE, PALE, Plane, Sheet, both
from sums import FAR, FENCE, GOAT, GOAT_TURNS, SCARECROW, SCARECROW_TURNS, crossings, pole_wind, triangles

WOOD = '#8a5a2b'
TEXT = {
    'en': dict(
        goat='goat', scarecrow='scarecrow', puddle='old puddle', corners='100 corners', out='crossings on the way out', simple='no crossing: one inside', eight='crosses itself', left='field on the left', right='field on the right',
        pieces='98 triangles', pole='pole', strength='strength', walk='fence, counterclockwise', hole='small circle, clockwise', curl='scalar curl 0', turns='turns of the string', walked='corners passed',
        road=[('In or out?', 'the goat does not say'), ('A straight way out', 'odd means inside'), ('One inside', 'if nothing crosses'),
              ('98 triangles', 'so the law holds'), ('The pole wind', 'the test fails at one point'), ('Once round', 'the walk finds the pole')],
        titles=['A fence like a bent corridor with a hundred corners, seen from above. Inside or outside of it stand a goat and a scarecrow',
                'Two copies of the fence. Four straight ways out from the goat cross it 3, 5, 1 and 3 times, from the scarecrow 2, 6, 2 and 2 times',
                'A bent closed curve that does not cross itself, and a figure eight that crosses itself in the middle',
                'The field inside the fence, cut by straight lines into 98 triangles',
                'Arrows on two circles round a pole. On the larger circle they are half as long',
                'The field inside the fence with a small round hole at the pole, and arrows for the two walks',
                'Two lines over the number of corners. One rises to one and a half turns and ends at 1, the other ends at 0',
                'Six steps: in or out, a straight way out, one inside, 98 triangles, the pole wind, once round']),
    'vi': dict(
        goat='dê', scarecrow='bù nhìn', puddle='vũng nước cũ', corners='100 góc', out='số lần cắt hàng rào', simple='không tự cắt: một phía trong', eight='tự cắt mình', left='ruộng bên trái', right='ruộng bên phải',
        pieces='98 tam giác', pole='cột', strength='độ mạnh', walk='hàng rào, ngược chiều kim đồng hồ', hole='đường tròn nhỏ, theo chiều kim đồng hồ', curl='rot bằng 0', turns='số vòng quay của dây', walked='số góc đã qua',
        road=[('Trong hay ngoài?', 'con dê không nói'), ('Đi thẳng ra ngoài', 'số lẻ là ở trong'), ('Một phía trong', 'khi không tự cắt'),
              ('98 tam giác', 'nên định lý đúng'), ('Gió quanh cột', 'thiếu một điểm là hỏng'), ('Đúng một vòng', 'đi quanh rào thấy cột')],
        titles=['Hàng rào như một hành lang ngoằn ngoèo có một trăm góc, nhìn từ trên xuống. Có con dê và người bù nhìn, không rõ ở trong hay ở ngoài',
                'Hai bản của hàng rào. Bốn đường thẳng đi ra từ chỗ con dê cắt rào 3, 5, 1 và 3 lần, từ chỗ bù nhìn 2, 6, 2 và 2 lần',
                'Một đường cong kín ngoằn ngoèo không tự cắt, và hình số tám tự cắt ở giữa',
                'Thửa ruộng trong hàng rào, được các đoạn thẳng cắt thành 98 tam giác',
                'Các mũi tên trên hai đường tròn quanh cột. Trên đường tròn lớn, mũi tên ngắn đi một nửa',
                'Thửa ruộng trong hàng rào với một lỗ tròn nhỏ ở chỗ cột, và mũi tên chỉ hai đường đi',
                'Hai đường vẽ theo số góc đã qua. Một đường lên đến một vòng rưỡi rồi kết thúc ở 1, đường kia kết thúc ở 0',
                'Sáu bước: trong hay ngoài, đi thẳng ra ngoài, một phía trong, 98 tam giác, gió quanh cột, đúng một vòng']),
}


def goat(s, x, y, k=1.0):
    """The goat, with her hooves at (x, y)."""
    for dx in (-11, -6, 6, 11):
        s.line(x + dx * k, y, x + dx * k, y - 12 * k, INK, 2 * k)
    s.add(f'<ellipse cx="{x:.1f}" cy="{y - 17 * k:.1f}" rx="{16 * k:.1f}" ry="{8 * k:.1f}" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
    s.poly([(x + 12 * k, y - 21 * k), (x + 18 * k, y - 33 * k), (x + 29 * k, y - 27 * k), (x + 19 * k, y - 19 * k)], fill='#fff', stroke=INK, width=1.5)
    s.line(x + 19 * k, y - 32 * k, x + 13 * k, y - 41 * k, INK, 2)
    s.line(x + 25 * k, y - 25 * k, x + 24 * k, y - 18 * k, INK, 1.5)
    s.dot(x + 21 * k, y - 28 * k, INK, 1.5)
    s.line(x - 15 * k, y - 21 * k, x - 21 * k, y - 25 * k, INK, 2)


def scarecrow(s, x, y, k=1.0):
    s.line(x, y, x, y - 30 * k, WOOD, 3)
    s.line(x - 15 * k, y - 23 * k, x + 15 * k, y - 23 * k, WOOD, 3)
    s.poly([(x - 9 * k, y - 27 * k), (x + 9 * k, y - 27 * k), (x + 7 * k, y - 9 * k), (x - 7 * k, y - 9 * k)], fill='#7f8fb5', stroke=INK, width=1)
    s.dot(x, y - 34 * k, '#f0d9a8', 6 * k)
    s.poly([(x - 9 * k, y - 37 * k), (x + 9 * k, y - 37 * k), (x, y - 49 * k)], fill=INK)


def posts(s, p, fill='none', width=2.6):
    s.poly([p(*c) for c in FENCE], fill=fill, stroke=WOOD, width=width)


def first(t, num):
    s = Sheet(700, 430)
    p = Plane(165, 245, 62)
    bends = []
    for k in range(100):
        (a, b), (c, d), (e, f) = FENCE[k - 1], FENCE[k], FENCE[(k + 1) % 100]
        m = ((a + e) / 2, (b + f) / 2)
        bends.append((hypot(c - m[0], d - m[1]), m, (c, d)))
    for _, m, c in sorted(bends)[-22:-4:2]:
        x, y = p((m[0] * 1.3 + c[0] * .7) / 2, (m[1] * 1.3 + c[1] * .7) / 2)
        s.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="9" ry="6" fill="{WATER}" stroke="{GREY}" stroke-width="1" stroke-dasharray="3 2"/>')
    posts(s, p)
    for c in FENCE:
        s.dot(*p(*c), WOOD, 3)
    goat(s, *p(GOAT[0], GOAT[1] - .16), .7)
    scarecrow(s, *p(SCARECROW[0], SCARECROW[1] - .26), .7)
    s.text(530, 110, t['corners'], at='start', bold=True)
    s.add(f'<ellipse cx="540" cy="140" rx="9" ry="6" fill="{WATER}" stroke="{GREY}" stroke-width="1" stroke-dasharray="3 2"/>')
    s.text(556, 145, t['puddle'], at='start', size=14)
    goat(s, 545, 210, .8)
    s.text(580, 205, t['goat'], at='start')
    scarecrow(s, 545, 268, .8)
    s.text(580, 258, t['scarecrow'], at='start')
    return s


def second(t, num):
    s = Sheet(700, 366)
    for x0, place, name in ((112, GOAT, 'goat'), (466, SCARECROW, 'scarecrow')):
        p = Plane(x0, 208, 41)
        posts(s, p, width=2)
        for d, (u, v) in FAR.items():
            reach = {'north': 3.87 - place[1], 'east': 5.03 - place[0], 'south': 2.75 + place[1], 'west': 2.38 + place[0]}[d]
            a, b = p(*place), p(place[0] + u / 9 * reach, place[1] + v / 9 * reach)
            s.arrow(*a, *b, BLUE, 2, head=9)
            cuts = crossings(FENCE, place, (place[0] + u, place[1] + v))
            for q in cuts:
                s.dot(*p(place[0] + q * u, place[1] + q * v), ORANGE, 4.5)
            dx, dy = {'north': (12, 8), 'east': (4, 20), 'south': (12, 0), 'west': (-2, -10)}[d]
            s.text(b[0] + dx, b[1] + dy, num(len(cuts)), bold=True, size=18)
        s.dot(*p(*place), INK, 5)
        s.text(x0 + 110, 24, t[name], bold=True)
    s.dot(226, 350, ORANGE, 4.5)
    s.text(238, 355, t['out'], at='start')
    return s


def third(t, num):
    s = Sheet(700, 270)
    loop = [(170 + (95 + 22 * sin(3 * a) + 12 * cos(5 * a)) * cos(a), 118 - (72 + 18 * cos(4 * a)) * sin(a)) for a in (2 * pi * k / 160 for k in range(161))]
    s.poly(loop, fill=GRASS)
    bend(s, loop, BLUE, 3, (.08, .33, .58, .83))
    eight = [(510 - 130 * cos(a), 118 - 88 * sin(2 * a) * 1.0) for a in (2 * pi * k / 160 for k in range(161))]
    s.poly(eight[40:121], fill=GRASS)
    s.poly(eight[121:] + eight[:40], fill='#f3dcc6')
    bend(s, eight, BLUE, 3, (.07, .45, .57, .95))
    s.text(170, 244, t['simple'])
    s.text(510, 244, t['eight'])
    s.text(510 - 69, 123, t['left' if LEFT_FIRST else 'right'], size=14)
    s.text(510 + 69, 123, t['right' if LEFT_FIRST else 'left'], size=14)
    return s


# The eight starts at its western end and goes to the north-east, so the western loop is walked clockwise, with its field on the right.
LEFT_FIRST = False


def fourth(t, num):
    s = Sheet(700, 410)
    p = Plane(170, 240, 60)
    posts(s, p, GRASS, 0)
    for tri in triangles(FENCE):
        s.poly([p(*c) for c in tri], stroke='#7d9a68', width=1)
    posts(s, p)
    s.text(540, 205, t['pieces'], at='start', bold=True)
    return s


def fifth(t, num):
    s = Sheet(700, 400)
    p = Plane(240, 200, 84)
    for r in (1, 2):
        s.ring(*p(0, 0), 84 * r)
        for k in range(8):
            a = pi * k / 4 + (pi / 8 if r == 2 else 0)
            vane(s, p, pole_wind, r * cos(a), r * sin(a), .75, ORANGE, 2.6)
    s.dot(*p(0, 0), WOOD, 7)
    s.text(p(0, 0)[0], p(0, 0)[1] + 26, t['pole'])
    for y, r, w in ((150, '1', '1'), (190, '2', '½')):
        s.text(480, y, f"r = {r}:  {t['strength']} {w}", at='start')
    return s


def circle_walk(s, p, r, width=3):
    pts = [p(r * cos(a), -r * sin(a)) for a in (2 * pi * k / 60 for k in range(61))]
    s.poly(pts, fill='#fff')
    bend(s, pts, ORANGE, width, (.2, .7), head=9)


def sixth(t, num):
    s = Sheet(700, 456)
    p = Plane(165, 240, 62)
    s.poly([p(*c) for c in FENCE], fill=GRASS, stroke=BLUE, width=3)
    for k in (6, 17, 27, 37, 46, 56, 66, 77, 88):
        a, b = p(*FENCE[k]), p(*FENCE[k + 1])
        n = hypot(b[0] - a[0], b[1] - a[1])
        c = ((b[0] - a[0]) / n, (b[1] - a[1]) / n)
        tip(s, ((a[0] + b[0]) / 2 + 6 * c[0], (a[1] + b[1]) / 2 + 6 * c[1]), c, BLUE, 12)
    circle_walk(s, p, .24)
    s.dot(*p(0, 0), WOOD, 4)
    s.line(60, 414, 92, 414, BLUE, 3)
    s.text(100, 419, t['walk'], at='start', size=15)
    s.line(60, 438, 92, 438, ORANGE, 3)
    s.text(100, 443, t['hole'], at='start', size=15)
    s.rect(540, 150, 26, 18, GRASS, GREY, 1)
    s.text(576, 165, t['curl'], at='start', size=15)
    return s


def seventh(t, num):
    s = Sheet(700, 330)

    def p(k, turn):
        return 70 + 4.6 * k, 250 - 110 * turn
    for v in (-.5, 0, .5, 1, 1.5):
        s.line(*p(0, v), *p(100, v), GREY if v == 0 else PALE, 1.5)
        s.text(60, p(0, v)[1] + 5, num(v) if v != int(v) else num(int(v)), at='end', size=15)
    for k in range(0, 101, 20):
        s.line(*p(k, -.5), p(k, 0)[0], p(k, -.5)[1] + 5, GREY, 1.5)
        s.text(p(k, 0)[0], p(k, -.5)[1] + 21, num(k), size=14)
    s.text(70, 26, t['turns'], at='start', size=15, bold=True)
    s.text(548, p(0, -.5)[1] + 21, t['walked'], at='start', size=14)
    for line, colour, name in ((GOAT_TURNS, BLUE, 'goat'), (SCARECROW_TURNS, ORANGE, 'scarecrow')):
        s.poly([p(k, v / 2 / pi) for k, v in enumerate(line)], stroke=colour, width=3, closed=False)
        x, y = p(100, line[-1] / 2 / pi)
        s.dot(x, y, colour, 5)
        s.text(x + 14, y + 5, f"{t[name]}: {num(round(line[-1] / 2 / pi))}", at='start', bold=True)
    return s


def eighth(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


PICTURES = (first, second, third, fourth, fifth, sixth, seventh, eighth)


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
