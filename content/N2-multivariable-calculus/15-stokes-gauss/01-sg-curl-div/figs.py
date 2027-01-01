"""The seven pictures of N2 15.1, drawn from the fields in sums.py."""
from math import cos, hypot, pi, radians, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ANGLE, FAR, NEAR, SIDE, START, drain, outward, vat

TEXT = {
    'en': dict(
        pan='frying pan', marks=('glacier', 'woodshed', 'path'), vat='first pond: a vat that turns', drain='second pond: a hole in the floor', hole='hole', east='east', north='north', up='up',
        along='walk', water='water', outer='outer arc 0.11, speed 1/1.1', inner='inner arc 0.1, speed 1', plus='+0.1', minus='−0.1', none='0',
        sticks=('stick up', 'stick east', 'stick north'), turns=('east to north', 'north to up', 'up to east'), space='in space', fold='folded flat', floor='floor', walls=('wall', 'wall'),
        out='out', into='in', side='side h', above='seen from above', compass='east is right, north is up',
        road=[('Two ponds', 'both go round, one turns'), ('Round sum', 'four sides, per area'), ('One stick', '2 in the vat, 0 by the hole'),
              ('Three sticks', 'three numbers, one arrow'), ('A slanting stick', 'inner edges fall out'), ('The cage', 'out minus in, per volume')],
        titles=['Two round ponds seen from above with a tray at four places. In the first the arrow of the nose turns with the tray, in the second it points north at all four places',
                'A small square in the turning water with its four sides walked against the clock: −0.05, +0.11, +0.06 and −0.10',
                'A block between two rings round the hole: the outer arc gives +0.1, the inner arc −0.1, the two short sides 0',
                'The same small wheel with its stick pointing up, east and north, and an arrow for the way round',
                'A slanting triangle on three corners in space, and the three triangles on the floor and on the walls folded flat. The inner edges are walked in both directions',
                'A cube with arrows that go in on the west, south and bottom walls and longer arrows that go out on the east, north and top walls',
                'Six boxes: two ponds, round sum, one stick, three sticks, a slanting stick, the cage']),
    'vi': dict(
        pan='chảo cá', marks=('sông băng', 'kho củi', 'đường mòn'), vat='bể thứ nhất: bể gỗ quay', drain='bể thứ hai: có lỗ ở đáy', hole='lỗ', east='đông', north='bắc', up='lên',
        along='đường đi', water='nước', outer='cung ngoài 0,11, tốc độ 1/1,1', inner='cung trong 0,1, tốc độ 1', plus='+0,1', minus='−0,1', none='0',
        sticks=('que thẳng đứng', 'que hướng đông', 'que hướng bắc'), turns=('đông sang bắc', 'bắc sang lên', 'lên sang đông'), space='trong không gian', fold='trải phẳng', floor='sàn', walls=('tường', 'tường'),
        out='ra', into='vào', side='cạnh h', above='nhìn từ trên xuống', compass='bên phải là đông, phía trên là bắc',
        road=[('Hai cái bể', 'cùng đi vòng, một bên xoay'), ('Tổng quanh mép', 'bốn cạnh, chia diện tích'), ('Một chiếc que', 'bể gỗ 2, quanh lỗ 0'),
              ('Ba chiếc que', 'ba con số, một mũi tên'), ('Chiếc que nghiêng', 'cạnh trong triệt tiêu'), ('Cái lồng', 'ra trừ vào, chia thể tích')],
        titles=['Hai bể tròn nhìn từ trên xuống, chiếc khay ở bốn chỗ. Ở bể thứ nhất mũi tên chỉ mũi mèo xoay theo khay, ở bể thứ hai cả bốn chỗ đều chỉ về phía bắc',
                'Một ô vuông nhỏ trong nước quay, bốn cạnh đi ngược chiều kim đồng hồ: −0,05, +0,11, +0,06 và −0,10',
                'Một mảnh giữa hai vòng tròn quanh lỗ: cung ngoài cho +0,1, cung trong cho −0,1, hai cạnh ngắn cho 0',
                'Cùng một guồng nhỏ với que chỉ lên, chỉ sang đông và chỉ lên bắc, kèm mũi tên chỉ chiều đi vòng',
                'Một tam giác nghiêng tựa trên ba góc trong không gian, và ba tam giác trên sàn và trên tường trải phẳng. Các cạnh trong được đi theo cả hai chiều',
                'Một khối lập phương, mũi tên đi vào ở mặt tây, mặt nam và đáy, mũi tên dài hơn đi ra ở mặt đông, mặt bắc và nắp',
                'Sáu ô: hai cái bể, tổng quanh mép, một chiếc que, ba chiếc que, chiếc que nghiêng, cái lồng']),
}


