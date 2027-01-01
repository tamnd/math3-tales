"""The eight pictures of D11 10.3, drawn from the five nails and the walk in sums.py."""
import os
import sys
from math import atan2, cos, pi, radians, sin

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import cat, person
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import BELLS, EDGE, START, run, sides
from wall import HADRISK, LOOP, Wall

TEXT = {
    'en': dict(
        front='front end', back='back end', left='left', right='right', turn='round',
        swap=['before the bell', 'the bell rings', 'after the bell'], counts='left: {} and {}', silent='silent',
        steps=[('At the edge', 'F is silent'), ('Left and right', 'the string has a front'), ('A bell rings', 'two and two stays'), ('One direction', 'has one nail'), ('One nail', 'has one direction'), ('All directions', 'all nails')],
        titles=['A board from above with five nails and bells. A straight string lies against F. Alice holds its front end, with the cat behind her, and Oliver its back end. Hadrisk stands beside them',
                'The board with four strings along its edge: through A and B, B and C, C and E, E and A. F is inside',
                'Three boards. The string lies on F, then on F and B, then on B. The left side is shaded, with A and E in it each time',
                'Three boards. The string lies on B, then on B and E, then on E. The left side is shaded, with A and E in it before and A and B after',
                'The board with five parallel strings, one through each nail, and the numbers 0 to 4 at their ends',
                'The board with five strings through C in five directions, and the numbers 4, 3, 2, 1, 0 at their front ends',
                'Six boards with the positions 1 to 6. The string lies on F, B, E, F, C and A, and each time two nails are on its shaded left side',
                'Six boxes joined by arrows: at the edge, left and right, a bell rings, one direction, one nail, all directions']),
    'vi': dict(
        front='đầu trước', back='đầu sau', left='trái', right='phải', turn='quanh',
        swap=['trước khi chuông kêu', 'chuông kêu', 'sau khi chuông kêu'], counts='bên trái: {} và {}', silent='im lặng',
        steps=[('Ở mép ngoài', 'F im lặng'), ('Trái và phải', 'dây có đầu trước'), ('Chuông kêu', 'vẫn hai trái, hai phải'), ('Mỗi hướng', 'có một cây đinh'), ('Mỗi cây đinh', 'có một hướng'), ('Mọi hướng', 'mọi cây đinh')],
        titles=['Tấm ván nhìn từ trên xuống, có năm cây đinh và năm quả chuông. Một sợi dây thẳng tựa vào F. Alice cầm đầu trước, sau lưng cô là con mèo, Oliver cầm đầu sau. Bà Hadrisk đứng bên cạnh',
                'Tấm ván có bốn sợi dây dọc theo mép ngoài: qua A và B, B và C, C và E, E và A. F ở bên trong',
                'Ba tấm ván. Dây tựa vào F, rồi vào cả F và B, rồi vào B. Phía bên trái được tô màu, lần nào cũng có A và E',
                'Ba tấm ván. Dây tựa vào B, rồi vào cả B và E, rồi vào E. Phía bên trái được tô màu, lúc đầu có A và E, lúc sau có A và B',
                'Tấm ván có năm sợi dây song song, mỗi sợi qua một cây đinh, đầu dây ghi các số từ 0 đến 4',
                'Tấm ván có năm sợi dây qua C theo năm hướng, đầu trước ghi các số 4, 3, 2, 1, 0',
                'Sáu tấm ván với các vị trí từ 1 đến 6. Dây tựa vào F, B, E, F, C và A, lần nào phía bên trái tô màu cũng có hai cây đinh',
                'Sáu ô nối bằng mũi tên: ở mép ngoài, trái và phải, chuông kêu, mỗi hướng, mỗi cây đinh, mọi hướng']),
}
BOX = (-.7, 9.7, -.7, 6.7)
AT = dict(A=(0, -11), B=(18, 5), C=(-3, -11), E=(-16, 5), F=(18, 5))


def toward(degree):
    return cos(radians(degree)), sin(radians(degree))


