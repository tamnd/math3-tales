"""The pictures of the workshop of chapter 7."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import FIB, MATCHES, REACH, burn, moves

LIGHT = '#f2c14e'
HOLE = (5, 2)                       # column and row of the lamp post, counted from 0 at the top left
TEXT = {
    'en': dict(start='start', m3='after 3 moves', m7='after 7 moves', goal='goal', match='match', post='the lamp post', first='the first tile',
               middle='goes round the middle', three='three', five='five', down='three down', L='left', M='middle', R='right', odd='1, 3 or 5 coins', even='2 or 4 coins',
               t1='Three coins on three saucers at the start, after three moves and after seven moves', t2='Twenty lamps on steps, with matches at 0, 4 and 8. Lamps 1, 2 and 5 are dark',
               t3='A floor of 8 by 8 squares with a lamp post and four question marks round the middle', t4='Six squares that fill a rectangle of 8 by 13', t5='Two rings of three saucers. The arrows go round in opposite directions', t6='Oliver on a staircase with arcs of three and of five steps up, and an arc of three steps down'),
    'vi': dict(start='lúc đầu', m3='sau 3 lần chuyển', m7='sau 7 lần chuyển', goal='đích', match='diêm', post='cột đèn', first='viên gạch đầu tiên',
               middle='đặt quanh tâm của sàn', three='ba bậc', five='năm bậc', down='xuống ba bậc', L='trái', M='giữa', R='phải', odd='1, 3 hay 5 đồng', even='2 hay 4 đồng',
               t1='Ba đồng xu trên ba cái đĩa: lúc đầu, sau ba lần chuyển và sau bảy lần chuyển', t2='Hai mươi ngọn đèn trên các bậc, có diêm ở 0, 4 và 8. Các đèn 1, 2 và 5 tối',
               t3='Cái sàn 8 nhân 8 ô có cột đèn và bốn dấu hỏi quanh tâm', t4='Sáu hình vuông lấp kín hình chữ nhật 8 nhân 13', t5='Hai vòng ba cái đĩa. Mũi tên ở hai vòng chạy ngược chiều nhau', t6='Oliver đứng trên cầu thang, có cung đi lên ba bậc, cung đi lên năm bậc và cung đi xuống ba bậc'),
}


def lamp(s, x, y, on, k=1.0):
    """A lamp whose post stands at (x, y)."""
    s.line(x, y, x, y - 30 * k, INK, 3 * k)
    if on:
        s.dot(x, y - 43 * k, LIGHT, 21 * k)
        s.body[-1] = s.body[-1].replace('/>', ' fill-opacity="0.45"/>')
    s.rect(x - 8 * k, y - 54 * k, 16 * k, 23 * k, LIGHT if on else '#d5d5d5', INK, 1.6, r=2)
    s.poly([(x - 10 * k, y - 54 * k), (x + 10 * k, y - 54 * k), (x, y - 64 * k)], INK)
    if on:
        s.path(f'M{x} {y - 34 * k}q{-5 * k} {-6 * k} 0 {-14 * k}q{5 * k} {8 * k} 0 {14 * k}z', fill=ORANGE)


def stairs(s, x, y, n, w, h, base):
    """n steps to the right and upwards; the top of step i is y - i*h."""
    pts = [(x, base)]
    for i in range(n):
        pts += [(x + i * w, y - i * h), (x + (i + 1) * w, y - i * h)]
    s.poly(pts + [(x + n * w, base)], SAND, INK, 1.6)


def saucers(s, x, y, piles):
    """Three saucers in a row, the first at (x, y), and the coins on them, the largest at the bottom."""
    for i, pile in enumerate(piles):
        cx = x + 104 * i
        s.path(f'M{cx - 46} {y - 5}h92q-8 13 -28 13h-36q-20 0 -28 -13z', fill='#fff', stroke=INK, width=1.8)
        for j, c in enumerate(sorted(pile, reverse=True)):
            half = 12 + 8 * c
            s.rect(cx - half, y - 5 - 17 * (j + 1), 2 * half, 16, '#c98b45' if c % 2 else '#e8c68c', INK, 1.6, r=4)
            s.text(cx, y - 5 - 17 * j - 4, c, size=14, bold=True)


def after(n, k):
    piles = {'A': list(range(1, n + 1)), 'B': [], 'C': []}
    for coin, a, b in moves(n)[:k]:
        assert min(piles[a]) == coin and all(coin < c for c in piles[b])
        piles[a].remove(coin)
        piles[b].append(coin)
    return [piles[x] for x in 'ABC']


def spiral():
    """The squares go round: each new one lies along the long side of the rectangle before. (column, row, side)"""
    x, y, w, h, out = 0, 0, 1, 1, [(0, 0, 1)]
    for k, side in enumerate(FIB[1:]):
        if k % 2 == 0:                       # to the right, then to the left
            assert side == h
            out.append((x + w, y, side) if k % 4 == 0 else (x - side, y, side))
            x, w = (x, w + side) if k % 4 == 0 else (x - side, w + side)
        else:                                # above, then below
            assert side == w
            out.append((x, y - side, side) if k % 4 == 1 else (x, y + h, side))
            y, h = (y - side, h + side) if k % 4 == 1 else (y, h + side)
    assert (w, h) == (13, 8)
    return [(a - x, b - y, side) for a, b, side in out]


def draw(lang, t, num):
    s = Sheet(700, 268)
    for x, y, k, words in ((246, 98, 0, 'start'), (62, 226, 3, 'm3'), (434, 226, 7, 'm7')):
        saucers(s, x, y, after(3, k))
        s.text(x + 104, y + 32, t[words], bold=True)
    s.text(246 + 208, 84, t['goal'], size=15)
    s.save('01', lang, t['t1'])

    s = Sheet(700, 300)
    n, w, h, x0, y0 = 20, 34, 8.5, 10, 256
    lit = burn(MATCHES, REACH, n - 1)
    stairs(s, x0, y0, n, w, h, 292)
    for i in range(n):
        x, y = x0 + (i + .5) * w, y0 - i * h
        lamp(s, x, y, i in lit, .72)
        s.text(x, y + 18, i, size=14, bold=i in MATCHES)
        if i in MATCHES:
            s.arrow(x, y - 82, x, y - 54, ORANGE, 2.5, head=9)
            s.text(x, y - 88, t['match'], size=14)
        if i + REACH < n:
            c, d = x0 + (i + REACH + .5) * w, y0 - (i + REACH) * h
            s.path(f'M{x + 6:.1f} {y - 42:.1f}Q{(x + c) / 2:.1f} {d - 78:.1f} {c - 3:.1f} {d - 47:.1f}', stroke=ORANGE if i in lit else GREY, width=1.6)
    s.save('02', lang, t['t2'])

    s = Sheet(700, 292)
    u, x, y = 32, 120, 18
    s.rect(x, y, 8 * u, 8 * u, SAND, INK, 2)
    for k in range(1, 8):
        s.line(x + k * u, y, x + k * u, y + 8 * u, '#c9bd98', 1)
        s.line(x, y + k * u, x + 8 * u, y + k * u, '#c9bd98', 1)
    s.line(x + 4 * u, y - 8, x + 4 * u, y + 8 * u + 8, INK, 2.5, '8 6')
    s.line(x - 8, y + 4 * u, x + 8 * u + 8, y + 4 * u, INK, 2.5, '8 6')
    for i in (3, 4):
        for j in (3, 4):
            s.rect(x + i * u + 3, y + j * u + 3, u - 6, u - 6, '#fff', ORANGE, 2, r=4)
            s.text(x + (i + .5) * u, y + (j + .5) * u + 7, '?', bold=True, size=19)
    a, b = x + HOLE[0] * u, y + HOLE[1] * u
    s.rect(a + 1, b + 1, u - 2, u - 2, '#fff')
    s.dot(a + u / 2, b + u / 2, LIGHT, u * .36)
    s.dot(a + u / 2, b + u / 2, INK, u * .17)
    s.line(a + u - 4, b + u / 2, 416, 62, INK, 1.5)
    s.text(420, 66, t['post'], at='start', bold=True)
    s.poly([(430, 150), (430, 214), (494, 214), (494, 182), (462, 182), (462, 150)], ORANGE, INK, 1.4)
    s.text(510, 180, t['first'], at='start', bold=True)
    s.text(510, 204, t['middle'], at='start', size=15)
    s.save('03', lang, t['t3'])

    s = Sheet(700, 312)
    u, x, y = 34, 129, 20
    for (a, b, side), c in zip(spiral(), (GREY, '#d5d5d5', LIGHT, '#bfd3e6', ORANGE, BLUE), strict=True):
        s.rect(x + a * u, y + b * u, side * u, side * u, c, '#fff', 3, opacity=.75)
        s.text(x + (a + side / 2) * u, y + (b + side / 2) * u + 6 + side * .7, side, bold=True, size=15 + side)
    s.save('04', lang, t['t4'])

    s = Sheet(700, 268)
    for x0, coins, words, c in ((70, 3, 'odd', ORANGE), (410, 4, 'even', BLUE)):
        at = {'A': (x0 + 10, 186), 'B': (x0 + 110, 62), 'C': (x0 + 210, 186)}
        for a, b in sorted({(a, b) for k, a, b in moves(coins) if k == 1}):
            (p, q), (v, w) = at[a], at[b]
            s.arrow(p + .3 * (v - p), q + .3 * (w - q), p + .7 * (v - p), q + .7 * (w - q), c, 3.4)
        for (x, y), name in zip(at.values(), 'LMR', strict=True):
            s.path(f'M{x - 40} {y - 7}h80q-7 13 -25 13h-30q-18 0 -25 -13z', fill='#fff', stroke=INK, width=1.8)
            s.text(x, y - 20 if name == 'M' else y + 28, t[name], size=15)
        s.text(x0 + 110, 254, t[words], bold=True)
    s.save('05', lang, t['t5'])
    s = Sheet(700, 330)
    n, w, h, x0, y0 = 7, 74, 26, 90, 282
    stairs(s, x0, y0, n, w, h, 318)
    at = [(x0 + (i + .5) * w, y0 - i * h) for i in range(n)]
    for i, (x, y) in enumerate(at):
        s.text(x, y + 21, i, bold=True)
    for reach, c, up in ((3, BLUE, 74), (5, ORANGE, 150)):
        (a, b), (p, q) = at[0], at[reach]
        s.path(f'M{a:.0f} {b - 62}Q{(a + p) / 2 - 20:.0f} {q - up:.0f} {p:.0f} {q - 14:.0f}', stroke=c, width=3)
        s.poly([(p + 2, q - 3), (p - 9, q - 15), (p + 6, q - 17)], c)
    s.add(kit.person('oliver', x0 + 26, y0, .6, 1, 20))
    s.text(262, 194, t['three'], bold=True)
    s.text(296, 74, t['five'], bold=True)
    (a, b), (p, q) = at[5], at[2]
    s.path(f'M{a:.0f} {b + 30}Q{a - 10:.0f} {q + 62} {p + 16:.0f} {q + 40}', stroke=BLUE, width=3, extra='stroke-dasharray="7 5"')
    s.poly([(p + 4, q + 37), (p + 19, q + 34), (p + 16, q + 48)], BLUE)
    s.text(a - 4, q + 72, t['down'], bold=True)
    s.save('06', lang, t['t6'])


both(draw, TEXT)
