"""The pictures of A2 2.3: the plane of loads, the machine in two steps, two copies of the quotient, seven lamps."""
from math import cos, radians, sin

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Plane, Sheet, both
from sums import LOADS, WORD, WRONG, check, dial, digits, flip

GLOW, STOKER = '#f2c14e', ('clara', dict(coat='#8a3b2a', hair='#5b5b5b'))
TEXT = {
    'en': dict(hard='hard coal x', soft='soft coal y', dial='dial', names=('Gessolk', 'Oliver', 'Alice'), load='load', line='line', number='number',
               v='V', quot='V/K', image='im T', machine='the whole machine T', step1='forget K', step2='new name',
               sent='sent', seen='seen', lamp='lamp', digits='digits', sum='sum', wrong='lamp 5',
               road=[('Three loads', 'one reading'), ('Kernel', 'changes nobody notices'), ('Lines', 'one line, one number'),
                     ('V/ker T ≅ im T', 'forget, then rename'), ('Test', 'zero on W?'), ('Seven lamps', 'keep the mistake only')],
               titles=['Three loads of three shovels each, and three dials that all show 3',
                       'The plane of loads with the lines x + y = c. The loads (3, 0), (2, 1) and (0, 3) lie on the line with the number 3',
                       'A square of three stations: the load, its line and its number, with T, q and T bar',
                       'The lines x + y = c, each with one point on the axis of hard coal and one on the axis of soft coal',
                       'Seven lamps as sent and as seen, with the digits of their numbers. The sum of what is seen is 101',
                       'Six steps from three loads to the seven lamps']),
    'vi': dict(hard='than cứng x', soft='than mềm y', dial='mặt số', names=('bà Gessolk', 'Oliver', 'Alice'), load='mẻ than', line='đường thẳng', number='con số',
               v='V', quot='V/K', image='im T', machine='cả cỗ máy T', step1='quên K', step2='tên mới',
               sent='gửi đi', seen='nhìn thấy', lamp='đèn', digits='chữ số', sum='tổng', wrong='đèn 5',
               road=[('Ba mẻ than', 'một con số'), ('Hạt nhân', 'thay đổi chẳng ai hay'), ('Đường thẳng', 'mỗi đường một số'),
                     ('V/ker T ≅ im T', 'quên đi, rồi đổi tên'), ('Phép thử', 'bằng 0 trên W?'), ('Bảy ngọn đèn', 'chỉ giữ chỗ nhầm')],
               titles=['Ba mẻ than, mẻ nào cũng ba xẻng, và ba mặt số đều chỉ số 3',
                       'Mặt phẳng các mẻ than với những đường x + y = c. Các mẻ (3, 0), (2, 1) và (0, 3) nằm trên đường mang số 3',
                       'Ba trạm: mẻ than, đường thẳng của nó và con số, cùng với T, q và T gạch ngang',
                       'Các đường x + y = c, mỗi đường có một điểm trên trục than cứng và một điểm trên trục than mềm',
                       'Bảy ngọn đèn khi gửi đi và khi nhìn thấy, cùng chữ số của chúng. Tổng của cái nhìn thấy là 101',
                       'Sáu bước từ ba mẻ than đến bảy ngọn đèn']),
}


def grid(s, p, xs, ys):
    for x in range(xs[0], xs[1] + 1):
        s.line(*p(x, ys[0]), *p(x, ys[1]), PALE, 1)
    for y in range(ys[0], ys[1] + 1):
        s.line(*p(xs[0], y), *p(xs[1], y), PALE, 1)


def level(c, xs, ys):
    """The part of the line x + y = c inside a window, from the upper left to the lower right."""
    a, b = max(xs[0], c - ys[1]), min(xs[1], c - ys[0])
    return (a, c - a), (b, c - b)


