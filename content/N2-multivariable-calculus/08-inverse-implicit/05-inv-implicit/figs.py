"""The eight pictures of N2 8.5, calculated from the ball, the plane and the rod of a locomotive."""
from math import cos, pi, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import SIX, others, piston, ring

GREEN = '#398d76'
TEXT = {
    'en': dict(
        semi=', ', axes=('east', 'north', 'up'), side='seen from the side', above='seen from above', fly='the fly', once='east 1.1: once', twice='north 1.9: twice', never='north 2.1: never',
        guides=('East leads: s = 0.1', 'North leads: k = 0.1'), follow=(('k', 'l'), ('s', 'l')), sq='squares', sm='sum', meet='one step obeys both', none='no step obeys both', k='north', l='up', s='east',
        place='place', reading='readings', rows=['east', 'squares', 'sum'], go='read off', back='go back: near here one place only', cannot='cannot lead', big='largest', small='smallest',
        pist='piston', wheel='wheel', top=['The piston goes back:', 'the wheel turns one way.'], dead=['Dead point: the same step', 'fits two turns.'], seen=['a ring', 'one point', 'nothing'], sizes=['square of the radius 6', 'square of the radius 16/3', 'square of the radius 4'], plane='plane',
        cards=['East leads', 'North leads', 'Up leads'], det='determinant', res=['the others follow', 'no promise', 'the others follow'],
        titles=['Left a ball with a small ring and a fly on it, right the ring seen from above as a flattened circle with the fly at (1, 2)',
                'A frame round the fly with a bent piece of the ring. An upright line meets it once, a level line meets it twice, a higher one never',
                'Two systems of axes. On the left two lines cross in one point, on the right two lines are parallel',
                'A box with a place, an arrow to a box with the three readings 1, 6, 4, and an arrow back',
                'The ring as a circle with six marked places. At each of them one of the three numbers cannot lead',
                'Two wheels with rod and piston. Above the pin stands at the top, below pin, axle and rod lie in one line',
                'Three balls and a plane seen from the side: cut, touched, missed',
                'Three tables of slopes with one covered column each, and the determinant of the rest']),
    'vi': dict(
        semi='; ', axes=('đông', 'bắc', 'cao'), side='nhìn từ bên cạnh', above='nhìn từ trên xuống', fly='con ruồi', once='đông 1,1: một lần', twice='bắc 1,9: hai lần', never='bắc 2,1: không gặp',
        guides=('phía đông dẫn đường: s = 0,1', 'phía bắc dẫn đường: k = 0,1'), follow=(('k', 'l'), ('s', 'l')), sq='bình phương', sm='tổng', meet='một bước thỏa mãn cả hai', none='không bước nào thỏa mãn cả hai', k='bắc', l='cao', s='đông',
        place='chỗ', reading='ba số đọc', rows=['đông', 'bình phương', 'tổng'], go='đọc', back='quay về: quanh đây chỉ một chỗ', cannot='không dẫn đường được', big='lớn nhất', small='nhỏ nhất',
        pist='pít-tông', wheel='bánh xe', top=['Pít-tông lùi lại:', 'bánh xe chỉ có một cách quay.'], dead=['Điểm chết: cùng đoạn lùi ấy', 'có hai cách quay.'], seen=['một cái vòng', 'một điểm', 'không gặp'], sizes=['bình phương bán kính 6', 'bình phương bán kính 16/3', 'bình phương bán kính 4'], plane='mặt phẳng',
        cards=['phía đông dẫn đường', 'phía bắc dẫn đường', 'độ cao dẫn đường'], det='định thức', res=['hai số kia đi theo', 'không hứa gì', 'hai số kia đi theo'],
        titles=['Bên trái quả cầu với cái vòng nhỏ và con ruồi, bên phải cái vòng nhìn từ trên xuống thành một đường tròn dẹt, con ruồi ở (1; 2)',
                'Cái khung quanh con ruồi với một mẩu vòng cong. Một đường thẳng đứng gặp nó một lần, một đường nằm ngang gặp nó hai lần, một đường cao hơn không gặp',
                'Hai hệ trục. Bên trái hai đường thẳng cắt nhau tại một điểm, bên phải hai đường thẳng song song',
                'Ô ghi một chỗ, mũi tên sang ô ghi ba số đọc 1, 6, 4, và một mũi tên quay về',
                'Cái vòng vẽ thành đường tròn với sáu chỗ đánh dấu. Ở mỗi chỗ có một số không dẫn đường được',
                'Hai bánh xe với thanh truyền và pít-tông. Ở trên chốt đứng trên cùng, ở dưới chốt, trục và thanh truyền thẳng hàng',
                'Ba quả cầu và một mặt phẳng nhìn từ bên cạnh: cắt, chạm, không tới',
                'Ba bảng độ dốc, mỗi bảng che một cột, và định thức của phần còn lại']),
}
EYE = (.85, .2, .45)


