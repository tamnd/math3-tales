"""Pictures of tale 12.3: a half circle with two clocks, there and back, and the evening wind."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import RUN, SQUARE

TEXT = {
    "en": dict(
        sep=",", hen="henhouse", kitchen="kitchen", goose="goose", wind="wind", step="steps", alice="Alice", oliver="Oliver", minutes="minutes",
        per="given in each minute", areaa="0.25 · 4π = π", areao="triangle: area π", there="from the henhouse", back="back again", sq="A square", two="Two rounds", sum="sum",
        once="once: 2π", twice="twice: 4π", start="start", eve="evening", morning="morning",
        road=[("Six pieces", "wind · step, no clock"), ("Slow or quick", "time · speed cancels"), ("A new clock", "same sum"),
              ("Backwards", "the sign changes"), ("The rounds", "two rounds, twice as much"), ("The evening wind", "here the clock matters")],
        t1="The half circle in six equal pieces with the wind", t2="What the wind gives in each minute, for Alice and for Oliver", t3="The half circle walked in two directions",
        t4="The sides of a square, and two rounds", t5="The gains per minute in a wind that dies down", t6="The road so far"),
    "vi": dict(
        sep=";", hen="chuồng gà", kitchen="bếp", goose="ngỗng", wind="gió", step="bước đi", alice="Alice", oliver="Oliver", minutes="phút",
        per="gió cho trong mỗi phút", areaa="0,25 · 4π = π", areao="tam giác: diện tích π", there="từ chuồng gà đi", back="quay về", sq="Hình vuông", two="Hai vòng", sum="tổng",
        once="một vòng: 2π", twice="hai vòng: 4π", start="xuất phát", eve="chiều tối", morning="buổi sáng",
        road=[("Sáu khúc đường", "gió · bước, không đồng hồ"), ("Chậm hay nhanh", "thời gian · tốc độ bù nhau"), ("Đồng hồ mới", "tổng như cũ"),
              ("Đi ngược lại", "tổng đổi dấu"), ("Đếm số vòng", "hai vòng được gấp đôi"), ("Gió chiều tối", "đồng hồ có ảnh hưởng")],
        t1="Nửa vòng tròn chia sáu khúc bằng nhau, và gió", t2="Gió cho trong mỗi phút, với Alice và với Oliver", t3="Nửa vòng tròn đi theo hai hướng",
        t4="Bốn cạnh hình vuông, và hai vòng đi", t5="Phần được trong mỗi phút khi gió yếu dần", t6="Con đường đã đi"),
}


def pair(t, num, x, y):
    return f"({num(x)}{t['sep']} {num(y)})"


def goose(s, x, y, size=1.0):
    """A goose that stands with its feet at (x, y) and looks to the right."""
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({size})"><path d="M-4 -2L-4 -12M6 -2L6 -12" stroke="{ORANGE}" stroke-width="3" fill="none"/>'
          f'<path d="M-30 -30C-26 -10 14 -6 20 -22C24 -34 16 -46 20 -58C22 -64 32 -64 33 -57L32 -50C28 -44 32 -32 28 -22C20 -2 -22 -2 -30 -30Z" fill="#fff" stroke="{INK}" stroke-width="2"/>'
          f'<path d="M33 -59L44 -55L32 -52Z" fill="{ORANGE}"/><circle cx="28" cy="-58" r="1.8" fill="{INK}"/><path d="M-16 -28C-8 -18 6 -18 10 -26" fill="none" stroke="{INK}" stroke-width="1.6"/></g>')


def half(s, p, colour=INK, width=3, r=1.0):
    s.curve([p(r * cos(i * pi / 60), r * sin(i * pi / 60)) for i in range(61)], colour, width)


def draw(lang, t, num):
    # 1. six pieces
    s = Sheet(700, 360)
    p = s.plane(350, 300, 215, (-1, 1), (0, 1), names=("x", "y"), numbers=False)
    for a, b, i in ((-1, 0, -1), (0, 0, 0), (1, 0, 1)):
        s.text(p(a, b)[0] - (12 if i == 0 else 0), 320, num(i), GREY, size=14)
    s.text(p(0, 1)[0] - 8, p(0, 1)[1] + 24, num(1), GREY, at="end", size=14)
    half(s, p, ORANGE, 5)
    for k in range(7):
        a = k * pi / 6
        s.line(*p(.96 * cos(a), .96 * sin(a)), *p(1.04 * cos(a), 1.04 * sin(a)), INK, 2.5)
        if k < 6:
            m = a + pi / 12
            x, y = cos(m), sin(m)
            s.arrow(*p(x, y), *p(x - y / 3, y + x / 3), BLUE, 2.5)
            s.text(p(.86 * x, .86 * y)[0], p(.86 * x, .86 * y)[1] + 6, str(k + 1), bold=True)
    goose(s, 350, 300, .9)
    s.text(p(0, 0)[0] + 44, p(0, 0)[1] - 22, t["goose"], at='start', size=15)
    s.text(p(1, 0)[0] + 2, 344, t["hen"], size=15)
    s.text(p(-1, 0)[0], 344, t["kitchen"], size=15)
    s.add(kit.person("alice", 628, 298, .8, look=-1), kit.person("oliver", 70, 298, .8, look=-1))
    s.save("01", lang, t["t1"])

    # 2. the gains per minute
    s = Sheet(700, 330)
    p = s.plane(60, 280, 46, (0, 13), (0, 4), step=1, unit_y=56, num=num, names=("", ""))
    gains(s, p)
    s.text(66, 24, t["per"], at='start', size=15)
    s.text(150, 120, f"{t['oliver']}, {t['areao']}", at='start', size=16)
    s.text(360, 240, f"{t['alice']}, {t['areaa']}", at='start', size=16)
    s.text(660, 318, t["minutes"], at='end', size=14)
    s.save("02", lang, t["t2"])

    # 3. both directions
    s = Sheet(700, 268)
    for j, name in enumerate(("there", "back")):
        x0 = 175 + 350 * j
        def p(x, y, x0=x0):
            return x0 + 120 * x, 215 - 120 * y
        s.line(*p(-1.25, 0), *p(1.25, 0), GREY, 1.2)
        half(s, p, GREY, 2)
        s.dot(*p(0, 0), INK, 4)
        for k in range(1, 6, 2):
            a = k * pi / 6
            x, y = cos(a), sin(a)
            turn = -1 if j else 1
            s.arrow(*p(x, y), *p(x - .62 * y, y + .62 * x), BLUE, 2.5)
            dx, dy = (0, 0) if j else (.1 * x, .1 * y)
            s.arrow(*p(x - dx, y - dy), *p(x - dx - turn * .42 * y, y - dy + turn * .42 * x), ORANGE, 3.5)
        s.text(x0, 28, t[name], bold=True)
        s.text(x0, 180, "+π" if j == 0 else "−π", bold=True, size=20)
        s.dot(*p(-1 if j else 1, 0), ORANGE, 6)
        s.text(*p(-1 if j else 1, -.2), t["start"], size=14)
    s.arrow(262, 254, 292, 254, BLUE, 3)
    s.text(300, 259, t["wind"], at='start', size=15)
    s.arrow(366, 254, 396, 254, ORANGE, 3.5)
    s.text(404, 259, t["step"], at='start', size=15)
    s.save("03", lang, t["t3"])

    # 4. the square and two rounds
    s = Sheet(700, 330)
    def p(x, y):
        return 90 + 190 * x, 272 - 190 * y
    s.text(185, 26, t["sq"], bold=True)
    for k in range(4):
        (a, b), (c, d) = SQUARE[k], SQUARE[(k + 1) % 4]
        s.arrow(*p(a, b), *p(a + .93 * (c - a), b + .93 * (d - b)), ORANGE, 4)
        for q in (.25, .6):
            x, y = a + q * (c - a), b + q * (d - b)
            s.arrow(*p(x, y), *p(x - .3 * y, y + .3 * x), BLUE, 2)
    for a, b in SQUARE:
        s.dot(*p(a, b), INK, 5)
    for (x, y), words in {(.5, .09): "0", (1.1, .5): "+1", (.5, .88): "+1", (.07, .5): "0"}.items():
        s.text(p(x, y)[0], p(x, y)[1] + 6, words, bold=True, size=17)
    for (x, y), dx, dy in (((0, 0), -4, 24), ((1, 0), 4, 24), ((1, 1), 30, -12), ((0, 1), -14, -12)):
        s.text(p(x, y)[0] + dx, p(x, y)[1] + dy, pair(t, num, x, y), size=14)
    s.text(185, 180, f"{t['sum']}: 2", bold=True, size=17)
    s.text(530, 26, t["two"], bold=True)
    def q(x, y):
        return 530 + 92 * x, 170 - 92 * y
    # two circles that touch in the start, so that the walk is closed
    pts = [q(1 - r + r * cos(a * pi / 30), r * sin(a * pi / 30)) for r in (1, 1.16) for a in range(61)]
    s.curve(pts, ORANGE, 3)
    for k in (16, 77):
        s.arrow(*pts[k - 1], *pts[k], ORANGE, 3, head=14)
        (x1, y1), (x2, y2) = pts[k - 3], pts[k]
        s.arrow(x1, y1, x2, y2, ORANGE, 3, head=14)
    s.dot(*pts[0], INK, 5)
    s.text(pts[0][0] + 12, pts[0][1] + 5, t["start"], at='start', size=14)
    s.dot(*q(0, 0), INK, 5)
    s.text(530, 302, f"{t['once']}", size=15)
    s.text(530, 322, f"{t['twice']}", size=15)
    s.save("04", lang, t["t4"])

    # 5. the evening
    s = Sheet(700, 330)
    p = s.plane(60, 280, 120, (0, 5), (0, 4), step=1, unit_y=56, num=num, names=("", ""))
    s.curve([p(0, .25), p(5, .25)], GREY, 2)
    s.curve([p(0, 0), p(RUN, 2 * RUN)], GREY, 2)
    s.line(*p(RUN, 2 * RUN), *p(RUN, 0), GREY, 1.2, '5 5')
    pts = [p(u, 2 * u * (1 - u / 4)) for u in (RUN * i / 40 for i in range(41))]
    s.poly([*pts, p(RUN, 0)], fill=ORANGE, stroke=ORANGE, width=2.5, opacity=.25)
    s.poly([p(0, 0), p(0, .25), p(4, 0)], fill=BLUE, stroke=BLUE, width=2, opacity=.35)
    s.text(66, 24, t["per"], at='start', size=15)
    s.text(p(RUN, 2)[0] + 14, p(RUN, 2)[1], f"{t['oliver']}, {t['eve']}: {num(2.21)}", at='start', size=16)
    s.text(p(RUN, 3.5)[0] + 14, p(RUN, 3.5)[1] + 6, f"{t['oliver']}, {t['morning']}", GREY, at='start', size=15)
    s.text(p(3, .6)[0] - 40, p(3, .6)[1] - 6, f"{t['alice']}, {t['eve']}: {num(.5)}", at='start', size=16)
    s.text(660, 318, t["minutes"], at='end', size=14)
    s.save("05", lang, t["t5"])

    s = Sheet(700, 210)
    s.road(t["road"], w=204)
    s.save("06", lang, t["t6"])


def gains(s, p):
    s.poly([p(0, 0), p(RUN, 2 * RUN), p(RUN, 0)], fill=ORANGE, stroke=ORANGE, width=2.5, opacity=.25)
    s.poly([p(0, 0), p(0, .25), p(4 * pi, .25), p(4 * pi, 0)], fill=BLUE, stroke=BLUE, width=2.5, opacity=.3)


both(draw, TEXT)
