"""The seven pictures of A2 3.7: three lit strips on a dark wall, the lookouts' own curves, and the areas that become amounts."""
from math import pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Plane, Sheet, both
from sums import FLAT, HEIGHTS, LAMPS, NINE, OWN, WALL, area, value

GREEN = '#398d76'
COLOURS = (ORANGE, BLUE, GREEN)
NIGHT = '#39424e'
TEXT = {
    'en': dict(
        x='place', h='height', promise='degree 2 at most', who=['Alice', 'Oliver', 'the professor'], area='area',
        stretched=['1 · l₀', '2 · l₁', '5 · l₂'], total='sum', hill='hill', pit='pit', lamp='lamp number', amount='amount',
        road=[('The promise', 'p(x) = ax² + bx + c'), ('Three lamps', 'dimension 3, 2, 1, 0'), ('Own curves', 'x(2 − x) shows 0, 1, 0'),
              ('Area', 'under x(2 − x): 4/3'), ('One, four, one', '(1 + 4 · 2 + 5) / 3 = 14/3'), ('Long walls', '2 pieces: error 1/16')],
        titles=['A dark wall with three lit strips of the heights 1, 2 and 5. Alice, Oliver and the professor stand at the strips',
                'Three curves through the points (0, 1), (1, 2) and (2, 5). One is drawn thick, the two others go up and down between the points',
                "Three panels with the lookouts' curves. Each is 1 at one of the places 0, 1, 2 and 0 at the two others. The areas are 1/3, 4/3 and 1/3",
                'The three stretched curves between 0 and 2 and their sum, which has the heights 1, 2 and 5',
                'A curve which is 0 at 0, 1 and 2, with a hill between 0 and 1 and an equal pit between 1 and 2',
                'Nine bars. The bars 3, 5 and 7 point down, the others up. The largest have the amount 0.74',
                'Six steps with an example each: the promise, three lamps, own curves, area, one four one, long walls']),
    'vi': dict(
        x='vị trí', h='chiều cao', promise='bậc không quá 2', who=['Alice', 'Oliver', 'giáo sư'], area='diện tích',
        stretched=['1 · l₀', '2 · l₁', '5 · l₂'], total='tổng', hill='gò', pit='hố', lamp='đèn thứ', amount='phần',
        road=[('Lời hứa', 'p(x) = ax² + bx + c'), ('Ba ngọn đèn', 'số chiều 3, 2, 1, 0'), ('Đường cong riêng', 'x(2 − x) cho 0, 1, 0'),
              ('Diện tích', 'dưới x(2 − x): 4/3'), ('Một, bốn, một', '(1 + 4 · 2 + 5) / 3 = 14/3'), ('Tường dài', '2 đoạn: sai số còn 1/16')],
        titles=['Bức tường tối với ba dải sáng cao 1, 2 và 5. Alice, Oliver và giáo sư đứng cạnh ba dải sáng',
                'Ba đường cong qua các điểm (0; 1), (1; 2) và (2; 5). Một đường vẽ đậm, hai đường kia lên xuống giữa các điểm',
                'Ba ô với đường cong của ba người gác. Mỗi đường bằng 1 ở một trong các chỗ 0, 1, 2 và bằng 0 ở hai chỗ kia. Diện tích là 1/3, 4/3 và 1/3',
                'Ba đường cong đã nhân lên từ 0 đến 2 và tổng của chúng, cao 1, 2 và 5',
                'Một đường cong bằng 0 tại 0, 1 và 2, có gò giữa 0 và 1 và hố lớn bằng thế giữa 1 và 2',
                'Chín cột. Các cột 3, 5 và 7 chúc xuống, các cột khác hướng lên. Cột lớn nhất là 0,74',
                'Sáu bước, mỗi bước một ví dụ: lời hứa, ba ngọn đèn, đường cong riêng, diện tích, một bốn một, tường dài']),
}


def points(p, c, a=0, b=2, n=60):
    return [p(x, c(x)) for x in (a + (b - a) * k / n for k in range(n + 1))]


def under(s, p, c, colour, a=0, b=2, opacity=.25):
    s.poly([p(a, 0), *points(p, c, a, b), p(b, 0)], fill=colour, opacity=opacity)


def dark(t, num):
    s = Sheet(700, 372)
    s.rect(20, 10, 660, 310, NIGHT, r=4)
    for x, h, who, look in zip((110, 340, 570), HEIGHTS, ('alice', 'oliver', 'abel'), (1, 1, -1), strict=True):
        s.rect(x - 11, 320 - 56 * h, 22, 56 * h, SAND)
        s.line(x - 11, 320 - 56 * h, x + 11, 320 - 56 * h, ORANGE, 4)
        s.text(x - 20 * look, 325 - 56 * h if h > 1 else 300, num(h), '#fff', size=20, bold=True, at='end' if look == 1 else 'start')
        s.text(x, 344, f'x = {LAMPS[HEIGHTS.index(h)]}', size=15)
        s.add(kit.person(who, x + 34 * look, 320, .62, -look, 60))
    s.line(20, 320, 680, 320, INK, 2)
    return s


