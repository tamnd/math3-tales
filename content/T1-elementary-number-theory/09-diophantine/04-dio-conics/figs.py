"""The six pictures of T1 9.4."""
from math import sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import SLOPES, on_grid, second, turn

TEXT = {
    'en': dict(
        pair='({}, {})', zoom='the right edge, enlarged', nail='first nail', right='to the right', up='up', hits='{} corners of the grid', grid='grid of fifths', ring='x² + y² = {}',
        before='before', after='after the turn', head=['Equation', 'Signs', 'Primes', 'Smallest answer'], yes='yes', no='none', slope='slope',
        rows=[('X² + Y² = 3Z²', 1, ((3, 0),), ''), ('X² + Y² = 5Z²', 1, ((5, 1),), '1, 2, 1'), ('X² + 2Y² = 11Z²', 1, ((2, 1), (11, 1)), '3, 1, 1'),
              ('X² + 3Y² = 5Z²', 1, ((3, 0), (5, 0)), ''), ('X² + Y² = −Z²', 0, (), '')],
        road=[('Whole numbers', 'become fractions x, y'), ('Ask the primes', 'can there be a point?'), ('First nail', 'one rational point'),
              ('String', 'slope t, one more point'), ('All points', 'one for each slope'), ('With a cube', 'the string has no hold')],
        titles=['A circle with the nail at (1, 1), a cat with a ball of string, and an enlarged edge with three points whose heights are roots',
                'The circle with six strings from the nail (1, 1), with the slopes 0, 1/2, 1/3, 2, 3 and 5',
                'A square of side 5 before and after a turn, on a grid, with the coordinates of its corners',
                'Two circles on a grid of fifths; the smaller one meets twelve corners, the larger one none',
                'A table of five equations with the tests for the signs and for the primes, and their smallest answers',
                'The road: whole numbers, ask the primes, first nail, string, all points, with a cube']),
    'vi': dict(
        pair='({}; {})', zoom='mép bên phải, phóng to', nail='đinh đầu tiên', right='sang phải', up='lên cao', hits='{} mắt lưới', grid='lưới phần năm', ring='x² + y² = {}',
        before='trước', after='sau khi xoay', head=['Phương trình', 'Dấu', 'Số nguyên tố', 'Nghiệm nhỏ nhất'], yes='được', no='không có', slope='độ dốc',
        rows=[('X² + Y² = 3Z²', 1, ((3, 0),), ''), ('X² + Y² = 5Z²', 1, ((5, 1),), '1, 2, 1'), ('X² + 2Y² = 11Z²', 1, ((2, 1), (11, 1)), '3, 1, 1'),
              ('X² + 3Y² = 5Z²', 1, ((3, 0), (5, 0)), ''), ('X² + Y² = −Z²', 0, (), '')],
        road=[('Số nguyên', 'đổi thành phân số x, y'), ('Hỏi số nguyên tố', 'có thể có điểm không?'), ('Đinh đầu tiên', 'một điểm hữu tỉ'),
              ('Sợi dây', 'độ dốc t, thêm một điểm'), ('Mọi điểm', 'mỗi độ dốc một điểm'), ('Khi có lập phương', 'dây không bám được')],
        titles=['Đường tròn có cái đinh ở (1; 1), con mèo với cuộn dây, và mép phóng to với ba điểm có độ cao là căn số',
                'Đường tròn với sáu sợi dây từ cái đinh (1; 1), độ dốc 0, 1/2, 1/3, 2, 3 và 5',
                'Hình vuông cạnh 5 trước và sau khi xoay, trên lưới, kèm tọa độ các đỉnh',
                'Hai đường tròn trên lưới phần năm; đường nhỏ qua mười hai mắt lưới, đường lớn không qua mắt nào',
                'Bảng năm phương trình với phép thử dấu và phép thử số nguyên tố, cùng nghiệm nhỏ nhất',
                'Con đường: số nguyên, hỏi số nguyên tố, đinh đầu tiên, sợi dây, mọi điểm, khi có lập phương']),
}


def minus(v):
    return str(v).replace('-', '−')


