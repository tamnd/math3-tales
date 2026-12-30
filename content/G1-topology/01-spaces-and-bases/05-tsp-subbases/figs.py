"""The six pictures of G1 1.5, drawn from the heaps in sums.py."""
from kit import person
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import BLUE_HALF, NINE, STEPS, WALK, WISHES, YELLOW_HALF

ROOF, WALL, GREEN, YELLOW = '#b5523b', '#fbf3e4', '#398d76', '#c99a12'
TEXT = {
    'en': dict(
        blue='blue strip', yellow='yellow strip', green='overlap: a tile', trays=['three wishes', 'first tray: overlaps', 'second tray: unions'], all='everybody', none='nobody',
        frm='from step {} on', x='right and left', y='up and down', goal='the goal', lady='the lady', one='{5}: a district', lad='a district round the lady: all after 9', on='and so on',
        page='page', between='between p and q', bottom='bottom: not reached', top='top: the goal of the walk', walk='the walk',
        road=[('Two trays', 'overlaps, then unions'), ('Three wishes', 'nine districts'), ('The coarsest', 'only what is forced'),
              ('Strips', 'enough for a walk'), ('A queue', 'districts from order'), ('A dictionary', 'the same square, new')],
        titles=['An upright blue strip and a yellow strip from left to right with dashed sides. Where they cross there is a green rectangle',
                'Three rows of little towns with the houses A, B, C, D. Top: three wishes. Middle: B, C, everybody and nobody. Bottom: A, B, C and B, C, D',
                'A walk that jumps up and down and comes nearer to the middle, with a blue and a yellow strip round the middle',
                'A row of numbers that comes to a lady with a folding chair. A dashed frame round 5, another one from 10 to the lady',
                'Two squares. Left: a piece of the page of p, whole pages, and a piece of the page of q. Right: steps along the lower edge, and a district round the top of the middle page: the upper half of this page, all pages up to three quarters, and the lower half of that page',
                'Six steps: two trays, three wishes, the coarsest, strips, a queue, a dictionary']),
    'vi': dict(
        blue='dải lam', yellow='dải vàng', green='phần chung: một viên gạch', trays=['ba nguyện vọng', 'khay thứ nhất: phần chung', 'khay thứ hai: hợp'], all='cả thị trấn', none='khu rỗng',
        frm='kể từ bước {}', x='trái và phải', y='trên và dưới', goal='đích', lady='bà khách', one='{5}: một khu phố', lad='một khu phố chứa bà khách: mọi người sau số 9', on='cứ thế',
        page='trang', between='giữa p và q', bottom='dưới cùng: không phải đích', top='điểm trên cùng: đích của chuyến đi', walk='chuyến đi',
        road=[('Hai cái khay', 'phần chung, rồi hợp'), ('Ba nguyện vọng', 'chín khu phố'), ('Thô nhất', 'chỉ thêm điều bắt buộc'),
              ('Các dải giấy', 'đủ để xét chuyến đi'), ('Hàng người', 'khu phố từ thứ tự'), ('Từ điển', 'hình vuông cũ mà mới')],
        titles=['Một dải lam dựng đứng và một dải vàng nằm ngang, hai bên sườn nét đứt. Chỗ cắt nhau là một hình chữ nhật màu xanh lá',
                'Ba hàng thị trấn nhỏ với các nhà A, B, C, D. Trên: ba nguyện vọng. Giữa: B, C, cả thị trấn và khu rỗng. Dưới: A, B, C và B, C, D',
                'Một chuyến đi nhảy lên nhảy xuống và tiến về điểm giữa, với một dải lam và một dải vàng quanh điểm giữa',
                'Một hàng số dẫn đến một bà khách có ghế gấp. Một khung nét đứt quanh số 5, một khung khác từ số 10 đến bà khách',
                'Hai hình vuông. Bên trái: một phần trang của p, các trang trọn vẹn và một phần trang của q. Bên phải: các bước dọc cạnh dưới, và một khu phố chứa điểm trên cùng của trang giữa: nửa trên của trang này, mọi trang cho đến ba phần tư, và nửa dưới của trang ba phần tư',
                'Sáu bước: hai cái khay, ba nguyện vọng, thô nhất, các dải giấy, hàng người, từ điển']),
}


def band(s, x, y, w, h, colour, sides, opacity=.2):
    """A strip. Its two sides are dashed, and it has no end in the other direction."""
    s.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{colour}" fill-opacity="{opacity}"/>')
    if sides == 'upright':
        s.line(x, y, x, y + h, colour, 2.4, '8 6')
        s.line(x + w, y, x + w, y + h, colour, 2.4, '8 6')
    else:
        s.line(x, y, x + w, y, colour, 2.4, '8 6')
        s.line(x, y + h, x + w, y + h, colour, 2.4, '8 6')