def many(t, num):
    s = Sheet(700, 372)
    p = s.plane(130, 330, 200, (0, 2), (0, 5), unit_y=56, names=(t['x'], t['h']), num=num)
    for c, colour in ((lambda x: value(WALL, x) + 2.2 * value(FLAT, x), GREY), (lambda x: value(WALL, x) + .9 * sin(3 * pi * x), GREY)):
        s.curve(points(p, c, n=120), colour, 2)
    s.curve(points(p, lambda x: value(WALL, x)), BLUE, 5)
    for x, h in zip(LAMPS, HEIGHTS, strict=True):
        s.dot(*p(x, h), ORANGE, 8)
    s.text(546, 120, t['promise'], BLUE, at='start', size=15, bold=True)
    s.line(540, 115, p(1.75, value(WALL, 1.75))[0] + 6, p(1.75, value(WALL, 1.75))[1], BLUE, 1.5)
    return s


def three(t, num):
    s = Sheet(700, 250)
    for i, (c, colour, name) in enumerate(zip(OWN, COLOURS, t['who'], strict=True)):
        p = s.plane(44 + 234 * i, 160, 80, (0, 2), (0, 1), numbers=False)
        s.text(p(1, 0)[0], 20, f'{name}, l{"₀₁₂"[i]}', colour, bold=True)
        under(s, p, lambda x, c=c: value(c, x), colour)
        s.curve(points(p, lambda x, c=c: value(c, x)), colour, 3)
        for x in LAMPS:
            s.dot(*p(x, value(c, x)), colour if x == i else INK, 6 if x == i else 4.5)
            s.text(p(x, 0)[0], 190, num(x), GREY, size=14)
        s.text(p(0, 0)[0] - 10, p(0, 1)[1] + 5, num(1), GREY, at='end', size=14)
        s.text(p(1, 0)[0], 228, f'{t["area"]} {area(c)}', size=16)
    return s


def added(t, num):
    s = Sheet(700, 410)
    p = s.plane(130, 340, 200, (0, 2), (0, 5), unit_y=58, names=(t['x'], t['h']), num=num, numbers=False)
    for k in range(1, 6):
        s.text(p(0, k)[0] - 12, p(0, k)[1] + 5, num(k), GREY, at='end', size=14)
    for x, step in zip(LAMPS, (-10, 14, 0), strict=True):   # the green curve goes down left of 1
        s.text(p(x, 0)[0] + step, 360, num(x), GREY, size=14)
    for c, h, colour, name, place in zip(OWN, HEIGHTS, COLOURS, t['stretched'], ((.52, .6), (.62, 2.0), (1.85, 2.6)), strict=True):
        s.curve(points(p, lambda x, c=c, h=h: h * value(c, x)), colour, 2.5)
        s.text(*p(*place), name, colour, bold=True)
    s.curve(points(p, lambda x: value(WALL, x)), INK, 5)
    for x, h in zip(LAMPS, HEIGHTS, strict=True):
        s.dot(*p(x, h), INK, 7)
    s.text(p(1.6, 4.3)[0], p(1.6, 4.3)[1], f'{t["total"]}: x² + 1', at='end', bold=True)
    return s


def flat(t, num):
    s = Sheet(700, 260)
    p = Plane(130, 130, 200, 230)
    s.arrow(110, 130, 560, 130, GREY, 1.5, head=8)
    s.text(566, 135, t['x'], at='start', size=15)
    for a, b, colour, sign, word, y in ((0, 1, ORANGE, '', t['hill'], .15), (1, 2, BLUE, '−', t['pit'], -.15)):
        under(s, p, lambda x: value(FLAT, x), colour, a, b, .35)
        s.text(*p(a + .46 if a == 0 else a + .54, y), sign + '1/4', bold=True)
        s.text(*p(a + .46 if a == 0 else a + .54, y * 3.25 - .02), word, colour, bold=True)
    s.curve(points(p, lambda x: value(FLAT, x)), INK, 3)
    for x in LAMPS:
        s.dot(*p(x, 0), INK, 6)
        s.text(p(x, 0)[0] + (0, -12, 14)[x], 156, num(x), GREY, size=15)
    return s


def nine(t, num):
    s = Sheet(700, 320)
    zero, unit = 190, 190
    for k, w in enumerate(NINE):
        x, h = 90 + 64 * k, float(w) * unit
        s.rect(x, zero - max(h, 0), 42, abs(h), BLUE if w > 0 else ORANGE, r=2, opacity=.75)
        s.text(x + 21, zero - h - 8 if w > 0 else zero - h + 19, num(round(float(w), 2)), size=15, bold=True)
        s.text(x + 21, 294, num(k + 1), GREY, size=15)
    s.line(74, zero, 660, zero, INK, 1.5)
    s.text(66, zero + 5, '0', GREY, at='end', size=14)
    s.text(74, 24, t['amount'], at='start', bold=True)
    s.text(367, 314, t['lamp'], GREY, size=15)
    return s


def way(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((dark, many, three, added, flat, nine, way), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
