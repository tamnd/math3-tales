"""The seven pictures of N2 14.2, drawn from the numbers in sums.py."""
import sys
from math import cos, hypot, pi, sin
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import HAT_WAYS, HOLE, PLACES, arrows, ball, cross, dot

sys.path.append(str(Path(__file__).resolve().parents[1]))
from round import LINEN, RoundTent, tent  # noqa: E402
from space import Space, add, small, steps  # noqa: E402

GREEN = '#3f7d4e'
TEXT = {
    'en': dict(
        brush='first try: a hairbrush', hog='as ordered: a hedgehog', east='east', high='height', side='the thread v = 2 from the side', upright='upright', square='square',
        piece='area', pole='pole', at='at', tent='the tent', long='long side', shadow='shadow', board='the board', cloth='the cloth', gap='gap',
        ball='ball', hat='hat', tip='no pole at the tip', top='upright spine: fits all ways',
        road=[('A hairbrush', 'upright is not square'), ('Two threads', 'two conditions, one line'), ('A recipe', 'three numbers, one pole'),
              ('The length', 'the size of the piece'), ('The board', 'its gap shrinks faster'), ('The nose', 'a tip has no pole')],
        titles=['Two tents from the side with seven spines each: on the left Oliver and a tent whose spines all stand upright, on the right a tent whose spines stand square to the cloth, and a lady from the Friends of the Hedgehog',
                'On the left the tent with the two thread arrows at the hole and the green pole (2, 2, 1), on the right the thread v = 2 from the side, where the green pole stands at a right angle to the arrow and the upright pole does not',
                'The tent with three pieces of a board at (0, 0), (1, 2) and (2, 2) and the green pole on each: two sides of each board are the thread arrows, and the steeper the place, the longer the pole',
                'The three pieces laid flat with their areas 1, 2.45 and 3, and beside each the pole with the same length',
                'The thread v = 2 from the side near the hole with the board: at a step of 1 the gap is 0.5, at a step of one half it is 0.125',
                'On the left the ball with spines that all point away from its middle, on the right the pointed hat with four arrows that run down from its tip',
                'Six boxes: a hairbrush, two threads, a recipe, the length, the board, the nose']),
    'vi': dict(
        brush='lần đầu: bàn chải', hog='đúng đơn: con nhím', east='đông', high='độ cao', side='sợi v = 2 nhìn từ bên cạnh', upright='thẳng đứng', square='vuông góc',
        piece='diện tích', pole='sào', at='ở', tent='chiếc lều', long='cạnh dài', shadow='bóng', board='tấm ván', cloth='tấm vải', gap='khe hở',
        ball='quả bóng', hat='cái nón', tip='đỉnh nón không có sào', top='gai thẳng đứng: hợp mọi lối',
        road=[('Cái bàn chải', 'thẳng đứng chưa vuông góc'), ('Hai sợi chỉ', 'hai điều kiện, một đường'), ('Một công thức', 'ba con số, một cây sào'),
              ('Độ dài', 'bằng diện tích mảnh'), ('Tấm ván', 'khe hở nhỏ đi nhanh hơn'), ('Cái mũi', 'đỉnh nhọn không có sào')],
        titles=['Hai chiếc lều nhìn từ bên cạnh, mỗi chiếc bảy cái gai: bên trái là Oliver và chiếc lều có gai đều dựng thẳng đứng, bên phải là chiếc lều có gai vuông góc với vải và một bà của Hội những người yêu nhím',
                'Bên trái là chiếc lều với hai mũi tên dọc hai sợi chỉ ở lỗ thủng và cây sào xanh lá (2; 2; 1), bên phải là sợi v = 2 nhìn từ bên cạnh, cây sào xanh lá vuông góc với mũi tên còn cây sào thẳng đứng thì không',
                'Chiếc lều với ba mảnh ván ở (0; 0), (1; 2) và (2; 2) và cây sào xanh lá trên mỗi mảnh: hai cạnh của ván là hai mũi tên dọc sợi chỉ, chỗ càng dốc thì sào càng dài',
                'Ba mảnh được đặt nằm phẳng với diện tích 1, 2,45 và 3, bên cạnh mỗi mảnh là cây sào dài đúng bằng con số ấy',
                'Sợi v = 2 nhìn từ bên cạnh ở gần lỗ thủng cùng với tấm ván: đi một bước dài 1 thì khe hở là 0,5, đi nửa bước thì khe hở là 0,125',
                'Bên trái là quả bóng với những cái gai đều chỉ ra xa tâm, bên phải là cái nón nhọn với bốn mũi tên chạy từ đỉnh xuống',
                'Sáu ô: cái bàn chải, hai sợi chỉ, một công thức, độ dài, tấm ván, cái mũi']),
}


def pair(v, num):
    return '(' + ('; ' if num(.5) == '0,5' else ', ').join(num(float(x)) for x in v) + ')'


