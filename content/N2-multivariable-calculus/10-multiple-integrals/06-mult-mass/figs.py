"""The pictures of tale 10.6: the chest, its strips, the log, the half lid, the turning table and the road."""
import sys
from math import cos, pi, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both

sys.path.insert(0, '..')
from snow import SNOW, Map, Room, mix
from sums import CENTRE, LID, STRIPS, cans, load, mass

TEXT = {
    'en': dict(
        east='to the east, x', north='to the north, y', map='The floor of the chest', old='old snow', new='new snow', per='kg on a square metre', kg='{} kg', dens='density, kg on a square metre',
        at='log at {}', tips='tips', still='lies still', fold='mirror line', same='the same mass', centre='centre of mass', middle='middle', pin='pin', r='{} m from the pin',
        share='share of the two cans', dist='distance from the pin, m',
        road=[('Two full cans', 'the density differs'), ('Mass', 'add density times area'), ('Centre of mass', 'distances in balance'), ('Symmetry', 'one integral saved'),
              ('A turning table', 'speed grows with r'), ('Moment of inertia', 'distance squared')],
        titles=['The chest with old and new snow', 'The density and the masses of the strips', 'The log in the middle and the log at 0.8', 'The half lid and its centre of mass', 'The turning table with two cans',
                'The share grows with the square of the distance', 'The road of the tale']),
    'vi': dict(
        east='về đông, x', north='về bắc, y', map='Đáy rương', old='tuyết cũ', new='tuyết mới', per='kg trên một mét vuông', kg='{} kg', dens='mật độ, kg trên một mét vuông',
        at='khúc gỗ ở {}', tips='bị chúi', still='nằm yên', fold='trục đối xứng', same='nặng bằng nhau', centre='khối tâm', middle='điểm giữa', pin='chốt', r='cách chốt {} m',
        share='phần của hai bình', dist='khoảng cách đến chốt, m',
        road=[('Hai bình đầy', 'mật độ khác nhau'), ('Khối lượng', 'cộng mật độ × diện tích'), ('Khối tâm', 'các khoảng cách cân nhau'), ('Đối xứng', 'bớt một tích phân'),
              ('Cái bàn quay', 'càng xa càng nhanh'), ('Mômen quán tính', 'bình phương khoảng cách')],
        titles=['Cái rương có tuyết cũ và tuyết mới', 'Mật độ và khối lượng các dải', 'Khúc gỗ ở giữa và khúc gỗ ở 0,8', 'Nửa cái nắp và khối tâm', 'Cái bàn quay với hai bình',
                'Phần đóng góp tăng theo bình phương khoảng cách', 'Con đường của truyện']),
}


def tint(x):
    """The colour of the snow at the place x: dark where the density is high."""
    return mix(SNOW, BLUE, .75 * (load(x) - 50) / 150)


def chest(t, num):
    s = Sheet(700, 310)
    r = Room(s, 25, 165, 112)
    n = 20
    for i in range(n):
        r.box(2 * i / n, 0, 2 * (i + 1) / n, 1, .5, edge=tint((2 * i + 1) / n), width=.6, colour=BLUE, strength=.75 * (load((2 * i + 1) / n) - 50) / 150 + .06)
    for a, b in (((0, 0, 0), (2, 0, 0)), ((2, 0, 0), (2, 1, 0)), ((0, 0, .5), (2, 0, .5)), ((2, 0, .5), (2, 1, .5)), ((2, 1, .5), (0, 1, .5)), ((0, 1, .5), (0, 0, .5)),
                 ((0, 0, 0), (0, 0, .5)), ((2, 0, 0), (2, 0, .5)), ((2, 1, 0), (2, 1, .5))):
        s.line(*r(*a), *r(*b), INK, 1.5)
    r.names(2, 1, t['east'], t['north'])
    m = Map(s, 430, 225, 115)
    s.text(545, 46, t['map'], bold=True)
    for i in range(n):
        m.field(2 * i / n, 0, 2 * (i + 1) / n + .004, 1, tint((2 * i + 1) / n), 1)
    m.field(0, 0, 2, 1, None, 1, INK, 1.6)
    for x in (.25, 1, 1.75):
        s.text(*m(x, .46), num(float(load(x))), '#ffffff' if x < .9 else INK, bold=True)
    m.marks((0, 1, 2), (1,), num)
    s.text(430, 92, t['old'], at='start', size=15)
    s.text(660, 92, t['new'], at='end', size=15)
    s.text(545, 268, t['east'], size=15)
    s.text(545, 294, t['per'], GREY, size=14)
    return s


