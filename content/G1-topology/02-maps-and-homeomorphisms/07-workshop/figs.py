"""The four pictures of the workshop of G1 2: letters of dough, the start of each play, and a strip of paper that is glued in two ways."""
from math import cos, hypot, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import LETTERS, cuts, quick, stamps

DOUGH = '#e3c489'
TEXT = {
    'en': dict(one='{} piece', more='{} pieces', street='street', time='time', free='no', caught='yes', convicts='convicts him?', key1='dashed edge: not in the set', key2='solid edge: in the set', box='the box', home='own bed', night='tonight', letters='COK', none='none',
               plain='no turn', turned='half a turn', two='two sides, two edges', single='one side, one edge', glue='glue',
               titles=['The letters C, O, T, H, X and P of dough, each with one marked point and the number of pieces that are left without it. Below, an E, the same E with its middle stroke down, and a T.',
                       'Twice the street from 0 to 6 and the time from 0 to 4. The piece from 1.5 to 4.5 has the moments from 1.5 to 2.5 and does not convict. The piece from 3.5 to 4.5 has the moments from 2, with 2, to 2.5 and convicts.',
                       'Two houses with the rooms a, b, c. Each doll stays in her room. Of the eight compartments the first one is filled.',
                       'Two strips of paper with arrows at the ends, and below them a plain ring and a ring with half a turn.']),
    'vi': dict(one='{} mảnh', more='{} mảnh', street='phố', time='giờ', free='không', caught='có', convicts='kết tội được?', key1='mép đứt: không thuộc tập', key2='mép liền: thuộc tập', box='chiếc hộp', home='giường mình', night='đêm nay', letters='LMĐ', none='không dấu',
               plain='không xoắn', turned='xoắn nửa vòng', two='hai mặt, hai mép', single='một mặt, một mép', glue='dán',
               titles=['Các chữ C, O, T, H, X và P bằng bột, mỗi chữ có một điểm được đánh dấu và số mảnh còn lại khi bỏ điểm ấy. Bên dưới là chữ E, chữ E ấy với nét giữa chĩa xuống, và chữ T.',
                       'Hai lần con phố từ 0 đến 6 và thời gian từ 0 đến 4. Quãng từ 1,5 đến 4,5 có các thời điểm từ 1,5 đến 2,5 và không kết tội được. Quãng từ 3,5 đến 4,5 có các thời điểm từ 2, kể cả 2, đến 2,5 và kết tội được.',
                       'Hai ngôi nhà với các phòng a, b, c. Búp bê nào ở yên phòng nấy. Trong tám ngăn, ngăn thứ nhất đã có chủ.',
                       'Hai dải giấy có mũi tên ở hai đầu, bên dưới là một chiếc vòng thường và một chiếc vòng xoắn nửa vòng.']),
}
SHAPES = {   # strokes in a box 60 wide and 90 high, and the marked point
    'C': (['M56 14C44 -4 4 -4 4 45C4 94 44 94 56 76'], (4, 45)),
    'O': (['M30 0A28 45 0 1 1 29.9 0Z'], (58, 45)),
    'T': (['M0 0H60', 'M30 0V90'], (30, 0)),
    'H': (['M4 0V90', 'M56 0V90', 'M4 45H56'], (4, 45)),
    'X': (['M2 0L58 90', 'M58 0L2 90'], (30, 45)),
    'P': (['M6 90V0H30C66 0 66 50 30 50H6'], (6, 50)),
}


def dough(t, num):
    s = Sheet(700, 310)

    def lay(x, y, strokes):
        for width, colour in ((13, INK), (10, DOUGH)):
            for d in strokes:
                s.add(f'<path d="{d}" transform="translate({x} {y})" fill="none" stroke="{colour}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>')

    for i, (name, (strokes, (px, py))) in enumerate(SHAPES.items()):
        x, y = 34 + 114 * i, 26
        lay(x, y, strokes)
        s.add(f'<circle cx="{x + px}" cy="{y + py}" r="7.5" fill="#fff" stroke="{INK}" stroke-width="2"/>')
        n = max(cuts(name))
        s.text(x + 30, 160, t['one' if n == 1 else 'more'].format(n), size=15)
    assert LETTERS['E'] == LETTERS['T']
    s.line(20, 182, 680, 182, GREY, 1)
    for x, strokes in ((90, ['M56 0H4V90H56', 'M4 45H50']), (270, ['M0 56V4H90V56', 'M45 4V50']), (480, ['M0 4H170', 'M85 4V50'])):
        lay(x, 202, strokes)
    s.arrow(176, 247, 236, 247, GREY, 2.5)
    s.arrow(388, 247, 448, 247, GREY, 2.5)
    return s


