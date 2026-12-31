"""The pictures of tale 3.5: a reading on the stair, ten small readings, the fold, the 210 orders, squared paper, five orders of four to one."""
from itertools import pairwise

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import FIVE, FOUR_ONE, GROUPS, READING, fold, leads

TEXT = {
    'en': dict(
        titles=['A reading of ten votes as a way down the stair', 'All ten readings of three yes and two no', 'The way of the reading and its folded partner',
                'The 210 orders in three parts', 'Five lattice paths that do not cross the line of the ties', 'All five readings of four yes and one no'],
        tie='tie', behind='yes is behind', ahead='yes is ahead', first='first tie', before='as it was read', after='after the fold', ends='same end', cut='cut',
        groups=dict(no='no comes first: 4', tie='yes comes first, then a tie: 4', good='always ahead: 2'),
        parts=[('84', 'no comes first'), ('84', 'yes first, then a tie'), ('42', 'always ahead')], fold='the fold',
        yes='yes: to the right', no='no: up',
        pair='The fold joins each pair.', one=['no first: 1', 'then a tie: 1', 'always ahead: 3']),
    'vi': dict(
        titles=['Mười lá phiếu đọc lên thành một đường xuống bậc thang', 'Cả mười thứ tự đọc ba phiếu thuận và hai phiếu chống', 'Đường của lần đọc và đường ghép với nó sau khi gấp',
                'Hai trăm mười thứ tự chia làm ba phần', 'Năm đường đi trên lưới không vượt qua đường hòa', 'Cả năm thứ tự đọc bốn phiếu thuận và một phiếu chống'],
        tie='hòa', behind='bên thuận bị dẫn', ahead='bên thuận dẫn trước', first='lần hòa đầu', before='như đã đọc', after='sau khi gấp', ends='cùng điểm cuối', cut='vết cắt',
        groups=dict(no='phiếu chống ra đầu tiên: 4', tie='phiếu thuận ra đầu, rồi có hòa: 4', good='luôn dẫn trước: 2'),
        parts=[('84', 'chống ra đầu tiên'), ('84', 'thuận ra đầu, rồi hòa'), ('42', 'luôn dẫn trước')], fold='nếp gấp',
        yes='thuận: sang phải', no='chống: đi lên',
        pair='Nếp gấp nối từng cặp.', one=['chống ra đầu: 1', 'rồi có hòa: 1', 'luôn dẫn trước: 3']),
}


def spots(way, x0, y0, dx, dy):
    return [(x0 + lead * dx, y0 + n * dy) for n, lead in enumerate(leads(way))]


def stones(s, steps, x0, y0, dx, dy, r, far=10):
    for n in range(steps + 1):
        for k in range(n + 1):
            if abs(2 * k - n) <= far:
                s.dot(x0 + (2 * k - n) * dx, y0 + n * dy, '#d8d3c8', r)


def reading(t, num):
    s = Sheet(700, 372)
    x0, y0, dx, dy = 350, 26, 24, 32
    stones(s, 10, x0, y0, dx, dy, 6)
    s.line(x0, 8, x0, 362, ORANGE, 2, '7 6')
    p = spots(READING, x0, y0, dx, dy)
    for a, b in pairwise(p):
        s.arrow(*a, *b, BLUE, 3, head=8)
    for (x, y), lead in zip(p, leads(READING), strict=True):
        s.dot(x, y, ORANGE if lead == 0 and y > y0 else BLUE, 7)
    s.text(24, 60, t['behind'], at='start', bold=True, size=15)
    s.text(676, 60, t['ahead'], BLUE, at='end', bold=True, size=15)
    s.rect(x0 - 60, y0 + 6 * dy - 12, 48, 24, '#fff', r=0)
    s.text(x0 - 14, y0 + 6 * dy + 5, t['tie'], ORANGE, at='end', bold=True, size=15)
    return s


def small(s, w, x0, y0, colour, dx=13, dy=16):
    """One small way down with its line of ties, and an arrow for each slip under it."""
    stones(s, 5, x0, y0, dx, dy, 2.6, 3)
    s.line(x0, y0 - 6, x0, y0 + 88, ORANGE, 1.4, '4 4')
    p = spots(w, x0, y0, dx, dy)
    s.curve(p, colour, 2.8)
    s.dot(*p[-1], INK, 4)
    for n, lead in enumerate(leads(w)):
        if n and lead == 0:
            s.dot(*p[n], ORANGE, 4.5)
    for i, h in enumerate(w):
        x, d = x0 + 16 * (i - 2), 5 if h == 'R' else -5
        s.arrow(x - d, y0 + 97, x + d, y0 + 109, BLUE if h == 'R' else GREY, 1.8, head=6)