class Space:
    """A view from above and from the south: east goes right, north goes back, up goes up."""

    def __init__(self, x0, y0, unit, az=28, el=24):
        self.o, self.u, self.a, self.e = (x0, y0), unit, radians(az), radians(el)

    def __call__(self, x, y, z=0):
        x, y, z = float(x), float(y), float(z)
        right, back = x * cos(self.a) + y * sin(self.a), y * cos(self.a) - x * sin(self.a)
        return self.o[0] + self.u * right, self.o[1] - self.u * (z * cos(self.e) + back * sin(self.e))


def ponds(t, num):
    s = Sheet(700, 338)
    s.text(70, 195, t['marks'][0], GREY, size=14, at='end'), s.text(192, 326, t['marks'][1], GREY, size=14), s.text(314, 195, t['marks'][2], GREY, size=14, at='start')
    for x0, field, words in ((192, vat, t['vat']), (535, drain, t['drain'])):
        y0, unit = 190, 58
        s.text(x0, 24, words, bold=True)
        s.add(f'<ellipse cx="{x0}" cy="48" rx="20" ry="7" fill="{INK}"/>'), s.line(x0 + 18, 48, x0 + 46, 48, INK, 4)
        s.text(x0 - 30, 53, t['pan'], at='end', size=15)
        s.ring(x0, y0, 2 * unit, colour=INK, width=3, dash='')
        s.ring(x0, y0, unit, colour=GREY)
        for r in (.45, 1, 1.6):
            for k in range(8):
                a = k * pi / 4 + pi / 8
                x, y = r * cos(a), r * sin(a)
                v = field(x, y)
                size = .23 * hypot(*v)
                u = tuple(c / hypot(*v) * min(size, .3) for c in v)
                s.arrow(x0 + unit * (x - u[0] / 2), y0 - unit * (y - u[1] / 2), x0 + unit * (x + u[0] / 2), y0 - unit * (y + u[1] / 2), BLUE, 1.8, head=7)
        for k in range(4):
            a = k * pi / 2
            x, y = x0 + unit * cos(a), y0 - unit * sin(a)
            nose = a + pi / 2 if field is vat else pi / 2
            s.add(f'<rect x="{x - 15:.1f}" y="{y - 11:.1f}" width="30" height="22" rx="4" fill="{SAND}" stroke="{INK}" stroke-width="1.5" transform="rotate({-(nose * 180 / pi - 90):.0f} {x:.1f} {y:.1f})"/>')
            s.arrow(x - 9 * cos(nose), y + 9 * sin(nose), x + 30 * cos(nose), y - 30 * sin(nose), INK, 3.5, head=12)
        if field is drain:
            s.dot(x0, y0, INK, 6)
    return s


def square(t, num):
    s = Sheet(700, 340)
    a, b, h = float(START[0]), float(START[1]), float(SIDE)
    p = lambda x, y: (250 + (x - a) * 1900, 270 - (y - b) * 1900)  # noqa: E731
    s.poly([p(a, b), p(a + h, b), p(a + h, b + h), p(a, b + h)], SAND)
    for i in range(3):
        for j in range(3):
            x, y = a + (i + .5) * h / 3, b + (j + .5) * h / 3
            v = vat(x, y)
            (px, py), k = p(x, y), 30
            s.arrow(px - k * v[0] / 2, py + k * v[1] / 2, px + k * v[0] / 2, py - k * v[1] / 2, BLUE, 2, head=8)
    sides = [((a, b), (a + h, b), t['south'], (0, 30)), ((a + h, b), (a + h, b + h), t['eastside'], (14, 0)), ((a + h, b + h), (a, b + h), t['northside'], (0, -16)), ((a, b + h), (a, b), t['west'], (-14, 0))]
    for k, (u, v, words, (_, dy)) in enumerate(sides):
        s.arrow(*p(*u), *p(*v), ORANGE, 4, head=14)
        mx, my = (p(*u)[0] + p(*v)[0]) / 2, (p(*u)[1] + p(*v)[1]) / 2
        if k % 2:
            far = 14 if k == 1 else -14
            s.text(mx + far, my + 5, words, at='start' if k == 1 else 'end', bold=True)
        else:
            s.text(mx, my + dy + (8 if dy > 0 else 0), words, bold=True)
    s.text(p(a, b)[0] - 8, p(a, b)[1] + 24, t['corner'], at='end', size=14)
    s.text(570, 165, t['sum'], size=20, bold=True)
    s.text(570, 192, t['sum2'], size=15)
    return s


