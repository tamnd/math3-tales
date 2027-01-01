"""The seven pictures of A2 9.7. Crosses, answers and steps come from sums.py."""
from math import cos, hypot, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import NUMBERS, STRETCH, SWAPPED, T, dot, run

TEXT = {
    'en': dict(
        goes='goes in', comes='comes out', inner='inner product', disc='the disc', stretch='after the stretch', turn='after the turn', first='first stretch, then turn', other='first turn, then stretch', step='step', start='start',
        times='times', arm='arm',
        road=[('Any machine', 'with or without a mark'), ('Machine, then partner', 'always positive'), ('The one positive root', 'the stretch P'), ('Equal lengths', 'nothing more to pull'), ('Stretch, then U', 'U: a turn or a mirror'), ('Two crosses', 'one in, one out')],
        titles=['Three crosses at right angles and below them their answers. Only the middle one is at a right angle again',
                'Three circles around one point. On each a blue and an orange dot, a quarter turn apart',
                'A disc, a long ellipse, and the same ellipse after a quarter turn, each with two rods at right angles',
                'Two ellipses at a right angle to each other, for the two orders of stretch and turn',
                'Four rows with a stretch, its inverse and the mean of both. The mean comes close to 1',
                'On the left a cross with two arms of length 1, on the right a cross with the lengths 3 and 1',
                'Six steps from any machine to the two crosses']),
    'vi': dict(
        goes='đi vào', comes='đi ra', inner='tích vô hướng', disc='cái đĩa', stretch='sau khi kéo giãn', turn='sau khi quay', first='kéo trước, quay sau', other='quay trước, kéo sau', step='bước', start='lúc đầu',
        times='gấp', arm='cánh',
        road=[('Máy bất kỳ', 'có dấu hay không'), ('Máy, rồi máy bạn', 'luôn không âm'), ('Một căn không âm', 'phép kéo giãn P'), ('Độ dài bằng nhau', 'không phải kéo nữa'), ('Kéo trước, U sau', 'U: quay hoặc gương'), ('Hai chữ thập', 'một vào, một ra')],
        titles=['Ba chữ thập vuông góc và bên dưới là câu trả lời. Chỉ cột giữa còn góc vuông',
                'Ba đường tròn cùng tâm. Trên mỗi đường có một chấm xanh và một chấm cam, cách nhau một góc vuông',
                'Một cái đĩa, một hình elip dài, và chính hình elip ấy sau khi quay góc vuông, cái nào cũng có hai thanh vuông góc',
                'Hai hình elip vuông góc với nhau, ứng với hai thứ tự của kéo giãn và quay',
                'Bốn hàng, mỗi hàng có một số kéo giãn, nghịch đảo của nó và trung bình của hai số. Trung bình tiến gần đến 1',
                'Bên trái là chữ thập có hai cánh dài 1, bên phải là chữ thập có hai cánh dài 3 và 1',
                'Sáu bước từ một cỗ máy bất kỳ đến hai chữ thập']),
}
ROOT = 2 ** .5


def oval(s, x, y, u, m, colour):
    points = [run(m, (cos(k * pi / 60), sin(k * pi / 60))) for k in range(121)]
    s.poly([(x + u * a, y - u * b) for a, b in points], PALE, colour, 2.5)


def crosses(t, num):
    s = Sheet(700, 420)
    s.text(20, 74, t['goes'], at='start', size=15, bold=True)
    s.text(20, 250, t['comes'], at='start', size=15, bold=True)
    for x, (u, v) in zip((220, 420, 605), (((2, 1), (-1, 2)), ((1, 1), (-1, 1)), ((1, 2), (-2, 1))), strict=True):
        for y, m, size in ((80, [[1, 0], [0, 1]], 56), (250, T, 32)):
            pair = [run(m, [c / hypot(*w) for c in w]) for w in (u, v)]
            for (a, b), colour in zip(pair, (BLUE, ORANGE), strict=True):
                s.arrow(x, y, x + size * a, y - size * b, colour, 4, '' if colour == BLUE else '8 4')
            s.dot(x, y, INK, 5)
        value = dot(run(T, u), run(T, v))
        s.text(x, 378, f"{t['inner']}:", size=14)
        s.text(x, 402, num(value), INK, size=17, bold=True)
    return s