def strips(t, num):
    s = Sheet(700, 350)
    x0, y0, u, v = 110, 290, 240, 1.15

    def at(x, y): return x0 + u * float(x), y0 - v * float(y)
    for a, b in STRIPS:
        s.poly([at(a, 0), at(a, load(a)), at(b, load(b)), at(b, 0)], tint(float(a + b) / 2), INK, 1.4)
        c = (a + b) / 2
        s.rect(*[p + q for p, q in zip(at(c, 0), (-44, -38), strict=True)], 88, 25, '#ffffff', r=5, opacity=.92)
        s.text(at(c, 0)[0], y0 - 20, t['kg'].format(num(float(mass(a, b)), 3)), bold=True, size=14)
        s.dot(*at(c, load(c)), ORANGE, 5)
        s.text(at(c, 0)[0] + 8, at(0, load(c))[1] - 10, num(float(load(c))), ORANGE, at='start', bold=True, size=15)
    s.line(*at(0, 200), *at(2, 50), INK, 2.6)
    s.arrow(x0, y0, x0 + 2 * u + 42, y0, INK, 1.7)
    s.arrow(x0, y0, x0, 34, INK, 1.7)
    for y in (50, 100, 150, 200):
        s.line(x0 - 5, at(0, y)[1], x0, at(0, y)[1], INK, 1.2)
        s.text(x0 - 10, at(0, y)[1] + 5, num(y), GREY, at='end', size=14)
    for x in (0, .5, 1, 1.5, 2):
        s.text(at(x, 0)[0], y0 + 20, num(x), GREY, size=14)
    s.text(x0 + 12, 42, t['dens'], at='start', size=15)
    s.text(350, 338, t['east'], size=15)
    return s


def logs(t, num):
    s = Sheet(700, 435)
    u = 220
    for top, (log, lean) in enumerate(((1, -7), (float(CENTRE), 0))):
        cx, cy = 130 + u * log, 155 + 200 * top  # the top of the log, on which the chest lies
        w = lean * pi / 180

        def at(x, z, cx=cx, cy=cy, log=log, w=w):
            d, h = u * (x - log), u * z
            return cx + d * cos(w) + h * sin(w), cy + d * sin(w) - h * cos(w)
        for a, b in STRIPS:
            a, b = float(a), float(b)
            s.poly([at(a, 0), at(b, 0), at(b, .25), at(a, .25)], tint((a + b) / 2), INK, 1.4)
        for a, b in STRIPS:
            c, k = float(a + b) / 2, float(mass(a, b)) / 90.625
            x, y = at(c, .25)
            s.arrow(x, y - 4 - 64 * k, x, y - 4, ORANGE, 3)
        s.add(f'<circle cx="{cx:.1f}" cy="{cy + 19:.1f}" r="18" fill="#c9a36a" stroke="{INK}" stroke-width="2"/>')
        s.add(f'<circle cx="{cx:.1f}" cy="{cy + 19:.1f}" r="9" fill="none" stroke="{INK}" stroke-width="1"/>')
        s.text(cx, cy + 57, t['at'].format(num(log)), bold=True)
        s.text(610, cy - 20, t['tips' if top == 0 else 'still'], ORANGE if top == 0 else BLUE, at='start', bold=True)
    return s


def half(at, n=60):
    return [at(cos(pi * k / n), sin(pi * k / n)) for k in range(n + 1)]


