"""The seven pictures of N2 5.3, drawn from the crate, the evening and the map of the hut in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Plane, Sheet, both
from sums import CABIN, EAST, MAST, NORTH, WAYS, X, Y, height

GREEN, WALL, WOOD, RED = '#398d76', '#eef2ea', '#c9a87c', '#c0392b'
KEEPER = ('clara', dict(coat='#3f6f63', hair='#b9b2a4'))
TEXT = {
    'en': dict(
        sep=',', east='east', north='north', brought=f'brought: {1.2} l', room='new room: 3.142 l', forgot='forgotten',
        above='from above', side='from the side', wall='slab at a wall', lid='slab under the lid', litre='l', old='before',
        mast='at a mast', cabin='in cabin 1', perdeg='degrees per minute', hut='hut', grad='gradient', path='level path', m='m', start='start',
        none=['slope to the north: 0', 'slope to the east: −900'], runs='the path runs due north',
        road=[('The tree', 'what hangs on what?'), ('Each way', 'multiply'), ('All ways', 'add, also the lid'),
              ('Take care 1', 'which letter stands still?'), ('Level path', 'the sum is 0'), ('Take care 2', 'do not divide by 0')],
        titles=['A crate on a floor with a few red apples in it and a raised lid. Beside it Oliver with a small bag, Alice and the keeper with a jug',
                'A tree with z on top, x and y in the middle, and s and t below. The slopes are 12 and 9, then 1, 1 and 2, 1. The ways from z to s are coloured: 12 and 18',
                'The crate from above: a square of side 3 with two thin strips of 0.1. The crate from the side: 3 wide, 2 high, with a strip of 0.2 on top',
                'Two trees. For a mast the cold hangs on the time directly with minus 0.05. For the cabin there is a second way through the place with minus 0.6',
                'A map round the hut with the level line of 1337.5 metres through (0.5, 0). The gradient (225, 300) is square to it',
                'A map with the level line of 1200 metres, an oval and a straight line. At (2, 1) it runs due north, and the gradient points due west',
                'Six steps: the tree, each way, all ways, the letter that stands still, the level path, and do not divide by 0']),
    'vi': dict(
        sep=';', east='đông', north='bắc', brought='mang đến: 1,2 lít', room='chỗ mới: 3,142 lít', forgot='bị bỏ quên',
        above='nhìn từ trên', side='nhìn từ bên cạnh', wall='lớp sát vách', lid='lớp dưới nắp', litre='lít', old='lúc đầu',
        mast='ở cột', cabin='trong cabin 1', perdeg='độ mỗi phút', hut='nhà gỗ', grad='gradient', path='đường bằng', m='m', start='xuất phát',
        none=['độ dốc về phía bắc: 0', 'độ dốc về phía đông: −900'], runs='đường chạy thẳng về bắc',
        road=[('Cái cây', 'cái gì phụ thuộc cái gì?'), ('Từng đường', 'nhân'), ('Mọi đường', 'cộng, cả lớp dưới nắp'),
              ('Cẩn thận 1', 'chữ nào đứng yên?'), ('Con đường bằng', 'tổng bằng 0'), ('Cẩn thận 2', 'đừng chia cho 0')],
        titles=['Chiếc thùng trên sàn có ít táo đỏ bên trong, nắp đã dâng cao. Bên cạnh là Oliver cầm một túi nhỏ, Alice và bác giữ cáp cầm ca',
                'Cây có z ở trên cùng, x và y ở giữa, s và t ở dưới. Các độ dốc là 12 và 9, rồi 1, 1 và 2, 1. Hai đường từ z đến s được tô màu: 12 và 18',
                'Thùng nhìn từ trên: hình vuông cạnh 3 với hai dải mỏng 0,1. Thùng nhìn từ bên cạnh: rộng 3, cao 2, có một dải 0,2 ở trên',
                'Hai cái cây. Ở cột, nhiệt độ nối thẳng với thời gian bằng âm 0,05. Trong cabin có thêm một đường qua vị trí với âm 0,6',
                'Bản đồ quanh nhà gỗ với đường mức 1337,5 mét đi qua (0,5; 0). Gradient (225; 300) vuông góc với đường ấy',
                'Bản đồ với đường mức 1200 mét gồm một hình bầu dục và một đường thẳng. Tại (2; 1) đường ấy chạy thẳng về phía bắc, còn gradient chỉ thẳng về phía tây',
                'Sáu bước: cái cây, từng đường, mọi đường, chữ đứng yên, con đường bằng, và đừng chia cho 0']),
}


def apple(s, x, y, r=9):
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{RED}" stroke="{INK}" stroke-width="1"/>')
    s.line(x, y - r, x + 2, y - r - 5, INK, 2)


def scene(t, num):
    s = Sheet(700, 340)
    s.rect(0, 0, 700, 340, WALL)
    s.rect(0, 300, 700, 40, WOOD, opacity=.6)
    # the crate: old room and new room, seen from the side, 3.1 wide and 2.2 high
    u, x, y = 78, 236, 304
    s.rect(x, y - 2.2 * u, 3.1 * u, 2.2 * u, '#fff', INK, 3)
    s.rect(x, y - 2 * u, 3 * u, 2 * u, '#ecd9ba', opacity=.7)
    for k in range(12):
        for j in range(6):
            if (j < 5 or k in (0, 1, 4, 7, 8)) and (j % 2 == 0 or k < 11):
                apple(s, x + 11 + 19.5 * k + 9 * (j % 2), y - 11 - 23.5 * j)
    s.rect(x - 8, y - 2.2 * u - 12, 3.1 * u + 16, 12, '#8a5a33', INK, 2, 3)
    for k, (cy, words) in enumerate(((y - 120, f's = {num(1.1)}'), (y - 54, 't = 2'))):
        s.line(x, cy, x - 24, cy, INK, 6)
        s.line(x - 24, cy, x - 24, cy - 20, INK, 6)
        s.dot(x - 24, cy - 22, ORANGE if k == 0 else GREY, 8)
        s.text(x - 38, cy - 20, words, at='end', size=15)
    s.add(kit.person('oliver', 84, 324, 1.3, 1, -25))
    s.path('M106 236l26 0l6 34l-38 0z', '#b98a55', INK, 1.5)
    s.text(84, 120, t['brought'], size=15, bold=True)
    s.text(x + 1.55 * u, 100, t['room'], size=16, bold=True)
    s.add(kit.person('alice', 548, 324, 1.3, -1, 20), kit.person(KEEPER, 636, 324, 1.2, -1, 0))
    s.rect(570, 224, 22, 28, '#cfd8de', INK, 1.5, 3)
    return s


def node(s, x, y, words, value='', colour=INK, r=25):
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SAND if colour == INK else "#fff"}" stroke="{colour}" stroke-width="2.5"/>')
    s.text(x, y + 7, words, size=21, bold=True, italic=True)
    if value:
        s.text(x - r - 8, y + 6, value, at='end', size=15)


def branch(s, a, b, words, colour=GREY, q=.5, r=25):
    (x1, y1), (x2, y2) = a, b
    d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
    c, e = (x2 - x1) / d, (y2 - y1) / d
    s.line(x1 + r * c, y1 + r * e, x2 - r * c, y2 - r * e, colour, 5 if colour != GREY else 2)
    x, y = x1 + (x2 - x1) * q, y1 + (y2 - y1) * q
    w = 18 + 10 * len(words)
    s.rect(x - w / 2, y - 14, w, 28, '#fff', colour, 1.5, 5)
    s.text(x, y + 6, words, size=17, bold=True)


def tree(t, num):
    s = Sheet(700, 370)
    z, x, y = (330, 44), (190, 160), (470, 160)
    low = {'sx': (110, 300), 'tx': (270, 300), 'sy': (390, 300), 'ty': (550, 300)}
    branch(s, z, x, '12', BLUE)
    branch(s, z, y, '9', ORANGE)
    branch(s, x, low['sx'], '1', BLUE)
    branch(s, x, low['tx'], '1')
    branch(s, y, low['sy'], '2', ORANGE)
    branch(s, y, low['ty'], '1')
    node(s, *z, 'z', 'z = 18')
    node(s, *x, 'x', 'x = 3', BLUE)
    node(s, *y, 'y', '', ORANGE)
    s.text(y[0] + 34, y[1] + 6, 'y = 2', at='start', size=15)
    for k, place in low.items():
        node(s, *place, k[0], '', INK)
    s.text(110, 352, f"12 · 1 = {WAYS['s'][0]}", size=17, bold=True)
    s.text(390, 352, f"9 · 2 = {WAYS['s'][1]}", size=17, bold=True)
    s.text(600, 96, t['forgot'], size=16, bold=True)
    s.arrow(560, 102, 492, 136, INK, 2)
    return s


def slabs(t, num):
    s, u = Sheet(700, 330), 78
    x, y = 60, 280
    s.rect(x, y - X * u, X * u, X * u, SAND, INK, 1.5)
    s.rect(x + X * u, y - X * u, .1 * u, X * u, BLUE)
    s.rect(x, y - 3.1 * u, X * u, .1 * u, BLUE)
    s.rect(x, y - 3.1 * u, 3.1 * u, 3.1 * u, 'none', INK, 1.5)
    s.text(x + 1.5 * u, y - 1.5 * u + 6, f'{X} · {X}', size=18)
    s.text(x + 1.5 * u, y + 30, t['above'], bold=True)
    s.text(x + 1.5 * u, y - 3.1 * u - 12, f"{t['wall']}: {num(.6)} {t['litre']}", size=15)
    s.text(x + 3.1 * u + 8, y - 1.5 * u + 5, f"{num(.6)} {t['litre']}", at='start', size=15)
    x = 400
    s.rect(x, y - Y * u, X * u, Y * u, SAND, INK, 1.5)
    s.rect(x, y - 2.2 * u, X * u, .2 * u, ORANGE)
    s.rect(x + X * u, y - Y * u, .1 * u, Y * u, BLUE)
    s.rect(x, y - 2.2 * u, 3.1 * u, 2.2 * u, 'none', INK, 1.5)
    s.text(x + 1.5 * u, y - u + 6, f'{X} · {Y}', size=18)
    s.text(x + 1.5 * u, y + 30, t['side'], bold=True)
    s.text(x + 1.5 * u, y - 2.2 * u - 12, f"{t['lid']}: {num(1.8)} {t['litre']}", size=15)
    return s


def evening(t, num):
    s = Sheet(700, 320)
    for k, x0 in enumerate((60, 400)):
        w, x, a, b = (x0 + 150, 84), (x0 + 50, 180), (x0 + 50, 272), (x0 + 190, 272)
        s.text(x0 + 150, 36, t['mast'] if k == 0 else t['cabin'], size=17, bold=True)
        branch(s, w, x, num(-.3), BLUE if k else GREY, r=23)
        branch(s, x, a, '2' if k else '0', BLUE if k else GREY, r=23, q=.5)
        branch(s, w, b, num(-.05), ORANGE, r=23)
        node(s, *w, 'w', '', INK, 23)
        node(s, *x, 'x', '', BLUE if k else GREY, 23)
        node(s, *a, 't', '', INK, 23)
        node(s, *b, 't', '', INK, 23)
        s.text(w[0] + 34, 90, num(float(CABIN if k else MAST)), at='start', size=19, bold=True)
    s.line(360, 30, 360, 300, PALE, 2)
    return s


def level(h, x0, x1, y0, y1, n=160):
    """Short pieces of the contour line of height h, found in the small cells of a grid."""
    def v(i, j):
        return float(height(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * j / n)) - h
    val = [[v(i, j) + 1e-9 for j in range(n + 1)] for i in range(n + 1)]
    out = []
    for i in range(n):
        for j in range(n):
            c = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            cut = []
            for (a, b), (p, q) in zip(c, c[1:] + c[:1], strict=True):
                f, g = val[a][b], val[p][q]
                if f * g < 0:
                    r = f / (f - g)
                    cut.append((x0 + (x1 - x0) * (a + r * (p - a)) / n, y0 + (y1 - y0) * (b + r * (q - b)) / n))
            out += [(cut[k], cut[k + 1]) for k in range(0, len(cut) - 1, 2)]
    return out


def contour(s, p, h, box, colour=GREY, width=1.6):
    d = ''
    for a, b in level(h, *box):
        (x1, y1), (x2, y2) = p(*a), p(*b)
        d += f'M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}'
    s.path(d, stroke=colour, width=width)


def mule(t, num):
    s = Sheet(700, 430)
    p = Plane(200, 250, 330)
    box = (-.15, 1.0, -.45, .55)
    for v in (0, .5, 1):
        s.line(*p(v, box[2]), *p(v, box[3]), PALE, 1)
        s.text(p(v, 0)[0], p(0, box[2])[1] + 20, num(v), GREY, size=14)
    for v in (0, .5):
        s.line(*p(box[0], v), *p(box[1], v), PALE, 1)
        s.text(p(box[0], 0)[0] - 8, p(0, v)[1] + 5, num(v), GREY, at='end', size=14)
    for h in (1100, 1200, 1300, 1400, 1500):
        contour(s, p, h, box)
    contour(s, p, 1337.5, box, BLUE, 3.5)
    for h, x in ((1200, 0), (1300, 0), (1400, 0), (1500, 0)):
        y = next((k / 1000 for k in range(-450, 551) if float(height(x, k / 1000)) >= h), None)
        if y is not None and h != 1200:
            s.rect(p(x, y)[0] - 21, p(x, y)[1] - 10, 42, 20, '#fff')
            s.text(*[a + b for a, b in zip(p(x, y), (0, 5), strict=True)], num(h), size=14)
    s.dot(*p(0, 0), INK, 6)
    s.text(p(0, 0)[0] - 10, p(0, 0)[1] + 20, t['hut'], at='end', size=15)
    a = p(.5, 0)
    k = .0011
    s.line(*p(.5 - .16, .12), *p(.5 + .16, -.12), INK, 5)
    s.arrow(*a, *p(.5 + EAST * k, NORTH * k), ORANGE, 4, head=14)
    s.dot(*a, INK, 7)
    c, e = .6 * 16, .8 * 16
    s.poly([(a[0] + c, a[1] - e), (a[0] + c + e, a[1] - e + c), (a[0] + e, a[1] + c)], stroke=INK, width=1.5, closed=False)
    s.rect(p(.77, .36)[0] - 4, p(.77, .36)[1] - 15, 158, 20, '#fff')
    s.text(p(.77, .36)[0], p(.77, .36)[1], f"{t['grad']} (225{t['sep']} 300)", at='start', size=16, bold=True)
    s.text(p(1.02, -.21)[0], p(1.02, -.21)[1] + 5, num(1337.5) + ' m', at='start', size=16, bold=True)
    s.text(p(1.02, 0)[0] + 6, a[1] + 5, 'km', at='start', size=14)
    s.rect(a[0] - 78, a[1] + 13, 64, 20, '#fff')
    s.text(a[0] - 16, a[1] + 28, f"({num(.5)}{t['sep']} 0)", at='end', size=15, bold=True)
    s.arrow(630, 400, 630, 360, GREY, 2)
    s.text(630, 350, t['north'], size=14)
    return s


def oval(t, num):
    s = Sheet(700, 430)
    p = s.plane(240, 216, 82, (-2, 2), (-2, 2), num=num, names=(t['east'], t['north']))
    contour(s, p, 1200, (-2.05, 2.05, -2.05, 2.05), BLUE, 3)
    a = p(2, 1)
    s.line(a[0], a[1] - 42, a[0], a[1] + 42, INK, 5)
    s.arrow(*a, a[0] - 90, a[1], ORANGE, 4, head=14)
    s.dot(*a, INK, 7)
    s.dot(*p(0, 0), INK, 6)
    s.text(a[0] + 14, a[1] - 22, f"(2{t['sep']} 1)", at='start', size=17, bold=True)
    s.text(a[0] + 14, a[1] + 2, t['runs'], at='start', size=15)
    s.text(a[0] + 50, p(0, -1)[1] - 10, t['none'][0], at='start', size=15)
    s.text(a[0] + 50, p(0, -1)[1] + 14, t['none'][1], at='start', size=15)
    s.text(a[0] - 52, a[1] - 10, t['grad'], size=14)
    s.text(p(0, 0)[0] + 8, p(0, 0)[1] - 10, t['hut'], at='start', size=14)
    s.text(p(-1.5, 2.08)[0], p(-1.5, 2.08)[1], '1200 m', size=15, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((scene, tree, slabs, evening, mule, oval, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
