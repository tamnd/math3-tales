"""The pictures of N2 3.5: the walk by numbers, three sticks on a flat bend, the sticks on the stairs and on the map, the circles of the tips, the account, and the road."""
from math import cos, hypot, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Plane, Sheet, both
from sums import C, R, sticks

TEXT = {
    'en': dict(meadow='the meadow from above', stairs='the stairs', start='start and end', begin='start', end='after one round', bend='0.16 in each metre', round='39.3 metres', up='31.4 metres, 18.8 up',
               names=['first', 'second', 'third'], eye='the third points at you', map='the map', side='the tower',
               tips=['first: radius 0.8', 'second: radius 1', 'third: radius 0.6'], gives=['along the path', 'into the bend', 'square to both'],
               takes=['first', 'second', 'third'], m='m', steps=[('three sticks', 'they travel along'), ('two numbers', 'bend κ and torsion τ'), ('one path', 'the whole shape')],
               titles=['A flat circle and the stairs, both with the bend number 0.16', 'The three sticks at three places of a flat path', 'The three sticks on the stairs and on the map',
                       'The circles of the tips of the three sticks', 'What the sticks give to each other in one metre', 'The road of the section']),
    'vi': dict(meadow='bãi cỏ nhìn từ trên', stairs='cầu thang', start='xuất phát và về đích', begin='xuất phát', end='sau một vòng', bend='0,16 trong mỗi mét', round='39,3 mét', up='31,4 mét, lên cao 18,8',
               names=['thứ nhất', 'thứ hai', 'thứ ba'], eye='que thứ ba chỉ vào bạn', map='bản đồ', side='tòa tháp',
               tips=['thứ nhất: bán kính 0,8', 'thứ hai: bán kính 1', 'thứ ba: bán kính 0,6'], gives=['theo con đường', 'về phía rẽ', 'vuông góc với cả hai'],
               takes=['thứ nhất', 'thứ hai', 'thứ ba'], m='m', steps=[('ba chiếc que', 'đi dọc con đường'), ('hai con số', 'số cong κ, độ xoắn τ'), ('một con đường', 'cả hình dạng')],
               titles=['Một đường tròn phẳng và cầu thang, cùng số cong 0,16', 'Ba chiếc que ở ba chỗ trên một con đường phẳng', 'Ba chiếc que trên cầu thang và trên bản đồ',
                       'Vòng tròn của ba đầu que', 'Các que cho nhau bao nhiêu trong một mét', 'Con đường của bài']),
}
COLOURS = (BLUE, ORANGE, INK)
TILT = .3  # how far a step to the north goes up on the page


def tower(s, x0, y0, u, turns=1.0):
    """The round tower with the stairs; returns the function that puts a place (x, y, z) on the page."""
    page = lambda x, y, z: (x0 + u * x, y0 - u * z - TILT * u * y)
    half, top = R * u, y0 - (2 * pi * C * turns + 1.5) * u
    s.rect(x0 - half, top, 2 * half, y0 - top, SAND)
    s.line(x0 - half, top, x0 - half, y0, GREY, 1.2)
    s.line(x0 + half, top, x0 + half, y0, GREY, 1.2)
    s.ring(x0, y0, half, half * TILT, GREY, 1.2, '')
    s.ring(x0, top, half, half * TILT, GREY, 1.2, '')
    place = lambda a: page(R * cos(a), R * sin(a), C * a)
    back = [place(k * pi / 40) for k in range(41)]
    for j in range(0, 40, 4):
        s.curve(back[j:j + 3], GREY, 2)
    s.curve([place(pi + k * pi / 40) for k in range(round(40 * (2 * turns - 1)) + 1)], GREY, 4)
    return page


def walk(t, num):
    s = Sheet(700, 390)
    p = Plane(200, 185, 19)
    r = 6.25
    s.curve([p(r * cos(k * pi / 60), r * sin(k * pi / 60)) for k in range(121)], BLUE, 3)
    for k in range(0, 39, 3):
        a = k / r
        x, y = p(r * cos(a), r * sin(a))
        s.arrow(x, y, x - 30 * sin(a), y - 30 * cos(a), ORANGE, 2.5)
    s.line(*p(0, 0), *p(-r * .7071, -r * .7071), GREY, 1.2, '5 4')
    s.dot(*p(0, 0), GREY, 4)
    s.text(p(0, 0)[0] - 52, p(0, 0)[1] + 20, num(6.25, 2) + ' ' + t['m'], at='end', size=15)
    s.dot(*p(r, 0), INK, 7)
    s.text(p(r, 0)[0] - 14, p(r, 0)[1] - 14, t['start'], at='end', size=15)
    s.text(200, 345, t['meadow'], bold=True)
    s.text(200, 372, t['round'], size=15)
    page = tower(s, 530, 305, 11.5)
    s.dot(*page(4, 0, 0), INK, 7)
    s.dot(*page(4, 0, 6 * pi), INK, 7)
    s.text(590, 310, t['begin'], at='start', size=15)
    s.text(590, page(4, 0, 6 * pi)[1] + 5, t['end'], at='start', size=14)
    s.text(530, 345, t['stairs'], bold=True)
    s.text(530, 372, t['up'], size=15)
    return s


