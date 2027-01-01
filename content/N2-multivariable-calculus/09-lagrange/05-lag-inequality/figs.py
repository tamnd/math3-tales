"""Pictures of N2 9.5: the goat at the fence, the fence behind the summit, the price, the corner and the round field."""
from math import cos, pi, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, Plane, Sheet, both
from sums import ROUND, best, bowl, h, price

BROWN = '#8a5a2b'


def goat(x, y, s=1.0, look=1):
    """The farmer's goat with her head up. (x, y) is the ground under her."""
    g = ''.join(f'<path d="M{a} -28L{a + d} -2" stroke="{BROWN}" stroke-width="5.5" stroke-linecap="round"/>' for a, d in ((-20, -3), (-13, 2), (14, -2), (20, 3)))
    g += (f'<path d="M-26 -34C-24 -48 14 -48 24 -44C28 -34 22 -24 4 -24C-14 -22 -26 -24 -26 -34Z" fill="#fff" stroke="{BROWN}" stroke-width="2"/>'
          f'<path d="M-26 -38L-33 -48" stroke="{BROWN}" stroke-width="5" stroke-linecap="round"/><path d="M14 -42L25 -78L36 -70L26 -34Z" fill="{BROWN}"/>'
          f'<g transform="translate(30 -76) rotate(-28)"><path d="M-6 -7C0 -12 10 -8 20 2C20 8 12 9 4 7C-4 6 -8 0 -6 -7Z" fill="#fff" stroke="{BROWN}" stroke-width="1.8"/>'
          '<path d="M-2 -9C-8 -24 -18 -28 -24 -26M3 -9C0 -24 -8 -32 -14 -32" fill="none" stroke="#5c5248" stroke-width="4" stroke-linecap="round"/>'
          f'<path d="M8 7l1 12l5 -11Z" fill="#fff" stroke="{BROWN}" stroke-width="1.2"/><circle cx="6" cy="-2" r="1.9" fill="{INK}"/></g>')
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s * look} {s})">{g}</g>'


def contour(fn, level, box, n=56):
    """The pieces of the line fn = level in the box (x0, x1, y0, y1), each as a list of places."""
    a, b, c, d = box
    at = [[(a + (b - a) * (i + .003) / (n + .006), c + (d - c) * (j + .003) / (n + .006)) for j in range(n + 1)] for i in range(n + 1)]
    v = [[fn(*q) - level for q in row] for row in at]
    ends = {}

    def cut(p, q):
        t = v[p[0]][p[1]] / (v[p[0]][p[1]] - v[q[0]][q[1]])
        (x, y), (z, w) = at[p[0]][p[1]], at[q[0]][q[1]]
        return x + t * (z - x), y + t * (w - y)

    for i in range(n):
        for j in range(n):
            for tri in (((i, j), (i + 1, j), (i + 1, j + 1)), ((i, j), (i, j + 1), (i + 1, j + 1))):
                edges = [(p, q) for p, q in zip(tri, (tri[1], tri[2], tri[0]), strict=True) if (v[p[0]][p[1]] > 0) != (v[q[0]][q[1]] > 0)]
                if edges:
                    e, g = (tuple(sorted(m)) for m in edges)
                    ends.setdefault(e, []).append(g)
                    ends.setdefault(g, []).append(e)
    pieces = []
    while ends:
        start = next((e for e in ends if len(ends[e]) == 1), next(iter(ends)))
        chain, here = [start], start
        while here in ends and ends[here]:
            there = ends[here].pop()
            ends[there].remove(here)
            if not ends[here]:
                del ends[here]
            here = there
            chain.append(here)
        ends.pop(here, None)
        pieces.append([cut(*e) for e in chain])
    return pieces


