"""The eight pictures of G1 12.2: the barge, the moving mountain, the band and the three planks."""
from math import pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import MACHINES, TESTS, WAIT, mountain

KING = ('boris', dict(h=150, coat='#8a2f4a', hair='#6b4a2a'))
WATER, MUD = '#bcd7ea', '#b79a72'
TEXT = {
    'en': dict(
        promised='promised water', real='real water', one='1 m', mud='mud', hour='hour of the day', err='error (m)', no='machine', tests="Oliver's tests",
        need='number of the machine', never='near midnight: no bound', tide='true tide', inside='inside the band', outside='leaves the band', left='x/n', right='xⁿ',
        limit='limit', noon='noon', f='f (the limit)', fn='(one machine)', p1='plank 1', p2='plank 2', p3='plank 3', t='t',
        frac='Kingdom of Fractions', lib='library of continuous machines', hole='hole: √2', f1='f',
        road=[('Mountain', 'each hour good alone'), ('Two decrees', 'what is chosen first?'), ('One number', 'for all inputs'),
              ('Ruler', 'the largest gap'), ('Three planks', 'the limit has no jump'), ('No holes', 'limits stay inside')],
        titles=['The barge of the King sits on the mud. The real water is one metre below the dashed line of the water that was promised',
                'Four graphs of errors with a mountain of height 1 at 12, 6, 4 and 1 o\'clock, and three dashed lines at 8, 12 and 18 o\'clock',
                'Bars that grow towards midnight: machine 1, 2, 3, 4, 6, 8, 12 and 24 for the hours 24, 12, 8, 6, 4, 3, 2 and 1, and machine 1 again at midnight',
                'The curve of the true tide in a pale band, one machine inside the band and one machine that leaves it for a short time',
                'On the left the lines x/n for n = 1, 2, 5, 10 and a band of one quarter. On the right the curves x to the n for 1, 3, 10, 40, the same band, and a piece of it round 1 at the input 1',
                'Three short steps from f(t) to f at noon: to the machine, along the machine, and back',
                'Dots that crowd round an empty circle, and dots that crowd round a full dot',
                'Six steps: mountain, two decrees, one number, ruler, three planks, no holes']),
    'vi': dict(
        promised='mực nước đã hứa', real='mực nước thật', one='1 m', mud='bùn', hour='giờ trong ngày', err='sai số (m)', no='máy', tests='ba lần thử của Oliver',
        need='số hiệu của máy', never='gần nửa đêm: lớn mãi, không có mức chặn', tide='thủy triều thật', inside='ở trong dải', outside='ra khỏi dải', left='x/n', right='xⁿ',
        limit='giới hạn', noon='giữa trưa', f='f (giới hạn)', fn='(một cỗ máy)', p1='ván 1', p2='ván 2', p3='ván 3', t='t',
        frac='Vương quốc Hữu Tỉ', lib='thư viện các máy liên tục', hole='lỗ thủng: √2', f1='f',
        road=[('Ngọn núi', 'từng giờ một đều tốt'), ('Hai chiếu chỉ', 'chọn gì trước?'), ('Một con số', 'cho mọi số đưa vào'),
              ('Chiếc thước', 'độ lệch lớn nhất'), ('Ba tấm ván', 'giới hạn không nhảy'), ('Không lỗ thủng', 'giới hạn ở lại trong')],
        titles=['Thuyền của nhà vua nằm trên bùn. Mực nước thật thấp hơn đường nét đứt, tức mực nước đã hứa, đúng một mét',
                'Bốn đồ thị sai số có ngọn núi cao 1 ở 12 giờ, 6 giờ, 4 giờ và 1 giờ, cùng ba đường nét đứt ở 8, 12 và 18 giờ',
                'Các cột cao dần về phía nửa đêm: máy 1, 2, 3, 4, 6, 8, 12 và 24 cho các giờ 24, 12, 8, 6, 4, 3, 2 và 1, riêng đúng nửa đêm lại là máy 1',
                'Đường thủy triều thật nằm trong một dải nhạt, một máy ở trong dải và một máy ra ngoài trong chốc lát',
                'Bên trái là các đường x/n với n = 1, 2, 5, 10 và dải rộng một phần tư. Bên phải là các đường x mũ n với 1, 3, 10, 40, cũng dải ấy, và một mẩu dải quanh số 1 ở số đưa vào 1',
                'Ba bước ngắn từ f(t) đến f lúc giữa trưa: sang cỗ máy, đi dọc cỗ máy, rồi quay về',
                'Các chấm dồn về một vòng tròn rỗng, và các chấm dồn về một chấm đặc',
                'Sáu bước: ngọn núi, hai chiếu chỉ, một con số, chiếc thước, ba tấm ván, không lỗ thủng']),
}


