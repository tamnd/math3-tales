"""The seven pictures of N1 12.6, drawn from the functions in sums.py."""
from math import cos, exp, pi, radians, sin, sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import area, bell, disc

TEXT = {
    'en': dict(what='area I = ?', count='counted: 1.7724', board='the board', stick='the stick', high='height e^(−r²)', r='r', above='seen from above', rim='rim 2πr', wall='unrolled: a flat wall', sizes=('length 6.60', 'height 0.332', 'width 0.1'),
               full='area I', slices=[(.5, 'area 0.779 I'), (1, 'area 0.368 I'), (1.5, 'area 0.105 I')], small='small disc', square='square', large='large disc', sand='sand over it, for R = 1',
               narrow='e^(−x²), area √π', wide='e^(−x²/2), area √(2π)', share='68 %',
               road={'a': ('A bell turned into a hill', 'one heap of sand'), 'b': ('in rings', 'the partner r is there'), 'c': ('in slices', 'each slice is the bell, lower'), 'b2': ('volume π', ''), 'c2': ('volume I · I', ''),
                     'd': ('I = √π', 'the same sand (on trust)'), 'e': ('stretch by √2: √(2π)', 'the bell of the errors')},
               titles=['The bell curve from -3 to 3 with the area below it',
                       'A round hill of sand with the professor in the middle and the board at its right side',
                       'A ring around the middle, and the ring unrolled to a long low wall',
                       'Four bells one behind the other. The back one is the highest, and each one before it is lower',
                       'A square with a circle inside it and a circle through its corners. The sand over the three: 1.986, 2.231 and 2.716',
                       'A narrow bell and a wide bell. In the wide one the part from -1 to 1 is filled',
                       'From one hill two ways, rings and slices, that meet in I = √π. From there stretching gives √(2π)']),
    'vi': dict(what='diện tích I = ?', count='đếm được: 1,7724', board='tấm ván', stick='cây gậy', high='cao e^(−r²)', r='r', above='nhìn từ trên xuống', rim='chu vi 2πr', wall='duỗi thẳng: một bức tường', sizes=('dài 6,60', 'cao 0,332', 'dày 0,1'),
               full='diện tích I', slices=[(.5, 'diện tích 0,779 I'), (1, 'diện tích 0,368 I'), (1.5, 'diện tích 0,105 I')], small='hình tròn nhỏ', square='hình vuông', large='hình tròn lớn', sand='lượng cát ở trên, với R = 1',
               narrow='e^(−x²), diện tích √π', wide='e^(−x²/2), diện tích √(2π)', share='68 %',
               road={'a': ('Quả chuông quay thành ngọn đồi', 'một đống cát'), 'b': ('theo vòng', 'đã có bạn đi kèm r'), 'c': ('theo lát', 'lát nào cũng là quả chuông, thấp hơn'), 'b2': ('thể tích π', ''), 'c2': ('thể tích I · I', ''),
                     'd': ('I = √π', 'cùng một đống cát (tạm công nhận)'), 'e': ('kéo rộng √2 lần: √(2π)', 'quả chuông của các sai số')},
               titles=['Đường cong hình chuông từ -3 đến 3 và diện tích bên dưới',
                       'Ngọn đồi cát tròn, giáo sư đứng ở giữa, tấm ván ở sườn bên phải',
                       'Một vòng quanh tâm, và vòng ấy duỗi thành bức tường dài và thấp',
                       'Bốn quả chuông xếp trước sau. Quả sau cùng cao nhất, các quả phía trước thấp dần',
                       'Một hình vuông, một đường tròn bên trong và một đường tròn qua bốn đỉnh. Lượng cát lần lượt là 1,986, 2,231 và 2,716',
                       'Một quả chuông hẹp và một quả rộng. Ở quả rộng, phần từ -1 đến 1 được tô màu',
                       'Từ một ngọn đồi có hai ngả, theo vòng và theo lát, gặp nhau ở I = √π. Từ đó kéo giãn được √(2π)']),
}


def axes(s, x0, y0, right, top, xs=(), ys=(), names=('', '')):
    """Two axes. xs and ys are pairs (place on the sheet, words)."""
    for x, words in xs:
        s.line(x, y0, x, y0 + 5, INK, 1.5)
        s.text(x, y0 + 21, words, size=14)
    for y, words in ys:
        s.line(x0, y, right, y, PALE, 1)
        s.text(x0 - 10, y + 5, words, at='end', size=14)
    s.arrow(x0, y0, right + 14, y0, INK, 1.5, head=8)
    s.arrow(x0, y0, x0, top - 14, INK, 1.5, head=8)
    s.text((x0 + right) / 2, y0 + 44, names[0], size=15)
    s.text(x0 - 24, top - 24, names[1], at='start', size=15)


def curve(a, b, n=120):
    return [(a + (b - a) * i / n, bell(a + (b - a) * i / n)) for i in range(n + 1)]


