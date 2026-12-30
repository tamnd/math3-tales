from math import cos, pi, sin

from sheet import GREY, INK, ORANGE, PALE, Sheet, both
from sums import GRID, READY, STEPS, SUMS, line, wanted

TEXT = {
    'en': dict(hole='the hole', strip='the strip', ready='ready', shade='colour', oliver='the line of Oliver', want='wanted', coat='the first coat', dark='dark: at most -1/3', pale='pale: at least 1/3', mid='the middle third',
               gives='the coat gives', error='missing: at most 2/3', nobody='anything from -1/3 to 1/3', coats=['after 1 coat', 'after 3 coats', 'after 10 coats'], num='coat {}', rest='all coats after 4', black='black', white='white', gap='the place 1',
               centre='which colour?', hues=['red', 'yellow', 'green', 'blue'],
               road_=[('A white hole', 'the rim is ready'), ('A straight line', 'right on a strip only'), ('A thin coat', 'error at most 2/3'), ('Once more', 'the error is a picture'), ('Endless coats', '1 thick, no edge'), ('The limits', 'closed set, numbers')],
               titles=['A mountain picture in greys with a white hole in the middle, and the colours along a strip', 'A scale from -1 to 1 cut into three thirds, with the thickness of the first coat', 'The wanted colours and the first coat along the strip',
                       'Three graphs along the strip that come nearer to the wanted colours', 'A bar of length 1 cut into the coats 1/3, 2/9, 4/27, 8/81 and a rest', 'A strip that is black and white with one missing point, and a disc with a colour wheel on its rim', 'Six steps of the tale']),
    'vi': dict(hole='mảng trắng', strip='dải giấy', ready='đã xong', shade='sắc độ', oliver='đường thẳng của Oliver', want='cần có', coat='lớp đầu tiên', dark='đậm: nhiều nhất -1/3', pale='nhạt: ít nhất 1/3', mid='phần ba ở giữa',
               gives='lớp màu cho', error='còn thiếu: nhiều nhất 2/3', nobody='số nào từ -1/3 đến 1/3 cũng được', coats=['sau 1 lớp', 'sau 3 lớp', 'sau 10 lớp'], num='lớp {}', rest='mọi lớp sau lớp 4', black='đen', white='trắng', gap='chỗ 1',
               centre='màu nào đây?', hues=['đỏ', 'vàng', 'lục', 'lam'],
               road_=[('Mảng trắng', 'mép đã có màu'), ('Đường thẳng', 'chỉ đúng trên dải giấy'), ('Một lớp mỏng', 'sai nhiều nhất 2/3'), ('Thêm lần nữa', 'sai số là bức tranh'), ('Vô hạn lớp', 'dày 1, không gợn'), ('Giới hạn', 'tập đóng, giá trị số')],
               titles=['Bức tranh núi màu xám có mảng trắng ở giữa, và sắc độ dọc theo dải giấy', 'Thang màu từ -1 đến 1 chia làm ba, kèm bề dày của lớp đầu tiên', 'Sắc độ cần có và lớp đầu tiên dọc theo dải giấy',
                       'Ba đồ thị dọc theo dải giấy, càng lúc càng gần sắc độ cần có', 'Một thanh dài 1 chia thành các lớp 1/3, 2/9, 4/27, 8/81 và phần còn lại', 'Một dải đen trắng thiếu một điểm, và một hình tròn có vòng màu ở mép', 'Sáu bước của câu chuyện']),
}


def grey(v):
    """The grey of a colour from -1 to 1."""
    k = round(28 + 222 * (v + 1) / 2)
    return f'#{k:02x}{k:02x}{k:02x}'


