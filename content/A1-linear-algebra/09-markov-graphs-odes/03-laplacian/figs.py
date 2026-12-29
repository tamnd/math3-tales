"""The seven pictures of A1 9.3, drawn from the bridges and the baths in sums.py."""
from math import hypot

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import FOUR, JOINED, LINE, START, TRIANGLES, adjacency, degree, eigen, grumble, laplacian, rounds

WATER = '#cfe3f3'
TEXT = {
    'en': dict(
        isles=['Anchor', 'Bell', 'Clover', 'Duck'], river='the river', one='drawing 1', two='drawing 2',
        start='start', after=['after 1 round', 'after 5 rounds'], mean='mean 35', y='temperature, degrees',
        noise=['start: 10,800 in all', 'after 1 round: 3888 in all'], hum='number on a bridge: how loud it grumbles',
        parts=['6 bridges, 2 parts', '5 bridges, 1 part'], pos='positive', neg='negative', weak='the weak bridge',
        road=[('Map', 'who is joined to whom'), ('L = D − A', 'bridges minus neighbours'), ('Row of Lu', 'sum of the differences'),
              ('Noise uᵀLu', 'sum of the squares'), ('Eigenvalue 0', 'once for each part'), ('Eigenvalue λ₂', 'how well it holds')],
        titles=['A river with four islands and five bridges, and two drawings of four dots and five lines that have the same joins',
                'Three matrices: D with 3, 2, 2, 3 on the diagonal, A with a 1 for each bridge, and their difference L',
                'Four baths as columns: 80, 20, 20, 20 at the start, then 62 and 26, then 38.5 and 33.8. The mean stays 35',
                'The map twice. At the start three bridges grumble 3600 each and two are silent. One round later the three grumble 1296 each',
                'Two rings of three islands with no bridge between them, and six islands in a row with five bridges',
                'Two rings joined by one bridge. The numbers are 0.46, 0.46, 0.26 on one side and minus 0.26, minus 0.46, minus 0.46 on the other',
                'Six steps: map, L, differences, noise, eigenvalue zero, second eigenvalue']),
    'vi': dict(
        isles=['Neo', 'Chuông', 'Cỏ', 'Vịt'], river='dòng sông', one='cách vẽ 1', two='cách vẽ 2',
        start='lúc đầu', after=['sau 1 lượt', 'sau 5 lượt'], mean='trung bình 35', y='nhiệt độ, độ',
        noise=['lúc đầu: tổng 10.800', 'sau 1 lượt: tổng 3888'], hum='số trên cầu: tiếng càu nhàu của cầu ấy',
        parts=['6 cây cầu, 2 phần', '5 cây cầu, 1 phần'], pos='số dương', neg='số âm', weak='cây cầu yếu',
        road=[('Bản đồ', 'ai nối với ai'), ('L = D − A', 'số cầu trừ hàng xóm'), ('Hàng của Lu', 'tổng các độ chênh'),
              ('Tiếng ồn uᵀLu', 'tổng các bình phương'), ('Trị riêng 0', 'mỗi phần một lần'), ('Trị riêng λ₂', 'gắn chắc hay lỏng')],
        titles=['Dòng sông có bốn hòn đảo và năm cây cầu, cùng hai cách vẽ bốn chấm năm nét nối giống hệt nhau',
                'Ba ma trận: D có 3, 2, 2, 3 trên đường chéo, A có số 1 cho mỗi cây cầu, và hiệu L của hai ma trận ấy',
                'Bốn bể nước vẽ thành cột: lúc đầu 80, 20, 20, 20, rồi 62 và 26, rồi 38,5 và 33,8. Trung bình vẫn là 35',
                'Hai lần bản đồ. Lúc đầu ba cây cầu càu nhàu 3600 mỗi cầu, hai cầu im lặng. Sau một lượt ba cầu ấy càu nhàu 1296 mỗi cầu',
                'Hai vòng ba đảo không có cầu nối với nhau, và sáu hòn đảo thành một hàng với năm cây cầu',
                'Hai vòng nối nhau bằng một cây cầu. Một bên là các số 0,46; 0,46; 0,26, bên kia là các số ấy với dấu trừ',
                'Sáu bước: bản đồ, L, độ chênh, tiếng ồn, trị riêng bằng không, trị riêng thứ hai']),
}


