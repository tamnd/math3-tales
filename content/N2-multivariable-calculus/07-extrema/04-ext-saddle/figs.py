"""The six pictures of N2 7.4: twins, a saddle for a monkey, and the bent way behind the stable."""
import runpy
from math import cos, pi, sin
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import hollow, horse, monkey, stable, through

land = runpy.run_path(str(Path(__file__).parent.with_name('01-ext-critical') / 'land.py'))
dish, disc = land['dish'], land['disc']
TEXT = {
    'en': dict(
        zero='height 0', ns='the walk north and south', e='E', n='N', w='W', s='S', horse='for a rider', monkey='for a monkey', leg='leg', tail='tail', down='legs and tail, three ways down', names=['E', '60°', '120°', 'W', '240°', '300°', 'E'], x='100 m east', y='100 m north', mule='the way of the mule', below='below 0', above='above 0',
        along='along', bent='y = 1½x²', metres='height (m)', axis='x in 100 m',
        road=[('D = 0', 'the bends are silent'), ('Look at all places', 'in a small circle'), ('a hollow', 'no place is lower'), ('a top', 'no place is higher'), ('a saddle point', 'some higher, some lower')], care=['Straight ways', 'do not prove a hollow'],
        titles=['Two grounds with the same bends in the middle. One is a hollow, the other has two ways down', 'The saddle for a monkey in space and as a map with three parts up and three parts down', 'The heights on a circle: the saddle for a rider has two dips, the saddle for a monkey has three',
                'The map behind the stable: between two parabolas the ground is below 0, and three slanted lines enter this strip near the door', 'Heights along two straight lines and along the bent way', 'If the test is silent, one looks at all places in a small circle. Three answers are possible: a hollow, a top or a saddle point']),
    'vi': dict(
        zero='độ cao 0', ns='lối đi từ nam lên bắc', e='Đ', n='B', w='T', s='N', horse='cho người cưỡi', monkey='cho khỉ', leg='chân', tail='đuôi', down='chân và đuôi, ba lối xuống', names=['Đ', '60°', '120°', 'T', '240°', '300°', 'Đ'], x='100 m về đông', y='100 m về bắc', mule='lối con la đi', below='thấp hơn 0', above='cao hơn 0',
        along='theo', bent='y = 1½x²', metres='độ cao (m)', axis='x, tính bằng 100 m',
        road=[('D = 0', 'các độ cong im lặng'), ('Xem mọi chỗ', 'trong một vòng tròn nhỏ'), ('chỗ trũng', 'không đâu thấp hơn'), ('đỉnh', 'không đâu cao hơn'), ('điểm yên ngựa', 'có chỗ cao, có chỗ thấp')], care=['Chỉ đi thẳng', 'chưa đủ để nói là chỗ trũng'],
        titles=['Hai mặt đất có cùng độ cong ở giữa. Một bên là chỗ trũng, bên kia có hai lối xuống', 'Cái yên cho khỉ trong không gian và trên bản đồ, có ba phần cao và ba phần thấp', 'Độ cao trên đường tròn: yên cho người có hai chỗ lõm, yên cho khỉ có ba',
                'Bản đồ sau chuồng la: giữa hai parabol đất thấp hơn 0, và ba đường xiên bước vào dải đất ấy ở gần cửa', 'Độ cao dọc theo hai đường thẳng và dọc theo lối cong', 'Khi phép thử im lặng, ta xem mọi chỗ trong một vòng tròn nhỏ. Có ba câu trả lời: chỗ trũng, đỉnh hoặc điểm yên ngựa']),
}


def twins(t, num, lang):
    s = Sheet(700, 440)
    for cx, f, name in ((190, hollow, 'x² + y⁴'), (510, through, 'x² − y⁴')):
        s.text(cx, 30, name, bold=True)
        sp = dish(s, f, cx, 138, 92, 46, -1, 1, tilt=42)
        s.curve([sp(0, k / 20, f(0, k / 20)) for k in range(-20, 21)], INK, 3.5)
        s.dot(*sp(0, 0, 0), INK, 5)
        disc(s, f, cx, 335, 74, 1, [-.6, -.3, -.1, -.01, 0, .01, .1, .3, .6, .9] if f is through else [.01, .1, .3, .6, .9], 0, GREY)
        s.line(cx, 261, cx, 409, INK, 3)
        s.dot(cx, 335, INK, 5)
        for a, b in ((.6, 0), (-.6, 0), (0, .8), (0, -.8)):
            s.rect(cx + 74 * a - 8, 335 - 74 * b - 9, 16, 18, '#fff', r=4, opacity=.85)
            s.text(cx + 74 * a, 335 - 74 * b + 6, '+' if f(a, b) > 0 else '−', bold=True, size=18)
        s.text(cx + 84, 340, t['e'], GREY, at='start', size=14)
        s.text(cx, 254, t['n'], GREY, size=14)
    s.line(170, 424, 200, 424, INK, 3.5)
    s.text(208, 429, t['ns'], at='start', size=15)
    s.line(440, 424, 470, 424, GREY, 1.8)
    s.text(478, 429, t['zero'], at='start', size=15)
    s.save('01', lang, t['titles'][0])


