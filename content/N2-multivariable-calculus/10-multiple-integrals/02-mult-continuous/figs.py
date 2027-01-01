"""The pictures of tale 10.2: the cups, the thin layer of the gaps, the blue room, the heap 1/x, the bad pairs, four rods and the rules."""
import sys
from math import e, log

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both

sys.path.insert(0, '..')
from snow import EDGE, SNOW, Map, Room, mix
from sums import CUPS, snow, step

TEXT = {
    'en': dict(
        east='to the east, x', north='to the north, y', map='The floor from above', cups=['bucket', 'jug', 'cup', 'egg cup', 'thimble'], litre='{} l',
        gaps='the pieces, in their places', down='the pieces, on the floor', height='height', missing='missing edge', plate='h',
        add='f + g', twice='2f', wall='a wall', old='f', new='g', left='R', right='S',
        road=[('A mistake', 'named first'), ('No jumps', 'f is continuous'), ('One step length', 'for the whole floor'), ('A thin layer', 'gap at most h times floor'),
              ('A net is found', 'f is integrable'), ('Rods anywhere', 'Riemann sums')],
        titles=['Five measures on a shelf', 'The gaps of all fields under one flat plate', 'The snow of the height e to the power x plus y', 'The heap 1/x and its steps',
                'Bad pairs crowd around one place', 'Four rods in the middles of four fields', 'Three rules for integrals', 'The road of the tale']),
    'vi': dict(
        east='về đông, x', north='về bắc, y', map='Sàn phòng nhìn từ trên', cups=['cái xô', 'cái bình', 'cái cốc', 'chén con', 'cái đê'], litre='{} l',
        gaps='các mảnh, ở đúng chỗ', down='các mảnh, đặt xuống sàn', height='chiều cao', missing='mép bị thiếu', plate='h',
        add='f + g', twice='2f', wall='một bức vách', old='f', new='g', left='R', right='S',
        road=[('Sai số cho phép', 'nói ra trước'), ('Không nhảy bậc', 'f liên tục'), ('Một cỡ bước', 'cho cả sàn'), ('Một lớp mỏng', 'khe hở ≤ h × diện tích sàn'),
              ('Có một tấm lưới', 'f khả tích'), ('Cắm que tùy ý', 'tổng Riemann')],
        titles=['Năm món đồ đong trên kệ', 'Khe hở của mọi ô nằm dưới một tấm phẳng', 'Tuyết có chiều cao e mũ x cộng y', 'Đống tuyết 1/x và các bước đi',
                'Các cặp xấu dồn về quanh một chỗ', 'Bốn que đo ở giữa bốn ô', 'Ba quy tắc của tích phân', 'Con đường của truyện']),
}


def cups(t, num):
    s = Sheet(700, 290)
    floor = 225
    x = 105
    for litres, name, digits in zip(CUPS, t['cups'], (0, 0, 1, 2, 3), strict=True):
        k = (litres / 10)**(1 / 3)  # all lengths grow with the cube root of the volume
        h, a, b = 180 * k, 74 * k, 58 * k
        s.path(f'M{x - a:.1f} {floor - h:.1f} L{x - b:.1f} {floor} A{b:.1f} {b / 5:.1f} 0 0 0 {x + b:.1f} {floor} L{x + a:.1f} {floor - h:.1f} Z', SAND, INK, 1.6)
        s.ring(x, floor - h, a, a / 5, INK, 1.6, dash='')
        s.text(x, 262, name, bold=True)
        s.text(x, 282, t['litre'].format(num(litres, digits)), GREY, size=14)
        x += 145 if litres > 1 else 125
    s.line(20, floor + 15, 680, floor + 15, GREY, 2)
    return s


def layer(t, num):
    s = Sheet(700, 360)
    n, up = 5, 24
    cells = [(i / n, j / n, (i + 1) / n, (j + 1) / n) for i in range(n) for j in range(n)]
    low = {q: snow(q[0], q[1]) for q in cells}
    high = {q: snow(q[2], q[3]) for q in cells}
    most = max(high[q] - low[q] for q in cells)
    a, b = Room(s, 10, 230, 175, up), Room(s, 345, 230, 175, up)
    a.floor(1, 1, n, n)
    for q in sorted(cells, key=lambda c: c[0] - c[1]):
        a.box(*q, high[q], low[q], ORANGE)
    b.floor(1, 1, n, n)
    for q in sorted(cells, key=lambda c: c[0] - c[1]):
        b.box(*q, high[q] - low[q], 0, ORANGE)
    plate = [(0, 0), (1, 0), (1, 1), (0, 1)]
    s.poly([b(x, y, most) for x, y in plate], BLUE, BLUE, 2, .14)
    for x, y in plate[:3]:
        s.line(*b(x, y), *b(x, y, most), BLUE, 1.5, '5 4')
    p, q = b(1, 1, most), b(1, 1)
    s.size(p[0] + 12, p[1], q[0] + 12, q[1], 'h')
    s.text(165, 345, t['gaps'], bold=True)
    s.text(500, 345, t['down'], bold=True)
    return s


