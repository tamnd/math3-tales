"""The pictures of T1 1.4."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import ROOTS15, UNITS15, days


def place(cx, cy, r, k, n):
    """Place k of n on a circle: 0 at the top, then clockwise."""
    a = 2 * pi * k / n
    return cx + r * sin(a), cy - r * cos(a)


def dial(s, cx, cy, r, n, at, colour):
    """A dial with n places and its hand on place at."""
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2.4"/>')
    for k in range(n):
        s.line(*place(cx, cy, r - 7, k, n), *place(cx, cy, r, k, n), INK, 1.6)
        x, y = place(cx, cy, r - (19 if r > 50 else 15), k, n)
        s.text(x, y + 6, k, colour if k == at else INK, bold=k == at, size=16)
    s.arrow(cx, cy, *place(cx, cy, r - (31 if r > 50 else 25), at, n), colour, 3.4, head=9 if r > 50 else 7)
    s.dot(cx, cy, INK, 4)


TEXT = {
    'en': dict(t1='The dials above the kitchen door', d3='3 places', d4='4 places', both='on both: day 11', t2='The walk of the days', second='place on the dial of {}', first='on the dial of',
               t3='Two helpers', day='day', plus='plus', eq='35 = 11 + 2 · 12', t4='Dials with 4 and 6 places', never='never visited', visited='visited once in 12 days',
               t5='The guest book', again='all four together: 420 days', t6='Everything goes dial by dial', unit='unit', root='square is 1',
               t7='The road of this tale', road=[('Two lists', 'one day in both'), ('Table of 12 cells', 'each cell once'), ('Helpers', 'the day by adding'), ('Common divisor', 'some cells stay empty'),
                                                 ('Four dials', '420 days'), ('Products too', 'units, squares')]),
    'vi': dict(t1='Hai mặt số trên cửa bếp', d3='3 vạch', d4='4 vạch', both='có ở cả hai: ngày 11', t2='Các ngày đi qua bảng', second='vị trí trên mặt số {} vạch', first='mặt số',
               t3='Hai ngày trợ giúp', day='ngày', plus='cộng', eq='35 = 11 + 2 · 12', t4='Hai mặt số 4 vạch và 6 vạch', never='không ngày nào ghé', visited='có một ngày ghé',
               t5='Cuốn sổ ghi tên khách', again='cả bốn gộp lại: 420 ngày', t6='Mọi thứ đi riêng từng mặt số', unit='khả nghịch', root='bình phương bằng 1',
               t7='Con đường của truyện này', road=[('Hai danh sách', 'một ngày có ở cả hai'), ('Bảng 12 ô', 'mỗi ô đúng một ngày'), ('Ngày trợ giúp', 'cộng lại ra ngày cần tìm'), ('Có ước chung', 'có ô bỏ trống'),
                                                    ('Bốn mặt số', '420 ngày'), ('Cả phép nhân', 'khả nghịch, bình phương')]),
}


def grid(s, x0, y0, w, h, m, n, t, look):
    """The table of the dials m and n. look(a, b) gives (words, fill, opacity, colour, bold)."""
    s.text(x0 + n * w / 2, y0 - 34, t['second'].format(n), size=15)
    for b in range(n):
        s.text(x0 + w * b + w / 2, y0 - 10, b, bold=True, size=16)
    s.text(x0 - 34, y0 + m * h / 2 - 8, t['first'], at='end', size=15)
    s.text(x0 - 34, y0 + m * h / 2 + 12, {'on the dial of': f'{m}'}.get(t['first'], f'{m} vạch'), at='end', size=15)
    for a in range(m):
        s.text(x0 - 16, y0 + h * a + h / 2 + 6, a, bold=True, size=16)
        for b in range(n):
            words, fill, op, colour, bold = look(a, b)
            s.rect(x0 + w * b, y0 + h * a, w, h, fill, INK, 1.3, 0, op)
            if words != '':
                s.text(x0 + w * b + w / 2, y0 + h * a + h / 2 + 6, words, colour, bold=bold)


def draw(lang, t, num):
    s = Sheet(700, 250)
    dial(s, 110, 105, 76, 3, 2, BLUE)
    dial(s, 590, 105, 76, 4, 3, ORANGE)
    s.text(110, 212, t['d3'], size=15)
    s.text(590, 212, t['d4'], size=15)
    for i, d in enumerate((2, 5, 8, 11)):
        s.cell(212 + 36 * i, 50, 34, 34, d, BLUE, .85 if d == 11 else .16, '#fff' if d == 11 else INK, d == 11)
    for i, d in enumerate((3, 7, 11)):
        s.cell(392 + 36 * i - 36, 124, 34, 34, d, ORANGE, .95 if d == 11 else .2, '#fff' if d == 11 else INK, d == 11)
    s.arrow(337, 88, 430, 120, INK, 2)
    s.text(350, 212, t['both'], bold=True)
    s.save('01', lang, t['t1'])

    g = days(3, 4)
    s = Sheet(700, 268)
    x0, y0, w, h = 200, 62, 84, 62
    grid(s, x0, y0, w, h, 3, 4, t, lambda a, b: ('', ORANGE if g[a][b][0] == 11 else SAND, .3 if g[a][b][0] == 11 else 1, INK, False))
    for d in range(12):
        x, y = x0 + w * (d % 4) + w / 2, y0 + h * (d % 3) + h / 2
        s.text(x, y + 6, d, bold=True, size=19)
        if d < 11:
            out = d % 4 == 3 or d % 3 == 2
            s.arrow(x + 18, y + 13, x + w / 2 + (14 if out else 8), y + h / 2 + (11 if out else 6), INK if out else BLUE, 2.8 if out else 2, head=8)
    s.save('02', lang, t['t2'])

    s = Sheet(700, 232)
    for x, mul, d in ((40, 2, 4), (276, 3, 9)):
        s.text(x - 14, 98, f'{mul} ×', bold=True, size=20)
        dial(s, x + 50, 92, 40, 3, d % 3, BLUE)
        dial(s, x + 136, 92, 40, 4, d % 4, ORANGE)
        s.text(x + 93, 30, f'{t["day"]} {d}', bold=True)
    s.text(234, 98, '+', bold=True, size=22)
    s.text(470, 98, '=', bold=True, size=22)
    dial(s, 530, 92, 40, 3, 2, BLUE)
    dial(s, 616, 92, 40, 4, 3, ORANGE)
    s.text(573, 30, f'{t["day"]} 11', bold=True)
    s.text(350, 180, '2 · 4 + 3 · 9 = 35', bold=True, size=18)
    s.text(350, 210, t['eq'], size=16)
    s.save('03', lang, t['t3'])

    k = days(4, 6)
    s = Sheet(700, 320)
    grid(s, 150, 62, 56, 46, 4, 6, t, lambda a, b: ((k[a][b][0], ORANGE if k[a][b][0] == 11 else SAND, .35 if k[a][b][0] == 11 else 1, INK, True) if k[a][b] else ('×', '#fff', 1, GREY, False)))
    s.ring(150 + 56 * 2.5, 62 + 46 * 1.5, 17, 17, ORANGE, 3, dash=None)
    s.rect(516, 92, 34, 30, SAND, INK, 1.3)
    s.text(533, 113, 0, bold=True)
    s.text(516, 144, t['visited'], at='start', size=14)
    s.rect(516, 176, 34, 30, '#fff', INK, 1.3)
    s.text(533, 197, '×', GREY)
    s.text(516, 228, t['never'], at='start', size=14)
    s.text(318, 286, '0 → 1 → 2 → ... → 11 → 0', GREY, size=15)
    s.save('04', lang, t['t4'])

    s = Sheet(700, 230)
    for i, (n, at) in enumerate(((3, 2), (4, 1), (5, 0), (7, 6))):
        dial(s, 100 + 167 * i, 92, 70, n, at, (BLUE, ORANGE)[i % 2])
    s.text(350, 206, t['again'], bold=True)
    s.save('05', lang, t['t5'])

    f = days(3, 5)
    s = Sheet(700, 250)
    x0, y0, w, h = 160, 62, 62, 54
    grid(s, x0, y0, w, h, 3, 5, t, lambda a, b: (f[a][b][0], BLUE if f[a][b][0] in UNITS15 else '#fff', .22 if f[a][b][0] in UNITS15 else 1, INK, f[a][b][0] in UNITS15))
    for r in ROOTS15:
        s.ring(x0 + w * (r % 5) + w / 2, y0 + h * (r % 3) + h / 2, 18, 18, ORANGE, 3, dash=None)
    s.rect(508, 92, 34, 30, BLUE, INK, 1.3, opacity=.22)
    s.text(554, 113, t['unit'], at='start', size=15)
    s.ring(525, 164, 17, 17, ORANGE, 3, dash=None)
    s.text(554, 169, t['root'], at='start', size=15)
    s.save('06', lang, t['t6'])

    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('07', lang, t['t7'])


both(draw, TEXT)