def question(t, num):
    s = Sheet(700, 290)
    X, Y = lambda x: 350 + x * 90, lambda y: 230 - y * 160
    axes(s, X(-3.2), 230, X(3.2), Y(1), [(X(i), i if i >= 0 else f'−{-i}') for i in range(-3, 4)], [(Y(.5), num(.5, 1)), (Y(1), 1)], ('x', 'e^(−x²)'))
    pts = [(X(x), Y(y)) for x, y in curve(-3, 3)]
    s.poly([*pts, (X(3), 230), (X(-3), 230)], BLUE, opacity=.2)
    s.curve(pts, BLUE, 3)
    s.text(X(0), Y(.36), t['what'], INK, bold=True)
    s.text(X(0), Y(.22), t['count'], INK, size=14)
    return s


def hill(t, num):
    s = Sheet(700, 400)
    u, cx, gy = 150, 330, 300
    X, Y = lambda x: cx + x * u, lambda z: gy - z * u
    s.rect(0, gy, 700, 100, SAND)
    s.add(kit.person('abel', cx - 34, gy, 1.55, 1, 12))
    s.line(cx, Y(.8), cx, Y(1.75), INK, 5)
    front = [(X(2.1 * cos(radians(a))), gy + 2.1 * u * .16 * sin(radians(a))) for a in range(0, 181, 6)]
    s.poly([*[(X(x), Y(z)) for x, z in curve(-2.1, 2.1)], *front], SAND, INK, 2)
    for r in (.5, .9, 1.3, 1.7):
        z = bell(r)
        s.poly([(X(r * cos(radians(a))), Y(z) + r * u * .16 * sin(radians(a))) for a in range(0, 181, 6)], None, GREY, 1.5, closed=False)
    s.poly([(cx + 2, Y(1.05)), *[(X(x), Y(z)) for x, z in curve(.02, 2.1)], (X(2.25), Y(bell(2.1))), (X(2.25), Y(1.05))], ORANGE, INK, 1.5, opacity=.55)
    s.text(X(1.5), Y(.68), t['board'], INK, bold=True)
    s.line(cx + 5, Y(1.6), X(.72), Y(1.6), GREY, 1.2)
    s.text(X(.78), Y(1.57), t['stick'], INK, 'start')
    s.line(X(-1), gy, X(-1), Y(bell(1)), BLUE, 3)
    s.line(X(-1), Y(bell(1)) - 6, X(-1.25), Y(.85), GREY, 1.2)
    s.text(X(-1.25), Y(.9), t['high'], BLUE, bold=True)
    s.size(X(-1), gy + 58, X(0), gy + 58, t['r'], 14, 'middle')
    return s


def ring(t, num):
    s = Sheet(700, 270)
    u, cx, cy = 54, 90, 130
    s.ring(cx, cy, 1.05 * u, 1.05 * u, ORANGE, .1 * u + 2, None)
    s.dot(cx, cy, INK, 3)
    s.line(cx, cy, cx + u * cos(-.6), cy + u * sin(-.6), INK, 1.5)
    s.text(cx + 14, cy - 24, 'r', INK, italic=True)
    s.text(cx, 222, t['above'], INK, size=14)
    s.arrow(165, cy, 200, cy, INK, 2)
    x0, w, h, d = 220, 2 * pi * 1.05 * u / .95, .332 * u, 9
    s.rect(x0, cy - h / 2, w * .95, h, ORANGE, INK, 1.5, opacity=.5)
    s.poly([(x0, cy - h / 2), (x0 + d, cy - h / 2 - d), (x0 + d + w * .95, cy - h / 2 - d), (x0 + w * .95, cy - h / 2)], SAND, INK, 1.5)
    s.poly([(x0 + w * .95, cy - h / 2), (x0 + d + w * .95, cy - h / 2 - d), (x0 + d + w * .95, cy + h / 2 - d), (x0 + w * .95, cy + h / 2)], SAND, INK, 1.5)
    s.text(x0 + w * .475, cy - 62, t['wall'], INK, bold=True)
    s.text(x0 + w * .475, cy - 38, t['rim'], INK)
    end = x0 + w * .95
    s.line(x0, cy + 30, end, cy + 30, INK, 1.5)
    for x in (x0, end):
        s.line(x, cy + 25, x, cy + 35, INK, 1.5)
    s.text(x0 + w * .475, cy + 52, t['sizes'][0], INK)
    s.line(end + d / 2 + 4, cy + 2, end + 24, cy + 14, GREY, 1.2)
    s.text(end + 26, cy + 24, t['sizes'][1], INK, 'start', size=14)
    s.line(end + d / 2, cy - h / 2 - d / 2 - 1, end + 24, cy - 32, GREY, 1.2)
    s.text(end + 26, cy - 32, t['sizes'][2], INK, 'start', size=14)
    return s


