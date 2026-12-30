"""The seven pictures of the workshop of G1 Chapter 3: four strips, the cut rings, the reason on the sheet, the cat, four boards, an orange in foil, and the map of the king."""
from math import cos, hypot, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import SIZE, step

FOIL, PEEL, LIGHT, WARM = '#d9dde1', '#e8963a', '#bcd3ec', '#f3cfa6'
TEXT = {
    'en': dict(
        rings=['1  plain', '2  one half turn', '3  two half turns', '4  one half turn'], long='one ring, twice as long', two='two rings, one in the other',
        sheet='on the sheet', laid='the rings, laid flat', upper='upper', lower='lower', over='lower, turned over', top='top', middle='middle', bottom='bottom', flip='bottom, turned over',
        worlds=['cylinder', 'Möbius strip', 'torus', 'Klein bottle'], wall='wall', disc='the disc of foil', ball='round the orange', rim='the whole rim, one point',
        left='left kingdom', right='right kingdom', whose='whose line?', dear='Dear Professor,',
        titles=['Four flat strips with arrows at the ends and dashed lines for the scissors',
                'A long ring with four half turns, and a short orange Möbius strip that hangs in a long blue ring',
                'A sheet with two halves that become one long ring, and a sheet with three stripes that become a long ring and a short one',
                'The cat sits with an orange paper ring round his neck, a long blue ring hangs in it, and Alice and Oliver stand behind',
                'Four boards of five by five squares with arrows on their sides. On each one the letter R leaves on the right in row 2 and comes in on the left',
                'A round sheet of foil with a blue border, and an orange wrapped in foil with a blue cap round one point',
                'A map with a dashed line down the middle, and a letter with a red seal']),
    'vi': dict(
        rings=['1  không xoắn', '2  xoắn nửa vòng', '3  xoắn hai lần nửa vòng', '4  xoắn nửa vòng'], long='một vòng, dài gấp đôi', two='hai vòng móc vào nhau',
        sheet='trên tờ giấy', laid='các vòng, trải phẳng ra', upper='nửa trên', lower='nửa dưới', over='nửa dưới, lật ngược', top='băng trên', middle='băng giữa', bottom='băng dưới', flip='băng dưới, lật ngược',
        worlds=['mặt trụ', 'dải Möbius', 'mặt xuyến', 'chai Klein'], wall='tường', disc='tấm giấy bạc tròn', ball='bọc quanh quả cam', rim='cả vành, một điểm',
        left='vương quốc trái', right='vương quốc phải', whose='đường này thuộc bên nào?', dear='Thưa giáo sư,',
        titles=['Bốn dải giấy phẳng có mũi tên ở hai đầu và đường nét đứt cho kéo',
                'Một vòng dài có bốn lần xoắn nửa vòng, và một dải Möbius ngắn màu cam móc vào một vòng dài màu xanh',
                'Tờ giấy có hai nửa thành một vòng dài, và tờ giấy có ba băng thành một vòng dài và một vòng ngắn',
                'Con mèo ngồi với chiếc vòng giấy cam quanh cổ, một vòng dài màu xanh móc theo, Alice và Oliver đứng phía sau',
                'Bốn bàn cờ năm nhân năm ô có mũi tên trên các cạnh. Trên mỗi bàn cờ, chữ R ra ở bên phải hàng 2 và vào ở bên trái',
                'Tấm giấy bạc tròn có viền xanh, và quả cam bọc giấy bạc có chỏm xanh quanh một điểm',
                'Bản đồ có đường nét đứt ở chính giữa, và lá thư có dấu sáp đỏ']),
}


def turn(p, yaw, pitch):
    """Seen from the front: (right, up, towards the reader)."""
    x, y, z = p
    x, y = x * cos(yaw) - y * sin(yaw), x * sin(yaw) + y * cos(yaw)
    return x, z * cos(pitch) + y * sin(pitch), -y * cos(pitch) + z * sin(pitch)


