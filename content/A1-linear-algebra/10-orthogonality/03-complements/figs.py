"""The seven pictures of A1 10.3: the steep desk, the pencil, the fly and the four rooms."""
from math import cos, hypot, radians, sin

from kit import cat
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import DOWN, EDGE, FLY, ON, PENCIL

GREEN, RED, WOOD, PEN = '#398d76', '#a65d5d', '#b08a5b', '#e0a63a'
SLOPE = 48.19
TEXT = {
    'en': dict(
        front='from the front', side='from the side', edge='bottom edge of the sheet', ok='90°', bad='not 90°', sheet='sheet', a='a, along the edge', b='b, across it',
        pencil='pencil (1, 2, 2)', mix='a + 2b', fly='fly (3, 3, 0)', on='(2, 1, −2) on the sheet', off='(1, 2, 2) along the pencil', W='W: the sheet', perp='W⊥: the pencil line',
        neither='neither here nor there', back='back wall', wall='side wall', shared='this edge lies in both', out='complement of the back wall', floor='floor',
        x='the fly', w='its part on the sheet', z='its pencil part', sep=', ', ask='A asks three questions', forget='A does not hear it',
        row='row space', null='null space', col='column space', left='null space of Aᵀ', inp='arrows x, 3 dimensions', outp='answers b, 3 dimensions', dim='dim ',
        road=[('Two tests', 'on crossing lines'), ('Complement', 'square to all of W'), ('One splitting', 'sheet and pencil'),
              ('Dimensions', 'add up to n'), ('Four rooms', 'two square pairs')],
        titles=['A pencil on a steep desk. From the front it makes a right angle with the edge, from the side it leans, and the cat Euclid looks at it',
                'A sheet with two crossing lines and a pencil that is square to both, with a third line that is a mixture of the two',
                'A sheet, the line of the pencil through it, and a fly that is on neither. The way to the fly goes along the sheet and then along the pencil direction',
                'Two walls and a floor. The common edge of the walls is marked, and one arrow comes straight out of the back wall',
                'The matrix gives 3, 3, 6 for the fly, 3, 3, 6 for its part on the sheet and 0, 0, 0 for its pencil part',
                'Four rooms: row space and null space at a right angle on the left, column space and the null space of the transpose on the right',
                'Five steps: two tests, complement, one splitting, dimensions, four rooms']),
    'vi': dict(
        front='nhìn từ phía trước', side='nhìn từ bên hông', edge='mép dưới tờ giấy', ok='90°', bad='không phải 90°', sheet='tờ giấy', a='a, dọc mép giấy', b='b, cắt ngang',
        pencil='bút chì (1; 2; 2)', mix='a + 2b', fly='ruồi (3; 3; 0)', on='(2; 1; −2) trên giấy', off='(1; 2; 2) dọc bút chì', W='W: tờ giấy', perp='W⊥: đường của bút chì',
        neither='không ở trên cái nào', back='tường sau', wall='tường bên', shared='cạnh này nằm trong cả hai', out='phần bù của tường sau', floor='sàn',
        x='con ruồi', w='phần trên tờ giấy', z='phần bút chì', sep='; ', ask='A hỏi ba câu', forget='A không nghe thấy',
        row='không gian hàng', null='không gian nghiệm', col='không gian cột', left='không gian nghiệm của Aᵀ', inp='mũi tên x, 3 chiều', outp='câu trả lời b, 3 chiều', dim='số chiều ',
        road=[('Hai lần thử', 'trên đường cắt nhau'), ('Phần bù', 'vuông góc với cả W'), ('Một cách tách', 'giấy và bút chì'),
              ('Số chiều', 'cộng lại bằng n'), ('Bốn căn phòng', 'hai cặp vuông góc')],
        titles=['Cây bút chì trên bàn dốc. Nhìn từ trước thì vuông góc với mép giấy, nhìn từ bên hông thì nghiêng, và mèo Euclid đang ngắm cây bút',
                'Tờ giấy có hai đường cắt nhau và cây bút vuông góc với cả hai, cùng một đường thứ ba pha từ hai đường ấy',
                'Tờ giấy, đường thẳng của cây bút xuyên qua tờ giấy, và con ruồi không ở trên cái nào. Đường tới con ruồi đi trên giấy rồi đi theo hướng cây bút',
                'Hai bức tường và sàn nhà. Cạnh chung của hai bức tường được đánh dấu, và một mũi tên đi thẳng ra từ tường sau',
                'Ma trận cho 3, 3, 6 với con ruồi, 3, 3, 6 với phần trên giấy và 0, 0, 0 với phần bút chì',
                'Bốn căn phòng: bên trái là không gian hàng vuông góc với không gian nghiệm, bên phải là không gian cột và không gian nghiệm của ma trận chuyển vị',
                'Năm bước: hai lần thử, phần bù, một cách tách, số chiều, bốn căn phòng']),
}


