"""Pictures of tale 12.5: one heap or two, the small square, the lamp, and the rim."""
from math import asin, cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import STONES, WINDS, bad, good, square

TEXT = {
    "en": dict(
        sep=",", goodw="wind (y, x)", badw="wind (−y, x)", oliver="Oliver", alice="Alice", one="one height: 2", two="two heights: 0 and 2", out="out: 2", home="home: 0", rnd="round: 2",
        sum="sum", star1="a field", star2="a room like an L", ring="a ring", seen="all in the light", dark="shadow", start="first stone",
        road=[("One place", "one heap, or two heights"), ("Three statements", "hill, two ends, round trips"), ("The small square", "how P and Q change"),
              ("The test", "two slopes are equal"), ("The lamp", "then the test is enough"), ("The rim", "only plus: no hill")],
        t1="Two ways to one place in two winds", t2="A round trip made of two ways", t3="A small square in two winds", t4="Three pieces of land with a lamp",
        t5="The rim with eight stones and the wind", t6="The road so far"),
    "vi": dict(
        sep=";", goodw="gió (y; x)", badw="gió (−y; x)", oliver="Oliver", alice="Alice", one="một độ cao: 2", two="hai độ cao: 0 và 2", out="đi: 2", home="về: 0", rnd="cả vòng: 2",
        sum="tổng", star1="thửa ruộng", star2="căn phòng chữ L", ring="hình vành khăn", seen="chỗ nào cũng sáng", dark="bóng tối", start="cột thứ nhất",
        road=[("Một chỗ", "một đống, hay hai độ cao"), ("Ba cách nói", "đồi, hai đầu, đi vòng"), ("Hình vuông nhỏ", "P và Q thay đổi ra sao"),
              ("Phép thử", "hai độ dốc bằng nhau"), ("Ngọn đèn", "khi ấy phép thử là đủ"), ("Vành núi", "toàn số cộng: không đồi")],
        t1="Hai đường đến một chỗ trong hai ngọn gió", t2="Một vòng đi ghép từ hai đường", t3="Hình vuông nhỏ trong hai ngọn gió", t4="Ba khu đất và ngọn đèn",
        t5="Vành núi với tám cột đá và ngọn gió", t6="Con đường đã đi"),
}


def pair(t, num, x, y):
    return f"({num(x)}{t['sep']} {num(y)})"


def heap(s, x, y, size=1.0):
    """A heap of earth whose foot is at (x, y)."""
    s.path(f'M{x - 30 * size:.1f} {y}Q{x - 14 * size:.1f} {y - 30 * size:.1f} {x} {y - 31 * size:.1f}Q{x + 16 * size:.1f} {y - 29 * size:.1f} {x + 30 * size:.1f} {y}Z', fill='#a8794f', stroke=INK, width=1.5)


