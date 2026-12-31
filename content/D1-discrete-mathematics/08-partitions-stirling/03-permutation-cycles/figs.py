"""Pictures of D1 8.3. All numbers come from sums.py."""
from math import cos, hypot, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import DANCE, FOURS, TABLE, rings, shuffle

TEXT = {
    'en': dict(
        names=['baker', 'tailor', 'gardener', 'postwoman', 'clockmaker', 'piano teacher', 'Alice', 'Oliver'], left='left hands', shoulder='shoulders', tail='a tail',
        come='The new dancer comes in after', people='dancers', rings='rings', start='at the start', after=['after 1 shuffle', 'after 2 shuffles', 'after 3 shuffles'],
        steps=[('The dance', 'one left hand each'), ('Rings', '(1 4 3)(2 7)(5 8)(6)'), ('24, not 15', 'who holds whom'), ('The late dancer', '3 · 3 + 2 = 11'), ('Ribbons', 'products, powers'), ('The drum', 'home after 6 beats')],
        titles=['Eight dancers in four rings', 'Rings with left hands, and a tail with shoulders', 'The six rings of four dancers', 'The new dancer comes in after somebody', 'The triangle of Stirling numbers of the first kind', 'Eight cards and three perfect shuffles', 'The road of the tale']),
    'vi': dict(
        names=['bác thợ bánh', 'bác thợ may', 'bác làm vườn', 'cô đưa thư', 'bác thợ đồng hồ', 'cô giáo dạy đàn', 'Alice', 'Oliver'], left='nắm tay trái', shoulder='đặt tay lên vai', tail='cái đuôi',
        come='Người mới vào ngay sau', people='số người', rings='số vòng', start='lúc đầu', after=['tráo 1 lần', 'tráo 2 lần', 'tráo 3 lần'],
        steps=[('Điệu múa', 'mỗi người một tay trái'), ('Các vòng', '(1 4 3)(2 7)(5 8)(6)'), ('24, không phải 15', 'ai nắm tay ai'), ('Người đến muộn', '3 · 3 + 2 = 11'), ('Dải lụa', 'tích và lũy thừa'), ('Tiếng trống', 'về chỗ sau 6 tiếng')],
        titles=['Tám người múa trong bốn vòng', 'Nắm tay trái thì có vòng, đặt tay lên vai thì có đuôi', 'Sáu vòng của bốn người múa', 'Người mới vào ngay sau một người', 'Bảng tam giác các số Stirling loại một', 'Tám lá bài và ba lần tráo thật đều', 'Con đường của câu chuyện']),
}


def hand(s, a, b, colour, r=14, bend=0.0, width=2.5):
    """An arrow from the ball at a to the ball at b, bent to its left side."""
    (x1, y1), (x2, y2) = a, b
    d = hypot(x2 - x1, y2 - y1)
    nx, ny = (y2 - y1) / d, -(x2 - x1) / d
    mx, my = (x1 + x2) / 2 + nx * bend * d, (y1 + y2) / 2 + ny * bend * d
    def go(p, q, by):
        t = hypot(q[0] - p[0], q[1] - p[1])
        return p[0] + (q[0] - p[0]) * by / t, p[1] + (q[1] - p[1]) * by / t
    start, tip = go(a, (mx, my), r + 1), go(b, (mx, my), r + 3)
    back = go(tip, (mx, my), 9)
    s.path(f'M{start[0]:.1f} {start[1]:.1f} Q{mx:.1f} {my:.1f} {back[0]:.1f} {back[1]:.1f}', 'none', colour, width)
    s.arrow(*back, *tip, colour, width)


def ring(s, x, y, who, size=44, r=14, new=(), turn=-pi / 2):
    """A ring of dancers round (x, y). Returns the places."""
    n = len(who)
    if n == 1:
        s.path(f'M{x - 7} {y - r - 1} C{x - 26} {y - r - 32} {x + 26} {y - r - 32} {x + 9} {y - r - 7}', 'none', BLUE, 2.5)
        s.arrow(x + 11, y - r - 11, x + 7, y - r - 2, BLUE, 2.5)
        s.dot(x, y, BLUE, r, str(who[0]))
        return {who[0]: (x, y)}
    at = {p: (x + size * cos(turn + 2 * pi * i / n), y + size * sin(turn + 2 * pi * i / n)) for i, p in enumerate(who)}
    for i, p in enumerate(who):
        hand(s, at[p], at[who[(i + 1) % n]], ORANGE if p in new else BLUE, r, .28 if n == 2 else .14)
    for p, (u, v) in at.items():
        s.dot(u, v, ORANGE if p in new else BLUE, r, str(p))
    return at