def bridge(s, a, b, ra, rb, colour=INK, width=2.5, dash=''):
    d = hypot(b[0] - a[0], b[1] - a[1])
    ux, uy = (b[0] - a[0]) / d, (b[1] - a[1]) / d
    s.line(a[0] + ux * ra, a[1] + uy * ra, b[0] - ux * rb, b[1] - uy * rb, colour, width, dash)


def graph(s, at, edges, r=17, labels=None, fill=BLUE):
    for i, j in edges:
        bridge(s, at[i], at[j], r, r)
    for k, (x, y) in enumerate(at):
        s.dot(x, y, fill, r, labels[k] if labels else None)


def maps(t, num):
    s = Sheet(700, 310)
    s.path('M12 40Q170 10 330 44V262Q170 296 12 262z', WATER)
    at = [(96, 92), (244, 86), (92, 214), (246, 214)]
    size = [(44, 27), (34, 24), (36, 22), (40, 28)]
    for i, j in FOUR[1]:
        (x1, y1), (x2, y2) = at[i], at[j]
        s.line(x1, y1, x2, y2, '#8d5a43', 9)
        s.line(x1, y1, x2, y2, '#c9a878', 5)
    for k, (x, y) in enumerate(at):
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="{size[k][0]}" ry="{size[k][1]}" fill="#c5d6a4" stroke="{INK}" stroke-width="1.5"/>')
        s.text(x, y + 5, t['isles'][k], size=14, bold=True)
    s.text(170, 302, t['river'], size=15)
    for x0, place, words in ((362, [(20, 56), (124, 56), (20, 214), (124, 214)], t['one']), (538, [(76, 128), (76, 56), (20, 226), (132, 226)], t['two'])):
        pts = [(x0 + x, y) for x, y in place]
        graph(s, pts, FOUR[1], labels=[n[0] if n != 'Cỏ' else 'C' for n in t['isles']] if t['isles'][0] == 'Anchor' else ['N', 'Ch', 'C', 'V'])
        s.text(x0 + 74, 302, words, size=15)
    return s


def matrices(t, num):
    s, d = Sheet(700, 210), degree(FOUR)
    tables = [[[d[i] if i == j else 0 for j in range(4)] for i in range(4)], adjacency(FOUR), laplacian(FOUR)]
    for k, (m, name, x0) in enumerate(zip(tables, 'DAL', (20, 256, 492), strict=True)):
        def fill(i, j, m=m):
            return (ORANGE, .3) if m[i][j] > 1 else (BLUE, .25) if m[i][j] else (SAND, 1)
        s.matrix(x0, 44, [[num(v) for v in row] for row in m], 43, 32, fill)
        s.text(x0 + 94, 26, name, size=20, bold=True, italic=True)
        if k < 2:
            s.text(x0 + 212, 124, '−='[k], size=26, bold=True)
    return s


def baths(t, num):
    s, base, u = Sheet(700, 290), 224, 2.1
    s.text(14, 22, t['y'], at='start', size=15)
    for p, (k, words) in enumerate(((0, t['start']), (1, t['after'][0]), (5, t['after'][1]))):
        x0, v = 18 + p * 230, rounds(FOUR, START, 5)[k]
        for i in range(4):
            x = x0 + i * 52
            s.rect(x, base - v[i] * u, 44, v[i] * u, ORANGE if i == 0 else BLUE, opacity=.6)
            s.path(f'M{x} {base - 176}V{base}H{x + 44}V{base - 176}', stroke=INK, width=2)
            s.text(x + 22, base - v[i] * u - 7, num(v[i]) if round(v[i], 1) == round(v[i]) else num(v[i], 1), size=14)
            s.text(x + 22, base + 20, t['isles'][i], size=14)
        s.line(x0 - 6, base - 35 * u, x0 + 206, base - 35 * u, INK, 1.5, '6 5')
        s.text(x0 + 100, base + 44, words, size=15, bold=True)
    s.line(270, 281, 306, 281, INK, 1.5, '6 5')
    s.text(314, 286, t['mean'], at='start', size=14)
    return s