def axes(s, p, t, xs, ys):
    s.arrow(*p(xs[0], 0), *p(xs[1] + .35, 0), GREY, 1.6, head=9)
    s.arrow(*p(0, ys[0]), *p(0, ys[1] + .35), GREY, 1.6, head=9)
    s.text(p(xs[1], 0)[0] + 30, p(0, 0)[1] + 6, t['hard'], at='start', size=15)
    s.text(p(0, 0)[0], p(0, ys[1])[1] - 28, t['soft'], size=15)


def hatch(t, num):
    s = Sheet(700, 330)
    for k, ((x, y), who) in enumerate(zip(LOADS, t['names'], strict=True)):
        cx = 125 + 225 * k
        s.text(cx, 28, who, size=17, bold=True)
        for j in range(x + y):
            if j < x:
                s.rect(cx - 63 + 46 * j, 46, 34, 34, INK, r=4)
            else:
                s.dot(cx - 46 + 46 * j, 63, '#c9a27a', 18)
        s.arrow(cx, 92, cx, 128, GREY, 3)
        s.rect(cx - 82, 136, 164, 132, SAND, INK, 2, r=10)
        for v in range(7):
            a = radians(180 - 30 * v)
            s.line(cx + 50 * cos(a), 236 - 50 * sin(a), cx + 58 * cos(a), 236 - 58 * sin(a), INK, 2)
            s.text(cx + 71 * cos(a), 241 - 71 * sin(a), v, size=18 if v == dial((x, y)) else 14, bold=v == dial((x, y)))
        a = radians(180 - 30 * dial((x, y)))
        s.arrow(cx, 236, cx + 46 * cos(a), 236 - 46 * sin(a), ORANGE, 3.5)
        s.dot(cx, 236, INK, 5)
        s.text(cx, 300, f"{t['dial']}: {x} + {y} = {x + y}", size=16, bold=True)
    return s


def plane(t, num):
    xs, ys = (-2, 4), (-2, 4)
    s, p = Sheet(700, 480), Plane(200, 320, 62)
    grid(s, p, xs, ys)
    axes(s, p, t, xs, ys)
    for c in range(-3, 8):
        a, b = level(c, xs, ys)
        s.line(*p(*a), *p(*b), INK if c == 0 else ORANGE if c == 3 else '#e9b98a', 4 if c in (0, 3) else 1.6)
    for c in (-3, 0, 3, 5, 7):   # some lines carry their equation at the lower end
        a, b = level(c, xs, ys)
        side = b[0] == xs[1]
        s.text(p(*b)[0] + (10 if side else 0), p(*b)[1] + (6 if side else 24), f'x + y = {num(c)}', at='start' if side else 'middle', size=16, bold=c in (0, 3))
    s.text(p(-2, 2)[0] - 10, p(-2, 2)[1] + 5, 'K', at='end', size=18, bold=True)
    s.arrow(*p(0, 0), *p(1, -1), BLUE, 4)
    s.rect(p(1, -1)[0] - 62, p(1, -1)[1] - 1, 52, 21, '#fff')
    s.text(p(1, -1)[0] - 12, p(1, -1)[1] + 14, '(1, \u22121)', BLUE, 'end', 16, bold=True)
    for v, who in zip(LOADS, t['names'], strict=True):
        assert dial(v) == 3
        s.dot(*p(*v), INK, 7)
        s.rect(p(*v)[0] + 11, p(*v)[1] - 31, 10 + 7.9 * len(who), 21, '#fff')
        s.text(p(*v)[0] + 14, p(*v)[1] - 15, who, at='start', size=15, bold=True)
    return s


