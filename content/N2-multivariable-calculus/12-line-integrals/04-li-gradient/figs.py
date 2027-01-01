"""Pictures of tale 12.4: the arrows of the hut map, two ways to the summit, and the hill behind a wind."""
from math import hypot, sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import LEGS, arrow, height

TEXT = {
    "en": dict(
        sep=",", hollow="hollow", summit="summit", hut="hut", saddle="east pass", west="west pass", east="km east", m="metres", km="kilometres walked", leg="arrow along the way, metres gained for 1 km", area="area 400",
        long="the long way, 8 km", short="the straight way, 2.83 km", first="first: gives 0", then="then: x²y + y³", place="(x, y)", lift="Lifting, 10 kg", pull="Pulling, 50 newton",
        anyway="on each way 78 480 joule", flat="seen from above", j8="8 km: 400 000 joule", j3="2.83 km: 141 000 joule",
        road=[("The first leg", "zero at the ends, yet 400"), ("Two porters", "800 on both ways"), ("Many small steps", "the heights between cancel"),
              ("Two heights", "h(B) minus h(A)"), ("An easy way", "it finds the hill"), ("The sledge", "friction has no hill")],
        t1="The hut map with arrows and two ways from the hollow to the summit", t2="The arrow along the first leg and the area under it", t3="Heights along the long and the straight way",
        t4="First east, then north to the place x, y", t5="Lifting a trunk and pulling it on flat snow", t6="The road so far"),
    "vi": dict(
        sep=";", hollow="chỗ trũng", summit="đỉnh", hut="nhà gỗ", saddle="đèo đông", west="đèo tây", east="km về đông", m="mét", km="số cây số đã đi", leg="mũi tên dọc đường đi, số mét lên được mỗi km", area="diện tích 400",
        long="đường dài, 8 km", short="đường thẳng, 2,83 km", first="trước hết: được 0", then="sau đó: x²y + y³", place="(x; y)", lift="Nâng lên, 10 kg", pull="Kéo, 50 niutơn",
        anyway="đường nào cũng 78 480 jun", flat="nhìn từ trên xuống", j8="8 km: 400 000 jun", j3="2,83 km: 141 000 jun",
        road=[("Chặng đầu tiên", "hai đầu 0, vẫn được 400"), ("Hai người khuân vác", "đường nào cũng 800"), ("Nhiều bước ngắn", "độ cao ở giữa tự khử"),
              ("Hai độ cao", "h(B) trừ h(A)"), ("Một đường dễ tính", "giúp tìm ra quả đồi"), ("Chiếc xe trượt", "ma sát không có đồi")],
        t1="Bản đồ nhà gỗ với các mũi tên và hai đường từ chỗ trũng lên đỉnh", t2="Mũi tên dọc theo chặng đầu và diện tích bên dưới", t3="Độ cao dọc theo đường dài và đường thẳng",
        t4="Đi về đông trước, rồi về bắc đến chỗ x, y", t5="Nâng cái hòm lên và kéo nó trên tuyết phẳng", t6="Con đường đã đi"),
}


def trunk(s, x, y):
    """A trunk that stands at (x, y)."""
    s.rect(x - 20, y - 24, 40, 24, '#7a4a2b', INK, width=1.2, r=3)
    s.line(x - 20, y - 15, x + 20, y - 15, INK, 1.2)
    s.rect(x - 4, y - 18, 8, 7, '#e0b84c')


def profile():
    """Kilometres walked and height on the way with six legs."""
    walked, out = 0, []
    for (a, b), (c, d) in zip(LEGS, LEGS[1:], strict=False):
        size = abs(c - a) + abs(d - b)
        out += [(walked + size * q / 20, height(a + (c - a) * q / 20, b + (d - b) * q / 20)) for q in range(21)]
        walked += size
    return out