def circles(t, num):
    s = Sheet(700, 430)
    p = s.plane(350, 300, 52, (-4, 4), (-2, 4), num=num)
    place = {(2, 1): (10, 20, 'start'), (-1, 2): (-8, -14, 'end'), (3, 3): (14, -8, 'start'), (-3, 3): (-12, -8, 'end'), (3, 0): (12, -10, 'start'), (0, 3): (12, -10, 'start')}
    for v in ((1, 0), (2, -1), (1, 1)):
        a, b = run(STRETCH, v), run(T, v)
        r = hypot(*a) * 52
        s.ring(*p(0, 0), r, r, '#d3ccbb', 2, '') if r < 150 else s.arc(*p(0, 0), r, 0 if r < 200 else 20, 180 if r < 200 else 160, '#d3ccbb', 2)
        for w, colour, dash in ((a, BLUE, ''), (b, ORANGE, '8 4')):
            s.arrow(*p(0, 0), *p(*w), colour, 3, dash)
            s.dot(*p(*w), colour, 6)
            dx, dy, side = place[w]
            s.text(p(*w)[0] + dx, p(*w)[1] + dy, f'({num(w[0])}, {num(w[1])})', colour, side, 15, True)
    return s


def disc(t, num):
    s = Sheet(700, 300)
    for x, m, word in ((90, [[1, 0], [0, 1]], t['disc']), (300, STRETCH, t['stretch']), (570, T, t['turn'])):
        y, u = 130, 38
        oval(s, x, y, u, m, GREY)
        for v, colour, dash in (((1 / ROOT, 1 / ROOT), BLUE, ''), ((1 / ROOT, -1 / ROOT), ORANGE, '6 3')):
            a, b = run(m, v)
            s.arrow(x, y, x + u * a, y - u * b, colour, 4, dash)
        s.dot(x, y, INK, 4)
        s.text(x, 276, word, size=15, bold=True)
    s.arrow(148, 130, 192, 130, INK, 2.5)
    s.arrow(408, 130, 458, 130, INK, 2.5)
    return s


def orders(t, num):
    s = Sheet(700, 300)
    for x, m, word in ((180, T, t['first']), (520, SWAPPED, t['other'])):
        y, u = 130, 38
        oval(s, x, y, u, m, GREY)
        a, b = run(m, (1, 0))
        s.arrow(x, y, x + u * a, y - u * b, BLUE, 4)
        s.dot(x, y, INK, 4)
        s.text(x + u * a, y - u * b - 20, f'({num(a)}, {num(b)})', BLUE, 'middle', 15, True)
        s.text(x, 276, word, size=15, bold=True)
    return s


def steps(t, num):
    s = Sheet(700, 330)
    x0, u = 120, 175
    s.line(x0 + u, 34, x0 + u, 292, GREY, 1.5, '4 5')
    for k, a in enumerate(NUMBERS[:4]):
        y, low = 50 + 72 * k, 1 / a
        s.text(18, y + 5, t['start'] if k == 0 else f"{t['step']} {k}", at='start', size=15, bold=True)
        s.line(x0, y, x0 + 3.1 * u, y, GREY, 1.5)
        if k < 3:
            s.line(x0 + u * float(low), y, x0 + u * float(a), y, INK, 4)
            m = float(a + low) / 2
            s.arrow(x0 + u * m, y + 6, x0 + u * m, y + 62, INK, 2)
        s.dot(x0 + u * float(low), y, ORANGE, 7 if k < 3 else 5)
        if k < 3:
            s.dot(x0 + u * float(a), y, BLUE, 7)
        else:
            s.ring(x0 + u * float(a), y, 9, 9, BLUE, 3, '')
        s.text(x0 + u * float(a) + 6, y - 14, num(round(float(a), 3)), BLUE, 'start', 15, True)
        s.text(x0 + u * float(low) - 6, y - 14, num(round(float(low), 3)), ORANGE, 'end', 15, True)
    s.text(x0 + u, 316, '1', size=15, bold=True)
    return s


def svd(t, num):
    s = Sheet(700, 320)
    y, u = 190, 56
    for x, arms in ((130, (((1, 1), 1), ((1, -1), 1))), (480, (((-1, 1), 3), ((1, 1), 1)))):
        for n, ((v, r), colour) in enumerate(zip(arms, (BLUE, ORANGE), strict=True), 1):
            a, b = v[0] * r / ROOT, v[1] * r / ROOT
            s.arrow(x, y, x + u * a, y - u * b, colour, 5, '' if n == 1 else '8 4')
            words = f"{t['arm']} {n}" if x < 300 else f"{t['arm']} {n}, {t['times']} {num(r)}"
            left = a < 0
            s.text(x + u * a + (-10 if left else 12), y - u * b + (4 if b > 0 else 14), words, colour, 'end' if left else 'start', 15, True)
        s.dot(x, y, INK, 5)
    s.arrow(250, y, 330, y, INK, 2.5)
    s.text(130, 296, t['goes'], size=15, bold=True)
    s.text(480, 296, t['comes'], size=15, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (crosses, circles, disc, orders, steps, svd, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
