"""The four pictures of the workshop of N2 Chapter 7: the cards for the valley, an egg tray, a crisp with a skewer, and four places with the same two numbers."""
import runpy
from math import cos, pi, sin
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import AGAIN, CARDS

land = runpy.run_path(str(Path(__file__).parent.with_name('01-ext-critical') / 'land.py'))
LINE, WOOD, CRISP = '#c9a27c', '#a9743a', '#e3b54f'
TEXT = {
    'en': dict(
        well='the well', start='start', stride='stride', map='the map', space='from the south', cup='cup', saddle='pass', peak='peak',
        way=['along', 'across', 'slanted'], touch=['lies on both ends', 'lies on the middle', 'lies on it all along'], skewer='skewer', same='Each arrow is (225, 225).', who=['Here one reads', '225 to the east', 'and 225 to the north.'], x='km east',
        titles=['The long valley with the start at (4, 1), and five cards with the strides 0.05, 0.1, 0.2, 0.5 and 1',
                'An egg tray for six eggs, as a map with cups, passes and peaks and from the side',
                'A crisp like a saddle with a skewer in three directions, and below each the cut along the skewer',
                'The map of the hut with four places that have the same arrow']),
    'vi': dict(
        well='giếng', start='xuất phát', stride='hệ số', map='bản đồ', space='nhìn từ phía nam', cup='hõm', saddle='đèo', peak='chóp',
        way=['theo chiều dọc', 'theo chiều ngang', 'đặt chéo'], touch=['tựa vào hai đầu', 'chỉ chạm ở giữa', 'nằm sát suốt chiều dài'], skewer='que', same='Mũi tên nào cũng là (225; 225).', who=['Ở đây đọc được', '225 về phía đông', 'và 225 về phía bắc.'], x='km về đông',
        titles=['Thung lũng dài với chỗ xuất phát (4; 1), và năm tấm thẻ ghi các hệ số bước 0,05; 0,1; 0,2; 0,5 và 1',
                'Vỉ sáu quả trứng, trên bản đồ có hõm, đèo và chóp, và nhìn từ bên cạnh',
                'Miếng khoai tây hình yên ngựa với que xiên theo ba hướng, bên dưới là mặt cắt dọc theo que',
                'Bản đồ quanh nhà gỗ với bốn nơi có cùng một mũi tên']),
}


def cards(t, num):
    s = Sheet(700, 360)
    q = Sheet().plane(110, 145, 122, xs=(0, 0), ys=(0, 0), grid=False, numbers=False)
    for z in (1, 4, 9, 16, 25):
        for chain in land['contour'](lambda x, y: x * x + 10 * y * y, z + 1e-9, (-.75, 4.7, -1.1, 1.1), 90):
            s.curve([q(*c) for c in [*chain[::2], chain[-1]]], LINE, 1.6)
    s.dot(*q(0, 0), INK, 7)
    s.rect(q(0, 0)[0] - 36, q(0, 0)[1] + 11, 72, 20, '#fff', r=4, opacity=.85)
    s.text(q(0, 0)[0], q(0, 0)[1] + 27, t['well'], size=15)
    s.dot(*q(4, 1), ORANGE, 8)
    s.rect(q(4, 1)[0] + 12, q(4, 1)[1] - 13, 72, 20, '#fff', r=4, opacity=.85)
    s.text(q(4, 1)[0] + 14, q(4, 1)[1] + 3, t['start'], at='start', size=15, bold=True)
    for k, c in enumerate(CARDS):
        x = 40 + 128 * k
        s.rect(x, 292, 108, 54, SAND, INK, r=8)
        s.text(x + 54, 312, t['stride'], GREY, size=14)
        s.text(x + 54, 335, num(float(c)), size=19, bold=True)
    return s


def eggs(x, y):
    """Cups at whole numbers, peaks half a step beside them in both directions."""
    return -.5 * (cos(2 * pi * x) + cos(2 * pi * y))


def mark(s, kind, x, y):
    if kind == 'cup':
        s.ring(x, y, 11, colour=BLUE, width=3.5, dash='')
    elif kind == 'pass':
        s.line(x - 7, y - 7, x + 7, y + 7, INK, 3)
        s.line(x - 7, y + 7, x + 7, y - 7, INK, 3)
    else:
        s.poly([(x, y - 11), (x + 10, y + 8), (x - 10, y + 8)], ORANGE)


