"""Pictures of the workshop of Chapter 12: two pages of wind, the eight, the bowl and the six squares."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import PLACES, eight, hill, ring

TEXT = {
    "en": dict(
        sep=",", hill="wind (y, x)", ring="wind (−y, x)", pole="pole", start="start", one="distance 1", two="distance 2", middle="middle",
        t1="Two pages of wind", t2="A lying eight and three places", t3="Two leaves in a bowl", t4="A field of six squares"),
    "vi": dict(
        sep=";", hill="gió (y; x)", ring="gió (−y; x)", pole="cột", start="xuất phát", one="khoảng cách 1", two="khoảng cách 2", middle="tâm",
        t1="Hai trang gió", t2="Hình số tám nằm ngang và ba chỗ", t3="Hai lá trà trong bát nước", t4="Thửa ruộng sáu ô vuông"),
}

# where on the eight the finger starts
START = 80


def pair(t, num, x, y):
    return f"({num(x)}{t['sep']} {num(y)})"


def leaf(s, x, y, turn):
    """A tea leaf."""
    c, v = cos(turn), sin(turn)
    def q(a, b):
        return f'{x + a * c - b * v:.1f} {y + a * v + b * c:.1f}'
    s.path(f'M{q(-15, 0)}Q{q(0, -11)} {q(15, 0)}Q{q(0, 11)} {q(-15, 0)}Z', fill='#5b8c3a', stroke=INK, width=1.3)


def draw(lang, t, num):
    # 1. the two pages
    s = Sheet(700, 320)
    for j, (wind, name) in enumerate(((hill, "hill"), (ring, "ring"))):
        x0 = 50 + 350 * j
        def p(x, y, x0=x0):
            return x0 + 82 * x, 256 - 82 * y
        for i in range(4):
            s.line(*p(i, 0), *p(i, 2), PALE, 1.5)
        for k in range(3):
            s.line(*p(0, k), *p(3, k), PALE, 1.5)
        for i in range(4):
            for k in range(3):
                u, v = wind(i, k)
                s.dot(*p(i, k), GREY, 3.5)
                if u or v:
                    s.arrow(*p(i, k), *p(i + u / 5, k + v / 5), BLUE, 2.6, head=9)
        s.dot(*p(0, 0), INK, 7)
        s.text(p(1.5, 0)[0], 28, t[name], bold=True)
        s.text(*p(0, -.32), pair(t, num, 0, 0), size=14)
        s.text(*p(3, -.32), pair(t, num, 3, 0), size=14)
        s.text(p(0, 2)[0] + (0 if j == 0 else 14), p(0, 2)[1] - 14, pair(t, num, 0, 2), size=14)
    s.line(350, 20, 350, 300, PALE, 1.5)
    s.save("01", lang, t["t1"])

    # 2. the eight
    s = Sheet(700, 320)
    def m(x, y):
        return 350 + 145 * x, 150 - 125 * y
    s.curve([m(*eight(2 * pi * k / 160)) for k in range(161)], INK, 3.2)
    for k in (14, 62, 94, 142):
        s.arrow(*m(*eight(2 * pi * k / 160)), *m(*eight(2 * pi * (k + 2) / 160)), INK, 3, head=15)
    a, b = m(*eight(2 * pi * START / 160))
    s.dot(a, b, INK, 7)
    s.text(a - 14, b + 5, t["start"], at='end', size=15)
    for (name, (x, y)), colour in zip(PLACES.items(), (BLUE, ORANGE, '#5b8c3a'), strict=True):
        a, b = m(x, y)
        s.rect(a - 11, b - 10, 22, 30, fill='#fff', stroke=colour, width=2.4, r=4)
        s.rect(a - 8, b - 20, 16, 10, fill=colour, stroke=colour, width=1, r=3)
        s.text(a + 28, b + 12, name, colour=colour, bold=True, size=22)
    s.save("02", lang, t["t2"])

    # 3. the bowl
    s = Sheet(700, 340)
    cx, cy, u = 350, 170, 62
    s.dot(cx, cy, '#d9c7a8', 160)
    s.dot(cx, cy, '#dcecf5', 146)
    for r in (1, 2):
        s.ring(cx, cy, u * r, colour=BLUE, width=1.8, dash='6 5')
        a = .25 * pi
        x, y = cx + u * r * cos(a), cy - u * r * sin(a)
        s.arrow(x + 6, y + 6, x - 4, y - 4, BLUE, 2.2, head=11)
        leaf(s, cx + u * r, cy, pi / 2)
    s.dot(cx, cy, INK, 5)
    s.text(cx, cy + 24, t["middle"], size=14)
    s.line(cx + u, cy + 18, 545, 262, GREY, 1.3)
    s.line(cx + 2 * u + 13, cy - 8, 545, 100, GREY, 1.3)
    s.text(550, 268, t["one"], at='start', size=15)
    s.text(550, 104, t["two"], at='start', size=15)
    s.save("03", lang, t["t3"])

    # 4. the six squares
    s = Sheet(700, 330)
    def f(x, y):
        return 170 + 120 * x, 276 - 120 * y
    s.poly([f(0, 0), f(3, 0), f(3, 2), f(0, 2)], fill=SAND)
    for a, b in (((1, 0), (1, 2)), ((2, 0), (2, 2)), ((0, 1), (3, 1))):
        s.line(*f(*a), *f(*b), GREY, 2)
    for i in range(3):
        for k in range(2):
            a, b = f(i + .5, k + .5)
            c = [(a - 42, b + 42), (a + 42, b + 42), (a + 42, b - 42), (a - 42, b - 42)]
            for n in range(4):
                s.arrow(*c[n], *c[(n + 1) % 4], BLUE, 1.9, head=10)
            s.text(a, b + 8, num(2), colour=BLUE, bold=True, size=22)
    for (a, b), (c, d) in (((0, 0), (3, 0)), ((3, 0), (3, 2)), ((3, 2), (0, 2)), ((0, 2), (0, 0))):
        s.arrow(*f(a, b), *f(c, d), ORANGE, 5, head=17)
    s.text(f(1.5, 0)[0], 312, num(12), colour=ORANGE, bold=True, size=24)
    s.add(kit.person("alice", 622, 300, 1, look=-1), kit.person("oliver", 82, 300, 1, look=1))
    s.save("04", lang, t["t4"])


both(draw, TEXT)