def view(x0, y0, unit):
    """A picture of space from far away, from the direction EYE."""
    n = sqrt(sum(v * v for v in EYE))
    d = [v / n for v in EYE]
    m = sqrt(d[0] ** 2 + d[1] ** 2)
    right = (-d[1] / m, d[0] / m, 0)
    up = (-d[2] * d[0] / m, -d[2] * d[1] / m, m)

    def q(x, y, z):
        return x0 + unit * (x * right[0] + y * right[1]), y0 - unit * (x * up[0] + y * up[1] + z * up[2])
    return q


def fly(s, x, y, size=1.):
    """A small fly."""
    k = size
    s.path(f'M{x} {y}q{-15 * k} {-13 * k} {-17 * k} {-2 * k}q{5 * k} {7 * k} {17 * k} {2 * k}M{x} {y}q{15 * k} {-13 * k} {17 * k} {-2 * k}q{-5 * k} {7 * k} {-17 * k} {2 * k}', PALE, INK, 1.2)
    s.ring(x, y, 4 * k, 7 * k, INK, 1.5, '')
    s.dot(x, y, INK, 4.4 * k)


def trip(a, n=160):
    return [ring(2 * pi * i / n) for i in range(n + 1)] if a is None else a


def ball(t, num):
    s = Sheet(700, 392)
    q = view(160, 210, 56)
    s.poly([(160 + 56 * sqrt(6) * cos(k * pi / 60), 210 + 56 * sqrt(6) * sin(k * pi / 60)) for k in range(120)], SAND, INK, 2, .8)
    s.poly([q(*p) for p in trip(None)], BLUE, 'none', 0, .18)
    for v, word, dx, dy, at in (((3.6, 0, 0), t['axes'][0], -4, 20, 'middle'), ((0, 2.95, 0), t['axes'][1], 0, 24, 'middle'), ((0, 0, 3.25), t['axes'][2], 12, 4, 'start')):
        s.line(*q(0, 0, 0), *q(*(c * sqrt(6) / max(v) for c in v)), GREY, 1.5, '4 4')
        s.arrow(*q(*(c * sqrt(6) / max(v) for c in v)), *q(*v), GREY, 2)
        s.text(q(*v)[0] + dx, q(*v)[1] + dy, word, at=at, size=15)
    s.curve([q(*p) for p in trip(None)], BLUE, 4)
    fly(s, *q(1, 2, 1))
    x, y = q(1, 2, 1)
    s.line(x + 12, y - 12, 302, 92, GREY, 1.2)
    s.text(300, 84, f'(1{t["semi"]}2{t["semi"]}1)', size=15, bold=True)
    p = s.plane(400, 332, 88, (0, 3), (0, 3), num=num, names=('', t['axes'][1]))
    s.text(p(3, 0)[0] - 4, p(3, 0)[1] + 42, t['axes'][0], size=15)
    s.poly([p(0, 0)] + [p(sqrt(6) * cos(a * pi / 120), sqrt(6) * sin(a * pi / 120)) for a in range(61)], SAND, 'none', 0, .8)
    s.curve([p(sqrt(6) * cos(a * pi / 120), sqrt(6) * sin(a * pi / 120)) for a in range(61)], INK, 2)
    s.curve([p(x, y) for x, y, _ in trip(None)], BLUE, 4)
    fly(s, *p(1, 2))
    s.text(p(1, 2)[0] - 30, p(1, 2)[1] + 8, f'(1{t["semi"]}2)', size=15, bold=True, at='end')
    s.text(160, 26, t['side'], bold=True)
    s.text(540, 26, t['above'], bold=True)
    return s