def blue(t, num):
    s = Sheet(700, 370)
    r = Room(s, 30, 225, 185, 27)
    r.floor(1, 1)
    r.snow(snow, 1, 1, 24)
    r.names(1, 1, t['east'], t['north'])
    s.dot(*r(.5, .5, snow(.5, .5)), ORANGE, 11, 'A')
    top, low = r(1, 1, e**2), r(1, 1)
    s.size(top[0] + 14, top[1], low[0] + 14, low[1], num(7.39))
    m = Map(s, 450, 310, 215)
    s.text(557, 46, t['map'], bold=True)
    m.field(0, 0, 1, 1, PALE, 1, INK)
    for h in (1.5, 2, e, 4, 5.5):
        c = log(h)
        ends = [(0, c), (c, 0)] if c <= 1 else [(c - 1, 1), (1, c - 1)]
        s.line(*m(*ends[0]), *m(*ends[1]), BLUE, 1.8)
        x = .25 * ends[0][0] + .75 * ends[1][0]
        p = m(x, c - x)
        s.rect(p[0] - 17, p[1] - 9, 34, 18, PALE)
        s.text(p[0], p[1] + 5, num(round(h, 2)), BLUE, size=14)
    s.dot(*m(.5, .5), ORANGE, 11, 'A')
    m.marks((0, .5, 1), (.5, 1), num)
    s.text(557, 352, t['east'], size=15)
    s.text(446, 82, t['north'], at='start', size=15)
    return s


def heap(t, num):
    s = Sheet(700, 380)
    x0, y0, w, h = 90, 320, 560, 26

    def at(x, y): return x0 + w * x, y0 - h * y
    points = [(.095 + .905 * k / 200, 1 / (.095 + .905 * k / 200)) for k in range(201)]
    s.poly([at(.095, 0), *(at(*p) for p in points), at(1, 0)], SNOW, None, 0)
    s.curve([at(*p) for p in points], EDGE, 2.5)
    s.arrow(*at(0, 0), *at(1.07, 0), INK, 1.8)
    s.line(*at(0, 0), *at(0, 10.6), INK, 1.8, '5 5')
    for v in (1, 2, 5, 10):
        s.text(at(0, v)[0] - 10, at(0, v)[1] + 5, num(v), GREY, at='end', size=14)
        s.line(at(0, v)[0] - 5, at(0, v)[1], at(0, v)[0], at(0, v)[1], INK, 1.2)
    for x in (1, .5, .25, .125):
        d = step(x)
        a, b = at(x, 1 / x), at(x - d, 1 / (x - d))
        s.line(*a, a[0], y0, GREY, 1, '4 4')
        s.line(*b, b[0], y0, GREY, 1, '4 4')
        s.rect(b[0] + 1.5, y0 - 4, a[0] - b[0] - 3, 8, ORANGE)
        s.line(a[0], a[1], b[0], a[1], ORANGE, 2)
        s.line(b[0], a[1], *b, ORANGE, 2)
        s.text(a[0], y0 + 22, num(x, 3) if x == .125 else num(x), size=14)
    s.text(682, y0 + 22, 'x', italic=True)
    s.text(100, 20, t['height'], at='start', size=15)
    s.text(x0, y0 + 46, t['missing'], GREY, size=15)
    return s