def block(t, num):
    s = Sheet(700, 330)
    x0, y0, wide = 150, 300, radians(34)
    low = radians(14)
    r1, r2 = 225, 345

    def at(r, a):
        return x0 + r * cos(a), y0 - r * sin(a)
    n = 30
    inner, outer = [at(r1, low + wide * k / n) for k in range(n + 1)], [at(r2, low + wide * k / n) for k in range(n + 1)]
    s.poly(inner + outer[::-1], SAND)
    for a in (low, low + wide):
        s.line(x0, y0, *at(r1, a), GREY, 1.3, '5 5')
    for r, k in ((r1, 46), (285, 46 * r1 / 285), (r2, 46 * r1 / r2)):
        for i in range(5):
            a = low + wide * (i + .5) / 5
            x, y = at(r, a)
            s.arrow(x + k / 2 * sin(a), y + k / 2 * cos(a), x - k / 2 * sin(a), y - k / 2 * cos(a), BLUE, 2, head=8)
    off = 13
    out = [at(r2 + off, low + wide * k / n) for k in range(n + 1)]
    s.curve(out[:-2], ORANGE, 4), s.arrow(*out[-3], *out[-1], ORANGE, 4, head=14)
    ins = [at(r1 - off, low + wide * k / n) for k in range(n, -1, -1)]
    s.curve(ins[:-2], ORANGE, 4), s.arrow(*ins[-3], *ins[-1], ORANGE, 4, head=14)
    s.arrow(*at(r1 - off, low), *at(r2 + off, low), ORANGE, 4, head=14), s.arrow(*at(r2 + off, low + wide), *at(r1 - off, low + wide), ORANGE, 4, head=14)
    s.dot(x0, y0, INK, 8), s.text(x0, y0 + 28, t['hole'], size=15)
    s.text(*at(r1 - 60, low + wide / 2), t['minus'], bold=True, size=18)
    x, y = at(r2 + 46, low + wide / 2)
    s.text(x, y + 5, t['plus'], bold=True, size=18)
    x, y = at(285, low)
    s.text(x + 8, y + 32, t['none'], bold=True, size=18)
    x, y = at(285, low + wide)
    s.text(x - 14, y - 16, t['none'], bold=True, size=18)
    s.text(505, 130, t['outer'], at='start', size=14)
    s.text(30, 190, t['inner'], at='start', size=14)
    return s


def three(t, num):
    s = Sheet(700, 300)
    plan = [((0, 0, 1), (1, 0, 0), (0, 1, 0)), ((1, 0, 0), (0, 1, 0), (0, 0, 1)), ((0, 1, 0), (0, 0, 1), (1, 0, 0))]
    for k, (n, u, v) in enumerate(plan):
        q = Space(118 + 232 * k, 168, 66, az=32, el=28)

        def at(a, b, c=0, q=q, n=n, u=u, v=v):
            return q(*(a * u[i] + b * v[i] + c * n[i] for i in range(3)))
        for e, word in (((1.45, 0, 0), t['east']), ((0, 1.75, 0), t['north']), ((0, 0, 1.3), t['up'])):
            s.line(*q(0, 0, 0), *q(*e), PALE, 2)
            x, y = q(*(1.12 * c for c in e))
            if not (e[2] and k == 0) and not (e[0] and k == 1) and not (e[1] and k == 2):
                s.text(x, y + 5, word, GREY, size=14)
        s.poly([at(.72 * cos(2 * pi * i / 40), .72 * sin(2 * pi * i / 40)) for i in range(40)], SAND, opacity=.9)
        for i in range(4):
            a = i * pi / 2
            s.poly([at(.12 * cos(a), .12 * sin(a), -.16), at(.55 * cos(a), .55 * sin(a), -.16), at(.55 * cos(a), .55 * sin(a), .16), at(.12 * cos(a), .12 * sin(a), .16)], BLUE, BLUE, 1.5, opacity=.35)
        s.arrow(*at(0, 0, -.75), *at(0, 0, 1.25 if k != 2 else 1.5), INK, 4, head=14)
        ring = [at(.86 * cos(a), .86 * sin(a)) for a in (.2 + 5.2 * i / 50 for i in range(51))]
        s.curve(ring[:-2], ORANGE, 3.5), s.arrow(*ring[-4], *ring[-1], ORANGE, 3.5, head=13)
        s.text(118 + 232 * k, 26, t['sticks'][k], bold=True), s.text(118 + 232 * k, 286, t['turns'][k], size=15)
    return s


