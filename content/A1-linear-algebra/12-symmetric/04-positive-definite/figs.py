"""The seven pictures of A1 12.4: walks on a plate, three surfaces, five doors, corner squares, a map and two ways down."""
from math import cos, pi, radians, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import BOWL, CORNERS, FLAT, LOWEST, NARROW, PLATE, B, det, form, way_down

SHELL = (239, 227, 200)
TEXT = {
    'en': dict(
        c=',', walks=['left and right', 'front and back', 'slant', 'the other slant'], middle='middle', height='The height above or below the middle, seen from the side. One dot for each step.',
        kinds=['bowl', 'trough', 'saddle'], definite=['positive definite', 'semidefinite', 'indefinite'], values='eigenvalues', to='and',
        tests=['every direction', 'eigenvalues', 'A = RᵀR', 'corner determinants', 'pivots'], good=['x² + y² + (x + y)²', '3 and 1', 'R has 3 rows', '2 and 3', '2 and 3/2'],
        bad=['−2 at (1, −1)', '3 and −1', 'no such R', '1 and −3', '1 and −3'], bowl='the bowl', plate='the soup plate', low='lowest point', start='start', bottom='bottom', heights='The numbers on the lines:\nheight above the lowest point', steps='steps', det='determinant',
        boxes=[('A form as a height', 'bowl, trough, saddle'), ('Signs of λ', 'all must be positive'), ('Five doors', 'take the cheapest'), ('Zero in a corner', 'go back to λ'), ('Lowest point', 'it solves Ax = b'), ('The way down', 'slow if narrow')],
        titles=['Four curves of the height of the plate: along x, along y and along one diagonal they open upwards, and along the other diagonal the curve opens downwards',
                'A round bowl with a marble at the bottom, a trough with a marble on its level line, and a saddle with a marble that runs down at the side',
                'A table with five tests: the bowl passes all of them, and the soup plate fails all of them',
                'A matrix with three rows. Squares of size 1, 2 and 3 are marked from its top left corner',
                'A map of a bowl with oval lines of equal height around the lowest point at x = 1, y = 2',
                'Two maps: in the nearly round bowl the way to the middle has 4 steps, and in the narrow bowl it goes to and fro in 35 steps',
                'The road from the form as a height over the signs of the eigenvalues and the five tests to the lowest point']),
    'vi': dict(
        c=';', walks=['trái và phải', 'trước và sau', 'đường chéo', 'đường chéo kia'], middle='chính giữa', height='Độ cao so với giữa đĩa, nhìn từ bên cạnh. Mỗi chấm là một bước.',
        kinds=['bát', 'máng', 'yên ngựa'], definite=['xác định dương', 'nửa xác định dương', 'không xác định dấu'], values='trị riêng', to='và',
        tests=['mọi hướng', 'trị riêng', 'A = RᵀR', 'định thức con chính\ngóc trái', 'phần tử trụ'], good=['x² + y² + (x + y)²', '3 và 1', 'R có 3 hàng', '2 và 3', '2 và 3/2'],
        bad=['−2 tại (1; −1)', '3 và −1', 'không có R', '1 và −3', '1 và −3'], bowl='chiếc bát', plate='đĩa xúp', low='điểm thấp nhất', start='chỗ xuất phát', bottom='đáy', heights='Số ghi trên các đường:\nđộ cao so với điểm thấp nhất', steps='bước', det='định thức',
        boxes=[('Dạng là độ cao', 'bát, máng, yên ngựa'), ('Dấu của λ', 'phải dương tất cả'), ('Năm cánh cửa', 'chọn cửa đỡ tốn công'), ('Số 0 ở góc', 'quay về tính λ'), ('Điểm thấp nhất', 'là nghiệm của Ax = b'), ('Đường đi xuống', 'bát hẹp thì lâu')],
        titles=['Bốn đường cong độ cao của chiếc đĩa: theo x, theo y và theo một đường chéo thì cong lên, theo đường chéo kia thì cong xuống',
                'Chiếc bát tròn có viên bi ở đáy, chiếc máng có viên bi trên đường nằm ngang, và yên ngựa có viên bi đang lăn xuống bên sườn',
                'Bảng năm cách kiểm tra: chiếc bát qua được cả năm, đĩa xúp trượt cả năm',
                'Một ma trận ba hàng. Các hình vuông cỡ 1, 2 và 3 được đánh dấu từ góc trên bên trái',
                'Bản đồ một chiếc bát với các đường đồng mức hình bầu dục quanh điểm thấp nhất tại x = 1, y = 2',
                'Hai bản đồ: trong chiếc bát gần tròn đường về giữa có 4 bước, trong chiếc bát hẹp viên bi chạy qua chạy lại 35 bước',
                'Con đường từ dạng toàn phương xem như độ cao, qua dấu của trị riêng và năm cách kiểm tra, đến điểm thấp nhất']),
}