def shade(s, w, p, u):
    """The part of the board to the left of the line through p in the direction u."""
    corners = [(BOX[0], BOX[2]), (BOX[1], BOX[2]), (BOX[1], BOX[3]), (BOX[0], BOX[3])]
    side = [u[0] * (y - p[1]) - u[1] * (x - p[0]) for x, y in corners]
    points = []
    for k in range(4):
        a, b, da, db = corners[k], corners[(k + 1) % 4], side[k], side[(k + 1) % 4]
        if da >= 0:
            points.append(a)
        if da * db < 0:
            f = da / (da - db)
            points.append((a[0] + f * (b[0] - a[0]), a[1] + f * (b[1] - a[1])))
    s.poly([w(q) for q in points], fill=BLUE, opacity=.13)


def string(s, w, name, u, colour=LOOP, width=3.5, head=True, dash=''):
    """The whole string through the nail, with a head at its front end."""
    p = BELLS[name] if isinstance(name, str) else name
    ends = w.through(p, (p[0] + u[0], p[1] + u[1]), colour, width, dash)
    (x1, y1), (x2, y2) = w(ends[0]), w(ends[1])
    if head:
        s.arrow(x1, y1, x2, y2, colour, width)
    return ends


def scene(t, num):
    s = Sheet(700, 492)
    w = Wall(s, 150, 330, 34)
    for n in BELLS:
        x, y = w(n)
        s.path(f'M{x + 5} {y + 20}Q{x + 7} {y + 6} {x + 13} {y + 6}Q{x + 19} {y + 6} {x + 21} {y + 20}z', '#e9c46a', INK, 1.3)
        s.dot(x + 13, y + 22, INK, 2)
    fx, fy = w('F')
    s.line(fx - 190 + 34, fy + 190 - 34, fx + 176, fy - 176, LOOP, 3.5)
    s.arrow(fx + 120, fy - 120, fx + 150, fy - 150, LOOP, 3.5)
    w.nails('ABCEF', shift=dict(F=(-16, -4), A=(0, -12), C=(0, -12), B=(-16, -4), E=(-16, 5)))
    s.add(person('alice', fx + 176 + 44.8, fy - 176 + 84.7, 1.15, -1, 20))
    s.add(cat(590, 142, .8, look=-1))
    s.add(person('oliver', fx - 156 - 42.8, fy + 156 + 96.4, 1.1, 1, 20))
    s.add(person(HADRISK, 610, 446, 1.3, -1, 30))
    s.text(fx + 120, fy - 182, t['front'], LOOP, 'end', 15)
    s.text(fx - 132, fy + 176, t['back'], LOOP, 'start', 15)
    for a in (72, 252):   # the sense of the turn
        points = [(fx + 74 * cos(radians(d)), fy - 74 * sin(radians(d))) for d in range(a - 24, a + 25, 4)]
        s.curve(points, GREY, 2.5)
        s.arrow(*points[-4], *points[-1], GREY, 2.5)
    return s


def edge(t, num):
    s = Sheet(700, 372)
    w = Wall(s, 116, 322, 46)
    for a, _, _, v, _n, _ in run(EDGE, BELLS, 4):
        w.through(BELLS[a], (BELLS[a][0] + v[0], BELLS[a][1] + v[1]), LOOP, 3)
    w.nails('ABCEF', shift=dict(A=(24, -10), B=(8, -18), C=(-16, -18), E=(8, 28), F=(0, -16)))
    x, y = w('F')
    s.text(x, y + 26, t['silent'], GREY, size=15)
    return s


