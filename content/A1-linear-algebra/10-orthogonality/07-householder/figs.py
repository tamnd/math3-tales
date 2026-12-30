"""The nine pictures of A1 10.7: a boy in a glass, a signpost and a staircase of zeros."""
from math import atan2, cos, degrees, hypot, radians, sin

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import FIRST, POST, RIGHT, SECOND, WRONG, A, fractions, mirror, mirrored, straightened, worst

GREEN, RED, GLASS = '#398d76', '#a65d5d', '#6fa3b8'
TEXT = {
    'en': dict(
        pair='({}, {})', glass='mirror', up='stays', at='turned round', tower='tower', image='tower in the mirror', once='once', twice='twice', road='road', normal='normal v = (−1, 2)',
        nail='nail', post='signpost x = (3, 4)', target='y = (5, 0)', v='v = x − y', middle='middle (4, 2)', garden='to the garden', broom='to the cupboard', near='near mirror', far='far mirror', now='(5, 0.2)', level='level',
        start='A', m1='after mirror 1', m2='after mirror 2: R', shadows='measured on the bar as it came', mirrors='mirrors', less='less than 1°', exact='90°',
        steps=[('Mirror', 'turns one direction'), ('Take off twice', 'to the glass, behind it'), ('v = x − y', 'the wanted mirror'), ('Far side', 'add, not subtract'), ('Next mirror', 'spares what is ready'), ('Triangle R', 'A = QR')],
        titles=['Oliver before the mirror. Arrows upwards stay the same, arrows towards the glass are turned round',
                'The tower goes along the normal to the pebble on the mirror and as far again behind it',
                'Three tilts of a mirror send the signpost to three places on one circle',
                'The difference of (3, 4) and (5, 0) is the normal, and the mirror passes through the middle (4, 2)',
                'Two mirrors at a right angle send the signpost to (5, 0) and to (−5, 0)',
                'The near mirror lies level and sends (5, 0.2) to (5, −0.2). The far mirror stands upright and sends it to (−5, 0)',
                'The matrix A, the matrix after the first mirror and the triangle after the second mirror',
                'The two worst of eight new bars: almost on top of each other, and at a right angle',
                'Six steps: mirror, take off twice, the difference, the far side, the next mirror, the triangle']),
    'vi': dict(
        pair='({}; {})', glass='gương', up='ở yên', at='quay ngược', tower='tháp', image='tháp trong gương', once='lần một', twice='lần hai', road='con đường', normal='pháp tuyến v = (−1; 2)',
        nail='đinh', post='tấm biển x = (3; 4)', target='y = (5; 0)', v='v = x − y', middle='điểm giữa (4; 2)', garden='ra vườn', broom='vào tủ', near='gương gần', far='gương xa', now='(5; 0,2)', level='nằm ngang',
        start='A', m1='sau gương 1', m2='sau gương 2: R', shadows='đo trên thanh lúc mới đưa tới', mirrors='dùng gương', less='chưa tới 1°', exact='90°',
        steps=[('Gương', 'quay ngược một hướng'), ('Bớt đi hai lần', 'tới gương, ra sau gương'), ('v = x − y', 'tấm gương cần tìm'), ('Phía xa', 'cộng thay vì trừ'), ('Gương tiếp theo', 'không đụng chỗ đã xong'), ('Tam giác R', 'A = QR')],
        titles=['Oliver trước gương. Mũi tên chỉ lên thì ở yên, mũi tên chỉ vào gương thì quay ngược',
                'Ngọn tháp đi theo pháp tuyến tới viên sỏi trên gương, rồi ra sau gương một quãng bằng thế',
                'Ba độ ngả của gương đưa tấm biển tới ba chỗ trên một đường tròn',
                'Hiệu của (3; 4) và (5; 0) là pháp tuyến, gương đi qua điểm giữa (4; 2)',
                'Hai tấm gương vuông góc đưa tấm biển tới (5; 0) và (−5; 0)',
                'Gương gần nằm ngang, đưa (5; 0,2) tới (5; −0,2). Gương xa đứng thẳng, đưa tới (−5; 0)',
                'Ma trận A, ma trận sau gương thứ nhất và tam giác sau gương thứ hai',
                'Hai thanh lệch nhất trong tám thanh mới: gần như chập vào nhau, và vuông góc',
                'Sáu bước: gương, bớt đi hai lần, lấy hiệu, phía xa, gương tiếp theo, tam giác']),
}


