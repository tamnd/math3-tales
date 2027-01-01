"""The pictures of tale 10.3: the round room, its edge fields, the ant on the quarter, boards along y = x², the dust and the road."""
import sys
from math import cos, gcd, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both

sys.path.insert(0, '..')
from snow import EDGE, SIDE, SNOW, Map, Room, mix
from sums import boards, fields

TEXT = {
    'en': dict(
        east='to the east, x', north='to the north, y', map='The floor from above', strips='{} strips per metre', ant='the ant', nail='nail',
        boards='{} boards', column='one column', dust='denominators up to {}', rest='and so on', inside='height 1', outside='height 0',
        road=[('A round floor', '0 outside the room'), ('Edge fields', 'high gaps, little floor'), ('Content zero', 'finitely many boards'), ('Harmless jumps', 'f is integrable'),
              ('Any floor D', '0 outside D'), ('The dust', 'snow without a volume')],
        titles=['The round room in a square', 'Fields inside and fields on the edge', 'The gaps stand on less and less floor', 'An ant on a quarter of the edge', 'Boards along a parabola',
                'The dust of the fractions', 'Boards for an endless list', 'The road of the tale']),
    'vi': dict(
        east='về đông, x', north='về bắc, y', map='Sàn phòng nhìn từ trên', strips='{} dải trên mỗi mét', ant='con kiến', nail='đinh',
        boards='{} tấm ván', column='một cột', dust='mẫu số đến {}', rest='và cứ thế', inside='cao 1', outside='cao 0',
        road=[('Sàn hình tròn', 'ngoài phòng cho bằng 0'), ('Các ô ở mép', 'khe cao, sàn hẹp'), ('Thể tích bằng 0', 'hữu hạn tấm ván'), ('Bậc nhảy vô hại', 'f khả tích'),
              ('Sàn D tùy ý', 'ngoài D cho bằng 0'), ('Đám bụi', 'không tính được thể tích')],
        titles=['Căn phòng tròn trong một hình vuông', 'Các ô bên trong và các ô ở mép', 'Khe hở đứng trên phần sàn hẹp dần', 'Con kiến trên một phần tư mép sàn', 'Các tấm ván dọc đường parabol',
                'Đám bụi của các phân số', 'Ván cho một danh sách không có điểm cuối', 'Con đường của truyện']),
}


def circle(at, z=None, a=0, b=360, n=90, r=1):
    """Points of the circle of radius r, from the angle a to the angle b in degrees."""
    turn = [(a + (b - a) * k / n) * pi / 180 for k in range(n + 1)]
    return [at(r * cos(w), r * sin(w)) if z is None else at(r * cos(w), r * sin(w), z) for w in turn]


def room(t, num):
    s = Sheet(700, 360)
    r = Room(s, 190, 205, 92)
    r.floor(1, 1, x0=-1, y0=-1, fill=PALE, colour=INK)
    # the wall of the snow that one sees goes from south-west over south-east to north-east
    s.poly(circle(r, 0, -135, 45) + circle(r, 1, 45, -135), SIDE, EDGE, 1.2)
    s.poly(circle(r, 1), SNOW, EDGE, 1.4)
    s.dot(*r(0, 0, 1), INK, 3)
    p, q = r(2**-.5, 2**-.5, 1), r(2**-.5, 2**-.5)
    s.size(p[0] + 14, p[1], q[0] + 14, q[1], num(1))
    a, b = r(0, -1), r(1, 0)
    s.text(a[0] - 8, a[1] + 30, t['east'], at='end', size=15)
    s.text(b[0] + 8, b[1] + 30, t['north'], at='start', size=15)
    m = Map(s, 545, 185, 108)
    s.text(545, 46, t['map'], bold=True)
    m.field(-1, -1, 1, 1, PALE, 1, INK)
    s.poly(circle(m), SNOW, BLUE, 2.2)
    s.dot(*m(0, 0), INK, 3.5)
    s.text(545, 176, t['nail'], size=14)
    s.line(*m(0, 0), *m(cos(-.6), sin(-.6)), ORANGE, 2)
    s.text(m(.42, -.28)[0] - 4, m(.42, -.28)[1] + 20, num(1), ORANGE, size=15, bold=True)
    s.text(545, 128, t['inside'], BLUE, size=15)
    s.text(m(-.99, -.94)[0] + 2, m(0, -.94)[1], t['outside'], GREY, at='start', size=13)
    m.marks((-1, 0, 1), (-1, 0, 1), num, -1, -1)
    s.text(545, 338, t['east'], size=15)
    s.text(430, 66, t['north'], at='start', size=15)
    return s