def one(t, num):
    s = Sheet(700, 340)
    s.rect(0, 262, 700, 78, MUD)
    s.rect(0, 152, 700, 80, WATER, opacity=.3)  # the water that is missing
    s.rect(0, 232, 700, 34, WATER)
    s.path('M0 262C120 250 160 236 240 234H480C560 236 600 250 700 262V340H0z', MUD)
    s.add('<g transform="rotate(-9 350 230)">')
    s.path('M190 190H520L480 246H240z', '#8a5a2b', '#5a3a1a')
    s.rect(330, 96, 62, 96, '#c79a2b', '#8a6a24', r=6)
    s.add(kit.person(KING, 360, 190, .8, 1, -20))
    s.poly([(346, 74), (346, 56), (353, 66), (360, 54), (367, 66), (374, 56), (374, 74)], '#f2c94c', '#8a6a24', 1.5)
    s.line(456, 190, 456, 60, '#5a3a1a', 5)
    s.poly([(459, 62), (510, 78), (459, 94)], ORANGE)
    s.line(230, 190, 230, 150, '#5a3a1a', 4)
    s.dot(230, 142, '#f2c94c', 11)
    s.add('</g>')
    s.line(0, 152, 176, 152, INK, 2, '8 7')
    s.line(530, 152, 700, 152, INK, 2, '8 7')
    s.text(20, 140, t['promised'], at='start')
    s.text(20, 222, t['real'], at='start')
    s.size(624, 152, 624, 232, t['one'])
    s.text(350, 312, t['mud'])
    return s


def two(t, num):
    s = Sheet(700, 470)
    s.text(350, 26, t['tests'])
    for i, n in enumerate(MACHINES):
        y0 = 124 + i * 100
        x = lambda h: 110 + h * 22.5
        s.line(110, y0 - 60, 650, y0 - 60, PALE, 1)
        s.arrow(110, y0, 670, y0, GREY, 1.5, head=8)
        s.line(110, y0, 110, y0 - 66, GREY, 1.5)
        s.text(102, y0 - 55, '1', at='end', size=14)
        s.text(92, y0 - 18, f"{t['no']} {n}", at='end')
        s.poly([(x(0), y0), (x(12 / n), y0 - 60), (x(24 / n), y0)], ORANGE, ORANGE, 2.5, .3)
        for h in TESTS:
            s.line(x(h), y0 - 72, x(h), y0, BLUE, 1.5, '4 4')
            s.dot(x(h), y0 - 60 * float(mountain(n, h)), BLUE, 5)
        for h in (0, 4, 8, 12, 18, 24):
            s.text(x(h), y0 + 18, h, size=14, colour=GREY)
    s.text(380, 464, t['hour'], size=15)
    return s


def three(t, num):
    s = Sheet(700, 330)
    x = lambda h: 80 + h * 22
    s.arrow(80, 280, 640, 280, GREY, 1.5, head=8)
    for h, n in {**WAIT, 0: 1}.items():
        s.rect(x(h) - 7, 280 - n * 9, 14, n * 9, BLUE)
        s.text(x(h), 272 - n * 9, n, bold=True, size=15)
        s.text(x(h), 298, h, size=14)
    s.arrow(92, 280, 92, 34, ORANGE, 2.5)
    s.text(130, 48, t['never'], at='start')
    s.text(128, 74, t['need'], at='start', size=15)
    s.text(370, 322, t['hour'], size=15)
    return s


def four(t, num):
    s = Sheet(700, 330)
    x = lambda h: 60 + h * 23.5
    tide = lambda h: 170 - 62 * sin(2 * pi * (h - 3) / 12.4)
    hours = [i / 10 for i in range(241)]
    s.poly([(x(h), tide(h) - 26) for h in hours] + [(x(h), tide(h) + 26) for h in reversed(hours)], BLUE, None, opacity=.15)
    for d in (-26, 26):
        s.add('<g stroke-dasharray="6 5">')
        s.curve([(x(h), tide(h) + d) for h in hours], GREY, 1.5)
        s.add('</g>')
    s.curve([(x(h), tide(h)) for h in hours], INK, 2)
    s.curve([(x(h), tide(h) + 14 * sin(1.7 * h)) for h in hours], BLUE, 3)
    s.curve([(x(h), tide(h) - 8 * sin(.9 * h) - (74 * max(0, 1 - abs(h - 9.4) / .8))) for h in hours], ORANGE, 3)
    s.text(x(9.4) + 14, tide(9.4) - 62, t['outside'], at='start')
    s.arrow(60, 280, 650, 280, GREY, 1.5, head=8)
    for h in (0, 6, 12, 18, 24):
        s.text(x(h), 300, h, size=14)
    for a, c, w, name in ((70, INK, 2, t['tide']), (290, BLUE, 4, t['inside'])):
        s.line(a, 24, a + 34, 24, c, w)
        s.text(a + 44, 29, name, at='start')
    s.text(350, 322, t['hour'], size=15)
    return s