def pairs(t, num):
    s = Sheet(700, 330)
    p = (.6837, .5661)
    quarters, a, b, size = [], 0, 0, 1
    for _ in range(5):
        size /= 2
        a, b = a + size * (p[0] > a + size), b + size * (p[1] > b + size)
        quarters.append((a, b, size))
    bad = []
    for dx, dy, gap, turn in ((-.42, .28, .17, 1), (-.13, -.36, .13, -1), (.19, .17, .075, 1), (-.115, .03, .045, -1), (-.045, .035, .02, 1), (.024, -.048, .01, -1), (-.022, -.02, .008, 1)):
        q = (p[0] + dx, p[1] + dy)
        bad.append((q, (q[0] + gap * .8, q[1] + turn * gap * .6)))
    u, v, k = quarters[2]  # the third quarter is drawn again on the right
    for m, first, near in ((Map(s, 20, 308, 290), 0, False), (Map(s, 395 - u * 290 / k, 308 + v * 290 / k, 290 / k), 3, True)):
        if near:
            m.field(u, v, u + k, v + k, mix(PALE, BLUE, .25), 1, BLUE, 2)
        else:
            m.field(0, 0, 1, 1, PALE, 1, INK, 2)
        for a, b, size in quarters[first:]:
            x, y = m(a, b + size)
            s.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{size * m.u:.1f}" height="{size * m.u:.1f}" fill="{BLUE}" fill-opacity=".09" stroke="{BLUE}" stroke-width="1.6" stroke-dasharray="6 4"/>')
        for q, r in bad[4 if near else 0:None if near else 5]:
            s.line(*m(*q), *m(*r), ORANGE, 1.8)
            for c in (q, r):
                s.dot(*m(*c), ORANGE, 5 if near else max(2, 30 * abs(q[0] - r[0])))
        s.dot(*m(*p), INK, 5 if near else 3)
    s.text(m(*p)[0] + 16, m(*p)[1] + 6, 'p', size=18, bold=True)
    w = 290 * k
    x, y = 20 + 290 * u, 308 - 290 * (v + k)
    s.line(x + w, y, 395, 18, BLUE, 1.2)
    s.line(x + w, y + w, 395, 308, BLUE, 1.2)
    return s


def four(t, num):
    s = Sheet(700, 370)
    r = Room(s, 30, 225, 185, 27)
    r.floor(1, 1)
    r.snow(snow, 1, 1, 24, net=2)
    middles = [(.25, .75), (.25, .25), (.75, .75), (.75, .25)]
    for x, y in middles:
        a, b = r(x, y, snow(x, y)), r(x, y, snow(x, y) + 1.6)
        s.line(*a, *b, ORANGE, 3.5)
        s.dot(*a, INK, 3.5)
    r.names(1, 1, t['east'], t['north'])
    m = Map(s, 450, 310, 215)
    s.text(557, 46, t['map'], bold=True)
    m.field(0, 0, 1, 1, PALE, 1, INK)
    m.net(1, 1, 2, 2)
    for x, y in middles:
        s.dot(*m(x, y), ORANGE, 5)
        s.text(m(x, y)[0], m(x, y)[1] - 12, num(round(snow(x, y), 2)), bold=True)
    m.marks((0, .5, 1), (.5, 1), num)
    s.text(557, 352, t['east'], size=15)
    s.text(446, 82, t['north'], at='start', size=15)
    return s


def rules(t, num):
    s = Sheet(700, 265)
    y0, w = 205, 180

    def old(u): return 42 + 22 * u + 20 * u * u

    def new(u): return 50 - 30 * u

    def curve(x0, f): return [(x0 + w * k / 40, y0 - f(k / 40)) for k in range(41)]
    for i, name in enumerate((t['add'], t['twice'], t['wall'])):
        x0 = 30 + 230 * i
        base = curve(x0, old)
        if i < 2:
            top = curve(x0, lambda u, i=i: old(u) + (old(u) if i else new(u)))
            s.poly([*base, *reversed(top)], ORANGE, INK, 1.5, .35)
            s.text(x0 + 90, y0 - old(.5) - (old(.5) if i else new(.5)) / 2 + 6, 'f' if i else 'g', italic=True, size=18)
        s.poly([(x0, y0), *base, (x0 + w, y0)], BLUE, INK, 1.5, .35)
        if i < 2:
            s.text(x0 + 90, y0 - 20, 'f', italic=True, size=18)
        else:
            s.line(x0 + 110, y0 + 6, x0 + 110, y0 - 130, INK, 4)
            s.text(x0 + 55, y0 + 22, 'R', size=17)
            s.text(x0 + 145, y0 + 22, 'S', size=17)
        s.line(x0 - 8, y0, x0 + w + 8, y0, INK, 2)
        s.text(x0 + 90, 253, name, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((cups, layer, blue, heap, pairs, four, rules, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