def field(t, num):
    s = Sheet(700, 410)
    p = Plane(150, 350, 138)
    s.poly([p(0, 0), p(1, 0), p(0, 1)], fill='#dcebd2')
    for level in range(1000, 1600, 50):
        for piece in contour(h, level, (-.5, 2, -.4, 2), 90):
            s.curve([p(*m) for m in piece], '#b9cde4', 1.2)
    for a, b in (((0, 0), (1, 0)), ((0, 0), (0, 1))):
        s.line(*p(*a), *p(*b), BROWN, 3)
    s.line(*p(0, 1), *p(1, 0), BROWN, 8)
    s.line(*p(1, 2), *p(2, 1), GREY, 3, '9 7')
    X, Y = p(.5, .5)
    s.arrow(X, Y, X + 58, Y - 58, INK, 5, head=15)
    s.dot(X, Y, ORANGE, 8)
    s.dot(*p(1, 1), INK, 6)
    s.text(p(1, 1)[0] + 4, p(1, 1)[1] - 14, '1600', bold=True)
    s.dot(*p(0, 0), INK, 5)
    s.text(p(0, 0)[0] - 10, p(0, 0)[1] + 22, t['hut'], at='end')
    for a, b in ((1, 0), (0, 1)):
        s.dot(*p(a, b), INK, 5)
    s.text(p(1, 0)[0] + 6, p(1, 0)[1] + 24, '1400', at='start')
    s.text(p(0, 1)[0] - 12, p(0, 1)[1] + 5, '1400', at='end')
    s.text(p(.5, 0)[0], p(.5, 0)[1] + 24, t['zero'], size=15)
    s.text(p(0, .5)[0] - 12, p(0, .5)[1] + 5, t['zero'], at='end', size=15)
    s.text(X - 12, Y + 8, '1475', at='end', bold=True)
    s.text(p(2, 1)[0] + 8, p(2, 1)[1] + 5, 'x + y = 3', GREY, at='start', size=15)
    s.add(goat(560, 268, 1.25, -1))
    s.text(470, 306, t['push'], at='start', bold=True)
    s.text(470, 328, t['rate'], at='start', size=15)
    s.text(470, 350, t['rate2'], at='start', size=15)
    s.line(462, 300, p(.53, .46)[0] + 4, p(.53, .46)[1] + 2, GREY, 1.3)
    s.arrow(660, 90, 660, 48, INK, 2)
    s.text(660, 38, t['N'], bold=True)
    return s


def profile(t, num):
    s = Sheet(700, 350)

    def q(x, height):
        return 70 + 290 * x, 290 - (height - 1200) * .48

    for height in (1200, 1400, 1600):
        s.line(70, q(0, height)[1], 660, q(0, height)[1], PALE, 1.2)
        s.text(60, q(0, height)[1] + 5, num(height), GREY, at='end', size=14)
    ground = [q(k / 50, h(k / 50, k / 50)) for k in range(88)]
    s.poly([(70, 300), *ground, (ground[-1][0], 300)], fill='#dcebd2')
    s.curve(ground, INK, 3)
    for x, name in ((.5, 'first'), (1.5, 'second')):
        X, Y = q(x, h(x, x))
        for dx in (0, 16):
            s.line(X + dx, Y + 8, X + dx, Y - 54, BROWN, 5)
        for dy in (-16, -38):
            s.line(X - 6, Y + dy, X + 22, Y + dy, BROWN, 4)
        s.text(X + 8, 322, t[name], bold=True)
        s.text(X + 8, 342, f'({num(x)}; {num(x)})' if t['semi'] else f'({num(x)}, {num(x)})', size=14)
    X, Y = q(.5, 1475)
    s.add(goat(X - 42, Y + 20, .95))
    X, Y = q(1, 1600)
    s.add(goat(X, Y + 2, .95))
    s.text(X, 322, t['top'], bold=True)
    X, Y = q(1.5, 1425)
    s.arrow(X - 20, Y - 26, X - 84, Y - 58, ORANGE, 4)
    s.text(X + 34, Y - 52, t['in'], at='start', size=15)
    s.text(X + 34, Y - 32, t['in2'], at='start', size=15)
    return s


def prices(t, num):
    s = Sheet(700, 450)

    def q(c, v, base, unit):
        return 90 + 185 * c, base - v * unit

    for base, unit, ticks, low in ((200, .36, (1200, 1400, 1600), 1200), (400, .4, (0, 100, 200, 300), 0)):
        for v in ticks:
            Y = base - (v - low) * unit
            s.line(90, Y, 645, Y, PALE if v > low else GREY, 1.3)
            s.text(80, Y + 5, num(v), GREY, at='end', size=14)
        for c in range(4):
            s.line(90 + 185 * c, base, 90 + 185 * c, base + 6, GREY, 1.5)
            s.text(90 + 185 * c, base + 22, num(c), GREY, size=14)
        s.line(460, base - (400 if low else 300) * unit - 12, 460, base, GREY, 1.3, '5 5')
    s.curve([q(k / 50, best(k / 50) - 1200, 200, .36) for k in range(151)], BLUE, 4)
    s.curve([q(k / 50, price(k / 50), 400, .4) for k in range(151)], ORANGE, 4)
    s.dot(*q(1, 275, 200, .36), INK, 7)
    s.dot(*q(1, 225, 400, .4), INK, 7)
    s.text(q(1, 0, 0, 0)[0] + 12, 200 - 275 * .36 + 22, '1475', at='start', bold=True)
    s.text(q(1, 0, 0, 0)[0] + 12, 400 - 225 * .4 - 6, '225', at='start', bold=True)
    s.text(90, 28, t['best'], BLUE, at='start', bold=True)
    s.text(90, 262, t['price'], '#a85606', at='start', bold=True)
    s.text(552, 388, t['free'], size=15)
    s.text(552, 48, t['stays'], size=15)
    s.text(645, 444, t['c'], GREY, at='end', size=14)
    return s