def lid(t, num):
    s = Sheet(700, 290)
    for i, x0 in enumerate((180, 525)):
        m = Map(s, x0, 225, 145)
        s.poly(half(m), '#e9d3ae', INK, 2)
        if i == 0:
            s.line(*m(0, 0), *m(0, 1), INK, 1.6, '7 5')
            s.text(m(0, 1)[0], m(0, 1)[1] - 12, t['fold'], size=15)
            for x in (-.6, .6):
                s.rect(m(x, .4)[0] - 9, m(x, .4)[1] - 9, 18, 18, ORANGE, INK, 1.4)
                s.text(m(x, .4)[0], m(x, .4)[1] + 30, 'x' if x > 0 else '−x', size=15, italic=True)
            s.line(*m(-.5, .4), *m(.5, .4), ORANGE, 1.6, '5 4')
            s.rect(m(0, .4)[0] - 66, m(0, .4)[1] - 33, 132, 24, '#e9d3ae', r=4)
            s.text(m(0, .4)[0], m(0, .4)[1] - 16, t['same'], ORANGE, size=15, bold=True)
        else:
            s.line(*m(-sqrt(.75), .5), *m(sqrt(.75), .5), GREY, 1.4, '6 5')
            s.line(*m(-sqrt(1 - LID**2), LID), *m(sqrt(1 - LID**2), LID), ORANGE, 1.4)
            s.dot(*m(0, LID), ORANGE, 7)
            s.text(m(0, LID)[0], m(0, LID)[1] + 26, t['centre'], ORANGE, bold=True, size=15)
            s.text(m(0, .5)[0], m(0, .5)[1] - 9, t['middle'], GREY, size=14)
            s.text(m(-.96, .5)[0], m(0, .5)[1] - 2, num(.5), GREY, at='end', size=14)
            s.text(m(-.96, .5)[0], m(0, LID)[1] + 14, num(LID, 3), ORANGE, at='end', size=14, bold=True)
        m.marks((-1, 0, 1), (), num)
        s.text(x0, 275, t['east'], size=15)
    return s


def table(t, num):
    s = Sheet(700, 385)
    for x0, r in ((180, .1), (520, .4)):
        m = Map(s, x0, 180, 240)
        m.field(-.5, -.5, .5, .5, '#e9d3ae', 1, INK, 2)
        k = r / sqrt(2)
        for sign in (1, -1):
            x, y = m(sign * k, sign * k)
            s.line(*m(0, 0), x, y, INK, 1.2, '5 4')
            s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="15" fill="{mix(SNOW, BLUE, .4)}" stroke="{INK}" stroke-width="1.8"/>')
            # the table turns against the clock, and the speed is r times the turning speed
            d = 1.3 * k
            s.arrow(x, y, *m(sign * k - sign * d, sign * k + sign * d), ORANGE, 3)
        s.dot(*m(0, 0), INK, 4.5)
        s.text(x0, 364, t['r'].format(num(r)), bold=True)
    return s


def squares(t, num):
    s = Sheet(700, 320)
    x0, y0, u, v = 130, 260, 1050, 130
    curve = [(x0 + u * .44 * k / 50, y0 - v * cans(.44 * k / 50)) for k in range(51)]
    for r in (.1, .2, .3, .4):
        x, y = x0 + u * r, y0 - v * cans(r)
        s.rect(x - 24, y, 48, y0 - y, BLUE, INK, 1.4, opacity=.35)
        s.text(x - 30, y - 8, num(cans(r)), BLUE, at='end', bold=True)
        s.text(x, y0 + 21, num(r), GREY, size=14)
    s.curve(curve, ORANGE, 2.4)
    s.arrow(x0, y0, x0 + u * .44 + 40, y0, INK, 1.7)
    s.arrow(x0, y0, x0, 26, INK, 1.7)
    s.text(x0 + 12, 34, t['share'] + ', 10r²', at='start', size=15)
    s.text(x0 + u * .22, 307, t['dist'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((chest, strips, logs, lid, table, squares, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
