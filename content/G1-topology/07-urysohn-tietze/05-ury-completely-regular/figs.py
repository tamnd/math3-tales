from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import one, three, two

TEXT = {
    'en': dict(p='painting {}', gate='gatehouse', wall='wall', house='house', first='shade in painting 1', second='shade in painting 2', third='shade in painting 3', quarter='below 1/2', shade='shade', x='x', f='the closed set F', d='darker than 1/3', w='paler than 2/3',
               beach='beach', at='the house: 0', r='r = 1/4, 1/2, 3/4, 1', white='white: 1', end='the end of the road', letter='the letter', up='shade 3', ax='shade 1', ay='shade 2',
               road_=[('Two paintings', 'all lists differ'), ('Two postmen', 'near lists, far houses'), ('A third painting', '0 here, 1 over there'), ('Enough paintings', 'completely regular'), ('Take them all', 'an infinite list'), ('A part of a cube', 'an exact copy')],
               titles=['Two strips of the road with the shades of the two paintings', 'The road as a ring in the square of two shades', 'The third shade rises from 0 to 1 on the first half of the road', 'A painting with a black point and a white set, and the two open sets that it gives',
                       'Circles that touch the beach at one house', 'The road as a curve in a cube, with its end above its beginning', 'Six steps of the tale']),
    'vi': dict(p='bức {}', gate='nhà gác cổng', wall='bức tường', house='nhà', first='sắc độ trong bức 1', second='sắc độ trong bức 2', third='sắc độ trong bức 3', quarter='nhỏ hơn 1/2', shade='sắc độ', x='x', f='tập đóng F', d='đậm hơn 1/3', w='nhạt hơn 2/3',
               beach='bãi biển', at='ngôi nhà: 0', r='r = 1/4, 1/2, 3/4, 1', white='trắng: 1', end='cuối đường', letter='lá thư', up='sắc độ 3', ax='sắc độ 1', ay='sắc độ 2',
               road_=[('Hai bức tranh', 'danh sách khác nhau'), ('Hai người đưa thư', 'gần mà lại xa'), ('Bức tranh thứ ba', 'đây là 0, đằng kia là 1'), ('Đủ tranh', 'hoàn toàn chính quy'), ('Lấy hết các bức', 'danh sách vô hạn'), ('Vào khối lập phương', 'một bản sao y hệt')],
               titles=['Hai dải của con đường với sắc độ trong hai bức tranh', 'Con đường thành cái vòng trong hình vuông của hai sắc độ', 'Sắc độ thứ ba tăng từ 0 đến 1 trên nửa đầu con đường', 'Một bức tranh có điểm đen và tập trắng, cùng hai tập mở sinh ra từ đó',
                       'Các đường tròn chạm bãi biển tại một ngôi nhà', 'Con đường là một đường cong trong khối lập phương, cuối đường ở phía trên đầu đường', 'Sáu bước của truyện']),
}
TICKS = [(0, '0'), (1 / 8, '1/8'), (1 / 4, '1/4'), (3 / 8, '3/8'), (1 / 2, '1/2'), (5 / 8, '5/8'), (3 / 4, '3/4'), (7 / 8, '7/8')]


def shade(v):
    return f'#{round(255 * v):02x}' + f'{round(255 * v):02x}' * 2


def hollow(s, x, y, colour=INK, r=6):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff" stroke="{colour}" stroke-width="2.5"/>')


def strip(s, y, f, x0=110, wide=530, h=44):
    for k in range(200):
        s.rect(x0 + wide * k / 200, y, wide / 200 + .6, h, shade(f((k + .5) / 200)))
    s.rect(x0, y, wide, h, stroke=INK)


def ticks(s, y, t, x0=110, wide=530):
    s.line(x0, y, x0 + wide - 6, y, INK, 2)
    s.dot(x0, y, INK, 6)
    hollow(s, x0 + wide, y)
    for v, name in TICKS:
        s.line(x0 + wide * v, y, x0 + wide * v, y + 6, INK, 1.5)
        s.text(x0 + wide * v, y + 24, name, size=14)
    s.text(x0, y + 46, t['gate'], size=14)
    s.text(x0 + wide, y + 46, t['wall'], size=14)