def corner(t, num):
    s = Sheet(700, 380)
    X, Y, k = 290, 230, 92
    s.rect(90, Y, X - 90, 130, '#dcebd2')
    s.path(f'M{X} {Y}V{Y - 190}A190 190 0 0 1 {X + 190} {Y}Z', fill=ORANGE, opacity=.13)
    s.line(90, Y, X, Y, BROWN, 8)
    s.line(X, Y, X, Y + 130, BROWN, 8)
    s.arrow(X, Y, X + k, Y, BROWN, 4)
    s.arrow(X, Y, X, Y - k, BROWN, 4)
    s.line(X + k, Y, X + k, Y - k, GREY, 1.5, '6 5')
    s.line(X, Y - k, X + k, Y - k, GREY, 1.5, '6 5')
    s.arrow(X, Y, X + k, Y - k, INK, 6, head=16)
    s.dot(X, Y, ORANGE, 9)
    s.add(goat(225, Y + 104, .9))
    s.text(X + k + 10, Y + 24, t['east'], at='start', size=15)
    s.text(X - 12, Y - k + 4, t['north'], at='end', size=15)
    s.text(X + k + 8, Y - k - 8, t['mix'], at='start', bold=True)
    s.text(104, Y + 30, t['green'], at='start', size=15)
    s.arrow(X, Y, X - 84, Y - 48, GREY, 3, '7 6')
    s.text(X - 92, Y - 46, t['out'], at='end', size=15)
    s.text(470, 290, t['fan'], at='start', size=15)
    s.text(470, 311, t['fan2'], at='start', size=15)
    s.rect(440, 277, 20, 20, ORANGE, opacity=.25)
    return s


def disc(t, num):
    s = Sheet(700, 400)
    p = Plane(215, 200, 150)
    s.poly([p(cos(k * pi / 60), sin(k * pi / 60)) for k in range(120)], fill='#dcebd2')
    for level in (-.2, 0, .5, 1, 1.5, 2, 2.25):
        for piece in contour(bowl, level, (-1.3, 1.3, -1.3, 1.3), 100):
            s.curve([p(*m) for m in piece], BLUE if level in (0, 2.25) else '#9fbbdc', 2.6 if level in (0, 2.25) else 1.2)
    s.ring(*p(0, 0), 150, colour=BROWN, width=6, dash='')
    for (x, y), number in ROUND:
        X, Y = p(x, y)
        a, b = 2 * x - 1, 4 * y
        s.arrow(X, Y, X + 17 * a, Y - 17 * b, INK, 4)
        s.dot(X, Y, ORANGE if number == 2 else INK, 8 if number == 2 else 6)
    s.text(p(.5, 0)[0], p(0, 0)[1] + 43, num(-.25), size=14, bold=True)
    s.text(p(1, 0)[0] + 24, p(0, 0)[1] - 10, '0', at='start', bold=True)
    s.text(p(-1, 0)[0] + 12, p(0, 0)[1] + 6, '2', at='start', bold=True)
    for sign in (1, -1):
        X, Y = p(-.5, sign * sqrt(3) / 2)
        s.text(X - 42, Y + (-10 if sign > 0 else 22), num(2.25), at='end', bold=True)
    for sign in (1, -1):  # up along the fence from (1, 0)
        way = [p(1.1 * cos(k * pi / 90), sign * 1.1 * sin(k * pi / 90)) for k in range(6, 27)]
        s.curve(way, ORANGE, 3)
        s.arrow(*way[-5], *way[-1], ORANGE, 3)
    s.text(425, 120, t['along'], at='start', size=15)
    s.text(425, 141, t['along2'], at='start', size=15)
    s.line(440, 206, 475, 206, INK, 4)
    s.text(485, 211, t['arrow'], at='start', size=15)
    s.line(440, 234, 475, 234, BLUE, 3)
    s.text(485, 239, t['cont'], at='start', size=15)
    s.add(goat(600, 362, .95, -1))
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


