"""The pictures of tale 3.5: a reading on the stair, ten small readings, the fold, the 210 orders, squared paper, the road."""
from itertools import pairwise

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import FIVE, GROUPS, READING, fold, leads

TEXT = {
    'en': dict(
        titles=['A reading of ten votes as a way down the stair', 'All ten readings of three yes and two no', 'The way of the reading and its folded partner',
                'The 210 orders in three parts', 'Five lattice paths that do not cross the line of the ties', 'The road: a bet, a line and a fold'],
        tie='tie', behind='yes is behind', ahead='yes is ahead', first='first tie', before='as it was read', after='after the fold', ends='same end', small=dict(R='R', L='L'),
        groups=dict(no='no comes first: 4', tie='yes comes first, then a tie: 4', good='always ahead: 2'),
        parts=[('84', 'no comes first'), ('84', 'yes first, then a tie'), ('42', 'always ahead')], fold='the fold',
        yes='yes: to the right', no='no: up',
        road=[('A bet', 'always ahead, 6 to 4'), ('A way', 'yes right, no left'), ('A line', 'the ties'), ('A fold', '84 bad ones become 84'),
              ('The rest', '210 − 84 − 84 = 42')]),
    'vi': dict(
        titles=['Mười lá phiếu đọc lên thành một đường xuống bậc thang', 'Cả mười thứ tự đọc ba phiếu thuận và hai phiếu chống', 'Đường của lần đọc và đường ghép với nó sau khi gấp',
                'Hai trăm mười thứ tự chia làm ba phần', 'Năm đường đi trên lưới không vượt qua đường hòa', 'Con đường: một lần đánh cược, một đường thẳng và một nếp gấp'],
        tie='hòa', behind='bên thuận bị dẫn', ahead='bên thuận dẫn trước', first='lần hòa đầu', before='như đã đọc', after='sau khi gấp', ends='cùng điểm cuối', small=dict(R='P', L='T'),
        groups=dict(no='phiếu chống ra đầu tiên: 4', tie='phiếu thuận ra đầu, rồi có hòa: 4', good='luôn dẫn trước: 2'),
        parts=[('84', 'chống ra đầu tiên'), ('84', 'thuận ra đầu, rồi hòa'), ('42', 'luôn dẫn trước')], fold='nếp gấp',
        yes='thuận: sang phải', no='chống: đi lên',
        road=[('Đánh cược', 'luôn dẫn trước, 6 : 4'), ('Một đường', 'thuận phải, chống trái'), ('Đường hòa', 'giữa bậc thang'), ('Nếp gấp', '84 đường khó thành 84'),
              ('Còn lại', '210 − 84 − 84 = 42')]),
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


def ten(t, num):
    s = Sheet(700, 372)
    dx, dy = 13, 16
    spot = dict(no=(20, 30), tie=(20, 206), good=(428, 30))
    colour = dict(no=GREY, tie=ORANGE, good=BLUE)
    for key, (gx, gy) in spot.items():
        s.text(gx, gy, t['groups'][key], INK, at='start', size=15, bold=True)
        for i, w in enumerate(GROUPS[key]):
            x0, y0 = gx + 46 + 98 * i, gy + 20
            stones(s, 5, x0, y0, dx, dy, 2.6, 3)
            s.line(x0, y0 - 6, x0, y0 + 88, ORANGE, 1.4, '4 4')
            p = spots(w, x0, y0, dx, dy)
            s.curve(p, colour[key], 2.8)
            s.dot(*p[-1], INK, 4)
            for n, lead in enumerate(leads(w)):
                if n and lead == 0:
                    s.dot(*p[n], ORANGE, 4.5)
            s.text(x0, y0 + 108, ' '.join(t['small'][h] for h in w), size=14)
    return s


def folding(t, num):
    s = Sheet(700, 380)
    dx, dy = 19, 29
    for x0, w, name in ((185, READING, t['before']), (515, fold(READING), t['after'])):
        y0 = 52
        s.text(x0, 24, name, bold=True)
        s.line(x0, 34, x0, 356, ORANGE, 2, '7 6')
        stones(s, 10, x0, y0, dx, dy, 4, 6)
        p = spots(w, x0, y0, dx, dy)
        if w != READING:
            s.path('M' + 'L'.join(f'{a} {b}' for a, b in spots(READING, x0, y0, dx, dy)[:7]), stroke=GREY, width=2, extra='stroke-dasharray="4 4"')
        s.curve(p[6:], BLUE, 3.5)
        s.curve(p[:7], ORANGE, 3.5)
        s.dot(*p[6], ORANGE, 7)
        s.dot(*p[-1], INK, 6)
        s.rect(x0 - 104, p[6][1] + 8, 92, 29, '#fff', r=0)
        s.text(x0 - 14, p[6][1] + 24, t['first'], ORANGE, at='end', size=15)
    s.arrow(318, 120, 382, 120, INK, 2.5)
    s.text(350, 106, t['fold'], size=15)
    s.text(350, 366, t['ends'], size=15)
    s.arrow(296, 360, 232, 347, GREY, 1.5)
    s.arrow(404, 360, 545, 349, GREY, 1.5)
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


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, picture in enumerate((reading, ten, folding, parts, paper, road), 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