def steps(t, num):
    s = Sheet(700, 330)
    for x, y, head, small, fill in ((40, 40, t['v'], t['load'], SAND), (270, 210, t['quot'], t['line'], '#e8eff8'), (500, 40, t['image'], t['number'], '#fbeadb')):
        s.rect(x, y, 160, 84, fill, INK, 1.8, r=8)
        s.text(x + 80, y + 36, head, size=20, bold=True)
        s.text(x + 80, y + 62, small, size=16)
    s.arrow(204, 82, 494, 82, INK, 3)
    s.text(349, 68, t['machine'], size=16, bold=True)
    s.text(349, 108, '(2, 1) \u21a6 3', size=16)
    s.arrow(130, 128, 266, 240, BLUE, 3)
    s.text(176, 212, 'q', BLUE, 'end', 20, bold=True, italic=True)
    s.text(176, 236, t['step1'], at='end', size=15)
    s.arrow(434, 240, 570, 128, ORANGE, 3)
    x, y = 524, 212
    s.text(x, y, 'T', ORANGE, 'start', 20, bold=True, italic=True)
    s.line(x + 1, y - 18, x + 15, y - 18, ORANGE, 2)
    s.text(x, y + 24, t['step2'], at='start', size=15)
    s.text(350, 192, '(2, 1) + K', size=16)
    return s


def copies(t, num):
    xs, ys = (-1, 4), (-1, 4)
    s, p = Sheet(700, 430), Plane(200, 320, 68)
    grid(s, p, xs, ys)
    axes(s, p, t, xs, ys)
    for c in range(-1, 5):
        a, b = level(c, xs, ys)
        s.line(*p(*a), *p(*b), INK if c == 0 else '#e0a672', 3 if c == 0 else 1.8)
        s.dot(*p(c, 0), BLUE, 8)
        if c:
            s.rect(p(0, c)[0] - 7, p(0, c)[1] - 7, 14, 14, ORANGE)
            s.text(p(c, 0)[0] + 8, p(c, 0)[1] + 24, num(c), BLUE, 'start', 15, bold=True)
            s.text(p(0, c)[0] - 14, p(0, c)[1] + 6, num(c), ORANGE, 'end', 15, bold=True)
    s.add(person('oliver', 610, 250, .72, -1), person('alice', 360, 118, .72, -1))
    s.text(610, 274, f"{t['names'][1]}: (c, 0)", BLUE, size=16, bold=True)
    s.text(390, 84, f"{t['names'][2]}: (0, c)", ORANGE, 'start', size=16, bold=True)
    return s


def lamps(t, num):
    s = Sheet(700, 330)
    x0, u, seen = 190, 62, flip(WORD, WRONG)
    for k in range(7):
        s.text(x0 + u * k, 34, k + 1, size=17, bold=True)
        s.text(x0 + u * k, 62, ''.join(map(str, digits(k + 1))), size=16)
    s.text(120, 34, t['lamp'], at='end', size=16)
    s.text(120, 62, t['digits'], at='end', size=16)
    for y, row, word in ((112, WORD, t['sent']), (186, seen, t['seen'])):
        s.text(120, y + 6, word, at='end', size=16, bold=True)
        for k, a in enumerate(row):
            s.dot(x0 + u * k, y, '#d2d2d2', 22)
            s.dot(x0 + u * k, y, GLOW if a else '#4a4a4a', 20)
            s.text(x0 + u * k, y + 6, a, INK if a else '#fff', size=17, bold=True)
        total = ''.join(map(str, check(row)))
        s.text(655, y + 6, total, size=20, bold=True)
    s.text(655, 34, t['sum'], size=16)
    s.ring(x0 + u * (WRONG - 1), 186, 28, colour=ORANGE, width=3, dash='')
    s.path(f'M655 198 C655 262 {x0 + 4 * u} 296 {x0 + 4 * u} 226', stroke=ORANGE, width=2.5)
    s.poly([(x0 + 4 * u, 217), (x0 + 4 * u - 6, 230), (x0 + 4 * u + 6, 230)], ORANGE)
    s.text(530, 290, f"101 = {t['wrong']}", size=17, bold=True)
    s.add(person(STOKER, 60, 318, .78))
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((hatch, plane, steps, copies, lamps, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
