"""The six pictures of N2 8.2, calculated from the plan and the walks in sums.py."""
from math import cos, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import OTHERS, PATH, POINT, RULER, STEPS, plan

GREEN = '#398d76'
TEXT = {
    'en': dict(
        stove='stove', table='table', window='window', floor='the floor, 6 m by 4 m', paper='the plan, 3 m by 2 m', east='east', north='north',
        alice='Alice', oliver='Oliver', cat='Euclid', never='8.06 metres', walk='walk', rest='all the others',
        ruler='the finger never rests', hole='the goal is a hole', disc='nobody leaves the disc', big='radius r', small='at most L · r', move='at most (1 − L) · r',
        road=[('Halve lengths', 'factor L below 1'), ('At most one', 'd = d/2 gives d = 0'), ('Short walks', '1 + 1/2 + 1/4 + … = 2'),
              ('A goal', 'no gap in the floor'), ('It is fixed', 'p and its drawing are one'), ('A test', 'the centre moves little')],
        titles=['A floor with stove, table and window, and on it a plan with the same things, half as large and turned by a quarter',
                'A path with straight walks from the corner (0, 0), which turns round the cross at (3, 2) and comes nearer',
                'Three paths from three starts, which all run to the cross at (3, 2)',
                'Bars end to end: 4.03, 2.02, 1.01, 0.50 and so on, up to the mark 8.06',
                'Three pictures: arcs on a ruler which become shorter, dots that run to a hole, a small disc in a large one',
                'Six steps: halve lengths, at most one, short walks, a goal, it is fixed, a test']),
    'vi': dict(
        stove='bếp lò', table='bàn', window='cửa sổ', floor='sàn nhà, 6 m × 4 m', paper='bản vẽ, 3 m × 2 m', east='đông', north='bắc',
        alice='Alice', oliver='Oliver', cat='Euclid', never='8,06 mét', walk='lượt', rest='mọi lượt khác',
        ruler='ngón tay không bao giờ nghỉ', hole='đích là một lỗ thủng', disc='không ai ra khỏi hình tròn', big='bán kính r', small='nhiều nhất L · r', move='nhiều nhất (1 − L) · r',
        road=[('Chia đôi độ dài', 'hệ số L nhỏ hơn 1'), ('Nhiều nhất một', 'd = d/2 thì d = 0'), ('Lượt đi ngắn dần', '1 + 1/2 + 1/4 + … = 2'),
              ('Một cái đích', 'sàn không có kẽ hở'), ('Đích bất động', 'hai chỗ trùng nhau'), ('Cách kiểm tra', 'tâm dời đi ít')],
        titles=['Sàn nhà có bếp lò, bàn và cửa sổ, trên đó là bản vẽ cùng những thứ ấy, nhỏ bằng nửa và quay một phần tư vòng',
                'Đường đi gồm những đoạn thẳng từ góc (0; 0), vòng quanh dấu thập ở (3; 2) và tiến lại gần',
                'Ba đường đi từ ba chỗ xuất phát, đều chạy về dấu thập ở (3; 2)',
                'Các thanh nối đuôi nhau: 4,03, 2,02, 1,01, 0,50 và cứ thế, đến vạch 8,06',
                'Ba hình: những cung ngắn dần trên thước, những chấm chạy về lỗ thủng, hình tròn nhỏ trong hình tròn lớn',
                'Sáu bước: chia đôi độ dài, nhiều nhất một, lượt đi ngắn dần, một cái đích, đích bất động, cách kiểm tra']),
}


def cross(s, x, y, colour=ORANGE, r=9, width=4):
    s.line(x - r, y - r, x + r, y + r, colour, width)
    s.line(x - r, y + r, x + r, y - r, colour, width)


