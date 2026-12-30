"""The eight pictures of N1 5.4: a pond, a wheel, a mill and one centimetre for a duck."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import pond

BRASS, GREEN, RED = '#b8892b', '#398d76', '#b5493f'
GELSOTH = ('bernard', dict(coat='#3d5a66', hair='#9b9b96'))
TEXT = {
    'en': dict(
        river='river', nest='nest: 41 cm', water='water: 40 cm', wheel='wheel: 16', x='wheel (notches)', y='pond (cm)', noon='noon', hole='no value', blot='wrong value', jump='no limit', good='nothing missing', mill='mill (turns a minute)', pondcm='pond (cm)', click='only 16 is in the window', line='nest', to='to',
        road=[('Is there a value?', 'f(a), at the place'), ('Is there a limit?', 'ask the neighbours'), ('The same number?', 'then continuous'), ('Built from good parts?', 'then no bet is needed'), ('No near neighbours?', 'then always continuous')],
        titles=['A pond with reeds and a duck on her nest. A gate with a wheel lets in water from the river. The water is at 40 cm, the nest at 41 cm',
                'The curve of the pond height, with a band from 39 to 41 cm and a window from 15.21 to 16.81 notches',
                'Four small curves: one with a hole, one with a blot away from the curve, one with a jump, one without a fault',
                'The curve of the pond at 100, 16, 1 and 0 notches. Bands of the same height, windows that are narrower to the right',
                'Single points at whole notches. The window of half a notch around 16 holds only one point',
                'Three scales for wheel, pond and mill. Intervals of 0.7 notches, 0.9 cm and 1 turn are joined',
                'The curve of the pond passes below the line of 41 in a whole window around 16 notches',
                'Three questions in a row: is there a value, is there a limit, are they the same number. Two shortcuts: built from good parts, or no near neighbours']),
    'vi': dict(
        river='sông', nest='tổ: 41 cm', water='nước: 40 cm', wheel='bánh xe: 16', x='bánh xe (nấc)', y='nước ao (cm)', noon='trưa', hole='không có giá trị', blot='giá trị lệch', jump='không có giới hạn', good='không thiếu gì', mill='cối xay (vòng mỗi phút)', pondcm='nước ao (cm)', click='trong khoảng chỉ có số 16', line='tổ vịt', to='đến',
        road=[('Có giá trị không?', 'f(a), ngay tại chỗ đó'), ('Có giới hạn không?', 'hỏi các láng giềng'), ('Hai số bằng nhau?', 'thế là liên tục'), ('Ghép từ phần tốt?', 'khỏi cần đánh cược'), ('Không láng giềng gần?', 'luôn luôn liên tục')],
        titles=['Cái ao có lau sậy và chị vịt nằm trên tổ. Cửa cống có bánh xe cho nước sông vào. Nước ở mức 40 cm, tổ ở 41 cm',
                'Đường cong mực nước ao, có dải từ 39 đến 41 cm và khoảng từ 15,21 đến 16,81 nấc',
                'Bốn đường cong nhỏ: một đường có lỗ, một đường có vết mực nằm lệch, một đường có bước nhảy, một đường không thiếu gì',
                'Đường cong mực nước ao tại 100, 16, 1 và 0 nấc. Các dải cao như nhau, các khoảng hẹp dần về bên phải',
                'Các điểm rời ở những nấc nguyên. Khoảng rộng nửa nấc mỗi bên quanh 16 chỉ chứa một điểm',
                'Ba thang đo cho bánh xe, nước ao và cối xay. Các khoảng 0,7 nấc, 0,9 cm và 1 vòng được nối với nhau',
                'Đường cong mực nước ao nằm dưới vạch 41 trong cả một khoảng quanh 16 nấc',
                'Ba câu hỏi nối nhau: có giá trị không, có giới hạn không, hai số có bằng nhau không. Hai lối tắt: ghép từ các phần tốt, hoặc không có láng giềng gần']),
}


def graph(s, x0, y0, w, h, xs, ys, xticks, yticks, num, names=('', '')):
    """A frame with its lower left corner at (x0, y0). It returns the map from a point (x, y) to its place on the sheet."""
    def p(x, y):
        return x0 + w * float(x - xs[0]) / (xs[1] - xs[0]), y0 - h * float(y - ys[0]) / (ys[1] - ys[0])
    for x in xticks:
        s.line(p(x, ys[0])[0], y0, p(x, ys[0])[0], y0 - h, PALE, 1)
        s.text(p(x, ys[0])[0], y0 + 20, num(x, 1) if x % 1 else num(x), size=14)
    for y in yticks:
        s.line(x0, p(xs[0], y)[1], x0 + w, p(xs[0], y)[1], PALE, 1)
        s.text(x0 - 8, p(xs[0], y)[1] + 5, num(y), at='end', size=14)
    s.line(x0, y0, x0 + w, y0, INK, 1.6)
    s.line(x0, y0, x0, y0 - h, INK, 1.6)
    s.text(x0 + w / 2, y0 + 42, names[0], size=15)
    s.text(x0 - 8, y0 - h - 12, names[1], at='start', size=15)
    return p


def curve(p, a, b, n=80):
    """The curve of the pond. The points lie closer together at the left, where it is steep."""
    return [p(a + (b - a) * (k / n) ** 2, pond(a + (b - a) * (k / n) ** 2)) for k in range(n + 1)]


def ring(s, xy, colour=BLUE):
    s.dot(*xy, colour, 7)
    s.dot(*xy, '#fff', 4.5)


def wheel(s, x, y, r):
    s.dot(x, y, GREY, r)
    s.dot(x, y, '#fff', r - 5)
    for k in range(8):
        a = k * pi / 4
        s.line(x, y, x + (r + 5) * cos(a), y + (r + 5) * sin(a), GREY, 3.5)
    s.dot(x, y, GREY, 5)


def duck(s, x, y):
    """A duck on her nest. The bottom of the nest is at y."""
    s.poly([(x - 46, y - 16), (x + 46, y - 16), (x + 34, y), (x - 34, y)], BRASS, INK, 1.4)
    s.add(f'<ellipse cx="{x - 2}" cy="{y - 28}" rx="33" ry="17" fill="#8a6a4d" stroke="{INK}" stroke-width="1.4"/>',
          f'<path d="M{x - 32} {y - 34} L{x - 48} {y - 46} L{x - 24} {y - 42} Z" fill="#8a6a4d" stroke="{INK}" stroke-width="1.2"/>',
          f'<circle cx="{x + 26}" cy="{y - 52}" r="13" fill="#6f523a" stroke="{INK}" stroke-width="1.4"/>',
          f'<path d="M{x + 37} {y - 56} L{x + 56} {y - 50} L{x + 38} {y - 45} Z" fill="{ORANGE}" stroke="{INK}" stroke-width="1.2"/>')
    s.dot(x + 30, y - 55, '#fff', 3)
    s.dot(x + 31, y - 55, INK, 1.6)
    for k in range(-40, 44, 9):
        s.line(x + k, y - 14, x + k * .8 + 5, y - 2, '#8b6720', 1.1)


def scene(t, num):
    s = Sheet(700, 340)
    s.poly([(0, 110), (150, 110), (150, 300), (0, 300)], BLUE, None, opacity=.45)
    s.text(70, 210, t['river'], size=17)
    s.poly([(150, 90), (172, 90), (172, 268), (150, 268)], SAND, INK, 2)
    s.poly([(172, 212), (640, 212), (600, 300), (150, 300), (150, 268), (172, 268)], BLUE, None, opacity=.35)
    s.poly([(0, 300), (600, 300), (664, 160), (700, 160), (700, 340), (0, 340)], '#e3d9c3', None)
    s.line(172, 300, 600, 300, INK, 2)
    s.line(600, 300, 664, 160, INK, 2)
    s.line(664, 160, 700, 160, INK, 2)
    s.line(172, 212, 640, 212, BLUE, 2.5)
    s.line(161, 90, 161, 52, INK, 4)
    wheel(s, 161, 46, 26)
    s.text(200, 40, t['wheel'], at='start', bold=True)
    for x, h, lean in ((436, 130, 4), (450, 160, -3), (468, 140, 5), (560, 150, -4), (574, 120, 3), (586, 156, 5)):
        s.line(x, 300, x + lean, 300 - h, GREEN, 3)
        s.line(x + lean, 300 - h, x + lean, 282 - h, '#8a5a35', 6)
    duck(s, 515, 194)
    s.line(172, 194, 470, 194, RED, 1.6, '6 5')
    s.text(312, 184, t['nest'], size=16)
    s.text(312, 234, t['water'], size=16)
    s.rect(0, 98, 150, 8, SAND, INK, 1.5)
    s.line(24, 106, 24, 300, INK, 3)
    s.line(118, 106, 118, 300, INK, 3)
    s.add(kit.person(GELSOTH, 82, 96, .55))
    return s


def bet(t, num):
    s = Sheet(700, 340)
    p = graph(s, 80, 280, 580, 230, (10, 22), (32, 47), (10, 12, 14, 16, 18, 20, 22), (35, 39, 40, 41, 45), num, (t['x'], t['y']))
    a, b = p(15.21, 41), p(16.81, 39)
    s.rect(80, a[1], 580, b[1] - a[1], ORANGE, opacity=.18)
    s.rect(a[0], 50, b[0] - a[0], 230, BLUE, opacity=.15)
    s.curve(curve(p, 10.3, 22), BLUE, 3)
    s.dot(*p(16, 40), INK, 6)
    s.text(a[0] - 6, 70, num(15.21, 2), at='end', size=15)
    s.text(b[0] + 6, 70, num(16.81, 2), at='start', size=15)
    return s


def four(t, num):
    s = Sheet(700, 230)
    for i, word in enumerate((t['hole'], t['blot'], t['jump'], t['good'])):
        x = 20 + i * 170
        s.rect(x, 40, 150, 130, SAND, INK, 1.5, r=6)
        s.line(x + 75, 40, x + 75, 170, PALE, 2)
        s.text(x + 75, 28, t['noon'], size=14)
        s.text(x + 75, 196, word, size=16, bold=True)
        if i == 2:
            s.line(x, 125, x + 75, 125, BLUE, 3)
            s.line(x + 75, 85, x + 150, 85, BLUE, 3)
            ring(s, (x + 75, 125))
            s.dot(x + 75, 85, BLUE, 6)
            continue
        s.curve([(x + k * 7.5, 120 - 25 * (k / 20) - 14 * (k / 20) ** 2 + 8) for k in range(21)], BLUE, 3)
        y = 112
        if i < 2:
            ring(s, (x + 75, y))
        if i == 1:
            s.dot(x + 75, 62, INK, 7)
        if i == 3:
            s.dot(x + 75, y, BLUE, 7)
    return s


def places(t, num):
    s = Sheet(700, 300)
    for i, (a, xs, lo, hi) in enumerate(((100, (97.7, 102.6), 98.01, 102.01), (16, (14.3, 17.7), 15.21, 16.81), (1, (0, 3.4), .81, 1.21), (0, (-.4, 3), 0, .01))):
        x0, v = 44 + i * 172, pond(a)
        p = graph(s, x0, 230, 120, 170, xs, (v - 3, v + 3), (a,), (v,), num)
        top, low = p(0, v + 1)[1], p(0, v - 1)[1]
        s.rect(x0, top, 120, low - top, ORANGE, opacity=.2)
        l, r = p(lo, 0)[0], p(hi, 0)[0]
        s.rect(l, 60, max(r - l, 1.6), 170, BLUE, opacity=.3 if r - l > 3 else .9)
        lim = min(xs[1], ((v + 3) / 10) ** 2)
        start = max(xs[0], ((v - 3) / 10) ** 2 if v > 3 else 0)
        s.curve(curve(p, start, lim), BLUE, 2.8)
        s.dot(*p(a, v), INK, 5)
        s.text(x0 + 60, 44, f'{num(lo, 2) if lo % 1 else lo} {t["to"]} {num(hi, 2)}', size=14, bold=True)
    s.text(350, 284, t['x'], size=15)
    return s


def clicks(t, num):
    s = Sheet(700, 320)
    p = graph(s, 80, 260, 580, 200, (12, 20), (32, 47), range(12, 21), (35, 40, 45), num, (t['x'], t['y']))
    a, b = p(15.5, 0)[0], p(16.5, 0)[0]
    s.rect(a, 60, b - a, 200, BLUE, opacity=.17)
    for k in range(12, 21):
        s.dot(*p(k, pond(k)), BLUE if k != 16 else INK, 6)
    s.text((a + b) / 2, 46, t['click'], size=15)
    return s


def chain(t, num):
    s = Sheet(700, 330)
    scales = ((120, t['x'], 16, .7), (350, t['pondcm'], 40, .9), (580, t['mill'], 20, 1))
    ends = []
    for x, word, mid, half in scales:
        def q(v, mid=mid):
            return 160 - (v - mid) * 66
        s.line(x, 45, x, 275, INK, 2)
        s.rect(x - 11, q(mid + half), 22, q(mid - half) - q(mid + half), ORANGE, INK, 1.2, opacity=.75)
        s.dot(x, 160, INK, 5)
        for v in (mid - half, mid, mid + half):
            s.text(x + (-18 if x < 200 else 18), q(v) + 5, num(v), at='end' if x < 200 else 'start', size=15)
        s.text(x, 306, word, size=15, bold=True)
        ends.append((x, q(mid + half), q(mid - half)))
    for (x1, a1, b1), (x2, a2, b2) in zip(ends, ends[1:], strict=False):
        s.poly([(x1 + 11, a1), (x2 - 11, a2), (x2 - 11, b2), (x1 + 11, b1)], ORANGE, None, opacity=.15)
        s.arrow(x2 - 35, 135, x1 + 75, 135, GREY, 2)
    return s


def margin(t, num):
    s = Sheet(700, 320)
    p = graph(s, 80, 260, 580, 200, (14, 18), (37, 43), (14, 15, 15.6, 16, 16.4, 17, 18), (38, 40, 41, 42), num, (t['x'], t['y']))
    s.rect(p(15.6, 0)[0], 60, p(16.4, 0)[0] - p(15.6, 0)[0], 200, BLUE, opacity=.15)
    s.line(*p(14, 41), *p(18, 41), RED, 2.2, '7 5')
    s.text(90, p(14, 41)[1] - 8, t['line'], at='start', size=15)
    s.curve(curve(p, 14, 18), BLUE, 3)
    s.arrow(*p(16, 40), *p(16, 40.96), INK, 2)
    s.dot(*p(16, 40), INK, 6)
    s.text(p(16, 40)[0] + 10, p(16, 40.5)[1] + 2, '1 cm', at='start', size=15)
    return s


def road(t, num):
    """Three questions with arrows between them, and below them two shortcuts without arrows."""
    s = Sheet(700, 200)
    s.road(t['road'][:3], w=196)
    for i, (title, line) in enumerate(t['road'][3:]):
        x = 134 + i * 236
        s.rect(x, 114, 196, 68, '#fff', INK, r=9)
        s.text(x + 98, 143, title, bold=True)
        s.text(x + 98, 165, line, size=14)
    return s


def draw(lang, t, num):
    pictures = (scene, bet, four, places, clicks, chain, margin, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