def tray(t, num):
    s = Sheet(700, 330)
    s.text(170, 26, t['map'], bold=True)
    s.text(510, 26, t['space'], bold=True)
    box = (-.5, 2.5, -.5, 1.5)
    q = Sheet().plane(70, 215, 100, xs=(0, 0), ys=(0, 0), grid=False, numbers=False)
    for z in (-.8, -.5, -.2, .2, .5, .8):
        for chain in land['contour'](eggs, z + 1e-6, box, 120):
            s.curve([q(*c) for c in [*chain[::2], chain[-1]]], land['tone']((z + 1) / 2, .2), 1.5)
    s.rect(*q(-.5, 1.5), 300, 200, stroke=GREY)
    for i in range(3):
        for j in range(2):
            mark(s, 'cup', *q(i, j))
            if i < 2:
                mark(s, 'pass', *q(i + .5, j))
            if j < 1:
                mark(s, 'pass', *q(i, j + .5))
            if i < 2 and j < 1:
                mark(s, 'peak', *q(i + .5, j + .5))
    sp = land['Space'](420, 222, 82, 34, -24, 40)
    sp.surface(s, eggs, box, 48, -1, 1, edge='#b9b2a2')
    for k, (kind, word) in enumerate((('cup', t['cup']), ('pass', t['saddle']), ('peak', t['peak']))):
        x = 190 + 130 * k
        mark(s, kind, x, 304)
        s.text(x + 18, 309, word, at='start', size=15)
    return s


def crisp(t, num):
    s = Sheet(700, 360)
    for k, (word, touch) in enumerate(zip(t['way'], t['touch'], strict=True)):
        cx, u = 120 + 230 * k, (0, pi / 2, pi / 4)[k]
        s.text(cx, 26, word, bold=True)
        sp = land['dish'](s, lambda x, y: x * x - y * y, cx, 125, 72, 40, -1, 1, turn=-28, tilt=34)
        rim = 1.12
        if k == 0:
            ends = (-rim, 1.02), (rim, 1.02)
        else:
            ends = (-rim, .03), (rim, .03)
        s.line(*sp(ends[0][0] * cos(u), ends[0][0] * sin(u), ends[0][1]), *sp(ends[1][0] * cos(u), ends[1][0] * sin(u), ends[1][1]), WOOD, 5)
        c = cos(2 * u)

        def p(r, z, cx=cx):
            return cx + 76 * r, 268 - 34 * z
        pts = [p(r / 20, c * (r / 20) ** 2) for r in range(-20, 21)]
        s.curve(pts, CRISP, 6)
        up = 5.5 / 34
        s.line(*p(-rim, ends[0][1] + up - .02), *p(rim, ends[1][1] + up - .02), WOOD, 5)
        for r in ((-1, 1), (0,), (-1, -.5, 0, .5, 1))[k]:
            z = 1 if k == 0 else 0
            s.dot(*sp(r * cos(u), r * sin(u), z + .03), INK, 4.5)
            s.dot(p(r, 0)[0], p(0, z + up / 2)[1], INK, 4.5)
        s.text(cx, 336, touch, size=15)
    return s


def door(t, num):
    s = Sheet(700, 370)
    q = Sheet().plane(190, 170, 72, xs=(0, 0), ys=(0, 0), grid=False, numbers=False)

    def h(x, y):
        return 1200 + 100 * (3 * x - x ** 3 + 3 * y - y ** 3)
    land['lines'](s, h, [900, 1000, 1100, 1200 + 1e-6, 1300, 1400, 1500], q, (-2, 2, -2, 2), 800, 1600, width=1.5)
    for v in range(-2, 3):
        s.text(q(v, 0)[0], 334, num(v), GREY, size=14)
        s.text(34, q(0, v)[1] + 5, num(v), GREY, at='end', size=14)
    s.rect(*q(-2, 2), 288, 288, stroke=GREY)
    s.text(190, 360, t['x'], size=15)
    for x, y in AGAIN:
        s.arrow(*q(x, y), *q(x + .5, y + .5), BLUE, 4)
        s.dot(*q(x, y), ORANGE, 6)
    for k, word in enumerate(t['who']):
        s.text(390, 130 + 26 * k, word, at='start', size=16)
    s.text(390, 222, t['same'], BLUE, at='start', size=16, bold=True)
    return s


def draw(lang, t, num):
    for k, picture in enumerate((cards, tray, crisp, door)):
        picture(t, num).save(f'0{k + 1}', lang, t['titles'][k])


both(draw, TEXT)
