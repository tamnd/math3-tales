"""The eight pictures of N2 5.4, drawn from the way to the east, the wheel, the ramp and the meadows in sums.py."""
from math import atan2, cos, pi, radians, sin, sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Plane, Sheet, both
from sums import GAP, INNER, MIDDLE, OUTER, SAME, TURN, height, ramp, rope

GREEN, GRASS, SKY, ROCK = '#398d76', '#cfe3cf', '#eef4f8', '#b9b6b0'
KEEPER = ('clara', dict(coat='#3f6f63', hair='#b9b2a4'))
TEXT = {
    'en': dict(
        sep=',', board=['1 km straight to the east', 'never steeper than', '300 m per km', 'So: at most', '300 m higher'],
        salt='salt', ground='ground', rope='rope', gap='gap', same='equally steep', km='km', m='m', hut='hut', summit='summit', way='pass',
        east='east', north='north', west='west', south='south', wheel='one turn a minute', speed='speed to the {}: 0',
        shadow='shadow', straight=f'straight: {2.83} m', rim=f'on the rim: {3.14} m', old='old place', now='Oliver', wall='wall', tower='tower', up='the ramp rises',
        rock='rock', space='seen from the north-east', map='the map',
        road=[('The gap', 'largest at the mean slope'), ('The promise', 'largest slope times length'), ('The wheel', 'no moment for both numbers'),
              ('One direction', 'the promise is saved'), ('The wall', 'the way must lie inside'), ('The meadow', 'slope 0: the same height')],
        titles=['A board on a post behind a hut. Oliver holds a packet of salt, Alice a map, and the keeper wears a hat',
                'The height along the way from 1200 to 1400 metres and a straight rope below it. The gap is largest at 0.577 kilometres, 38.5 metres',
                'A map with contour lines and four straight ways: hut to (1, 0), (1, 0) to the summit, hut to the summit, and hut to the pass',
                'A wheel from above with eight arrows of the same length along the rim, two blue and two orange',
                'A quarter of a turn. Oliver on the rim, and his shadow on the straight line between the old and the new place',
                'Left, a tower with a ramp that winds once round it. Right, the map of the ramp with the wall in the east, and the two places A and O beside it',
                'A meadow like a horseshoe covered by discs, and two meadows with a rock between them, at 1300 and at 1350 metres',
                'Six steps: the gap, the promise, the wheel, one direction, the wall, the meadow']),
    'vi': dict(
        sep=';', board=['Đi thẳng về đông 1 km', 'không chỗ nào dốc quá', '300 m trên 1 km', 'Vậy cao thêm', 'nhiều nhất 300 m'],
        salt='muối', ground='mặt đất', rope='sợi dây', gap='khoảng hở', same='dốc bằng nhau', km='km', m='m', hut='nhà gỗ', summit='đỉnh', way='đèo',
        east='đông', north='bắc', west='tây', south='nam', wheel='mỗi phút một vòng', speed='tốc độ về phía {}: 0',
        shadow='cái bóng', straight='đoạn thẳng: 2,83 m', rim='trên vành: 3,14 m', old='chỗ cũ', now='Oliver', wall='tường', tower='tháp', up='con dốc đi lên',
        rock='khối đá', space='nhìn từ phía đông bắc', map='bản đồ',
        road=[('Khoảng hở', 'ở nơi dốc trung bình'), ('Lời hứa', 'dốc nhất nhân độ dài'), ('Bánh xe', 'hai số, hai lúc khác nhau'),
              ('Một hướng', 'lời hứa được cứu'), ('Bức tường', 'đường phải nằm bên trong'), ('Bãi cỏ', 'độ dốc 0: cao bằng nhau')],
        titles=['Tấm biển trên cọc sau căn nhà gỗ. Oliver cầm gói muối, Alice cầm bản đồ, bác giữ cáp đội mũ',
                'Độ cao dọc đường từ 1200 đến 1400 mét và sợi dây thẳng ở dưới. Khoảng hở lớn nhất ở 0,577 kilômét, bằng 38,5 mét',
                'Bản đồ với các đường mức và bốn đường thẳng: nhà gỗ đến (1; 0), (1; 0) đến đỉnh, nhà gỗ đến đỉnh, nhà gỗ đến đèo',
                'Bánh xe nhìn từ trên với tám mũi tên dài bằng nhau dọc theo vành, hai mũi tên xanh và hai mũi tên cam',
                'Một phần tư vòng. Oliver trên vành và cái bóng của cậu trên đoạn thẳng nối chỗ cũ với chỗ mới',
                'Bên trái là ngọn tháp với con dốc vòng quanh một lượt. Bên phải là bản đồ con dốc với bức tường ở phía đông, hai điểm A và O ở hai bên tường',
                'Bãi cỏ hình móng ngựa phủ bằng những hình tròn, và hai bãi cỏ cách nhau bằng khối đá, ở độ cao 1300 và 1350 mét',
                'Sáu bước: khoảng hở, lời hứa, bánh xe, một hướng, bức tường, bãi cỏ']),
}