def pencil(s, x1, y1, x2, y2, wide=9):
    """A pencil with its point at the first place."""
    n = hypot(x2 - x1, y2 - y1)
    c, e = (x2 - x1) / n, (y2 - y1) / n
    def at(a, b):
        return x1 + a * c - b * e, y1 + a * e + b * c
    s.poly([at(16, -wide / 2), at(n, -wide / 2), at(n, wide / 2), at(16, wide / 2)], fill=PEN, stroke=INK, width=1.3)
    s.poly([(x1, y1), at(16, -wide / 2), at(16, wide / 2)], fill='#f3dcb8', stroke=INK, width=1.3)
    s.poly([(x1, y1), at(6, -wide / 5), at(6, wide / 5)], fill=INK)
    s.poly([at(n - 9, -wide / 2), at(n, -wide / 2), at(n, wide / 2), at(n - 9, wide / 2)], fill=RED, stroke=INK, width=1.3)


def fly_at(s, x, y):
    s.add(f'<g transform="translate({x:.1f} {y:.1f})"><ellipse cx="-7" cy="-7" rx="8" ry="4" transform="rotate(35 -7 -7)" fill="#dfe8ee" stroke="{INK}"/>'
          f'<ellipse cx="7" cy="-7" rx="8" ry="4" transform="rotate(-35 7 -7)" fill="#dfe8ee" stroke="{INK}"/><ellipse rx="5" ry="8" fill="{INK}"/></g>')


def desk(t, num):
    s = Sheet(700, 330)
    s.text(170, 26, t['front'], size=17, bold=True)
    s.text(520, 26, t['side'], size=17, bold=True)
    s.line(345, 14, 345, 316, PALE, 1.5)
    # from the front: the sheet is seen from below, the pencil stands straight up on the edge line
    s.poly([(50, 256), (290, 256), (290, 86), (50, 86)], fill='#fffdf7', stroke=INK, width=1.8)
    s.rect(36, 258, 268, 14, WOOD, INK, 1.5, 3)
    s.line(60, 222, 280, 222, BLUE, 3)
    pencil(s, 170, 222, 170, 96)
    s.poly([(174, 206), (190, 206), (190, 222)], stroke=INK, width=1.6, closed=False)
    s.text(202, 212, t['ok'], GREEN, at='start', size=17, bold=True)
    s.text(170, 296, t['edge'], BLUE, size=15)
    # from the side
    x0, y0, c, d = 420, 296, cos(radians(SLOPE)), sin(radians(SLOPE))
    top = (x0 + 280 * c, y0 - 280 * d)
    s.poly([(x0, y0), top, (top[0], y0)], fill=WOOD, stroke=INK, width=1.5, opacity=.55)
    s.line(x0, y0, *top, '#fffdf7', 7)
    s.line(x0, y0, *top, INK, 1.5)
    s.rect(x0 - 12, y0 - 18, 13, 20, WOOD, INK, 1.5, 3)
    px, py = x0 + 120 * c, y0 - 120 * d
    pencil(s, px, py, px, py - 126)
    s.arc(px, py, 34, SLOPE, 90, RED, 2.5)
    s.text(px - 14, py - 60, t['bad'], RED, at='end', size=17, bold=True)
    s.text(top[0] - 26, top[1] + 12, t['sheet'], at='end', size=15)
    s.add(cat(388, 296, .95, look=1))
    return s


