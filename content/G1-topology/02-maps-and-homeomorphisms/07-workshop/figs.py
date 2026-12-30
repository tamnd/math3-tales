"""The four pictures of the workshop of G1 2: letters of dough, the start of each play, and a strip of paper that is glued in two ways."""
from math import cos, hypot, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import cuts, quick, stamps

DOUGH = '#e3c489'
TEXT = {
    'en': dict(one='{} piece', more='{} pieces', street='street', time='time', v='V', moments='the moments', key1='dashed edge: not in the set', box='the box', home='own bed', night='tonight', letters='COK', none='none',
               plain='no turn', turned='half a turn', two='two sides, two edges', single='one side, one edge', glue='glue',
               titles=['The letters C, O, T, H, X and P of dough, each with one marked point and the number of pieces that are left without it.',
                       'The street from 0 to 6 with the painted piece from 1.5 to 4.5, and the time from 0 to 4 with the moments from 1.5 to 2.5.',
                       'Two houses with the rooms a, b, c. Each doll stays in her room. Of the eight compartments the first one is filled.',
                       'Two strips of paper with arrows at the ends, and below them a plain ring and a ring with half a turn.']),
    'vi': dict(one='{} mảnh', more='{} mảnh', street='phố', time='giờ', v='V', moments='các thời điểm', key1='mép đứt: không thuộc tập', box='chiếc hộp', home='giường mình', night='đêm nay', letters='LMĐ', none='không dấu',
               plain='không xoắn', turned='xoắn nửa vòng', two='hai mặt, hai mép', single='một mặt, một mép', glue='dán',
               titles=['Các chữ C, O, T, H, X và P bằng bột, mỗi chữ có một điểm được đánh dấu và số mảnh còn lại khi bỏ điểm ấy.',
                       'Con phố từ 0 đến 6 với quãng được sơn từ 1,5 đến 4,5, và thời gian từ 0 đến 4 với các thời điểm từ 1,5 đến 2,5.',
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
    s = Sheet(700, 176)
    for i, (name, (strokes, (px, py))) in enumerate(SHAPES.items()):
        x, y = 34 + 114 * i, 26
        for width, colour in ((13, INK), (10, DOUGH)):
            for d in strokes:
                s.add(f'<path d="{d}" transform="translate({x} {y})" fill="none" stroke="{colour}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>')
        s.add(f'<circle cx="{x + px}" cy="{y + py}" r="7.5" fill="#fff" stroke="{INK}" stroke-width="2"/>')
        n = max(cuts(name))
        s.text(x + 30, 160, t['one' if n == 1 else 'more'].format(n), size=15)
    return s


def street(t, num):
    s = Sheet(700, 268)
    x = lambda v: 96 + 92 * float(v)
    a, b = 1.5, 4.5
    lo, inside, hi = quick(a, b)
    assert (lo, inside, hi) == (1.5, False, 2.5)
    for y, last, name, u, v, colour in ((74, 6, 'street', a, b, BLUE), (178, 4, 'time', lo, hi, ORANGE)):
        s.line(x(0), y, x(last), y, INK, 2)
        for n in range(last + 1):
            s.line(x(n), y - 5, x(n), y + 5, INK, 2)
            s.text(x(n), y + 30, n, size=15)
        s.text(24, y + 5, t[name], at='start', size=15)
        s.rect(x(u), y - 8, x(v) - x(u), 16, colour, opacity=.4)
        for e in (u, v):
            s.line(x(e), y - 17, x(e), y + 17, INK, 3, '4 5')
    s.text(x(3), 44, 'V', size=17, bold=True)
    s.text(x(2), 150, t['moments'], size=15)
    s.line(36, 238, 36, 258, INK, 3, '4 5')
    s.text(48, 253, t['key1'], at='start', size=14)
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
        s.text(x + 40, y + 24, words, size=15, bold=words != t['none'], colour=GREY if words == t['none'] else INK)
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