def noise(t, num):
    s = Sheet(700, 330)
    for p in (0, 1):
        x0, u = 20 + p * 350, rounds(FOUR, START, 1)[p]
        at = [(x0 + 50, 84), (x0 + 250, 84), (x0 + 50, 244), (x0 + 250, 244)]
        for (i, j), g in zip(FOUR[1], grumble(FOUR, u), strict=True):
            bridge(s, at[i], at[j], 30, 30, ORANGE if g > 1 else GREY, 1.5 + (g / 3600) ** .5 * 9, '' if g > 1 else '3 7')
            mx, my = (at[i][0] + at[j][0]) / 2, (at[i][1] + at[j][1]) / 2
            dx, dy, a = {(0, 1): (0, -14, 'middle'), (0, 2): (-14, 5, 'end'), (0, 3): (16, -4, 'start'), (1, 3): (14, 5, 'start'), (2, 3): (0, 26, 'middle')}[i, j]
            s.text(mx + dx, my + dy, round(g), at=a, size=15, bold=True)
        for k, (x, y) in enumerate(at):
            s.add(f'<circle cx="{x}" cy="{y}" r="28" fill="{ORANGE if k == 0 else BLUE}" fill-opacity=".25" stroke="{INK}" stroke-width="2"/>')
            s.text(x, y + 6, num(u[k]), size=16, bold=True)
            s.text(x, y - 36 if k < 2 else y + 46, t['isles'][k], size=14)
        s.text(x0 + 150, 26, t['noise'][p], size=16, bold=True)
    s.text(350, 322, t['hum'], size=14)
    return s


RINGS = [(0, 0), (0, 130), (104, 65), (214, 65), (318, 0), (318, 130)]


def plans(t, num):
    s = Sheet(700, 250)
    graph(s, [(36 + x * .82, 44 + y) for x, y in RINGS], TRIANGLES[1], 15)

    row = [(388 + k * 56, 109 + (26 if k % 2 else -26)) for k in range(6)]
    graph(s, row, LINE[1], 15, fill=ORANGE)
    for x, y, w, h in ((10, 18, 138, 182), (185, 18, 138, 182), (360, 56, 336, 106)):
        s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="26" fill="none" stroke="{GREY}" stroke-width="1.5" stroke-dasharray="6 5"/>')
    s.text(166, 238, t['parts'][0], size=16, bold=True)
    s.text(528, 238, t['parts'][1], size=16, bold=True)
    return s


def weak(t, num):
    s, v = Sheet(700, 280), eigen(laplacian(JOINED))[1][1]
    if v[0] < 0:
        v = [-x for x in v]
    at = [(140 + x * 1.32, 56 + y * 1.12) for x, y in RINGS]
    for i, j in JOINED[1]:
        w = (i, j) == (2, 3)
        bridge(s, at[i], at[j], 34, 34, INK, 7 if w else 2.5)
    for (x, y), a in zip(at, v, strict=True):
        s.add(f'<circle cx="{x}" cy="{y}" r="32" fill="{ORANGE if a > 0 else BLUE}" fill-opacity=".28" stroke="{ORANGE if a > 0 else BLUE}" stroke-width="2.5"/>')
        s.text(x, y + 6, num(a, 2), size=16, bold=True)
    mx = (at[2][0] + at[3][0]) / 2
    s.line(mx, at[2][1] + 10, mx, at[2][1] + 62, GREY, 1.5)
    s.text(mx, at[2][1] + 82, t['weak'], size=15)
    s.line(mx, 16, mx, at[2][1] - 14, GREY, 2, '6 5')
    s.text(70, 134, t['pos'], size=15)
    s.text(642, 134, t['neg'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((maps, matrices, baths, noise, plans, weak, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