def strips(t, num):
    s = Sheet(700, 310)
    s.rect(110, 10, 480, 290, '#fbf8f1', GREY, 1.2)
    band(s, 280, 10, 130, 290, BLUE, 'upright')
    band(s, 110, 110, 480, 84, YELLOW, 'across', .26)
    s.rect(280, 110, 130, 84, GREEN, None, opacity=.45)
    s.text(345, 157, t['green'], bold=True, size=15) if len(t['green']) < 20 else [s.text(345, 147 + 20 * i, w, bold=True, size=15) for i, w in enumerate(t['green'].split(': '))]
    s.text(345, 44, t['blue'], bold=True)
    s.text(500, 157, t['yellow'], bold=True)
    s.arrow(345, 74, 345, 54, BLUE, 2)
    s.arrow(345, 250, 345, 288, BLUE, 2)
    s.arrow(170, 152, 122, 152, YELLOW, 2)
    s.arrow(552, 152, 580, 152, YELLOW, 2)
    return s


def town(s, x, y, inside, name):
    """Four houses in a row. The dashed frame holds the district."""
    if inside:
        a, b = 'ABCD'.index(inside[0]), 'ABCD'.index(inside[-1])
        s.add(f'<rect x="{x + 34 * a - 1}" y="{y - 4}" width="{34 * (b - a) + 34}" height="46" rx="10" fill="{BLUE}" fill-opacity=".16" stroke="{BLUE}" '
              'stroke-width="2" stroke-dasharray="7 5"/>')
    for i, h in enumerate('ABCD'):
        cx = x + 16 + 34 * i
        s.rect(cx - 9, y + 16, 18, 20, WALL, INK, 1.2)
        s.poly([(cx - 13, y + 17), (cx, y + 3), (cx + 13, y + 17)], ROOF if h in inside else '#b9c0c7', INK, 1.2)
        s.text(cx, y + 32, h, size=14, bold=True)
    if name:
        s.text(x + 67, y + 62, name, size=15)


def wishes(t, num):
    s = Sheet(700, 328)
    rows = [WISHES, ('B', 'C', 'ABCD', ''), ('ABC', 'BCD')]
    assert sorted(chain_of(rows)) == sorted(NINE)
    for i, row in enumerate(rows):
        y = 44 + 112 * i if i < 2 else 268
        s.text(24, y - 18, t['trays'][i], at='start', bold=True)
        for j, inside in enumerate(row):
            town(s, 24 + 168 * j, y, inside, {'ABCD': t['all'], '': t['none']}.get(inside, '') if i == 1 else '')
    return s


def chain_of(rows):
    return [x for row in rows for x in row]


def walk(t, num):
    s = Sheet(700, 416)
    x0, y0, k = 180, 200, 310
    b, w = float(BLUE_HALF) * k, float(YELLOW_HALF) * k * .6
    band(s, x0 - b, 14, 2 * b, 372, BLUE, 'upright', .16)
    band(s, 40, y0 - w, 484, 2 * w, YELLOW, 'across', .24)
    pts = [(x0 + k * float(p), y0 - .6 * k * float(q)) for p, q in WALK]
    for (a, c), (d, e) in zip(pts, pts[1:], strict=False):
        s.line(a, c, d, e, GREY, 1.2)
    for n, (a, c) in enumerate(pts, 1):
        s.dot(a, c, GREEN if n >= max(STEPS) else ORANGE, 5)
        if n < 6:
            s.text(a + (12 if n < 5 else -12), c + (-6 if n % 2 == 0 else 16), num(n), size=15, at='start' if n < 5 else 'end')
    s.line(pts[5][0] + 2, pts[5][1] - 7, pts[5][0] + 4, pts[5][1] - 34, GREY, 1.2)
    s.text(pts[5][0] + 4, pts[5][1] - 40, num(6), size=15)
    s.dot(x0, y0, INK, 6)
    s.line(x0 - 24, y0 + 62, x0 - 4, y0 + 9, GREY, 1.3)
    s.text(x0 - 28, y0 + 78, t['goal'], size=15)
    s.text(540, 60, t['blue'], at='start', bold=True, colour=BLUE)
    s.text(540, 80, t['x'], at='start', size=15)
    s.text(540, 100, t['frm'].format(num(STEPS[0])), at='start', size=15)
    s.text(540, 186, t['yellow'], at='start', bold=True, colour='#8a6a0a')
    s.text(540, 206, t['y'], at='start', size=15)
    s.text(540, 226, t['frm'].format(num(STEPS[1])), at='start', size=15)
    return s