def ten(t, num):
    s = Sheet(700, 344)
    for key, gx, y, row, colour in (('no', 20, 24, 44, GREY), ('tie', 20, 332, 200, ORANGE), ('good', 440, 24, 44, BLUE)):
        s.text(gx, y, t['groups'][key], INK, at='start', size=15, bold=True)
        ways = [fold(w) for w in GROUPS['no']] if key == 'tie' else GROUPS[key]
        for i, w in enumerate(ways):
            small(s, w, gx + 46 + 98 * i, row, colour)
            if key == 'no':
                s.arrow(gx + 46 + 98 * i, 174, gx + 46 + 98 * i, 159, INK, 2, head=6)
                s.arrow(gx + 46 + 98 * i, 174, gx + 46 + 98 * i, 189, INK, 2, head=6)
    s.text(440, 179, t['pair'], at='start', size=15)
    return s


def folding(t, num):
    s = Sheet(700, 380)
    dx, dy = 19, 29
    for x0, w, name in ((185, READING, t['before']), (515, fold(READING), t['after'])):
        y0 = 52
        s.text(x0, 24, name, bold=True)
        s.rect(x0 if w == READING else x0 - 112, 34, 112, 18 + 6 * dy, ORANGE, r=0, opacity=.1)
        s.line(x0, 34, x0, 356, ORANGE, 2, '7 6')
        stones(s, 10, x0, y0, dx, dy, 4, 6)
        p = spots(w, x0, y0, dx, dy)
        if w != READING:
            s.path('M' + 'L'.join(f'{a} {b}' for a, b in spots(READING, x0, y0, dx, dy)[:7]), stroke=GREY, width=2, extra='stroke-dasharray="4 4"')
        s.curve(p[6:], BLUE, 3.5)
        s.curve(p[:7], ORANGE, 3.5)
        s.dot(*p[6], ORANGE, 7)
        s.dot(*p[-1], INK, 6)
        s.line(x0 + 7 if w == READING else x0 - 7, p[6][1], x0 + 112 if w == READING else x0 - 112, p[6][1], INK, 2, '3 3')
        s.rect(x0 - 104, p[6][1] + 8, 92, 29, '#fff', r=0)
        s.text(x0 - 14, p[6][1] + 24, t['first'], ORANGE, at='end', size=15)
        if w == READING:
            s.text(x0 + 122, p[6][1] + 5, t['cut'], at='start', size=15)
    s.arrow(322, 120, 382, 120, INK, 2.5)
    s.text(350, 106, t['fold'], size=15)
    s.text(350, 372, t['ends'], size=15)
    s.arrow(286, 366, 232, 350, GREY, 1.5)
    s.arrow(414, 366, 545, 350, GREY, 1.5)
    return s


def parts(t, num):
    s = Sheet(700, 158)
    x = 20
    for i, (n, words) in enumerate(t['parts']):
        w = int(n) * 660 / 210
        s.rect(x, 52, w, 56, (GREY, ORANGE, BLUE)[i], '#fff', 2, r=0, opacity=.45)
        s.text(x + w / 2, 88, n, bold=True, size=20)
        s.text(x + w / 2, 134, words, size=15)
        x += w
    s.path('M152 46C200 10 368 10 416 46', stroke=INK, width=2)
    s.arrow(408, 40, 418, 48, INK, 2, head=8)
    s.arrow(160, 40, 150, 48, INK, 2, head=8)
    s.text(284, 38, t['fold'], size=15)
    return s


def paper(t, num):
    s = Sheet(700, 184)
    u = 34
    for i, w in enumerate(FIVE):
        x0, y0 = 22 + 137 * i, 124
        for j in range(4):
            s.line(x0, y0 - j * u, x0 + 3 * u, y0 - j * u, '#c9c5bb', 1.2)
            s.line(x0 + j * u, y0, x0 + j * u, y0 - 3 * u, '#c9c5bb', 1.2)
        s.line(x0 - 5, y0 + 5, x0 + 3 * u + 5, y0 - 3 * u - 5, ORANGE, 1.8, '5 5')
        p = [(x0, y0)]
        for h in w:
            a, b = p[-1]
            p.append((a + u, b) if h == 'R' else (a, b - u))
        s.curve(p, BLUE, 4)
        s.dot(*p[-1], INK, 5)
        s.dot(*p[0], INK, 5)
    s.text(180, 168, t['yes'], size=15)
    s.text(520, 168, t['no'], size=15)
    s.arrow(84, 163, 112, 163, BLUE, 2.5)
    s.arrow(450, 174, 450, 148, BLUE, 2.5)
    return s


def one(t, num):
    s = Sheet(700, 168)
    for i, w in enumerate(FOUR_ONE):
        small(s, w, 78 + 130 * i + 24 * (i > 0) + 24 * (i > 1) - 20, 46, (GREY, ORANGE, BLUE, BLUE, BLUE)[i])
    for x, words in zip((66, 212, 496), t['one'], strict=True):
        s.text(x, 24, words, size=15, bold=True)
    return s


def draw(lang, t, num):
    for n, picture in enumerate((reading, ten, folding, parts, paper, one), 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
