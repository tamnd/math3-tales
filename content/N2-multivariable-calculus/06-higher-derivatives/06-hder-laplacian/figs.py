"""The seven pictures of N2 6.6: the notebook of the pond, the heat at one pole, sections through 5 and 13, the saddle, the warm edge and the road."""
from math import cos, radians, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import GRID, POLE, XS, YS, bowl, ice, near

SOUP = '#b9a845'
TEXT = {
    'en': dict(
        column='column', row='row', north='N', note='tenths of a degree above minus ten', comes='comes in', goes='goes out', we='from west to east', sn='from south to north', string='string', ground='the numbers as heights', up='1 above', down='1 below', east='east', northw='north', south='south', map='map: lines of equal height', spring='spring',
        road=[('A stain', '12, 0, 0, 8 and a 5'), ('Ice at rest', 'in as much as out'), ('String', '1 above, 1 below'), ('Laplacian', 'sum of the bends'), ('Harmonic', 'the bends cancel'), ('The edge', 'warmest and coldest')],
        titles=['A net of 25 numbers in columns 1 to 5 and rows 0 to 4. The middle one is hidden by a stain, and its neighbours are 12, 0, 0 and 8',
                'The pole with 5 and its four neighbours. Arrows of heat 7 and 3 come in, 5 and 5 go out',
                'Two sections. From west to east 0, 5, 12 with a string at 6. From south to north 8, 5, 0 with a string at 4',
                'Two sections through 13. From west to east 8, 13, 20 with a string at 14. From south to north 10, 13, 18 with a string at 14',
                'A saddle in space and its map with hyperbolas',
                'The net of 25 numbers in colours. The largest, 25, is in the south-east corner and the smallest, -15, in the north-west corner',
                'Six steps: a stain, ice at rest, the string, the Laplacian, harmonic, the edge']),
    'vi': dict(
        column='cột', row='hàng', north='B', note='phần mười độ, tính từ âm mười độ', comes='đi vào', goes='đi ra', we='từ tây sang đông', sn='từ nam lên bắc', string='sợi dây', ground='các con số vẽ thành độ cao', up='cao hơn 1', down='thấp hơn 1', east='đông', northw='bắc', south='nam', map='bản đồ: các đường mức', spring='mạch nước',
        road=[('Giọt canh', '12, 0, 0, 8 và số 5'), ('Mặt băng đã yên', 'vào bằng ra'), ('Sợi dây', 'cao hơn 1, thấp hơn 1'), ('Toán tử Laplace', 'tổng các độ cong'), ('Hàm điều hòa', 'độ cong triệt tiêu'), ('Cái mép', 'ấm nhất, lạnh nhất')],
        titles=['Lưới 25 con số ở cột 1 đến 5 và hàng 0 đến 4. Số ở giữa bị vết canh che, bốn số bên cạnh là 12, 0, 0 và 8',
                'Cây cọc mang số 5 và bốn cọc bên cạnh. Mũi tên nhiệt 7 và 3 đi vào, 5 và 5 đi ra',
                'Hai mặt cắt. Từ tây sang đông có 0, 5, 12 và sợi dây ở 6. Từ nam lên bắc có 8, 5, 0 và sợi dây ở 4',
                'Hai mặt cắt qua số 13. Từ tây sang đông có 8, 13, 20 và sợi dây ở 14. Từ nam lên bắc có 10, 13, 18 và sợi dây ở 14',
                'Mặt yên ngựa trong không gian và bản đồ với các đường hypebol',
                'Lưới 25 con số được tô màu. Số lớn nhất là 25 ở góc đông nam, số nhỏ nhất là -15 ở góc tây bắc',
                'Sáu bước: giọt canh, mặt băng đã yên, sợi dây, toán tử Laplace, hàm điều hòa, cái mép']),
}