def walks(t, num):
    s = Sheet(700, 340)
    ways = ((1, 0), (0, 1), (1, 1), (1, -1))
    for i, (way, name) in enumerate(zip(ways, t['walks'], strict=True)):
        cx, y0, k = 84 + 170 * i, 214, 6
        colour = ORANGE if form(PLATE, way) < 0 else BLUE
        s.text(cx, 24, name, bold=True, size=15)
        s.text(cx, 46, f"({num(way[0])}{t['c']} {num(way[1])})", '#555', size=15)
        s.line(cx - 72, y0, cx + 72, y0, GREY, 1.3, '5 5')
        s.curve([(cx + 32 * a / 10, y0 - k * form(PLATE, (way[0] * a / 10, way[1] * a / 10))) for a in range(-20, 21)], colour, 4)
        for a in (-2, -1, 1, 2):
            h = form(PLATE, (a * way[0], a * way[1]))
            x, y = cx + 32 * a, y0 - k * h
            s.dot(x, y, colour, 5)
            if a > 0:
                s.text(x + (0 if 0 < h < 6 else -12), y + (-12 if 0 < h < 6 else 17 if h == -2 else 5), num(h, 0), colour, 'middle' if 0 < h < 6 else 'end', size=15, bold=True)
        s.dot(cx, y0, INK, 6)
    s.text(84, 240, t['middle'], '#555', size=14)
    s.text(350, 322, t['height'], '#555', size=14)
    return s


def surface(s, cx, cy, one, two, k=88, rise=30, turn=28, tilt=32, narrow=1):
    """The surface one·u² + two·v² over a round disc, or over an oval that is narrow along u, drawn from the back to the front. It returns the place of a point on the sheet."""
    a, e = radians(turn), radians(tilt)

    def place(u, v, up=0):
        across, away = u * cos(a) - v * sin(a), u * sin(a) + v * cos(a)
        return cx + k * across, cy - k * away * sin(e) - (rise * (one * u * u + two * v * v) + up) * cos(e)

    tiles = []
    rings, parts = 7, 40
    for i in range(rings):
        for j in range(parts):
            r1, r2, t1, t2 = i / rings, (i + 1) / rings, 2 * pi * j / parts, 2 * pi * (j + 1) / parts
            corners = [(r * cos(w) * narrow, r * sin(w)) for r, w in ((r1, t1), (r2, t1), (r2, t2), (r1, t2))]
            r, w = (r1 + r2) / 2, (t1 + t2) / 2
            u, v = r * cos(w) * narrow, r * sin(w)
            light = 1 / sqrt(1 + (.9 * one * u - .35) ** 2 + (.9 * two * v + .2) ** 2)
            tiles.append((u * sin(a) + v * cos(a), corners, .62 + .42 * light))
    for _, corners, light in sorted(tiles, key=lambda q: -q[0]):
        shade = '#' + ''.join(f'{min(255, int(q * light)):02x}' for q in SHELL)
        s.poly([place(*p) for p in corners], shade, '#a89a78', .7)
    return place