def frame(t, num):
    s = Sheet(700, 372)
    u, x0, y0 = 460, 56, 316

    def q(x, y):
        return x0 + (x - .5) * u, y0 - (y - 1.6) * u
    s.rect(*q(.5, 2.2), 1. * u, .6 * u, '#fff', INK, 3)
    for v in (.5, 1, 1.5):
        s.text(q(v, 1.6)[0], y0 + 20, num(v, 1 if v != 1 else 0), GREY, size=13)
    for v in (1.6, 1.8, 2, 2.2):
        s.text(x0 - 8, q(.5, v)[1] + 5, num(v, 1 if v != 2 else 0), GREY, size=13, at='end')
    pts = [ring(a * pi / 200) for a in range(-100, 101)]
    pts = [(x, y) for x, y, _ in pts if y > 1.6 and .5 < x < 1.5]
    s.line(*q(1.1, 1.6), *q(1.1, 2.2), ORANGE, 2.5, '7 5')
    s.line(*q(.5, 1.9), *q(1.5, 1.9), GREEN, 2.5, '7 5')
    s.line(*q(.5, 2.1), *q(1.5, 2.1), GREY, 2.5, '7 5')
    s.curve([q(*a) for a in pts], BLUE, 4)
    s.dot(*q(1.1, others(1.1)[0]), ORANGE, 7)
    for x in others(1.9):
        s.dot(*q(x, 1.9), GREEN, 7)
    fly(s, *q(1, 2), 1.1)
    x = q(1.5, 2)[0] + 12
    s.text(x, q(1.5, 2.1)[1] + 5, t['never'], INK, at='start', size=15, bold=True)
    s.text(x, q(1.5, 1.9)[1] + 5, t['twice'], GREEN, at='start', size=15, bold=True)
    s.text(q(1.1, 1.6)[0] + 20, y0 + 42, t['once'], ORANGE, size=15, bold=True)
    return s


def steps(t, num):
    s = Sheet(700, 384)
    u = 620
    for i, x0 in enumerate((180, 530)):
        y0 = 176

        def q(a, b, x0=x0, y0=y0):
            return x0 + a * u, y0 - b * u
        s.text(x0, 24, t['guides'][i], bold=True)
        s.arrow(*q(-.22, 0), *q(.225, 0), GREY, 2)
        s.arrow(*q(0, -.23), *q(0, .2), GREY, 2)
        for v in (-.2, -.1, .1, .2):
            s.line(*q(v, -.006), *q(v, .006), GREY, 2)
            s.text(q(v, 0)[0] - (16 if v < 0 else 0), q(v, 0)[1] + (19 if v < 0 else -10), num(v, 1), GREY, size=13)
        for v in (-.2, -.1, .1):
            s.line(*q(-.006, v), *q(.006, v), GREY, 2)
            s.text(q(0, v)[0] + (10 if v > -.15 else -10), q(0, v)[1] + 5, num(v, 1), GREY, size=13, at='start' if v > -.15 else 'end')
        s.text(*q(.225, .03), t['follow'][i][0], italic=True)
        s.text(q(0, 0)[0] - 14, q(0, .19)[1], t['follow'][i][1], italic=True)
        if i == 0:
            s.line(*q(-.1, .1), *q(.065, -.23), BLUE, 3.5)
            s.line(*q(-.2, .1), *q(.13, -.23), ORANGE, 3.5)
            s.dot(*q(0, -.1), INK, 7)
            s.text(q(-.2, .1)[0], q(0, .1)[1] - 10, t['sm'], ORANGE, bold=True, size=15)
            s.text(q(.05, 0)[0] - 60, q(0, -.23)[1] + 16, t['sq'], BLUE, bold=True, size=15, at='end')
        else:
            s.line(*q(-.22, .02), *q(.03, -.23), BLUE, 3.5)
            s.line(*q(-.2, .1), *q(.13, -.23), ORANGE, 3.5)
            s.text(q(-.2, .1)[0], q(0, .1)[1] - 10, t['sm'], ORANGE, bold=True, size=15)
            s.text(q(-.03, 0)[0] - 22, q(0, -.23)[1] + 16, t['sq'], BLUE, bold=True, size=15, at='end')
        s.text(x0, 366, t['none'] if i else t['meet'], bold=True, size=15)
    return s


