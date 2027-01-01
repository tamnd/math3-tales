"""The pictures of N2 3.3: one path with two timetables, metres against minutes, the stairs of the tower rolled flat, three clocks, and the metre marks."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Plane, Sheet, both
from sums import FAST, METRES, MINUTES, SLOW, C, R, mark

TEXT = {
    'en': dict(perhaps='Perhaps, minutes', post='the post, minutes', to='to', metres='metres', minutes='minutes', slow='Perhaps', fast='the post',
               places=['station', 'bent pine', 'white rock', 'gate', 'spring'], up='6π up', round='8π round', stairs='10π of stairs', map='seen from above',
               clocks=['t = u', 't = 2u', 't = −u'], tangent='tangent line', even='equal steps of x', metre='equal steps of the path', m='m',
               steps=[('hours', 'the walk of a walker'), ('metres', 'add up the speed'), ('speed 1', 'only the shape is left')],
               titles=['One path and the minutes of two mules', 'Metres walked against minutes for two mules', 'The stairs round the tower and the same stairs rolled out flat',
                       'Three clocks and their arrows at one place', 'Marks at equal steps of x and marks at each metre', 'The road of the section']),
    'vi': dict(perhaps='Perhaps, phút thứ', post='xe thư, phút thứ', to='đến', metres='mét', minutes='phút', slow='Perhaps', fast='xe thư',
               places=['nhà ga', 'cây thông cong', 'tảng đá trắng', 'cánh cổng', 'mạch nước'], up='lên 6π', round='vòng 8π', stairs='10π cầu thang', map='nhìn từ trên',
               clocks=['t = u', 't = 2u', 't = −u'], tangent='tiếp tuyến', even='bước x bằng nhau', metre='bước trên đường bằng nhau', m='m',
               steps=[('giờ', 'chuyến đi của ai đó'), ('mét', 'cộng tốc độ lại'), ('tốc độ 1', 'chỉ còn hình dạng')],
               titles=['Một con đường và số phút của hai con la', 'Số mét đã đi theo số phút của hai con la', 'Cầu thang quanh tháp và cầu thang ấy trải phẳng',
                       'Ba đồng hồ và các mũi tên tại một chỗ', 'Mốc theo bước x bằng nhau và mốc theo từng mét', 'Con đường của bài']),
}


def one_path(t, num):
    s = Sheet(700, 290)
    # the bent line is made of four arcs of 60 degrees with the same length, so the posts stand at equal pieces
    r = 135
    half = r * sin(pi / 6)
    points, posts = [], []
    for k in range(4):
        cx, up = 75 + half * (2 * k + 1), 1 if k % 2 == 0 else -1
        cy = 150 + up * r * cos(pi / 6)
        for j in range(31):
            a = -pi / 6 + j * pi / 90
            points.append((cx + r * sin(a), cy - up * r * cos(a)))
        posts.append((75 + 2 * half * k, 150))
    posts.append((75 + 8 * half, 150))
    s.curve(points, BLUE, 4)
    slow = ['0', f'10 {t["to"]} 20', '30', f'40 {t["to"]} 50', '60']
    for k, ((x, y), m) in enumerate(zip(posts, METRES, strict=True)):
        s.line(x, y - 34, x, y + 34, GREY, 1.2, '4 4')
        s.dot(x, y, ORANGE, 6)
        s.text(x, 82, slow[k], bold=True)
        s.text(x, 105, f'{m} {t["m"]}', size=14)
        s.text(x, 212, num(m / FAST), bold=True)
        s.text(x, 268, t['places'][k], size=15)
    s.text(30, 44, t['perhaps'], at='start', bold=True)
    s.text(30, 240, t['post'], at='start', bold=True)
    return s


def timetable(t, num):
    s = Sheet(700, 350)
    p = Plane(90, 300, 8.6, .42)
    for m in METRES[1:]:
        s.line(*p(0, m), *p(62, m), PALE, 1)
        s.text(80, p(0, m)[1] + 5, m, at='end', size=15)
    for m in MINUTES:
        s.text(p(m, 0)[0], 322, m, size=15)
    s.arrow(90, 300, 650, 300, GREY, 1.5, head=8)
    s.arrow(90, 300, 90, 22, GREY, 1.5, head=8)
    s.curve([p(m, d) for m, d in zip(MINUTES, SLOW, strict=True)], BLUE, 4)
    s.line(*p(0, 0), *p(600 / FAST, 600), ORANGE, 4)
    s.text(102, 24, t['metres'], at='start', size=15)
    s.text(660, 322, t['minutes'], size=15)
    s.text(p(11, 0)[0] - 10, p(0, 480)[1], t['fast'], at='end', bold=True)
    s.text(p(36, 0)[0] + 12, p(0, 360)[1] + 12, t['slow'], at='start', bold=True)
    return s


def tower(t, num):
    s = Sheet(700, 400)
    u = 13.5  # one metre
    x0, y0 = 90, 350
    half = R * u
    point = lambda a: (x0 + half * cos(a), y0 - C * a * u * 1.0 - half * .28 * sin(a))
    top = y0 - 7.1 * C * u
    s.rect(x0 - half, top, 2 * half, y0 - top, SAND)
    s.line(x0 - half, top, x0 - half, y0, GREY, 1.5)
    s.line(x0 + half, top, x0 + half, y0, GREY, 1.5)
    s.ring(x0, y0, half, half * .28, GREY, 1.5, '')
    s.ring(x0, top, half, half * .28, GREY, 1.5, '')
    # the eye looks from the south, so the half with sin < 0 is in front
    back = [point(k * pi / 40) for k in range(41)]
    for j in range(0, 40, 4):
        s.curve(back[j:j + 3], BLUE, 3)
    s.curve([point(pi + k * pi / 40) for k in range(41)], BLUE, 3.5)
    s.dot(*point(0), INK, 6)
    s.dot(*point(2 * pi), ORANGE, 6)
    # the map
    s.ring(225, 330, 36, colour=BLUE, width=3, dash='')
    s.dot(261, 330, INK, 5)
    s.text(225, 388, t['map'], size=14)
    # the wall rolled flat, one metre has the same size
    x1, x2, h = 325, 325 + 8 * pi * u, 6 * pi * u
    s.poly([(x1, y0 - 20), (x2, y0 - 20), (x2, y0 - 20 - h)], fill=SAND)
    s.line(x1, y0 - 20, x2, y0 - 20, GREY, 2)
    s.line(x2, y0 - 20, x2, y0 - 20 - h, GREY, 2)
    s.line(x1, y0 - 20, x2, y0 - 20 - h, BLUE, 4)
    s.dot(x1, y0 - 20, INK, 6)
    s.dot(x2, y0 - 20 - h, ORANGE, 6)
    s.text((x1 + x2) / 2, y0 + 6, t['round'])
    s.text(x2 - 10, y0 - 40, t['up'], at='end')
    s.text((x1 + x2) / 2 - 14, y0 - 30 - h / 2, t['stairs'], at='end', bold=True)
    return s


def clocks(t, num):
    s = Sheet(700, 260)
    for k, (rate, name) in enumerate(zip((1, 2, -1), t['clocks'], strict=True)):
        x, y = 105 + 235 * k, 130
        s.curve([(x + 75 * sin(a / 30) * 1.0, y - 75 * sin(a / 30) * .8 + 26 * (a / 30) ** 2) for a in range(-34, 20)], BLUE, 3)
        d = .8
        s.line(x - 72, y + 72 * d, x + 92, y - 92 * d, GREY, 1.5, '6 5')
        s.arrow(x, y, x + 42 * rate, y - 42 * d * rate, ORANGE, 4.5)
        s.dot(x, y, INK, 6)
        s.text(x, 246, name, bold=True)
    s.text(180, 48, t['tangent'], size=14)
    return s


def marks(t, num):
    s = Sheet(700, 400)
    for x0, places, name in ((60, (0, .5, 1, 1.5, 2), t['even']), (400, (0, *(mark(k) for k in (1, 2, 3, 4))), t['metre'])):
        p = Plane(x0, 345, 76)
        s.arrow(x0 - 20, 345, x0 + 190, 345, GREY, 1.5, head=8)
        s.arrow(x0, 345, x0, 20, GREY, 1.5, head=8)
        s.text(x0 + 200, 350, 'x', at='start', size=15)
        s.text(x0 - 10, 26, 'y', at='end', size=15)
        for k in (1, 2):
            s.text(p(k, 0)[0], 365, k, size=14)
        s.curve([p(k / 40, (k / 40) ** 2) for k in range(82)], BLUE, 3)
        for k, v in enumerate(places):
            x, y = p(v, v * v)
            if x0 < 100:
                s.line(x, 345, x, y, GREY, 1, '4 4')
            s.dot(x, y, ORANGE, 6)
            if k and x0 > 100:
                s.text(x + 14, y + 8, f'{k} {t["m"]}', at='start', size=15, bold=True)
        s.text(x0 + 90, 392, name, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 96)
    s.road(t['steps'])
    return s


PICTURES = [one_path, timetable, tower, clocks, marks, road]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
