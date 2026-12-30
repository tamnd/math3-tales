"""The seven pictures of A1 4.4, drawn from the numbers in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CURVES, ORDINARY, STAIRS, TARGET, WELL, U, V, arc, combine

WILLIAM = ('bernard', dict(coat='#4d7c5a', hair='#5a4632'))
P0, P1, P2 = (0, 0), (0.15, 3), (3.4, 3.2)  # the three points of an arc
TEXT = {
    'en': dict(
        box='toolbox', well='well', line='all multiples of u', right='steps to the right', up='steps up', first='one step along u', second='two steps along v',
        same='one of each: u + v', brick='the brick (3, 3)', scale='nothing new, only weight', none='no brick', one='one brick', two='two bricks',
        spans=['only the point 0', 'a line', 'the plane'], usual='with 1, x, x²', stairs='with 1, 1 + x, 1 + x + x²', sum='sum', curve='the arc', much='how much of each point', start='start, t = 0', end='end, t = 1',
        road=[('One brick', 'builds a line'), ('Two bricks', 'can build a plane'), ('In the span?', 'solve a system'),
              ('Old place', 'the brick adds nothing'), ('The span', 'smallest subspace'), ('Another list', 'the same world')],
        titles=['A path of one brick (2, 1) and two bricks (1, 2) from the toolbox to the well', 'A leaning grid made of two arrows, with the well at one of its corners',
                'The arrow (3, 3) goes to the same place as the two old arrows one after the other', 'Three drawings: the point zero, a line, and the whole plane',
                'Two tables that add coefficients and give 3, minus 2 and 5', 'Six steps from one brick to another list for the same world',
                'Left: an arc drawn from three points. Right: three curves that say how much each point counts']),
    'vi': dict(
        box='hòm đồ nghề', well='giếng', line='mọi bội của u', right='số bước sang phải', up='số bước đi lên', first='một bước theo u', second='hai bước theo v',
        same='mỗi loại một viên: u + v', brick='viên (3; 3)', scale='không có gì mới, chỉ nặng thêm', none='không viên nào', one='một viên', two='hai viên',
        spans=['chỉ điểm 0', 'một đường thẳng', 'cả mặt phẳng'], usual='với 1, x, x²', stairs='với 1, 1 + x, 1 + x + x²', sum='tổng', curve='đoạn cong', much='mỗi điểm góp bao nhiêu', start='đầu, t = 0', end='cuối, t = 1',
        road=[('Một viên gạch', 'xây một đường thẳng'), ('Hai viên gạch', 'có thể thành mặt phẳng'), ('Có thuộc không?', 'giải một hệ'),
              ('Chỗ cũ', 'viên gạch ấy thừa'), ('Không gian sinh', 'không gian con nhỏ nhất'), ('Bộ gạch khác', 'vẫn thế giới ấy')],
        titles=['Lối đi gồm một viên (2; 1) và hai viên (1; 2) từ hòm đồ nghề đến giếng', 'Tấm lưới nghiêng làm từ hai mũi tên, giếng nằm ở một mắt lưới',
                'Mũi tên (3; 3) đi đến cùng một chỗ với hai mũi tên cũ nối nhau', 'Ba hình vẽ: điểm 0, một đường thẳng, và cả mặt phẳng',
                'Hai bảng cộng các hệ số và cùng ra 3, trừ 2 và 5', 'Sáu bước từ một viên gạch đến một bộ gạch khác của cùng thế giới',
                'Bên trái: đoạn cong vẽ từ ba điểm. Bên phải: ba đường cong cho biết mỗi điểm góp bao nhiêu']),
}


def pair(num, v):
    return '(' + ('; ' if num(.5) == '0,5' else ', ').join(num(x) for x in v) + ')'


def add(u, v):
    return u[0] + v[0], u[1] + v[1]


def path(t, num):
    s = Sheet(700, 420)
    p = s.plane(70, 350, 56, (0, 7), (0, 5))
    s.text(p(3.5, 0)[0], 398, t['right'], size=15)
    s.text(20, 28, t['up'], at='start', size=15)
    s.line(*p(0, 0), *p(7, 3.5), BLUE, 3, '3 7')
    s.text(p(6.6, 0)[0], p(0, 3.72)[1], t['line'], at='end', size=15)
    one, two = U, add(U, V)
    s.arrow(*p(0, 0), *p(*one), BLUE, 5, head=16)
    s.arrow(*p(*one), *p(*two), ORANGE, 5, head=16)
    s.arrow(*p(*two), *p(*WELL), ORANGE, 5, head=16)
    x, y = p(*WELL)
    s.ring(x, y, 11, colour=INK, width=3, dash='')
    s.text(x + 20, y - 4, f"{t['well']} {pair(num, WELL)}", at='start', bold=True)
    s.text(p(.72, 0)[0], p(0, .95)[1], f'u = {pair(num, U)}', size=15, bold=True)
    s.text(p(2.42, 0)[0], p(0, 2.2)[1], f'v = {pair(num, V)}', at='end', size=15, bold=True)
    s.text(p(3.72, 0)[0], p(0, 3.95)[1], 'v', at='start', size=15, bold=True)
    s.rect(x0 := p(0, 0)[0] - 16, p(0, 0)[1] - 9, 32, 18, '#b58b5a', INK, 1.5, 3)
    s.text(x0 - 2, p(0, 0)[1] + 40, t['box'], at='start', size=14)
    s.add(kit.person(WILLIAM, 610, 330, 1.5, -1, 15))
    return s


def grid(t, num):
    s, u = Sheet(700, 400), 48
    x0, y0 = 250, 276

    def at(a, b):
        return x0 + u * (a * U[0] + b * V[0]), y0 - u * (a * U[1] + b * V[1])

    s.add('<clipPath id="c"><rect x="10" y="10" width="680" height="380"/></clipPath><g clip-path="url(#c)">')
    for k in range(-9, 10):
        s.line(*at(k, -9), *at(k, 9), '#f0c79c' if k else ORANGE, 1.5)
        s.line(*at(-9, k), *at(9, k), '#b5cde8' if k else BLUE, 1.5)
    s.add('</g>')
    s.arrow(x0 - 60, y0, 672, y0, GREY, 1.5, head=8)
    s.arrow(x0, y0 + 60, x0, 14, GREY, 1.5, head=8)
    for k in range(1, 6):
        s.text(x0 + u * k, y0 + 20, k, size=14)
        s.text(x0 - 8, y0 - u * k + 5, k, at='end', size=14)
    s.arrow(x0, y0, *at(1, 0), BLUE, 5, head=16)
    s.arrow(*at(1, 0), *at(1, 1), ORANGE, 5, head=16)
    s.arrow(*at(1, 1), *at(1, 2), ORANGE, 5, head=16)
    s.dot(x0, y0, INK, 7)
    s.text(x0 - 12, y0 + 24, pair(num, (0, 0)), at='end', size=15, bold=True)
    s.ring(*at(1, 2), 11, colour=INK, width=3, dash='')
    for x, y, words, bold in ((at(1, 2)[0] + 18, at(1, 2)[1] - 6, f"{t['well']} {pair(num, WELL)}", True), (at(1, 0)[0] - 8, at(1, 0)[1] + 94, t['first'], False),
                              (at(1, 1)[0] + 16, at(1, 1)[1] + 6, t['second'], False)):
        s.rect(x - 4, y - 16, 8.6 * len(words) + 8, 22, '#ffffff', opacity=.92)
        s.text(x, y, words, at='start', size=16, bold=bold)
    return s


def nothing_new(t, num):
    s, u = Sheet(700, 290), 66
    x0, y0 = 90, 246

    def at(p):
        return x0 + u * p[0], y0 - u * p[1]

    for i in range(4):
        s.line(*at((i, 0)), *at((i, 3.2)), PALE, 1)
        s.line(*at((0, i)), *at((3.4, i)), PALE, 1)
    s.arrow(*at((0, 0)), *at((3, 3)), INK, 6, head=18)
    s.arrow(*at((0, 0)), *at(U), BLUE, 4, head=14)
    s.arrow(*at(U), *at((3, 3)), ORANGE, 4, head=14)
    s.text(at((1.35, .4))[0], at((0, .35))[1], 'u', bold=True, size=18)
    s.text(at((2.72, 0))[0], at((0, 1.8))[1], 'v', bold=True, size=18)
    s.dot(*at((0, 0)), INK, 6)
    for y, colours, words in ((92, (INK,), t['brick']), (136, (BLUE, ORANGE), t['same'])):
        for k, colour in enumerate(colours):
            s.line(374 + 26 * k, y - 5, 374 + 26 * k + (48 if len(colours) == 1 else 22), y - 5, colour, 6)
        s.text(436, y, words, at='start', size=17)
    s.text(374, 190, t['scale'], at='start', size=17, bold=True)
    return s


def growing(t, num):
    s = Sheet(700, 270)
    for k in range(3):
        x0, y0 = 120 + 230 * k, 130
        s.rect(x0 - 100, y0 - 90, 200, 180, BLUE if k == 2 else '#ffffff', GREY, 1.5, 4, .25 if k == 2 else 1)
        if k == 1:
            s.line(x0 - 100, y0 + 50, x0 + 100, y0 - 50, BLUE, 6)
        if k:
            s.arrow(x0, y0, x0 + 64, y0 - 32, INK, 3.5)
            s.text(x0 + 58, y0 - 44 if k == 1 else y0 - 8, 'u', bold=True)
        if k == 2:
            s.arrow(x0, y0, x0 + 32, y0 - 64, INK, 3.5)
            s.text(x0 + 22, y0 - 70, 'v', bold=True)
        s.dot(x0, y0, INK, 7)
        s.text(x0, 28, (t['none'], t['one'], t['two'])[k], bold=True)
        s.text(x0, 250, t['spans'][k], size=16)
    return s


def two_lists(t, num):
    s = Sheet(700, 300)
    names = (['1', 'x', 'x²'], ['1 + x + x²', '1 + x', '1'])
    lists = ((TARGET, ORDINARY), ((5, -7, 5), STAIRS[::-1]))
    for k, (numbers, bricks) in enumerate(lists):
        x0 = 14 + 350 * k
        s.text(x0 + 168, 26, (t['usual'], t['stairs'])[k], bold=True)
        for j, head in enumerate(('1', 'x', 'x²')):
            s.text(x0 + 164 + 66 * j, 60, head, size=17, italic=True)
        for i, (c, b) in enumerate(zip(numbers, bricks, strict=True)):
            y = 72 + 48 * i
            s.text(x0 + 126, y + 26, f'{num(c)} · ({names[k][i]})' if k and i < 2 else f'{num(c)} · {names[k][i]}', at='end', size=16)
            for j in range(3):
                v = c * b[j]
                s.cell(x0 + 136 + 66 * j, y, 58, 40, num(v), BLUE if v > 0 else ORANGE if v < 0 else '#eeeeee', .18 if v else 1, bold=bool(v))
        s.line(x0 + 60, 220, x0 + 330, 220, INK, 2)
        s.text(x0 + 126, 256, t['sum'], at='end', bold=True)
        for j, v in enumerate(combine(numbers, bricks)):
            s.cell(x0 + 136 + 66 * j, 230, 58, 40, num(v), SAND, 1, bold=True)
    s.line(350, 14, 350, 280, PALE, 2)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def letter(t, num):
    s, u = Sheet(700, 330), 76

    def at(p):
        return 60 + u * p[0], 280 - u * p[1]

    points = (P0, P1, P2)
    s.poly([at(p) for p in points], stroke=GREY, width=1.5, closed=False)
    s.curve([at(arc(points, k / 60)) for k in range(61)], INK, 9)
    colours = (BLUE, '#5b8c3a', ORANGE)
    for k, p in enumerate(points):
        s.dot(*at(p), colours[k], 13, k + 1)
    s.text(at((1.9, 0))[0], at((0, 2.1))[1], t['curve'], at='start', bold=True)
    x0, y0, wide, high = 410, 270, 250, 200
    s.arrow(x0, y0, x0 + wide + 18, y0, GREY, 1.5, head=8)
    s.arrow(x0, y0, x0, y0 - high - 22, GREY, 1.5, head=8)
    s.text(x0 - 8, y0 - high + 5, 1, at='end', size=14)
    s.text(x0 - 8, y0 + 5, 0, at='end', size=14)
    s.text(x0, y0 + 24, t['start'], size=14)
    s.text(x0 + wide, y0 + 24, t['end'], size=14)
    s.text(x0 + 125, 28, t['much'], bold=True)
    for k, brick in enumerate(CURVES):
        s.curve([(x0 + wide * q / 50, y0 - high * sum(c * (q / 50) ** n for n, c in enumerate(brick))) for q in range(51)], colours[k], 3)
    for k, q in enumerate((.12, .5, .88)):
        v = sum(c * q ** n for n, c in enumerate(CURVES[k]))
        s.dot(x0 + wide * q, y0 - high * v, colours[k], 13, k + 1)
    return s


def draw(lang, t, num):
    pictures = [path, grid, nothing_new, growing, two_lists, road, letter]
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
