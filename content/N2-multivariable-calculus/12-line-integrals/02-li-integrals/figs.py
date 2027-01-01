"""Pictures of tale 12.2: the wind on walks, a way in pieces, two ways and a fence."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import LONG, STEADY, WALKS, bent_rate, bent_wind, parabola, straight, straight_rate

TEXT = {
    "en": dict(
        sep=",", wind="wind", walk="walk", along="along the way", across="across", gives="gives", long="length of the walk: 5", push="length of the shadow: 2.2",
        east="x", north="y", piece="piece", sum="sum", pole="pole", vane="vane", straight="straight", bent="bent", prof="Professor Abel", oliver="Oliver",
        time="t", rate="wind · velocity", before="here the straight way is ahead", fence="The fence on the map", flat="Rolled out flat", length="length along the fence, in metres", high="height, in metres", area="area π + 1",
        road=[("A straight step", "wind · step"), ("Three signs", "behind, ahead, across"), ("Many pieces", "the mistake stays small"),
              ("An integral", "wind · velocity, added"), ("Two ways", "5/6 and 13/15"), ("A fence", "height · length")],
        t1="One wind and four walks", t2="The shadow of the wind on a slanting walk", t3="A walk in four pieces, each with the wind at its middle",
        t4="A straight and a bent way through the same wind", t5="Two curves over the time, with the areas below them", t6="A fence on a quarter of a circle, and the fence rolled out", t7="The road so far"),
    "vi": dict(
        sep=";", wind="gió", walk="đường đi", along="dọc đường", across="ngang đường", gives="cho", long="đường dài 5", push="bóng dài 2,2",
        east="x", north="y", piece="khúc", sum="tổng", pole="cột", vane="chong chóng", straight="đường thẳng", bent="đường cong", prof="Giáo sư Abel", oliver="Oliver",
        time="t", rate="gió · vận tốc", before="đoạn này đường thẳng được nhiều hơn", fence="Hàng rào trên bản đồ", flat="Trải phẳng ra", length="độ dài dọc hàng rào, mét", high="chiều cao, mét", area="diện tích π + 1",
        road=[("Một bước thẳng", "gió · bước đi"), ("Cộng, trừ, bằng 0", "sau lưng, trước mặt, ngang"), ("Cắt nhiều khúc", "sai số vẫn nhỏ"),
              ("Một tích phân", "cộng gió · vận tốc"), ("Hai con đường", "5/6 và 13/15"), ("Hàng rào", "chiều cao · chiều dài")],
        t1="Một ngọn gió và bốn đoạn đường", t2="Bóng của gió trên đoạn đường chéo", t3="Con đường cắt bốn khúc, mỗi khúc lấy gió ở giữa",
        t4="Đường thẳng và đường cong trong cùng một ngọn gió", t5="Hai đồ thị theo thời gian và phần diện tích phía dưới", t6="Hàng rào trên một phần tư đường tròn, và hàng rào trải phẳng", t7="Con đường đã đi"),
}

GREEN = '#5b8c3a'  # the bent way: blue is the wind in every picture of this tale


def pair(t, num, x, y):
    return f"({num(x)}{t['sep']} {num(y)})"


def key(s, t, x, y):
    s.arrow(x, y, x + 34, y, BLUE, 3)
    s.text(x + 42, y + 5, t["wind"], at='start', size=15)
    s.arrow(x + 120, y, x + 154, y, ORANGE, 3.5)
    s.text(x + 162, y + 5, t["walk"], at='start', size=15)


def draw(lang, t, num):
    # 1. four walks in one wind
    s = Sheet(700, 250)
    for k, (w, gain) in enumerate(zip(WALKS, (8, 4, -8, 0), strict=True)):
        x0, u = 20 + 170 * k, 26
        s.rect(x0, 12, 150, 176, SAND, None, r=8, opacity=.6)
        sx, sy = x0 + 75 - w[0] * u / 2, 92 + w[1] * u / 2
        s.arrow(sx, sy, sx + w[0] * u, sy - w[1] * u, ORANGE, 4)
        mx, my = sx + w[0] * u / 2, sy - w[1] * u / 2
        s.arrow(mx, my, mx + STEADY[0] * u, my - STEADY[1] * u, BLUE, 3)
        s.dot(sx, sy, INK, 4)
        s.text(x0 + 75, 178, f"{pair(t, num, *w)}", size=15)
        s.text(x0 + 75, 214, num(gain, sign=True), bold=True, size=20)
    key(s, t, 220, 236)
    s.save("01", lang, t["t1"])

    # 2. the shadow
    s = Sheet(700, 400)
    u = 80
    def p(x, y):
        return 120 + x * u, 340 - y * u
    s.line(*p(0, 0), *p(4, 0), GREY, 1.5, '5 5')
    s.line(*p(4, 0), *p(4, 3), GREY, 1.5, '5 5')
    s.text(p(2.6, 0)[0], p(2, 0)[1] + 22, f"4 → {num(8, sign=True)}", size=15)
    s.text(p(4, 1.5)[0] + 12, p(4, 1.3)[1] + 5, f"3 → {num(3, sign=True)}", at='start', size=15)
    s.arrow(*p(0, 0), *p(*LONG), ORANGE, 4, head=14)
    k = 11 / 25
    foot = (LONG[0] * k, LONG[1] * k)
    s.line(*p(0, 0), *p(*foot), BLUE, 9)
    s.line(*p(*STEADY), *p(*foot), INK, 1.5, '4 4')
    s.arrow(*p(0, 0), *p(*STEADY), BLUE, 3.5, head=13)
    c, d, q = .8, .6, .13
    s.poly([p(foot[0] + q * c, foot[1] + q * d), p(foot[0] + q * c + q * d, foot[1] + q * d - q * c), p(foot[0] + q * d, foot[1] - q * c)], stroke=INK, width=1.4, closed=False)
    s.text(p(2.1, .95)[0], p(2, .95)[1] + 8, f"{t['wind']} {pair(t, num, *STEADY)}", at='start', size=15)
    s.text(p(*LONG)[0] + 10, p(*LONG)[1] + 4, pair(t, num, *LONG), at='start', size=15)
    s.text(p(.75, .9)[0] - 8, p(.75, .9)[1] - 4, t["push"], at='end', size=15) if lang == 'vi' else s.text(p(.9, 1.1)[0] - 8, p(.9, 1.1)[1] - 4, t["push"], at='end', size=15)
    s.text(p(2.6, 2.3)[0] - 8, p(2.6, 2.3)[1] - 4, t["long"], at='end', size=15)
    s.text(490, 150, f"{num(2.2)} · 5 = 11", at='start', bold=True, size=18)
    s.text(490, 182, "2 · 4 + 1 · 3 = 11", at='start', size=16)
    s.save("02", lang, t["t2"])

    # 3. four pieces
    s = Sheet(700, 420)
    p = s.plane(90, 370, 290, (0, 1), (0, 1), names=("x", "y"), num=num)
    for i in range(4):
        a, b = i / 4, (i + 1) / 4
        s.line(*p(a, a), *p(b, b), ORANGE, 5)
        s.dot(*p(a, a), INK, 5)
        m = (a + b) / 2
        w = bent_wind(m, m)
        s.arrow(*p(m, m), *p(m + w[0] / 4, m + w[1] / 4), BLUE, 3)
    s.dot(*p(1, 1), INK, 5)
    x0 = 470
    s.text(x0 + 30, 104, t["piece"], bold=True, size=15)
    s.text(x0 + 130, 104, t["gives"], bold=True, size=15)
    for i in range(4):
        m = (2 * i + 1) / 8
        s.cell(x0, 120 + 40 * i, 60, 32, str(i + 1), ORANGE, .15)
        s.cell(x0 + 72, 120 + 40 * i, 116, 32, num((m * m + m) / 4, 4), BLUE, .12)
    s.cell(x0, 284, 60, 34, t["sum"], SAND, 1, bold=True)
    s.cell(x0 + 72, 284, 116, 34, num(.828125, 4), SAND, 1, bold=True)
    for i in range(4):
        m = (2 * i + 1) / 8
        s.text(p(m, m)[0] + 12, p(m, m)[1] + 20, str(i + 1), at='start', size=15)
    s.save("03", lang, t["t3"])

    # 4. two ways
    s = Sheet(700, 462)
    p = s.plane(170, 412, 320, (0, 1), (0, 1), names=("x", "y"), num=num)
    for i in range(0, 5):
        for j in range(0, 5):
            x, y = i / 4, j / 4
            w = bent_wind(x, y)
            if i or j:
                s.arrow(*p(x, y), *p(x + w[0] / 4, y + w[1] / 4), BLUE, 1.6, head=8)
    s.curve([p(*straight(i / 40)) for i in range(41)], ORANGE, 4)
    s.curve([p(*parabola(i / 40)) for i in range(41)], GREEN, 4)
    for k, (name, colour) in enumerate((("straight", ORANGE), ("bent", GREEN), ("wind", BLUE))):
        s.line(556, 100 + 30 * k, 586, 100 + 30 * k, colour, 4 if k < 2 else 1.6)
        s.text(596, 105 + 30 * k, t[name], at='start', size=15)
    s.dot(*p(0, 0), INK, 6)
    s.dot(*p(1, 1), INK, 6)
    s.text(p(0, 0)[0] - 22, p(0, 0)[1] - 12, t["pole"], at='end', size=15)
    s.add(kit.person("abel", 80, 250, .9, look=1), kit.person("oliver", 610, 410, .8, look=-1))
    s.rect(104, 124, 14, 122, '#b08a5b', INK, 1.2)
    s.line(574, 356, 590, 356, ORANGE, 5)  # the handle that has come off
    s.line(576, 350, 576, 362, ORANGE, 4)
    s.text(80, 276, t["prof"], size=14)
    s.text(610, 436, t["oliver"], size=14)
    s.save("04", lang, t["t4"])

    # 5. the two rates
    s = Sheet(700, 400)
    for k, (f, name, colour, total) in enumerate(((straight_rate, "straight", ORANGE, "5/6"), (bent_rate, "bent", GREEN, "13/15"))):
        p = s.plane(70 + 340 * k, 348, 230, (0, 1), (0, 3), names=("t", ""), unit_y=82, num=num)
        pts = [p(i / 40, float(f(i / 40))) for i in range(41)]
        s.poly([p(0, 0), *pts, p(1, 0)], fill=colour, opacity=.18)
        s.curve(pts, colour, 3.5)
        s.text(70 + 340 * k + 20, 36, t[name], at='start', bold=True)
        s.text(70 + 340 * k + 20, 60, t["rate"] + (" = t² + t" if k == 0 else " = t⁴ + 2t²"), at='start', size=15)
        s.text(*p(.74, .35), total, bold=True, size=17)
        for q in (.25, .5, .75, 1):
            s.dot(*p(q, float(f(q))), INK, 4)
    s.save("05", lang, t["t5"])

    # 6. the fence
    s = Sheet(700, 320)
    p = s.plane(60, 262, 88, (0, 2), (0, 2), names=("x", "y"), num=num)
    s.curve([p(2 * cos(i * pi / 60), 2 * sin(i * pi / 60)) for i in range(31)], INK, 5)
    for i in range(0, 13):
        a = i * pi / 24
        x, y = 2 * cos(a), 2 * sin(a)
        s.line(*p(x * .97, y * .97), *p(x * 1.03, y * 1.03), INK, 2)
    s.text(150, 24, t["fence"], bold=True, size=15)
    p = s.plane(370, 262, 88, (0, 3), (0, 2), grid=True, names=("", ""), num=num)
    top = [p(i * pi / 60, 1 + sin(i * pi / 60) / 2) for i in range(61)]
    s.poly([p(0, 0), *top, p(pi, 0)], fill=ORANGE, stroke=ORANGE, width=2, opacity=.2)
    for i in range(1, 12):
        x = i * pi / 12
        s.line(*p(x, 0), *p(x, 1 + sin(x) / 2), ORANGE, 1)
    s.text(*p(pi / 2, .6), t["area"], bold=True, size=17)
    s.text(500, 24, t["flat"], bold=True, size=15)
    s.text(p(1.6, 0)[0], 304, t["length"], size=14)
    s.text(p(0, 1)[0] + 6, p(0, 2)[1] - 12, t["high"], at='start', size=14)
    s.save("06", lang, t["t6"])

    s = Sheet(700, 210)
    s.road(t["road"])
    s.save("07", lang, t["t7"])


both(draw, TEXT)
