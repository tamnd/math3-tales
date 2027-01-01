"""The pictures of N2 3.4: one metre on two circles, lids in the bend, the circle through three places, the jammed lid, and the teeth of x^3 - x."""
from math import cos, pi, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, Plane, Sheet, both
from sums import disc, side, through_three

TEXT = {
    'en': dict(turned=['turned by 1', 'turned by 0.5'], radius='radius', big='drawn larger', wall='wall', circle='circle', one='1 m', h='h', right='turns right', left='turns left', none='(0, 0)', teeth='teeth 0.1·|k| long',
               jam='radius 0.707, jammed', kiss='radius √2, kissing', place='(1/2, 1/4)', lid=['r = 0.3', 'r = 0.5', 'r = 1'],
               steps=[('the arrow turns', 'so much in one metre'), ('a bend number', 'for each place'), ('a circle', 'radius 1 over the number')],
               titles=['One metre of walking on a small and on a large circle', 'Three lids at the tip of the bend', 'Circles through three places that come together',
                       'The jammed lid, the kissing circle, and the place where it crosses the wall', 'The path x³ − x with teeth on the outer side', 'The road of the section']),
    'vi': dict(turned=['xoay 1', 'xoay 0,5'], radius='bán kính', big='phóng to', wall='tường', circle='đường tròn', one='1 m', h='h', right='rẽ phải', left='rẽ trái', none='(0; 0)', teeth='răng dài 0,1·|k|',
               jam='bán kính 0,707, bị kẹt', kiss='bán kính √2, mật tiếp', place='(1/2; 1/4)', lid=['r = 0,3', 'r = 0,5', 'r = 1'],
               steps=[('mũi tên xoay', 'bao nhiêu trong một mét'), ('một số cong', 'cho mỗi chỗ'), ('một đường tròn', 'bán kính 1 chia số ấy')],
               titles=['Đi một mét trên đường tròn nhỏ và trên đường tròn to', 'Ba chiếc nắp ở đỉnh khúc cua', 'Các đường tròn qua ba chỗ đang chụm lại',
                       'Chiếc nắp bị kẹt, đường tròn mật tiếp, và chỗ nó cắt qua tường', 'Con đường x³ − x với những chiếc răng ở phía ngoài', 'Con đường của bài']),
}


def bend(s, p, a, b, width=3.5):
    s.curve([p(a + (b - a) * k / 100, (a + (b - a) * k / 100) ** 2) for k in range(101)], BLUE, width)


def metre(t, num):
    s = Sheet(700, 295)
    u = 90
    for r, x, y, k in ((1, 130, 150, 0), (2, 430, 240, 1)):
        a0, a1 = pi / 2 - .3 / r, pi / 2 - .3 / r + 1 / r
        s.ring(x, y, r * u, colour=PALE, width=3, dash='') if r == 1 else s.curve([(x + r * u * cos(v * pi / 180), y - r * u * sin(v * pi / 180)) for v in range(-8, 189)], PALE, 3)
        s.curve([(x + r * u * cos(a0 + (a1 - a0) * j / 40), y - r * u * sin(a0 + (a1 - a0) * j / 40)) for j in range(41)], BLUE, 6)
        for a, colour in ((a0, INK), (a1, ORANGE)):
            X, Y = x + r * u * cos(a), y - r * u * sin(a)
            s.line(x, y, X, Y, GREY, 1.2, '5 5')
            s.arrow(X, Y, X - 62 * sin(a), Y - 62 * cos(a), colour, 3.5)
            s.dot(X, Y, INK, 5)
        s.dot(x, y, GREY, 4)
        s.text(x, 282, f'{t["radius"]} {r} m: {t["turned"][k]}', bold=True)
        s.text(x - 6, y - r * u + 26, t['one'], size=15)
    return s


def lids(t, num):
    s = Sheet(700, 300)
    for k, (r, name) in enumerate(zip((.3, .5, 1), t['lid'], strict=True)):
        x0, u = 118 + 232 * k, 98
        p = Plane(x0, 262, u)
        low = 2 * r - 1 if r > .5 else 0  # a large lid hangs where its edge meets the wall
        h = r if r <= .5 else r * r + .25
        bend(s, p, -1.08, 1.08)
        s.ring(*p(0, h), r * u, colour=ORANGE, width=3, dash='')
        s.dot(*p(0, h), ORANGE, 4)
        if low:
            x = sqrt(h - .5)
            for v in (-x, x):
                s.dot(*p(v, v * v), INK, 6)
        else:
            s.dot(*p(0, 0), INK, 6)
        s.text(x0, 292, name, bold=True)
    return s


