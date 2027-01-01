"""The nine pictures of N2 11.3. The cake, the heap, the apple and the drifts come from sums.py."""
from math import cos, log, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import CAKE, HEAP, RINGS, height, reach

MELT, SNOW = '#bcd9ea', '#e8f1f7'
TEXT = {
    'en': dict(
        who=['Oliver', 'the measurer', 'Alice', 'Abel'], cm='cm', to=' to ', high='height 20', base='base: the outer circle, 40π ≈ 126 cm',
        a='a', b='b', turn='turn t', mid='middle distance (a + b)/2', width='width b − a', box='boxes', rings='rings and rays',
        paper='the paper', disc='the disc', radius=['radius 1/2', 'radius 1'], areas=['3.14', '6.28', '0.79', '3.14'], grow=['times 2', 'times 4'],
        heap='the heap', walls='one height for each ring', above='the floor from above', pit='the pit', down='2 steps', side='1 step', t='t',
        depth=['depth 1/r', 'depth 1/r²'], pole='pole', each='snow in each ring, in m³', ring=['1 to 1/2', '1/2 to 1/4', '1/4 to 1/8', '1/8 to 1/16'],
        road=[('The cake', '1, 3, 5, 7 of 16'), ('One piece', 'middle · width · turn'), ('The factor r', 'the piece at one spot'),
              ('The heap', 'rings of one height'), ('The apple', 'a reach for each turn'), ('The pole', '1/r ends, 1/r² does not')],
        titles=['A round cake from above, cut into a disc and three rings of the same width, with the names of the four owners and a berry in the middle',
                'Four flat strips, each longer than the one above it, which fit together to a wide triangle',
                'A wedge between two rays. Its inner part is pale and its outer part, between the distances a and b, is orange',
                'Two equal discs. The left one is covered with squares, and those at its edge stick out. The right one is cut by rings and rays and nothing sticks out',
                'Two rectangles of the same width, the second twice as high, and beside them two discs, the second with twice the radius',
                'A round heap of snow, beside it a tower of four steps, and beside that four rings seen from above with the radii up to 2 metres',
                'The outline of half an apple with its pit above. Rays go from the pit to the skin, the longest straight down',
                'Two curves that rise towards a pole, the right one much faster. Below them four bars each: on the left 3.14, 1.57, 0.79, 0.39, on the right four times 4.36',
                'Six steps: the cake, one piece, the factor r, the heap, the apple, the pole']),
    'vi': dict(
        who=['Oliver', 'người đo băng', 'Alice', 'Abel'], cm='cm', to=' đến ', high='cao 20', base='đáy: đường tròn ngoài cùng, 40π ≈ 126 cm',
        a='a', b='b', turn='góc quay t', mid='bán kính trung bình (a + b)/2', width='bề rộng b − a', box='hộp vuông', rings='vòng và tia',
        paper='tờ giấy', disc='hình tròn', radius=['bán kính 1/2', 'bán kính 1'], areas=['3,14', '6,28', '0,79', '3,14'], grow=['nhân 2', 'nhân 4'],
        heap='đống tuyết', walls='mỗi vòng một chiều cao', above='mặt sàn nhìn từ trên', pit='cái hõm', down='2 nấc', side='1 nấc', t='t',
        depth=['dày 1/r', 'dày 1/r²'], pole='cột', each='lượng tuyết từng vòng, m³', ring=['1 đến 1/2', '1/2 đến 1/4', '1/4 đến 1/8', '1/8 đến 1/16'],
        road=[('Cái bánh', '1, 3, 5, 7 phần 16'), ('Một mẩu', 'giữa · bề rộng · góc quay'), ('Hệ số r', 'khi mẩu co về một chỗ'),
              ('Đống tuyết', 'mỗi vòng một chiều cao'), ('Quả táo', 'mỗi hướng một tầm với'), ('Cây cột', '1/r hữu hạn, 1/r² thì không')],
        titles=['Cái bánh tròn nhìn từ trên xuống, cắt thành một hình tròn và ba vòng rộng bằng nhau, có tên bốn người nhận và quả dâu ở giữa',
                'Bốn dải dẹt, dải dưới dài hơn dải trên, ghép lại thành một tam giác rộng',
                'Một hình quạt giữa hai tia. Phần trong nhạt màu, phần ngoài từ khoảng cách a đến khoảng cách b tô cam',
                'Hai hình tròn bằng nhau. Hình bên trái phủ ô vuông, các ô ở mép chìa ra ngoài. Hình bên phải chia bằng vòng và tia, không có gì chìa ra',
                'Hai hình chữ nhật rộng bằng nhau, cái sau cao gấp đôi, bên cạnh là hai hình tròn, cái sau có bán kính gấp đôi',
                'Một đống tuyết tròn, cạnh đó là một cái tháp bốn bậc, rồi đến bốn vòng nhìn từ trên xuống với bán kính tới 2 mét',
                'Đường viền nửa quả táo với cái hõm ở trên. Các tia đi từ hõm tới vỏ, tia dài nhất hướng thẳng xuống',
                'Hai đường cong vươn lên về phía cây cột, đường bên phải lên nhanh hơn nhiều. Bên dưới mỗi đường có bốn thanh: bên trái 3,14, 1,57, 0,79, 0,39, bên phải bốn lần 4,36',
                'Sáu bước: cái bánh, một mẩu, hệ số r, đống tuyết, quả táo, cây cột']),
}
SHADES = [ORANGE, '#f3cfa9', SAND, '#f0dcc0']


