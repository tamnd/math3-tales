"""The seven pictures of A2 11.5. The numbers come from sums.py."""
import math

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import ARROW, ARROW2, COLUMNS, GAUGE, GAUGE2, OTHER, PLATE, RING, TIES, read, ring

GREEN, PLUM = '#398d76', '#8a5aa0'
TEXT = {
    'en': dict(
        push='push', out='goes out', copies='{} copies of', shows='the gauge shows', pushes='pushes', answers='answers', gauge='gauge', arrow='arrow',
        first='first number', second='second number', tied='tied to', trace='trace', first_machine='first machine', second_machine='second machine',
        middle='the middle gauge reads 1 + 2 = 3', left='what is left', turned='turned', other='threaded in another order', start='the plate',
        road=[('Gauge and arrow', 'how much, where to'), ('One tie', 'a plate of rank 1'), ('Sum of ties', 'each plate, by columns'),
              ('Own arrow', 'the trace, 3 + 2 = 5'), ('Middle gauge', 'machine after machine'), ('The ring', 'turn it, keep the order')],
        titles=['The push (1, 1) goes into a gauge that shows 4, a string leads to the arrow (1, 2), and (4, 8) goes out',
                'Two planes with numbered axes. Left four pushes on grey lines, right their answers on one line through the origin',
                'The plate with rows 1, 4 and 2, 3 as a sum of two plates with one column each, with their gauges and arrows',
                'A gauge and an arrow whose string is closed to a ring, and the diagonal 3 + 2 = 5 of the plate',
                'Two machines on one string. The second gauge reads 3 from the first arrow',
                'Three rings with three beads and a black cat. The first two have the trace 1, the third has the trace 0',
                'The road of the tale in six boxes']),
    'vi': dict(
        push='cú đẩy', out='đi ra', copies='{} bản sao của', shows='đồng hồ chỉ', pushes='các cú đẩy', answers='các kết quả', gauge='đồng hồ', arrow='mũi tên',
        first='số thứ nhất', second='số thứ hai', tied='buộc vào', trace='vết', first_machine='máy thứ nhất', second_machine='máy thứ hai',
        middle='đồng hồ ở giữa đo được 1 + 2 = 3', left='còn lại', turned='đã xoay', other='xâu theo thứ tự khác', start='tấm biển',
        road=[('Đồng hồ và mũi tên', 'bao nhiêu, về đâu'), ('Một lần buộc', 'tấm biển hạng 1'), ('Tổng các cặp buộc', 'tấm biển nào cũng được'),
              ('Đo mũi tên của mình', 'vết, 3 + 2 = 5'), ('Đồng hồ ở giữa', 'hai máy nối tiếp'), ('Cái vòng', 'xoay được, giữ thứ tự')],
        titles=['Cú đẩy (1; 1) đi vào đồng hồ đang chỉ 4, sợi dây dẫn tới mũi tên (1; 2), và (4; 8) đi ra',
                'Hai mặt phẳng có trục ghi số. Bên trái là bốn cú đẩy trên các đường xám, bên phải là kết quả trên một đường thẳng qua gốc',
                'Tấm biển có hai hàng 1, 4 và 2, 3 là tổng của hai tấm biển, mỗi tấm có một cột, kèm đồng hồ và mũi tên',
                'Đồng hồ và mũi tên có sợi dây khép thành vòng, và đường chéo 3 + 2 = 5 của tấm biển',
                'Hai cỗ máy trên một sợi dây. Đồng hồ thứ hai đo được 3 từ mũi tên thứ nhất',
                'Ba cái vòng, mỗi vòng ba hạt, và một con mèo đen. Hai vòng đầu có vết 1, vòng thứ ba có vết 0',
                'Con đường của truyện trong sáu ô'])}


def show(n):
    return str(n).replace('-', '−')


def pair(v, num):
    return f'({show(v[0])}{";" if num(.5) == "0,5" else ","} {show(v[1])})'


def formula(g):
    parts = [(('' if a == 1 else str(a)) + x) for a, x in zip(g, 'xy', strict=True) if a]
    return ' + '.join(parts)