def room(s, unit=92, x0=74, y0=396, t=None, paper=.55):
    """The floor and the plan on it. It returns the place on the sheet of a spot of the floor."""
    def p(x, y):
        return x0 + float(x) * unit, y0 - float(y) * unit
    s.poly([p(0, 0), p(6, 0), p(6, 4), p(0, 4)], '#f1e6d2', INK, 4)
    for k in range(1, 8):
        s.line(*p(0, k / 2), *p(6, k / 2), '#e2d3b8', 1)
    things = {'stove': ((.2, 2.6), (1.5, 3.7), '#d98c7c'), 'table': ((.4, .35), (1.8, 1.35), '#a9c5a0'), 'window': ((2, 3.86), (4.4, 4), '#9cc3e8')}

    def furniture(q, scale):
        for name, ((a, b), (c, d), colour) in things.items():
            s.poly([q(a, b), q(c, b), q(c, d), q(a, d)], colour, INK, 1.5)
            if name == 'stove':
                for dx, dy in ((.4, .3), (.9, .3), (.4, .8), (.9, .8)):
                    s.ring(*q(a + dx, b + dy), .16 * unit * scale, colour=INK, dash='', width=1.2)
    if t:
        furniture(p, 1)
    s.poly([p(*plan(x, y)) for x, y in ((0, 0), (6, 0), (6, 4), (0, 4))], '#fff', BLUE, 2, .93 if t else paper)
    if t:
        furniture(lambda x, y: p(*plan(x, y)), .5)
        s.text(p(.85, 0)[0], p(0, 2.36)[1], t['stove'], size=15)
        s.text(p(1.1, 0)[0], p(0, .09)[1], t['table'], size=15)
        s.text(p(5.1, 0)[0], p(0, 3.72)[1], t['window'], size=15)
    for i in range(7):
        s.text(p(i, 0)[0], y0 + 22, i, GREY, size=14)
    for j in range(1, 5):
        s.text(x0 - 12, p(0, j)[1] + 5, j, GREY, at='end', size=14)
    return p


def floor(t, num):
    s = Sheet(700, 430)
    p = room(s, t=t)
    for (a, b) in ((0, 0), (6, 0), (6, 4), (0, 4)):
        c, d = plan(a, b)
        s.dot(*p(c, d), BLUE, 3)
    s.add(kit.person('oliver', p(2.43, 0)[0], p(0, .95)[1], .62, 1))
    s.text(74, 18, t['floor'], at='start', bold=True)
    s.text(p(4.08, 0)[0], p(0, .17)[1], t['paper'], at='middle', size=15)
    return s


def route(s, p, path, colour, n, width=2.5):
    for a, b in zip(path[:n], path[1:n + 1], strict=False):
        s.arrow(*p(*a), *p(*b), colour, width, head=11)
    for a in path[:n]:
        s.dot(*p(*a), colour, 5)


def walks(t, num):
    s = Sheet(700, 430)
    p = room(s, paper=.6)
    cross(s, *p(*POINT))
    route(s, p, PATH, INK, 5)
    semi = ', ' if t['alice'] and t['east'] == 'east' else '; '
    for i, (dx, dy, at) in enumerate(((12, -10, 'start'), (8, 24, 'start'), (16, -12, 'end'), (20, -16, 'end'))):
        x, y = PATH[i]
        s.text(p(x, y)[0] + dx, p(x, y)[1] + dy, f'({num(float(x))}{semi}{num(float(y), 3) if i == 3 else num(float(y))})', at=at, size=15)
    s.text(p(3, 2)[0] + 14, p(3, 2)[1] + 30, f'(3{semi}2)', at='start', bold=True)
    return s


def starts(t, num):
    s = Sheet(700, 430)
    p = room(s, paper=.6)
    cross(s, *p(*POINT))
    for path, colour in ((PATH, INK), (OTHERS[0], BLUE), (OTHERS[1], GREEN)):
        route(s, p, path, colour, 4)
    s.text(p(0, 0)[0] + 14, p(0, 0)[1] - 24, t['alice'], at='start', bold=True)
    s.text(p(6, 0)[0] - 36, p(0, 0)[1] - 18, t['oliver'], at='end', bold=True)
    s.text(p(5, 4)[0] + 12, p(0, 4)[1] + 24, t['cat'], at='start', bold=True)
    return s


