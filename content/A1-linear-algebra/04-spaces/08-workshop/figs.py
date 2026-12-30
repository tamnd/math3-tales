"""The four pictures of the workshop of A1 chapter 4, drawn from the numbers in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import ARROWS, LONG, MARK, NINE, SHORT, SUN, TURNED, odd, square, turn

GREEN = '#4d7c5a'
TEXT = {
    'en': dict(
        home='at home', away='not at home', count=['even', 'odd'], up='chocolate up', down='chocolate down', turned='turned over',
        paper='paper', sun='to the sun', short='short', long='long', same='the same shadow', none='no shadow',
        without='without', alone='alone',
        titles=['The quarter of the plane with an arrow in it and its opposite outside', 'Sixteen biscuits in four rows and four columns, with the odd row and the odd column marked',
                'Three pencils in the sun, seen from the side, with their shadows on the paper', 'Three planes with a grid from two arrows each, and one plane with an arrow and its line']),
    'vi': dict(
        home='ở trong', away='ở ngoài', count=['chẵn', 'lẻ'], up='sô-cô-la ngửa', down='sô-cô-la úp', turned='bị lật',
        paper='tờ giấy', sun='về phía mặt trời', short='ngắn', long='dài', same='cùng một bóng', none='không có bóng',
        without='bỏ', alone='một mình',
        titles=['Góc phần tư của mặt phẳng với một mũi tên ở trong và mũi tên đối ở ngoài', 'Mười sáu cái bánh quy trong bốn hàng bốn cột, hàng lẻ và cột lẻ được đánh dấu',
                'Ba cây bút chì dưới nắng nhìn từ bên cạnh, cùng bóng của chúng trên giấy', 'Ba mặt phẳng, mỗi mặt có lưới của hai mũi tên, và một mặt có một mũi tên với đường thẳng của nó']),
}


def row(num, v):
    return '(' + ('; ' if num(.5) == '0,5' else ', ').join(num(x) for x in v) + ')'


def gates(t, num):
    s, u, x0, y0 = Sheet(700, 300), 40, 350, 160
    s.rect(x0, 10, 330, y0 - 10, GREEN, opacity=.18)
    s.line(20, y0, 680, y0, GREY, 1.5)
    s.line(x0, 10, x0, 290, GREY, 1.5)
    for n in range(-8, 9):
        s.line(x0 + u * n, y0 - 4, x0 + u * n, y0 + 4, GREY, 1.5)
        if abs(n) < 4:
            s.line(x0 - 4, y0 - u * n, x0 + 4, y0 - u * n, GREY, 1.5)
    s.text(676, y0 + 22, 'x', GREY, 'end', italic=True)
    s.text(x0 - 12, 22, 'y', GREY, 'end', italic=True)
    s.arrow(x0, y0, x0 + 3 * u, y0 - 2 * u, BLUE, 4, head=14)
    s.arrow(x0, y0, x0 - 3 * u, y0 + 2 * u, ORANGE, 4, head=14)
    s.text(x0 + 3 * u + 12, y0 - 2 * u + 6, 'u = ' + row(num, (3, 2)), BLUE, 'start', bold=True)
    s.text(x0 + 3 * u + 12, y0 - 2 * u + 30, t['home'], at='start', size=15)
    s.text(x0 - 3 * u - 12, y0 + 2 * u + 4, '−1 · u = ' + row(num, (-3, -2)), ORANGE, 'end', bold=True)
    s.text(x0 - 3 * u - 12, y0 + 2 * u + 28, t['away'], at='end', size=15)
    return s


def biscuit(s, x, y, up, ring=False):
    s.add(f'<circle cx="{x}" cy="{y}" r="24" fill="#e0b070" stroke="#a9762f" stroke-width="2"/>')
    if up:
        s.add(f'<circle cx="{x}" cy="{y}" r="19" fill="#5b3a21"/>')
    else:
        for dx, dy in ((-8, -7), (8, -7), (0, 3), (-9, 11), (9, 11)):
            s.dot(x + dx, y + dy, '#a9762f', 2)
    if ring:
        s.ring(x, y, 29, colour=ORANGE, width=4, dash='')


def biscuits(t, num):
    s, step, left, top = Sheet(700, 320), 64, 80, 44
    table = turn(square(NINE), TURNED)
    rows, cols = odd(table)
    for r in rows:
        s.rect(left - 32, top - 32 + step * r, step * 4 + 80, step, ORANGE, r=8, opacity=.18)
    for c in cols:
        s.rect(left - 32 + step * c, top - 32, step, step * 4 + 40, ORANGE, r=8, opacity=.18)
    for r in range(4):
        for c in range(4):
            biscuit(s, left + step * c, top + step * r, table[r][c], (r, c) == TURNED)
        s.text(left + step * 4 - 22, top + step * r + 6, t['count'][r in rows], at='start', bold=r in rows)
        s.text(left + step * r, top + step * 4, t['count'][r in cols], bold=r in cols)
    for k, (up, words, ring) in enumerate(((1, t['up'], False), (0, t['down'], False), (0, t['turned'], True))):
        biscuit(s, 470, 74 + 74 * k, up, ring)
        s.text(512, 80 + 74 * k, words, at='start')
    return s


def shadows(t, num):
    s, u, ground = Sheet(700, 330), 52, 280
    first, second = 90, 390
    s.rect(20, ground, 660, 12, SAND, GREY, 1)
    s.text(674, ground + 34, t['paper'], at='end', size=14)

    def pencil(x0, tip, colour):
        s.line(x0, ground, x0 + u * tip[0], ground - u * tip[2], colour, 9)
        s.line(x0 + u * tip[0] * .88, ground - u * tip[2] * .88, x0 + u * tip[0], ground - u * tip[2], INK, 4)
        s.dot(x0, ground, INK, 5)

    def ray(x0, tip, beyond):
        """The ray of the sun through the tip, down to the paper."""
        x, z = x0 + u * tip[0], tip[2] + beyond
        s.line(x + u * beyond / 2, ground - u * z, x0 + u * (tip[0] - tip[2] / 2), ground, '#d9a400', 1.8, '6 5')

    toward = tuple(1.5 * d for d in SUN)
    ray(first, toward, 1.6)
    pencil(first, toward, '#4d7c5a')
    s.text(first + u * 2.3, ground - u * 4.75, t['sun'], '#8a6800', 'start', size=15)
    s.text(first + 14, ground + 34, t['none'], size=15)
    ray(second, LONG, .9)
    pencil(second, LONG, BLUE)
    pencil(second, SHORT, ORANGE)
    s.line(second, ground + 5, second + u * MARK[0], ground + 5, INK, 7)
    x = second + u * MARK[0]
    s.line(x - 7, ground - 7, x + 7, ground + 7, '#c2410c', 3)
    s.line(x - 7, ground + 7, x + 7, ground - 7, '#c2410c', 3)
    s.text(second + u, ground + 34, t['same'], size=15)
    s.text(second + u * SHORT[0] + 16, ground - u * SHORT[2] + 14, f"{t['short']}: {row(num, SHORT)}", ORANGE, 'start', bold=True, size=15)
    s.text(second + u * LONG[0] - 22, ground - u * LONG[2] - 6, f"{t['long']}: {row(num, LONG)}", BLUE, 'end', bold=True, size=15)
    s.text(second + u * 3.5 + 18, ground - u * 3 + 6, '+ ' + row(num, SUN), '#8a6800', 'start', size=15)
    return s


def three_arrows(t, num):
    s = Sheet(700, 270)
    colours = (BLUE, ORANGE, GREEN)
    u, half, y0 = 18, 78, 140
    for k in range(4):
        x0 = 92 + 172 * k
        keep = [0] if k == 3 else [i for i in range(3) if i != 2 - k]
        s.rect(x0 - half, y0 - half, 2 * half, 2 * half, '#fff', GREY, 1)

        def clip(p, d, colour, width, x0=x0):
            """The part of the line p + t d that lies in the frame."""
            lo, hi = -99, 99
            for a, b in zip(p, d, strict=True):
                if b:
                    lo, hi = max(lo, min((-half / u - a) / b, (half / u - a) / b)), min(hi, max((-half / u - a) / b, (half / u - a) / b))
                elif abs(a) > half / u:
                    return
            if lo < hi:
                s.line(x0 + u * (p[0] + lo * d[0]), y0 - u * (p[1] + lo * d[1]), x0 + u * (p[0] + hi * d[0]), y0 - u * (p[1] + hi * d[1]), colour, width)

        if len(keep) == 2:
            a, b = (ARROWS[i] for i in keep)
            for n in range(-14, 15):
                clip((n * a[0], n * a[1]), b, GREY, .9)
                clip((n * b[0], n * b[1]), a, GREY, .9)
        else:
            clip((0, 0), ARROWS[0], '#9dbbe0', 3)
        for i in keep:
            s.arrow(x0, y0, x0 + u * ARROWS[i][0], y0 - u * ARROWS[i][1], colours[i], 3.5, head=11)
        s.dot(x0, y0, INK, 4)
        left_out = f"{t['without']} {row(num, ARROWS[2 - k])}" if k < 3 else f"{row(num, ARROWS[0])} {t['alone']}"
        s.text(x0, 40, left_out, size=15, bold=True)
        for i, dx in zip(keep, (-28, 28) if len(keep) == 2 else (0,), strict=True):
            s.text(x0 + dx, 246, row(num, ARROWS[i]), colours[i], bold=True, size=14)
    return s


def draw(lang, t, num):
    pictures = [gates, biscuits, shadows, three_arrows]
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