def draw(lang, t, num):
    # 1. the map with arrows
    s = Sheet(700, 470)
    p = s.plane(350, 237, 98, (-2, 2), (-2, 2), names=("x", "y"), numbers=False)
    for i in range(-2, 3):
        s.text(p(i, 0)[0], 454, num(i), GREY, size=14)
        s.text(140, p(0, i)[1] + 5, num(i), GREY, at="end", size=14)
    for i in range(-4, 5):
        for j in range(-4, 5):
            x, y = i / 2, j / 2
            u, v = arrow(x, y)
            if hypot(u, v) > 1 and max(abs(u), abs(v)) < 400:
                k = 1 / 1100
                s.arrow(*p(x - u * k / 2, y - v * k / 2), *p(x + u * k / 2, y + v * k / 2), BLUE, 2, head=9)
    shift = {5: (0, .05), 4: (0, -.05)}
    for k, ((a, b), (c, d)) in enumerate(zip(LEGS, LEGS[1:], strict=False)):
        dy = shift.get(k, (0, 0))[1]
        s.arrow(*p(a, b + dy), *p(c, d + dy), INK, 3.5)
    s.arrow(*p(-1, -1), *p(.97, .97), ORANGE, 4)
    for (x, y), word, dx, dy, at in (((-1, -1), "hollow", -10, 24, 'end'), ((1, 1), "summit", 12, -10, 'start'), ((0, 0), "hut", 12, 24, 'start'), ((1, -1), "saddle", 12, 24, 'start'), ((-1, 1), "west", -12, -10, 'end')):
        q = p(x, y)
        s.dot(*q, INK, 6)
        wide = 9.2 * len(t[word]) + 8
        left = q[0] + dx - (wide if at == 'end' else 0) + (4 if at == 'end' else -4)
        s.rect(left, q[1] + dy - 15, wide, 20, '#fff', opacity=.85)
        s.text(q[0] + dx, q[1] + dy, t[word], at=at, bold=True, size=15)
    s.add(kit.person("alice", 628, 448, .9, look=-1), kit.person("oliver", 70, 448, .9, look=1))
    s.save("01", lang, t["t1"])

    # 2. the first leg
    s = Sheet(700, 300)
    p = s.plane(350, 250, 200, (-1, 1), (0, 3), unit_y=62, num=num, numbers=False, names=("", ""))
    pts = [p(i / 30, 3 * (1 - (i / 30) ** 2)) for i in range(-30, 31)]
    s.poly(pts, fill=BLUE, stroke=BLUE, width=2.5, opacity=.2)
    for x, word in ((-1, "hollow"), (0, ""), (1, "saddle")):
        s.text(p(x, 0)[0], 272, num(x), GREY, size=14)
        s.text(p(x, 0)[0], 292, t[word] if word else "", size=15)
    for v in (1, 2, 3):
        s.text(p(0, v)[0] - 10, p(0, v)[1] - 5, str(100 * v), GREY, at='end', size=14)
    for i in (-2, -1, 0, 1, 2):
        x = i / 3
        top = 3 * (1 - x * x)
        s.arrow(*p(x - top * .045, .28), *p(x + top * .045, .28), ORANGE, 3, head=9)
    s.text(364, 178, t["area"], at='start', bold=True, size=18)
    s.text(364, 30, t["leg"], at='start', size=14)
    s.save("02", lang, t["t2"])

    # 3. two profiles
    s = Sheet(700, 350)
    p = s.plane(80, 290, 68, (0, 8), (0, 4), unit_y=54, num=num, numbers=False, names=("", ""))
    for i in range(0, 9):
        s.text(p(i, 0)[0], 310, str(i), GREY, size=14)
    for i in range(5):
        s.text(70, p(0, i)[1] + 5, str(800 + 200 * i), GREY, at='end', size=14)
    s.curve([p(a, (h - 800) / 200) for a, h in profile()], INK, 3)
    s.curve([p(sqrt(2) * (i / 30 + 1), (height(i / 30, i / 30) - 800) / 200) for i in range(-30, 31)], ORANGE, 4)
    s.line(*p(0, 4), *p(8, 4), GREY, 1.2, '5 5')
    s.dot(*p(0, 0), INK, 6)
    s.dot(*p(2 * sqrt(2), 4), ORANGE, 7)
    s.dot(*p(8, 4), INK, 7)
    s.text(90, 32, t["m"], at='start', size=14)
    s.text(p(8, 0)[0], 336, t["km"], at='end', size=14)
    s.text(p(2.95, 3.35)[0], p(0, 3.55)[1], t["short"], at='start', size=16)
    s.text(p(4.5, .9)[0], p(0, .9)[1], t["long"], at='start', size=16)
    s.save("03", lang, t["t3"])

    # 4. the lazy way
    s = Sheet(700, 330)
    p = s.plane(170, 275, 150, (0, 2), (0, 1), num=num, names=("", ""), numbers=False, grid=False)
    for x in (.35, .8, 1.25):
        s.arrow(*p(x, 0), *p(x, x * x / 4), BLUE, 2.5)
    for y in (.15, .55, .95):
        x = 1.6
        u, v = 2 * x * y, x * x + 3 * y * y
        s.arrow(*p(x, y), *p(x + u * .13, y + v * .07), BLUE, 2.5)
    s.arrow(*p(0, 0), *p(1.58, 0), ORANGE, 4.5)
    s.arrow(*p(1.6, 0), *p(1.6, 1.4), ORANGE, 4.5)
    s.dot(*p(0, 0), INK, 6)
    s.dot(*p(1.6, 1.42), INK, 6)
    s.text(p(0, 0)[0] - 4, 300, "0", at='end', size=15)
    s.text(p(.8, 0)[0], 306, t["first"], size=16)
    s.text(p(1.6, 0)[0] - 12, p(0, .78)[1], t["then"], at='end', size=16)
    s.text(p(1.6, 1.42)[0] - 14, p(0, 1.42)[1] + 5, t["place"], at='end', bold=True)
    s.add(kit.person("alice", 620, 300, .9, look=-1))
    s.save("04", lang, t["t4"])

    # 5. lifting and pulling
    s = Sheet(700, 320)
    s.text(175, 28, t["lift"], bold=True)
    s.text(525, 28, t["pull"], bold=True)
    s.poly([(30, 262), (70, 250), (150, 130), (200, 80), (250, 150), (320, 262)], fill=SAND, stroke=GREY, width=1.5)
    s.line(20, 262, 330, 262, GREY, 1.5)
    s.line(60, 80, 330, 80, GREY, 1.2, '5 5')
    s.curve([(48, 257), (70, 250), (150, 130), (200, 80)], ORANGE, 3.5)
    s.curve([(48, 257), (112, 217), (246, 178), (160, 142), (216, 116), (186, 100), (200, 80)], INK, 3)
    trunk(s, 200, 78)
    s.size(326, 80, 326, 262)
    s.text(316, 176, "800 m", at='end', size=15)
    s.text(175, 296, t["anyway"], size=16)
    def q(x, y):
        return 525 + 78 * x, 145 - 78 * y
    s.rect(400, 42, 250, 206, SAND, GREY, r=8)
    s.curve([q(*a) for a in (*LEGS[:4], (0, .93), (-1, .93), (-1, 1), (1, 1))], INK, 3)
    s.line(*q(-1, -1), *q(1, 1), ORANGE, 3.5)
    s.dot(*q(-1, -1), INK, 6)
    s.dot(*q(1, 1), INK, 6)
    s.text(525, 241, t["flat"], size=14)
    s.line(400, 272, 424, 272, INK, 3)
    s.text(432, 277, t["j8"], at='start', size=15)
    s.line(400, 296, 424, 296, ORANGE, 3.5)
    s.text(432, 301, t["j3"], at='start', size=15)
    s.save("05", lang, t["t5"])

    s = Sheet(700, 210)
    s.road(t["road"], w=204)
    s.save("06", lang, t["t6"])


both(draw, TEXT)
