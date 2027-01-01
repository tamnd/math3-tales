"""Pictures of tale 12.6: the turn of a thread, the spiral stair, and one path round three poles."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import POLES, loop, professor, turn, wind

TEXT = {
    "en": dict(
        sep=",", d1="distance 1", d2="distance 2", a1="turn about 0.4", a2="turn about 0.2", step="step 0.4", start="start, height 0", floor="one floor: 2π", pole="pole",
        rounds="rounds", way="the way", first="first round", second="second round", back="one round back", end="end: 1",
        road=[("The thread", "the turn of a small step"), ("The wind of the turn", "strength 1/r"), ("Test passed", "and still 2π a round"),
              ("The spiral stair", "one point is missing"), ("The hedge", "the hill comes back"), ("Winding number", "whole rounds, with signs")],
        t1="The same step at two distances", t2="The wind of the turn", t3="A spiral stair round the pole", t4="The turn of the thread in one morning",
        t5="One path and three poles", t6="The road so far"),
    "vi": dict(
        sep=";", d1="khoảng cách 1", d2="khoảng cách 2", a1="quay khoảng 0{,}4", a2="quay khoảng 0{,}2", step="bước 0{,}4", start="bắt đầu, độ cao 0", floor="một tầng: 2π", pole="cột",
        rounds="số vòng", way="đường đi", first="vòng thứ nhất", second="vòng thứ hai", back="ngược lại một vòng", end="cuối: 1",
        road=[("Sợi len", "góc quay của một bước nhỏ"), ("Gió góc", "mạnh 1/r"), ("Qua phép thử", "mà mỗi vòng vẫn cho 2π"),
              ("Cầu thang xoắn", "thiếu một điểm"), ("Hàng rào cây", "quả đồi trở lại"), ("Số vòng quấn", "tròn vòng, có kèm dấu")],
        t1="Cùng một bước ở hai khoảng cách", t2="Gió góc", t3="Cầu thang xoắn quanh cột", t4="Góc quay của sợi len trong một buổi sáng",
        t5="Một đường đi và ba cây cột", t6="Con đường đã đi"),
}


def pair(t, num, x, y):
    return f"({num(x)}{t['sep']} {num(y)})"


def draw(lang, t, num):
    t = {k: v.replace("{,}", ",") if isinstance(v, str) else v for k, v in t.items()}
    # 1. the same step at two distances
    s = Sheet(700, 210)
    for x0, far, dist, ang in ((70, 1, "d1", "a1"), (350, 2, "d2", "a2")):
        u, y0 = 145, 130
        px, py = x0 + far * u, y0 - .4 * u
        s.poly([(x0, y0), (x0 + far * u, y0), (px, py)], fill=SAND)
        s.line(x0, y0, x0 + far * u, y0, BLUE, 3)
        s.line(x0, y0, px, py, BLUE, 3)
        s.arrow(x0 + far * u, y0, px, py + 3, ORANGE, 4)
        s.curve([(x0 + 60 * cos(k * .038 / far), y0 - 60 * sin(k * .038 / far)) for k in range(11)], INK, 2)
        s.dot(x0, y0, INK, 8)
        s.text(x0 + far * u / 2, y0 + 30, t[dist], size=16)
        s.text(x0 + far * u / 2, y0 + 54, t[ang], bold=True, size=16)
        s.text(px + 8, py - 12, t["step"], colour=ORANGE, size=15, at='middle')
        s.text(x0, y0 + 30, t["pole"], size=14)
    s.save("01", lang, t["t1"])

    # 2. the wind of the turn
    s = Sheet(700, 470)
    p = s.plane(350, 235, 62, (-4, 4), (-3, 3), names=("x", "y"), numbers=False)
    for i in range(-4, 5):
        s.text(p(i, 0)[0], 450, num(i), GREY, size=14)
    for i in range(-3, 4):
        s.text(78, p(0, i)[1] + 5, num(i), GREY, at="end", size=14)
    for i in range(-4, 5):
        for k in range(-3, 4):
            if (i, k) != (0, 0):
                u, v = wind(i, k)
                s.arrow(*p(i - .42 * u, k - .42 * v), *p(i + .42 * u, k + .42 * v), BLUE, 2.4, head=8)
    s.dot(*p(0, 0), INK, 9)
    s.save("02", lang, t["t2"])

    # 3. the spiral stair
    s = Sheet(700, 350)
    cx, cy, rx, ry, floor = 330, 272, 190, 48, 165
    def q(k, r=1.0, lift=True):
        a = 2 * pi * k / 24
        return cx + r * rx * cos(a - .9), cy - r * ry * sin(a - .9) - (floor * k / 24 if lift else 0)
    s.ring(cx, cy, rx, ry, GREY, 1.5, '4 5')
    post = (s.line, (cx, cy, cx, 30, '#8a6a4a', 9))
    order = sorted(range(24), key=lambda k: q(k + .5, lift=False)[1])
    done = False
    for k in order:
        if not done and q(k + .5, lift=False)[1] > cy:
            post[0](*post[1])
            done = True
        h = floor * k / 24
        a, b, c, d = q(k, 1, False), q(k + 1, 1, False), q(k + 1, .45, False), q(k, .45, False)
        top = [(x, y - h) for x, y in (a, b, c, d)]
        rise = [(x, y - h) for x, y in (a, b)] + [(x, y - h + 7) for x, y in (b, a)]
        s.poly(rise, fill='#a8794f', stroke=INK, width=1)
        s.poly(top, fill='#e9cfa4', stroke=INK, width=1.2)
    x, y = q(0, 1, False)
    s.line(x, y, 556, y, GREY, 1.5, dash='4 5')
    s.line(x, y - floor, 556, y - floor, GREY, 1.5, dash='4 5')
    s.arrow(550, y, 550, y - floor + 2, ORANGE, 3)
    s.dot(x, y, BLUE, 7)
    s.dot(x, y - floor, ORANGE, 7)
    s.text(560, y - floor / 2, t["floor"], at='start', bold=True, size=15)
    s.text(x, y + 26, t["start"], size=15)
    s.add(kit.person("oliver", 70, 330, 1, look=1))
    s.save("03", lang, t["t3"])

    # 4. the morning: the path, and the turn of the thread
    s = Sheet(700, 360)
    def w(t_, cx=160, cy=185, u=82):
        x, y = professor(t_)
        return cx + u * x, cy - u * y
    for lo, hi, colour in ((0, 1, BLUE), (1, 2, INK), (2, 3, ORANGE)):
        s.curve([w(lo + (hi - lo) * k / 90) for k in range(91)], colour, 2.6)
        a, b = w(lo + .5 * (hi - lo)), w(lo + .53 * (hi - lo))
        s.arrow(*a, *b, colour, 2.6, head=13)
    s.line(160, 185, *w(0), BLUE, 1.5, dash='5 4')
    s.dot(160, 185, INK, 8)
    s.dot(*w(0), INK, 6)
    s.text(160, 210, t["pole"], size=14)
    s.text(160, 345, t["way"], size=15)
    def g(x, y):
        return 375 + 92 * x, 290 - 100 * y
    for k in range(3):
        s.line(*g(0, k), *g(3, k), PALE, 1.5)
        s.text(g(0, k)[0] - 12, g(0, k)[1] + 5, num(k), at='end', size=15)
    s.line(*g(0, 0), *g(0, 2.4), GREY, 1.5)
    def f(x):
        return turn(x) + .055 * sin(8 * pi * x)
    for lo, hi, colour, word, (tx, ty) in ((0, 1, BLUE, "first", (.5, -.28)), (1, 2, INK, "second", (1.5, -.28)), (2, 3, ORANGE, "back", (2.55, 2.12))):
        s.curve([g(lo + (hi - lo) * k / 90, f(lo + (hi - lo) * k / 90)) for k in range(91)], colour, 3)
        s.text(*g(tx, ty), t[word], colour=colour, size=14)
    for x in (1, 2):
        s.line(*g(x, 0), *g(x, 2.1), PALE, 1.5)
    s.dot(*g(3, 1), ORANGE, 7)
    s.text(g(3, 1)[0] + 4, g(3, 1)[1] + 26, t["end"], bold=True, size=15, at='end')
    s.text(g(0, 2.4)[0], g(0, 2.4)[1] - 10, t["rounds"], size=15)
    s.save("04", lang, t["t4"])

    # 5. one path, three poles
    s = Sheet(700, 430)
    def m(x, y):
        return 235 + 215 * x, 215 - 215 * y
    s.curve([m(*loop(2 * pi * k / 240)) for k in range(241)], INK, 3.2)
    for k in (18, 78, 120, 162, 222):
        s.arrow(*m(*loop(2 * pi * k / 240)), *m(*loop(2 * pi * (k + 3) / 240)), INK, 3, head=14)
    for ((x, y), number), colour, up in zip(POLES, (BLUE, ORANGE, '#5b8c3a'), (0, 20, -20), strict=True):
        a, b = m(x, y)
        s.line(a, b + up, 640, b + up, colour, 1.6, dash='6 5')
        if up:
            s.line(a, b, a, b + up, colour, 1.6)
        # the crossings that one sees along this line, with their signs
        ring = [m(*loop(2 * pi * (k + .5) / 960)) for k in range(961)]
        for (u0, v0), (_u1, v1) in zip(ring, ring[1:], strict=False):
            if (v0 - b - up) * (v1 - b - up) < 0 and u0 > a:
                left = v1 > v0
                s.dot(u0, b + up, colour, 4)
                s.text(u0 + (-5 if left else 6), b + up - 5, num(-1 if v1 > v0 else 1, 0, sign=True), colour=colour, bold=True, size=14, at='end' if left else 'start')
        s.dot(a, b, colour, 9)
        s.text(*{0: (a - 24, b + 9), 20: (a, b + 46), -20: (a, b - 30)}[up], num(number), colour=colour, bold=True, size=24)
        s.text(a, {0: 285, 20: 285, -20: 250}[up], pair(t, num, x, y), size=14)
    s.save("05", lang, t["t5"])

    s = Sheet(700, 210)
    s.road(t["road"], w=204)
    s.save("06", lang, t["t6"])


both(draw, TEXT)