def cake(t, num):
    s, u, cx, cy = Sheet(700, 380), 8.2, 210, 190
    for (_, b), colour in zip(reversed(RINGS), reversed(SHADES), strict=True):
        s.add(f'<circle cx="{cx}" cy="{cy}" r="{u * b:.1f}" fill="{colour}" fill-opacity="{.5 if colour == ORANGE else 1}" stroke="{INK}" stroke-width="2"/>')
    s.dot(cx, cy, '#c0392b', 9)
    for k, ((a, b), name) in enumerate(zip(RINGS, t['who'], strict=True)):
        m, y = u * (a + b) / 2, 330 - 92 * k
        w = [-.62, -.25, .12, .5][k]
        x1, y1 = cx + m * cos(w), cy - m * sin(w)
        s.line(x1, y1, 440, y, INK, 1.2)
        s.dot(x1, y1, INK, 3.5)
        s.text(450, y + 6, name, at='start', bold=True)
        s.text(450, y + 27, f"{a}{t['to']}{b} {t['cm']}", at='start', size=15)
    return s


def straight(t, num):
    """All four strips at one scale in both directions, so the triangle is flat."""
    s, u, cx, top = Sheet(700, 232), 5.1, 340, 40
    for (a, b), colour in zip(RINGS, SHADES, strict=True):
        y0, y1, w0, w1 = top + 1. * u * a, top + 1. * u * b, pi * a * u, pi * b * u
        s.poly([(cx - w0, y0), (cx + w0, y0), (cx + w1, y1), (cx - w1, y1)], colour, INK, 2, .5 if colour == ORANGE else 1)
    for (a, b), name in zip(RINGS, t['who'], strict=True):
        y, k = top + u * (a + b) / 2, RINGS.index((a, b))
        if k:
            s.text(cx, y + 6, name, bold=True, size=15)
        else:
            s.text(cx + 46, y - 4, name, at='start', bold=True, size=15)
            s.line(cx + 42, y - 6, cx + 10, y + 5, INK, 1.2)
    left, foot = cx - pi * CAKE * u, top + CAKE * u
    s.size(left, foot + 16, 2 * cx - left, foot + 16, '')
    s.text(cx, foot + 44, t['base'], size=15)
    s.size(left + 20, foot, left + 20, top, '')
    s.text(left + 32, top + 24, f"{t['high']} {t['cm']}", at='start', size=15)
    return s


def fan(cx, cy, r, a, b, n=40):
    return [(cx + r * cos(a + (b - a) * i / n), cy - r * sin(a + (b - a) * i / n)) for i in range(n + 1)]


def wedge(t, num):
    s, cx, cy, a, b, w0, w1 = Sheet(700, 350), 60, 280, 265, 430, .12, .62
    s.poly([(cx, cy), *fan(cx, cy, a, w0, w1)], SAND, GREY, 1.5)
    s.poly(fan(cx, cy, a, w0, w1) + fan(cx, cy, b, w1, w0), ORANGE, INK, 2.5, .35)
    s.curve(fan(cx, cy, (a + b) / 2, w0, w1), INK, 1.5)
    s.dot(cx, cy, INK, 5)
    s.arc(cx, cy, 110, w0 * 180 / pi, w1 * 180 / pi, INK, 2)
    s.text(cx + 168 * cos(.37), cy - 168 * sin(.37) + 5, t['turn'])
    for r, name, off in ((a, t['a'], 26), (b, t['b'], 48)):
        ca, sa = cos(w0), -sin(w0)                     # a measure below the lower ray
        x0, y0, x1, y1 = cx - sa * 0 + off * .12, cy + off, cx + r * ca + off * .12, cy + r * sa + off
        s.size(x0, y0, x1, y1, '')
        s.text(x0 + (x1 - x0) * (.55 if off == 26 else .86), y0 + (y1 - y0) * (.55 if off == 26 else .86) - 5, name, bold=True)
    mx, my = cx + (a + b) / 2 * cos(.36), cy - (a + b) / 2 * sin(.36)
    s.dot(mx, my, INK, 3.5)
    s.line(mx, my, 492, 104, INK, 1.2)
    s.text(496, 100, t['mid'], at='start', size=14)
    p, q = (cx + a * cos(w1), cy - a * sin(w1)), (cx + b * cos(w1), cy - b * sin(w1))
    nx, ny = -sin(w1) * 14, -cos(w1) * 14
    s.size(p[0] + nx, p[1] + ny, q[0] + nx, q[1] + ny, '')
    s.text((p[0] + q[0]) / 2 + nx - 12, (p[1] + q[1]) / 2 + ny - 8, t['width'], at='end', size=15)
    return s