def seat(t, num, lang):
    s = Sheet(700, 355)
    sp = dish(s, monkey, 185, 165, 118, 52, -1, 1, turn=-14, tilt=50, n=24)
    for u, key in ((pi / 3, 'leg'), (pi, 'tail'), (5 * pi / 3, 'leg')):
        a, b = cos(u), sin(u)
        s.curve([sp(k / 20 * a, k / 20 * b, monkey(k / 20 * a, k / 20 * b)) for k in range(21)], INK, 2.5)
        c, d = sp(a * 1.1, b * 1.1, -1)
        s.text(c, d + (-6 if b > .1 else 5 if a < -.9 else 18), t[key], bold=True, size=15, at='end' if a < -.9 else 'start')
    cx, cy, r = 520, 165, 115
    disc(s, monkey, cx, cy, r, 1, [-.7, -.4, -.15, -.03, 0, .03, .15, .4, .7], 0, GREY)
    for u in (pi / 3, pi, 5 * pi / 3):
        s.line(cx, cy, cx + r * cos(u), cy - r * sin(u), INK, 2.5)
    s.line(150, 340, 180, 340, INK, 2.5)
    s.text(188, 345, t['down'], at='start', size=15)
    s.line(460, 340, 490, 340, GREY, 1.8)
    s.text(498, 345, t['zero'], at='start', size=15)
    for k in range(6):
        u = k * pi / 3
        a, b = cx + .78 * r * cos(u), cy - .78 * r * sin(u)
        s.rect(a - 9, b - 10, 18, 20, '#fff', r=4, opacity=.9)
        s.text(a, b + 6, '−' if k % 2 else '+', bold=True, size=18)
        a, b = cx + 1.14 * r * cos(u), cy - 1.14 * r * sin(u)
        word = {1: t['leg'], 3: t['tail'], 5: t['leg']}.get(k, t['e'] if k == 0 else '')
        s.text(a, b + 6, word, INK if k else GREY, bold=bool(k), size=15 if k else 14, at='end' if k == 3 else 'start' if k == 0 else 'middle')
    s.save('02', lang, t['titles'][1])


def ring(t, num, lang):
    s = Sheet(700, 310)
    for cy, f, key in ((95, horse, 'horse'), (225, monkey, 'monkey')):
        s.text(24, cy + 5, t[key], at='start', bold=True, size=15)

        def q(u, z, cy=cy):
            return 190 + 480 * u / (2 * pi), cy - 42 * z
        for z in (-1, 0, 1):
            s.line(*q(0, z), *q(2 * pi, z), GREY if z == 0 else PALE, 1.2)
            s.text(180, q(0, z)[1] + 5, num(z), GREY, at='end', size=14)
        last = []
        for k in range(361):
            u = k * pi / 180
            v = f(cos(u), sin(u))
            last.append((q(u, v), v))
        piece, up = [], True
        for place, v in last:
            if piece and (v > 0) != up:
                s.curve([*piece, place], ORANGE if up else BLUE, 3.2)
                piece = []
            piece.append(place)
            up = v > 0
        s.curve(piece, ORANGE if up else BLUE, 3.2)
        for k, name in enumerate(t['names']):
            s.line(*q(k * pi / 3, -1), *q(k * pi / 3, 1), PALE, 1)
            if f is monkey:
                s.text(q(k * pi / 3, 0)[0], 294, name, GREY, size=14)
    s.save('03', lang, t['titles'][2])