TEXT = {
    'en': {'semi': False, 'hut': 'hut', 'zero': 'price 0', 'push': 'price 225', 'green': 'field', 'rate': '225 metres higher for', 'rate2': 'each kilometre, at first', 'N': 'N', 'first': 'x + y = 1', 'second': 'x + y = 3', 'top': 'summit',
           'in': 'here one turns', 'in2': 'and goes up', 'best': 'height of the goat in metres', 'price': 'price of the fence in metres for a kilometre', 'free': 'price 0', 'stays': 'always 1600', 'c': 'c, the number of the fence x + y = c',
           'east': 'arrow of the east fence', 'north': 'arrow of the north fence', 'mix': '225 and 225', 'out': 'the goat would walk west', 'fan': 'the fan of all mixtures', 'fan2': 'without negative prices',
           'along': 'along the fence the', 'along2': 'ground rises both ways', 'arrow': 'arrow of the height', 'cont': 'contour lines 0 and 2.25',
           'road': [('the field', 'not only a path'), ('at the fence', 'she pushes outwards'), ('price 0 or more', 'inwards leads down'), ('behind the summit', 'the price is 0'), ('several fences', 'a fan of arrows'), ('not enough', 'compare at the end')],
           'titles': ['A three-cornered field on the map; at the middle of its slanted fence an arrow points straight out, towards the summit', 'The slope seen from the side: a goat leans on a fence before the summit, and another stands on the summit, in front of a second fence',
                      'Two graphs over c: the height of the goat rises to 1600 at c = 2 and stays, the price falls from 300 to 0 at c = 2 and stays', 'The corner of a field with two arrows, a quarter circle between them and an arrow in its middle',
                      'A round field with contour lines and five marked places; at the right end the ground rises along the fence to both sides', 'Six boxes with the steps of the tale']},
    'vi': {'semi': True, 'hut': 'nhà gỗ', 'zero': 'giá 0', 'push': 'giá 225', 'green': 'đồng', 'rate': 'mỗi ki-lô-mét thêm', 'rate2': '225 mét, lúc mới dời', 'N': 'B', 'first': 'x + y = 1', 'second': 'x + y = 3', 'top': 'đỉnh',
           'in': 'ở đây thì ta', 'in2': 'quay lại đi lên', 'best': 'độ cao của con dê, tính bằng mét', 'price': 'giá của hàng rào, mét cho mỗi ki-lô-mét', 'free': 'giá 0', 'stays': 'luôn là 1600', 'c': 'c, con số của hàng rào x + y = c',
           'east': 'mũi tên của rào đông', 'north': 'mũi tên của rào bắc', 'mix': '225 và 225', 'out': 'con dê sẽ đi về tây', 'fan': 'hình quạt của mọi cách pha', 'fan2': 'không có giá âm',
           'along': 'dọc theo rào, mặt đất', 'along2': 'lên cao về cả hai phía', 'arrow': 'mũi tên của độ cao', 'cont': 'đường mức 0 và 2,25',
           'road': [('cánh đồng', 'không chỉ một con đường'), ('bên hàng rào', 'con dê đẩy ra ngoài'), ('giá không âm', 'đi vào thì xuống'), ('sau đỉnh núi', 'giá bằng 0'), ('nhiều hàng rào', 'hình quạt mũi tên'), ('vẫn chưa đủ', 'cuối cùng phải so sánh')],
           'titles': ['Cánh đồng ba cạnh trên bản đồ; ở giữa hàng rào chéo có một mũi tên chỉ thẳng ra ngoài, về phía đỉnh', 'Sườn núi nhìn ngang: một con dê tựa vào hàng rào trước đỉnh, và một con đứng trên đỉnh, trước hàng rào thứ hai',
                      'Hai đồ thị theo c: độ cao của con dê tăng tới 1600 tại c = 2 rồi giữ nguyên, cái giá giảm từ 300 xuống 0 tại c = 2 rồi giữ nguyên', 'Góc một cánh đồng với hai mũi tên, một phần tư hình tròn ở giữa chúng và một mũi tên nằm chính giữa',
                      'Cánh đồng tròn với các đường mức và năm chỗ được đánh dấu; ở đầu bên phải, mặt đất lên cao dọc theo rào về cả hai phía', 'Sáu ô ghi các bước của truyện']},
}


def draw(lang, t, num):
    for n, picture in enumerate((field, profile, prices, corner, disc, road), 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
