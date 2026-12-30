"""The eight pictures of the bent letters, the thread and the tablecloth. All numbers of pieces come from sums.py."""
from math import cos, hypot, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import cuts, pieces, table

DASH = '7 5'
FOUR = [BLUE, ORANGE, '#2f7d4f', '#9b2f3f']

TEXT = {
    'en': dict(pieces='pieces: ', centre='where the arms meet', arm='inside an arm', end='at an end', before='X, the bent wire', after='Y, the letter', p='p', hp='h(p)', h='h', out='taken out', joint='P', legs='A',
               left='left part', right='right part', round='round the hole', thread='thread', cloth='tablecloth', crumb='crumb', numbers='its numbers', gap='gap', ring='ring', theta='theta',
               titles=['Seven bent wires with numbers', 'A wire with three arms, with one point taken out at three places', 'A bent wire and the letter T, each without one point, with arrows between equal pieces', 'P and A without all places that leave two pieces',
                       'A line without a point and a cloth without a point', 'A disc without a point and an interval without a number', 'A ring and a theta, each without two points', 'The steps of the tale'],
               road=[('Bent wires', 'what is left?'), ('Sugar tongs', 'one point out'), ('Partners', 'pieces to pieces'), ('P and A', 'a whole sort out'), ('Thread, cloth', '2 pieces and 1'), ('Silent tongs', 'equal proves nothing')]),
    'vi': dict(pieces='số mảnh: ', centre='chỗ ba nhánh gặp nhau', arm='giữa một nhánh', end='ở đầu mút', before='X, mẩu dây cong', after='Y, chữ cái', p='p', hp='h(p)', h='h', out='bị gắp đi', joint='P', legs='A',
               left='phần bên trái', right='phần bên phải', round='đi vòng qua lỗ', thread='sợi chỉ', cloth='khăn trải bàn', crumb='mẩu vụn', numbers='các con số', gap='chỗ hở', ring='cái vòng', theta='chữ theta',
               titles=['Bảy mẩu dây cong có đánh số', 'Một mẩu dây ba nhánh, bị gắp mất một điểm ở ba chỗ khác nhau', 'Mẩu dây cong và chữ T, mỗi bên thiếu một điểm, có mũi tên nối các mảnh tương ứng', 'Chữ P và chữ A sau khi bỏ mọi chỗ để lại hai mảnh',
                       'Đường thẳng thiếu một điểm và tấm khăn thiếu một điểm', 'Hình tròn thiếu một điểm và khoảng số thiếu một con số', 'Cái vòng và chữ theta, mỗi bên thiếu hai điểm', 'Các bước của câu chuyện'],
               road=[('Dây cong', 'còn lại gì?'), ('Kẹp gắp đường', 'bớt một điểm'), ('Ghép đôi', 'mảnh sang mảnh'), ('Chữ P, chữ A', 'bớt cả một loại'), ('Chỉ và khăn', '2 mảnh và 1 mảnh'), ('Kẹp im lặng', 'bằng nhau chưa đủ')]),
}


def smooth(points, n=16):
    """A smooth curve through the points, each piece a cubic."""
    p = [points[0], *points, points[-1]]
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:], strict=False):
        for i in range(n):
            u = i / n
            out.append(tuple(b[k] + u * ((c[k] - a[k]) + u * ((2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) + u * (3 * b[k] - a[k] - 3 * c[k] + d[k]))) / 2 for k in (0, 1)))
    return [*out, points[-1]]


def closed(points, n=16):
    """The same for a loop."""
    m = len(points)
    long = smooth([*points, *points, *points[:1]], n)
    return long[m * n // 2:m * n // 2 + m * n + 1] if m % 2 == 0 else long[(m // 2) * n:(m // 2) * n + m * n + 1]


def wire(s, points, colour=INK, width=5):
    s.add(f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in points)}" fill="none" stroke="{colour}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>')


def hole(s, x, y, r=7):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2.2"/>')


def without(points, x, y, r=7):
    """The two parts of a wire on both sides of a hole."""
    far = [hypot(a - x, b - y) > r for a, b in points]
    if all(far):
        return [points]
    first = far.index(False)
    last = len(far) - 1 - far[::-1].index(False)
    return [part for part in (points[:first], points[last + 1:]) if len(part) > 1]


ARMS = [[(0, 0), (-24, -22), (-62, -18), (-70, 18)], [(0, 0), (30, -14), (44, -46), (78, -44)], [(0, 0), (-4, 34), (22, 52), (10, 86)]]


