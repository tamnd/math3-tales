"""The eight pictures of A1 10.4: the old road, the tower, the nettles, and a sparrow over a cloth."""
from math import cos, hypot, radians, sin, sqrt

from kit import cat, person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CAT, NEAR, ONE, ROAD, SHADOW, SPARROW, TOWER, TWO, mix, stone

GREEN, RED, WOOD, ROADS = '#398d76', '#a65d5d', '#b08a5b', '#d9cdb8'
TEXT = {
    'en': dict(
        stone='stone', road='the old road', tower='tower', pebble='pebble', nettles='nettles', north='north', ways=('2.83', '1', '2'),
        hours=('morning', 'square', 'noon', 'afternoon'), a='a = (2, 1)', b='b = (4, 3)', p='p = 2.2 a', e='e is square to the road', cat='cat', one='one shadow for both', stop='stop',
        beam1='beam a₁', beam2='beam a₂', cloth='cloth', sparrow='sparrow (2, 2, 3)', near='cat (1, 3, 2)', err='error, 1.73', far='2.55', right='right: 1a₁ + 2a₂'.split(': '), wrong='too far: 2a₁ + 2.5a₂', s1='shadow 2a₁', s2='shadow 2.5a₂', short='square 0.8', side='square 3.2', way='square 4 = 0.8 + 3.2', under='under the sparrow',
        road_=[('The condition', 'error square to W'), ('On a line', 'one division'), ('Nearest', 'by Pythagoras'), ('The matrix P', 'twice is like once'), ('Two beams', 'two equations'), ('Next question', 'straight beams?')],
        titles=['A straight road with stones 1, 2 and 3, a tower in a field of nettles, and three ways from the stones to the tower, 2.83, 1 and 2 long',
                'The shadow of the tower crosses the road at stone 3 in the morning, at stone 2 at noon and at stone 1 in the afternoon. In between it lies once at a right angle to the road',
                'The arrow b to the tower is a part p along the road, 2.2 times a, and a part e at a right angle to the road',
                'A right triangle with the corners tower, pebble and stone 3. The squares of the sides are 0.8, 3.2 and 4',
                'The tower and the cat stand on one line that is square to the road, and both have the pebble as their shadow',
                'Two beams from one corner carry a cloth. A sparrow is above it, a cat sits on the cloth, and the line between them is square to both beams',
                'The cloth, looked at squarely, with the sparrow above the nearest place. The sum of the shadows on the two beams lies farther out than the true nearest place',
                'Six steps: the condition, on a line, nearest, the matrix P, two beams, the next question']),
    'vi': dict(
        stone='mốc', road='con đường cũ', tower='tháp', pebble='viên sỏi', nettles='tầm ma', north='bắc', ways=('2,83', '1', '2'),
        hours=('buổi sáng', 'vuông góc', 'giữa trưa', 'buổi chiều'), a='a = (2; 1)', b='b = (4; 3)', p='p = 2,2 a', e='e vuông góc với đường', cat='mèo', one='hai bên chung một bóng', stop='chỗ dừng',
        beam1='thanh xà a₁', beam2='thanh xà a₂', cloth='tấm bạt', sparrow='chim sẻ (2; 2; 3)', near='mèo (1; 3; 2)', err='sai số, 1,73', far='2,55', right='đúng: 1a₁ + 2a₂'.split(': '), wrong='quá xa: 2a₁ + 2,5a₂', s1='hình chiếu 2a₁', s2='hình chiếu 2,5a₂', short='bình phương 0,8', side='bình phương 3,2', way='bình phương 4 = 0,8 + 3,2', under='ngay dưới chim sẻ',
        road_=[('Điều kiện', 'sai số vuông góc với W'), ('Trên đường thẳng', 'một phép chia'), ('Gần nhất', 'nhờ Pythagoras'), ('Ma trận P', 'hai lần như một lần'), ('Hai thanh xà', 'hai phương trình'), ('Câu hỏi tiếp', 'chỉnh thẳng thanh xà?')],
        titles=['Con đường thẳng có mốc 1, 2 và 3, ngọn tháp giữa cánh đồng tầm ma, và ba lối đi từ các mốc tới tháp dài 2,83, 1 và 2',
                'Bóng tháp cắt đường ở mốc 3 vào buổi sáng, ở mốc 2 giữa trưa và ở mốc 1 buổi chiều. Có một lúc bóng nằm vuông góc với con đường',
                'Mũi tên b tới ngọn tháp gồm phần p dọc theo đường, bằng 2,2 lần a, và phần e vuông góc với đường',
                'Tam giác vuông có ba đỉnh là ngọn tháp, viên sỏi và mốc 3. Bình phương các cạnh là 0,8, 3,2 và 4',
                'Ngọn tháp và con mèo ở trên cùng một đường vuông góc với con đường, và cùng có hình chiếu là viên sỏi',
                'Hai thanh xà từ một góc đỡ tấm bạt. Chim sẻ ở phía trên, mèo ngồi trên bạt, và đoạn nối chúng vuông góc với cả hai thanh xà',
                'Tấm bạt nhìn vuông góc, chim sẻ ở ngay trên điểm gần nhất. Tổng hai hình chiếu trên hai thanh xà nằm xa hơn điểm gần nhất thật sự',
                'Sáu bước: điều kiện, trên đường thẳng, gần nhất, ma trận P, hai thanh xà, câu hỏi tiếp theo']),
}