class Graph:
    """Colours from -1 to 1 along the strip from 0 to 10."""

    def __init__(self, s, x0, y0, u, high, t, num, ticks=((-1, '-1'), (0, '0'), (1, '1')), xs=(0, 3, 5, 7, 8, 10)):
        self.s, self.x0, self.y0, self.u, self.high = s, x0, y0, u, high
        for v, name in ticks:
            s.line(x0, self.y(v), x0 + 10 * u, self.y(v), GREY if v == 0 else PALE, 1.2)
            s.text(x0 - 8, self.y(v) + 5, name.replace('-', '\u2212'), at='end', size=14)
        s.line(x0, self.y(-1), x0, self.y(1), GREY, 1.5)
        for x in xs:
            s.line(self.x(x), self.y(-1) - 4, self.x(x), self.y(-1) + 4, GREY, 1.5)
            s.text(self.x(x), self.y(-1) + 19, str(x), size=14)

    def x(self, v):
        return self.x0 + self.u * v

    def y(self, v):
        return self.y0 - self.high * v

    def plot(self, f, lo, hi, colour, width, step=5):
        a, b = round(lo * STEPS), round(hi * STEPS)
        self.s.curve([(self.x(GRID[i]), self.y(f(i))) for i in [*range(a, b, step), b]], colour, width)

    def ready(self, colour=GREY, width=7):
        self.plot(lambda i: wanted(GRID[i]), 0, 3, colour, width)
        self.plot(lambda i: wanted(GRID[i]), 7, 10, colour, width)


def hole(k):
    """The rim of the hole. It cuts the strip at the places 3 and 7."""
    a = 2 * pi * k / 80
    r = 1 + .1 * sin(3 * a) - .07 * sin(2 * a) + .05 * (cos(4 * a) - 1)
    return 5 + 2 * r * cos(a), 1.55 * r * sin(a)


def canvas(t, num):
    s = Sheet(700, 472)
    u, x0, y0 = 60, 66, 142

    def at(x, y):
        return x0 + u * x, y0 - 62 * y
    s.rect(x0, 14, 600, 252, '#dde6ec')

    def ridge(x):
        return .55 + .95 * (1 / (1 + 2.718 ** (-1.4 * (x - 6)))) + .22 * sin(2.3 * x) - .12 * sin(5.1 * x)

    def lean(y):
        return .35 * y
    n = 60
    for k in range(n):
        x = 10 * k / n
        c = grey(wanted(max(0, min(10, x + 5 / n))))
        w = 10 / n + .03
        cols = []
        for j in range(9):
            y = -2 + j * .25 * (2 + ridge(x)) / 2
            cols.append((x + lean(y) * 0, y))
        s.poly([at(x, -2), at(x, ridge(x)), at(min(10, x + w), ridge(x + w)), at(min(10, x + w), -2)], fill=c)
    for x, y, h in ((.5, -1.5, 1), (1.1, -1.75, 1.2), (1.75, -1.35, .9), (2.4, -1.7, 1.1), (9.3, -1.6, .9), (8.5, -1.75, 1)):
        px, py = at(x, y)
        s.poly([(px - 11 * h, py), (px, py - 34 * h), (px + 11 * h, py)], fill=grey(-.85))
    s.poly([at(*hole(k)) for k in range(80)], fill='#fff', stroke=INK, width=3)
    s.line(*at(0, 0), *at(10, 0), ORANGE, 3)
    s.text(*at(5, .62), t['hole'], bold=True)
    s.text(*at(5, -.4), t['strip'], colour=INK, size=15)
    s.rect(x0, 14, 600, 252, 'none', INK, 2)
    g = Graph(s, x0, 366, u, 70, t, num, xs=(0, 3, 5, 7, 8, 10))
    g.ready(INK, 4)
    s.line(g.x(3), g.y(.1), g.x(7), g.y(.4), ORANGE, 3, '7 5')
    assert round(line(5), 2) == .25
    s.dot(g.x(5), g.y(.25), ORANGE, 5)
    s.text(g.x(5), g.y(.25) - 14, num(.25), size=15, bold=True)
    s.text(g.x(5), g.y(-.35), t['oliver'], size=15)
    s.text(x0 + 6, g.y(1) - 8, t['shade'], at='start', size=15)
    return s