def machine(t, num):
    s = Sheet(700, 262)
    s.text(115, 34, t['place'], bold=True)
    s.text(530, 34, t['reading'], bold=True)
    for i, (a, b) in enumerate(zip(t['axes'], (1, 2, 1), strict=True)):
        s.rect(40, 50 + 52 * i, 150, 52, '#fff', INK, 2)
        s.text(56, 82 + 52 * i, a, at='start')
        s.text(168, 82 + 52 * i, str(b), at='end', bold=True)
    for i, (a, b) in enumerate(zip(t['rows'], (1, 6, 4), strict=True)):
        s.rect(440, 50 + 52 * i, 180, 52, '#fff' if i == 0 else PALE, INK, 2)
        s.text(456, 82 + 52 * i, a, at='start')
        s.text(598, 82 + 52 * i, str(b), at='end', bold=True)
    s.arrow(204, 98, 426, 98, BLUE, 4, head=15)
    s.text(315, 84, t['go'], BLUE, bold=True)
    s.arrow(426, 152, 204, 152, ORANGE, 4, head=15)
    words = t['back'].split(': ')
    s.text(315, 180, words[0] + ':', ORANGE, bold=True)
    s.text(315, 202, words[1], ORANGE, bold=True, size=15)
    s.text(530, 236, 'x² + y² + z² = 6,   x + y + z = 4', size=15)
    return s


def six(t, num):
    s = Sheet(700, 430)
    x0, y0, r = 350, 215, 128
    s.ring(x0, y0, r, None, BLUE, 5, '')
    names = dict(x=t['axes'][0], y=t['axes'][1], z=t['axes'][2])
    semi = t['semi']
    order = [0, 5, 4, 3, 2, 1]
    for k, i in enumerate(order):
        p, who = SIX[i]
        a = pi / 2 - k * pi / 3
        x, y = x0 + r * cos(a), y0 - r * sin(a)
        s.dot(x, y, ORANGE, 8)
        at = 'middle' if abs(cos(a)) < .1 else ('start' if cos(a) > 0 else 'end')
        dx = 0 if at == 'middle' else 20 if at == 'start' else -20
        dy = -42 if k == 0 else 30 if k == 3 else -6 if sin(a) > 0 else 4
        val = p['xyz'.index(who)]
        s.text(x + dx, y + dy, f'({semi.join(str(v) for v in p)})', at=at, size=15)
        s.text(x + dx, y + dy + 22, f'{names[who]} {val}: {t["big"] if val == 2 else t["small"]}', ORANGE, at=at, size=15, bold=True)
    fly(s, x0, y0 - r + .1, 1.1)
    s.text(x0, y0 + 6, t['cannot'], ORANGE, bold=True)
    return s