def net(s, t, num, paint):
    x0, y0, u, v = 110, 302, 88, 62
    for x in XS:
        s.text(x0 + (x - 1) * u + 40, y0 + 78, f"{t['column']} {x}", GREY, size=14)
    for y in YS:
        s.text(x0 - 14, y0 - y * v + 33, f"{t['row']} {y}", GREY, at='end', size=14)
    for (x, y), v0 in GRID.items():
        a, b = x0 + (x - 1) * u, y0 - y * v
        fill, strength = paint((x, y), v0)
        s.rect(a, b, 80, 54, fill, GREY, 1.2, r=5, opacity=strength)
        s.text(a + 40, b + 34, num(v0), bold=True, size=18)
    s.arrow(610, 130, 610, 60, INK, 2.5)
    s.text(610, 48, t['north'], bold=True)
    return x0, y0, u, v


def notebook(t, num):
    s = Sheet(700, 430)
    side = {(4, 2), (2, 2), (3, 3), (3, 1)}
    x0, y0, u, v = net(s, t, num, lambda p, _: (ORANGE, .28) if p in side else ('#fff', 1))
    a, b = x0 + 2 * u + 40, y0 - 2 * v + 27
    blot = [(w, 1 + .09 * sin(radians(3 * w + 40)) + .05 * sin(radians(5 * w))) for w in range(0, 360, 10)]
    s.poly([(a + 34 * r * cos(radians(w)), b + 22 * r * sin(radians(w))) for w, r in blot], SOUP, '#8a7d2f', 1.5)
    s.text(x0 + 2 * u + 40, 414, t['note'], size=15)
    return s


def heat(t, num):
    s = Sheet(700, 380)
    cx, cy = 350, 190
    places = (('east', 1, 0), ('west', -1, 0), ('north', 0, -1), ('south', 0, 1))
    for (_, dx, dy), value in zip(places, near(ice, *POLE), strict=True):
        px, py = cx + 220 * dx, cy + 146 * dy
        s.rect(px - 40, py - 27, 80, 54, '#fff', INK, 1.8, r=6)
        s.text(px, py + 8, num(value), bold=True, size=22)
        flow = value - 5
        near_end, far_end = (48 * dx, 35 * dy), (172 * dx, 112 * dy)
        a, b = (far_end, near_end) if flow > 0 else (near_end, far_end)
        colour = ORANGE if flow > 0 else BLUE
        s.arrow(cx + a[0], cy + a[1], cx + b[0], cy + b[1], colour, 2 + abs(flow), head=14 + abs(flow))
        words = f"{abs(flow)} {t['comes'] if flow > 0 else t['goes']}"
        if dx:
            s.text(cx + 110 * dx, cy - 24, words, size=16, bold=True)
        else:
            s.text(cx + 22, cy + 74 * dy + 6, words, at='start', size=16, bold=True)
    s.rect(cx - 40, cy - 27, 80, 54, SAND, INK, 2.5, r=6)
    s.text(cx, cy + 9, '5', bold=True, size=24)
    return s


def sections(f, low, high, scale):
    def pic(t, num):
        s = Sheet(700, 330)
        base = 262
        for side, (words, at) in enumerate(((t['we'], lambda k: f(POLE[0] + k, POLE[1])), (t['sn'], lambda k: f(POLE[0], POLE[1] + k)))):
            mid = 185 + 345 * side

            def up(z):
                return base - (z - low) * scale
            s.line(mid - 140, base + 12, mid + 140, base + 12, GREY, 1.3)
            s.text(mid, base + 50, words, size=15)
            ends = at(-1), at(1)
            for k in (-1, 0, 1):
                s.line(mid + 115 * k, base + 12, mid + 115 * k, up(at(k)), PALE, 2)
            s.curve([(mid + 115 * k / 20, up(at(k / 20))) for k in range(-24, 25)], INK, 3)
            s.line(mid - 115, up(ends[0]), mid + 115, up(ends[1]), ORANGE, 2.5)
            m = sum(ends) / 2
            s.line(mid, up(m), mid, up(at(0)), BLUE, 5)
            for k in (-1, 0, 1):
                s.dot(mid + 115 * k, up(at(k)), INK, 6)
            above = m > at(0)
            s.dot(mid, up(m), ORANGE, 5)
            left = ends[0] > ends[1]
            s.text(mid + (115 if left else -115), up(min(ends)) + (-14), num(min(ends)), bold=True, size=18)
            s.text(mid + (-115 if left else 115) + (16 if left else -16), up(max(ends)) - 10, num(max(ends)), bold=True, size=18)
            s.text(mid + (-10 if above == left else 10), up(at(0)) + (27 if above else -17), num(at(0)), bold=True, size=18)
            s.text(mid + (-14 if above else 14), up(m) + (-16 if above else 34), f"{t['string']} {num(int(m))}", ORANGE, at='end' if above and not left else 'start' if above else 'end', size=16, bold=True)
        return s
    return pic


