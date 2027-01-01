"""The pictures of N2 3.2: the arch of the nail, ropes with 1, 2, 4 and 8 pieces, the boards under the speed, short pieces, and t sin(1/t)."""
from math import cos, hypot, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, Plane, Sheet, both
from sums import ROPES, arch, speed

TEXT = {
    'en': dict(wall='wall', nail='nail', wide='6.28 m', high='2 m', pieces=['1 piece', '2 pieces', '4 pieces', '8 pieces'], metre='m', speed='speed',
               time='turn t', dt='Δt', area='area 8', halves=['long time', 'half the time', 'a quarter of the time'], middle='middle line', boards='the boards',
               near='no room for the rest',
               steps=[('straight ropes', 'never too long'), ('the smallest number', 'that no rope exceeds'), ('the speed, added up', 'the same number')],
               titles=['The wheel, the arch on the wall and a string on three nails', 'The arch with 1, 2, 4 and 8 straight pieces of rope',
                       'The speed of the nail and the boards under it', 'Three pieces of a path in shorter and shorter time', 'The path t sin(1/t) between two lines',
                       'The road of the section']),
    'vi': dict(wall='tường', nail='đinh', wide='6,28 m', high='2 m', pieces=['1 đoạn', '2 đoạn', '4 đoạn', '8 đoạn'], metre='m', speed='tốc độ',
               time='góc quay t', dt='Δt', area='diện tích 8', halves=['thời gian dài', 'một nửa thời gian', 'một phần tư thời gian'], middle='đường giữa', boards='hai thanh gỗ',
               near='không đủ chỗ cho phần còn lại',
               steps=[('dây kéo thẳng', 'không bao giờ quá dài'), ('số nhỏ nhất', 'không dây nào vượt qua'), ('cộng tốc độ', 'vẫn con số ấy')],
               titles=['Bánh xe, hình vòm trên tường và sợi chỉ trên ba cái đinh', 'Hình vòm với 1, 2, 4 và 8 đoạn dây thẳng',
                       'Tốc độ của cái đinh và những tấm ván bên dưới', 'Ba mẩu đường trong thời gian ngắn dần', 'Con đường t sin(1/t) giữa hai đường thẳng',
                       'Con đường của bài']),
}


def trace(path, p, a, b, n=120):
    return [p(*path(a + (b - a) * k / n)) for k in range(n + 1)]


def wheel(t, num):
    s = Sheet(700, 300)
    p = Plane(100, 235, 82)
    s.line(*p(-1.1, 0), *p(7.2, 0), GREY, 2)
    turn = 1.1
    hub = p(turn, 1)
    s.ring(*hub, 82, colour=GREY, width=3, dash='')
    for k in range(4):
        a = -turn - pi / 2 + k * pi / 2
        s.line(*hub, *p(turn + cos(a), 1 + sin(a)), PALE if k else GREY, 3)
    s.curve(trace(arch, p, 0, 2 * pi), BLUE, 3.5)
    for a in (0, pi):
        s.line(*p(*arch(a)), *p(*arch(a + pi)), ORANGE, 2.5, '8 5')
    for a in (0, pi, 2 * pi):
        s.dot(*p(*arch(a)), INK, 6)
    x, y = p(*arch(turn))
    s.dot(x, y, ORANGE, 7)
    s.text(x - 12, y + 2, t['nail'], at='end', bold=True)
    s.size(*p(0, -.28), *p(2 * pi, -.28), t['wide'])
    s.size(*p(6.75, 0), *p(6.75, 2), t['high'])
    return s


def ropes(t, num):
    s = Sheet(700, 330)
    for k, (n, name) in enumerate(zip((1, 2, 4, 8), t['pieces'], strict=True)):
        p = Plane(30 + 350 * (k % 2), 115 + 165 * (k // 2), 46)
        s.curve(trace(arch, p, 0, 2 * pi), BLUE, 3)
        places = [p(*arch(2 * pi * j / n)) for j in range(n + 1)]
        s.curve(places, ORANGE, 2.5)
        for x, y in places:
            s.dot(x, y, INK, 4)
        s.text(30 + 350 * (k % 2) + 46 * pi, 115 + 165 * (k // 2) + 26, f'{name}: {num(ROPES[n], 2)} {t["metre"]}', bold=True)
    return s


def boards(t, num):
    s = Sheet(700, 290)
    p = Plane(80, 240, 85)
    n = 16
    w = 2 * pi / n
    for k in range(n):
        h = speed((k + .5) * w)
        x, y = p(k * w, h)
        s.rect(x, y, w * 85, h * 85, ORANGE, INK, 1, opacity=.55 if k == 5 else .18)
    s.curve([p(k * pi / 60, speed(k * pi / 60)) for k in range(121)], BLUE, 3.5)
    s.arrow(80, 240, 650, 240, GREY, 1.5, head=8)
    s.arrow(80, 240, 80, 40, GREY, 1.5, head=8)
    for v, words in ((0, '0'), (pi, 'π'), (2 * pi, '2π')):
        s.text(p(v, 0)[0], 262, words, size=15)
    for v in (1, 2):
        s.text(68, p(0, v)[1] + 5, num(v), at='end', size=15)
    s.text(660, 262, t['time'], at='middle', size=15)
    s.text(92, 36, t['speed'], at='start', size=15)
    s.text(p(5.5 * w, 0)[0], 262, t['dt'], bold=True, size=15)
    s.text(520, 60, t['area'], at='start', bold=True)
    return s


def shorter(t, num):
    s = Sheet(700, 275)
    for k, name in enumerate(t['halves']):
        # the three pieces start at the same place of the arch and are drawn to the same width
        a, b = .9, .9 + 2.2 / 2**k
        (x0, y0), (x1, y1) = arch(a), arch(b)
        u = 165 / hypot(x1 - x0, y1 - y0)
        p = Plane(40 + 230 * k - x0 * u, 195 + y0 * u, u)
        s.curve(trace(arch, p, a, b, 40), BLUE, 3.5)
        s.line(*p(x0, y0), *p(x1, y1), ORANGE, 2.5, '8 5')
        for v in (a, (a + b) / 2, b):
            x, y = p(*arch(v))
            gx, gy = (1 - cos(v)) / speed(v) * 52, sin(v) / speed(v) * 52
            s.arrow(x, y, x + gx, y - gy, INK, 2)
            s.dot(x, y, BLUE, 5)
        s.text(125 + 230 * k, 257, name, bold=True)
    return s


def endless(t, num):
    s = Sheet(700, 330)
    wide, x0, y0 = 1500, 60, 165
    f = lambda v: v * sin(1 / v) if v else 0
    last = .36
    p = Plane(x0, y0, wide, 420)
    for sign in (1, -1):
        s.line(*p(0, 0), *p(last, sign * last), GREY, 3)
    s.line(x0, y0, x0 + wide * last, y0, GREY, 1.2, '5 5')
    knots = [1 / (2.75 + .05 * k) for k in range(1100)]
    s.curve([p(v, f(v)) for v in reversed(knots)], BLUE, 2)
    for k in range(1, 7):
        v = 2 / ((2 * k + 1) * pi)
        s.dot(*p(v, f(v)), ORANGE, 5)
    s.text(x0 + wide * last + 8, y0 + 5, t['middle'], at='start', size=14)
    s.text(470, 30, t['boards'], at='end', size=15)
    s.text(40, 318, t['near'], at='start', size=15)
    s.line(75, 300, 75, 185, INK, 1.2)
    return s


def road(t, num):
    s = Sheet(700, 96)
    s.road(t['steps'])
    return s


PICTURES = [wheel, ropes, boards, shorter, endless, road]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
