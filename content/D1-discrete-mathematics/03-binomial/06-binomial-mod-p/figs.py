"""The pictures of tale 3.6: white and dark stones, two copies, 32 steps, two doublings, remainders modulo 3, the parts of 11."""
from math import comb

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import ODD, THREE, parts

DARK, NIGHT = '#8d99ab', '#26384f'
TEXT = {
    'en': dict(
        titles=['The first eight steps with white odd stones and dark even stones', 'Steps 4 to 7 as two copies of steps 0 to 3', 'The 243 odd stones of the top 32 steps',
                'Two doublings for step 10', 'The top 27 steps modulo 3', 'The twelve numbers of step 11 and the sums under its eight odd stones'],
        step='step', top='steps 0 to 3', left='copy', right='copy', even='only even', eight='with 8?', two='with 2?', places='places', one='remainder 1', twos='remainder 2',
        none='empty: divisible by 3'),
    'vi': dict(
        titles=['Tám bậc đầu tiên, viên lẻ sơn trắng, viên chẵn để tối', 'Các bậc từ 4 đến 7 là hai bản sao của các bậc từ 0 đến 3', 'Hai trăm bốn mươi ba viên đá lẻ của 32 bậc trên cùng',
                'Hai lần nhân đôi cho bậc 10', 'Hai mươi bảy bậc trên cùng theo mô-đun 3', 'Mười hai số của bậc 11 và các tổng bên dưới tám viên lẻ'],
        step='bậc', top='bậc 0 đến bậc 3', left='bản sao', right='bản sao', even='toàn số chẵn', eight='thêm 8?', two='thêm 2?', places='vị trí', one='dư 1', twos='dư 2',
        none='ô trống: chia hết cho 3'),
}


def place(n, k, x0, y0, dx, dy):
    return x0 + (k - n / 2) * dx, y0 + n * dy


def first(t, num):
    s = Sheet(700, 326)
    s.rect(0, 0, 700, 326, '#dfe5ec', r=0)
    for n in range(8):
        s.text(24, 28 + 39 * n + 6, f"{t['step']} {n}", at='start', size=15)
        for k in range(n + 1):
            x, y = place(n, k, 385, 28, 72, 39)
            odd = comb(n, k) % 2
            s.rect(x - 31, y - 16, 62, 32, '#fff' if odd else DARK, INK if odd else DARK, r=6)
            s.text(x, y + 6, comb(n, k), INK if odd else '#fff', bold=bool(odd))
    return s


def copies(t, num):
    s = Sheet(700, 334)
    x0, y0, dx, dy = 350, 24, 62, 36
    for (n, k), colour in (((0, 0), '#c5daf3'), ((4, 0), '#f8d9bd'), ((4, 4), '#f8d9bd')):
        a, b, c = place(n, k, x0, y0, dx, dy), place(n + 3, k, x0, y0, dx, dy), place(n + 3, k + 3, x0, y0, dx, dy)
        s.path(f'M{a[0]} {a[1]}L{b[0]} {b[1]}L{c[0]} {c[1]}Z', colour, colour, 34, 1, 'stroke-linejoin="round"')
    for n in range(8):
        for k in range(n + 1):
            x, y = place(n, k, x0, y0, dx, dy)
            odd = comb(n, k) % 2
            s.rect(x - 24, y - 13, 48, 26, '#fff' if odd else DARK, INK if odd else DARK, r=5)
        s.text(20, y0 + n * dy + 5, f"{t['step']} {n}", at='start', size=15)
    s.text(500, 50, t['top'], BLUE, at='start', bold=True, size=15)
    s.text(145, 170, t['left'], ORANGE, at='end', bold=True, size=15)
    s.text(556, 170, t['right'], ORANGE, at='start', bold=True, size=15)
    s.text(350, 320, t['even'] + ': ' + '3 + 2 + 1 = 6', INK, size=15)
    return s


def night(t, num):
    s = Sheet(700, 408)
    s.rect(0, 0, 700, 408, NIGHT, r=0)
    d = ''
    for n, k in ODD:
        x, y = place(n, k, 350, 18, 13.4, 12)
        d += f'M{x - 5.4:.1f} {y - 4.4:.1f}h10.8v8.8h-10.8z'
    s.path(d, '#fff', 'none', 0)
    s.text(24, 30, f"{t['step']} 0", '#fff', at='start', size=15)
    s.text(24, 396, f"{t['step']} 31", '#fff', at='start', size=15)
    return s


def doublings(t, num):
    s = Sheet(700, 262)
    s.text(24, 34, t['places'], at='start', bold=True, size=15)
    s.text(24, 100, t['eight'], at='start', bold=True, size=15)
    s.text(24, 188, t['two'], at='start', bold=True, size=15)
    rows = [(30, [(400, 0)]), (124, [(260, 0), (540, 8)]), (218, [(190, 0), (330, 2), (470, 8), (610, 10)])]
    for (y1, up), (y2, low), part in ((rows[0], rows[1], 8), (rows[1], rows[2], 2)):
        for i, (x, _) in enumerate(low):
            px = up[i // 2][0]
            right = i % 2
            s.arrow(px + (12 if right else -12), y1 + 20, x, y2 - 24, ORANGE if right else GREY, 2.4)
            mx, my = (px + x) / 2, (y1 + y2) / 2
            s.text(mx + (16 if right else -16), my, f'+ {part}' if right else '+ 0', ORANGE if right else INK, at='start' if right else 'end', bold=bool(right), size=16)
    for y, row in rows:
        for x, a in row:
            s.rect(x - 28, y - 18, 56, 36, '#fff', INK, 2, 6)
            s.text(x, y + 6, a, bold=True, size=18)
    s.text(400, 256, f"{t['step']} 10: 1, 45, 45, 1", size=15)
    return s


def three(t, num):
    s = Sheet(700, 372)
    for rest, colour in ((1, BLUE), (2, ORANGE)):
        d = ''
        for n, k, m in THREE:
            if m == rest:
                x, y = place(n, k, 350, 16, 15.6, 13.4)
                d += f'M{x - 6.4:.1f} {y - 5:.1f}h12.8v10h-12.8z'
        s.path(d, colour, 'none', 0)
    for y, colour, words in ((28, BLUE, t['one']), (56, ORANGE, t['twos'])):
        s.rect(24, y - 12, 18, 14, colour, r=2)
        s.text(52, y, words, at='start', size=15)
    s.text(676, 28, t['none'], at='end', size=15)
    return s


def eleven(t, num):
    s = Sheet(700, 176)
    s.text(24, 32, f"{t['step']} 11 = 8 + 2 + 1", at='start', bold=True)
    for k in range(12):
        x, odd = 47 + 55.1 * k, comb(11, k) % 2
        s.rect(x - 25, 56, 50, 36, '#fff' if odd else DARK, INK if odd else DARK, r=6)
        s.text(x, 80, comb(11, k), INK if odd else '#fff', bold=bool(odd))
        if odd:
            for i, part in enumerate(' + '.join(str(p) for p in parts(k)).split(' + ') if k else ['0']):
                s.text(x, 118 + 20 * i, f'+ {part}' if i else part, ORANGE, bold=True, size=16)
    return s


def draw(lang, t, num):
    for n, picture in enumerate((first, copies, night, doublings, three, eleven), 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