def saddle(t, num):
    s = Sheet(700, 360)
    turn, tilt, unit, lift = radians(28), radians(32), 72, .42

    def at(x, y):
        a, b = x * cos(turn) + y * sin(turn), -x * sin(turn) + y * cos(turn)
        return 205 + unit * a, 185 - unit * (b * sin(tilt) + lift * ice(x, y) * cos(tilt))

    def depth(x, y):
        return -x * sin(turn) + y * cos(turn)
    n, d = 14, 1.5 / 7
    cells = sorted(((i, j) for i in range(n) for j in range(n)), key=lambda c: -depth((c[0] + .5) * d, (c[1] + .5) * d))
    for i, j in cells:
        x, y = (i - 7) * d, (j - 7) * d
        corners = [at(x, y), at(x + d, y), at(x + d, y + d), at(x, y + d)]
        s.poly(corners, '#eef3f8', '#9fb3c8', .8)
        if j == 6:
            s.line(*corners[3], *corners[2], BLUE, 4)
        if i == 7:
            s.line(*corners[0], *corners[3], ORANGE, 4)
    s.text(at(1.5, 0)[0] + 10, at(1.5, 0)[1] - 8, t['east'], at='start', size=15)
    s.text(at(0, -1.5)[0], at(0, -1.5)[1] + 22, t['south'], size=15)
    x0, y0, u = 525, 165, 62

    def flat(x, y):
        return x0 + u * x, y0 - u * y
    s.rect(x0 - 2 * u, y0 - 2 * u, 4 * u, 4 * u, '#fff', GREY, 1.2)
    for c in (1, 2, 3):
        ys = [k * sqrt(4 - c) / 20 for k in range(-20, 21)]
        for sign in (1, -1):
            s.curve([flat(sign * sqrt(c + y * y), y) for y in ys], GREY, 1.5)
            s.curve([flat(y, sign * sqrt(c + y * y)) for y in ys], GREY, 1.5)
            s.rect(flat(sign * sqrt(c), 0)[0] - 8, y0 - 21, 16, 16, '#fff')
            s.text(flat(sign * sqrt(c), 0)[0], y0 - 8, c, size=14)
            s.rect(x0 + 4, flat(0, sign * sqrt(c))[1] - 8, 20, 16, '#fff')
            s.text(x0 + 14, flat(0, sign * sqrt(c))[1] + 5, num(-c), size=14)
    for sign in (1, -1):
        s.line(*flat(-2, -2 * sign), *flat(2, 2 * sign), GREY, 1.5)
    s.line(*flat(-2, 0), *flat(2, 0), BLUE, 3.5)
    s.line(*flat(0, -2), *flat(0, 2), ORANGE, 3.5)
    s.text(*flat(1.28, 1.02), '0', size=14)
    s.text(x0 + 2 * u + 4, y0 + 5, t['east'], at='start', size=14)
    s.text(x0, y0 - 2 * u - 8, t['northw'], size=14)
    s.text(x0, y0 + 2 * u + 28, t['map'], size=15)
    return s


def edge(t, num):
    s = Sheet(700, 410)
    x0, y0, u, v = net(s, t, num, lambda p, z: (ORANGE, .06 + .8 * z / 25) if z >= 0 else (BLUE, .06 + .6 * -z / 15))
    s.rect(x0 - 5, y0 - 4 * v - 5, 5 * u + 2, 5 * v + 2, 'none', INK, 1.5, r=8)
    for x, y in ((5, 0), (1, 4)):
        s.rect(x0 + (x - 1) * u, y0 - y * v, 80, 54, 'none', INK, 4, r=5)
    s.text(x0 + 5 * u + 8, y0 + 33, t['spring'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


PICTURES = (notebook, heat, sections(ice, 0, 12, 17), sections(bowl, 8, 20, 17), saddle, edge, road)


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