def gauge(s, x, y, g, n=None, r=34, colour=BLUE):
    """A round gauge with its formula, and the number that it shows."""
    s.dot(x, y, colour, r)
    s.dot(x, y, '#fff', r - 4)
    s.text(x, y - (4 if n is not None else -6), formula(g), colour, size=15, bold=True)
    if n is not None:
        s.text(x, y + 19, n, size=19, bold=True)


def vector(s, x, y, v, num, colour=ORANGE, w=76, h=46):
    """The arrow as a small card: its list, and under it a small true picture of its direction."""
    s.rect(x - w / 2, y - h / 2, w, h, '#fff', colour, 3, 8)
    k = 15 / math.hypot(*v)
    a, b = v[0] * k / 2, v[1] * k / 2
    s.arrow(x - a, y + 11 + b, x + a, y + 11 - b, colour, 2.5, '', 7)
    s.text(x, y - 5, pair(v, num), colour, size=15, bold=True)


def loop(s, x, y, r):
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="2.5"/>')


def tied(t, num):
    s, v = Sheet(700, 210), (1, 1)
    n = read(GAUGE, v)
    s.text(64, 110, pair(v, num), size=19, bold=True)
    s.text(64, 60, t['push'], GREY, size=15)
    s.arrow(104, 104, 166, 104, INK, 2.5)
    gauge(s, 210, 104, GAUGE, n, 42)
    s.text(210, 40, t['shows'], GREY, size=15)
    s.path('M252 104 C 290 140, 310 130, 327 104 S 370 72, 402 104', 'none', INK, 2.5)
    vector(s, 444, 104, ARROW, num, w=84, h=52)
    s.text(444, 40, t['copies'].format(n), GREY, size=15)
    s.arrow(488, 104, 556, 104, INK, 2.5)
    s.text(600, 110, pair(tuple(n * a for a in ARROW), num), size=19, bold=True)
    s.text(600, 60, t['out'], GREY, size=15)
    s.text(350, 180, f'{n} · {pair(ARROW, num)} = {pair(tuple(n * a for a in ARROW), num)}', size=17)
    return s


def planes(t, num):
    s = Sheet(700, 400)
    places = {(1, 0): BLUE, (0, 1): GREEN, (1, 1): PLUM, (1, -3): INK}
    s.text(165, 26, t['pushes'], size=16, bold=True)
    p = s.plane(165, 180, 56, (-2, 2), (-3, 2), num=num)
    for n in (0, 1, 3, 4):
        # 3x + y = n, cut off at the frame of the plane
        pts = [(x, n - 3 * x) for x in (((n - 2) / 3), ((n + 3) / 3))]
        pts = [q for q in pts if -2.01 <= q[0] <= 2.4]
        s.line(*p(*pts[0]), *p(*pts[1]), GREY, 1.6)
        q = p(*pts[1])
        s.text(q[0] + 4, q[1] + 22, n, GREY, size=15, bold=True)
    s.text(p(1, 0)[0] - 12, 370, t['shows'], GREY, 'end', 15)
    q = p(0, 2)
    s.rect(q[0] - 21, q[1] - 7, 14, 16, '#fff', None)
    s.text(q[0] - 10, q[1] + 5, 2, GREY, at='end', size=14)
    for v, colour in places.items():
        q = p(*v)
        s.dot(*q, colour, 6.5)
    s.text(525, 26, t['answers'], size=16, bold=True)
    o = s.plane(430, 354, 36, (-1, 5), (0, 8), num=num)
    s.line(*o(-.4, -.8), *o(4.4, 8.8), ORANGE, 2)
    for v, colour in places.items():
        w = tuple(read(GAUGE, v) * a for a in ARROW)
        q = o(*w)
        s.dot(*q, colour, 6.5)
        if any(w):
            s.text(q[0] + 14, q[1] + 8, f'{read(GAUGE, v)} · {pair(ARROW, num)}', colour, 'start', 15, True)
    return s


