"""The eight pictures of N2 2.6: the ring of grass, the two ways with their heights, the goat on the ridge, the brook, the hats and the swinging curve, from sums.py."""
from math import cos, hypot, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, Plane, Sheet, both
from sums import slope, south, way

GRASS, WOOD, THORN, WATER = '#dcebd0', '#8a6237', '#c9b3d6', '#cfe0f3'
TEXT = {
    'en': dict(thistles='thistles', closed='straight ahead', height='height', time='time t', zero='height 0', ridge='the ridge', plane='the meadow', water='water', brook='x = 0', hats='a 1 gets a hat', bare='a 0 gets none', post='the post', kinds=['convex', 'path-connected', 'two pieces'], free=['straight way free', 'only ways round', 'no way at all'],
               road=[('A path', 'no jumps, all on grass'), ('Straight way free?', 'then the set is convex'), ('Some way free?', 'path-connected'), ('On the way', 'every value between'), ('A skipped value', 'proves: no way'), ('Hats', '0 and 1 show two pieces')],
               titles=['A ring of grass round a disc of thistles, a closed straight way and a half circle with five times', 'Map with a way round the north and a way round the south, and the heights of both over the time', 'A goat divides the sheep on a ridge, and on a meadow a sheep walks round the goat',
                       'The meadow with a strip of water from north to south, and a path that has to cross it', 'Numbers 1 on the grass in the west and 0 in the east, sheep with hats on the 1 and sheep without hats on the 0, with the brook between them', 'A curve that swings up and down faster and faster towards a post', 'Three meadows with two places each: one straight way is free, one is not but a way round is, and one has no way', 'Six steps from the path to the hats']),
    'vi': dict(thistles='cây kế', closed='lối thẳng', height='độ cao', time='lúc t', zero='độ cao 0', ridge='sống núi', plane='đồng cỏ', water='nước', brook='x = 0', hats='chỗ ghi 1: có mũ', bare='chỗ ghi 0: không mũ', post='cây cọc', kinds=['lồi', 'liên thông đường', 'hai mảnh'], free=['lối thẳng đi được', 'chỉ có lối vòng', 'không có lối nào'],
               road=[('Đường đi', 'liền mạch, luôn ở trên cỏ'), ('Lối thẳng đi được?', 'thì tập hợp lồi'), ('Có lối nào không?', 'liên thông đường'), ('Dọc đường', 'đủ mọi giá trị ở giữa'), ('Giá trị bị bỏ sót', 'biết là không có lối'), ('Những chiếc mũ', '0 và 1 cho thấy hai mảnh')],
               titles=['Vành cỏ quanh một hình tròn đầy cây kế, lối thẳng vướng cây kế và nửa đường tròn với năm thời điểm', 'Bản đồ với lối vòng phía bắc và lối vòng phía nam, cùng độ cao của chúng theo thời gian', 'Con dê chia đôi đàn cừu trên sống núi, còn trên đồng cỏ con cừu đi vòng qua con dê',
                       'Đồng cỏ có một dải nước từ bắc xuống nam, và một đường đi buộc phải cắt ngang dải nước', 'Số 1 ghi trên cỏ phía tây, số 0 phía đông, cừu ở chỗ số 1 đội mũ, cừu ở chỗ số 0 để đầu trần, giữa là con suối', 'Một đường cong lên xuống càng lúc càng nhanh khi lại gần cây cọc', 'Ba đồng cỏ, mỗi đồng cỏ có hai chỗ: lối thẳng đi được, chỉ lối vòng đi được, và không có lối nào', 'Sáu bước từ đường đi đến những chiếc mũ']),
}


def sheep(s, x, y, k=1.0, dark='#4b423b'):
    """A small sheep that looks to the right; (x, y) is her middle."""
    legs = ''.join(f'<path d="M{a} 5V13" stroke="{dark}" stroke-width="2.6" stroke-linecap="round"/>' for a in (-6, -2, 4, 8))
    wool = ''.join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="#fffdf6" stroke="#8f8672" stroke-width="1.1"/>' for a, b, r in ((-8, 0, 6), (-3, -5, 6), (4, -5, 6), (8, 1, 6), (0, 3, 7)))
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({k})">{legs}{wool}<ellipse cx="1" cy="-1" rx="9" ry="5" fill="#fffdf6"/><ellipse cx="15" cy="-5" rx="5" ry="6.5" fill="{dark}"/><circle cx="16.5" cy="-7" r="1.1" fill="#fff"/></g>')