def three(t, num):
    s = Sheet(700, 265)
    for k, h in enumerate((.5, .3, .1)):
        u = 69
        p = Plane(150 + 232 * k, 212, u)
        bend(s, p, -1.55, 1.2)
        r, x, y = through_three(h)
        s.ring(*p(x, y), r * u, colour=ORANGE, width=2.5, dash='')
        for v in (.5 - h, .5, .5 + h):
            s.dot(*p(v, v * v), INK, 5.5)
        s.dot(*p(x, y), ORANGE, 4)
        s.text(116 + 232 * k, 254, f'h = {num(h)}: {num(r, 4)}', bold=True)
    return s


def jammed(t, num):
    s = Sheet(700, 312)
    u = 76
    p = Plane(110, 250, u)
    bend(s, p, -1.3, 1.3)
    s.ring(*p(0, .75), sqrt(.5) * u, colour=ORANGE, width=3, dash='')
    for v in (-.5, .5):
        s.dot(*p(v, .25), INK, 5)
    s.text(110, 300, t['jam'], size=15, bold=True)
    p = Plane(375, 250, u)
    bend(s, p, -1.68, 1.3)
    s.ring(*p(-.5, 1.25), sqrt(2) * u, colour=ORANGE, width=3, dash='')
    s.line(*p(-.5, 1.25), *p(.5, .25), GREY, 1.5, '5 5')
    s.dot(*p(-.5, 1.25), ORANGE, 5)
    s.dot(*p(.5, .25), INK, 5)
    x, y = p(-.5, 1.25)
    s.text(x, y - 12, f'(−1/2{t["place"][4]} 5/4)', size=14)
    s.text(350, 300, t['kiss'], size=15, bold=True)
    # the square around (1/2, 1/4), two and a half times as large
    half, big = .55, 2.5 * u
    x, y = p(.5, .25)
    s.rect(x - half * u, y - half * u, 2 * half * u, 2 * half * u, stroke=GREY, width=1.2)
    X, Y = 590, 150
    q = Plane(X - .5 * big, Y + .25 * big, big)
    w = half * big
    s.rect(X - w, Y - w, 2 * w, 2 * w, stroke=GREY, width=1.2)
    inside = lambda way: [(a, b) for a, b in way if abs(a - X) <= w and abs(b - Y) <= w]
    s.curve(inside([q(k / 400, (k / 400) ** 2) for k in range(-40, 401)]), BLUE, 3)
    s.curve(inside([q(-.5 + sqrt(2) * cos(a / 400), 1.25 + sqrt(2) * sin(a / 400)) for a in range(-628, 200)]), ORANGE, 2.5)
    s.text(X - w + 8, Y + 30, t['wall'], BLUE, at='start', size=14)
    s.text(X - w + 46, Y + w - 10, t['circle'], ORANGE, at='start', size=14)
    s.dot(X, Y, INK, 6)
    s.text(X + 14, Y + 16, t['place'], at='start', size=14)
    s.text(X, 300, t['big'], size=15, bold=True)
    return s


def teeth(t, num):
    s = Sheet(700, 400)
    u = 190
    p = Plane(350, 200, u)
    f = lambda v: v**3 - v
    for k in range(-26, 27):
        v = k / 20
        g = 3 * v * v - 1
        c, d = 1 / sqrt(1 + g * g), g / sqrt(1 + g * g)
        q = .1 * side(v)
        # the tooth stands on the outer side: minus k times the arrow turned to the left
        s.line(*p(v, f(v)), *p(v + q * d, f(v) - q * c), ORANGE, 2)
    s.curve([p(k / 50, f(k / 50)) for k in range(-65, 66)], BLUE, 3.5)
    s.dot(*p(0, 0), INK, 6)
    s.text(364, 196, t['none'], at='start', size=15)
    s.text(p(-.58, 0)[0], p(0, .05)[1], t['right'], bold=True)
    s.text(p(.58, 0)[0], p(0, -.1)[1], t['left'], bold=True)
    s.text(20, 30, t['teeth'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 96)
    s.road(t['steps'])
    return s


PICTURES = [metre, lids, three, jammed, teeth, road]
assert disc(.5, .1) > .01


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