def queue(t, num):
    s = Sheet(700, 252)
    spots = [34, 84, 134, 184, 234, 284, 328, 368, 404, 438, 466, 490, 511, 529, 544, 556, 566, 574]
    y = 140
    s.line(20, y + 24, 684, y + 24, GREY, 1.4)
    for n, px in enumerate(spots, 1):
        r = 14 if n < 7 else max(3.2, 15 - 1.05 * (n - 5))
        s.dot(px, y + 24 - r, GREEN, r)
        if n <= 6:
            s.text(px, y + 15, num(n), bold=True, colour='#ffffff', size=16)
    s.add(f'<rect x="{spots[4] - 20}" y="{y - 14}" width="40" height="50" rx="10" fill="{BLUE}" fill-opacity=".14" stroke="{BLUE}" stroke-width="2.2" stroke-dasharray="7 5"/>')
    s.add(f'<rect x="{spots[9] - 16}" y="{y - 100}" width="{690 - spots[9] + 14}" height="136" rx="14" fill="{ORANGE}" fill-opacity=".1" stroke="{ORANGE}" stroke-width="2.2" stroke-dasharray="7 5"/>')
    s.add(person(('clara', dict(coat='#7a4a72', hair='#a9a39a')), 630, y + 24, .82, -1, -30))
    s.line(656, y + 24, 676, y - 6, '#8a5a2b', 3)
    s.line(676, y + 24, 656, y - 6, '#8a5a2b', 3)
    s.line(652, y - 6, 680, y - 6, '#8a5a2b', 4)
    s.text(spots[4], y + 60, t['one'], size=15, colour=BLUE, bold=True)
    s.text(630, y + 60, t['lady'], size=15, bold=True)
    s.text(690, y + 92, t['lad'], size=15, at='end', colour='#a5560c', bold=True)
    s.text(490, y - 18, t['on'], size=14)
    return s


def pages(t, num):
    s = Sheet(700, 350)
    side, top = 236, 40
    for x0 in (50, 400):
        s.rect(x0, top, side, side, '#fbf8f1', INK, 2.4)
    at = lambda x0, u, v: (x0 + side * u, top + side * (1 - v))
    # left: between p and q
    (px, py), (qx, qy) = at(50, .28, .62), at(50, .72, .4)
    s.rect(px, top, qx - px, side, BLUE, None, opacity=.2)
    for i in range(1, 9):
        u = px + (qx - px) * i / 9
        s.line(u, top, u, top + side, BLUE, 1.2)
    s.line(px, top, px, py, BLUE, 4)
    s.line(qx, qy, qx, top + side, BLUE, 4)
    s.add(f'<circle cx="{px}" cy="{py}" r="6" fill="#ffffff" stroke="{BLUE}" stroke-width="2.6"/><circle cx="{qx}" cy="{qy}" r="6" fill="#ffffff" stroke="{BLUE}" stroke-width="2.6"/>')
    s.text(px - 12, py + 6, 'p', italic=True, bold=True, at='end')
    s.text(qx + 12, qy + 6, 'q', italic=True, bold=True, at='start')
    s.text(50 + side / 2, 306, t['between'], bold=True)
    # right: the walk
    (mx, up), (ex, ey) = at(400, .5, 1), at(400, .75, .5)
    s.rect(mx, top, ex - mx, side, BLUE, None, opacity=.2)
    for i in range(1, 6):
        s.line(mx + (ex - mx) * i / 6, top, mx + (ex - mx) * i / 6, top + side, BLUE, 1.2)
    s.line(mx, ey, mx, top + side, GREY, 1.6)
    s.line(mx, top, mx, ey, BLUE, 4)
    s.line(ex, ey, ex, top + side, BLUE, 4)
    for cx in (mx, ex):
        s.add(f'<circle cx="{cx}" cy="{ey}" r="6" fill="#ffffff" stroke="{BLUE}" stroke-width="2.6"/>')
    for n in range(2, 14):
        s.dot(*at(400, .5 + 1 / n, 0), GREEN if n >= 4 else ORANGE, 5)
    s.dot(mx, up, ORANGE, 7)
    s.add(f'<circle cx="{mx}" cy="{top + side}" r="6" fill="#ffffff" stroke="{INK}" stroke-width="2"/>')
    s.text(518, 24, t['top'], size=15, bold=True, colour='#a5560c')
    s.text(mx - 2, 300, num(1) + '/' + num(2), size=14)
    s.text(ex, 300, num(3) + '/' + num(4), size=14)
    s.arrow(632, 318, mx + 24, 318, GREEN, 2.2)
    s.text(mx + 62, 338, t['walk'], size=15, colour=GREEN, bold=True)
    s.text(mx - 14, 246, t['bottom'].split(': ')[0], size=14, at='end')
    s.text(mx - 14, 263, t['bottom'].split(': ')[1], size=14, at='end')
    return s


def road(t, num):
    s = Sheet(700, 220)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((strips, wishes, walk, queue, pages, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
