"""The six pictures of N2 8.3, calculated from the steps and the rules in sums.py."""
from math import cos, hypot, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import RADIUS, TRY, WIDE, chalk, factor, lens, root, wobble

GREEN = '#398d76'
TEXT = {
    'en': dict(
        semi=', ', onmoor='on the moor', numbers='the two numbers', hat='hat rock', stone='small stone', east='4 paces east', north='3 paces north', five='5 paces',
        first='first', second='second', table='table of slopes', back='turned round', disc='56 paces', big='at most 0.625', eastaxis='east', northaxis='north',
        factor='factor', away='paces from the hat rock', pole='the pole', half='one half', magnify='40 times as large', bent='in the picture', straight='calculated back',
        loop=[('Stand', 'at a place'), ('Read', 'its numbers'), ('Compare', 'with the wanted ones'), ('Turn round', 'always the same table'), ('Go', 'and begin again')],
        end='difference 0: this is the place',
        titles=['Left a step of 4 paces east and 3 paces north, right the change 0.05 and 0.1 of the two numbers, with arrows between them',
                'Left a disc round the hat rock with steps to a stone, right a disc round the numbers 0.75 and 1 with the same steps',
                'A straight line that climbs from 0 at the hat rock to one half at 56 paces and to 1 at the pole',
                'A curve that goes up and down again and again, near 0, with a dashed level that meets it three times',
                'Left a square grid with bent lines like a barrel, right a straight grid',
                'A ring of five steps: stand, read, compare, turn round, go']),
    'vi': dict(
        semi='; ', onmoor='trên bãi đá', numbers='hai số ấy', hat='đá có mũ', stone='hòn đá nhỏ', east='4 bước về đông', north='3 bước về bắc', five='5 bước',
        first='số thứ nhất', second='số thứ hai', table='bảng độ dốc', back='lật ngược lại', disc='56 bước', big='nhiều nhất 0,625', eastaxis='đông', northaxis='bắc',
        factor='hệ số', away='số bước từ đá có mũ', pole='cái cọc', half='một nửa', magnify='phóng to 40 lần', bent='trong ảnh', straight='tính ngược lại',
        loop=[('Đứng', 'ở một chỗ'), ('Đọc', 'hai số ở đó'), ('So', 'với hai số mình muốn'), ('Lật ngược', 'luôn cùng một bảng'), ('Đi', 'rồi làm lại từ đầu')],
        end='chênh lệch bằng 0: đúng chỗ rồi',
        titles=['Bên trái đoạn đi 4 bước về đông và 3 bước về bắc, bên phải độ thay đổi 0,05 và 0,1 của hai số, có mũi tên nối hai bên',
                'Bên trái hình tròn quanh đá có mũ với các đoạn đi đến hòn đá, bên phải hình tròn quanh hai số 0,75 và 1 với cùng các đoạn ấy',
                'Đường thẳng đi lên từ 0 tại đá có mũ, đến một nửa ở 56 bước và đến 1 ở cái cọc',
                'Đường cong lên xuống nhiều lần ở gần 0, và một mức nét đứt gặp nó ba lần',
                'Bên trái lưới ô vuông có các đường phình ra như cái thùng, bên phải lưới thẳng',
                'Vòng năm bước: đứng, đọc, so, lật ngược, đi']),
}


def cross(s, x, y, r=7):
    s.line(x - r, y - r, x + r, y + r, ORANGE, 3.5)
    s.line(x - r, y + r, x + r, y - r, ORANGE, 3.5)