def plan(x0, y0, u):
    return lambda p: (x0 + u * float(p[0]), y0 - u * float(p[1]))


def pane(s, a, b):
    """A mirror from a to b on the sheet."""
    s.line(*a, *b, GLASS, 9)
    s.line(*a, *b, '#d7e8ee', 4)


def corner(s, p, q, r, m=13):
    a, b = hypot(q[0] - p[0], q[1] - p[1]), hypot(r[0] - p[0], r[1] - p[1])
    u, v = (m * (q[0] - p[0]) / a, m * (q[1] - p[1]) / a), (m * (r[0] - p[0]) / b, m * (r[1] - p[1]) / b)
    s.poly([(p[0] + u[0], p[1] + u[1]), (p[0] + u[0] + v[0], p[1] + u[1] + v[1]), (p[0] + v[0], p[1] + v[1])], stroke=INK, width=1.8, closed=False)


def boy(t, num):
    s = Sheet(700, 330)
    s.rect(352, 20, 336, 270, fill='#eaf3f6')
    pane(s, (350, 16), (350, 292))
    s.text(350, 318, t['glass'], '#3d7186', size=16, bold=True)
    s.add(person('oliver', 180, 290, 1.6, look=1, arm=0), person('oliver', 520, 290, 1.6, look=-1, arm=0))
    for x in (90, 610):
        s.arrow(x, 150, x, 60, GREEN, 4)
        s.text(x, 176, t['up'], GREEN, size=16, bold=True)
    s.arrow(240, 100, 335, 100, RED, 4)
    s.arrow(460, 100, 365, 100, RED, 4)
    s.text(286, 82, t['at'], RED, size=16, bold=True)
    s.text(414, 82, t['at'], RED, size=16, bold=True)
    return s


def through(t, num):
    s = Sheet(700, 400)
    p = plan(70, 340, 100)
    o, x, y, m, v = p((0, 0)), p((4, 3)), p((4.8, 1.4)), p((4.4, 2.2)), p((-.5, 1))
    pane(s, o, p((6, 3)))
    s.text(p((5.75, 2.3))[0], p((5.75, 2.3))[1], t['glass'], '#3d7186', at='middle', size=16, bold=True)
    s.arrow(*o, *x, INK, 3)
    s.arrow(*o, *y, GREY, 3, '8 5')
    s.arrow(*x, *m, RED, 4)
    s.arrow(*m, *y, RED, 4)
    s.arrow(*o, *v, ORANGE, 3.5)
    corner(s, m, x, p((6, 3)))
    corner(s, o, v, m)
    s.dot(*m, '#ffffff', 7)
    s.ring(*m, 7, colour=INK, width=2, dash='')
    s.dot(*x, INK, 6)
    s.dot(*y, GREY, 6)
    pair = t['pair'].format
    s.text(x[0] - 12, x[1] - 14, f"{t['tower']} {pair(4, 3)}", at='end', size=17, bold=True)
    s.text(y[0] + 10, y[1] + 56, f"{t['image']} {pair(num(4.8), num(1.4))}", '#555', size=17, bold=True)
    s.text((x[0] + m[0]) / 2 + 14, (x[1] + m[1]) / 2, t['once'], RED, at='start', size=16, bold=True)
    s.text((y[0] + m[0]) / 2 + 14, (y[1] + m[1]) / 2 + 8, t['twice'], RED, at='start', size=16, bold=True)
    s.text(v[0] + 14, v[1] - 6, t['normal'], ORANGE, at='start', size=16, bold=True)
    return s