def goat(s, x, y, k=1.0, look=1):
    """The goat lies or stands; (x, y) is between her feet."""
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({k * look} {k})"><path d="M-7 -2V7M-3 -2V7M4 -2V7M8 -2V7" stroke="#5a5147" stroke-width="2.6" stroke-linecap="round"/>'
          '<path d="M-10 0C-12 -12 -4 -17 4 -16L9 -25C12 -28 18 -25 20 -20L13 -16C12 -8 11 -3 9 0Z" fill="#cfc4ae" stroke="#5a5147" stroke-width="1.3"/>'
          '<path d="M10 -26C8 -32 4 -34 1 -33M13 -27C12 -33 9 -36 6 -37" fill="none" stroke="#5a5147" stroke-width="1.8" stroke-linecap="round"/>'
          '<path d="M17 -18l-1 6" stroke="#5a5147" stroke-width="1.6"/><circle cx="14" cy="-22" r="1.2" fill="#3b3a36"/><path d="M7 -11l6 1-1 6h-6z" fill="#d6a531" stroke="#5a5147" stroke-width=".8"/></g>')


def hat(s, x, y, k=1.0):
    """A hat for the sheep whose middle is at (x, y)."""
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><path d="M10 -12Q10 -20 15 -20Q20 -20 20 -12Z" fill="{ORANGE}"/><path d="M5 -11H25" stroke="{ORANGE}" stroke-width="3" stroke-linecap="round"/></g>')