def five(t, num):
    s = Sheet(700, 330)
    s.text(150, 28, t['onmoor'], bold=True)
    s.text(575, 28, t['numbers'], bold=True)
    u, x0, y0 = 38, 70, 262
    for i in range(6):
        s.line(x0 + i * u, y0, x0 + i * u, y0 - 4 * u, PALE, 1)
    for j in range(5):
        s.line(x0, y0 - j * u, x0 + 5 * u, y0 - j * u, PALE, 1)
    s.arrow(x0, y0, x0 + 4 * u, y0, BLUE, 3.5)
    s.arrow(x0 + 4 * u, y0, x0 + 4 * u, y0 - 3 * u, BLUE, 3.5)
    s.arrow(x0, y0, x0 + 4 * u, y0 - 3 * u, INK, 3)
    s.dot(x0, y0, INK, 6)
    cross(s, x0 + 4 * u, y0 - 3 * u)
    s.text(x0 + 2 * u, y0 + 24, t['east'], BLUE, size=15)
    s.text(x0 + 4 * u + 12, y0 - 1.2 * u, t['north'], BLUE, at='start', size=15)
    s.text(x0 + 1.5 * u, y0 - 1.7 * u, t['five'], at='end', bold=True)
    s.text(x0, y0 + 50, t['hat'], size=15)
    s.text(x0 + 4 * u, y0 - 3 * u - 18, t['stone'], size=15)
    v, a, b = 1400, 545, 250
    s.arrow(a, b, a + .05 * v, b, GREEN, 3.5)
    s.arrow(a + .05 * v, b, a + .05 * v, b - .1 * v, GREEN, 3.5)
    s.arrow(a, b, a + .05 * v, b - .1 * v, INK, 3)
    s.dot(a, b, INK, 6)
    cross(s, a + .05 * v, b - .1 * v)
    s.text(a + 40, b + 24, '+' + num(.05), GREEN, size=15)
    s.text(a + 84, b - 65, '+' + num(.1), GREEN, at='start', size=15)
    s.text(a - 14, b + 46, f'({num(.75)}{t["semi"]}1)', size=15)
    s.text(a + 70, b - 158, f'({num(.8)}{t["semi"]}{num(1.1)})', size=15)
    s.path('M350 120Q425 84 500 120', stroke=GREY, width=2)
    s.arrow(492, 116, 504, 122, GREY, 2)
    s.text(425, 84, t['table'], GREY, size=15)
    s.path('M500 190Q425 226 352 190', stroke=ORANGE, width=3)
    s.arrow(360, 194, 348, 188, ORANGE, 3)
    s.text(425, 236, t['back'], ORANGE, size=15, bold=True)
    return s


def steps(t, num):
    s = Sheet(700, 400)
    s.text(170, 28, t['onmoor'], bold=True)
    s.text(530, 28, t['numbers'], bold=True)
    p = s.plane(64, 356, 180, (0, 1), (0, 1), num=num, names=('', ''), step=1, numbers=False)
    w = s.plane(400, 356, 180, (0, 1), (0, 1), num=num, names=('', ''), step=1, numbers=False)
    for x in (64, 400):
        s.text(x, 388, 0, GREY, size=15)
        s.text(x + 180, 388, 1, GREY, size=15)
        s.text(x - 12, 181, 1, GREY, at='end', size=15)
    for q, c, r in ((p, (1, .5), RADIUS), (w, (.75, 1), WIDE)):
        x, y = q(*c)
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 180:.1f}" fill="{BLUE}" fill-opacity=".12" stroke="{BLUE}" stroke-width="2"/>')
    goal = root((.5, 1.5))
    for q, path, aim in ((p, [tuple(map(float, a)) for a in TRY[:4]], goal), (w, [tuple(map(float, chalk(*a))) for a in TRY[:4]], (.5, 1.5))):
        cross(s, *q(*aim), 5)
        for a, b in zip(path, path[1:], strict=False):
            if hypot((a[0] - b[0]) * 180, (a[1] - b[1]) * 180) > 14:
                s.arrow(*q(*a), *q(*b), INK, 2.5, head=10)
            else:
                s.line(*q(*a), *q(*b), INK, 2)
        for a in path[:3]:
            s.dot(*q(*a), INK, 4)
    s.text(p(1, .5)[0] + 10, p(1, .5)[1] + 20, t['hat'], at='start', size=15)
    s.rect(20, 38, 150, 110, '#fff', ORANGE, 1.5, 4)
    zoom = [(38 + (float(x) - .995) * 3400, 128 - (float(y) - .73) * 3400) for x, y in TRY[1:4]]
    for a, b in zip(zoom, zoom[1:], strict=False):
        s.arrow(*a, *b, INK, 2, head=8)
    for a in zoom[:3]:
        s.dot(*a, INK, 4)
    cross(s, 38 + (goal[0] - .995) * 3400, 128 - (goal[1] - .73) * 3400, 5)
    s.line(170, 148, *p(.99, .77), ORANGE, 1.2, '4 4')
    s.text(160, 56, '19 ×', ORANGE, at='end', size=14)
    a = -2.5
    for q, c, r, word in ((p, (1, .5), RADIUS, t['disc']), (w, (.75, 1), WIDE, t['big'])):
        e = (c[0] + r * cos(a), c[1] + r * sin(a))
        s.line(*q(*c), *q(*e), BLUE, 1.8, '5 4')
        s.text(q(c[0], 0)[0] + 20, q(0, c[1] - .32)[1], word, BLUE, size=15, at='middle')
    x, y = w(.75, 1)
    s.text(x + 10, y + 20, f'({num(.75)}{t["semi"]}1)', at='start', size=15)
    x, y = w(.5, 1.5)
    s.text(x + 14, y - 2, f'({num(.5)}{t["semi"]}{num(1.5)})', at='start', size=15)
    return s