def tent(t, num):
    s = Sheet(700, 350)
    a, b, c, o = (1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, 0)
    q = Space(165, 205, 148, az=112, el=25)
    s.text(150, 24, t['space'], bold=True), s.text(520, 24, t['fold'], bold=True)

    def shrink(tri, f=.86):
        m = [sum(p[i] for p in tri) / 3 for i in range(len(tri[0]))]
        return [tuple(m[i] + f * (p[i] - m[i]) for i in range(len(m))) for p in tri]
    s.poly([q(*p) for p in (a, b, c)], BLUE, None, opacity=.16)
    for p in (a, b, c):
        s.line(*q(*o), *q(*p), GREY, 2, '6 5')
    for u, v in ((a, b), (b, c), (c, a)):
        s.arrow(*q(*u), *q(*v), BLUE, 4, head=14)
    s.arrow(*q(1 / 3, 1 / 3, 1 / 3), *q(.85, .85, .85), INK, 3.5, head=13)
    s.text(q(.85, .85, .85)[0] + 12, q(.85, .85, .85)[1] + 2, 'n', bold=True, at='start')
    for p, dx, dy, side in ((a, 0, 24, 'middle'), (b, 6, 24, 'middle'), (c, 0, -10, 'middle')):
        s.text(q(*p)[0] + dx, q(*p)[1] + dy, '(' + t['sep'].join(num(x) for x in p) + ')', at=side, size=14)
    # folded flat: the floor is a right-angled triangle, and the two walls lie beside it. C is cut in two.
    L, ox, oy = 118, 500, 178
    O, A, B, C1, C2 = (ox, oy), (ox + L, oy), (ox, oy - L), (ox - L, oy), (ox, oy + L)
    for (u, v, w), word, (dx, dy) in (((A, B, O), t['floor'], (-4, 8)), ((B, C1, O), t['walls'][0], (4, 8)), ((C2, A, O), t['walls'][1], (-4, 0))):
        tri = shrink([u, v, w], .84)
        s.poly([u, v, w], SAND)
        m = (sum(p[0] for p in tri) / 3 + dx, sum(p[1] for p in tri) / 3 + dy)
        s.arrow(*tri[0], *tri[1], BLUE, 3.5, head=12), s.arrow(*tri[1], *tri[2], GREY, 3, head=11), s.arrow(*tri[2], *tri[0], GREY, 3, head=11)
        s.text(*m, word, size=14)
    for p, name, dx, dy in ((A, 'A', 14, 5), (B, 'B', 0, -8), (C1, 'C', -14, 5), (C2, 'C', 0, 20)):
        s.text(p[0] + dx, p[1] + dy, name, bold=True, size=15)
    for p, name, dx, dy in ((a, 'A', -16, 2), (b, 'B', 16, 2), (c, 'C', -40, 2)):
        s.text(q(*p)[0] + dx, q(*p)[1] + dy, name, bold=True, size=15)
    return s


