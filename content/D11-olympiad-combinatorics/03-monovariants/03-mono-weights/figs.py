"""The eight pictures of D11 3.3, drawn from the armies and the weights in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ROW2, ROW4, X, distance, positions

PEG, GOLD = '#9a6434', '#398d76'
TEXT = {
    'en': dict(
        goal='goal', row='row', line='white line', more='and so on without end', start='start', jump='jump', end='end', after='before jumps', middle='middle column', total='all together',
        near='towards the goal', far='away from the goal', over='across the column', same='stays the same', less='falls', before='before', then='after', rest='rest', sum='x³ + x² + x² = 1', side='x⁴ + x⁵ + x⁶ + ... = x²',
        dist='distance', jumps='jumps', top='top pegs', lath='the whole lath = 1',
        road=[('Many tries', 'they prove nothing'), ('Weigh the holes', 'near is heavy'), ('Check each jump', 'three kinds'),
              ('Weigh all pegs', 'exactly 1'), ('Each part is less', 'so row 5 is too far')],
        titles=['A board with pegs in all holes below a line, and a goal in row 5 above it', 'Four pegs and three jumps into row 2',
                'The weights of the holes near the goal: 1, 0.618, 0.382, 0.236 and so on', 'A jump towards the goal, a jump away from it and a jump across its column, with the weights',
                'A lath of length 1 that is cut into x squared, x cubed and so on', 'The endless army with the weight of each column', 'The twenty pegs for row 4 and their nineteen jumps in six pictures',
                'Five steps: many tries, weigh the holes, check each jump, weigh all pegs, each part is less']),
    'vi': dict(
        goal='đích', row='hàng', line='vạch trắng', more='cứ thế đến vô tận', start='lúc đầu', jump='cú nhảy', end='cuối cùng', after='trước các cú', middle='cột giữa', total='tất cả cộng lại',
        near='về phía đích', far='ra xa đích', over='ngang qua cột có đích', same='giữ nguyên', less='giảm', before='trước', then='sau', rest='còn lại', sum='x³ + x² + x² = 1', side='x⁴ + x⁵ + x⁶ + ... = x²',
        dist='khoảng cách', jumps='cú nhảy', top='chốt cao nhất', lath='cả thanh gỗ = 1',
        road=[('Thử nhiều lần', 'chưa chứng minh gì'), ('Cân từng lỗ', 'gần đích thì nặng'), ('Xét mọi cú nhảy', 'có ba loại'),
              ('Cân cả đội quân', 'đúng bằng 1'), ('Mỗi phần nhẹ hơn', 'nên hàng 5 quá xa')],
        titles=['Tấm bảng có chốt ở mọi lỗ dưới vạch, và đích ở hàng 5 phía trên', 'Bốn chiếc chốt và ba cú nhảy lên hàng 2',
                'Trọng lượng các lỗ gần đích: 1; 0,618; 0,382; 0,236 ...', 'Một cú nhảy về phía đích, một cú ra xa đích và một cú ngang qua cột có đích, kèm trọng lượng',
                'Thanh gỗ dài 1 được cưa thành x bình phương, x lập phương ...', 'Đội quân vô tận với trọng lượng từng cột', 'Hai mươi chiếc chốt lên hàng 4 và mười chín cú nhảy trong sáu hình',
                'Năm bước: thử nhiều lần, cân từng lỗ, xét mọi cú nhảy, cân cả đội quân, mỗi phần nhẹ hơn']),
}


def hole(s, x, y, r=5):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff" stroke="{GREY}" stroke-width="1.3"/>')


def white_line(s, x1, x2, y):
    """The white line of the board, with a dark edge so that one sees it on white paper."""
    s.line(x1, y, x2, y, '#6b6b6b', 7)
    s.line(x1, y, x2, y, '#fff', 3.6)


def board(s, x0, y0, u, cols, rows, pegs, goal=None, r=7, v=None):
    """(x0, y0) is the hole (0, 0). Rows go up on the sheet."""
    v = v or u

    def at(h):
        return x0 + h[0] * u, y0 - h[1] * v
    white_line(s, x0 + (cols[0] - .6) * u, x0 + (cols[1] + .6) * u, y0 - .5 * v)
    for c in range(cols[0], cols[1] + 1):
        for y in range(rows[0], rows[1] + 1):
            p = at((c, y))
            if (c, y) in pegs:
                s.dot(*p, PEG, r)
            else:
                hole(s, *p, max(2.5, r * .45))
    if goal:
        s.ring(*at(goal), r + 5, colour=GOLD, width=3, dash='')
    return at


def leap(s, a, b, r, colour=BLUE, label=None, bend=.35, width=2.4):
    """A curved arrow from hole to hole."""
    (x1, y1), (x2, y2) = a, b
    dx, dy = x2 - x1, y2 - y1
    n = (dx * dx + dy * dy) ** .5
    if dx:
        side = -1
        px, py = 0, side
    else:
        px, py = 1, 0
    mx, my = (x1 + x2) / 2 + px * n * bend, (y1 + y2) / 2 + py * n * bend
    d = ((x2 - mx) ** 2 + (y2 - my) ** 2) ** .5
    ex, ey = x2 - (x2 - mx) / d * (r + 2), y2 - (y2 - my) / d * (r + 2)
    s.path(f'M{x1:.1f} {y1:.1f}Q{mx:.1f} {my:.1f} {ex:.1f} {ey:.1f}', stroke=colour, width=width)
    s.arrow(ex - (x2 - mx) / d * 9, ey - (y2 - my) / d * 9, ex, ey, colour, width, head=9)
    if label is not None:
        lx, ly = (x1 + x2) / 2 + px * (n * bend / 2 + 8), (y1 + y2) / 2 + py * (n * bend / 2 + 8)
        s.add(f'<ellipse cx="{lx:.1f}" cy="{ly:.1f}" rx="{5 * len(str(label)) + 2}" ry="7" fill="#fff"/>')
        s.text(lx, ly + 5, label, size=14, bold=True)


def whole(t, num):
    s = Sheet(700, 410)
    full = {(c, y) for c in range(-7, 8) for y in range(-4, 1)}
    at = board(s, 350, 250, 34, (-7, 7), (-4, 5), full, (0, 5), 8)
    x, y = at((0, 5))
    s.line(x, 8, x, y - 11, GREY, 1.5)
    s.text(x + 14, y - 20, t['goal'], at='start', bold=True)
    for k in range(1, 6):
        s.text(at((-7, k))[0] - 24, at((0, k))[1] + 5, f"{t['row']} {k}", at='end', size=15)
    s.text(at((7, 0))[0] + 26, at((0, .5))[1] + 5, t['line'], at='start', size=14)
    for c in (-5, 0, 5):
        s.arrow(at((c, 0))[0], at((0, -4.45))[1], at((c, 0))[0], at((0, -5.1))[1] - 2, GREY, 2, head=8)
    for side in (-1, 1):
        s.arrow(350 + side * 7.45 * 34, 318, 350 + side * 8.1 * 34, 318, GREY, 2, head=8)
    return s


def four(t, num):
    s = Sheet(700, 205)
    steps = positions(ROW2)
    for n, pegs in enumerate(steps):
        x0 = 62 + n * 176
        at = board(s, x0, 130, 36, (-1, 2), (-1, 2), pegs, (0, 2), 9)
        s.text(x0 + 18, 196, t['start'] if n == 0 else f"{t['jump']} {n}", size=15)
        if n < 3:
            leap(s, *map(at, ROW2[1][n]), 9)
    return s


def weights(t, num):
    """The rows 5 to 1 above the white line, and the first row of pegs below it."""
    s, u, v = Sheet(700, 412), 64, 64
    x0, y0 = 404, 42
    for k in range(6):
        y = y0 + k * v + (18 if k == 5 else 0)
        s.text(122, y + 5, t['top'] if k == 5 else f"{t['row']} {5 - k}", at='end', size=15)
    white_line(s, 138, 670, y0 + 4.5 * v + 9)
    s.text(122, y0 + 4.5 * v + 14, t['line'], at='end', size=15)
    for c in range(-4, 5):
        for k in range(6):
            d = abs(c) + k
            x, y = x0 + c * u, y0 + k * v + (18 if k == 5 else 0)
            w = X ** d
            s.rect(x - 30, y - 28, 60, 56, GOLD if d == 0 else PEG if k == 5 else BLUE, '#fff', 2, 6, .85 if d == 0 else .22 if k == 5 else .08 + .55 * w)
            s.text(x, y + 1, num(w, 3) if d else '1', '#fff' if d == 0 else INK, size=17, bold=True)
            s.text(x, y + 20, t['goal'] if d == 0 else ('x' if d == 1 else 'x' + ''.join('⁰¹²³⁴⁵⁶⁷⁸⁹'[int(k)] for k in str(d))), '#fff' if d == 0 else INK, size=14)
    return s


def kinds(t, num):
    s = Sheet(700, 330)
    cases = [(t['near'], (0, 3), (0, 5), t['same']), (t['far'], (1, 4), (3, 4), t['less']), (t['over'], (-1, 4), (1, 4), t['less'])]
    for n, (word, a, b, res) in enumerate(cases):
        x0, u = 90 + n * 228 + (-20 if n == 1 else 20 if n == 2 else 0), 50
        y0 = 62 + 5 * u
        m = ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)
        cols = (-1, 1) if n != 1 else (0, 3)
        def at(h, x0=x0, y0=y0, u=u):
            return x0 + h[0] * u, y0 - h[1] * u
        for c in range(cols[0], cols[1] + 1):
            for y in (3, 4, 5):
                hole(s, *at((c, y)), 5)
        s.ring(*at((0, 5)), 17, colour=GOLD, width=3, dash='')
        for h in (a, m):
            s.add(f'<circle cx="{at(h)[0]}" cy="{at(h)[1]}" r="11" fill="#dcc3a5" stroke="{PEG}" stroke-width="1.5"/>')
        s.dot(*at(b), PEG, 11)
        leap(s, at(a), at(b), 11, bend=.42)
        cx = [110, 350, 590][n]
        s.text(cx, 24, word, bold=True)
        w = [X ** distance(h, 5) for h in (a, m, b)]
        both_before = num(w[0] + w[1], 3) if w[0] + w[1] < .999 else num(1)
        s.text(cx, 236, f"{t['before']}: {num(w[0], 3)} + {num(w[1], 3)} = {both_before}", size=15)
        s.text(cx, 260, f"{t['then']}: {num(w[2], 3) if w[2] < 1 else num(1)}", size=15)
        s.text(cx, 292, res, bold=True)
    return s


def lath(t, num):
    s, x0, L = Sheet(700, 330), 30, 560
    names = ['x²', 'x³', 'x⁴', 'x⁵']
    rests = ['x', 'x²', 'x³', 'x⁴']
    s.rect(x0, 30, L, 30, '#d8cdb8', GREY, 1.5)
    s.text(x0 + L / 2, 51, t['lath'], bold=True)
    for n in range(4):
        y, x = 80 + n * 50, x0
        for k in range(n + 1):
            w = X ** (k + 2) * L
            s.rect(x, y, w, 30, BLUE, INK, 1.2, opacity=.45 if k == n else .2)
            s.text(x + w / 2, y + 21, names[k], bold=k == n)
            x += w
        s.rect(x, y, x0 + L - x, 30, PALE, GREY, 1.2)
        s.text(x0 + L + 14, y + 21, f"{t['rest']} {rests[n]}", at='start')
        if x0 + L - x > 60:
            s.text((x + x0 + L) / 2, y + 21, rests[n])
    y, x = 280, x0
    k = 2
    while X ** k * L > .8:
        w = X ** k * L
        s.rect(x, y, w, 30, BLUE, INK, 1, opacity=.3)
        if k < 7:
            s.text(x + w / 2, y + 21, 'x' + '⁰¹²³⁴⁵⁶⁷⁸⁹'[k], size=16 if k < 6 else 14)
        x += w
        k += 1
    s.text(x0 + L + 14, y + 21, '= 1', at='start', bold=True)
    return s


def army(t, num):
    s, u = Sheet(700, 400), 62
    x0, y0 = 350, 190
    for c in range(-4, 5):
        d = abs(c) + 3
        x = x0 + c * u
        s.rect(x - 27, y0 - 72, 54, 208, ORANGE if c == 0 else BLUE, None, opacity=.25 if c == 0 else .12, r=6)
        s.text(x, y0 - 48, 'x' + '⁰¹²³⁴⁵⁶⁷⁸⁹'[d], bold=True, size=18)
        for k in range(3):
            s.dot(x, y0 + k * 48, PEG, 15, abs(c) + 5 + k)
        s.arrow(x, y0 + 118, x, y0 + 148, GREY, 2, head=8)
    s.line(x0 - 4.6 * u, y0 - 28, x0 + 4.6 * u, y0 - 28, INK, 2)
    for side in (-1, 1):
        a, b = x0 + side * .6 * u, x0 + side * 4.5 * u
        s.line(a, y0 + 158, b, y0 + 158, BLUE, 2.5)
        s.line(a, y0 + 152, a, y0 + 164, BLUE, 2.5)
        s.arrow(b, y0 + 158, b + side * 22, y0 + 158, BLUE, 2.5)
        s.text((a + b) / 2, y0 + 184, t['side'])
    s.ring(x0, 40, 15, colour=GOLD, width=3, dash='')
    s.text(x0 + 26, 46, f"{t['goal']}: 1", at='start', bold=True)
    s.text(x0, 104, t['middle'], size=15)
    s.text(40, 46, f"{t['total']}: {t['sum']}", at='start', bold=True)
    return s


# the jumps of each picture, and its lowest and highest row: rows without a peg and without a jump are left out
CUTS = [(0, 3, -3, 1), (3, 6, -3, 2), (6, 9, -3, 3), (9, 12, -3, 3), (12, 15, -2, 3), (15, 19, -2, 4)]


def twenty(t, num):
    s, u, v = Sheet(700, 924), 37, 37
    steps = positions(ROW4)
    for n, (a, b, low, high) in enumerate(CUTS):
        x0, y0 = (174, 526)[n % 2], (132, 440, 790)[n // 2]
        assert all(low <= y <= high for p in steps[a:b + 1] for _, y in p)
        at = board(s, x0, y0, u, (-4, 4), (low, high), steps[a], (0, 4) if high == 4 else None, 8, v=v)
        s.text(at((-4, 0))[0] - 8, at((0, max(high, CUTS[n ^ 1][3])))[1] - 24, f"{t['jumps']} {', '.join(str(k + 1) for k in range(a, b))}", at='start', bold=True)
        for k in range(a, b):
            leap(s, *map(at, ROW4[1][k]), 8, label=k + 1, bend=.3)
    assert steps[-1] == {(0, 4)}
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, f in enumerate([whole, four, weights, kinds, lath, army, twenty, road]):
        f(t, num).save(f'{n + 1:02}', lang, t['titles'][n])


assert SAND and len(positions(ROW4)) == 20
both(draw, TEXT)