def street(t, num):
    s = Sheet(700, 440)
    x = lambda v: 78 + 78 * float(v)
    for top, a, b in ((50, 1.5, 4.5), (242, 3.5, 4.5)):
        lo, inside, hi = quick(a, b)
        for y, last, name, u, first, v, colour in ((top, 6, 'street', a, False, b, BLUE), (top + 86, 4, 'time', lo, inside, hi, ORANGE)):
            s.line(x(0), y, x(last), y, INK, 2)
            for n in range(last + 1):
                s.line(x(n), y - 5, x(n), y + 5, INK, 2)
                s.text(x(n), y + 34, n, size=15)
            s.text(16, y + 5, t[name], at='start', size=15)
            s.rect(x(u), y - 8, x(v) - x(u), 16, colour, opacity=.4)
            s.line(x(u), y - 17, x(u), y + 17, INK, 3, *(() if first else ('4 5',)))
            s.line(x(v), y - 17, x(v), y + 17, INK, 3, '4 5')
        s.text(x((a + b) / 2), top - 22, 'V', size=17, bold=True)
        s.text(620, top + 38, t['convicts'], size=14)
        s.text(620, top + 60, t['caught' if inside and a >= 2 else 'free'], size=16, bold=True)
    s.line(20, 196, 680, 196, GREY, 1)
    for at, key, dash in ((78, 'key1', ('4 5',)), (330, 'key2', ())):
        s.line(at, 402, at, 422, INK, 3, *dash)
        s.text(at + 12, 417, t[key], at='start', size=14)
    return s


def house(s, x, y, w, h):
    s.poly([(x - 10, y - 3 * h), (x + w / 2, y - 3 * h - 26), (x + w + 10, y - 3 * h)], fill=SAND, stroke=INK)
    for i, r in enumerate('abc'):
        s.rect(x, y - (i + 1) * h, w, h, '#fff', INK)
        s.text(x + w / 2, y - (i + .5) * h + 6, r, size=17, bold=True)


def game(t, num):
    s = Sheet(700, 262)
    for x, name in ((30, 'home'), (220, 'night')):
        house(s, x, 214, 70, 52)
        s.text(x + 35, 242, t[name], size=14)
    for i in range(3):
        y = 214 - (i + .5) * 52
        s.arrow(108, y, 212, y, INK, 2.5)
    L = t['letters']
    s.text(510, 28, t['box'], size=15, bold=True)
    for k, words in enumerate((L, L[:2], L[0] + L[2], L[0], L[1:], L[1], L[2], t['none'])):
        x, y = 346 + 84 * (k % 4), 44 + 88 * (k // 4)
        s.rect(x, y, 80, 82, '#fff', INK)
        s.text(x + 40, y + 24, words, size=13 if words == t['none'] else 15, bold=words != t['none'], colour=GREY if words == t['none'] else INK)
        if k == 0:
            assert stamps('abc') == 'COK'
            s.text(x + 40, y + 60, 'abc', size=18, colour=ORANGE, bold=True)
    return s


def strips(t, num):
    s = Sheet(700, 330)
    for x0, name, words, turn in ((40, 'plain', 'two', False), (390, 'turned', 'single', True)):
        s.text(x0 + 135, 26, t[name], bold=True)
        s.rect(x0 + 20, 46, 230, 44, SAND, INK)
        s.arrow(x0 + 20, 92, x0 + 20, 44, ORANGE, 3)
        s.arrow(x0 + 250, *((44, x0 + 250, 92) if turn else (92, x0 + 250, 44)), ORANGE, 3)
        s.arrow(x0 + 135, 104, x0 + 135, 146, GREY, 2)
        s.text(x0 + 150, 130, t['glue'], at='start', size=14)
        cx = x0 + 135
        if not turn:
            s.path(f'M{cx - 100} 190A100 26 0 0 1 {cx + 100} 190V228A100 26 0 0 0 {cx - 100} 228Z', fill=PALE, stroke=INK, width=2)
            s.path(f'M{cx - 100} 190A100 26 0 0 0 {cx + 100} 190V228A100 26 0 0 1 {cx - 100} 228Z', fill=SAND, stroke=INK, width=2)
            s.line(cx, 216, cx, 254, ORANGE, 3)
        else:
            band(s, cx, 224)
        s.text(cx, 312, t[words], size=15)
    return s


def band(s, cx, cy):
    """The strip with half a turn as a true surface, seen from above and in front: small tiles, the far ones first. Its seam lies in front."""
    n, half, tilt, rows = 160, .34, .98, []

    def spot(a, w):
        turn = a / 2 + 2.1
        r = 1 + w * cos(turn)
        x, y, z = r * cos(a), r * sin(a), w * sin(turn)
        return cx + 82 * x, cy - 82 * (y * cos(tilt) + z * sin(tilt)), y * sin(tilt) - z * cos(tilt)

    for i in range(n):
        a, b = 2 * pi * i / n - pi / 2, 2 * pi * (i + 1.2) / n - pi / 2
        quad = [spot(a, -half), spot(b, -half), spot(b, half), spot(a, half)]
        u, v = [[q[k] - quad[0][k] * 1 for k in range(2)] + [82 * (q[2] - quad[0][2])] for q in (quad[1], quad[3])]
        normal = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
        light = abs(normal[2]) / hypot(*normal)
        rows.append((-sum(q[2] for q in quad) / 4, quad, light, normal[2] > 0))
    turns = {id(rows[i][1]) for i in range(n - 1) if rows[i][3] != rows[i + 1][3]}
    for _, quad, light, _ in sorted(rows, key=lambda r: r[0]):
        k = .72 + .28 * light
        s.poly([q[:2] for q in quad], fill='#' + ''.join(f'{round(c * k):02x}' for c in (244, 238, 226)), stroke=None, width=0)
        for u, v in ((0, 1), (3, 2)):
            s.line(*quad[u][:2], *quad[v][:2], INK, 2)
        if id(quad) in turns:
            s.line(*quad[1][:2], *quad[2][:2], INK, 1.5)
    s.line(*spot(-pi / 2, -half)[:2], *spot(-pi / 2, half)[:2], ORANGE, 3)


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((dough, street, game, strips), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