def trying(t, num):
    s = Sheet(700, 480)
    p = plan(320, 262, 41)
    o, x = p((0, 0)), p(POST)
    s.ring(*o, 205, colour=GREY, width=1.5)
    for deg, colour, n, d in ((5, GREEN, 1, (18, 10)), (70, ORANGE, 2, (-16, -8)), (41, RED, 3, (18, 0))):
        a = radians(deg)
        y = p(mirror((-sin(a), cos(a)), POST))
        c, k = 222 * cos(a), 222 * sin(a)
        s.line(o[0] - c * .2, o[1] + k * .2, o[0] + c, o[1] - k, colour, 2.5, '9 6')
        s.arrow(*o, *y, colour, 4)
        s.text(o[0] + c * 1.05 + 4, o[1] - k * 1.05 + 5, f"{t['glass']} {n}", colour, at='start' if deg < 60 else 'middle', size=16, bold=True)
        s.text(y[0] + d[0], y[1] + d[1], str(n), colour, size=18, bold=True)
    s.arrow(*o, *x, INK, 5)
    s.text(x[0] + 10, x[1] - 8, t['pair'].format(3, 4), at='start', size=17, bold=True)
    s.dot(*o, INK, 6)
    s.text(o[0] - 52, o[1] - 14, t['nail'], at='end', size=16)
    return s


def middle(t, num):
    s = Sheet(700, 390)
    p = plan(90, 340, 68)
    o, x, y, m = p((0, 0)), p(POST), p((5, 0)), p((4, 2))
    a = degrees(atan2(4, 3))
    s.arc(*o, 340, 0, a, PALE, 2)
    pane(s, o, p((6.6, 3.3)))
    s.arrow(*y, *x, RED, 3.5)
    s.arrow(*o, *x, INK, 5)
    s.arrow(*o, *y, GREEN, 5)
    corner(s, m, x, p((6, 3)))
    s.dot(*m, ORANGE, 7)
    s.dot(*o, INK, 6)
    s.text(x[0] + 6, x[1] - 16, t['post'], size=17, bold=True)
    s.text(y[0] + 14, y[1] + 6, t['target'], GREEN, at='start', size=17, bold=True)
    s.text(p((3.55, 3.1))[0] + 12, p((3.55, 3.1))[1], t['v'], RED, at='start', size=17, bold=True)
    s.text(m[0] + 18, m[1] + 22, t['middle'], ORANGE, at='start', size=16, bold=True)
    s.text(p((6.3, 3.5))[0], p((6.3, 3.5))[1] - 14, t['glass'], '#3d7186', size=16, bold=True)
    return s


def two(t, num):
    s = Sheet(700, 430)
    p = plan(350, 290, 56)
    o, x = p((0, 0)), p(POST)
    s.arc(*o, 280, 0, 180, PALE, 2)
    pane(s, p((-3, -1.5)), p((5.4, 2.7)))
    pane(s, p((-2.3, 4.6)), p((.9, -1.8)))
    corner(s, o, p((-1, 2)), p((-2, -1)), 20)
    s.line(*x, *p((5, 0)), GREEN, 2, '6 6')
    s.line(*x, *p((-5, 0)), RED, 2, '6 6')
    s.arrow(*o, *p((5, 0)), GREEN, 5)
    s.arrow(*o, *p((-5, 0)), RED, 5)
    s.arrow(*o, *x, INK, 5)
    s.dot(*o, INK, 6)
    pair = t['pair'].format
    s.text(x[0] + 6, x[1] - 14, pair(3, 4), size=17, bold=True)
    s.text(p((5, 0))[0], p((5, 0))[1] + 28, pair(5, 0), GREEN, size=17, bold=True)
    s.text(p((5, 0))[0], p((5, 0))[1] + 50, t['garden'], GREEN, size=16)
    s.text(p((-5, 0))[0], p((-5, 0))[1] + 28, pair('−5', 0), RED, size=17, bold=True)
    s.text(p((-5, 0))[0], p((-5, 0))[1] + 50, t['broom'], RED, size=16)
    e, f = p((5.4, 2.7)), p((-2.3, 4.6))
    s.text(e[0] - 6, e[1] - 16, f"v = {pair('−2', 4)}", '#3d7186', size=16, bold=True)
    s.text(f[0] - 14, f[1] + 12, f"v = {pair(8, 4)}", '#3d7186', at='end', size=16, bold=True)
    return s


