"""Pictures of tale 12.1: the arrows of the vanes and the ways of the feathers."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import LEDGER, LOW_START, PILLOW, low_feather, low_wind, out_wind, round_feather, round_wind

TEXT = {
    "en": dict(
        sep=",", east="x, east", north="y, north", unit="One square is 100 metres wide.",
        places="a place", wind="the wind there", calm="no wind", quarter="on the map", true="true length", at="the wind at ",
        oliver="Oliver", feather="the feather", pole="pole", start="start", after="after 1 minute", square="right angle",
        steady="wind (1, ½)", out="wind (x, y)", low="wind (x, −y)", area="area 1", long_low=("the rectangle", "gets longer", "and lower"),
        bowl="½(x² + y²)", saddle="½(x² − y²)", up="up", down="down",
        road=[("One vane", "one arrow, one place"), ("The whole slope", "a rule gives all arrows"), ("A feather", "asks at each place"),
              ("Its way", "velocity = arrow there"), ("Look for what stays", "distance, or x times y"), ("A mountain", "its slopes are a field")],
        t1="Six places with the wind at each of them", t2="Forty-nine vanes and their arrows, which turn round the pole",
        t3="Oliver runs straight north and the feather goes round the pole", t4="Flow lines of three winds", t5="Contour lines and gradients of a bowl and of a saddle",
        t6="The road so far"),
    "vi": dict(
        sep=";", east="x, đông", north="y, bắc", unit="Mỗi ô rộng 100 mét.",
        places="một chỗ", wind="gió ở chỗ đó", calm="lặng gió", quarter="trên bản đồ", true="độ dài thật", at="gió tại ",
        oliver="Oliver", feather="chiếc lông", pole="cột", start="chỗ thả", after="sau 1 phút", square="góc vuông",
        steady="gió (1; ½)", out="gió (x; y)", low="gió (x; −y)", area="diện tích 1", long_low=("hình chữ nhật", "dài ra", "và thấp xuống"),
        bowl="½(x² + y²)", saddle="½(x² − y²)", up="lên", down="xuống",
        road=[("Một chiếc chong chóng", "một chỗ, một mũi tên"), ("Cả sườn núi", "quy tắc cho mọi mũi tên"), ("Một chiếc lông", "đến đâu hỏi gió ở đó"),
              ("Đường bay", "vận tốc = mũi tên tại chỗ"), ("Tìm thứ không đổi", "khoảng cách, hoặc x nhân y"), ("Một ngọn núi", "độ dốc cũng là trường")],
        t1="Sáu chỗ và ngọn gió ở mỗi chỗ", t2="Bốn mươi chín chong chóng và các mũi tên xoay quanh cột",
        t3="Oliver chạy thẳng về bắc, chiếc lông bay vòng quanh cột", t4="Đường dòng của ba ngọn gió", t5="Đường mức và gradient của một cái bát và một mặt yên ngựa",
        t6="Con đường đã đi"),
}


def pair(t, num, x, y):
    return f"({num(x)}{t['sep']} {num(y)})"


def wind_arrow(s, p, wind, x, y, scale, colour=BLUE, width=2.5, head=11):
    a, b = wind(x, y)
    s.arrow(*p(x, y), *p(x + a * scale, y + b * scale), colour, width, head=head)


def feather(s, x, y, turn=0, size=1.0):
    """A feather whose middle is at (x, y)."""
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({size})"><path d="M-20 0C-12 -10 10 -10 20 0C10 8 -12 8 -20 0Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'
          f'<path d="M-28 1L16 0M-8 0L-2 -6M-8 0L-2 5M2 0L8 -6M2 0L8 5" fill="none" stroke="{INK}" stroke-width="1.3"/></g>')


def edge_numbers(s, p, num, a, b, below, left):
    """The numbers of both axes at the edge of the map, where no arrow covers them."""
    for i in range(a, b + 1):
        s.text(p(i, 0)[0], p(0, a)[1] + below, num(i), GREY, size=14)
        s.text(p(a, 0)[0] - left, p(0, i)[1] + 5, num(i), GREY, at='end', size=14)


def head_on(s, points, k, colour):
    """An arrow head on a curve at point number k."""
    (x1, y1), (x2, y2) = points[k - 1], points[k]
    d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
    s.arrow(x2 - 14 * (x2 - x1) / d, y2 - 14 * (y2 - y1) / d, x2, y2, colour, 2.5, head=12)


def draw(lang, t, num):
    # 1. the places of the table
    s = Sheet(700, 476)
    p = s.plane(250, 236, 62, (-3, 3), (-3, 3), names=(t["east"], t["north"]), numbers=False)
    edge_numbers(s, p, num, -3, 3, 22, 10)
    for x, y in LEDGER:
        wind_arrow(s, p, round_wind, x, y, 1, BLUE, 3)
    for x, y in LEDGER:
        s.dot(*p(x, y), INK, 5)
    for (x, y), (dx, dy, at) in {(1, 0): (-8, -10, 'end'), (2, 0): (12, -10, 'start'), (2, 1): (12, 5, 'start'), (0, 2): (8, -12, 'start'), (-2, 0): (-10, -10, 'end')}.items():
        a, b = p(x, y)
        s.text(a + dx, b + dy, pair(t, num, x, y), at=at, size=15)
    s.text(p(0, 0)[0] - 12, p(0, 0)[1] - 10, t["calm"], at='end', size=14)
    s.dot(540, 330, INK, 5)
    s.text(556, 335, t["places"], at='start', size=15)
    s.arrow(528, 362, 552, 362, BLUE, 3)
    s.text(562, 367, t["wind"], at='start', size=15)
    s.text(528, 402, t["unit"], at='start', size=14) if lang == 'vi' else s.text(470, 402, t["unit"], at='start', size=14)
    s.save("01", lang, t["t1"])

    # 2. the whole map
    s = Sheet(700, 472)
    p = s.plane(250, 236, 54, (-3, 3), (-3, 3), names=("", t["north"]), numbers=False)
    edge_numbers(s, p, num, -3, 3, 62, 50)
    s.text(462, 241, t["east"], at="start", size=15)
    for x in range(-3, 4):
        for y in range(-3, 4):
            s.dot(*p(x, y), GREY, 2.5)
            wind_arrow(s, p, round_wind, x, y, 1 / 4, BLUE, 2.5, 10)
    s.dot(*p(0, 0), INK, 6)
    s.text(600, 110, t["at"] + pair(t, num, 2, 0), size=15)
    s.dot(560, 290, GREY, 4)
    s.arrow(560, 290, 560, 290 - 54 * 2, GREY, 2.5)
    s.text(560, 314, t["true"], size=14)
    s.dot(645, 290, GREY, 4)
    s.arrow(645, 290, 645, 290 - 54 / 2, BLUE, 2.5)
    s.text(645, 334, t["quarter"], size=14)
    s.save("02", lang, t["t2"])

    # 3. Oliver and the feather
    s = Sheet(700, 480)
    p = s.plane(290, 245, 88, (-2, 2), (-2, 2), names=(t["east"], t["north"]), numbers=False)
    edge_numbers(s, p, num, -2, 2, 40, 14)
    s.ring(*p(0, 0), 2 * 88, colour=GREY)
    for k in range(12):
        if k == 2:  # here is the feather with its own arrow
            continue
        x, y = round_feather(k * pi / 6)
        wind_arrow(s, p, round_wind, x, y, 1 / 4, BLUE, 2.5)
    s.arrow(p(2, 0)[0] + 9, p(2, 0)[1] - 4, p(2, 2)[0] + 9, p(2, 2)[1], ORANGE, 3, '8 6')
    s.add(kit.person("oliver", p(2, 2)[0] + 34, p(2, 2)[1] + 78, .8, look=-1))
    s.text(p(2, 2)[0] + 56, p(2, 2)[1] + 32, t["oliver"], at='start', size=15)
    x, y = round_feather(1)
    s.line(*p(0, 0), *p(x, y), INK, 2)
    c, d = x / 2, y / 2  # one step in and one step to the side make the mark of the right angle
    q = .17
    s.poly([p(x - q * c, y - q * d), p(x - q * c - q * d, y - q * d + q * c), p(x - q * d, y + q * c)], stroke=INK, width=1.5, closed=False)
    wind_arrow(s, p, round_wind, x, y, 1 / 2, BLUE, 3.5)
    s.dot(*p(0, 0), INK, 6)
    s.text(p(0, 0)[0] - 10, p(0, 0)[1] - 12, t["pole"], at='end', size=15)
    s.dot(*p(*PILLOW), INK, 5)
    s.text(p(2, 0)[0] + 10, p(2, 0)[1] + 28, t["start"], at='start', size=15)
    feather(s, *p(x, y), -150, .9)
    s.text(p(1, 2.1)[0], p(1, 2.1)[1], t["feather"], at='start', size=15)
    s.save("03", lang, t["t3"])

    # 4. three other mornings
    s = Sheet(700, 330)
    for k, name in enumerate(("steady", "out", "low")):
        x0 = 22 + 232 * k
        s.rect(x0, 46, 192, 192, 'none', GREY, 1)
        s.text(x0 + 96, 32, t[name], bold=True)
    p = s_plane(22, 46)
    for y0, k in ((-2, 25), (-1, 25), (0, 25), (1, 14)):
        end = min(2, 2 * (2 - y0) - 2)
        pts = [p(-2 + (end + 2) * i / 40, y0 + (end + 2) * i / 80) for i in range(41)]
        s.curve(pts, BLUE, 2.5)
        head_on(s, pts, k, BLUE)
        s.dot(*pts[0], ORANGE, 5)
    p = s_plane(254, 46)
    for k in range(8):
        a = k * pi / 4
        reach = 2 if k % 2 == 0 else 2 * 2 ** .5
        s.line(*p(.5 * cos(a), .5 * sin(a)), *p(reach * cos(a), reach * sin(a)), BLUE, 2.5)
        s.arrow(*p(.9 * cos(a), .9 * sin(a)), *p(1.5 * cos(a), 1.5 * sin(a)), BLUE, 2.5, head=12)
        s.dot(*p(.5 * cos(a), .5 * sin(a)), ORANGE, 5)
    s.dot(*p(0, 0), INK, 4)
    p = quarter(486, 46)
    for (x, y), colour in ((LOW_START, ORANGE), ((2, .5), BLUE)):
        a, b = p(0, y)
        s.rect(a, b, p(x, y)[0] - a, p(0, 0)[1] - b, colour, colour, 1.5, opacity=.16)
    pts = [p(*low_feather(i * .0313)) for i in range(51)]
    s.curve(pts, INK, 3)
    head_on(s, pts, 24, INK)
    s.dot(*p(*LOW_START), ORANGE, 5)
    s.text(p(.5, 2)[0] + 10, p(.5, 2)[1] + 2, pair(t, num, .5, 2).replace("0.5", "½").replace("0,5", "½"), at='start', size=14)
    s.text(p(2, .5)[0] - 4, p(2, .5)[1] - 18, pair(t, num, 2, .5).replace("0.5", "½").replace("0,5", "½"), at='middle', size=14)
    s.dot(*p(2, .5), INK, 4)
    s.text(118, 262, "x: −2 → 2", GREY, size=14)
    s.text(350, 262, "x: −2 → 2", GREY, size=14)
    s.text(582, 262, "x: 0 → 2,4" if lang == 'vi' else "x: 0 → 2.4", GREY, size=14)
    s.text(118, 282, "y: −2 → 2", GREY, size=14)
    s.text(350, 282, "y: −2 → 2", GREY, size=14)
    s.text(582, 282, "y: 0 → 2,4" if lang == 'vi' else "y: 0 → 2.4", GREY, size=14)
    s.text(582, 308, f"½ · 2 = 2 · ½ = 1, {t['area']}", size=14)
    s.save("04", lang, t["t4"])

    # 5. two hills from above
    s = Sheet(700, 372)
    for k, (name, wind) in enumerate((("bowl", out_wind), ("saddle", low_wind))):
        x0 = 30 + 350 * k
        s.rect(x0, 46, 290, 290, SAND, None, opacity=.5)
        s.text(x0 + 145, 32, t[name], bold=True)
        p = s_plane(x0, 46, 290)
        levels(s, p, name)
        for x in (-1.5, -.75, 0, .75, 1.5):
            for y in (-1.5, -.75, 0, .75, 1.5):
                if x or y:
                    wind_arrow(s, p, wind, x, y, .3, BLUE, 2.5)
        s.dot(*p(0, 0), INK, 4)
        s.text(x0 + 145, 358, "x, y: −2 → 2", GREY, size=14)
    s.save("05", lang, t["t5"])

    # 6. the road
    s = Sheet(700, 210)
    s.road(t["road"])
    s.save("06", lang, t["t6"])


def s_plane(x0, y0, wide=192):
    """A square window on the plane from -2 to 2."""
    u = wide / 4
    return lambda x, y: (x0 + (x + 2) * u, y0 + (2 - y) * u)


def quarter(x0, y0, wide=192):
    """A square window on the plane from 0 to 2.4."""
    u = wide / 2.4
    return lambda x, y: (x0 + x * u, y0 + (2.4 - y) * u)


def levels(s, p, name):
    """Contour lines of the two hills inside the window from -2 to 2."""
    if name == "bowl":
        for height in (.25, .5, 1, 1.5, 2):
            r = (2 * height) ** .5
            s.curve([p(r * cos(i * pi / 60), r * sin(i * pi / 60)) for i in range(121)], GREY, 1.3)
        return
    s.line(*p(-2, -2), *p(2, 2), GREY, 1.3)
    s.line(*p(-2, 2), *p(2, -2), GREY, 1.3)
    for height in (.25, .75, 1.25):
        c = (2 * height) ** .5
        end = (4 - c * c) ** .5
        for side in (1, -1):
            pts = [(side * (c * c + (e := -end + end * i / 30) ** 2) ** .5, e) for i in range(61)]
            s.curve([p(x, y) for x, y in pts], GREY, 1.3)
            s.curve([p(y, x) for x, y in pts], GREY, 1.3)


both(draw, TEXT)
