"""The pictures of D11 6.4: posts with ropes, a ring of four that falls into two elbows, and the sheets of the elbows."""
from math import comb, cos, hypot, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import PAIRS, POSTS, SEVEN, SIX, columns, sheet

TEXT = {
    'en': dict(
        three='ring of three', four='ring of four', five='ring of five', fine='allowed', bad='forbidden', seventh='the seventh?', ring='a ring of four', cut='two elbows', middle='middle post', outer='outer post',
        ropes='ropes', elbows='elbows', elbow=['1 elbow', '3 elbows', '6 elbows'], post='post', line='twice the ropes, less three',
        road=[('Ring of four', 'forbidden in the hall'), ('Six ropes', 'a plan that is full'), ('Elbow', 'two ropes at a post'),
              ('Seven ropes', 'at least 13 elbows'), ('Ten pairs', 'some pair gets two'), ('Six is the most', 'the count and a plan')],
        titles=['Five posts three times: with a ring of three, with a ring of four that is forbidden, and with a ring of five',
                'Six ropes make two triangles with the common post A. A dashed seventh rope from B to D closes the ring A, B, D, E',
                'A ring of four posts P, Q, R, S. Beside it its two halves: the elbow over Q and the elbow over S, both from P to R',
                'A plan with seven ropes and its sheet with five middle posts and ten outer pairs. Sums across 3, 3, 3, 3, 1, and the total is 13',
                'Three posts with two, three and four ropes. Arcs between the ropes mark one, three and six elbows',
                'A graph with the points 0, 0, 1, 3, 6 for 0 to 4 ropes, and a straight line that touches them at 2 and 3',
                'The plan with two triangles and its sheet. Ten strokes, one in each of the ten columns',
                'Six steps: ring of four, six ropes, elbow, seven ropes, ten pairs, six is the most']),
    'vi': dict(
        three='vòng ba cọc', four='vòng bốn cọc', five='vòng năm cọc', fine='được phép', bad='bị cấm', seventh='sợi thứ bảy?', ring='một vòng bốn cọc', cut='hai khuỷu dây', middle='cọc giữa', outer='cọc ngoài',
        ropes='số dây', elbows='số khuỷu', elbow=['1 khuỷu', '3 khuỷu', '6 khuỷu'], post='cọc', line='hai lần số dây, trừ ba',
        road=[('Vòng bốn cọc', 'bị cấm trong sảnh'), ('Sáu sợi dây', 'một cách mắc đã đầy'), ('Khuỷu dây', 'hai dây gặp ở một cọc'),
              ('Bảy sợi dây', 'ít nhất 13 khuỷu'), ('Mười cặp cọc', 'có cặp nhận hai khuỷu'), ('Nhiều nhất là sáu', 'phép đếm và một cách mắc')],
        titles=['Ba lần năm cây cọc: có vòng ba cọc, có vòng bốn cọc bị cấm, và có vòng năm cọc',
                'Sáu sợi dây tạo thành hai tam giác có chung cọc A. Sợi thứ bảy, nét đứt, từ B đến D khép kín vòng A, B, D, E',
                'Một vòng bốn cọc P, Q, R, S. Bên cạnh là hai nửa của vòng: khuỷu qua Q và khuỷu qua S, đều đi từ P đến R',
                'Một cách mắc bảy sợi dây và tờ bảng năm cọc giữa, mười cặp cọc ngoài. Tổng ngang 3, 3, 3, 3, 1, tất cả là 13',
                'Ba cây cọc có hai, ba và bốn sợi dây. Các cung tròn giữa các sợi dây đánh dấu một, ba và sáu khuỷu',
                'Đồ thị có các điểm 0, 0, 1, 3, 6 ứng với 0 đến 4 sợi dây, và một đường thẳng chạm các điểm ấy ở 2 và 3',
                'Cách mắc hai tam giác và tờ bảng của cách mắc ấy. Mười nét gạch, mỗi cột trong mười cột có một nét',
                'Sáu bước: vòng bốn cọc, sáu sợi dây, khuỷu dây, bảy sợi dây, mười cặp cọc, nhiều nhất là sáu']),
}


def strokes(s, x, y, w, h, marks, rows, cols, across=True, down=True, strong=()):
    """A sheet of strokes whose first cell has its corner at (x, y), with the sums of the rows on the right and of the columns below."""
    n, m = len(marks), len(marks[0])
    for i, row in enumerate(marks):
        s.text(x - 12, y + i * h + h / 2 + 5, rows[i], at='end', size=15)
        for j, mark in enumerate(row):
            s.rect(x + j * w, y + i * h, w, h, ORANGE if (i, j) in strong else '#fff', PALE, 1.5, opacity=.25 if (i, j) in strong else 1)
            if mark:
                cx, cy = x + j * w + w / 2, y + i * h + h / 2
                s.line(cx - 3, cy + h * .3, cx + 3, cy - h * .3, INK, 3.5)
        if across:
            s.cell(x + m * w + 12, y + i * h + 3, 34, h - 6, sum(row), BLUE, .18, bold=True)
    for j in range(m):
        s.text(x + j * w + w / 2, y - 10, cols[j], size=15)
        if down:
            s.cell(x + j * w + w / 2 - 15, y + n * h + 10, 30, 28, sum(r[j] for r in marks), ORANGE, .2, bold=True)
    s.rect(x, y, m * w, n * h, 'none', GREY, 1.5)
    if across and down:
        s.cell(x + m * w + 12, y + n * h + 10, 34, 28, sum(map(sum, marks)), INK, .12, bold=True)


def corners(cx, cy, r):
    return [(cx + r * sin(2 * pi * i / 5), cy - r * cos(2 * pi * i / 5)) for i in range(5)]