def grows(t, num):
    s = Sheet(700, 300)
    x0, y0, u, v = 110, 246, 4, 190
    s.arrow(x0, y0, 636, y0, GREY, 1.5)
    s.arrow(x0, y0, x0, 24, GREY, 1.5)
    for k in (0, 28, 56, 84, 112):
        s.line(x0 + k * u, y0, x0 + k * u, y0 + 6, GREY, 1.5)
        s.text(x0 + k * u, y0 + 23, k, GREY, size=15)
    for k in (.5, 1):
        s.line(x0 - 6, y0 - k * v, x0, y0 - k * v, GREY, 1.5)
        s.text(x0 - 12, y0 - k * v + 5, num(k), GREY, at='end', size=15)
    s.rect(x0, y0 - .5 * v, 56 * u, .5 * v, BLUE, opacity=.13)
    s.line(x0, y0 - .5 * v, x0 + 56 * u, y0 - .5 * v, BLUE, 1.8, '6 4')
    s.line(x0 + 56 * u, y0, x0 + 56 * u, y0 - .5 * v, BLUE, 1.8, '6 4')
    s.line(x0, y0, x0 + 111.8 * u, y0 - factor(1.118) * v, INK, 3.5)
    s.dot(x0, y0, INK, 6)
    s.dot(x0 + 56 * u, y0 - factor(.56) * v, BLUE, 6)
    s.dot(x0 + 111.8 * u, y0 - v, ORANGE, 7)
    s.text(x0 + 14, y0 - .5 * v - 12, t['half'], BLUE, at='start', size=15)
    s.text(x0 + 111.8 * u - 14, y0 - v - 4, t['pole'], ORANGE, at='end', bold=True)
    s.text(x0 + 14, 34, t['factor'], at='start', size=15)
    s.text(636, y0 + 46, t['away'], at='end', size=15)
    return s