def gutter(s, cx, cy, one, k=70, rise=26, turn=52, tilt=36, half=.95, long=1.25):
    """The surface one·u² over a strip, drawn from the back to the front, so that the trough has straight edges. It returns the place of a point on the sheet."""
    a, e = radians(turn), radians(tilt)

    def place(u, v, up=0):
        return cx + k * (u * cos(a) - v * sin(a)), cy - k * (u * sin(a) + v * cos(a)) * sin(e) - (rise * one * u * u + up) * cos(e)

    tiles = []
    for i in range(-7, 7):
        for j in range(-6, 6):
            u1, u2, v1, v2 = half * i / 7, half * (i + 1) / 7, long * j / 6, long * (j + 1) / 6
            light = .62 + .42 / sqrt(1 + (.9 * one * (u1 + u2) / 2 - .35) ** 2 + .04)
            tiles.append(((u1 + u2) * sin(a) + (v1 + v2) * cos(a), ((u1, v1), (u2, v1), (u2, v2), (u1, v2)), light))
    for _, corners, light in sorted(tiles, key=lambda q: -q[0]):
        s.poly([place(*p) for p in corners], '#' + ''.join(f'{min(255, int(q * light)):02x}' for q in SHELL), '#a89a78', .7)
    return place


def three(t, num):
    s = Sheet(700, 330)
    for i, (one, two) in enumerate(((3, 1), (2, 0), (3, -1))):
        cx = 118 + 232 * i
        s.text(cx, 26, t['kinds'][i], bold=True, size=18)
        s.text(cx, 48, t['definite'][i], '#555', size=15)
        # the rim of the bowl is level, because its oval is the curve 3u² + v² = 1
        if i == 0:
            place = surface(s, cx, 200, one, two, rise=62, k=96, narrow=1 / sqrt(3))
        else:
            place = gutter(s, cx, 200, one) if i == 1 else surface(s, cx, 200, one, two)
        if i == 1:
            s.curve([place(0, v / 8) for v in range(-10, 11)], ORANGE, 3)
        if i == 2:
            s.curve([place(0, -v / 10) for v in range(11)], ORANGE, 3)
        x, y = place(0, (0, .45, -.8)[i], 9)
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="{BLUE}" stroke="{INK}" stroke-width="1.4"/><circle cx="{x - 3:.1f}" cy="{y - 3:.1f}" r="2.4" fill="#fff"/>')
        s.text(cx, 290, t['values'], '#555', size=14)
        s.text(cx, 314, f"{num(one)} {t['to']} {num(two)}", bold=True, size=17)
    return s


def doors(t, num):
    s = Sheet(700, 342)
    for x, m, name in ((338, BOWL, t['bowl']), (560, PLATE, t['plate'])):
        s.text(x - 62, 48, name, at='middle', bold=True, size=15)
        s.matrix(x + 16, 18, [[num(v) for v in row] for row in m], 28, 22)
    for i, (test, good, bad) in enumerate(zip(t['tests'], t['good'], t['bad'], strict=True)):
        y = 86 + 50 * i
        s.rect(12, y, 676, 42, '#fbf9f4', '#cbbf9f', 1.2, 6)
        s.dot(36, y + 21, INK, 12, str(i + 1))
        if '\n' in test:
            for line, up in zip(test.split('\n'), (18, 35), strict=True):
                s.text(60, y + up, line, at='start', bold=True, size=14.5)
        else:
            s.text(60, y + 27, test, at='start', bold=True)
        s.path(f'M252 {y + 21}l6 7l11 -15', stroke=BLUE, width=3.5)
        s.text(282, y + 27, good, at='start')
        s.path(f'M480 {y + 14}l13 13m0 -13l-13 13', stroke=ORANGE, width=3.5)
        s.text(506, y + 27, bad, at='start')
    return s


def corners(t, num):
    s = Sheet(700, 250)
    for n in (1, 2, 3):
        x0, y0 = 40 + 228 * (n - 1), 34
        s.matrix(x0, y0, [[num(v) for v in row] for row in CORNERS], 50, 42, fill=lambda i, j, n=n: (BLUE, .28) if max(i, j) < n else ('#8d8d8d', .1))
        wide, high = 55 * n - 5, 47 * n - 5
        s.rect(x0 - 2, y0 - 2, wide + 4, high + 4, 'none', BLUE, 3, 5)
        s.text(x0 + 80, 214, t['det'], '#555', size=15)
        s.text(x0 + 80, 240, num(det([row[:n] for row in CORNERS[:n]])), BLUE, bold=True, size=20)
    return s