def field(s, x0, y0, u, t, end=6.9, leaves=((1, 3.3), (1.7, 2.6), (2.4, 3.7), (2.3, 1.9), (3, 3.2), (5.2, 3.6), (5.6, 3.3), (3.4, 2.4), (.5, 1.6), (6.2, 3.8))):
    """The road from (0, 0), with its stones; gives back the place of a point of the map."""
    def at(p):
        return x0 + u * p[0], y0 - u * p[1]
    s.line(*at((-.4, -.2)), *at((end, end / 2)), ROADS, 16)
    for p in leaves:
        x, y = at(p)
        s.path(f'M{x:.0f} {y:.0f}q-9 -4 -10 -14q9 2 10 14q0 -14 9 -17q1 11 -9 17', fill='#8bb39a', stroke='none', opacity=.75)
    return at


def stones(s, at, t, which=(1, 2, 3), dx=6, dy=30):
    for c in which:
        x, y = at(stone(c))
        s.rect(x - 7, y - 7, 14, 14, SAND, INK, 1.6, 3)
        s.text(x + dx, y + dy, f"{t['stone']} {c}", size=15)


def tower(s, x, y, k=1.0):
    """The clock tower with its foot at the place."""
    s.rect(x - 14 * k, y - 62 * k, 28 * k, 62 * k, '#e6dccb', INK, 1.6)
    s.poly([(x - 18 * k, y - 62 * k), (x, y - 90 * k), (x + 18 * k, y - 62 * k)], fill=RED, stroke=INK, width=1.6)
    s.add(f'<circle cx="{x:.1f}" cy="{y - 44 * k:.1f}" r="{9 * k:.1f}" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
    s.path(f'M{x:.1f} {y - 44 * k:.1f}v{-6 * k:.1f}M{x:.1f} {y - 44 * k:.1f}h{4 * k:.1f}', stroke=INK, width=1.5)


def corner(s, p, q, r, m=13):
    """The mark of a right angle at p, towards q and r."""
    a, b = hypot(q[0] - p[0], q[1] - p[1]), hypot(r[0] - p[0], r[1] - p[1])
    u, v = (m * (q[0] - p[0]) / a, m * (q[1] - p[1]) / a), (m * (r[0] - p[0]) / b, m * (r[1] - p[1]) / b)
    s.poly([(p[0] + u[0], p[1] + u[1]), (p[0] + u[0] + v[0], p[1] + u[1] + v[1]), (p[0] + v[0], p[1] + v[1])], stroke=INK, width=1.6, closed=False)


def nettles(t, num):
    s = Sheet(700, 400)
    at = field(s, 60, 360, 88, t)
    foot = at(TOWER)
    for c, colour, way, d in ((1, RED, t['ways'][0], (-24, -6)), (2, BLUE, t['ways'][1], (-14, 8)), (3, ORANGE, t['ways'][2], (0, -10))):
        x, y = at(stone(c))
        s.line(x, y, *foot, colour, 3, '8 6')
        s.text((x + foot[0]) / 2 + d[0], (y + foot[1]) / 2 + d[1], way, colour, size=18, bold=True)
    stones(s, at, t)
    tower(s, *foot)
    s.text(foot[0] - 28, foot[1] - 60, t['tower'], at='end', size=16, bold=True)
    s.text(60, 40, t['nettles'], GREEN, at='start', size=16, bold=True)
    s.text(*at((1.3, -.02)), t['road'], '#7a6a4c', size=15)
    s.add(person('oliver', 590, 392, .95, look=-1))
    return s


def hours(t, num):
    s = Sheet(700, 420)
    at = field(s, 60, 360, 88, t, leaves=())
    foot = at(TOWER)
    for way, colour in (((2.9, 0), RED), ((.62, -1.24), GREEN), ((0, -1.5), ORANGE), ((-2.7, -2.7), BLUE)):
        n = hypot(*way)
        u = (-way[1] / n * .11, way[0] / n * .11)
        s.poly([at((TOWER[0] + u[0], TOWER[1] + u[1])), at((TOWER[0] + way[0] + u[0], TOWER[1] + way[1] + u[1])),
                at((TOWER[0] + way[0] - u[0], TOWER[1] + way[1] - u[1])), at((TOWER[0] - u[0], TOWER[1] - u[1]))], fill=colour, opacity=.42)
    stones(s, at, t, (1,), 34, 22)
    stones(s, at, t, (2,), -42, 6)
    stones(s, at, t, (3,), 14, 34)
    p = at(SHADOW)
    corner(s, p, at((6, 3)), foot)
    s.dot(*p, '#fffdf7', 7)
    s.add(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="7" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    tower(s, *foot)
    m, q, n, a = t['hours']
    s.text(*at((5.15, 3.2)), m, RED, size=16, bold=True)
    x, y = at((4.72, 1.62))
    s.text(x + 4, y + 4, q, GREEN, at='start', size=16, bold=True)
    x, y = at((4, 1.5))
    s.text(x - 4, y + 20, n, ORANGE, size=16, bold=True)
    s.text(*at((2.1, 1.75)), a, BLUE, size=16, bold=True)
    s.arrow(660, 330, 660, 385, INK, 2)
    s.text(660, 408, t['north'], size=15)
    s.text(*at((1.3, -.02)), t['road'], '#7a6a4c', size=15)
    return s


def parts(t, num):
    s = Sheet(700, 420)
    at = field(s, 70, 370, 110, t, end=5.4, leaves=())
    o, foot, p, a = at((0, 0)), at(TOWER), at(SHADOW), at(ROAD)
    s.arrow(*o, *foot, INK, 2.5)
    s.arrow(*o, *p, BLUE, 3)
    s.arrow(*o, *a, '#7a6a4c', 4)
    s.arrow(*p, *foot, RED, 3)
    corner(s, p, o, foot)
    s.dot(*o, INK, 5)
    s.dot(*foot, INK, 5)
    s.text(o[0] - 4, o[1] + 26, '0', size=16, bold=True)
    s.text(foot[0] - 14, foot[1] - 12, t['b'], at='end', size=17, bold=True)
    s.text(a[0] + 8, a[1] + 30, t['a'], '#7a6a4c', at='start', size=17, bold=True)
    s.text(p[0] - 20, p[1] + 46, t['p'], BLUE, at='middle', size=17, bold=True)
    x, y = (p[0] + foot[0]) / 2, (p[1] + foot[1]) / 2
    s.text(x + 14, y + 2, 'e', RED, at='start', size=19, bold=True)
    s.text(676, 330, t['e'], RED, at='end', size=16, bold=True)
    s.add(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="6" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    return s


def triangle(t, num):
    s = Sheet(700, 370)
    at = field(s, -330, 560, 145, t, leaves=(), end=6.9)
    foot, p, c = at(TOWER), at(SHADOW), at(stone(3))
    s.poly([foot, p, c], fill=PALE, opacity=.7)
    s.line(*foot, *p, RED, 3.5)
    s.line(*p, *c, BLUE, 3.5)
    s.line(*foot, *c, INK, 3, '8 6')
    corner(s, p, c, foot, 15)
    s.text((foot[0] + p[0]) / 2 - 12, (foot[1] + p[1]) / 2 + 12, t['short'], RED, at='end', size=18, bold=True)
    s.text((p[0] + c[0]) / 2 + 12, (p[1] + c[1]) / 2 + 30, t['side'], BLUE, at='start', size=18, bold=True)
    s.text((foot[0] + c[0]) / 2 + 30, foot[1] - 14, t['way'], size=18, bold=True)
    s.rect(c[0] - 9, c[1] - 9, 18, 18, SAND, INK, 1.8, 3)
    s.text(c[0] + 22, c[1] + 32, f"{t['stone']} 3", size=16)
    s.add(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="8" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    s.text(p[0] + 4, p[1] + 38, t['pebble'], size=16, bold=True)
    tower(s, *foot, .9)
    return s


def shadows(t, num):
    s = Sheet(700, 420)
    at = field(s, 90, 390, 78, t)
    p, foot, c = at(SHADOW), at(TOWER), at(CAT)
    s.line(*p, *c, RED, 2.5, '7 5')
    corner(s, p, at((6, 3)), foot)
    tower(s, *foot, .8)
    s.add(cat(c[0], c[1] + 4, .95, look=1))
    s.add(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="8" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    s.text(foot[0] + 22, foot[1] - 26, t['tower'], at='start', size=16, bold=True)
    s.text(c[0] - 36, c[1] - 10, t['cat'], at='end', size=16, bold=True)
    s.text(p[0] + 8, p[1] + 34, t['one'], RED, at='start', size=16, bold=True)
    s.text(*at((1.4, -.02)), t['road'], '#7a6a4c', size=15)
    return s


def roof(t, num):
    s = Sheet(700, 460)
    turn, up = radians(-45), radians(15)

    def at(v):
        along, out = (v[0] + v[1]) / sqrt(2), (v[0] - v[1]) / sqrt(2)  # the third number is the height above the ground
        return 80 + 125 * (along * cos(turn) + out * sin(turn)), 380 - 125 * (v[2] * cos(up) - (out * cos(turn) - along * sin(turn)) * sin(up))
    o, one, two, b, p = at((0, 0, 0)), at(mix(2.2, 0)), at(mix(0, 2.35)), at(SPARROW), at(NEAR)
    s.poly([o, one, at(mix(2.2, 2.35)), two], fill='#f3e3c3', stroke=GREY, width=1.5)
    for v, end in ((ONE, one), (TWO, two)):
        s.line(*o, *end, INK, 9)
        s.line(*o, *end, WOOD, 6)
        x, y = at(v)
        s.dot(x, y, '#fff', 4)
    s.line(*b, *p, RED, 3, '8 6')
    for v, c in ((ONE, .17), (TWO, -.17)):  # a small square in space for each beam: along the beam, then along the error
        u, w = tuple(q + c * d for q, d in zip(NEAR, v, strict=True)), tuple(.14 * (q - r) for q, r in zip(SPARROW, NEAR, strict=True))
        s.poly([at(u), at(tuple(q + r for q, r in zip(u, w, strict=True))), at(tuple(q + r for q, r in zip(NEAR, w, strict=True)))], stroke=INK, width=1.6, closed=False)
    s.line(b[0] - 40, b[1] - 34, b[0], b[1] + 6, INK, 2)
    x, y = b
    s.add(f'<g transform="translate({x:.1f} {y:.1f})"><ellipse rx="13" ry="9" fill="#a9855f" stroke="{INK}" stroke-width="1.500"/><circle cx="11" cy="-8" r="6.500" fill="#a9855f" stroke="{INK}" stroke-width="1.500"/>'
          f'<path d="M17 -9l7 2l-7 2z" fill="{ORANGE}"/><path d="M-12 -1l-11 -5l3 8z" fill="#7d5f41"/><circle cx="12.500" cy="-9.500" r="1.300" fill="{INK}"/></g>')
    s.add(cat(p[0] + 38, p[1] + 5, .8, look=-1))
    s.text(b[0] - 50, b[1] - 6, t['sparrow'], at='end', size=16, bold=True)
    s.text(p[0] + 52, p[1] + 30, t['near'], at='middle', size=16, bold=True)
    s.text(b[0] + 42, b[1] + 2, t['err'], RED, at='start', size=16, bold=True)
    s.text((o[0] + one[0]) / 2 - 10, (o[1] + one[1]) / 2 + 30, t['beam1'], '#7a5a30', at='middle', size=16, bold=True)
    x, y = at(mix(0, 1.3))
    s.text(x - 18, y - 10, t['beam2'], '#7a5a30', at='end', size=16, bold=True)
    s.text(*at(mix(1.3, .8)), t['cloth'], '#8a7a5c', size=16)
    return s


def above(t, num):
    s = Sheet(700, 460)

    def at(x, y):
        a = x * sqrt(2) + y / sqrt(2)
        return 90 + 100 * a, 400 - 100 * y * sqrt(1.5)
    o, p, w = at(0, 0), at(1, 2), at(2, 2.5)
    s.poly([o, at(2.8, 0), at(2.8, 2.95), at(0, 2.95)], fill='#f7ecd6')
    s.line(*o, *at(2.8, 0), WOOD, 7)
    s.line(*o, *at(0, 2.95), WOOD, 7)
    s.arrow(*o, *at(2, 0), BLUE, 3)
    s.arrow(*o, *at(0, 2.5), GREEN, 3)
    s.line(*p, *at(2, 0), GREY, 1.8, '5 5')
    s.line(*p, *at(0, 2.5), GREY, 1.8, '5 5')
    corner(s, at(2, 0), o, p)
    corner(s, at(0, 2.5), o, p)
    s.line(*at(2, 0), *w, RED, 1.8, '5 5')
    s.line(*at(0, 2.5), *w, RED, 1.8, '5 5')
    s.dot(*w, RED, 8)
    s.dot(*p, INK, 8)
    s.text(p[0] + 14, p[1] - 8, t['right'][0] + ':', at='start', size=16, bold=True)
    s.text(p[0] + 14, p[1] + 13, t['right'][1], at='start', size=16, bold=True)
    s.text(p[0] - 12, p[1] + 26, t['under'], at='end', size=15)
    s.text(w[0] - 4, w[1] - 18, t['wrong'], RED, size=16, bold=True)
    x, y = at(2, 0)
    s.text(x, y + 32, t['s1'], BLUE, size=16, bold=True)
    x, y = at(0, 2.5)
    s.text(x - 16, y + 4, t['s2'], GREEN, at='end', size=16, bold=True)
    return s


def way(t, num):
    s = Sheet(700, 215)
    s.road(t['road_'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((nettles, hours, parts, triangle, shadows, roof, above, way), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