def posts(s, cx, cy, r, ropes, strong=(), dashed=()):
    """The five posts on a circle, the ropes between them, and the letters on the posts."""
    at = corners(cx, cy, r)
    for a, b in ropes:
        hot = (a, b) in strong
        s.line(*at[a], *at[b], ORANGE if hot else BLUE, 5 if hot else 3)
    for a, b in dashed:
        s.line(*at[a], *at[b], ORANGE, 4, '8 7')
    for p, letter in zip(at, POSTS, strict=True):
        s.dot(*p, INK, 14, letter)
    return at


def three_rings(t):
    s = Sheet(700, 250)
    for k, (ring, name) in enumerate((((0, 1, 2), 'three'), ((0, 1, 3, 4), 'four'), ((0, 1, 2, 3, 4), 'five'))):
        cx = 122 + 228 * k
        ropes = [tuple(sorted((ring[i], ring[(i + 1) % len(ring)]))) for i in range(len(ring))]
        posts(s, cx, 104, 76, ropes, ropes if name == 'four' else ())
        s.text(cx, 212, t[name], bold=True)
        s.text(cx, 236, t['bad' if name == 'four' else 'fine'], size=15)
    return s


def full(t):
    s = Sheet(700, 302)
    at = posts(s, 350, 142, 118, SIX, [(0, 1), (0, 4), (3, 4)], [(1, 3)])
    (bx, by), (dx, dy) = at[1], at[3]
    s.arrow(350, 268, bx + .6 * (dx - bx), by + .6 * (dy - by) + 6, GREY, 1.5)  # up to the dashed rope
    s.text(350, 288, t['seventh'], bold=True)
    return s


def halves(t):
    s = Sheet(700, 290)
    ring = dict(P=(60, 140), Q=(150, 50), R=(240, 140), S=(150, 230))
    for a, b in ('PQ', 'QR', 'RS', 'SP'):
        s.line(*ring[a], *ring[b], BLUE if 'Q' in (a, b) else ORANGE, 4, '' if 'Q' in (a, b) else '9 6')
    for name, p in ring.items():
        s.dot(*p, INK, 15, name)
    s.text(150, 276, t['ring'], bold=True)
    s.arrow(280, 140, 330, 140, INK)
    for dy, mid in ((-24, 'Q'), (24, 'S')):
        p, q, r = (400, 140 + dy), (490, (50 if mid == 'Q' else 230) + dy * .2), (580, 140 + dy)
        colour, dash = (BLUE, '') if mid == 'Q' else (ORANGE, '9 6')
        s.line(*p, *q, colour, 4, dash)
        s.line(*q, *r, colour, 4, dash)
        for at, name in ((p, 'P'), (q, mid), (r, 'R')):
            s.dot(*at, INK, 15, name)
        s.text(q[0] + 24, q[1] + 5, t['middle'], at='start', size=15)
    for x in (376, 604):
        s.text(x, 92, t['outer'], size=15)
    s.text(490, 276, t['cut'], bold=True)
    return s


def plan(t, ropes):
    s, x, y, w, h = Sheet(700, 268), 262, 44, 38, 34
    posts(s, 110, 128, 82, ropes)
    full = [(i, j) for j, c in enumerate(columns(ropes)) if c > 1 for i in range(5)]
    strokes(s, x, y, w, h, sheet(ropes), POSTS, [POSTS[a] + POSTS[b] for a, b in PAIRS], strong=full)
    return s


def fans(t):
    s, spread = Sheet(700, 226), {2: (-32, 32), 3: (-62, 0, 62), 4: (-78, -26, 26, 78)}
    for k, d in enumerate((2, 3, 4)):
        cx, cy, n = 122 + 228 * k, 156, 0
        for a in spread[d]:
            s.line(cx, cy, cx + 106 * sin(a * pi / 180), cy - 106 * cos(a * pi / 180), BLUE, 3)
        for i, a in enumerate(spread[d]):
            for b in spread[d][i + 1:]:
                s.arc(cx, cy, 26 + 13 * n, 90 - b, 90 - a, ORANGE, 2.5)
                n += 1
        assert n == comb(d, 2)
        s.dot(cx, cy, INK, 14)
        s.text(cx, 204, t['elbow'][k], bold=True)
    return s


def touching(t):
    s = Sheet(700, 360)
    p = s.plane(170, 230, 92, (0, 4), (-3, 6), unit_y=30, numbers=False, names=(t['ropes'], t['elbows']))
    for v in range(-3, 7):
        s.text(160, p(0, v)[1] + 5, str(v).replace('-', '\u2212'), GREY, at='end', size=14)
    for d in range(1, 5):
        s.text(p(d, 0)[0] + 12, 248, d, GREY, size=14)
    (x1, y1), (x2, y2) = p(0, -3), p(4, 5)
    length = hypot(x2 - x1, y2 - y1)
    s.line(x1, y1, x2 + 20 * (x2 - x1) / length, y2 + 20 * (y2 - y1) / length, BLUE, 3)
    for d in range(5):
        e = comb(d, 2)
        if e > 2 * d - 3:
            s.line(*p(d, e), *p(d, 2 * d - 3), ORANGE, 2, '5 5')
        s.dot(*p(d, e), ORANGE, 8)
    s.text(p(2, 0)[0] + 34, p(0, -1)[1] + 32, t['line'], at='start', bold=True, size=15)
    return s


def road(t):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, picture in enumerate((three_rings, full, halves, lambda t: plan(t, SEVEN), fans, touching, lambda t: plan(t, SIX), road)):
        picture(t).save(f'{i + 1:02}', lang, t['titles'][i])


both(draw, TEXT)