def window(t, num):
    s = Sheet(700, 396)
    u, ox, oy = 104, 196, 196
    s.line(ox - 172, oy, ox + 176, oy, GREY, 1.5)
    s.line(ox, oy + 172, ox, oy - 172, GREY, 1.5)
    s.ring(ox, oy, u * sqrt(2), colour=INK, width=2.5, dash='')
    s.line(ox, oy - u, ox + u, oy - u, ORANGE, 2, '6 5')
    s.line(ox + u, oy, ox + u, oy - u, ORANGE, 2, '6 5')
    s.dot(ox + u, oy - u, INK, 7)
    s.text(ox + u + 12, oy - u - 8, t['pair'].format(1, 1), at='start', bold=True)
    s.text(ox + u / 2, oy - u - 8, '1', size=15)
    s.text(ox + u - 8, oy - u / 2 + 6, '1', size=15, at='end')
    s.path(f'M{ox + u} {oy - u}Q{ox + 10} {oy - 40} {ox - 22} {oy + 84}', stroke=BLUE, width=2)
    s.dot(ox - 24, oy + 94, BLUE, 11)
    s.add(kit.cat(ox - 74, oy + 106, .9))
    s.rect(ox + u - 8, oy - u - 8, 62, u + 16, stroke=GREY, width=1.5)
    # the enlarged edge
    k, x0, y0 = 300, 440, 330
    left = .95

    def at(x, y):
        return x0 + (x - left) * k, y0 - y * k
    s.line(ox + u + 54, oy - u - 8, 436, 14, GREY, 1, '4 4')
    s.line(ox + u + 54, oy + 8, 436, y0 + 8, GREY, 1, '4 4')
    s.line(x0, y0, x0 + 176, y0, GREY, 1.5)
    s.curve([at(x / 1000, sqrt(max(2 - x * x / 1e6, 0))) for x in [*range(975, 1414, 3), 1414.2135]], INK, 2.5)
    s.dot(*at(1, 1), INK, 7)
    s.text(at(1, 1)[0] + 12, at(1, 1)[1] - 4, t['nail'], at='start', size=15)
    for n in (11, 12, 13):
        y = sqrt(2 - n * n / 100)
        px, py = at(n / 10, y)
        s.line(px, y0, px, py + 8, ORANGE, 2, '6 5')
        s.add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="6.5" fill="#fff" stroke="{ORANGE}" stroke-width="2.5"/>')
        s.text(px + 13, py + 1, '√' + num((200 - n * n) / 100), at='start', size=15, bold=True)
        s.text(px, y0 + (36 if n == 12 else 20), f'{n}/10', size=14)
    s.text(at(1, 0)[0], y0 + 20, '1', size=14)
    s.line(at(1, 0)[0], y0, at(1, 0)[0], y0 - 6, GREY, 1.5)
    s.text(x0 + 88, 388, t['zoom'], size=15)
    return s


def strings(t, num):
    s = Sheet(700, 384)
    u, ox, oy = 108, 350, 184
    s.line(ox - 190, oy, ox + 190, oy, PALE, 1.5)
    s.line(ox, oy + 172, ox, oy - 172, PALE, 1.5)
    s.ring(ox, oy, u * sqrt(2), colour=INK, width=2.5, dash='')
    for v in SLOPES:
        x, y = second(v)
        X, Y = ox + float(x) * u, oy - float(y) * u
        s.line(ox + u, oy - u, X, Y, BLUE, 2)
        s.dot(X, Y, ORANGE, 7)
        place = t['pair'].format(minus(x), minus(y))
        if v < 1:
            s.text(X - 14, Y + 5, f'{t["slope"]} {v}:  {place}', at='end', size=15, bold=True)
        else:
            dx, dy, how = {2: (-12, 22, 'end'), 3: (0, 42, 'middle'), 5: (12, 18, 'start')}[int(v)]
            s.text(X + dx, Y + dy, f'{t["slope"]} {v}:  {place}', at=how, size=15, bold=True)
    s.dot(ox + u, oy - u, INK, 8)
    s.text(ox + u + 14, oy - u + 2, t['pair'].format(1, 1), at='start', bold=True)
    return s