def five(t, num):
    s = Sheet(700, 350)
    for x0, name in ((60, t['left']), (400, t['right'])):
        p = lambda x, y, x0=x0: (x0 + 230 * x, 262 - 180 * y)
        s.rect(x0, p(0, .25)[1], 230, 90, BLUE, opacity=.15)
        for y in (.25, -.25):
            s.line(*p(0, y), *p(1, y), GREY, 1.5, '6 5')
        s.arrow(x0, 262, x0 + 262, 262, GREY, 1.5, head=8)
        s.arrow(x0, 318, x0, 56, GREY, 1.5, head=8)
        s.text(x0 - 8, 87, '1', at='end', size=14)
        s.text(x0 - 6, p(0, .25)[1] + 5, '¼', at='end')
        s.text(x0 + 268, 267, 'x', at='start')
        s.text(x0 + 230, 338, '1', size=14)
        s.line(x0 + 230, 262, x0 + 230, 322, GREY, 1, '2 4')
        s.text(x0 + 115, 36, name, bold=True, size=18)
    for n in (1, 2, 5, 10):
        s.line(60, 262, 290, 262 - 180 / n, BLUE if n >= 5 else ORANGE, 2.5)
        s.text(298, 262 - 180 / n + {5: -2, 10: 2}.get(n, 4), f'n = {n}', at='start', size=14)
    q = lambda x, y: (400 + 230 * x, 262 - 180 * y)
    for n, w in ((1, .4), (3, .62), (10, .85), (40, .955)):
        s.curve([q(i / 400, (i / 400) ** n) for i in range(401)], ORANGE, 2.5)
        a, b = q(w, w ** n)
        s.rect(a - 11, b - 11, 22, 20, '#fff', r=4, opacity=.95)
        s.text(a, b + 5, n, size=14, bold=True)
    s.rect(624, q(0, 1.25)[1], 12, 90, BLUE, opacity=.25)
    for y in (.75, 1.25):
        s.line(620, q(0, y)[1], 640, q(0, y)[1], GREY, 1.5)
    s.dot(*q(1, 1), INK, 6)
    s.line(*q(0, 0), 622, 262, INK, 3)
    s.ring(630, 262, 6, colour=INK, width=2.5, dash='')
    return s


def six(t, num):
    s = Sheet(700, 330)
    f = lambda x: 210 - .16 * (x - 100) - 14 * sin((x - 100) / 90)
    g = lambda x: f(x) - 62 + 10 * sin(x / 70)
    a, b = 230, 480
    xs = range(60, 641, 4)
    s.curve([(x, f(x)) for x in xs], INK, 2.5)
    s.curve([(x, g(x)) for x in xs], BLUE, 2.5)
    s.line(a, f(a), a, g(a), ORANGE, 7)
    s.curve([(x, g(x)) for x in range(a, b + 1, 5)], ORANGE, 7)
    s.line(b, g(b), b, f(b), ORANGE, 7)
    for x, y in ((a, f(a)), (b, f(b))):
        s.dot(x, y, INK, 7)
        s.line(x, y, x, 280, GREY, 1.2, '3 5')
    s.arrow(60, 280, 660, 280, GREY, 1.5, head=8)
    s.text(a, 302, t['t'], italic=True)
    s.text(b, 302, t['noon'])
    s.text(a - 14, (f(a) + g(a)) / 2 + 5, t['p1'], at='end')
    s.text((a + b) / 2, g((a + b) / 2) - 16, t['p2'])
    s.text(b + 14, (f(b) + g(b)) / 2 + 5, t['p3'], at='start')
    s.text(62, 246, t['f'], at='start')
    s.text(62, 116, 'f', at='start')
    s.text(68, 121, 'N', at='start', size=14)
    s.text(82, 116, t['fn'], at='start')
    return s


def seven(t, num):
    s = Sheet(700, 290)
    for x0, name in ((20, t['frac']), (360, t['lib'])):
        s.rect(x0, 60, 320, 200, SAND, INK, 2, r=14)
        s.text(x0 + 160, 44, name, bold=True)
    for k in range(9):
        r = .62 ** k
        s.dot(210 - 160 * r, 160 + 62 * r * sin(2.2 * k + 1), ORANGE, 6 - k * .3)
        s.dot(550 - 160 * r, 160 + 62 * r * sin(2.2 * k + 1), BLUE, 6 - k * .3)
    s.ring(218, 160, 9, colour=INK, width=2.5, dash='')
    s.text(236, 166, t['hole'], at='start')
    s.dot(560, 160, INK, 9)
    s.text(578, 166, t['f1'], at='start', italic=True, size=18)
    return s


def eight(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, (pic, title) in enumerate(zip((one, two, three, four, five, six, seven, eight), t['titles'], strict=True), 1):
        pic(t, num).save(f'{i:02d}', lang, title)


both(draw, TEXT)