def nets(t, num):
    s = Sheet(700, 370)
    for k, x0 in ((4, 180), (16, 530)):
        m = Map(s, x0, 185, 140)
        m.field(-1, -1, 1, 1, PALE, 1)
        for (i, j), what in fields(k).items():
            if what != 'out':
                m.field(i / k, j / k, (i + 1) / k, (j + 1) / k, BLUE if what == 'in' else ORANGE, .28 if what == 'in' else .7)
        m.net(1, 1, 2 * k, 2 * k, GREY, .9 if k == 4 else .5, -1, -1)
        s.curve(circle(m), INK, 2)
        m.marks((-1, 0, 1), (-1, 0, 1), num, -1, -1)
        s.text(x0, 30, t['strips'].format(k), bold=True)
    return s


def gaps(t, num):
    s = Sheet(700, 330)
    for k, x0 in ((4, 20), (16, 365)):
        r = Room(s, x0 + 157, 185, 88)
        r.floor(1, 1, x0=-1, y0=-1, fill=PALE, colour=GREY)
        cells = [(i / k, j / k, (i + 1) / k, (j + 1) / k, 1) for (i, j), what in fields(k).items() if what == 'edge']
        r.boxes(cells, colour=ORANGE, strength=.3, width=1 if k == 4 else .5)
        s.text(x0 + 157, 312, t['strips'].format(k), bold=True)
    return s


def ant(t, num):
    s = Sheet(700, 400)
    k = 8
    m = Map(s, 190, 360, 325)
    m.field(0, 0, 1, 1, PALE, 1)
    for (i, j), what in fields(k).items():
        if i >= 0 and j >= 0 and what == 'edge':
            m.field(i / k, j / k, (i + 1) / k, (j + 1) / k, ORANGE, .4)
    m.net(1, 1, k, k)
    s.curve(circle(m, None, 0, 90), INK, 2.6)
    for i in range(1, k):
        c = i / k
        d = (1 - c * c)**.5
        s.dot(*m(c, d), BLUE, 4)
        s.dot(*m(d, c), BLUE, 4)
    a = m(cos(.05), sin(.05))
    s.arrow(a[0] + 52, a[1] + 8, a[0] + 52, a[1] - 62, INK, 2)
    s.text(a[0] + 64, a[1] - 22, t['ant'], at='start')
    m.marks((0, 1), (1,), num)
    s.text(350, 392, t['east'], size=15)
    s.text(190, 22, t['north'], size=15)
    return s


def planks(t, num):
    s = Sheet(700, 330)
    for n, x0 in ((4, 40), (12, 390)):
        m = Map(s, x0, 270, 210)
        for a, b, c, d in boards(n):
            m.field(a, b, c, d, ORANGE, .45, INK, 1)
            m.field(1.17, b, 1.17 + 1 / n, d, ORANGE, .45, INK, 1)
        s.curve([m(i / 60, (i / 60)**2) for i in range(61)], BLUE, 2.6)
        s.arrow(*m(0, 0), *m(1.1, 0), INK, 1.6)
        s.arrow(*m(0, 0), *m(0, 1.1), INK, 1.6)
        m.marks((0, 1), (1,), num)
        s.text(m(.5, 0)[0], 318, t['boards'].format(n), bold=True)
        s.text(m(1.17 + .5 / n, 0)[0], 289, f'{num(1)}/{n}', GREY, size=14)
    return s


def dust(t, num):
    s = Sheet(700, 265)
    for most, x0, r in ((5, 25, 3), (10, 260, 1.7), (20, 495, .75)):
        m = Map(s, x0, 205, 180)
        m.field(0, 0, 1, 1, '#ffffff', 1, GREY)
        line = sorted({p / q for q in range(1, most + 1) for p in range(q + 1) if gcd(p, q) == 1})
        d = ''.join(f'M{x:.1f} {y:.1f}h.01' for x, y in (m(u, v) for u in line for v in line))
        s.add(f'<path d="{d}" stroke="{INK}" stroke-width="{2 * r}" stroke-linecap="round" fill="none"/>')
        m.marks((0, 1), (1,) if x0 < 100 else (), num)
        s.text(x0 + 90, 250, t['dust'].format(most), bold=True)
    return s


def halves(t, num):
    s = Sheet(700, 190)
    x, w, y, h = 30, 640, 55, 80
    s.size(x, 40, x + w, 40, '')
    s.text(350, 28, 'ε', size=18)
    for j in range(1, 11):
        w /= 2
        s.rect(x, y, w, h, mix('#ffffff', ORANGE, .65 - .05 * j), INK, 1.3)
        if j < 5:
            s.text(x + w / 2, y + 47, f'ε/{2**j}', size=18 if j < 4 else 14)
        x += w
    s.rect(30, y, 640, h, None, INK, 1.3)
    s.arrow(600, 165, 655, 142, GREY, 1.6)
    s.text(590, 172, t['rest'], GREY, at='end')
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((room, nets, gaps, ant, planks, dust, halves, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
