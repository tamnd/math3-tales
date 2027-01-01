"""The pictures of tale 12.7, drawn from the numbers in sums.py."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import APART, FROM_GARDEN, FROM_TEA, PLACES, RING, RUN, WEIGHTS, at, night

PAPER = '#e8d9b8'
TEXT = {
    'en': dict(
        places=['garden', 'tea house', 'kite loft', 'orchard', 'ferry'], alice='Alice: with the print', oliver='Oliver: without it', nights='nights since the print', table='nights on the table',
        garden='print in the garden', tea='print at the tea house', meet='they meet', apart='not met yet', dist='distance (from night 3 on too small to see)', a='from the garden', o='from the orchard',
        now='this morning', then='next morning',
        road=[('The print fades', '3/5, 1/10, 1/60, ...'), ('Distance', 'the best of all bets'), ('A reason is missing', 'the tin tiger remembers'), ('Two paper tigers', 'together once they meet'), ('Every night', 'at least 1/9 to meet'), ('Five weights', 'the start is forgotten')],
        titles=['Bars for the five places: Alice has 1/2 and four times 1/8, Oliver has 2/5 and four times 3/20', 'Two falling lines of points: the distance after a print in the garden falls faster than after a print at the tea house',
                'Two ways through the five places over four nights, which meet at the tea house', 'Two striped paper tigers, their front paws tied together with a thread',
                'For each night a high bar for the chance not to have met and a low bar for the distance', 'Two rings of four doors: in the morning the tigers are on doors of different colours, and on the next morning they have changed the colours',
                'Six steps from a fading print to five weights']),
    'vi': dict(
        places=['khu vườn', 'quán trà', 'gác diều', 'vườn quả', 'bến phà'], alice='Alice: biết dấu chân', oliver='Oliver: không biết', nights='số đêm từ khi có dấu chân', table='số đêm trên bàn',
        garden='dấu chân ở khu vườn', tea='dấu chân ở quán trà', meet='gặp nhau', apart='chưa gặp nhau', dist='khoảng cách (từ đêm 3 nhỏ quá, không thấy được)', a='từ khu vườn', o='từ vườn quả',
        now='sáng nay', then='sáng mai',
        road=[('Dấu chân mờ dần', '3/5, 1/10, 1/60, ...'), ('Khoảng cách', 'cách cược lợi nhất'), ('Còn thiếu lý do', 'con cọp thiếc không quên'), ('Hai con cọp giấy', 'gặp nhau rồi đi chung'), ('Đêm nào cũng vậy', 'gặp nhau: ít nhất 1/9'), ('Năm trọng số', 'mất dấu nơi xuất phát')],
        titles=['Các thanh cho năm nơi: Alice có 1/2 và bốn lần 1/8, Oliver có 2/5 và bốn lần 3/20', 'Hai dãy điểm đi xuống: khoảng cách sau dấu chân ở khu vườn giảm nhanh hơn sau dấu chân ở quán trà',
                'Hai đường đi qua năm nơi trong bốn đêm, gặp nhau ở quán trà', 'Hai con cọp giấy có vằn, hai chân trước buộc vào nhau bằng sợi chỉ',
                'Mỗi đêm một thanh cao cho xác suất chưa gặp nhau và một thanh thấp cho khoảng cách', 'Hai vòng bốn cánh cửa: sáng nay hai con cọp ở hai cửa khác màu, sáng mai chúng đã đổi màu cho nhau',
                'Sáu bước từ một dấu chân mờ dần đến năm trọng số']),
}


def paper(s, x, y, k=1.0, look=1, colour=ORANGE):
    """A tiger cut out of a paper bag, on its hind legs, one front paw held out."""
    s.add(f'<g transform="translate({x} {y}) scale({k * look} {k})">')
    s.path('M-20 -8C-44 -10 -46 -40 -34 -52L-28 -50C-36 -36 -34 -20 -18 -20z', fill=PAPER, stroke=INK, width=1.4)
    s.path('M-22 0L-24 -40Q-22 -72 2 -76L20 -70L46 -62L46 -53L20 -54L20 -30L22 0L8 0L4 -20L-6 -20L-8 0z', fill=PAPER, stroke=INK, width=1.4)
    s.poly([(-20, -112), (-18, -128), (-4, -118), (10, -118), (24, -128), (26, -112), (24, -88), (12, -76), (-8, -76), (-20, -88)], PAPER, INK, 1.4)
    for a in (-30, -42, -54):
        s.line(-22, a, -6, a + 4, colour, 4)
    for a in (-6, 3, 12):
        s.line(a, -116, a, -106, colour, 3.4)
    for a in (28, 36):
        s.line(a, -66, a, -55, colour, 3)
    s.dot(-6, -98, INK, 2.6)
    s.dot(13, -98, INK, 2.6)
    s.poly([(0, -91), (8, -91), (4, -86)], INK)
    s.curve([(-4, -83), (0, -81), (4, -85), (8, -81), (12, -83)], INK, 1.6)
    s.add('</g>')


def bets(t, num):
    s = Sheet(700, 290)
    rows = [night(at('garden')), WEIGHTS]
    base = 236
    for k, p in enumerate(PLACES):
        x = 60 + 124 * k
        for i, row in enumerate(rows):
            h = 360 * float(row[p])
            s.rect(x + 46 * i, base - h, 42, h, ORANGE if i == 0 else BLUE, r=2)
            s.text(x + 46 * i + 21, base - h - 8, str(row[p]), size=15, bold=True)
        s.text(x + 44, base + 22, t['places'][k])
    s.line(46, base, 660, base, GREY, 1.5)
    s.rect(300, 26, 14, 14, ORANGE)
    s.text(322, 38, t['alice'], at='start')
    s.rect(300, 52, 14, 14, BLUE)
    s.text(322, 64, t['oliver'], at='start')
    s.text(350, 284, f"1/2 - 2/5 = {rows[0]['garden'] - WEIGHTS['garden']}".replace(' - ', ' \u2212 '), size=15)
    return s


def forget(t, num):
    s = Sheet(700, 318)
    left, base, step = 86, 262, 68

    def y(v):
        return base - 260 * float(v)
    for v in (0, .2, .4, .6, .8):
        s.line(left - 10, y(v), 660, y(v), PALE if v else GREY, 1.5)
        s.text(left - 18, y(v) + 5, num(v, 1) if v else 0, at='end', size=14)
    for row, c in ((FROM_TEA, BLUE), (FROM_GARDEN, ORANGE)):
        pts = [(left + step * n, y(v)) for n, v in enumerate(row[:9])]
        s.curve(pts, c, 2.5)
        for p in pts:
            s.dot(*p, c, 6)
    for n in range(9):
        s.text(left + step * n, base + 22, n, size=15)
    s.text(370, base + 46, t['nights'], size=15)
    for k, (c, word) in enumerate(((BLUE, t['tea']), (ORANGE, t['garden']))):
        s.rect(390, 62 + 22 * k, 14, 14, c)
        s.text(412, 74 + 22 * k, word, at='start')
    return s


def ways(t, num):
    s = Sheet(700, 330)
    x0, w, y0, h = 150, 108, 52, 48
    for i, p in enumerate(t['places']):
        s.rect(x0 - 34, y0 + h * i - 20, 5 * w - 26, 40, '#fbe3cd' if i == 0 else SAND, r=6)
        s.text(x0 - 46, y0 + h * i + 5, p, at='end', bold=i == 0)
    for path, c, o in ((RUN[0], ORANGE, -3), (RUN[1], BLUE, 3)):
        pts = [(x0 + w * n, y0 + h * PLACES.index(p) + o) for n, p in enumerate(path)]
        s.curve(pts, c, 3.5)
        for p in pts[:-1]:
            s.dot(*p, c, 8)
    x, y = x0 + 4 * w, y0 + h * PLACES.index(RUN[0][-1])
    s.dot(x - 6, y, ORANGE, 8)
    s.dot(x + 6, y, BLUE, 8)
    s.ring(x, y, 19, colour=INK, width=2, dash='')
    s.text(x, y0 - 28, t['meet'], bold=True, size=15)
    for n in range(5):
        s.text(x0 + w * n, 292, n, size=15)
    s.text(x0 + 2 * w, 318, t['table'], size=15)
    return s


def paws(t, num):
    s = Sheet(700, 240)
    s.path('M40 214q310 -26 620 0', stroke=GREY, width=1.5)
    paper(s, 244, 210, 1.35, 1, ORANGE)
    paper(s, 456, 210, 1.35, -1, BLUE)
    s.path('M300 132C318 170 382 170 400 132', stroke='#b4483a', width=2.5)
    for x in (300, 400):
        s.rect(x - 4, 122, 8, 18, '#b4483a', r=3)
    s.path('M350 160q-18 -20 -20 -4q0 10 20 4q18 -20 20 -4q0 10 -20 4l-12 20M350 160l12 20', stroke='#b4483a', width=2.5)
    s.text(110, 120, t['a'], ORANGE, bold=True)
    s.text(590, 120, t['o'], BLUE, bold=True)
    return s


def chances(t, num):
    s = Sheet(700, 300)
    base = 240
    for v in (.2, .4, .6):
        s.line(70, base - 300 * v, 670, base - 300 * v, PALE, 1.5)
        s.text(60, base - 300 * v + 5, num(v, 1), at='end', size=14)
    s.text(60, base + 5, 0, at='end', size=14)
    for n in range(9):
        x = 82 + 65 * n
        a, d = 300 * float(APART[n]), 300 * float(FROM_GARDEN[n])
        s.rect(x, base - a, 24, a, '#c9c3b4', r=2)
        s.rect(x + 26, base - d, 24, max(d, .1), ORANGE, r=2)
        s.text(x + 25, base + 21, n, size=15)
    s.line(70, base, 670, base, GREY, 1.5)
    s.text(370, base + 46, t['table'], size=15)
    s.rect(300, 10, 14, 14, '#c9c3b4')
    s.text(322, 22, t['apart'], at='start')
    s.rect(300, 34, 14, 14, ORANGE)
    s.text(322, 46, t['dist'], at='start')
    return s


def tin(s, x, y, colour, k=.8):
    s.add(f'<g transform="translate({x} {y}) scale({k})">')
    s.path('M-24 -16q-14 -4 -12 -18', stroke=colour, width=5)
    s.rect(-26, -26, 48, 18, colour, INK, 1.2, r=8)
    s.dot(26, -28, colour, 11)
    s.poly([(18, -36), (20, -45), (26, -38)], colour)
    s.poly([(27, -38), (33, -44), (34, -35)], colour)
    for a in (-16, -7, 2, 11):
        s.line(a, -25, a - 3, -14, INK, 2.4)
    s.dot(29, -30, INK, 1.7)
    s.dot(36, -26, INK, 1.8)
    for a in (-16, 13):
        s.dot(a, -4, INK, 5)
        s.dot(a, -4, '#fff', 2)
    s.add('</g>')


def never(t, num):
    s = Sheet(700, 330)
    for _side, (cx, words, seats) in enumerate(((180, t['now'], (0, 1)), (520, t['then'], (1, 2)))):
        cy, r = 180, 92
        s.text(cx, 24, words, bold=True)
        s.ring(cx, cy, r, colour=GREY, width=2, dash='6 5')
        for i in range(4):
            a = i * pi / 2
            x, y = cx + r * 1.12 * sin(a), cy - r * cos(a)
            s.rect(x - 38, y - 26, 76, 52, '#cfe0f2' if i % 2 == 0 else '#fbe0c8', INK, 1.5, r=8)
            s.text(x + (0, 16, 0, -16)[i], y + (44 if i != 0 else -34), t['places'][1 + i], size=14)
            if i in seats:
                tin(s, x - 3, y + 21, GREY if i == seats[0] else '#c79a2b', .85)
    s.arrow(300, 19, 400, 19, INK, 3)
    assert len(RING) == 4 and cos(0) == 1
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'], w=208)
    return s


PICTURES = (bets, forget, ways, paws, chances, never, road)


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


if __name__ == '__main__':
    both(draw, TEXT)