def look(v, x0, y0, k=60):
    """A place of space on the picture, seen from the front and from one side: the third number is the height above the floor."""
    r, f = (2 * v[0] - v[1]) / 5 ** .5, (v[0] + 2 * v[1]) / 5 ** .5
    turn, up = radians(-35), radians(15)
    near = r * sin(turn) + f * cos(turn)
    return x0 + k * (f * sin(turn) - r * cos(turn)), y0 - k * (v[2] * cos(up) - near * sin(up))


def steep(s, x0, y0, left, right, high, low, k=60):
    """The sheet on the steep desk, with the wooden side of the desk under it."""
    def at(a, b, drop=0):
        u, v = 5 ** .5, 45 ** .5
        return look((2 * a / u + 2 * b / v, -a / u + 4 * b / v, -5 * b / v - drop), x0, y0, k)
    s.poly([at(-right, low), at(-right, high), at(-right, high, (low - high) * 5 / 45 ** .5)], fill=WOOD, stroke=INK, width=1.5, opacity=.55)
    s.poly([at(left, high), at(-right, high), at(-right, low), at(left, low)], fill='#fffdf7', stroke=INK, width=1.8)


def small_corner(s, p, q, r, k=.16):
    """A square corner at p on the picture, towards the places q and r."""
    a = (k * (q[0] - p[0]), k * (q[1] - p[1]))
    b = (k * (r[0] - p[0]), k * (r[1] - p[1]))
    s.poly([(p[0] + a[0], p[1] + a[1]), (p[0] + a[0] + b[0], p[1] + a[1] + b[1]), (p[0] + b[0], p[1] + b[1])], stroke=INK, width=1.6, closed=False)


def times(c, v):
    return tuple(c * p for p in v)


def two_lines(t, num):
    s, x0, y0 = Sheet(700, 370), 410, 168
    steep(s, x0, y0, 5.2, 3, -1.8, 3.3)
    o = (x0, y0)
    for v, colour, name, m, place in ((EDGE, BLUE, t['a'], 1.9, (240, 170, 'middle')), (DOWN, GREEN, t['b'], 2.35, (408, 278, 'start'))):
        p, q = look(times(-m * (.5 if v is EDGE else .6), v), x0, y0), look(times(m, v), x0, y0)
        s.line(*p, *q, colour, 1.5, '6 5')
        e = look(v, x0, y0)
        s.arrow(x0, y0, *e, colour, 3)
        s.text(place[0], place[1], name, colour, at=place[2], size=16, bold=True)
    e = look(ON, x0, y0)
    s.arrow(x0, y0, *e, ORANGE, 2.5)
    s.text(e[0] - 12, e[1] + 4, t['mix'], ORANGE, at='end', size=16, bold=True)
    top = look(PENCIL, x0, y0)
    pencil(s, x0, y0, *top, 10)
    for v in (EDGE, DOWN):
        small_corner(s, o, look(v, x0, y0), top)
    s.text(top[0] - 14, top[1] + 4, t['pencil'], '#9a6a10', at='end', size=16, bold=True)
    return s


def fly(t, num):
    s, x0, y0 = Sheet(700, 392), 430, 165
    steep(s, x0, y0, 2.6, 3.1, -1.9, 3.6)
    up = look(times(1.45, PENCIL), x0, y0)
    s.line(x0, y0, *up, PEN, 2.5, '7 5')
    pencil(s, x0, y0, *look(PENCIL, x0, y0), 9)
    foot, f = look(ON, x0, y0), look(FLY, x0, y0)
    s.arrow(x0, y0, *foot, BLUE, 3)
    s.arrow(*foot, *f, '#c08a1c', 3)
    small_corner(s, foot, (x0, y0), f, .14)
    fly_at(s, f[0], f[1] - 8)
    s.text(f[0] - 20, f[1] - 14, t['fly'], at='end', size=17, bold=True)
    s.text(f[0] - 20, f[1] + 8, t['neither'], '#666', at='end', size=15)
    s.text((x0 + foot[0]) / 2 + 14, (y0 + foot[1]) / 2 + 22, t['on'], BLUE, at='start', size=16, bold=True)
    s.text((foot[0] + f[0]) / 2 - 38, (foot[1] + f[1]) / 2 + 24, t['off'], '#9a6a10', at='end', size=16, bold=True)
    s.text(up[0] - 14, up[1] + 6, t['perp'], '#9a6a10', at='end', size=16, bold=True)
    s.text(x0 + 36, y0 - 40, t['W'], at='start', size=16, bold=True)
    return s