def right_angle(s, x, y, a, b, k=11):
    """A small square at (x, y) between the directions a and b on the sheet."""
    a, b = (tuple(c / hypot(*d) * k for c in d) for d in (a, b))
    s.curve([(x + a[0], y + a[1]), (x + a[0] + b[0], y + a[1] + b[1]), (x + b[0], y + b[1])], INK, 1.5)


def brushes(t, num):
    s = Sheet(700, 300)
    ground, k = 262, 38
    for x0, name, square in ((205, 'brush', False), (495, 'hog', True)):
        s.text(x0, 26, t[name], bold=True)
        s.poly([(x0 + k * u, ground - k * (4.5 - u * u / 2)) for u in steps(-3, 3, 40)], SAND, INK, 2)
        for u in (-2.5, -1.8, -1, 0, 1, 1.8, 2.5):
            x, y = x0 + k * u, ground - k * (4.5 - u * u / 2)
            n = (u, 1) if square else (0, 1)
            s.line(x, y, x + 30 * n[0] / hypot(*n), y - 30 * n[1] / hypot(*n), GREEN, 5)
    s.line(20, ground, 680, ground, INK, 2)
    s.add(kit.person('oliver', 48, ground, .9), kit.person(('clara', dict(coat='#8a5a7a', hair='#dcdcdc')), 654, ground, .9, -1))
    return s


def two(t, num):
    s = Sheet(700, 400)
    s.text(175, 24, t['tent'], bold=True), s.text(500, 24, t['side'], bold=True)
    p = RoundTent(s, 160, 282, 47, 72)
    p.skin(), p.threads((2,), 3), p.outline()
    hole = tent(*HOLE)
    a, b = arrows(*HOLE)
    for way, name, dx in ((a, 'u', -8), (b, 'v', 9)):
        tip = add(hole, way, .5)
        p.arrow(hole, tip, INK, 3, 12), small(s, p(*tip)[0] + dx, p(*tip)[1] + 20, 'r', name)
    p.arrow(hole, add(hole, cross(a, b), .5), GREEN, 5, 15)
    x, y = p(*add(hole, cross(a, b), .5))
    s.text(x + 4, y - 12, pair(cross(a, b), num), GREEN, bold=True)
    p.dot(hole, INK, 6)
    q = s.plane(405, 262, 52, (0, 4), (-2, 3), names=('u', t['high']), num=num)
    s.curve([q(u, 2.5 - u * u / 2) for u in steps(0, 2.95, 50)], ORANGE, 3)
    s.arrow(*q(2, .5), *q(3, -1.5), INK, 3.5, head=13)
    s.arrow(*q(2, .5), *q(2, 1.5), GREY, 4, head=13), s.arrow(*q(2, .5), *q(4, 1.5), GREEN, 5, head=15)
    right_angle(s, *q(2, .5), (1, 2), (2, -1), 14)
    s.text(q(2, 1.5)[0] - 2, q(2, 1.5)[1] - 9, t['upright'], GREY, at='start', size=15), s.text(q(4, 1.5)[0] + 7, q(4, 1.5)[1] + 4, t['square'], GREEN, at='start', size=15, bold=True)
    s.dot(*q(2, .5), INK, 6)
    return s


def three(t, num):
    s = Sheet(700, 420)
    p = RoundTent(s, 270, 304, 62, 110)
    p.skin(), p.threads((-2, -1, 0, 1, 2), 1.1), p.outline()
    for place in PLACES:
        a, b = arrows(*place)
        at, n = tent(*place), cross(a, b)
        corners = [add(add(at, a, i * .5), b, j * .5) for i, j in ((0, 0), (.5, 0), (.5, .5), (0, .5))]
        s.poly([p(*c) for c in corners], ORANGE, INK, 1.5, .55)
        p.arrow(at, corners[1], INK, 3, 11), p.arrow(at, corners[3], INK, 3, 11)
        p.arrow(at, add(at, n, .5), GREEN, 5, 14), p.dot(at, INK, 4)
        x, y = p(*add(at, n, .5))
        s.text(x + 14 if place == (0, 0) else 520, y + 4, t['pole'] + ' ' + pair(n, num), GREEN, at='start', size=15, bold=True)
        if place != (0, 0):
            s.line(x + 6, y, 512, y, GREEN, 1.2, '3 4')
    return s