def scene(t, num):
    s = Sheet(700, 340)
    s.rect(0, 0, 700, 340, SKY)
    s.poly([(0, 250), (90, 190), (190, 230), (330, 120), (450, 210), (560, 90), (700, 200), (700, 340), (0, 340)], '#dfe6dd')
    s.rect(0, 286, 700, 54, GRASS)
    s.rect(28, 196, 120, 96, '#a97c50', INK, 2)
    s.poly([(14, 200), (88, 140), (162, 200)], '#7d4f33', INK, 2)
    s.rect(74, 236, 30, 56, '#5d3b25', INK, 1.5)
    s.text(88, 186, t['hut'], '#fff', size=15, bold=True)
    s.rect(344, 190, 12, 130, '#7a5530', INK, 1.5)
    s.rect(238, 36, 224, 156, '#f1dfbd', INK, 2.5, 6)
    for k, words in enumerate(t['board']):
        s.text(350, 68 + 27 * k, words, size=17, bold=k in (2, 4))
    s.add(kit.person('oliver', 200, 322, 1.05, 1, 50))
    s.rect(232, 222, 38, 44, '#fff', INK, 1.5, 3)
    s.text(251, 249, t['salt'], size=14)
    s.add(kit.person('alice', 496, 322, 1.2, -1, 5), kit.person(KEEPER, 606, 322, 1.25, -1, 30))
    s.rect(436, 236, 44, 32, '#fff', INK, 1.5, 2)
    s.path('M440 260q10 -18 20 -6t16 -10', stroke=BLUE, width=1.5)
    s.path('M440 250q12 -12 22 -2t14 -6', stroke=BLUE, width=1.5)
    s.path('M578 172q28 -12 56 0l-9 -4l-3 -26q-16 -8 -32 0l-3 26z', '#8b5e3c', INK, 1.5)
    return s


def profile(t, num):
    s = Sheet(700, 390)
    p = Plane(90, 340, 540, 1.3)

    def q(x, h):
        return p(x, h - 1200)
    for h in (1200, 1250, 1300, 1350, 1400):
        s.line(*q(0, h), *q(1, h), PALE, 1)
        s.text(q(0, h)[0] - 10, q(0, h)[1] + 5, num(h), GREY, at='end', size=14)
    for x in (0, .25, .5, .75, 1):
        s.text(q(x, 0)[0], 362, num(x), GREY, size=14)
    s.text(q(1, 0)[0] + 20, 362, t['km'], at='start', size=14)
    s.text(70, 50, t['m'], at='end', size=14)
    s.line(*q(0, 1200), *q(1, 1400), ORANGE, 3)
    s.curve([q(k / 100, height(k / 100)) for k in range(101)], GREEN, 4)
    a, b = q(SAME, height(SAME)), q(SAME, rope(SAME))
    d = .17
    s.line(*q(SAME - d, height(SAME) - 200 * d), *q(SAME + d, height(SAME) + 200 * d), INK, 2.5)
    s.size(*a, *b, '')
    s.line(b[0], b[1] + 4, b[0], 340, GREY, 1.5, '4 4')
    s.text(b[0] + 10, b[1] + 26, f"{t['gap']}: {num(round(GAP, 1))} m", at='start', size=15, bold=True)
    s.text(b[0] + 8, 332, num(.577, 3), at='start', size=15, bold=True)
    s.text(a[0] - 62, a[1] - 24, t['same'], at='end', size=15)
    s.text(*[u + v for u, v in zip(q(.24, rope(.24)), (34, 26), strict=True)], t['rope'], ORANGE, at='start', bold=True)
    s.text(*[u + v for u, v in zip(q(.16, height(.16)), (-10, -14), strict=True)], t['ground'], GREEN, at='end', bold=True)
    for x, h in ((0, 1200), (1, 1400)):
        s.dot(*q(x, h), INK, 6)
    return s