def land(s, points, cx, cy, n=24):
    """The land, and rays from the lamp to its corners."""
    s.poly(points, fill='#fff3c4', stroke=INK, width=2)
    for k, (x, y) in enumerate(points):
        if len(points) < 10 or k % (len(points) // n or 1) == 0:
            s.line(cx, cy, cx + .97 * (x - cx), cy + .97 * (y - cy), '#d9a520', 1.2)


def lamp(s, x, y):
    s.dot(x, y, ORANGE, 9)
    s.dot(x, y, '#fff3c4', 4)


def draw(lang, t, num):
    # 1. the two ways
    s = Sheet(700, 330)
    for j, (wind, name, verdict) in enumerate(((good, "goodw", "one"), (bad, "badw", "two"))):
        x0 = 58 + 350 * j
        def p(x, y, x0=x0):
            return x0 + 105 * x, 232 - 105 * y
        for i in range(3):
            for k in range(2):
                u, v = wind(i, k)
                if u or v:
                    # on the leg north the wind stands beside the way, or the way would hide it
                    a, b = (2.1, .04) if (i, k) == (2, 0) else (i, k)
                    s.dot(*p(a, b), BLUE, 3)
                    s.arrow(*p(a, b), *p(a + u / 3, b + v / 3), BLUE, 2.2)
        s.arrow(*p(0, 0), *p(1.97, 0), INK, 3.5)
        s.arrow(*p(2, 0), *p(2, .95), INK, 3.5)
        s.arrow(*p(0, 0), *p(1.94, .97), ORANGE, 4)
        s.dot(*p(0, 0), INK, 6)
        s.dot(*p(2, 1), INK, 6)
        s.text(p(1, 0)[0], 28, t[name], bold=True)
        s.text(p(0, 0)[0], 256, pair(t, num, 0, 0), size=14)
        s.text(p(2, 0)[0], 256, pair(t, num, 2, 0), size=14)
        s.text(p(2, 1)[0] + (34 if j == 0 else 36), p(2, 1)[1] + 22, pair(t, num, 2, 1), size=14)
        s.text(p(1.05, 0)[0], 256, f"{t['alice']}: 2", size=15)
        x, y = p(.72, .52)
        s.text(x - 6, y - 8, f"{t['oliver']}: {2 if j == 0 else 0}", at='end' if j == 0 else 'middle', size=15)
        s.text(p(1, 0)[0], 300, t[verdict], bold=True, size=17)
    s.line(350, 20, 350, 310, PALE, 1.5)
    s.save("01", lang, t["t1"])

    # 2. out and home
    s = Sheet(700, 300)
    def p(x, y):
        return 190 + 150 * x, 232 - 150 * y
    s.poly([p(0, 0), p(2, 0), p(2, 1)], fill=SAND)
    s.arrow(*p(0, 0), *p(1.97, 0), INK, 4)
    s.arrow(*p(2, 0), *p(2, .96), INK, 4)
    s.arrow(*p(2, 1), *p(.06, .03), ORANGE, 4)
    s.dot(*p(0, 0), INK, 7)
    s.dot(*p(2, 1), INK, 7)
    s.text(p(1, 0)[0], 262, t["out"], size=17)
    s.text(p(.9, .6)[0] - 20, p(0, .6)[1], t["home"], at='end', size=17)
    s.text(p(1.45, .3)[0], p(0, .3)[1], t["rnd"], bold=True, size=17)
    s.text(p(0, 0)[0] - 12, 258, pair(t, num, 0, 0), size=14)
    s.text(p(2, 1)[0], p(2, 1)[1] - 14, pair(t, num, 2, 1), size=14)
    s.add(kit.person("alice", 612, 250, .95, look=-1), kit.person("oliver", 80, 250, .95, look=1))
    heap(s, 548, 252, .9)
    s.save("02", lang, t["t2"])

    # 3. the small square
    s = Sheet(700, 330)
    for j, (wind, name) in enumerate(((bad, "badw"), (good, "goodw"))):
        x0 = 105 + 350 * j
        def q(x, y, x0=x0):
            return x0 + 1500 * (x - 2), 235 - 1500 * (y - 1)
        corners = [(2, 1), (2.1, 1), (2.1, 1.1), (2, 1.1)]
        s.poly([q(*c) for c in corners], fill=SAND)
        gains = square(wind, 2, 1, .1)
        for k in range(4):
            (a, b), (c, d) = corners[k], corners[(k + 1) % 4]
            s.arrow(*q(a, b), *q(a + .95 * (c - a), b + .95 * (d - b)), ORANGE, 4)
            mx, my = q((a + c) / 2, (b + d) / 2)
            dx, dy = ((0, 28), (38, 6), (0, -14), (-38, 6))[k]
            s.text(mx + dx, my + dy, num(gains[k], 2, sign=True), bold=True)
            # the push along the side, one line farther out
            s.text(mx + dx, my + dy + (-18 if k == 2 else 18), f"{'Q' if k % 2 else 'P'} = {num(wind(a, b)[k % 2], 1)}", BLUE, size=14)
            wx, wy = ((0, -22), (-20, 0), (0, 22), (20, 0))[k]
            u, v = wind((a + c) / 2, (b + d) / 2)
            s.arrow(mx + wx - u * 9, my + wy + v * 9, mx + wx + u * 9, my + wy - v * 9, BLUE, 2.2, head=9)
        cx, cy = q(2.05, 1.05)
        s.text(cx, 28, t[name], bold=True)
        s.text(cx, cy + 6, f"{t['sum']} {num(round(sum(gains), 6), 2 if j == 0 else None, sign=True)}", bold=True, size=14)
        s.text(q(2, 1)[0] - 12, 258, pair(t, num, 2, 1), size=14, at='middle')
        s.text(cx, 306, "∂Q/∂x = 1,  ∂P/∂y = " + ("−1" if j == 0 else "1"), size=15)
    s.line(350, 20, 350, 310, PALE, 1.5)
    s.save("03", lang, t["t3"])

    # 4. land with lamps
    s = Sheet(700, 290)
    blob = [(118 + (80 + 14 * sin(3 * a)) * cos(a), 140 - (72 + 12 * cos(2 * a)) * sin(a)) for a in (k * pi / 24 for k in range(48))]
    land(s, blob, 112, 142)
    lamp(s, 112, 142)
    L = [(270, 60), (330, 60), (330, 160), (430, 160), (430, 220), (270, 220)]
    land(s, L, 300, 190)
    lamp(s, 300, 190)
    cx, cy, big, small = 582, 140, 86, 34
    lx, ly = cx - 60, cy
    s.dot(cx, cy, '#fff3c4', big)
    # the shadow behind the hole: between the two tangents from the lamp
    d, r = 60, small
    a = asin(r / d)
    far = []
    for sign in (1, -1):
        c, v = cos(a), sign * sin(a)
        b = -60 * c
        ray = -b + (b * b - (3600 - big * big)) ** .5
        far.append((lx + ray * c, ly + ray * v))
        touch = (3600 - r * r) ** .5
        far.append((lx + touch * c, ly + touch * v))
    arc = f'M{far[1][0]:.1f} {far[1][1]:.1f}L{far[0][0]:.1f} {far[0][1]:.1f}A{big} {big} 0 0 0 {far[2][0]:.1f} {far[2][1]:.1f}L{far[3][0]:.1f} {far[3][1]:.1f}Z'
    s.path(arc, fill='#8a8a8a', opacity=.55)
    for k in range(24):
        w = k * pi / 12 + .13
        c, v = cos(w), sin(w)
        b = -60 * c
        if c > 0 and abs(60 * v) < r:
            end = -b - (r * r - (60 * v) ** 2) ** .5
        else:
            end = -b + (b * b - (3600 - big * big)) ** .5
        s.line(lx, ly, lx + end * c, ly + end * v, '#d9a520', 1.2)
    s.dot(cx, cy, '#fff', small)
    s.ring(cx, cy, small, colour=INK, width=2, dash='')
    s.ring(cx, cy, big, colour=INK, width=2, dash='')
    lamp(s, lx, ly)
    for x, word, line in ((118, "star1", "seen"), (350, "star2", "seen"), (582, "ring", "dark")):
        s.text(x, 256, t[word], bold=True)
        s.text(x, 277, t[line], size=14)
    s.save("04", lang, t["t4"])

    # 5. the rim
    s = Sheet(700, 470)
    p = s.plane(190, 430, 40, (0, 10), (0, 9), num=num, names=("", ""))
    s.poly([p(*a) for a in STONES], fill=SAND, stroke=GREY, width=2, opacity=.5)
    for k in range(8):
        (a, b), (c, d) = STONES[k], STONES[(k + 1) % 8]
        s.arrow(*p(a + .38 * (c - a), b + .38 * (d - b)), *p(a + .62 * (c - a), b + .62 * (d - b)), ORANGE, 3.5)
    for (a, b), (u, v) in zip(STONES, WINDS, strict=True):
        size = (u * u + v * v) ** .5
        s.dot(*p(a, b), INK, 7)
        s.arrow(*p(a, b), *p(a + 1.25 * u / size, b + 1.25 * v / size), BLUE, 3)
    s.text(p(4.3, 0)[0], p(4, .8)[1], t["start"], size=14)
    s.add(kit.person("oliver", 90, 440, 1, look=1), kit.person("alice", 648, 440, 1, look=-1))
    s.save("05", lang, t["t5"])

    s = Sheet(700, 210)
    s.road(t["road"], w=204)
    s.save("06", lang, t["t6"])


both(draw, TEXT)
