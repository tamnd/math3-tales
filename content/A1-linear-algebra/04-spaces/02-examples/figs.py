"""The eight pictures of A1 4.2, drawn from the numbers in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import DOWN, FULL, LAMP, MOMENTS, OTHER, UP, WALL_A, WALL_B, add, add_tables, one, times, two, value

TEXT = {
    'en': dict(
        red='red', green='green', box='the lamps', limit='knobs from 0 to 255', a='first lamp', b='second lamp', sum='sum', double='twice the first', opp='opposite',
        shop='A lamp for darkness?', names=["Alice's picture", "Oliver's picture", 'both together'], first='f', second='g', both='f + g', time='time t in thousandths of a second', pressure='pressure',
        minus='opposite of f', silence='f and its opposite together: silence', paper='sheet of paper', slit='slit', at='At this moment:',
        four='4 entries', many='16 entries', all='at each moment', deg='degree 2', line='degree 1',
        road=[('Three knobs', 'knob by knob'), ('Table', 'lamp by lamp'), ('Song', 'moment by moment'), ('Any function', 'place by place'),
              ('Polynomial', 'number by number'), ('Limits', 'degree at most n')],
        titles=['A square of lamps with two arrows and their sum, an arrow that leaves the square, and an arrow below zero',
                'Two pictures of nine lamps and their sum, a plus sign', 'Three curves: two sounds and their sum, with five moments marked',
                'A sound, the opposite sound, and a flat line', 'A sheet of paper with a slit covers two curves, and beside it stand three numbers',
                'Four bars, sixteen bars and a curve of the same shape', 'Two parabolas and the straight line that is their sum',
                'Six steps from three knobs to polynomials']),
    'vi': dict(
        red='đỏ', green='lục', box='những chiếc đèn', limit='núm từ 0 đến 255', a='đèn thứ nhất', b='đèn thứ hai', sum='tổng', double='gấp đôi đèn thứ nhất', opp='vector đối',
        shop='Đèn chiếu bóng tối?', names=['hình của Alice', 'hình của Oliver', 'cả hai cùng lúc'], first='f', second='g', both='f + g', time='thời gian t, tính bằng phần nghìn giây', pressure='áp suất',
        minus='âm đối của f', silence='f và âm đối cùng vang lên: im lặng', paper='tờ giấy', slit='khe', at='Ở thời điểm này:',
        four='4 số', many='16 số', all='ở mọi thời điểm', deg='bậc 2', line='bậc 1',
        road=[('Ba núm vặn', 'từng núm một'), ('Bảng số', 'từng đèn một'), ('Bài hát', 'từng thời điểm'), ('Hàm số bất kỳ', 'từng chỗ một'),
              ('Đa thức', 'từng hệ số'), ('Giới hạn', 'bậc không quá n')],
        titles=['Hình vuông các đèn với hai mũi tên và tổng của chúng, một mũi tên ra ngoài và một mũi tên xuống dưới 0',
                'Hai hình gồm chín đèn và tổng của chúng, một dấu cộng', 'Ba đường cong: hai âm và tổng, có đánh dấu năm thời điểm',
                'Một âm, âm đối và một đường phẳng', 'Tờ giấy có khe che hai đường cong, bên cạnh là ba con số',
                'Bốn cột, mười sáu cột và một đường cong cùng hình dạng', 'Hai parabol và đường thẳng là tổng của chúng',
                'Sáu bước từ ba núm vặn đến đa thức']),
}


def box(t, num):
    s, k = Sheet(700, 400), .62
    ox, oy = 210, 290

    def at(v):
        return ox + v[0] * k, oy - v[1] * k

    s.rect(ox, oy - FULL * k, FULL * k, FULL * k, '#f6d58a', '#b98a1e', 2, opacity=.45)
    s.arrow(60, oy, 500, oy, GREY, 1.5, head=8)
    s.arrow(ox, 380, ox, 74, GREY, 1.5, head=8)
    s.text(508, oy + 5, t['red'], at='start', size=15)
    s.text(ox, 64, t['green'], size=15)
    s.text(ox - 8, oy + 20, 0, GREY, at='end', size=14)
    s.text(ox + FULL * k, oy + 20, FULL, GREY, size=14)
    s.text(ox - 8, oy - FULL * k + 5, FULL, GREY, at='end', size=14)
    s.text(ox + 8, oy - FULL * k - 26, t['box'], at='start', bold=True, size=15)
    s.text(ox + 8, oy - FULL * k - 8, t['limit'], at='start', size=14)
    total = add(LAMP, OTHER)
    s.arrow(ox, oy, *at(times(2, LAMP)), GREY, 2.5, '7 5')
    s.arrow(ox, oy, *at(times(-1, LAMP)), GREY, 2.5, '7 5')
    s.arrow(ox, oy, *at(LAMP), BLUE, 3)
    s.arrow(ox, oy, *at(OTHER), ORANGE, 3)
    s.line(*at(LAMP), *at(total), GREY, 1.5, '4 4')
    s.line(*at(OTHER), *at(total), GREY, 1.5, '4 4')
    s.arrow(ox, oy, *at(total), INK, 3)
    for y, colour, word, v in ((96, BLUE, t['a'], LAMP), (142, ORANGE, t['b'], OTHER), (188, INK, t['sum'], total)):
        s.line(22, y - 5, 48, y - 5, colour, 4)
        s.text(56, y, word, at='start', size=15)
        s.text(56, y + 18, '({}{} {})'.format(num(v[0]), ';' if num(.5) == '0,5' else ',', num(v[1])), at='start', size=15)
    s.text(at(total)[0] + 8, at(total)[1] + 2, t['sum'], at='start', size=15, bold=True)
    s.text(at(times(2, LAMP))[0] + 6, at(times(2, LAMP))[1] - 8, t['double'], size=15)
    s.text(at(times(-1, LAMP))[0] - 4, at(times(-1, LAMP))[1] + 24, t['opp'], size=15)
    s.add(kit.person('oliver', 590, 340, 1.25, -1, 20), kit.person('clara', 660, 340, 1.25, -1))
    s.text(612, 372, t['shop'], size=14, bold=True)
    return s


def wall(t, num):
    s = Sheet(700, 270)
    for k, (table, sign) in enumerate(((WALL_A, '+'), (WALL_B, '='), (add_tables(WALL_A, WALL_B), ''))):
        x0 = 30 + 235 * k
        s.rect(x0 - 8, 22, 186, 186, '#33312d', r=8)
        for i, row in enumerate(table):
            for j, v in enumerate(row):
                shade = v / 5
                s.rect(x0 + 58 * j, 30 + 58 * i, 54, 54, '#ffd45e' if v else '#57534b', r=6, opacity=.25 + .75 * shade if v else 1)
                s.text(x0 + 58 * j + 27, 30 + 58 * i + 34, num(v), '#fff' if v < 3 else INK, bold=True, size=18)
        s.text(x0 + 85, 240, t['names'][k], size=16)
        s.text(x0 + 204, 122, sign, size=30, bold=True)
    return s


def wave(s, function, x0, y0, colour, unit=40, wide=150, end=8):
    s.curve([(x0 + wide * end * u / 480, y0 - unit * function(end * u / 120)) for u in range(121)], colour, 3)


def axes(s, x0, y0, wide, word):
    s.arrow(x0, y0, x0 + wide, y0, GREY, 1.5, head=8)
    s.text(x0 - 14, y0 + 6, word, at='end', bold=True, size=17)


def songs(t, num):
    s, x0, wide = Sheet(700, 430), 120, 250
    rows = ((90, one, BLUE, t['first']), (210, two, ORANGE, t['second']), (335, lambda x: one(x) + two(x), INK, t['both']))
    for m in MOMENTS:
        x = x0 + wide * m / 4
        s.line(x, 30, x, 392, PALE, 1.5)
        s.text(x, 412, m, size=15)
    for y, function, colour, word in rows:
        axes(s, x0, y, 2 * wide + 24, word)
        wave(s, function, x0, y, colour, 46, wide)
        for m in MOMENTS[1:4]:
            v = function(m)
            x = x0 + wide * m / 4
            s.line(x, y, x, y - 46 * v, colour, 2)
            s.dot(x, y - 46 * v, colour, 5)
            first = m == MOMENTS[1]
            s.text(x - 7 if first else x + 8, y - 46 * v - 9 if v >= 0 else y - 46 * v + 20, num(round(v, 2)), at='end' if first else 'start', size=14)
    s.text(686, 412, t['time'], at='end', size=15)
    s.text(20, 24, t['pressure'], at='start', size=15)
    return s


def silence(t, num):
    s, x0 = Sheet(700, 300), 150
    for y, function, colour, word in ((66, one, BLUE, t['first']), (164, lambda x: -one(x), ORANGE, t['minus']), (252, lambda x: 0, INK, '')):
        axes(s, x0, y, 520, word)
        wave(s, function, x0, y, colour, 34, 125, 16)
    s.text(400, 240, t['silence'], bold=True)
    s.text(668, 278, t['time'], at='end', size=15)
    return s


def slit(t, num):
    s, x0, y0, wide = Sheet(700, 300), 40, 170, 200
    axes(s, x0, y0, 404, '')
    wave(s, one, x0, y0, BLUE, 80, wide)
    wave(s, two, x0, y0, ORANGE, 80, wide)
    x = x0 + wide / 4
    s.rect(24, 40, x - 10 - 24, 230, SAND, INK, r=2, opacity=.86)
    s.rect(x + 10, 40, 440 - x, 230, SAND, INK, r=2, opacity=.86)
    f, g = one(1), two(1)
    s.dot(x, y0 - 80 * f, BLUE, 6)
    s.dot(x, y0 - 80 * g, ORANGE, 6)
    s.text(300, 72, t['paper'], size=16)
    s.text(x, 28, t['slit'], bold=True)
    s.text(476, 78, t['at'], at='start', bold=True)
    for y, colour, words in ((112, BLUE, f"f = {num(f, 2)}"), (148, ORANGE, f"g = {num(g, 2)}")):
        s.dot(486, y - 5, colour, 6)
        s.text(502, y, words, at='start', size=17)
    s.text(476, 192, f'f + g = {num(f, 2)} + {num(g, 2)}', at='start', size=17)
    s.text(476, 220, f'g + f = {num(g, 2)} + {num(f, 2)}', at='start', size=17)
    s.text(476, 252, f'= {num(f + g, 2)}', at='start', size=17, bold=True)
    return s


def shape(x):
    return 1.2 + one(x) + two(1.5 * x)


def lists(t, num):
    s = Sheet(700, 230)
    for k, (n, word) in enumerate(((4, t['four']), (16, t['many']), (0, t['all']))):
        x0, wide = 30 + 230 * k, 180
        s.line(x0, 180, x0 + wide, 180, GREY, 1.5)
        for i in range(n):
            x = x0 + wide * (i + .5) / n
            y = 180 - 58 * shape(5.1 * (i + .5) / n)
            s.line(x, 180, x, y, BLUE, 2.5)
            s.dot(x, y, BLUE, 6 if n == 4 else 4.5)
        if not n:
            points = [(x0 + wide * u / 80, 180 - 58 * shape(5.1 * u / 80)) for u in range(81)]
            for x, y in points:
                s.line(x, 180, x, y, BLUE, .7)
            s.curve(points, BLUE, 3)
        s.text(x0 + wide / 2, 212, word, size=16)
    return s


def degree(t, num):
    s = Sheet(700, 270)
    line = add(UP, DOWN)
    for k, (p, colour, words, kind, sign) in enumerate(((UP, BLUE, 'x + x²', t['deg'], '+'), (DOWN, ORANGE, f'1 {num(-1)[0]} x²', t['deg'], '='), (line, INK, '1 + x', t['line'], ''))):
        x0, y0, u = 110 + 235 * k, 160, 34
        s.arrow(x0 - 74, y0, x0 + 78, y0, GREY, 1.5, head=8)
        s.arrow(x0, 238, x0, 36, GREY, 1.5, head=8)
        s.text(x0 + 84, y0 + 5, 'x', at='start', size=14)
        points = [(x0 + u * x / 20, y0 - u * value(p, x / 20)) for x in range(-40, 41) if -2.2 <= value(p, x / 20) <= 3.3]
        s.curve(points, colour, 3)
        s.text(x0, 24, f'{words}   ({kind})', size=16, bold=True)
        s.text(x0 + 118, 100, sign, size=28, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = [box, wall, songs, silence, slit, lists, degree, road]
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