def contour(s, p, h, box, colour=GREY, width=1.5, n=110):
    """Short pieces of the contour line of height h, found in the small cells of a grid."""
    x0, x1, y0, y1 = box
    at = [[height(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * j / n) - h + 1e-7 for j in range(n + 1)] for i in range(n + 1)]
    d = ''
    for i in range(n):
        for j in range(n):
            c, cut = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)], []
            for (a, b), (e, f) in zip(c, c[1:] + c[:1], strict=True):
                u, v = at[a][b], at[e][f]
                if u * v < 0:
                    r = u / (u - v)
                    cut.append(p(x0 + (x1 - x0) * (a + r * (e - a)) / n, y0 + (y1 - y0) * (b + r * (f - b)) / n))
            for k in range(0, len(cut) - 1, 2):
                d += f'M{cut[k][0]:.1f} {cut[k][1]:.1f}L{cut[k + 1][0]:.1f} {cut[k + 1][1]:.1f}'
    s.path(d, stroke=colour, width=width)


def ways(t, num):
    s = Sheet(700, 450)
    p, box = Plane(270, 225, 165), (-.6, 1.5, -1.25, 1.25)
    for h in (900, 1000, 1100, 1300, 1400, 1500):
        contour(s, p, h, box)
    contour(s, p, 1200, box, GREY, 2.5)
    o, e, top, sad = p(0, 0), p(1, 0), p(1, 1), p(1, -1)
    for a, b, c in ((o, e, BLUE), (e, top, BLUE), (o, top, ORANGE), (o, sad, GREEN)):
        s.line(*a, *b, c, 5)
    for place in (o, e, top, sad):
        s.dot(*place, INK, 6)
    for (x, y), words in (((-.17, -.02), '1200'), ((.05, -.52), '1100'), ((-.06, .78), '1400'), ((-.3, .68), '1300')):
        v = p(x, y)
        s.rect(v[0] - 20, v[1] - 10, 40, 19, '#fff')
        s.text(v[0], v[1] + 5, words, GREY, size=14)
    s.rect(o[0] - 100, o[1] + 12, 92, 20, '#fff')
    s.text(o[0] - 12, o[1] + 27, f"{t['hut']} (0{t['sep']} 0)", at='end', size=15, bold=True)
    for place, words in ((e, ''), (top, t['summit'] + ' '), (sad, t['way'] + ' ')):
        k = {e: '(1%s 0)', top: '(1%s 1)', sad: '(1%s −1)'}[place] % t['sep']
        s.rect(place[0] + 12, place[1] - 12, 10 * len(words + k) - 12, 24, '#fff')
        s.text(place[0] + 15, place[1] + 6, words + k, at='start', size=15, bold=True)
    for k, (c, words) in enumerate(((BLUE, '200 m'), (ORANGE, '400 m'), (GREEN, '0 m'))):
        s.line(566, 62 + 28 * k, 600, 62 + 28 * k, c, 5)
        s.text(610, 67 + 28 * k, '+' * (k < 2) + words, at='start', size=15)
    s.arrow(600, 400, 600, 350, GREY, 2)
    s.text(600, 340, t['north'], size=14)
    return s


def wheel(t, num):
    s = Sheet(700, 400)
    x, y, r = 350, 200, 118
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SAND}" stroke="{INK}" stroke-width="3"/>')
    for k in range(8):
        w = pi * k / 4
        a, b = x + r * cos(w), y - r * sin(w)
        s.line(x, y, a, b, PALE, 2)
        c = {0: BLUE, 2: ORANGE, 4: BLUE, 6: ORANGE}.get(k, GREY)
        s.arrow(a, b, a - 76 * sin(w), b - 76 * cos(w), c, 4, head=12)
        s.dot(a, b, INK, 6)
    s.dot(x, y, INK, 5)
    s.arc(x, y, 40, 20, 320, INK, 2)
    s.poly([(x + 40 * cos(radians(320)) + 9, y + 40 * sin(radians(40)) + 2), (x + 40 * cos(radians(320)) - 8, y + 40 * sin(radians(40)) - 5),
            (x + 40 * cos(radians(320)) + 5, y + 40 * sin(radians(40)) - 13)], INK)
    s.text(x, y + 66, t['wheel'], size=14)
    for a, b, words, at in ((x + r + 16, y + 6, t['east'], 'start'), (x, y - r - 14, t['north'], 'middle'), (x - r - 16, y - 12, t['west'], 'end'),
                            (x, y + r + 28, t['south'], 'middle')):
        s.text(a, b, words, at=at, bold=True)
    for k, (c, words) in enumerate(((BLUE, t['east']), (ORANGE, t['north']))):
        s.line(488, 340 + 28 * k, 518, 340 + 28 * k, c, 4)
        s.text(526, 345 + 28 * k, t['speed'].format(words), at='start', size=15)
    return s