def bent(cx, cy, k=1.0):
    return [smooth([(cx + k * x, cy + k * y) for x, y in arm]) for arm in ARMS]


def box(t, num):
    s = Sheet(700, 330)
    s.rect(10, 10, 680, 310, SAND, INK, 2, 10)
    names = [(100, 156), (240, 156), (430, 156), (595, 156), (150, 306), (350, 306), (545, 306)]
    # 1 is an O, 2 is the T, 3 is the A, 4 is the I, 5 is the P, 6 is the L, 7 is an O
    wire(s, closed([(60, 60), (100, 40), (146, 64), (118, 88), (140, 116), (96, 122), (76, 96), (44, 92)]))
    for arm in bent(262, 74, .72):
        wire(s, arm)
    wire(s, closed([(392, 72), (418, 44), (456, 50), (470, 78), (440, 98), (410, 94)]))
    wire(s, smooth([(392, 72), (368, 84), (374, 112), (352, 122)]))
    wire(s, smooth([(470, 78), (490, 96), (478, 116), (500, 128)]))
    wire(s, smooth([(548, 52), (586, 40), (604, 70), (574, 92), (596, 120), (642, 104), (646, 64)]))
    wire(s, closed([(96, 204), (130, 184), (166, 200), (160, 232), (118, 238)]))
    wire(s, smooth([(160, 232), (190, 244), (182, 268), (208, 280)]))
    wire(s, smooth([(296, 196), (330, 184), (348, 214), (318, 240), (340, 270), (386, 256), (404, 222), (386, 200)]))
    wire(s, closed([(498, 210), (548, 186), (600, 202), (582, 234), (604, 262), (546, 272), (512, 250)]))
    for n, (x, y) in enumerate(names, 1):
        s.text(x, y, str(n), bold=True, size=16)
    return s


def tongs(t, num):
    s = Sheet(700, 270)
    places = table('T')
    for k, (cx, want, name) in enumerate(((120, 3, t['centre']), (350, 2, t['arm']), (580, 1, t['end']))):
        assert want in places
        arms = bent(cx, 92)
        spot = [arms[0][0], arms[2][20], arms[1][-1]][k]
        if k == 0:
            for arm, colour in zip(arms, FOUR, strict=False):
                wire(s, without(arm, *spot)[0], colour)
        elif k == 1:
            wire(s, arms[0], BLUE)
            wire(s, arms[1], BLUE)
            near, far = without(arms[2], *spot)
            wire(s, near, BLUE)
            wire(s, far, ORANGE)
        else:
            for arm in arms:
                wire(s, without(arm, *spot)[0], BLUE)
        hole(s, *spot)
        s.text(cx, 222, name, size=16)
        s.text(cx, 248, t['pieces'] + num(want), bold=True)
    return s


def partners(t, num):
    s = Sheet(700, 300)
    arms = bent(170, 110, 1.25)
    for arm, colour in zip(arms, FOUR, strict=False):
        wire(s, without(arm, 170, 110)[0], colour)
    hole(s, 170, 110)
    x, y = 540, 60
    for (a, b), colour in zip((((x - 8, y), (x - 80, y)), ((x + 8, y), (x + 80, y)), ((x, y + 8), (x, 215))), FOUR, strict=False):
        wire(s, [a, b], colour)
    hole(s, x, y)
    s.text(170, 92, t['p'], bold=True, at='middle')
    s.text(x, y - 18, t['hp'], bold=True)
    s.arrow(300, 150, 440, 150, INK, 2.4, head=10)
    s.text(370, 138, t['h'], bold=True, size=18)
    s.text(170, 270, t['before'], bold=True)
    s.text(540, 270, t['after'], bold=True)
    return s


