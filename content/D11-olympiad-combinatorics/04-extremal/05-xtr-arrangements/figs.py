"""The pictures of D11 4.5: the hooks and the first way, the two repairs, the two ants, the coils, four hooks in one line, and the idea."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import BLUE as HOOKS
from sums import RED, crossings, length

CLAY = '#c0392b'
TEXT = {
    'en': dict(step='1 step', turn='exchange', steps='steps', old='the old strings', new='the new strings', walk='the ants', cut='a crossing', fresh='just exchanged', metre='m', kilo='kg', total='sum', first='one way', second='the other way', each='2 + 2 = 4', far='3 + 1 = 4',
               road=[('Choose a measure', 'here the length of the string'), ('Take the best one', 'there is one among finitely many'), ('Suppose it has a fault', 'two strings cross'), ('Exchange', 'it becomes better, and this cannot be')],
               titles=['A wall with three red and three blue hooks. Strings go from 1 to A, from 2 to B and from 3 to C', 'Three walls one after the other. The first two have one crossing each, the third has none',
                       'Strings from R to P and from S to Q cross at X. Dashed strings go from R to Q and from S to P', 'Three pegs one above the other. The coils of 3 and of 1 kilogram change places',
                       'Two lines with the hooks at 0, 1, 2 and 3, and the strings drawn a little beside the line', 'Four boxes: choose a measure, take the best one, suppose it has a fault, exchange']),
    'vi': dict(step='1 bước', turn='đổi', steps='bước', old='hai dây cũ', new='hai dây mới', walk='hai con kiến', cut='chỗ cắt nhau', fresh='vừa đổi xong', metre='m', kilo='kg', total='tổng', first='cách thứ nhất', second='cách thứ hai', each='2 + 2 = 4', far='3 + 1 = 4',
               road=[('Chọn một đại lượng', 'ở đây là tổng độ dài dây'), ('Lấy cách tốt nhất', 'có, vì chỉ có hữu hạn cách'), ('Giả sử nó còn lỗi', 'hai dây cắt nhau'), ('Đổi chỗ', 'lại tốt hơn nữa, vô lý')],
               titles=['Bức tường có ba móc đỏ và ba móc xanh. Dây nối 1 với A, 2 với B và 3 với C', 'Ba bức tường nối tiếp nhau. Hai bức đầu mỗi bức có một chỗ cắt, bức thứ ba không có',
                       'Dây từ R đến P và dây từ S đến Q cắt nhau tại X. Hai dây nét đứt nối R với Q và S với P', 'Ba cái chốt ở ba độ cao. Cuộn 3 kilôgam và cuộn 1 kilôgam đổi chỗ cho nhau',
                       'Hai đường thẳng có móc ở 0, 1, 2 và 3, dây được vẽ lệch ra một chút', 'Bốn chiếc hộp: chọn một đại lượng, lấy cách tốt nhất, giả sử nó còn lỗi, đổi chỗ']),
}


def meet(p, q, r, s):
    """The point where the lines pq and rs meet."""
    dx, dy, ex, ey = q[0] - p[0], q[1] - p[1], s[0] - r[0], s[1] - r[1]
    k = ((r[0] - p[0]) * ey - (r[1] - p[1]) * ex) / (dx * ey - dy * ex)
    return p[0] + k * dx, p[1] + k * dy


def wall(s, x0, y0, unit, way, fixed=()):
    """The wall of 9 by 7 boards with the strings of a way. fixed holds the reds whose strings have just been changed."""
    def at(p):
        return x0 + p[0] * unit, y0 - p[1] * unit
    s.rect(x0 - unit / 2, y0 - 6.9 * unit, 10 * unit, 6 * unit, SAND, '#cbbf9f', 1)
    for i in range(10):
        s.line(x0 + i * unit, y0 - 6.9 * unit, x0 + i * unit, y0 - .9 * unit, '#ddd5c3', 1)
    for j in range(1, 7):
        s.line(x0 - unit / 2, y0 - j * unit, x0 + 9.5 * unit, y0 - j * unit, '#ddd5c3', 1)
    for r, b in zip(RED, way, strict=True):
        s.line(*at(RED[r]), *at(HOOKS[b]), ORANGE if r in fixed else GREY, 3.5)
    for r, q in crossings(way, RED, HOOKS):
        x, y = at(meet(RED[r], HOOKS[way[r - 1]], RED[q], HOOKS[way[q - 1]]))
        s.ring(x, y, 11, 11, INK, width=2, dash='')
    big = unit > 30
    for hooks, colour in ((RED, CLAY), (HOOKS, BLUE)):
        for name, p in hooks.items():
            x, y = at(p)
            s.dot(x, y, colour, 12 if big else 9)
            s.text(x, y + (5.5 if big else 5), name, '#ffffff', size=15 if big else 14, bold=True)
    return at


def first_way(t, num):
    s = Sheet(700, 330)
    at = wall(s, 120, 372, 51, 'ABC')
    x, y = at((0, 6))
    s.size(x, y - 20, x + 51, y - 20, t['step'])
    return s


def repairs(t, num):
    s = Sheet(700, 470)
    for x, y, way, fixed in ((30, 214, 'ABC', ()), (410, 214, 'ACB', (2, 3)), (410, 452, 'BCA', (1, 3))):
        wall(s, x, y, 29, way, fixed)
        s.text(x + 130, y - 4, f"{num(length(way, RED, HOOKS), 1)} {t['steps']}", bold=True)
    s.arrow(314, 104, 386, 104, INK, 2.5)
    s.text(350, 92, t['turn'], size=15)
    s.arrow(640, 194, 640, 244, INK, 2.5)
    s.text(630, 228, t['turn'], size=15, at='end')
    s.ring(60, 330, 11, 11, INK, width=2, dash='')
    s.text(90, 336, t['cut'], at='start')
    s.line(40, 372, 80, 372, ORANGE, 3.5)
    s.text(90, 378, t['fresh'], at='start')
    return s


def ants(t, num):
    s = Sheet(700, 320)
    r, p, u, q = (110, 70), (560, 250), (110, 250), (590, 80)
    x = meet(r, p, u, q)
    for a, b in ((r, q), (u, p)):
        s.line(*a, *b, BLUE, 3, '9 6')
    s.line(*r, *p, GREY, 4)
    s.line(*u, *q, GREY, 4)
    # the walks of the ants, a little beside the strings
    s.poly([(r[0] + 30, r[1] + 2), (x[0], x[1] - 13), (q[0] - 30, q[1] + 1)], stroke=ORANGE, width=2.5, closed=False)
    s.poly([(u[0] + 30, u[1] - 1), (x[0], x[1] + 13), (p[0] - 30, p[1] - 2)], stroke=ORANGE, width=2.5, closed=False)
    for (cx, cy), name, colour, dx in ((r, 'R', CLAY, -24), (u, 'S', CLAY, -24), (p, 'P', BLUE, 24), (q, 'Q', BLUE, 24)):
        s.dot(cx, cy, colour, 10)
        s.text(cx + dx, cy + 6, name, bold=True, size=18)
    s.dot(*x, INK, 5)
    s.text(x[0] + 30, x[1] + 6, 'X', bold=True, size=18)
    for left, colour, dash, words in ((70, GREY, '', t['old']), (290, BLUE, '9 6', t['new']), (510, ORANGE, '', t['walk'])):
        s.line(left, 302, left + 40, 302, colour, 3.5, dash)
        s.text(left + 50, 307, words, at='start', size=15)
    return s


def coils(t, num):
    s = Sheet(700, 300)
    for x0, order in ((70, (1, 2, 3)), (420, (3, 2, 1))):
        s.line(x0, 24, x0, 252, INK, 3)
        s.line(x0 - 20, 252, x0 + 200, 252, INK, 2)
        for h, w in enumerate(order, 1):
            y, r = 252 - 70 * h, 11 + 5 * w
            s.line(x0, y, x0 + 60, y, INK, 3)
            for k in range(w + 1):
                s.ring(x0 + 74, y + 8, r - 5 * k, r - 5 * k, ORANGE if w != 2 else GREY, width=3, dash='')
            s.text(x0 - 12, y + 6, f"{h} {t['metre']}", at='end', size=15)
            s.text(x0 + 110, y + 13, f"{w} {t['kilo']}: {w} · {h} = {w * h}", at='start', size=16)
        s.text(x0 + 90, 282, f"{t['total']} {sum(h * w for h, w in enumerate(order, 1))}", bold=True)
    s.arrow(296, 135, 346, 135, INK, 3)
    s.text(321, 118, t['turn'], size=15)
    return s


def one_line(t, num):
    s = Sheet(700, 230)
    for y, words, whole, pairs in ((62, t['first'], t['each'], ((0, 2, -9), (1, 3, 9))), (166, t['second'], t['far'], ((0, 3, -9), (1, 2, 9)))):
        s.line(180, y, 560, y, '#cbbf9f', 2)
        for a, b, d in pairs:
            s.line(210 + 105 * a, y, 210 + 105 * a + 12, y + d, ORANGE, 3)
            s.line(210 + 105 * a + 12, y + d, 210 + 105 * b - 12, y + d, ORANGE, 3)
            s.line(210 + 105 * b - 12, y + d, 210 + 105 * b, y, ORANGE, 3)
        for v in range(4):
            s.dot(210 + 105 * v, y, CLAY if v < 2 else BLUE, 9)
            s.text(210 + 105 * v, y + 38, str(v))
        s.text(20, y + 6, words, at='start', size=15)
        s.text(680, y + 6, whole, at='end', bold=True)
    return s


def idea(t, num):
    s = Sheet(700, 222)
    s.road(t['road'], each=2, w=302)
    return s


def draw(lang, t, num):
    for k, make in enumerate((first_way, repairs, ants, coils, one_line, idea)):
        make(t, num).save(f'{k + 1:02}', lang, t['titles'][k])


both(draw, TEXT)