def bars(t, num):
    s = Sheet(700, 170)
    x, unit, y = 30, 78, 60
    shades = [BLUE, ORANGE]
    for i, w in enumerate(STEPS[:9]):
        s.rect(x, y, w * unit, 46, shades[i % 2], '#fff', 1, opacity=.55)
        if i < 4:
            s.text(x + w * unit / 2, y + 29, num(w, 2), size=16 if i < 3 else 14, bold=True)
        if i < 3:
            s.text(x + w * unit / 2, y - 12, f'{t["walk"]} {i + 1}', size=15)
        x += w * unit
    end = 30 + 2 * STEPS[0] * unit
    s.line(end, 34, end, 124, INK, 2.5)
    s.text(end, 24, t['never'], at='end', bold=True)
    s.size(30, 138, end, 138)
    return s


def fails(t, num):
    s = Sheet(700, 290)
    # the ruler
    x0, unit, y = 18, 52, 170
    s.rect(x0 - 8, y, 224, 34, '#f0dfae', INK, 1.5, 3)
    for k in range(1, 5):
        s.line(x0 + unit * k - 40, y, x0 + unit * k - 40, y + 10, INK, 1.5)
        s.text(x0 + unit * k - 40, y + 27, k, size=14)
    for a, b in zip(RULER[:8], RULER[1:9], strict=False):
        a, b = (x0 + unit * float(v) - 40 for v in (a, b))
        h = (b - a) * .9
        s.path(f'M{a:.1f} {y - 3}Q{(a + b) / 2:.1f} {y - 3 - 2 * h:.1f} {b:.1f} {y - 3}', stroke=BLUE, width=2.5)
        s.dot(a, y - 3, BLUE, 3.5)
    for k in range(3):
        s.dot(x0 + 196 + 8 * k, y - 4, BLUE, 2)
    s.text(122, 256, t['ruler'], size=15, bold=True)
    # the hole
    s.rect(270, 60, 164, 166, '#f1e6d2', INK, 2)
    cx, cy, u = 322, 146, 120

    def p(x, y):
        return cx + (float(x) - 3) * u, cy - (float(y) - 2) * u
    for a, b in zip(PATH[2:7], PATH[3:8], strict=False):
        s.arrow(*p(*a), *p(*b), INK, 1.8, head=8)
        s.dot(*p(*a), INK, 3.5)
    s.add(f'<circle cx="{cx}" cy="{cy}" r="5" fill="#fff" stroke="{ORANGE}" stroke-width="3"/>')
    s.text(352, 256, t['hole'], size=15, bold=True)
    # the disc
    cx, cy, r = 578, 142, 96
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{SAND}" stroke="{INK}" stroke-width="2"/>')
    a = .5
    gx, gy = cx + r * .44 * cos(a), cy - r * .44 * sin(a)
    s.add(f'<circle cx="{gx:.1f}" cy="{gy:.1f}" r="{r / 2}" fill="{BLUE}" fill-opacity=".25" stroke="{BLUE}" stroke-width="2"/>')
    s.arrow(cx, cy, gx, gy, ORANGE, 3)
    s.dot(cx, cy, INK, 4)
    s.text(cx - 6, cy + 20, 'c', italic=True)
    s.text(gx + 14, gy - 8, 'g(c)', italic=True)
    s.line(cx, cy, cx + r * cos(2.4), cy - r * sin(2.4), GREY, 1.5)
    s.text(cx - 44, cy - 52, 'r', italic=True)
    s.text(cx, 256, t['disc'], size=15, bold=True)
    s.text(cx, 278, t['move'], size=14)
    return s


def chart(t, num):
    s = Sheet(700, 214)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    for i, picture in enumerate((floor, walks, starts, bars, fails, chart)):
        picture(t, num).save(f'{i + 1:02}', lang, t['titles'][i])


both(draw, TEXT)