def quarter(t, num):
    s = Sheet(700, 380)
    u, x, y, w = 145, 180, 330, radians(28)
    r = 2 * u

    def at(a):
        return x + r * cos(a), y - r * sin(a)
    old, new, me = at(0), at(pi / 2), at(w)
    s.path(f'M{x} {y}L{old[0]} {old[1]}A{r} {r} 0 0 0 {new[0]} {new[1]}z', SAND)
    s.arc(x, y, r, 0, 90, INK, 4)
    s.line(*old, *new, BLUE, 4)
    # the shadow: square down from Oliver to the straight line
    k = ((me[0] - old[0]) * (new[0] - old[0]) + (me[1] - old[1]) * (new[1] - old[1])) / (2 * r * r)
    f = (old[0] + k * (new[0] - old[0]), old[1] + k * (new[1] - old[1]))
    s.line(*me, *f, GREY, 1.5, '5 4')
    v = (-120 * sin(w), -120 * cos(w))
    part = (v[0] * -1 + v[1] * -1) / 2
    s.arrow(*me, me[0] + v[0], me[1] + v[1], ORANGE, 4, head=13)
    g = (f[0] - part, f[1] - part)
    s.line(me[0] + v[0], me[1] + v[1], *g, GREY, 1.5, '5 4')
    s.arrow(*f, *g, ORANGE, 4, head=13)
    s.dot(*me, INK, 8)
    s.dot(*f, BLUE, 8)
    s.dot(*old, INK, 6)
    s.dot(*new, INK, 6)
    s.dot(x, y, INK, 4)
    s.line(x, y, *old, GREY, 1.5)
    s.line(x, y, *new, GREY, 1.5)
    s.text(x + r / 2, y + 24, '2 m', size=15)
    s.text(x - 12, y - r / 2, '2 m', at='end', size=15)
    s.text(me[0] + 16, me[1] + 6, t['now'], at='start', bold=True)
    s.text(f[0] - 14, f[1] + 18, t['shadow'], BLUE, at='end', bold=True)
    s.text(old[0] + 14, old[1] + 6, t['old'], at='start', size=15)
    s.text(x + 1.52 * u, y - 1.72 * u, t['rim'], at='start', bold=True)
    s.text(x + 14, y - .12 * u, t['straight'], BLUE, at='start', size=15, bold=True)
    return s