def flat(t, num):
    s = Sheet(700, 330)
    p = Plane(300, 285, 190)
    s.curve([p(k / 50, (k / 50) ** 2) for k in range(-56, 57)], GREY, 5)
    for v in (-.5, 0, .5):
        w = hypot(1, 2 * v)
        x, y = p(v, v * v)
        s.arrow(x, y, x + 92 / w, y - 92 * 2 * v / w, BLUE, 4.5)
        s.arrow(x, y, x - 92 * 2 * v / w, y - 92 / w, ORANGE, 4.5)
        s.ring(x, y, 11, colour=INK, width=3, dash='')
        s.dot(x, y, INK, 4.5)
    s.text(400, 304, t['names'][0], at='start', size=15)
    s.text(300, 165, t['names'][1], size=15)
    s.ring(560, 250, 11, colour=INK, width=3, dash='')
    s.dot(560, 250, INK, 4.5)
    s.text(560, 285, t['eye'], size=15)
    return s


def climb(t, num):
    s = Sheet(700, 430)
    u = 16
    page = tower(s, 170, 385, u)
    p = Plane(510, 190, 30)
    s.curve([p(R * cos(k * pi / 60), R * sin(k * pi / 60)) for k in range(121)], GREY, 4)
    s.dot(*p(0, 0), GREY, 4)
    for name, a in (('A', 5 * pi / 4), ('B', 7 * pi / 4)):
        x, y, z = R * cos(a), R * sin(a), C * a
        for j, (v, colour) in enumerate(zip(sticks(5 * a), COLOURS, strict=True), 1):
            s.arrow(*page(x, y, z), *page(x + 3.6 * v[0], y + 3.6 * v[1], z + 3.6 * v[2]), colour, 4)
            aside = 13 if (name, j) == ('A', 1) else 0  # so that the 1 does not lie on the stairs
            s.text(page(x + 4.5 * v[0], 0, 0)[0] - aside, page(0, y + 4.5 * v[1], z + 4.5 * v[2])[1] + 5 - aside, j, size=15, bold=True)
            q = p(x + 2.6 * v[0], y + 2.6 * v[1])
            s.arrow(*p(x, y), *q, colour, 4)
            s.text(p(x + 3.2 * v[0], 0)[0], p(0, y + 3.2 * v[1])[1] + 5, j, size=15, bold=True)
        s.dot(*page(x, y, z), INK, 6)
        s.dot(*p(x, y), INK, 6)
        s.text(p(1.2 * x, 0)[0], p(0, 1.2 * y)[1] + 5, name, bold=True)
        s.text(page(x, y, z)[0] + 14, page(x, y, z)[1] + 20, name, bold=True)
    s.text(510, 364, t['map'], bold=True)
    for k, (name, colour) in enumerate(zip(t['names'], COLOURS, strict=True)):
        s.arrow(330 + 124 * k, 400, 358 + 124 * k, 400, colour, 4)
        s.text(364 + 124 * k, 405, f'{k + 1}: {name}', at='start', size=15)
    s.text(170, 421, t['side'], bold=True)
    return s


def tips(t, num):
    s = Sheet(700, 275)
    u = 92
    for k, (radius, colour, name) in enumerate(zip((.8, 1, .6), COLOURS, t['tips'], strict=True)):
        x, y = 120 + 230 * k, 115
        s.ring(x, y, u, colour=PALE, width=1.5, dash='')
        s.ring(x, y, u * radius, colour=colour, width=3.5, dash='')
        v = sticks(0)[k]
        s.arrow(x, y, x + u * v[0], y - u * v[1], colour, 4)
        # the sense: one more tip one eighth of a round later
        a, b = sticks(5 * .75)[k], sticks(5 * 1.05)[k]
        s.arrow(x + u * a[0], y - u * a[1], x + u * b[0], y - u * b[1], INK, 2.5, head=17)
        s.dot(x + u * v[0], y - u * v[1], INK, 6)
        s.text(x, 240, name, bold=True, size=15)
        s.text(x, 263, num((.16, .2, .12)[k], 2) + ' ' + t['m'], size=15)
    return s


def account(t, num):
    s = Sheet(700, 150)
    for k, (name, role, colour) in enumerate(zip(t['takes'], t['gives'], COLOURS, strict=True)):
        x = 15 + 255 * k
        s.rect(x, 35, 160, 80, '#ffffff', colour, 3, 8)
        s.text(x + 80, 68, name, bold=True)
        s.text(x + 80, 94, role, size=14)
    for k, (right, left) in enumerate((('κ', '−κ'), ('τ', '−τ'))):
        x = 175 + 255 * k
        s.arrow(x + 89, 58, x + 6, 58, INK, 2.5)
        s.arrow(x + 6, 94, x + 89, 94, INK, 2.5)
        for y, letter in ((46, right), (118, left)):
            # thin and slanted letters with feet, so that kappa and tau do not look like K and T
            s.add(f'<text x="{x + 47}" y="{y}" fill="{INK}" text-anchor="middle" font-size="22" font-style="italic" font-family="Times New Roman, Times, serif">{letter}</text>')
    return s


def road(t, num):
    s = Sheet(700, 96)
    s.road(t['steps'])
    return s


PICTURES = [walk, flat, climb, tips, account, road]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