def columns(t, num):
    s = Sheet(700, 250)
    for k, (m, x) in enumerate(((OTHER, 30), (COLUMNS[0], 262), (COLUMNS[1], 494))):
        fill = (lambda i, j, k=k: ((BLUE, ORANGE)[j], .28) if k in (0, j + 1) else ('#fff', 1))
        s.matrix(x, 34, [[show(a) for a in line] for line in m], 64, 46, fill)
        if k:
            s.text(x - 40, 88, '=' if k == 1 else '+', size=24, bold=True)
            s.text(x + 66, 168, t[('first', 'second')[k - 1]], (BLUE, ORANGE)[k - 1], size=16, bold=True)
            s.text(x + 66, 192, t['tied'], GREY, size=15)
            s.text(x + 66, 218, pair(tuple(line[k - 1] for line in m), num), (BLUE, ORANGE)[k - 1], size=17, bold=True)
    return s


def closed(t, num):
    s = Sheet(700, 250)
    x, y, r = 190, 124, 96
    loop(s, x, y, r)
    gauge(s, x - r, y, GAUGE, RING, 40)
    vector(s, x + r, y, ARROW, num)
    s.arrow(x + 12, y + r, x - 12, y + r, INK, 2.5, '', 13)
    s.text(x, y + 6, '3 · 1 + 1 · 2', size=15)
    s.text(x, y + 28, f'= {RING}', size=17, bold=True)
    s.matrix(430, 62, [[show(a) for a in line] for line in PLATE], 70, 52, lambda i, j: (PLUM, .32) if i == j else ('#fff', 1))
    s.text(502, 36, t['start'], GREY, size=15)
    s.text(502, 214, f'{t["trace"]}: 3 + 2 = {RING}', PLUM, size=17, bold=True)
    return s


def middle(t, num):
    s = Sheet(700, 262)
    n = read(GAUGE2, ARROW)
    s.text(177, 34, t['first_machine'], GREY, size=15)
    s.text(522, 34, t['second_machine'], GREY, size=15)
    for x in (62, 407):
        s.rect(x, 46, 230, 92, PALE, None, r=12, opacity=.6)
        s.line(x + 86, 92, x + 130, 92, INK, 2.5)
    s.arrow(18, 92, 70, 92, INK, 2.5)
    gauge(s, 112, 92, GAUGE)
    vector(s, 234, 92, ARROW, num)
    s.line(272, 92, 424, 92, INK, 2.5)
    gauge(s, 458, 92, GAUGE2, None, 34, PLUM)
    vector(s, 578, 92, ARROW2, num, GREEN)
    s.arrow(616, 92, 682, 92, INK, 2.5)
    s.text(350, 82, n, PLUM, size=19, bold=True)
    s.text(350, 164, t['middle'], PLUM, size=15, bold=True)
    s.text(150, 222, t['left'], GREY, 'end', 15)
    gauge(s, 212, 216, GAUGE)
    s.line(246, 216, 402, 216, INK, 2.5)
    s.dot(324, 216, PLUM, 17)
    s.text(324, 222, n, '#fff', size=18, bold=True)
    vector(s, 440, 216, ARROW2, num, GREEN)
    return s


def rings(t, num):
    s = Sheet(700, 268)
    colour = dict(A=BLUE, B=ORANGE, C=GREEN)
    for x, word, name in ((120, 'ABC', None), (330, 'BCA', 'turned'), (590, 'BAC', 'other')):
        y, r = 120, 62
        loop(s, x, y, r)
        for k, c in enumerate(word):
            a = math.radians(90 - 120 * k)
            q = x + r * math.cos(a), y - r * math.sin(a)
            s.dot(*q, colour[c], 20)
            s.text(q[0], q[1] + 6, c, '#fff', size=17, bold=True)
            b = a - math.radians(60)
            m = x + (r + 20) * math.cos(b), y - (r + 20) * math.sin(b)
            s.text(m[0], m[1] + 6, read(TIES[c][0], TIES[word[(k + 1) % 3]][1]), size=17, bold=True)
        if name:
            s.text(x, 26, t[name], GREY, size=15)
        s.text(x, 232, f'{word}: {t["trace"]} {ring(word)}', size=17, bold=True)
    s.add(kit.cat(458, 240, .95, INK, -1))
    s.arrow(208, 112, 244, 112, GREY, 2.5)
    return s


def road(t, num):
    s = Sheet(700, 226)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    for i, make in enumerate((tied, planes, columns, closed, middle, rings, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