def stall(t, num, lang):
    s = Sheet(700, 400)
    q = Sheet().plane(260, 300, 210, xs=(0, 0), ys=(0, 0), grid=False, numbers=False)
    top, xs = 1.2, [k / 50 for k in range(-50, 51)]
    low = [(x, x * x) for x in xs]
    high = [(x, 2 * x * x) for x in xs if 2 * x * x <= top]
    edge = (top / 2) ** .5
    s.poly([q(*c) for c in [*low, (1, top), (edge, top), *high[::-1], (-edge, top), (-1, top)]], BLUE, opacity=.16)
    s.curve([q(*c) for c in low], INK, 2)
    s.curve([q(*c) for c in [(-edge, top), *high, (edge, top)]], INK, 2)
    for v in (-1, -.5, .5, 1):
        s.text(q(v, 0)[0], 338 + 8, num(v), GREY, size=14)
    s.line(*q(-1, 0), *q(1, 0), GREY, 1.5)
    s.line(*q(0, -.15), *q(0, top), GREY, 1.5)
    for v in (.5, 1):
        s.line(*q(-1, v), *q(-.97, v), GREY, 1.5)
        s.text(q(-1, 0)[0] - 10, q(0, v)[1] + 5, num(v), GREY, at='end', size=14)
    s.text(q(-1, 0)[0] - 10, q(0, 0)[1] + 5, '0', GREY, at='end', size=14)
    s.rect(*q(-1, top), 420, (top + .15) * 210, stroke=GREY)
    for m in (1, .5, .2):
        s.line(*q(-.15 / m if m > .15 else -1, -.15), *q(1, m), ORANGE, 2, '7 5')
    way = [(k / 50, 1.5 * (k / 50) ** 2) for k in range(44)]
    s.curve([q(*c) for c in way], BLUE, 4)
    s.arrow(*q(.86, 1.5 * .86 ** 2), *q(.885, 1.5 * .885 ** 2), BLUE, 4, head=14)
    for m in (1, .5, .2):
        s.dot(*q(m / 2, m * m / 2), '#fff', 7)
        s.dot(*q(m / 2, m * m / 2), ORANGE, 5)
    s.dot(*q(0, 0), INK, 6)
    s.text(260, 374, t['x'], size=15)
    s.text(20, 32, t['y'], at='start', size=15)
    x = 500
    for y, colour, dash, words in ((110, BLUE, '', t['mule']), (145, ORANGE, '7 5', 'y = x,  y = ½x,  y = ⅕x'.replace('½x', num(.5) + 'x').replace('⅕x', num(.2) + 'x').replace(',  ', ';  ' if lang == 'vi' else ',  '))):
        s.line(x, y - 5, x + 26, y - 5, colour, 3.5 if not dash else 2, dash)
        s.text(x + 34, y, words, at='start', size=14)
    s.rect(x, 165, 26, 18, BLUE, GREY, opacity=.16)
    s.text(x + 34, 180, t['below'], at='start', size=14)
    s.rect(x, 198, 26, 18, '#fff', GREY)
    s.text(x + 34, 213, t['above'], at='start', size=14)
    s.save('04', lang, t['titles'][3])


def cuts(t, num, lang):
    s = Sheet(700, 310)
    for k, (name, f) in enumerate((('y = x', lambda x: stable(x, x)), ('y = ' + num(.5) + 'x', lambda x: stable(x, x / 2)), (t['bent'], lambda x: stable(x, 1.5 * x * x)))):
        cx = 135 + 225 * k
        q = Sheet().plane(cx, 190, 150, xs=(0, 0), ys=(0, 0), unit_y=22, grid=False, numbers=False)
        s.text(cx, 30, t['along'] + ' ' + name, bold=True)
        s.line(*q(-.6, 0), *q(.6, 0), GREY, 1.5)
        s.line(*q(0, -2.5), *q(0, 6), GREY, 1.5)
        for x in (-.5, .5):
            s.line(q(x, 0)[0], 186, q(x, 0)[0], 194, GREY, 1.5)
            s.text(q(x, 0)[0], 190 + (22 if k < 2 else -12), num(x), GREY, size=14)
        for z in (-2, 2, 4):
            s.line(cx - 4, q(0, z)[1], cx + 4, q(0, z)[1], GREY, 1.5)
            s.text(cx + (8 if k < 2 else -10), q(0, z)[1] + 5, num(z), GREY, at='start' if k < 2 else 'end', size=14)
        pts = [(x / 200, 100 * f(x / 200)) for x in range(-110, 101 if k < 2 else 111)]
        pts = [p for p in pts if -2.6 < p[1] < 5.6]
        s.curve([q(*p) for p in pts], BLUE if k == 2 else ORANGE, 3.5)
        s.dot(*q(0, 0), INK, 5)
    s.text(350, 292, t['axis'], size=15)
    s.text(20, 62, t['metres'], at='start', size=14)
    s.save('05', lang, t['titles'][4])


def choice(t, num, lang):
    """From the silent test to three possible answers."""
    s = Sheet(700, 250)
    for (title, line), x, y, w in zip(t['road'], (12, 243, 12, 243, 474), (14, 14, 166, 166, 166), (176, 214, 214, 214, 214), strict=True):
        s.rect(x, y, w, 68, SAND, INK, r=9)
        a, b = ((title, True), (line, False))[::1 if y < 100 else -1]
        s.text(x + w / 2, y + 28, a[0], bold=a[1], size=16 if a[1] else 14)
        s.text(x + w / 2, y + 51, b[0], bold=b[1], size=16 if b[1] else 14)
    s.arrow(192, 48, 239, 48, INK, 2)
    for a, b in ((300, 125), (350, 350), (400, 575)):
        s.arrow(a, 86, b, 162, INK, 2)
    s.text(575, 45, t['care'][0], size=15)
    s.text(575, 66, t['care'][1], size=15)
    s.save('06', lang, t['titles'][5])


def draw(lang, t, num):
    twins(t, num, lang)
    seat(t, num, lang)
    ring(t, num, lang)
    stall(t, num, lang)
    cuts(t, num, lang)
    choice(t, num, lang)


both(draw, TEXT)