def sorts(t, num):
    s = Sheet(700, 320)
    two, four = pieces('P', *cuts('P')), pieces('A', *cuts('A'))
    # P: loop with a tail
    loop = [(200 + 52 * sin(a), 92 - 52 * cos(a)) for a in (pi + 2 * pi * i / 80 for i in range(81))]
    open_loop = [q for q in loop if hypot(q[0] - 200, q[1] - 144) > 8]
    wire(s, open_loop, BLUE)
    s.line(200, 144, 200, 238, GREY, 2, '3 6')
    hole(s, 200, 144)
    s.dot(200, 244, ORANGE, 7)
    # A: loop with two legs
    west, east, peak = (455, 150), (565, 150), (510, 40)
    s.line(west[0], west[1], 408, 238, GREY, 2, '3 6')
    s.line(east[0], east[1], 612, 238, GREY, 2, '3 6')
    wire(s, [(459, 142), peak, (561, 142)], BLUE)
    wire(s, [(464, 150), (556, 150)], FOUR[2])
    hole(s, *west)
    hole(s, *east)
    s.dot(405, 244, ORANGE, 7)
    s.dot(615, 244, FOUR[3], 7)
    s.text(200, 300, f'{t["joint"]}, {t["pieces"]}{num(two)}', bold=True)
    s.text(510, 300, f'{t["legs"]}, {t["pieces"]}{num(four)}', bold=True)
    s.text(300, 190, t['out'], size=15)
    s.line(262, 186, 208, 182, INK, 1.2)
    s.line(338, 186, 424, 196, INK, 1.2)
    return s


def cloth(t, num):
    s = Sheet(700, 330)
    s.arrow(342, 60, 30, 60, BLUE, 4, head=11)
    s.arrow(358, 60, 670, 60, ORANGE, 4, head=11)
    hole(s, 350, 60)
    s.text(190, 40, t['left'])
    s.text(510, 40, t['right'])
    s.text(350, 100, t['thread'] + ', ' + t['pieces'] + num(2), bold=True)
    s.path('M90 130H610V290H90Z', BLUE, 'none', 0, .18)
    for x in range(130, 610, 40):
        s.line(x, 130, x, 290, PALE, 1.2)
    for y in range(150, 290, 40):
        s.line(90, y, 610, y, PALE, 1.2)
    s.path('M90 130H610V290H90Z', stroke=INK, width=1.8, extra=f'stroke-dasharray="{DASH}"')
    hole(s, 350, 215)
    s.dot(200, 215, INK, 5)
    s.dot(500, 215, INK, 5)
    s.poly(smooth([(204, 212), (270, 184), (350, 170), (430, 184), (484, 207)]), stroke=ORANGE, width=3, closed=False)
    s.arrow(480, 205, 494, 212, ORANGE, 3, head=10)
    s.text(350, 158, t['round'], size=15)
    s.text(350, 316, t['cloth'] + ', ' + t['pieces'] + num(1), bold=True)
    return s


def crumb(t, num):
    s = Sheet(700, 280)
    s.add(f'<circle cx="160" cy="120" r="92" fill="{BLUE}" fill-opacity=".2" stroke="{INK}" stroke-width="2" stroke-dasharray="{DASH}"/>')
    hole(s, 185, 105)
    s.text(160, 240, t['crumb'], bold=True)
    s.text(160, 264, t['pieces'] + num(1))
    s.line(400, 120, 660, 120, PALE, 2)
    s.line(410, 120, 540, 120, BLUE, 6)
    s.line(556, 120, 650, 120, ORANGE, 6)
    for x in (410, 650):
        s.add(f'<circle cx="{x}" cy="120" r="6" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    hole(s, 548, 120)
    s.text(548, 92, t['gap'])
    s.arrow(200, 105, 380, 112, INK, 2, '5 4', 10)
    s.text(530, 240, t['numbers'], bold=True)
    s.text(530, 264, t['pieces'] + num(2))
    return s


def rings(t, num):
    s = Sheet(700, 290)
    r = 90

    def arc(cx, a, b, colour):
        wire(s, [(cx + r * cos(u), 120 - r * sin(u)) for u in (a + (b - a) * i / 60 for i in range(61))], colour)

    e = .09
    a, b = pi * .3, pi * 1.4
    arc(180, a + e, b - e, BLUE)
    arc(180, b + e, a + 2 * pi - e, ORANGE)
    arc(520, a + e, b - e, BLUE)
    arc(520, b + e, a + 2 * pi - e, BLUE)
    wire(s, [(430, 120), (610, 120)], BLUE)
    for cx in (180, 520):
        for u in (a, b):
            hole(s, cx + r * cos(u), 120 - r * sin(u))
    assert pieces('theta', 'north', 'south') == 1
    s.text(180, 248, t['ring'], bold=True)
    s.text(180, 272, t['pieces'] + num(2))
    s.text(520, 248, t['theta'], bold=True)
    s.text(520, 272, t['pieces'] + num(1))
    return s


def steps(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((box, tongs, partners, sorts, cloth, crumb, rings, steps), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