def two_strips(t, num):
    s = Sheet(700, 230)
    for k, f in enumerate((one, two)):
        strip(s, 20 + 62 * k, f)
        s.text(98, 48 + 62 * k, t['p'].format(k + 1), at='end', size=15)
    ticks(s, 156, t)
    return s


def square(s, x0, y0, side, num, t):
    for v in (0, .5, 1):
        s.line(x0 + side * v, y0, x0 + side * v, y0 - side, PALE, 1)
        s.line(x0, y0 - side * v, x0 + side, y0 - side * v, PALE, 1)
        s.text(x0 + side * v, y0 + 20, num(v), size=14)
        s.text(x0 - 10, y0 - side * v + 5, num(v), at='end', size=14)
    s.line(x0, y0, x0 + side, y0, GREY, 1.5)
    s.line(x0, y0, x0, y0 - side, GREY, 1.5)
    s.text(x0 + side / 2, y0 + 42, t['first'], size=14)
    s.text(x0 - 6, y0 - side - 14, t['second'], size=14, at='middle')


def ring(t, num):
    s = Sheet(700, 390)
    x0, y0, side = 210, 330, 280

    def at(v):
        return x0 + side * one(v), y0 - side * two(v)
    square(s, x0, y0, side, num, t)
    s.curve([at(k / 200 * .98) for k in range(201)], BLUE, 4)
    for v, name in TICKS[1:]:
        x, y = at(v)
        s.dot(x, y, BLUE, 5)
        s.text(x + 22 * (.5 - one(v)) * 2, y + 6 + 22 * (two(v) - .5) * 2, name, size=14)
    x, y = at(0)
    hollow(s, *at(.982), BLUE, 6)
    s.dot(x, y, ORANGE, 8)
    s.text(x + 18, y + 1, t['gate'], at='start', size=15)
    s.text(x + 18, y + 26, t['end'], at='start', size=15)
    s.add(person('oliver', 90, 330, .9))
    return s


def third(t, num):
    s = Sheet(700, 340)
    x0, wide, base, high = 110, 530, 170, 120
    s.rect(x0, base - high - 6, wide / 4, high + 6, ORANGE, opacity=.14)
    for v in (0, .5, 1):
        s.line(x0, base - high * v, x0 + wide, base - high * v, PALE if v else GREY, 1.5)
        s.text(x0 - 10, base - high * v + 5, num(v), at='end', size=14)
    s.curve([(x0, base), (x0 + wide / 2, base - high), (x0 + wide - 6, base - high)], ORANGE, 3.5)
    hollow(s, x0 + wide, base - high, ORANGE)
    s.dot(x0, base, ORANGE, 6)
    s.text(x0, 28, t['third'], at='start', size=14)
    s.line(x0 + wide / 4, base - high - 6, x0 + wide / 4, 232, GREY, 1.5, '4 4')
    s.text(x0 + wide / 8, base - 90, t['quarter'], size=14)
    strip(s, 190, three)
    s.text(98, 217, t['p'].format(3), at='end', size=15)
    ticks(s, 264, t)
    return s


def bands(t, num):
    s = Sheet(700, 250)
    x0, wide, y, h = 60, 580, 60, 90

    def f(v):
        return min(1, max(0, (v - .1) / .7))
    for k in range(200):
        s.rect(x0 + wide * k / 200, y, wide / 200 + .6, h, shade(f((k + .5) / 200)))
    s.rect(x0, y, wide, h, stroke=INK)
    s.dot(x0 + wide * .05, y + h / 2, ORANGE, 8)
    s.text(x0 + wide * .05, y - 14, t['x'], italic=True)
    s.rect(x0 + wide * .8, y, wide * .2, h, 'none', BLUE, 4)
    s.text(x0 + wide * .9, y - 14, t['f'], size=15)
    a, b = x0 + wide * (.1 + .7 / 3), x0 + wide * (.1 + 1.4 / 3)
    for u, v, colour, name in ((x0, a, ORANGE, 'd'), (b, x0 + wide, BLUE, 'w')):
        s.line(u, y + h + 26, v, y + h + 26, colour, 7)
        s.text((u + v) / 2, y + h + 54, t[name], size=15)
    for z, name in ((a, '1/3'), (b, '2/3')):
        s.line(z, y, z, y + h + 26, ORANGE if name == '1/3' else BLUE, 2, '5 5')
        hollow(s, z, y + h + 26, ORANGE if name == '1/3' else BLUE)
        s.text(z, y - 14, name, size=15)
    return s