def walls(t, num):
    s = Sheet(700, 340)
    a, b = (300, 40), (300, 230)
    s.poly([a, (610, 40), (610, 230), b], fill=BLUE, stroke=INK, width=1.5, opacity=.16)
    s.poly([a, (130, 100), (130, 310), b], fill=GREEN, stroke=INK, width=1.5, opacity=.2)
    s.poly([b, (610, 230), (440, 310), (130, 310)], fill=SAND, stroke=INK, width=1.5)
    s.line(*a, *b, RED, 6)
    s.text(314, 74, t['shared'], RED, at='start', size=16, bold=True)
    s.text(520, 210, t['back'], BLUE, size=16, bold=True)
    s.text(208, 120, t['wall'], GREEN, size=16, bold=True)
    s.arrow(450, 150, 340, 195, ORANGE, 3.5)
    s.dot(450, 150, INK, 4)
    s.text(456, 132, t['out'], ORANGE, at='middle', size=16, bold=True)
    s.text(420, 290, t['floor'], '#666', size=15)
    return s


def machine(t, num):
    s = Sheet(700, 290)
    s.rect(300, 40, 130, 210, SAND, INK, 2, 12)
    s.text(365, 150, 'A', size=40, bold=True)
    s.text(365, 276, t['ask'], size=15)
    q = t['sep']
    for y, name, v, b, colour in ((75, t['x'], (3, 3, 0), (3, 3, 6), INK), (145, t['w'], (2, 1, -2), (3, 3, 6), BLUE), (215, t['z'], (1, 2, 2), (0, 0, 0), '#9a6a10')):
        s.text(20, y - 8, name, colour, at='start', size=16, bold=True)
        s.text(20, y + 14, f'({q.join(num(c) for c in v)})', colour, at='start', size=16)
        s.arrow(190, y, 292, y, colour, 2.5)
        s.arrow(438, y, 520, y, colour, 2.5, '6 5' if b == (0, 0, 0) else '')
        s.text(532, y + 6, f'({q.join(num(c) for c in b)})', colour, at='start', size=19, bold=True)
    s.text(532, 240, t['forget'], '#9a6a10', at='start', size=14)
    s.path('M640 72C672 90 672 122 640 140', stroke=GREY, width=2)
    s.text(676, 112, '=', size=20, bold=True)
    return s


def rooms(t, num):
    s = Sheet(700, 360)
    for x0, one, two, colour, words, a, b in ((200, t['row'], t['null'], BLUE, t['inp'], 2, 1), (545, t['col'], t['left'], GREEN, t['outp'], 2, 1)):
        y0 = 205
        turn = -18
        s.add(f'<g transform="translate({x0} {y0}) rotate({turn})"><rect x="0" y="-130" width="118" height="130" fill="{colour}" opacity=".2" stroke="{colour}" stroke-width="2"/>'
              f'<rect x="-58" y="0" width="58" height="66" fill="{PEN}" opacity=".3" stroke="{PEN}" stroke-width="2"/><path d="M0 -14H-14V0" fill="none" stroke="{INK}" stroke-width="1.600"/></g>')
        s.dot(x0, y0, INK, 6)
        s.text(x0 + 14, y0 + 18, '0', at='start', size=16, bold=True)
        s.text(x0 + 32, 26, one, colour, size=16, bold=True)
        s.text(x0 + 32, y0 - 75, t['dim'] + str(a), size=16)
        s.text(x0 - 10, y0 + 96, two, '#9a6a10', size=16, bold=True)
        s.text(x0 - 19, y0 + 47, b, size=16)
        s.text(x0, 340, words, size=15)
    s.path('M325 110C370 88 410 88 452 108', stroke=INK, width=2.5)
    s.poly([(452, 108), (440, 96), (437, 109)], fill=INK)
    s.text(388, 78, 'A', size=20, bold=True)
    s.path('M200 262C290 300 440 250 532 213', stroke=GREY, width=2, extra='stroke-dasharray="6 5"')
    s.poly([(536, 211), (522, 211), (526, 222)], fill=GREY)
    return s


def way(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((desk, two_lines, fly, walls, machine, rooms, way), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
