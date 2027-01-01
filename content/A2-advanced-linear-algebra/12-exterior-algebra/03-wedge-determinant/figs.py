"""The six pictures of A2 12.3, drawn from the plates and the sheets in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Plane, Sheet, both
from sums import BACK, OUT, SHEETS, M, S, T, act, area, compound, det, mul

GREEN = '#398d76'
TEXT = {
    'en': dict(
        press='T', before='before', after='after', area='area', plate='plate M', table='table for sheets', out='out', into='in',
        minor=['rows 1 and 2', 'columns 1 and 3', '1 · 2 − 3 · 0 = 2'],
        room=['floor', 'space', 'floor'], sheet='label of the sheet', rows='label of the rows',
        road=[('212 lines', 'each sheet measured twice'), ('One kind only', 'so the press multiplies'), ('One tile', 'gives the factor 5'),
              ('Two presses', '−2 · 5 = −10'), ('Factor 0', 'flat, and no way back'), ('Several kinds', 'a table of small determinants')],
        titles=['On the left a small cat on squared paper, on the right the same cat, larger and leaning, on slanted squares',
                'Four sheets above and the four sheets after the press below. Areas 1, 2, 6, −2 and 5, 10, 30, −10',
                'A tile, then a sheet of area 5, then a sheet of area −10 in another colour',
                'A plate of 3 by 3 with four places marked, and a table of 3 by 3 with one place marked. It holds 2',
                'Three stations: floor, space, floor. The labels 1, 2, 2 and 1, 3, 6 are multiplied place by place and give 19',
                'Six steps: 212 lines, one kind only, one tile, two presses, factor 0, several kinds']),
    'vi': dict(
        press='T', before='trước', after='sau', area='diện tích', plate='tấm biển M', table='bảng dành cho các tấm', out='ra', into='vào',
        minor=['hàng 1 và 2', 'cột 1 và 3', '1 · 2 − 3 · 0 = 2'],
        room=['sàn', 'không gian', 'sàn'], sheet='nhãn của tấm', rows='nhãn của hai hàng',
        road=[('212 dòng', 'tấm nào cũng đo hai lần'), ('Chỉ có một loại', 'nên máy chỉ làm phép nhân'), ('Một viên gạch', 'cho biết số nhân 5'),
              ('Hai máy nối nhau', '−2 · 5 = −10'), ('Số nhân 0', 'bẹp, hết đường quay lại'), ('Nhiều loại', 'một bảng định thức con')],
        titles=['Bên trái là con mèo nhỏ trên giấy kẻ ô, bên phải là con mèo ấy, to hơn và nghiêng, trên các ô xiên',
                'Phía trên là bốn tấm, phía dưới là bốn tấm ấy sau khi qua máy. Diện tích 1, 2, 6, −2 và 5, 10, 30, −10',
                'Một viên gạch, rồi một tấm diện tích 5, rồi một tấm diện tích −10 khác màu',
                'Tấm biển 3 nhân 3 có bốn chỗ tô màu, và bảng 3 nhân 3 có một chỗ tô màu ghi số 2',
                'Ba chặng: sàn, không gian, sàn. Hai nhãn 1, 2, 2 và 1, 3, 6 nhân với nhau từng chỗ, được 19',
                'Sáu bước: 212 dòng, chỉ có một loại, một viên gạch, hai máy nối nhau, số nhân 0, nhiều loại']),
}


def machine(s, x, y, word, r=30):
    s.rect(x - r, y - r, 2 * r, 2 * r, '#5b6168', INK, 2.5, 6)
    s.text(x, y + 9, word, '#fff', size=26, bold=True)


def cats(t, num):
    s = Sheet(700, 400)
    u = 22
    p, q = Plane(30, 366, u), Plane(300, 366, u)
    n = 4

    def grid(o, image):
        for i in range(n + 1):
            s.line(*o(*image((i, 0))), *o(*image((i, n))), '#cfc8b8', 1.5)
            s.line(*o(*image((0, i))), *o(*image((n, i))), '#cfc8b8', 1.5)
    grid(p, lambda x: x)
    grid(q, lambda x: act(T, x))
    s.poly([p(0, 0), p(1, 0), p(1, 1), p(0, 1)], BLUE, INK, 1.5, .35)
    s.poly([q(0, 0), q(*act(T, (1, 0))), q(*act(T, (1, 1))), q(*act(T, (0, 1)))], BLUE, INK, 1.5, .35)
    scale = 4 * u / 66
    x, y = p(2.15, .02)
    s.add(kit.cat(x, y, scale, look=1))
    (a, b), (c, d) = T
    # the paper has its second axis up, the screen has it down
    x, y = q(*act(T, (2.15, .02)))
    s.add(f'<g transform="matrix({a} {-c} {-b} {d} {x:.1f} {y:.1f})">{kit.cat(0, 0, scale, look=1)}</g>')
    machine(s, 214, 322, t['press'])
    s.arrow(128, 322, 176, 322, INK, 3)
    s.arrow(252, 322, 300, 322, INK, 3)
    return s


def four(t, num):
    s = Sheet(700, 330)
    u, x, y1, y2 = 17, 80, 72, 284
    for a, b in SHEETS:
        c, d = act(T, a), act(T, b)
        width = max(4, c[0] + d[0] + 1)
        for _, y0, top in (((a, b), y1, 3), ((c, d), y2, 10)):
            p = Plane(x, y0, u)
            w = 4 if y0 == y1 else width
            for i in range(w + 1):
                s.line(*p(i, 0), *p(i, top), '#e4dfd2', 1)
            for j in range(top + 1):
                s.line(*p(0, j), *p(w, j), '#e4dfd2', 1)
        for (g, h), y0 in (((a, b), y1), ((c, d), y2)):
            p = Plane(x, y0, u)
            value = area(g, h)
            top = (g[0] + h[0], g[1] + h[1])
            s.poly([p(0, 0), p(*g), p(*top), p(*h)], BLUE if value > 0 else ORANGE, INK, 2, .5)
            s.arrow(*p(0, 0), *p(*g), INK, 2.5, head=8)
            s.arrow(*p(0, 0), *p(*h), INK, 2.5, head=8)
            s.text(p(2 if y0 == y1 else (width - 1) / 2, 0)[0], y0 + 26, num(value), size=21, bold=True)
        x += width * u + 38
    s.text(14, 52, t['before'], at='start', size=15, bold=True)
    s.text(14, 204, t['after'], at='start', size=15, bold=True)
    return s


def chain(t, num):
    s = Sheet(700, 270)
    u = 25
    e = ((1, 0), (0, 1))
    first = tuple(act(T, x) for x in e)
    last = tuple(act(S, x) for x in first)
    for x, (g, h) in ((40, e), (246, first), (520, last)):
        p = Plane(x, 206, u)
        w, top = max(g[0] + h[0], 2), max(g[1] + h[1], 2)
        for i in range(w + 1):
            s.line(*p(i, 0), *p(i, top), '#e4dfd2', 1)
        for j in range(top + 1):
            s.line(*p(0, j), *p(w, j), '#e4dfd2', 1)
        value = area(g, h)
        s.poly([p(0, 0), p(*g), p(g[0] + h[0], g[1] + h[1]), p(*h)], BLUE if value > 0 else ORANGE, INK, 2, .5)
        s.arrow(*p(0, 0), *p(*g), INK, 3.5, head=11)
        s.arrow(*p(0, 0), *p(*h), GREEN, 3.5, head=11)
        s.text(p(w / 2, 0)[0], 246, num(value), size=24, bold=True)
    for x, w in ((172, 'T'), (430, 'S')):
        machine(s, x, 160, w, 27)
        s.arrow(x - 62, 160, x - 32, 160, INK, 3)
        s.arrow(x + 32, 160, x + 62, 160, INK, 3)
    s.text(172, 216, '· 5', size=19, bold=True)
    s.text(430, 216, '· (−2)', size=19, bold=True)
    return s


def small(t, num):
    s = Sheet(700, 270)
    s.text(140, 34, t['plate'], bold=True)
    w, h, x0, y0 = 58, 44, 53, 62
    for i, row in enumerate(M):
        for j, v in enumerate(row):
            hit = i < 2 and j != 1
            s.cell(x0 + w * j, y0 + h * i, w - 4, h - 4, num(v), ORANGE if hit else GREY, .45 if hit else .12, bold=hit)
    s.text(140, 226, f"{t['minor'][0]}, {t['minor'][1]}", size=15)
    s.arrow(244, 124, 402, 124, INK, 2.5)
    s.text(322, 108, t['minor'][2], bold=True, size=15)
    s.text(560, 34, t['table'], bold=True)
    names = ('12', '13', '23')
    x1, y1 = 470, 84
    for j, n in enumerate(names):
        s.text(x1 + w * j + 27, y1 - 10, n, GREY, size=15, bold=True)
        s.text(x1 - 18, y1 + h * j + 26, n, GREY, size=15, bold=True)
    for i, row in enumerate(compound(M)):
        for j, v in enumerate(row):
            hit = (i, j) == (0, 1)
            s.cell(x1 + w * j, y1 + h * i, w - 4, h - 4, num(v), ORANGE if hit else GREY, .45 if hit else .12, bold=hit)
    return s


def through(t, num):
    s = Sheet(700, 392)
    u, top = 20, 220
    col, row = [r[0] for r in compound(OUT)], compound(BACK)[0]
    for x, n, fill in ((20, 0, SAND), (255, 1, '#fbf4df'), (490, 2, SAND)):
        s.rect(x, 14, 190, top, fill, INK, 1.5, 8)
        s.text(x + 95, 40, t['room'][n], bold=True)
    for x, word in ((232, 'B'), (467, 'A')):
        s.arrow(x - 20, 124, x + 20, 124, INK, 3)
        s.text(x, 112, word, size=19, bold=True)

    def floor(x):
        p = Plane(x, 220, u)
        for i in range(6):
            s.line(*p(i, 0), *p(i, 8), '#cfc8b8', 1)
        for j in range(9):
            s.line(*p(0, j), *p(5, j), '#cfc8b8', 1)
        return p
    p = floor(65)
    s.poly([p(0, 0), p(1, 0), p(1, 1), p(0, 1)], BLUE, INK, 2, .5)

    def q(x, y, z):
        return 334 - 25 * x + 34 * y, 142 + 17 * x + 12 * y - 34 * z
    a, b = tuple(r[0] for r in OUT), tuple(r[1] for r in OUT)
    for v, n in (((2, 0, 0), '1'), ((0, 2.4, 0), '2'), ((0, 0, 2), '3')):
        s.arrow(*q(0, 0, 0), *q(*v), GREY, 1.5, head=7)
        x, y = q(*(c * 1.15 for c in v))
        s.text(x, y + 5, n, GREY, size=14, bold=True)
    s.poly([q(0, 0, 0), q(*a), q(*(x + y for x, y in zip(a, b, strict=True))), q(*b)], BLUE, INK, 2, .5)
    c = mul(BACK, OUT)
    g, h = (c[0][0], c[1][0]), (c[0][1], c[1][1])
    p = floor(535)
    s.poly([p(0, 0), p(*g), p(g[0] + h[0], g[1] + h[1]), p(*h)], BLUE, INK, 2, .5)
    for o, e in ((p, (g, h)), (q, (a, b))):
        for v in e:
            s.arrow(*o(*([0] * len(v))), *o(*v), INK, 2.5, head=9)
    for y, word, vals in ((274, t['sheet'], col), (324, t['rows'], row)):
        s.text(214, y + 5, word, at='end', size=15, bold=True)
        for i, v in enumerate(vals):
            s.cell(238 + 84 * i, y - 20, 62, 38, num(v), (BLUE, GREEN, ORANGE)[i], .25, bold=True)
    for i, (x, y) in enumerate(zip(row, col, strict=True)):
        s.text(269 + 84 * i, 374, num(x * y), size=20, bold=True)
        if i < 2:
            s.text(311 + 84 * i, 374, '+', size=20)
    s.text(486, 374, '=', size=20)
    s.text(548, 374, num(det(c)), size=26, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'], w=204)
    return s


def draw(lang, t, num):
    for n, (title, one) in enumerate(zip(t['titles'], (cats, four, chain, small, through, road), strict=True), 1):
        one(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