def tint(colour, k):
    """The colour with the light k from 0 (dark) to 1 (light)."""
    rgb = [int(colour[i:i + 2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{int(c * (.62 + .38 * k)):02x}' for c in rgb)


def mids(s, x1, y1, x2, y2, colour, heads=1):
    """A side of a sheet with its arrow heads in the middle."""
    s.line(x1, y1, x2, y2, colour, 5)
    long = hypot(x2 - x1, y2 - y1)
    dx, dy = (x2 - x1) / long, (y2 - y1) / long
    for k in range(heads):
        mx, my = (x1 + x2) / 2 + dx * (12 - 15 * k), (y1 + y2) / 2 + dy * (12 - 15 * k)
        s.poly([(mx, my), (mx - 19 * dx - 11 * dy, my - 19 * dy + 11 * dx), (mx - 19 * dx + 11 * dy, my - 19 * dy - 11 * dx)], colour)


def bodies(s, cx, cy, size, things, view, nu=120, nv=3):
    """Some bands in space, drawn together from the far patches to the near ones. A band is (map, colour of the front, colour of the back)."""
    found = []
    for f, front, back in things:
        def at(u, v, f=f):
            return turn(f(u, v), *view)
        for i in range(nu):
            for j in range(nv):
                c = [at((i + a) / nu, (j + b) / nv) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]
                d, e = [[c[k + 2][m] - c[k][m] for m in range(3)] for k in (0, 1)]
                n = (d[1] * e[2] - d[2] * e[1], d[2] * e[0] - d[0] * e[2], d[0] * e[1] - d[1] * e[0])
                light = abs(n[0] * -.35 + n[1] * .55 + n[2] * .76) / (hypot(*n) or 1)
                fill = tint(front if n[2] > 0 else back, light)
                points = 'M' + 'L'.join(f'{cx + size * p[0]:.1f} {cy - size * p[1]:.1f}' for p in c) + 'z'
                found.append((sum(p[2] for p in c) / 4, f'<path d="{points}" fill="{fill}" stroke="{fill}" stroke-width=".6"/>'))
            for v in (0, 1):
                p, q = at(i / nu, v), at((i + 1) / nu, v)
                found.append(((p[2] + q[2]) / 2 + .03, f'<line x1="{cx + size * p[0]:.1f}" y1="{cy - size * p[1]:.1f}" x2="{cx + size * q[0]:.1f}" y2="{cy - size * q[1]:.1f}" stroke="{INK}" stroke-width="1.3"/>'))
    s.add('<g stroke-linecap="round" stroke-linejoin="round">' + ''.join(t for _, t in sorted(found, key=lambda t: t[0])) + '</g>')


def ring(radius, breadth, turns, start=0.0, upright=None):
    """A flat ring with so many half turns. An upright ring stands across the plane, with its middle at the place upright on the first axis."""
    def f(u, v):
        a, w = 2 * pi * u, breadth * (v - .5)
        b = turns * a / 2 + start
        r, h = radius + w * cos(b), w * sin(b)
        if upright is None:
            return r * cos(a), r * sin(a), h
        return upright + r * cos(a), h, r * sin(a)
    return f


def smooth(points):
    """A closed smooth line through the points."""
    n, d = len(points), ''
    for i in range(n):
        a, b, c, e = (points[(i + k) % n] for k in (-1, 0, 1, 2))
        if not d:
            d = f'M{b[0]:.1f} {b[1]:.1f}'
        d += f'C{b[0]+(c[0]-a[0])/6:.1f} {b[1]+(c[1]-a[1])/6:.1f} {c[0]-(e[0]-b[0])/6:.1f} {c[1]-(e[1]-b[1])/6:.1f} {c[0]:.1f} {c[1]:.1f}'
    return d + 'z'


def letter(s, x, y, size, colour, mirrored):
    s.add(f'<g transform="translate({x} {y}) scale(1 {-1 if mirrored else 1})"><text x="0" y="{size * .36:.1f}" font-size="{size}" font-weight="700" text-anchor="middle" fill="{colour}">R</text></g>')


def draw(lang, t, num):
    names = iter(range(1, 8))

    def done(s):
        k = next(names)
        s.save(f'{k:02d}', lang, t['titles'][k - 1])

    # 1 four strips
    s = Sheet(700, 300)
    for k, (name, twist, lines) in enumerate(zip(t['rings'], (0, 1, 0, 1), ((.5,), (.5,), (.5,), (1 / 3, 2 / 3)), strict=True)):
        x, y, w, h = 235, 14 + 72 * k, 440, 54
        s.rect(x, y, w, h, SAND, None, r=0)
        s.line(x, y, x + w, y, INK, 2)
        s.line(x, y + h, x + w, y + h, INK, 2)
        for q in lines:
            s.line(x + 8, y + q * h, x + w - 8, y + q * h, GREY, 2, '9 7')
        mids(s, x, y + h, x, y, ORANGE)
        mids(s, *((x + w, y, x + w, y + h) if twist else (x + w, y + h, x + w, y)), ORANGE)
        s.text(16, y + h / 2 + 5, name, at='start', bold=True)
    done(s)

    # 2 what the scissors leave
    s = Sheet(700, 300)
    bodies(s, 170, 135, 108, [(ring(1.2, .3, 4, .5), '#8fb8e6', '#dfeaf6')], (.5, .95))
    bodies(s, 505, 135, 100, [(ring(1.2, .21, 4, .5), '#8fb8e6', '#dfeaf6'), (ring(.6, .24, 1, 1.05, 1.2), '#f0a45a', '#f0a45a')], (.6, .95))
    s.text(170, 285, t['long'], bold=True)
    s.text(520, 285, t['two'], bold=True)
    done(s)

    # 3 the reason on the sheet
    s = Sheet(700, 330)
    s.text(120, 22, t['sheet'], GREY, bold=True)
    s.text(465, 22, t['laid'], GREY, bold=True)
    x, w, x2 = 30, 180, 285

    def ends(x, y, w, h):
        mids(s, x, y + h, x, y, ORANGE)
        mids(s, x + w, y, x + w, y + h, ORANGE)
    y, h = 40, 110
    s.rect(x, y, w, h, LIGHT, None, r=0)
    s.line(x, y + h / 2, x + w, y + h / 2, INK, 2, '9 7')
    s.text(x + w / 2, y + 33, t['upper'], bold=True)
    s.text(x + w / 2, y + 88, t['lower'], bold=True)
    ends(x, y, w, h)
    s.arrow(228, y + h / 2, 268, y + h / 2, INK, 2.4)
    s.rect(x2, y + 28, 2 * w, h / 2, LIGHT, INK, 1.6, r=0)
    s.line(x2 + w, y + 28, x2 + w, y + 28 + h / 2, ORANGE, 4)
    s.text(x2 + w / 2, y + 61, t['upper'], bold=True)
    s.text(x2 + 1.5 * w, y + 61, t['over'], bold=True)
    y, h = 190, 126
    for k, (c, name) in enumerate(((LIGHT, 'top'), (WARM, 'middle'), (LIGHT, 'bottom'))):
        s.rect(x, y + k * h / 3, w, h / 3, c, None, r=0)
        s.text(x + w / 2, y + k * h / 3 + 27, t[name], bold=True)
    for k in (1, 2):
        s.line(x, y + k * h / 3, x + w, y + k * h / 3, INK, 2, '9 7')
    ends(x, y, w, h)
    s.arrow(228, y + h / 2, 268, y + h / 2, INK, 2.4)
    s.rect(x2, y + 8, 2 * w, h / 3, LIGHT, INK, 1.6, r=0)
    s.line(x2 + w, y + 8, x2 + w, y + 8 + h / 3, ORANGE, 4)
    s.text(x2 + w / 2, y + 35, t['top'], bold=True)
    s.text(x2 + 1.5 * w, y + 35, t['flip'], bold=True)
    s.rect(x2, y + 76, w, h / 3, WARM, INK, 1.6, r=0)
    s.text(x2 + w / 2, y + 103, t['middle'], bold=True)
    done(s)

    # 4 the cat has taken one ring
    s = Sheet(700, 250)
    s.line(20, 222, 680, 222, INK, 2)
    s.add(kit.person('alice', 70, 220, 1.05, 1, 60))
    s.add(kit.person('oliver', 185, 220, 1.05, 1, 30))
    blue = 'M546 160C546 140 520 134 490 140C440 150 410 118 360 118C300 118 270 145 274 172C280 204 350 184 400 194C450 204 546 206 546 160z'
    x, y, a, b = 574, 160, 50, 15
    back, front = f'M{x-a} {y}A{a} {b} 0 0 1 {x+a} {y}', f'M{x-a} {y}A{a} {b} 0 0 0 {x+a} {y}'
    for d in (back, blue, None, front):
        if d is None:
            s.add(kit.cat(575, 220, 1.9))
            continue
        s.path(d, stroke=INK, width=14, extra='stroke-linecap="round"')
        s.path(d, stroke='#8fb8e6' if d == blue else '#f0a45a', width=11, extra='stroke-linecap="round"')
    s.h, s.body = 190, ['<g transform="translate(0 -56)">', *s.body, '</g>']
    done(s)

    # 5 four boards
    s = Sheet(700, 260)
    q = 27
    for k, (world, name) in enumerate(zip(('cylinder', 'moebius', 'torus', 'klein'), t['worlds'], strict=True)):
        x, y, w = 21 + 174 * k, 40, SIZE * q
        for i in range(SIZE + 1):
            s.line(x + i * q, y, x + i * q, y + w, '#cfcbc0', 1.2)
            s.line(x, y + i * q, x + w, y + i * q, '#cfcbc0', 1.2)
        row, col, mirrored = step(world, (2, SIZE, False), 'right')
        letter(s, x + (SIZE - .5) * q - 1, y + 1.5 * q, 21, GREY, False)
        letter(s, x + (col - .5) * q + 3, y + (row - .5) * q, 21, BLUE, mirrored)
        mids(s, x, y + w, x, y, ORANGE)
        mids(s, *((x + w, y, x + w, y + w) if world in ('moebius', 'klein') else (x + w, y + w, x + w, y)), ORANGE)
        for b in (y, y + w):
            if world in ('torus', 'klein'):
                mids(s, x, b, x + w, b, BLUE, 2)
            else:
                s.line(x, b, x + w, b, INK, 5)
        if world in ('cylinder', 'moebius'):
            s.text(x + w / 2, y - 10, t['wall'], size=14)
            s.text(x + w / 2, y + w + 20, t['wall'], size=14)
        s.text(x + w / 2, y + w + 55, name, bold=True)
    done(s)

    # 6 the orange in foil
    s = Sheet(700, 310)
    x, y, r = 165, 145, 118
    s.dot(x, y, BLUE, r)
    s.dot(x, y, FOIL, r - 24)
    s.ring(x, y, r, colour=INK, width=2, dash='')
    s.dot(x, y, PEEL, 34)
    s.ring(x, y, 34, colour=INK, width=1.6, dash='')
    for a in range(0, 360, 45):
        c, d = cos(a * pi / 180), sin(a * pi / 180)
        s.arrow(x + 44 * c, y + 44 * d, x + 82 * c, y + 82 * d, GREY, 2, head=9)
    s.text(x, 300, t['disc'], bold=True)
    s.arrow(300, y, 344, y, INK, 2.6)
    x, r = 466, 105
    y = 160
    s.dot(x, y, FOIL, r)
    top = [(x + r * sin(a / 40 * pi / 3.4) * .98, y - r * cos(a / 40 * pi / 3.4)) for a in range(-40, 41)]
    low = [(x + top[-1][0] * 0 + (top[-1][0] - x) * cos(b / 40 * pi), top[-1][1] + 24 * sin(b / 40 * pi)) for b in range(41)]
    s.poly(top + low, BLUE)
    s.ring(x, y, r, colour=INK, width=2, dash='')
    for a in range(-75, 76, 15):
        e = a * pi / 180
        s.path(f'M{x} {y - r}Q{x + r * .95 * sin(e):.1f} {y - r * .45:.1f} {x + r * .93 * sin(e):.1f} {y + r * .55 * cos(e):.1f}', stroke='#9aa3ab', width=1.2)
    s.dot(x, y - r, ORANGE, 7)
    s.text(x + 16, y - r - 9, t['rim'], ORANGE, at='start', bold=True)
    s.text(x, 300, t['ball'], bold=True)
    done(s)

    # 7 the map of the king
    s = Sheet(700, 270)
    coast = [(60, 70), (120, 34), (205, 48), (280, 30), (365, 52), (412, 110), (392, 180), (320, 226), (235, 214), (150, 236), (72, 190), (38, 128)]
    s.path(smooth(coast), '#eef1df', INK, 2)
    s.line(225, 24, 225, 240, ORANGE, 4, '10 7')
    s.text(130, 135, t['left'], bold=True)
    s.text(318, 135, t['right'], bold=True)
    s.text(225, 262, t['whose'], ORANGE, bold=True)
    s.rect(480, 40, 180, 180, '#fff', INK, 1.8, r=3)
    s.text(496, 70, t['dear'], at='start', italic=True)
    for k in range(4):
        s.line(496, 92 + 20 * k, 640 - 22 * (k % 2), 92 + 20 * k, GREY, 1.6)
    s.dot(620, 190, '#b3261e', 21)
    s.ring(620, 190, 13, colour='#f3c9c4', width=2, dash='')
    done(s)


both(draw, TEXT)