def floors(t, num):
    s, r, n = Sheet(700, 330), 120, 5
    c = r / n
    for k, cx in enumerate((175, 525)):
        cy = 150
        if k == 0:
            for i in range(-n, n):
                for j in range(-n, n):
                    far = max(abs(i), abs(i + 1)) ** 2 + max(abs(j), abs(j + 1)) ** 2
                    near = min(abs(i), abs(i + 1)) ** 2 + min(abs(j), abs(j + 1)) ** 2
                    if near < n * n:
                        out = far > n * n
                        s.rect(cx + i * c, cy - (j + 1) * c, c, c, ORANGE if out else MELT, '#fff', 1.5, 0, .5 if out else 1)
        else:
            s.dot(cx, cy, MELT, r)
            for i in range(1, n):
                s.ring(cx, cy, r * i / n, r * i / n, '#fff', 1.8, '')
            for i in range(16):
                s.line(cx, cy, cx + r * cos(pi * i / 8), cy - r * sin(pi * i / 8), '#fff', 1.8)
        s.ring(cx, cy, r, r, INK, 2.5, '')
        s.text(cx, 308, t['box'] if k == 0 else t['rings'], bold=True)
    return s


def forgotten(t, num):
    s, u = Sheet(700, 330), 62
    for k, r in enumerate((.5, 1)):
        y = [92, 250][k]
        s.rect(30, y - u * r, 2 * pi * u, u * r, SAND, INK, 2)
        s.text(30 + pi * u, y - u * r / 2 + 6, t['areas'][k], bold=True)
        s.dot(560, y - u * .5, MELT, u * r)
        s.ring(560, y - u * .5, u * r, u * r, INK, 2, '')
        s.text(560, y - u * .5 + 6, t['areas'][2 + k], bold=True)
        s.text(30 + pi * u, y + 22, '2π', GREY, size=15)
        s.text(30 + 2 * pi * u + 10, y - u * r / 2 + 6, ['1/2', '1'][k], GREY, at='start', size=15)
    s.text(30 + pi * u, 32, t['paper'], bold=True)
    s.text(560, 16, t['disc'], bold=True)
    s.arrow(260, 124, 260, 176, ORANGE, 3)
    s.text(272, 156, t['grow'][0], at='start')
    s.arrow(560, 102, 560, 150, ORANGE, 3)
    s.text(572, 134, t['grow'][1], at='start')
    return s


def heap(t, num):
    s, u, k, foot = Sheet(700, 340), 50, .28, 262
    oval = lambda cx, r, z, a, b, n=60: [(cx + u * r * cos(a + (b - a) * i / n), foot - u * z - u * k * r * sin(a + (b - a) * i / n)) for i in range(n + 1)]
    cx = 118
    top = [(cx + u * x / 20, foot - u * (4 - (x / 20) ** 2 + k * k / 4)) for x in range(-39, 40)]
    s.poly(top + oval(cx, HEAP, 0, 0, -pi), SNOW, INK, 2)
    for r in (.5, 1, 1.5):
        s.curve(oval(cx, r, height(r), 0, -pi), GREY, 1.3)
    cx = 350
    for i in reversed(range(4)):
        r, z = (i + 1) / 2, height((i + .5) / 2)
        low = 0 if i == 3 else height((i + 1.5) / 2)
        colour = ORANGE if i % 2 else BLUE
        s.poly(oval(cx, r, z, 0, -pi) + oval(cx, r, low, -pi, 0), colour, INK, 1.5, 1)
        s.poly(oval(cx, r, z, 0, -pi) + oval(cx, r, low, -pi, 0), '#fff', None, 1, .55)
        s.poly(oval(cx, r, z, 0, 2 * pi), SNOW, INK, 1.5)
    cx, cy = 585, 158
    for i in reversed(range(4)):
        r = u * (i + 1) / 2
        s.dot(cx, cy, '#fff', r)
        s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{ORANGE if i % 2 else BLUE}" fill-opacity=".45" stroke="{INK}" stroke-width="1.5"/>')
        s.line(cx + r, cy, cx + r, 276, GREY, 1, '3 4')
        s.text(cx + r, 292, num((i + 1) / 2), size=14)
    s.line(cx, cy, cx, 276, GREY, 1, '3 4')
    s.text(cx, 292, '0', size=14)
    for x, name in ((118, t['heap']), (350, t['walls']), (585, t['above'])):
        s.text(x, 324, name, bold=True, size=15)
    return s