def dance(t, num):
    s = Sheet(700, 250)
    places = [(120, 130, 56, -pi / 2), (330, 125, 46, -pi / 2), (490, 125, 46, -pi / 2), (620, 125, 0, 0)]
    side = {1: (0, -24), 4: (0, 34), 3: (0, 34)}
    for (x, y, size, turn), who in zip(places, rings(DANCE), strict=True):
        for p, (u, v) in ring(s, x, y, who, size, 16, (), turn).items():
            dx, dy = side.get(p, (0, 34 if v >= y else -24))
            s.text(u + dx, v + dy, t['names'][p - 1], INK, size=15)
    return s


def tail(t, num):
    s = Sheet(700, 220)
    s.line(300, 14, 300, 206, PALE, 2)
    s.text(150, 28, t['left'], BLUE, bold=True)
    ring(s, 150, 130, [1, 2, 3, 4], 54)
    s.text(500, 28, t['shoulder'], ORANGE, bold=True)
    at = ring(s, 580, 130, [2, 3, 4], 54, turn=pi)
    hand(s, (440, 130), at[2], ORANGE)
    hand(s, (356, 130), (440, 130), ORANGE)
    s.dot(356, 130, INK, 14, '5')
    s.dot(440, 130, INK, 14, '1')
    s.text(398, 176, t['tail'], ORANGE)
    return s


def six(t, num):
    s = Sheet(700, 190)
    for i, who in enumerate(FOURS):
        x = 62 + 115 * i
        ring(s, x, 78, who, 40, 12)
        s.text(x, 166, '(' + ' '.join(map(str, who)) + ')', INK)
    return s


def late(t, num):
    s = Sheet(700, 250)
    s.text(16, 26, t['come'] + ':', INK, 'start', bold=True)
    for i, (big, small) in enumerate((([1, 4, 2], [3]), ([1, 2, 4], [3]), ([1, 2], [3, 4]))):
        x = 20 + 232 * i
        s.rect(x, 46, 208, 190, 'none', PALE, 2, 8)
        s.text(x + 18, 76, str(i + 1), ORANGE, size=20, bold=True)
        ring(s, x + 74, 146, big, 42, 14, (4,))
        ring(s, x + 166, 150, small, 38, 14, (4,))
        s.text(x + 104, 224, ' '.join('(' + ' '.join(map(str, c)) + ')' for c in (big, small)), INK)
    return s


def triangle(t, num):
    s = Sheet(700, 290)
    x0, y0, w, h = 190, 44, 78, 42
    s.text(x0 - 20, 28, t['people'], INK, 'end', 15)
    s.text(x0 + 5 * w + 14, 28, t['rings'], INK, 'start', 15)
    for k in range(1, 6):
        s.text(x0 + (k - .5) * w, 28, str(k), GREY)
    for n, row in enumerate(TABLE[:5], 1):
        s.text(x0 - 34, y0 + (n - .5) * h + 6, str(n), GREY)
        for k, v in enumerate(row, 1):
            hot = {(4, 1): BLUE, (4, 2): BLUE, (5, 2): ORANGE}.get((n, k))
            s.cell(x0 + (k - 1) * w, y0 + (n - 1) * h, w - 5, h - 5, str(v), hot or '#fff', .22 if hot else 1, INK, bool(hot))
    s.text(x0 + 1.5 * w, y0 + 5 * h + 24, '4 · 11 + 6 = 50', ORANGE, size=19, bold=True)
    s.arrow(x0 + 1.42 * w, y0 + 4 * h - 9, x0 + 1.42 * w, y0 + 4 * h + 7, BLUE, 2.5)
    s.arrow(x0 + .72 * w, y0 + 4 * h - 9, x0 + 1.1 * w, y0 + 4 * h + 8, BLUE, 2.5)
    return s


def cards(t, num):
    s = Sheet(700, 300)
    row = list(range(1, 9))
    for r, name in enumerate([t['start'], *t['after']]):
        y = 14 + 72 * r
        s.text(20, y + 32, name, INK, 'start', 16)
        for i, c in enumerate(row):
            s.rect(200 + 60 * i, y, 40, 50, '#fff' if c != 2 else '#f4c9a0', ORANGE if c == 2 else INK, 2.5 if c == 2 else 1.3, 5)
            s.text(220 + 60 * i, y + 32, str(c), INK, size=19, bold=c == 2)
        if r < 3:
            a, b = row.index(2), shuffle(row).index(2)
            s.arrow(220 + 60 * a, y + 52, 220 + 60 * b, y + 70, ORANGE, 2)
        row = shuffle(row)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['steps'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((dance, tail, six, late, triangle, cards, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