def tower(t, num):
    s = Sheet(700, 400)
    look, tilt, u, cx, cy = radians(28), radians(33), 7.6, 168, 250

    def see(x, y, z):
        """A place in metres, seen from the north-east and from above."""
        right, near = -x * sin(look) + y * cos(look), x * cos(look) + y * sin(look)
        return cx + u * right, cy + u * (near * sin(tilt) - z * cos(tilt))

    def ring(r, a, z):
        return see(r * cos(a), r * sin(a), z)
    n = 72
    near = sorted(range(n), key=lambda k: cos(2 * pi * (k + .5) / n - look))

    def sector(k):
        a, b = 2 * pi * k / n, 2 * pi * (k + 1) / n
        za, zb = TURN * k / n, TURN * (k + 1) / n
        if cos((a + b) / 2 - look) > 0:
            s.poly([ring(OUTER, a, 0), ring(OUTER, b, 0), ring(OUTER, b, zb), ring(OUTER, a, za)], '#b08a5b', '#b08a5b', .6)
        s.poly([ring(INNER, a, za), ring(OUTER, a, za), ring(OUTER, b, zb), ring(INNER, b, zb)], '#ecd9ba', '#d3b98c', .8)
    for k in near:
        if cos(2 * pi * (k + .5) / n - look) <= 0:
            sector(k)
    top = [ring(INNER, 2 * pi * k / 60, 14) for k in range(60)]
    low = [ring(INNER, look - pi / 2 + pi * k / 30, 0) for k in range(31)]
    s.poly(low + [ring(INNER, look + pi / 2 - pi * k / 30, 14) for k in range(31)], '#c9c6bf', INK, 1.5)
    s.poly(top, '#e4e1da', INK, 1.5)
    for k in near:
        if cos(2 * pi * (k + .5) / n - look) > 0:
            sector(k)
    s.poly([see(INNER, 0, 0), see(OUTER, 0, 0), see(OUTER, 0, TURN), see(INNER, 0, TURN)], '#8f6b40', INK, 2)
    a, o = see(MIDDLE, 1.2, .1), see(MIDDLE, -1.2, TURN)
    for place, name in ((a, 'A'), (o, 'O')):
        s.dot(*place, BLUE, 7)
        s.text(place[0] + (14 if name == 'A' else -14), place[1] + 5, name, at='start' if name == 'A' else 'end', size=18, bold=True)
    s.text(cx, 376, t['space'], bold=True)
    s.text(ring(0, 0, 14)[0], ring(0, 0, 14)[1] + 6, t['tower'], size=15)
    s.arrow(262, 322, 262 + 46 * cos(look), 322 + 46 * sin(look) * sin(tilt), GREY, 2)
    s.text(310, 352, t['north'], size=14)
    s.arrow(638, 330, 638, 286, GREY, 2)
    s.text(638, 350, t['north'], size=14)
    # the map
    v, mx, my = 6, 468, 218
    for k in range(n):
        q = [(r, 2 * pi * j / n) for r, j in ((INNER, k), (OUTER, k), (OUTER, k + 1), (INNER, k + 1))]
        s.poly([(mx + v * r * cos(w), my - v * r * sin(w)) for r, w in q], '#8f6b40', '#8f6b40', .4)
        s.body[-1] = s.body[-1].replace('<path ', '<path ').replace('/>', f' opacity="{.18 + .72 * k / n:.2f}"/>')
    s.add(f'<circle cx="{mx}" cy="{my}" r="{v * INNER}" fill="#e4e1da" stroke="{INK}" stroke-width="1.5"/>',
          f'<circle cx="{mx}" cy="{my}" r="{v * OUTER}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    s.line(mx + v * INNER, my, mx + v * OUTER, my, INK, 5)
    s.text(mx, my + 5, t['tower'], size=15)
    s.arc(mx, my, v * 15, 25, 150, INK, 2)
    w = radians(150)
    s.arrow(mx + 90 * cos(w - .1), my - 90 * sin(w - .1), mx + 90 * cos(w + .06), my - 90 * sin(w + .06), INK, 2)
    s.text(mx, my - 130, t['up'], size=14)
    s.text(mx, 376, t['map'], bold=True)
    # the piece at the wall, larger
    lx, ly = 638, 118
    s.line(mx + v * 15, my, lx - 8, ly + 52, GREY, 1.5, '4 4')
    s.add(f'<circle cx="{lx}" cy="{ly}" r="52" fill="#fff" stroke="{GREY}" stroke-width="2"/>')
    s.line(lx - 51, ly, lx + 51, ly, INK, 6)
    s.line(lx, ly - 24, lx, ly + 24, BLUE, 2, '4 3')
    s.dot(lx, ly - 24, BLUE, 6)
    s.dot(lx, ly + 24, BLUE, 6)
    s.text(lx + 12, ly - 20, 'A', at='start', size=17, bold=True)
    s.text(lx + 12, ly + 32, 'O', at='start', size=17, bold=True)
    s.text(lx - 10, ly + 21, '1 m', at='end', size=14)
    s.text(lx, ly - 62, t['wall'], size=15)
    return s


def meadows(t, num):
    s = Sheet(700, 340)
    x, y, r, half = 180, 170, 96, 36
    a0, a1 = radians(-60), radians(240)

    def at(q, w):
        return x + q * cos(w), y - q * sin(w)
    pts = [at(r + half, a0 + (a1 - a0) * k / 60) for k in range(61)] + [at(r - half, a1 - (a1 - a0) * k / 60) for k in range(61)]
    s.poly(pts, GRASS, GREEN, 2)
    for k in range(13):
        c = at(r, a0 + .38 + (a1 - a0 - .76) * k / 12)
        s.add(f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="33" fill="{BLUE}" fill-opacity=".1" stroke="{BLUE}" stroke-width="1.5"/>')
    a, b = at(r, a0 + .38), at(r, a1 - .38)
    s.line(*a, *b, ORANGE, 2.5, '6 5')
    s.curve([at(r, a0 + .38 + (a1 - a0 - .76) * k / 40) for k in range(41)], INK, 2.5)
    s.dot(*a, INK, 6)
    s.dot(*b, INK, 6)
    for cx, words, h in ((430, '1300 m', 200), (620, '1350 m', 140)):
        s.path(f'M{cx - 62} {h}q4 -62 60 -56t62 52q2 62 -58 62t-64 -58z', GRASS, GREEN, 2)
        s.text(cx, h + 8, words, bold=True)
    s.poly([(503, 300), (497, 230), (514, 160), (508, 90), (530, 50), (552, 84), (546, 150), (560, 220), (548, 300)], ROCK, INK, 2)
    s.text(528, 325, t['rock'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    assert abs(atan2(1, 1) * 4 - pi) < 1e-9 and abs(ramp(0, 1) - TURN / 4) < 1e-9 and abs(SAME * sqrt(3) - 1) < 1e-9
    for i, make in enumerate((scene, profile, ways, wheel, quarter, tower, meadows, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