def turned(t, num):
    s = Sheet(700, 354)
    p = s.plane(330, 318, 36, (-7, 8), (0, 8), numbers=False)
    old = [(0, 0), (5, 0), (5, 5), (0, 5)]
    new = [turn(*c) for c in old]
    s.poly([p(*c) for c in old], SAND, INK, 2, opacity=.9)
    s.poly([p(*c) for c in new], BLUE, INK, 2.5, opacity=.3)
    for c, (dx, dy, how) in zip(old[1:], ((8, 20, 'start'), (12, 0, 'start'), (-9, -8, 'end')), strict=True):
        s.dot(*p(*c), INK, 5)
        s.text(p(*c)[0] + dx, p(*c)[1] + dy, t['pair'].format(*c), at=how)
    for c, (dx, dy, how) in zip(new[1:], ((14, 6, 'start'), (-14, -6, 'end'), (-14, 4, 'end')), strict=True):
        s.dot(*p(*c), ORANGE, 6)
        s.text(p(*c)[0] + dx, p(*c)[1] + dy, t['pair'].format(*map(minus, c)), at=how, bold=True)
    s.dot(*p(0, 0), INK, 5)
    s.text(p(0, 0)[0] - 8, p(0, 0)[1] + 21, '0')
    s.text(p(4, 1)[0], p(4, 1)[1], t['before'], size=15)
    s.text(p(-1.9, 3)[0], p(-1.9, 3)[1] + 5, t['after'], size=15, bold=True)
    return s


def grids(t, num):
    s = Sheet(700, 372)
    u = 82
    for ox, n in ((180, 2), (520, 3)):
        oy = 168
        for i in range(-9, 10):
            axis = GREY if i == 0 else PALE
            s.line(ox + i * u / 5, oy - 1.8 * u, ox + i * u / 5, oy + 1.8 * u, axis, 1)
            s.line(ox - 1.8 * u, oy + i * u / 5, ox + 1.8 * u, oy + i * u / 5, axis, 1)
        s.ring(ox, oy, u * sqrt(n), colour=INK, width=2.5, dash='')
        hits = on_grid(n, 5)
        for i, j in hits:
            s.dot(ox + i * u / 5, oy - j * u / 5, ORANGE, 7)
        s.text(ox, 342, t['ring'].format(n), bold=True)
        s.text(ox, 364, t['hits'].format(len(hits)), size=15)
    return s


def tests(t, num):
    s = Sheet(700, 268)
    xs, ws, h = (12, 196, 306, 500), (180, 106, 190, 188), 38
    for x, w, head in zip(xs, ws, t['head'], strict=True):
        s.text(x + w / 2, 24, head, bold=True)

    def mark(x, y, w, good, words):
        s.cell(x, y, w, h, '', BLUE if good else ORANGE, .2 if good else .35)
        cx = x + w / 2 - 14 * bool(words)
        if good:
            s.path(f'M{cx - 7} {y + 20}l5 6l10 -13', stroke=INK, width=2.5)
        else:
            s.path(f'M{cx - 6} {y + 13}l12 12m0 -12l-12 12', stroke=INK, width=2.5)
        if words:
            s.text(cx + 16, y + 25, words, at='start', bold=True)
    for i, (words, signs, primes, answer) in enumerate(t['rows']):
        y = 38 + i * (h + 6)
        s.cell(xs[0], y, ws[0], h, words, SAND, 1)
        mark(xs[1], y, ws[1], signs, '')
        for j, (p, good) in enumerate(primes):
            w = (ws[2] - 6 * (len(primes) - 1)) / len(primes)
            mark(xs[2] + j * (w + 6), y, w, good, p)
        if not primes:
            s.cell(xs[2], y, ws[2], h, '', SAND, .5)
        s.cell(xs[3], y, ws[3], h, answer or t['no'], BLUE if answer else SAND, .2 if answer else 1, bold=bool(answer))
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (make, title) in enumerate(zip((window, strings, turned, grids, tests, road), t['titles'], strict=True), 1):
        make(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