def thistle(s, cx, cy, r, step=13):
    """A disc of thistles."""
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="{THORN}"/>')
    n = int(r // step) + 1
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            x, y = step * (i + .5 * (j % 2)), step * j
            if hypot(x, y) < r - 5:
                s.path(f'M{cx + x - 3:.1f} {cy + y - 3:.1f}l6 6M{cx + x + 3:.1f} {cy + y - 3:.1f}l-6 6M{cx + x:.1f} {cy + y - 4:.1f}v8', stroke='#7a4f93', width=1.1)


def grass(s, cx, cy, r, edge=3.0):
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{GRASS}"/>')
    s.ring(cx, cy, r, colour=WOOD, width=edge, dash='')


def ring(t, num):
    s, u = Sheet(700, 370), 1.65
    cx, cy = 350, 185
    grass(s, cx, cy, 100 * u)
    thistle(s, cx, cy, 20 * u)
    s.line(cx - 50 * u, cy, cx - 22 * u, cy, GREY, 2.5, '6 5')
    s.line(cx + 22 * u, cy, cx + 50 * u, cy, GREY, 2.5, '6 5')
    pts = [(cx + way(k / 60)[0] * u, cy - way(k / 60)[1] * u) for k in range(61)]
    s.curve(pts, ORANGE, 3.5)
    for k, name, at in ((0, 't = 0', 'end'), (15, '1/4', 'end'), (30, '1/2', 'middle'), (45, '3/4', 'start'), (60, 't = 1', 'start')):
        x, y = pts[k]
        s.dot(x, y, ORANGE, 6)
        a = pi * (1 - k / 60)
        s.text(x + (20 if 0 < k < 60 else 8) * cos(a), y - (18 * sin(a) - 5 if 0 < k < 60 else 24), name, bold=True, size=15, at=at)
    sheep(s, pts[0][0] - 24, cy + 4)
    s.add(f'<g transform="translate({2 * pts[60][0] + 48:.1f} 0) scale(-1 1)">')
    sheep(s, pts[60][0] + 24, cy + 4)
    s.add('</g>')
    s.text(pts[0][0] - 16, cy + 36, '\u221250', size=14)
    s.text(pts[60][0] + 16, cy + 36, '50', size=14)
    s.text(cx, cy + 20 * u + 22, t['thistles'], '#7a4f93', bold=True)
    s.line(cx - 36 * u, cy + 5, cx - 46 * u, cy + 72, GREY, 1.2)
    s.text(cx - 46 * u, cy + 90, t['closed'], size=15)
    return s


def two_ways(t, num):
    s, u = Sheet(700, 320), 1.3
    cx, cy = 155, 155
    grass(s, cx, cy, 100 * u)
    thistle(s, cx, cy, 20 * u)
    s.line(cx - 80 * u, cy - 60 * u, cx + 80 * u, cy + 60 * u, INK, 2, '7 5')
    for f, colour, d in ((way, ORANGE, -1), (south, BLUE, 1)):
        s.curve([(cx + f(k / 60)[0] * u, cy - f(k / 60)[1] * u) for k in range(61)], colour, 3.5)
        s.dot(cx + d * 40 * u, cy + d * 30 * u, INK, 5.5)
    for x in (-50, 50):
        s.dot(cx + x * u, cy, INK, 5)
    s.text(cx + 66 * u, cy + 28 * u, num(0), bold=True)
    s.text(155, 312, t['zero'], size=15)
    s.line(66, 307, 100, 307, INK, 2, '7 5')
    p = Plane(370, 155, 290, 24)
    for h in range(-5, 6):
        s.line(*p(0, h), *p(1, h), '#e6e6e6', 1)
        if h in (-5, -3, 0, 3, 5):
            s.text(360, p(0, h)[1] + 5, num(h), at='end', size=14)
    s.line(*p(0, 0), *p(1, 0), INK, 2, '7 5')
    s.line(*p(0, -5), *p(0, 5), GREY, 1.3)
    for f, colour in ((way, ORANGE), (south, BLUE)):
        s.curve([p(k / 100, slope(*f(k / 100))) for k in range(101)], colour, 3.5)
        root = min(range(1001), key=lambda k, f=f: abs(slope(*f(k / 1000)))) / 1000
        s.dot(*p(root, 0), INK, 5.5)
    for x, y in ((0, -3), (1, 3)):
        s.dot(*p(x, y), INK, 5)
    for k, name in ((0, '0'), (.25, '1/4'), (.5, '1/2'), (.75, '3/4'), (1, '1')):
        s.text(p(k, 0)[0], 296, name, size=14)
    s.text(p(.5, 0)[0], 316, t['time'], size=14)
    s.text(372, 20, t['height'], at='middle', size=15)
    return s


def ridge(t, num):
    s = Sheet(700, 250)
    s.poly([(20, 190), (20, 142), (320, 142), (320, 190)], '#e9dfcb')
    s.line(20, 140, 320, 140, WOOD, 5)
    for x in (52, 102, 238, 288):
        sheep(s, x - 4, 124, .95)
    goat(s, 168, 130, 1.15)
    s.arrow(112, 168, 150, 168, GREY, 2)
    s.line(155, 158, 155, 178, ORANGE, 4)
    s.line(185, 158, 185, 178, ORANGE, 4)
    s.arrow(228, 168, 190, 168, GREY, 2)
    s.text(170, 232, t['ridge'], bold=True)
    s.rect(370, 20, 310, 180, GRASS, r=10)
    for x, y in ((410, 60), (640, 55), (600, 172), (440, 170)):
        sheep(s, x, y, .85)
    goat(s, 525, 118, 1.15)
    sheep(s, 396, 112, .95)
    s.path('M422 110C460 110 470 160 528 160C590 160 590 110 650 110', stroke=ORANGE, width=3)
    s.arrow(645, 110, 664, 110, ORANGE, 3)
    s.text(525, 232, t['plane'], bold=True)
    return s


def rain(t, num):
    s, u = Sheet(700, 350), 1.55
    cx, cy = 350, 172
    s.add(f'<clipPath id="in"><circle cx="{cx}" cy="{cy}" r="{100 * u}"/></clipPath>')
    grass(s, cx, cy, 100 * u)
    thistle(s, cx, cy, 20 * u)
    s.add('<g clip-path="url(#in)">')
    s.rect(cx - 10 * u, 0, 20 * u, 350, WATER, r=0)
    s.add('</g>')
    s.ring(cx, cy, 100 * u, colour=WOOD, width=3, dash='')
    s.line(cx, 10, cx, cy + 100 * u + 8, BLUE, 2, '6 5')
    s.path(f'M{cx - 50 * u} {cy}C{cx - 50 * u} {cy - 95} {cx - 40} {cy - 105} {cx} {cy - 105}', stroke=ORANGE, width=3.5)
    s.path(f'M{cx} {cy - 105}C{cx + 40} {cy - 105} {cx + 50 * u} {cy - 95} {cx + 50 * u} {cy}', stroke=ORANGE, width=3.5, extra='stroke-dasharray="7 6"')
    s.dot(cx, cy - 105, BLUE, 6.5)
    for side in (-1, 1):
        s.dot(cx + side * 50 * u, cy, INK, 5)
        sheep(s, cx + side * 50 * u - 4, cy + 20)
        s.text(cx + side * 64 * u, cy - 4, num(50 * side), bold=True, size=15)
    s.text(cx, 346, t['brook'], BLUE, bold=True, size=15)
    s.line(cx + 6, 64 + 190, cx + 175, 290, GREY, 1.2)
    s.text(cx + 180, 300, t['water'], BLUE, at='start', bold=True)
    return s


def hats(t, num):
    s = Sheet(700, 290)
    s.rect(20, 20, 660, 215, GRASS, r=10)
    s.rect(305, 20, 90, 215, WATER, r=0)
    s.line(305, 20, 305, 235, BLUE, 2)
    s.line(395, 20, 395, 235, BLUE, 2)
    flock = {0: ((74, 112), (235, 69)), 1: ((468, 69), (629, 155))}
    for x0, n, colour in ((54, '1', ORANGE), (448, '0', GREY)):
        for i in range(5):
            for j in range(4):
                x, y = x0 + 52 * i, 50 + 50 * j
                if not any(hypot(x - a, y - b) < 36 for side in flock.values() for a, b in side):
                    s.text(x, y + 6, n, colour, bold=True)
    for x, y in ((158, 125), (500, 175)):
        s.ring(x, y, 44, colour=INK, width=1.8, dash='5 4')
    for side, places in flock.items():
        for x, y in places:
            sheep(s, x - 3, y, .9)
            if side == 0:
                hat(s, x - 3, y, .9)
    s.text(162, 268, t['hats'], ORANGE, bold=True)
    s.text(538, 268, t['bare'], bold=True)
    s.text(350, 133, t['water'], BLUE, bold=True)
    return s


def swinging(t, num):
    s = Sheet(700, 270)
    p = Plane(75, 130, 1500, 95)
    for h in (-1, 0, 1):
        s.line(75, p(0, h)[1], 675, p(0, h)[1], '#e0e0e0' if h else GREY, 1.3)
        s.text(50, p(0, h)[1] + 5, num(h), at='end', size=14)
    # equal steps of 1/x give smooth swings; the last ones melt into one band
    ends = [1 / (2.5 + .05 * k) for k in range(7000)]
    s.curve([p(x, sin(1 / x)) for x in ends if .0035 < x], BLUE, 1.6)
    s.dot(75, 130, ORANGE, 7)
    s.line(68, 138, 40, 176, GREY, 1.2)
    s.text(12, 194, t['post'], ORANGE, at='start', bold=True, size=15)
    for x in (.1, .2, .3, .4):
        s.line(p(x, 0)[0], 130, p(x, 0)[0], 135, GREY, 1.3)
        s.text(p(x, 0)[0], 256, num(x, 1), size=14)
    s.text(688, 135, 'x', italic=True, size=15)
    return s


def kinds(t, num):
    s = Sheet(700, 290)
    for j, name in enumerate(t['kinds']):
        cx, cy, r = 120 + 230 * j, 115, 92
        grass(s, cx, cy, r)
        a, b = (cx - 56, cy + 22), (cx + 50, cy - 30)
        if j == 0:
            s.line(*a, *b, ORANGE, 3.5)
        if j == 1:
            thistle(s, cx, cy, 24, 11)
            s.line(*a, *b, GREY, 2.2, '6 5')
            s.path(f'M{a[0]} {a[1]}C{cx - 50} {cy - 62} {cx + 10} {cy - 72} {b[0]} {b[1]}', stroke=ORANGE, width=3.5)
        if j == 2:
            s.poly([(cx - 13, cy - 91), (cx + 13, cy - 91), (cx + 13, cy + 91), (cx - 13, cy + 91)], WATER)
            s.ring(cx, cy, r, colour=WOOD, width=3, dash='')
            s.line(*a, *b, GREY, 2.2, '6 5')
        s.dot(*a, INK, 5.5)
        s.dot(*b, INK, 5.5)
        s.text(cx, 242, name, bold=True)
        s.text(cx, 266, t['free'][j], size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    pictures = (ring, two_ways, ridge, rain, hats, swinging, kinds, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