def flat(t, num):
    s = Sheet(700, 290)
    k, base = 54, 205
    for x0, place in zip((50, 215, 430), PLACES, strict=True):
        a, b = arrows(*place)
        long, shadow = hypot(*a), dot(a, b) / hypot(*a)
        size = hypot(*cross(a, b))
        high = size / long
        y = base
        s.poly([(x0, y), (x0 + k * long, y), (x0 + k * (long + shadow), y - k * high), (x0 + k * shadow, y - k * high)], ORANGE, INK, 2, .4)
        s.line(x0 + k * shadow, y - k * high, x0 + k * shadow, y, GREY, 1.5, '5 4')
        s.text(x0 + k * (long + shadow) / 2, 26, t['at'] + ' ' + pair(place, num), bold=True)
        s.text(x0 + k * (long + shadow) / 2, y + 24, t['piece'] + ' ' + num(size, 0 if size in (1, 3) else 2), size=15)
        s.arrow(x0, y + 44, x0 + k * size, y + 44, GREEN, 5, head=14)
        s.text(x0 + k * size / 2, y + 68, t['pole'] + ' ' + num(size, 0 if size in (1, 3) else 2), GREEN, size=15, bold=True)
    return s


def plank(t, num):
    s = Sheet(700, 400)
    k = 128

    def q(u, h):
        return 130 + k * (u - .7), 290 - k * h / 2 - 90
    for u in (1, 2, 3):
        s.line(*q(u, -2.3), *q(u, 2.4), '#e4e0d6', 1), s.text(q(u, 0)[0], 388, 'u = ' + num(u), GREY, size=14)
    for h in (-2, -1, 0, 1, 2):
        s.line(*q(.7, h), *q(3.3, h), '#e4e0d6', 1), s.text(q(.7, h)[0] - 10, q(.7, h)[1] + 5, num(h), GREY, at='end', size=14)
    s.text(q(.7, 2.4)[0], 24, t['high'], size=15)
    s.curve([q(u, 2.5 - u * u / 2) for u in steps(.7, 3.1, 60)], ORANGE, 4)
    s.line(*q(1, 2.5), *q(3.2, -1.9), INK, 3)
    for step in (.5, 1):
        u = 2 + step
        s.line(*q(u, .5 - 2 * step), *q(u, 2.5 - u * u / 2), BLUE, 5)
        s.text(q(u, 0)[0] + 12, q(u, .5 - 2 * step)[1] - 8, t['gap'] + ' ' + num(step * step / 2, 3 if step < 1 else 1), BLUE, at='start', size=15, bold=True)
    s.dot(*q(2, .5), INK, 7)
    s.text(q(1.33, 0)[0], q(0, 1.84)[1] - 14, t['board'], at='start', size=15), s.text(q(1, 0)[0], q(0, 1.45)[1] + 18, t['cloth'], ORANGE, size=15, bold=True)
    return s


def ball_hat(t, num):
    s = Sheet(700, 360)
    s.text(190, 24, t['ball'], bold=True), s.text(520, 24, t['hat'], bold=True)
    p = Space(s, 190, 212, 52, 28, 22)
    spines = [(0, 0)] + [(phi, th) for phi in (pi / 5, 2 * pi / 5, 3 * pi / 5) for th in steps(0, 2 * pi, 10)[:-1]]
    spines = [(ball(*q), tuple(1.38 * c for c in ball(*q))) for q in spines]
    for a, b in spines:
        if dot(a, p.eye) < 0:
            p.line(a, b, GREEN, 3)
    p.cloth(ball, steps(0, pi, 12), steps(0, 2 * pi, 24), LINEN, edge=GREY, width=.4)
    s.ring(190, 212, 104, colour=INK, width=2, dash='')
    for a, b in spines:
        if dot(a, p.eye) >= 0:
            p.line(a, b, GREEN, 4), p.dot(a, INK, 2.5)
    s.text(190, 54, t['top'], GREEN, size=15)
    h = Space(s, 520, 282, 80, 45, 12)
    h.cloth(lambda r, th: (r * cos(th), r * sin(th), 2 - r), steps(0, 2, 6), steps(0, 2 * pi, 32), LINEN, edge='none', width=0)
    seen = [th for th in steps(0, 2 * pi, 720) if cos(th) * h.eye[0] + sin(th) * h.eye[1] + h.eye[2] > 0]
    start = next(i for i, th in enumerate(seen) if seen[i - 1] != th and (th - seen[i - 1]) % (2 * pi) > .1)
    rim = [(2 * cos(th), 2 * sin(th), 0) for th in seen[start:] + seen[:start]]
    h.curve([(0, 0, 2)] + rim + [(0, 0, 2)], INK, 2)
    for way in HAT_WAYS:
        hidden = way[0] * h.eye[0] + way[1] * h.eye[1] + h.eye[2] < 0
        if hidden:
            h.line((0, 0, 2), add((0, 0, 2), way, .93), INK, 3, '6 5')
            h.arrow(add((0, 0, 2), way, .9), add((0, 0, 2), way), INK, 3, 12)
        else:
            h.arrow((0, 0, 2), add((0, 0, 2), way), INK, 3.5, 12)
    h.dot((0, 0, 2), ORANGE, 8)
    s.text(520, h(0, 0, 2)[1] - 22, t['tip'], ORANGE, size=15, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((brushes, two, three, flat, plank, ball_hat, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