def slices(t, num):
    s = Sheet(700, 370)
    u, v = 84, 150
    for i, (y, words) in enumerate([(0, t['full']), *t['slices']]):
        cx, base = 330 - i * 36, 180 + i * 48
        f = bell(y)
        pts = [(cx + x * u, base - f * z * v) for x, z in curve(-2.2, 2.2)]
        s.poly([*pts, (cx + 2.2 * u, base), (cx - 2.2 * u, base)], '#ffffff', opacity=1)
        s.poly([*pts, (cx + 2.2 * u, base), (cx - 2.2 * u, base)], ORANGE if i else BLUE, opacity=.3)
        s.line(cx - 2.2 * u, base, cx + 2.2 * u, base, INK, 1.2)
        s.curve(pts, ORANGE if i else BLUE, 2.5)
        s.text(cx + 2.2 * u + 14, base + 5, f'y = {num(y, 1) if i % 2 else round(y)}', INK, 'start', size=14, bold=True)
        s.text(cx + 2.2 * u + 74, base + 5, words, ORANGE if i else BLUE, 'start', size=14)
    return s


def discs(t, num):
    s = Sheet(700, 330)
    u, cx, cy = 100, 190, 165
    s.ring(cx, cy, u * sqrt(2), u * sqrt(2), GREY, 2.5, None)
    s.rect(cx - u, cy - u, 2 * u, 2 * u, ORANGE, ORANGE, 2.5, opacity=.25)
    s.ring(cx, cy, u, u, BLUE, 2.5, None)
    s.arrow(cx, cy, cx + u, cy, BLUE, 1.8)
    s.text(cx + u / 2, cy - 8, 'R', BLUE, bold=True)
    s.arrow(cx, cy, cx - u, cy + u, GREY, 1.8)
    s.text(cx - 30, cy + 62, 'R√2', INK, bold=True)
    s.text(410, 70, t['sand'], INK, 'start')
    for i, (words, value, c) in enumerate(((t['small'], disc(1), BLUE), (t['square'], area(bell, -1, 1) ** 2, ORANGE), (t['large'], disc(sqrt(2)), GREY))):
        y = 105 + i * 60
        s.rect(410, y, 60 * value, 24, c, INK, 1.2, opacity=.5)
        s.text(410, y + 42, f'{words}: {num(value, 3)}', INK, 'start', size=14)
    s.line(410 + 60 * pi, 90, 410 + 60 * pi, 260, INK, 1.8, '5 4')
    s.text(410 + 60 * pi + 8, 180, 'π', INK, 'start', bold=True)
    return s


def wide(t, num):
    s = Sheet(700, 320)
    X, Y = lambda x: 350 + x * 72, lambda y: 260 - y * 170
    axes(s, X(-4), 260, X(4), Y(1), [(X(i), i if i >= 0 else f'−{-i}') for i in range(-4, 5)], [(Y(1), 1)], ('x', ''))
    f = lambda x: exp(-x * x / 2)
    pts = [(X(i / 30), Y(f(i / 30))) for i in range(-120, 121)]
    s.poly([(X(-1), 260), *[(X(i / 30), Y(f(i / 30))) for i in range(-30, 31)], (X(1), 260)], ORANGE, opacity=.35)
    s.curve(pts, ORANGE, 3)
    s.curve([(X(x), Y(y)) for x, y in curve(-4, 4)], BLUE, 3)
    s.text(X(0), Y(.2), t['share'], INK, bold=True)
    s.text(X(1.15), Y(.72), t['wide'], ORANGE, 'start', bold=True)
    s.line(X(-.8), Y(bell(.8)), X(-1.15), Y(.72), BLUE, 1.2)
    s.text(X(-1.2), Y(.74), t['narrow'], BLUE, 'end', bold=True)
    return s


def road(t, num):
    s = Sheet(700, 470)
    place = {'a': (190, 14, 320, 66, SAND), 'b': (30, 118, 290, 66, BLUE), 'c': (380, 118, 290, 66, ORANGE), 'b2': (75, 218, 200, 44, BLUE), 'c2': (425, 218, 200, 44, ORANGE), 'd': (200, 296, 300, 66, SAND), 'e': (200, 394, 300, 66, SAND)}
    for k, (x, y, w, h, c) in place.items():
        s.rect(x, y, w, h, c, INK, 1.5, r=9, opacity=1 if c == SAND else .16)
        s.text(x + w / 2, y + 28, t['road'][k][0], bold=True)
        s.text(x + w / 2, y + 50, t['road'][k][1], size=14)
    for a, b, c, d in ((280, 82, 210, 114), (420, 82, 490, 114), (175, 186, 175, 214), (525, 186, 525, 214), (200, 264, 270, 292), (500, 264, 430, 292), (350, 364, 350, 390)):
        s.arrow(a, b, c, d, INK, 2)
    return s


def draw(lang, t, num):
    for i, make in enumerate((question, hill, ring, slices, discs, wide, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