def level(t, num):
    s = Sheet(700, 470)
    u, k = 46, 460
    for y0, end, name, colour in ((125, (5, -.2), t['near'], RED), (365, (-5, 0), t['far'], GREEN)):
        s.line(60, y0, 640, y0, GREY, 1.5, '6 5')
        if end[1]:                                 # the normal is (0, 0.2): the mirror lies along the level line
            pane(s, (120, y0), (580, y0))
        else:                                      # the normal is (10, 0.2): the mirror is upright
            pane(s, (350, y0 - 105), (350, y0 + 85))
        s.arrow(350, y0, 350 + 5 * u, y0 - .2 * k, INK, 4)
        s.arrow(350, y0, 350 + end[0] * u, y0 - end[1] * k, colour, 4)
        s.dot(350, y0, INK, 5)
        s.text(592, y0 - .2 * k + 4, t['now'], at='start', size=16, bold=True)
        if end[1]:
            s.text(592, y0 + .2 * k + 6, t['pair'].format(5, num(-.2)), colour, at='start', size=16, bold=True)
        else:
            s.text(120, y0 - 14, t['pair'].format('−5', 0), colour, size=16, bold=True)
        if end[1]:
            s.text(130, y0 - 16, name, '#3d7186', at='start', size=17, bold=True)
        else:
            s.text(336, y0 - 84, name, '#3d7186', at='end', size=17, bold=True)
        s.text(60, y0 + 24, t['level'], '#666', at='start', size=15)
    s.line(30, 245, 670, 245, PALE, 1.5)
    return s


def stairs(t, num):
    s = Sheet(700, 250)

    def show(v):
        return str(v).replace('-', '−')

    def paint(done):
        return lambda i, j: ('#ffffff', 0) if (i > j and j < done) else (BLUE, .2) if (j < done or i < done) else ('#e0a63a', .32)
    for x0, m, done, name in ((26, A, 0, t['start']), (262, FIRST, 1, t['m1']), (498, SECOND, 3, t['m2'])):
        s.matrix(x0, 60, [[show(v) for v in row] for row in m], w=54, h=44, fill=paint(done))
        s.text(x0 + 88, 32, name, size=17, bold=True)
    for x, words in ((230, 'H₁'), (466, 'H₂')):
        s.arrow(x - 16, 130, x + 20, 130, GREY, 3)
        s.text(x + 2, 112, words, size=17, bold=True)
    return s


def bars(t, num):
    s = Sheet(700, 330)
    assert worst(straightened(fractions(8))) < 1 and round(worst(mirrored(fractions(8))), 6) == 90
    for x0, deg, name, words, colour in ((80, 0, t['shadows'], t['less'], RED), (440, 90, t['mirrors'], t['exact'], GREEN)):
        for a, tone in ((0, '#9fbfe0'), (max(deg, 1), '#d9bd8c')):
            c, k = 190 * cos(radians(a)), 190 * sin(radians(a))
            n = (6 * sin(radians(a)), 6 * cos(radians(a)))
            up = 6 if a == 1 else 0
            s.poly([(x0 + n[0], 270 + n[1] - 2 * up), (x0 + c + n[0], 270 - k + n[1] - 2 * up), (x0 + c - n[0], 270 - k - n[1] - 2 * up), (x0 - n[0], 270 - n[1] - 2 * up)], fill=tone, stroke=INK, width=1.5)
        if deg:
            corner(s, (x0, 270), (x0 + 100, 270), (x0, 100), 26)
        s.text(x0 + 100, 34, name, size=17, bold=True)
        s.text(x0 + 100, 220, words, colour, size=20, bold=True)
    s.line(380, 20, 380, 310, PALE, 1.5)
    return s


def way(t, num):
    s = Sheet(700, 215)
    s.road(t['steps'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((boy, through, trying, middle, two, level, stairs, bars, way), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


assert mirror(RIGHT, POST) == (5, 0) and mirror(WRONG, POST) == (-5, 0)
both(draw, TEXT)