def swap(t, old, new, degrees):
    s = Sheet(700, 262)
    at = atan2(BELLS[new][1] - BELLS[old][1], BELLS[new][0] - BELLS[old][0]) % pi
    for k in range(3):
        w = Wall(s, 30 + 233 * k, 176, 20)
        name, u = ((old, toward(degrees[0])), (old, (cos(at), sin(at))), (new, toward(degrees[1])))[k]
        if k != 1:
            shade(s, w, BELLS[name], u)
        string(s, w, name, u, width=3)
        w.nails('ABCEF', r=4.5, size=15, shift=AT | (dict(B=(-13, 14)) if new == 'E' and k == 2 else {}) | (dict(E=(17, 2)) if new == 'E' and k == 1 else {}))
        for n in ((old, new) if k == 1 else (name,)):
            s.ring(*w(n), 9, colour=ORANGE, width=2.5, dash='')
        s.dot(30 + 233 * k - 1, 22, BLUE, 11, k + 1)
        s.text(30 + 233 * k + 92, 26, t['swap'][k], size=15)
        if k != 1:
            s.text(30 + 233 * k + 92, 222, t['counts'].format(*sides(name, u, BELLS)[0]), BLUE, size=15)
    return s


def slide(t, num):
    s = Sheet(700, 372)
    w = Wall(s, 90, 322, 46)
    for n in BELLS:
        count = len(sides(n, START[1], BELLS)[0])
        ends = string(s, w, n, START[1], width=4.5 if count == 2 else 2, colour=LOOP if count == 2 else GREY)
        x, y = w(ends[1])
        if ends[1][0] > 9.6:
            s.text(x + 18, y + 8, count, LOOP if count == 2 else INK, size=18, bold=True)
        else:
            s.text(x + 16, y + 18, count, LOOP if count == 2 else INK, size=18, bold=True)
    w.nails('ABCEF', shift=dict(A=(18, 12), B=(18, 12), C=(18, 16), E=(18, 12), F=(18, 14)))
    return s


def half(t, num):
    s = Sheet(700, 400)
    w = Wall(s, 116, 340, 46)
    for d, where in ((90, (16, 20)), (154, (-16, 4)), (169, (-16, 4)), (184.5, (-16, 6)), (214, (-4, 22))):
        u = toward(d)
        count = len(sides('C', u, BELLS)[0])
        ends = string(s, w, 'C', u, width=4.5 if count == 2 else 2, colour=LOOP if count == 2 else GREY)
        x, y = w(ends[1])
        s.text(x + where[0], y + where[1], count, LOOP if count == 2 else INK, size=18, bold=True)
    w.nails('ABCEF', shift=dict(C=(17, 20), A=(16, -10), B=(0, 22), F=(6, 22)))
    return s


def six(t, num):
    s = Sheet(700, 400)
    way = run(START, BELLS, 6)
    for k, (name, u, here, v, _n, _) in enumerate(way):
        w = Wall(s, 30 + 233 * (k % 3), 164 + 196 * (k // 3), 20)
        a, b = (radians(45) if not k else atan2(u[1], u[0])) % (2 * pi), atan2(v[1], v[0]) % (2 * pi)
        m = a if not k else (a + b) / 2
        d = (cos(m), sin(m))
        assert sides(name, d, BELLS) == here
        shade(s, w, BELLS[name], d)
        string(s, w, name, d, width=3)
        w.nails('ABCEF', r=4.5, size=15, shift=AT | {2: dict(E=(17, 2), F=(14, 2)), 3: dict(F=(6, -13), E=(3, -10)), 4: dict(C=(-3, 20)), 5: dict(A=(4, -15), B=(15, 2))}.get(k, {}))
        s.ring(*w(name), 9, colour=ORANGE, width=2.5, dash='')
        s.dot(w.x0 - 1, w.y0 - 148, BLUE, 11, k + 1)
        s.text(w.x0 + 14, w.y0 - 143, t['turn'] + ' ' + name, at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['steps'])
    return s


def draw(lang, t, num):
    pictures = (scene, edge, lambda t, num: swap(t, 'F', 'B', (58, 86)), lambda t, num: swap(t, 'B', 'E', (88, 116)), slide, half, six, road)
    for k, picture in enumerate(pictures):
        picture(t, num).save(f'{k + 1:02d}', lang, t['titles'][k])


both(draw, TEXT)