def cage(t, num):
    s = Sheet(700, 340)
    q = Space(110, 262, 135, az=28, el=24)
    lo, hi = 0, 1
    faces = [[(lo, lo, lo), (hi, lo, lo), (hi, lo, hi), (lo, lo, hi)], [(hi, lo, lo), (hi, hi, lo), (hi, hi, hi), (hi, lo, hi)], [(lo, lo, hi), (hi, lo, hi), (hi, hi, hi), (lo, hi, hi)]]
    back = [((lo, hi, lo), (lo, lo, lo)), ((lo, hi, lo), (hi, hi, lo)), ((lo, hi, lo), (lo, hi, hi))]
    for u, v in back:
        s.line(*q(*u), *q(*v), GREY, 1.5, '5 5')
    off = .8  # the cage stands at (0.8, 0.8, 0.8), so that on every wall something crosses
    k = .4

    def cross(p):
        v = outward(*(c + off for c in p))
        i = [j for j in range(3) if p[j] in (lo, hi)][0]
        return p, tuple(k * v[j] if j == i else 0 for j in range(3))
    for p in ((lo, .5, .5), (.5, hi, .5), (.5, .5, lo)):
        u, v = cross(p)
        if p[0] == lo or p[2] == lo:
            s.arrow(*q(*(u[i] - v[i] for i in range(3))), *q(*u), ORANGE, 3, head=11)
        else:
            s.arrow(*q(*u), *q(*(u[i] + v[i] for i in range(3))), BLUE, 4, head=14)
    for f in faces:
        s.poly([q(*p) for p in f], BLUE, INK, 2, opacity=.07)
    for p in ((.5, lo, .5), (hi, .5, .5), (.5, .5, hi)):
        u, v = cross(p)
        if p[1] == lo:
            s.arrow(*q(*(u[i] - v[i] for i in range(3))), *q(*u), ORANGE, 3, head=11)
        else:
            s.arrow(*q(*u), *q(*(u[i] + v[i] for i in range(3))), BLUE, 4, head=14)
    for p in ((hi, .5, .5), (.5, .5, hi)):
        s.dot(*q(*p), INK, 3)
    (ax, ay), (bx, by) = q(0, 0, 0), q(1, 0, 0)
    s.text((ax + bx) / 2 - 24, (ay + by) / 2 + 22, t['side'], size=15)
    # the same cage from above: the arrows have the lengths of the speeds
    x0, y0, w = 470, 250, 105
    s.text(x0 + w / 2, 24, t['above'], bold=True)
    s.rect(x0, y0 - w, w, w, BLUE, INK, 2, opacity=.07)
    small, large = 54 * off, 54 * (off + 1)
    s.arrow(x0 - small, y0 - w / 2, x0, y0 - w / 2, ORANGE, 3, head=11), s.arrow(x0 + w / 2, y0 + small, x0 + w / 2, y0, ORANGE, 3, head=11)
    s.arrow(x0 + w, y0 - w / 2, x0 + w + large, y0 - w / 2, BLUE, 4, head=14), s.arrow(x0 + w / 2, y0 - w, x0 + w / 2, y0 - w - large, BLUE, 4, head=14)
    s.text(x0 - small / 2, y0 - w / 2 - 12, t['into'], size=15), s.text(x0 + w + large / 2, y0 - w / 2 - 12, t['out'], size=15)
    s.text(x0 + w / 2 + 12, y0 + small / 2 + 8, t['into'], at='start', size=15), s.text(x0 + w / 2 + 12, y0 - w - large / 2 + 14, t['out'], at='start', size=15)
    s.text(x0 + w / 2, y0 - w / 2 + 6, 'h', bold=True)
    s.text(522, 326, t['compass'], size=14)
    return s


def draw(lang, t, num):
    sep = '; ' if lang == 'vi' else ', '
    pair = '(' + sep.join(num(float(c)) for c in START) + ')'
    from sums import VAT_LEGS, VAT_SUM
    legs = [num(float(v), 2, sign=True) for v in VAT_LEGS]
    words = dict(t, sep=sep, corner=pair, south=legs[0], eastside=legs[1], northside=legs[2], west=legs[3], sum=num(float(VAT_SUM), 2, sign=True),
                 sum2=('all round' if lang == 'en' else 'cả vòng'))
    assert ANGLE * FAR * (1 / FAR) == ANGLE * NEAR
    for i, make in enumerate((ponds, square, block, three, tent, cage)):
        make(words, num).save(f'{i + 1:02d}', lang, t['titles'][i])
    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('07', lang, t['titles'][6])


both(draw, TEXT)