def apple(t, num):
    s, u, cx, cy = Sheet(700, 330), 118, 330, 60
    at = lambda w, r=None: (cx + u * (reach(w) if r is None else r) * sin(w), cy + u * (reach(w) if r is None else r) * cos(w))
    s.poly([at(2 * pi * i / 200) for i in range(200)], '#fbe3cd', INK, 3)
    s.poly([(cx, cy), *[at(.6 + .25 * i / 20) for i in range(21)]], ORANGE, INK, 1.5, .5)
    for i in range(16):
        s.line(cx, cy, *at(pi * i / 8), GREY, 1)
    s.line(cx, cy, *at(0), BLUE, 3)
    s.line(cx, cy, *at(pi / 2), BLUE, 3)
    s.path(f'M{cx} {cy}q4 -26 18 -40', stroke='#7a5a30', width=6)
    s.dot(cx, cy, INK, 5)
    s.line(cx - 4, cy - 2, 196, 26, INK, 1.2)
    s.text(190, 30, t['pit'], at='end', size=15)
    s.text(cx, cy + 2 * u + 24, t['down'], bold=True)
    s.text(cx + u + 10, cy + 6, t['side'], at='start', bold=True)
    s.path(f'M{cx} {cy + 70}A70 70 0 0 0 {cx + 70 * sin(.6):.1f} {cy + 70 * cos(.6):.1f}', stroke=INK, width=2)
    s.text(cx + 86 * sin(.3), cy + 92 * cos(.3) + 6, t['t'], bold=True)
    return s


def drifts(t, num):
    s, u, v, foot, top = Sheet(700, 420), 250, 19, 210, 8
    for k, p in enumerate((1, 2)):
        x0 = 60 + 350 * k
        depth = lambda r, p=p: min(r ** -p, top)
        for j in range(5):
            a, b = (.5 ** (j + 1), .5 ** j) if j < 4 else (0, .5 ** 4)
            pts = [(x0 + u * (a + (b - a) * i / 60), foot - v * depth(max(a + (b - a) * i / 60, 1e-3))) for i in range(61)]
            s.poly([(x0 + u * a, foot), *pts, (x0 + u * b, foot)], MELT if j % 2 else SNOW, None)
            s.line(x0 + u * b, foot, x0 + u * b, foot - v * depth(b), GREY, 1)
        r0 = top ** (-1 / p)
        s.curve([(x0 + u * (r0 + (1 - r0) * i / 100), foot - v * (r0 + (1 - r0) * i / 100) ** -p) for i in range(101)], BLUE, 3)
        s.line(x0, foot + 2, x0, foot - v * top - 16, '#7a5a30', 7)
        s.line(x0 - 20, foot, x0 + u + 16, foot, INK, 1.5)
        s.text(x0 + u * .68, 84, t['depth'][k], bold=True)
        s.text(x0 - 8, 30, t['pole'], at='end', size=14)
        for z in (2, 4, 6, 8):
            s.line(x0 - 9, foot - v * z, x0 - 3, foot - v * z, INK, 1.5)
            s.text(x0 - 13, foot - v * z + 5, f'{z} m', GREY, at='end', size=14)
        for r, name in ((1, '1 m'), (.5, '1/2'), (.25, '1/4')):
            s.text(x0 + u * r, foot + 20, name, GREY, size=14)
        s.text(x0 + u / 2, 262, t['each'], size=15)
        for j in range(4):
            amount = pi / 2 ** j if p == 1 else 2 * pi * log(2)
            y = 276 + 34 * j
            s.text(x0 + 64, y + 16, t['ring'][j], at='end', size=14)
            s.bar(x0 + 72, y, 32 * amount, 22, BLUE, .75)
            s.text(x0 + 80 + 32 * amount, y + 16, num(amount, 2), at='start', size=15)
    return s


def draw(lang, t, num):
    road = Sheet(700, 210)
    road.road(t['road'])
    pictures = [cake(t, num), straight(t, num), wedge(t, num), floors(t, num), forgotten(t, num), heap(t, num), apple(t, num), drifts(t, num), road]
    for i, (s, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        s.save(f'{i:02}', lang, title)


both(draw, TEXT)