def trembling(t, num):
    s = Sheet(700, 330)
    x0, y0, unit, n = 200, 168, 470, 1500
    s.line(x0 - 146, y0, x0 + 146, y0, GREY, 1.5)
    s.line(x0, 34, x0, 302, GREY, 1.5)
    reach = 134 / unit
    points = [(-reach + 2 * reach * i / n) for i in range(n + 1)]
    s.curve([(x0 + a * unit, y0 - wobble(a) * unit) for a in points if abs(wobble(a) * unit) < 134], BLUE, 2.2)
    for a in (-.2, .2):
        s.line(x0 + a * unit, y0 - 4, x0 + a * unit, y0 + 4, GREY, 1.5)
        s.text(x0 + a * unit, y0 + 20, num(a), GREY, size=14)
        s.line(x0 - 4, y0 - a * unit, x0 + 4, y0 - a * unit, GREY, 1.5)
    s.dot(x0, y0, INK, 4)
    level = .15
    s.line(x0 + .07 * unit, y0 - level * unit, x0 + .3 * unit, y0 - level * unit, ORANGE, 2.5, '5 3')
    at = [a / 1e4 for a in range(700, 3000) if (wobble(a / 1e4) - level) * (wobble((a + 1) / 1e4) - level) < 0]
    for a in at:
        s.dot(x0 + a * unit, y0 - level * unit, ORANGE, 4.5)
    assert len(at) == 3, at
    # the piece from 0.0205 to 0.0345, forty times as large
    mid, big, half = .0275, 40 * unit, 132
    c, d, r = x0 + mid * unit, y0 - mid * unit, half / 40 + 1.5
    s.rect(c - r, d - r, 2 * r, 2 * r, 'none', ORANGE, 2)
    s.rect(530 - half, 30, 2 * half, 2 * half, '#fbf7ee', ORANGE, 1.5)
    s.line(c + r, d - r, 530 - half, 30, ORANGE, 1.2, '4 4')
    s.line(c + r, d + r, 530 - half, 30 + 2 * half, ORANGE, 1.2, '4 4')
    points = [mid + (2 * i / n - 1) * half / big for i in range(n + 1)]
    s.curve([(530 + (a - mid) * big, 162 - (wobble(a) - mid) * big) for a in points if abs(wobble(a) - mid) * big < half], BLUE, 2.5)
    for a in (.022, .028, .034):
        s.line(530 + (a - mid) * big, 290, 530 + (a - mid) * big, 298, GREY, 1.5)
        s.text(530 + (a - mid) * big, 316, num(a, 3), GREY, size=14)
    s.text(530, 22, t['magnify'], ORANGE, size=15)
    return s


def photo(t, num):
    s = Sheet(700, 330)
    u = 118

    def bend(x, y):
        r = hypot(x, y)
        return (x, y) if r == 0 else (x * lens(r) / r, y * lens(r) / r)

    def unbend(x, y):
        r = hypot(x, y)
        g = r
        for _ in range(60):
            g += r - lens(g)
        return (x, y) if r == 0 else (x * g / r, y * g / r)
    ticks = [i / 20 - 1 for i in range(41)]
    for cx, rule, colour, word in ((180, bend, INK, t['bent']), (520, lambda *a: unbend(*bend(*a)), BLUE, t['straight'])):
        s.text(cx, 28, word, bold=True)
        for c in (-1, -.5, 0, .5, 1):
            s.curve([(cx + rule(c, k)[0] * u, 178 - rule(c, k)[1] * u) for k in ticks], colour, 2.2)
            s.curve([(cx + rule(k, c)[0] * u, 178 - rule(k, c)[1] * u) for k in ticks], colour, 2.2)
        s.dot(cx, 178, GREY, 4)
        x, y = rule(1, 0)
        s.dot(cx + x * u, 178 - y * u, ORANGE, 6)
        s.text(cx + x * u + 12, 184, num(round(x, 6)), ORANGE, at='start', bold=True)
    s.arrow(342, 178, 380, 178, GREY, 3)
    return s


def loop(t, num):
    s = Sheet(700, 372)
    cx, cy, w, h = 350, 178, 196, 62
    spots = [(cx + 236 * sin(2 * pi * i / 5), cy - 138 * cos(2 * pi * i / 5)) for i in range(5)]
    for i, (a, b) in enumerate(t['loop']):
        x, y = spots[i]
        s.rect(x - w / 2, y - h / 2, w, h, SAND, INK, 1.8, 10)
        s.text(x, y - 4, a, bold=True)
        s.text(x, y + 18, b, size=14)
    s.arrow(450, 52, 540, 100, INK, 2.5)
    s.arrow(574, 170, 524, 252, INK, 2.5)
    s.arrow(386, 290, 314, 290, INK, 2.5)
    s.arrow(176, 252, 126, 170, INK, 2.5)
    s.arrow(160, 100, 250, 52, INK, 2.5)
    s.text(spots[2][0], 358, t['end'], ORANGE, bold=True)
    s.line(spots[2][0], spots[2][1] + h / 2, spots[2][0], 340, ORANGE, 2, '5 4')
    s.add(kit.person('alice', 350, 222, .8, 1))
    return s


def draw(lang, t, num):
    for i, picture in enumerate((five, steps, grows, trembling, photo, loop)):
        picture(t, num).save(f'{i + 1:02}', lang, t['titles'][i])


both(draw, TEXT)