def beach(t, num):
    s = Sheet(700, 330)
    cx, base, unit = 350, 270, 118
    for r, v in ((1, .8), (.75, .62), (.5, .42), (.25, .2)):
        s.add(f'<circle cx="{cx}" cy="{base - r * unit:.1f}" r="{r * unit:.1f}" fill="{shade(v)}" stroke="{INK if r > .3 else '#fff'}" stroke-width="1.8" stroke-dasharray="6 4"/>')
        s.text(cx, base - 2 * r * unit + 18, num(r), INK if r > .5 else '#fff', size=14)
    s.line(30, base, 670, base, ORANGE, 4)
    s.dot(cx, base, INK, 8)
    s.text(cx, base + 28, t['at'], size=15)
    s.text(90, base + 28, t['beach'], size=15)
    for x in (150, 230, 470, 550, 630):
        hollow(s, x, base, INK, 5)
    s.text(550, base + 28, t['white'], size=15)
    s.text(500, 60, t['r'], size=15, at='start')
    x, y = cx + .3 * unit, base - .1 * unit
    s.dot(x, y, ORANGE, 6)
    s.line(x + 8, y - 4, 520, 190, INK, 1.5)
    s.text(526, 190, f"({num(.3)}{';' if num(.5) == '0,5' else ','} {num(.1)}): r = {num(.5)}", at='start', size=15)
    return s


def cube(t, num):
    s = Sheet(700, 400)

    def at(a, b, c):
        return 225 + 190 * a + 85 * b, 325 - 62 * b - 210 * c
    s.poly([at(0, 0, 0), at(1, 0, 0), at(1, 1, 0), at(0, 1, 0)], SAND, GREY, 1.5)
    for a, b in ((0, 0), (1, 0), (1, 1), (0, 1)):
        s.line(*at(a, b, 0), *at(a, b, 1), GREY, 1.5)
    s.poly([at(0, 0, 1), at(1, 0, 1), at(1, 1, 1), at(0, 1, 1)], 'none', GREY, 1.5)
    grid = [k / 200 * .985 for k in range(201)]
    s.curve([at(one(v), two(v), 0) for v in grid], GREY, 2)
    for k in range(1, 16):
        v = k / 16
        s.line(*at(one(v), two(v), 0), *at(one(v), two(v), three(v)), PALE, 1.5)
    s.curve([at(one(v), two(v), three(v)) for v in grid], BLUE, 4)
    s.line(*at(1, .5, 0), *at(1, .5, 1), ORANGE, 2, '5 5')
    s.dot(*at(1, .5, 0), ORANGE, 8)
    hollow(s, *at(one(.988), two(.988), 1), BLUE)
    s.dot(*at(0, .5, 1), BLUE, 8)
    x, y = at(1, .5, 0)
    s.text(x + 62, y + 6, t['gate'], at='start', size=15)
    s.line(x + 10, y, x + 58, y, INK, 1)
    x, y = at(1, .5, 1)
    s.text(x + 62, y - 24, t['end'], at='start', size=15)
    s.line(x + 9, y - 3, x + 58, y - 26, INK, 1)
    x, y = at(0, .5, 1)
    s.text(x - 66, y - 20, t['letter'], at='end', size=15)
    s.line(x - 9, y - 3, x - 62, y - 23, INK, 1)
    x, y = at(.5, 0, 0)
    s.text(x, y + 24, t['ax'], size=14)
    s.text(at(1, .1, 0)[0] + 14, at(1, .1, 0)[1] + 16, t['ay'], at='start', size=14)
    s.text(at(0, 0, .5)[0] - 10, at(0, 0, .5)[1], t['up'], at='end', size=14)
    return s


def road(t, num):
    s = Sheet(700, 208)
    s.road(t['road_'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((two_strips, ring, third, bands, beach, cube, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