def engine(t, num):
    s = Sheet(700, 436)
    u = 84
    for row, y0 in enumerate((116, 322)):
        x0 = 130

        def q(x, y, y0=y0):
            return x0 + x * u, y0 - y * u
        s.ring(x0, y0, u, None, INK, 3, '')
        s.line(*q(-1.25, 0), *q(5.6, 0), GREY, 1.5, '5 5')
        now = pi / 2 if row == 0 else 0.
        later = [pi / 2 + .42] if row == 0 else [.7, -.7]
        for a in later:
            s.line(*q(cos(a), sin(a)), *q(piston(a), 0), ORANGE, 2.5, '7 5')
            s.dot(*q(cos(a), sin(a)), ORANGE, 7)
            s.arc(*q(0, 0), u + 13, min(now, a) * 180 / pi, max(now, a) * 180 / pi, ORANGE, 3)
        w = piston(later[0])
        s.rect(q(w, 0)[0], y0 - 17, 44, 34, 'none', ORANGE, 2)
        s.line(*q(0, 0), *q(cos(now), sin(now)), INK, 3)
        s.line(*q(cos(now), sin(now)), *q(piston(now), 0), BLUE, 5)
        s.dot(*q(cos(now), sin(now)), BLUE, 8)
        s.dot(*q(0, 0), INK, 5)
        s.rect(q(piston(now), 0)[0], y0 - 17, 44, 34, '#fff', None)
        s.rect(q(piston(now), 0)[0], y0 - 17, 44, 34, BLUE, INK, 2, 0, .35)
        for i, word in enumerate(t['dead'] if row else t['top']):
            s.text(440, y0 - 74 + 22 * i, word, INK if i == 0 else ORANGE, bold=True, at='start', size=15)
        s.text(q(piston(now), 0)[0] + 22, y0 + 38, t['pist'], BLUE, size=15)
    s.text(130, 226, t['wheel'], size=15)
    return s


def touch(t, num):
    s = Sheet(700, 296)
    d = 4 / sqrt(3)
    u = 36
    for i, (sq, x0) in enumerate(((6, 120), (16 / 3, 350), (4, 580))):
        y0 = 150
        r = sqrt(sq)
        s.ring(x0, y0, r * u, None, INK, 2.5, '')
        s.dot(x0, y0, INK, 3.5)
        h = y0 - d * u
        s.line(x0 - 100, h, x0 + 100, h, BLUE, 3.5)
        if i == 0:
            a = sqrt(2 / 3) * u
            s.line(x0 - a, h, x0 + a, h, ORANGE, 6)
            s.dot(x0 - a, h, ORANGE, 6)
            s.dot(x0 + a, h, ORANGE, 6)
        if i == 1:
            s.dot(x0, h, ORANGE, 7)
        s.text(x0, 28, t['seen'][i], ORANGE if i < 2 else INK, bold=True)
        s.text(x0, 276, t['sizes'][i], size=15)
    s.text(18, 150 - d * u - 10, t['plane'], BLUE, size=14, at='start')
    return s


def chart(t, num):
    s = Sheet(700, 268)
    for i, x0 in enumerate((20, 250, 480)):
        good = i != 1
        s.rect(x0, 10, 200, 248, '#fff', BLUE if good else ORANGE, 2, 10)
        s.text(x0 + 100, 38, t['cards'][i], bold=True)
        cols = [(2, 1), (4, 1), (2, 1)]
        for j, col in enumerate(cols):
            x = x0 + 25 + 50 * j
            if j == i:
                s.rect(x + 2, 88, 46, 86, GREY, None, 0, 8, .55)
            else:
                s.rect(x + 2, 88, 46, 86, BLUE if good else ORANGE, None, 0, 8, .14)
                for k, v in enumerate(col):
                    s.text(x + 25, 118 + 42 * k, str(v), size=18, bold=True)
            s.text(x + 25, 78, t['axes'][j], size=14)
        s.text(x0 + 100, 206, f'{t["det"]} {num((2, 0, -2)[i], 0)}', size=15)
        s.text(x0 + 100, 234, t['res'][i], BLUE if good else ORANGE, bold=True, size=15)
    return s


def draw(lang, t, num):
    for i, picture in enumerate((ball, frame, steps, machine, six, engine, touch, chart)):
        picture(t, num).save(f'{i + 1:02}', lang, t['titles'][i])


both(draw, TEXT)