def level_map(t, num):
    s = Sheet(700, 400)
    p = s.plane(110, 352, 74, (0, 3), (0, 4), names=('x', 'y'))
    assert LOWEST == (1, 2)
    for h, words in ((.25, '¼'), (1, '1'), (2, '2')):
        # half of 3u² + v² is h, with u along (1, 1) and v along (1, −1)
        a, b = sqrt(2 * h / 3), sqrt(2 * h)
        pts = [(1 + (a * cos(w) + b * sin(w)) / sqrt(2), 2 + (a * cos(w) - b * sin(w)) / sqrt(2)) for w in (i * pi / 60 for i in range(121))]
        assert all(abs(form(BOWL, (x - 1, y - 2)) / 2 - h) < 1e-9 for x, y in pts)
        s.curve([p(*q) for q in pts], BLUE, 2.4)
        x, y = p(1 + b / sqrt(2), 2 - b / sqrt(2))
        s.rect(x - 10, y - 11, 20, 20, '#fff')
        s.text(x, y + 5, words, BLUE, bold=True, size=15)
    s.dot(*p(1, 2), ORANGE, 7)
    s.line(p(1, 2)[0] + 9, p(1, 2)[1] - 3, 410, 130, GREY, 1.3)
    s.text(418, 126, f"{t['low']} (1{t['c']} 2)", ORANGE, 'start', bold=True)
    for i, (row, b) in enumerate(zip((('2x + y'), ('x + 2y')), B, strict=True)):
        s.text(418, 160 + 28 * i, f'{row} = {b}', at='start', size=17)
    for i, line in enumerate(t['heights'].split('\n')):
        s.text(418, 246 + 22 * i, line, BLUE, 'start', size=15)
    return s


def ways_down(t, num):
    s = Sheet(700, 352)
    for i, (m, words) in enumerate(((FLAT, 'x² + 2y²'), (NARROW, 'x² + 10y²'))):
        cx, cy, kx, x0 = 42, 92 + 172 * i, 58, 0
        way = way_down(m)
        two = m[1][1]
        for r in (2.5, 5, 7.5, 10):
            top = [(cx + kx * r * cos(w), cy - kx * r * sin(w) / sqrt(two)) for w in (q * pi / 400 for q in range(-200, 201))]
            keep = [q for q in top if abs(q[1] - cy) <= 74]
            half = len(keep) // 2
            for part in ([q for q in keep if q[1] >= cy], [q for q in keep if q[1] <= cy]):
                s.curve(part, PALE, 1.6)
            assert half
        s.arrow(cx, cy, cx + 640, cy, GREY, 1.2, head=8)
        s.arrow(cx, cy + 74, cx, cy - 78, GREY, 1.2, head=8)
        s.text(cx + 644, cy + 20, 'x', '#555', italic=True)
        s.text(cx - 14, cy - 66, 'y', '#555', italic=True)
        pts = [(cx + kx * (x - x0), cy - kx * y) for x, y in way]
        s.curve(pts, ORANGE, 2.6)
        for q in pts[:12] if i else pts:
            s.dot(*q, ORANGE, 3.6)
        s.dot(*pts[0], BLUE, 7)
        s.text(cx + 640, cy - 72, f"{t['start']} (10{t['c']} 1)", BLUE, 'end', bold=True, size=15)
        s.text(cx + 10, cy - 14, t['bottom'], '#555', 'start', size=14)
        s.dot(cx, cy, INK, 6)
        s.text(cx + 200, cy + 66, words, bold=True, size=17)
        s.text(cx + 340, cy + 66, f"{len(way) - 1} {t['steps']}", ORANGE, bold=True, size=17)
    return s


def road(t, num):
    s = Sheet(700, 216)
    s.road(t['boxes'])
    return s


def draw(lang, t, num):
    pictures = (walks, three, doors, corners, level_map, ways_down, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