def thirds(t, num):
    s = Sheet(700, 262)
    x0, long = 60, 580

    def at(v):
        return x0 + long * (v + 1) / 2
    for k in range(60):
        v = -1 + k / 30
        s.rect(at(v), 60, long / 60 + .6, 44, grey(v + 1 / 60))
    s.rect(x0, 60, long, 44, 'none', INK, 1.5)
    for v, name in ((-1, '\u22121'), (-1 / 3, '\u22121/3'), (0, '0'), (1 / 3, '1/3'), (1, '1')):
        s.line(at(v), 54 if v else 98, at(v), 112, INK if v else GREY, 2)
        s.text(at(v), 129, name, size=15, bold=True)
    for a, b, words, gives in ((-1, -1 / 3, t['dark'], '\u22121/3'), (-1 / 3, 1 / 3, t['mid'], t['nobody']), (1 / 3, 1, t['pale'], '1/3')):
        m = (at(a) + at(b)) / 2
        s.text(m, 44, words.replace('-', '\u2212'), size=15, bold=True)
        s.text(m, 170, t['gives'], size=14)
        if gives == t['nobody'] and len(gives) > 26:
            k = gives.index(' ', len(gives) // 2)
            s.text(m, 192, gives[:k].replace('-', '\u2212'), size=15, bold=True)
            s.text(m, 212, gives[k + 1:].replace('-', '\u2212'), size=15, bold=True)
        else:
            s.text(m, 192, gives.replace('-', '\u2212'), size=15, bold=True)
        s.text(m, 240, t['error'], size=14)
    for v in (-1 / 3, 1 / 3):
        s.line(at(v), 146, at(v), 248, PALE, 1.5)
    return s


def coat(t, num):
    s = Sheet(700, 330)
    g = Graph(s, 60, 156, 60, 118, t, num, ((-1, '-1'), (-1 / 3, '-1/3'), (0, '0'), (1 / 3, '1/3'), (1, '1')), (0, 3, 7, 8, 10))
    kinds = [('#cfd3d8', lambda v: v <= -1 / 3), ('#f6e3c5', lambda v: v >= 1 / 3)]
    for colour, test in kinds:
        run = [i for i in READY if test(wanted(GRID[i]))]
        start = run[0]
        for i, j in zip(run, [*run[1:], None], strict=True):
            if j != i + 1:
                s.rect(g.x(GRID[start]), g.y(1), g.x(GRID[i]) - g.x(GRID[start]), 2 * g.high, colour, opacity=.75)
                start = j
    for v in (-1 / 3, 0, 1 / 3):
        s.line(g.x(0), g.y(v), g.x(10), g.y(v), GREY, 1, '3 4')
    g.ready()
    g.plot(lambda i: SUMS[1][i], 0, 10, ORANGE, 3.5)
    s.text(g.x(5), g.y(.62), t['hole'], size=15)
    s.text(g.x(.12), g.y(.8), t['dark'].split(':')[0], at='start', bold=True, size=15)
    s.text(g.x(9.9), g.y(-.8), t['pale'].split(':')[0], at='end', bold=True, size=15)
    s.line(66, 312, 104, 312, GREY, 7)
    s.text(112, 317, t['want'], at='start', size=15)
    s.line(300, 312, 338, 312, ORANGE, 3.5)
    s.text(346, 317, t['coat'], at='start', size=15)
    return s


def piles(t, num):
    s = Sheet(700, 520)
    for k, n in enumerate((1, 3, 10)):
        g = Graph(s, 60, 72 + 170 * k, 60, 58, t, num)
        g.ready()
        g.plot(lambda i, n=n: SUMS[n][i], 0, 10, ORANGE, 3)
        s.text(g.x(.15), g.y(1) + 12, t['coats'][k], at='start', bold=True, size=15)
    return s


def tower(t, num):
    s = Sheet(700, 190)
    x0, long, x = 20, 660, 0.0
    names = ('1/3', '2/9', '4/27', '8/81')
    for k, name in enumerate(names):
        w = (2 / 3) ** k / 3
        s.rect(x0 + long * x, 50, long * w, 54, ('#f3c9a5', '#f7dcc3')[k % 2], INK, 1.5)
        s.text(x0 + long * (x + w / 2), 83, name, bold=True, size=17)
        s.text(x0 + long * (x + w / 2), 38, t['num'].format(k + 1), size=14)
        x += w
    s.rect(x0 + long * x, 50, long * (1 - x), 54, '#eef1f4', INK, 1.5, )
    s.text(x0 + long * (1 + x) / 2, 83, '16/81', bold=True, size=17)
    s.text(x0 + long, 38, t['rest'], at='end', size=14)
    s.line(x0, 134, x0 + long, 134, GREY, 1.5)
    for v, name in ((0, '0'), (1 / 3, '1/3'), (5 / 9, '5/9'), (19 / 27, '19/27'), (65 / 81, '65/81'), (1, '1')):
        s.line(x0 + long * v, 128, x0 + long * v, 140, INK, 1.5)
        s.text(x0 + long * v, 162, name, size=15, at='start' if v == 0 else 'end' if v == 1 else 'middle')
    return s


def hopeless(t, num):
    s = Sheet(700, 316)
    s.rect(20, 110, 150, 56, grey(-1))
    s.rect(182, 110, 150, 56, '#fff')
    s.line(20, 110, 332, 110, INK, 1.5)
    s.line(20, 166, 332, 166, INK, 1.5)
    s.line(332, 110, 332, 166, INK, 1.5)
    s.line(170, 110, 170, 166, INK, 1.5, '4 4')
    s.line(182, 110, 182, 166, INK, 1.5, '4 4')
    s.text(95, 143, t['black'], '#fff', bold=True)
    s.text(257, 143, t['white'], bold=True)
    s.text(176, 145, '?', ORANGE, bold=True, size=18)
    s.arrow(176, 216, 176, 176, ORANGE, 2)
    s.text(176, 236, t['gap'], bold=True, size=15)
    cx, cy, r = 514, 158, 108
    stops = [(0, (211, 47, 47)), (.25, (245, 200, 30)), (.5, (56, 142, 60)), (.75, (30, 100, 200)), (1, (211, 47, 47))]

    def hue(q):
        for (a, c), (b, d) in zip(stops, stops[1:], strict=False):
            if a <= q <= b:
                k = (q - a) / (b - a)
                return '#' + ''.join(f'{round(i + (j - i) * k):02x}' for i, j in zip(c, d, strict=True))
        return '#000000'
    for rad, w in ((r, 20), (72, 6), (38, 5), (14, 4)):
        n = 72 if rad > 40 else 36
        for k in range(n):
            a, b = 2 * pi * k / n, 2 * pi * (k + 1.15) / n
            s.line(cx + rad * sin(a), cy - rad * cos(a), cx + rad * sin(b), cy - rad * cos(b), hue((k + .5) / n), w)
    s.ring(cx, cy, r + 10, r + 10, INK, 2.5, '')
    s.text(cx, cy + 6, '?', INK, bold=True, size=17)
    for q, name, dx, dy, where in ((0, 0, 0, -14, 'middle'), (.25, 1, 14, 5, 'start'), (.5, 2, 0, 26, 'middle'), (.75, 3, -14, 5, 'end')):
        s.text(cx + (r + 10) * sin(2 * pi * q) + dx, cy - (r + 10) * cos(2 * pi * q) + dy, t['hues'][name], at=where, size=15)
    return s


def road(t, num):
    s = Sheet(700, 208)
    s.road(t['road_'])
    return s


def draw(lang, t, num):
    for n, picture in enumerate((canvas, thirds, coat, piles, tower, hopeless, road), 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
