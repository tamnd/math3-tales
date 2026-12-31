"""The six pictures of N1 17.1: the corks in the basin, the two loose corks, the family of the solutions, the lines of equal direction, the trough, and the road."""
from math import hypot

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import LONG, STARTS, WIDE, path, rule, trough

TEXT = {
    'en': dict(
        west='west wall', east='grating', north='north', x='x (m)', y='y (m)', one='one cork, enlarged', a='1 m east', b='y − x', c='metres north', at='here x = 1 and y = 3,', so='so y − x = 2',
        first='expected from', arrow='the first arrow', real='the real paths', hat='Oliver and his hat', four='4 m', oliver="Oliver's cork", alice="Alice's cork", start='dropped at', stick='the stick y = x + 1',
        up='further and further north', down='falls behind the stick', stay='stays on it', flat='y = x: all stripes lie flat', along='y = x + 1: along the line', steep='y = x + 2: slope 2', low='y = x − 1: slope −1',
        copy='always the same distance', trough="the rule: y' = 2x",
        rule=("The rule y' = y − x", 'one direction for each place'), many=('A family of curves', 'x + 1 + C eˣ'), pick=('The start', 'gives the number C'), outs=[('C > 0', 'away to the north'), ('C = 0', 'along the stick'), ('C < 0', 'behind the stick')],
        titles=['A basin seen from above, 3 metres from west to east and 7 metres from south to north, with a small line at each half metre. The lines point upwards at the top left and downwards at the bottom right. Beside it one cork is enlarged',
                'The same basin. From 0.9 and 1.1 at the west wall two dashed straight lines go to 3.6 and 4.4, and two curves go to 2 and 6',
                'Nine curves that start near 1. Those above the straight line y = x + 1 bend upwards, those below it bend downwards',
                'Four slanting lines in the basin, each with small stripes that all have the same direction',
                'A trough 1 metre long with stripes that get steeper to the right, and four curves of the same shape above each other',
                'Boxes: the rule leads to a family of curves, the start picks one, and three arrows lead to the north of the stick, along it and behind it']),
    'vi': dict(
        west='tường phía tây', east='tấm lưới', north='bắc', x='x (m)', y='y (m)', one='một nút bấc, phóng to', a='1 m về đông', b='y − x', c='mét về bắc', at='ở đây x = 1 và y = 3,', so='nên y − x = 2',
        first='đường đoán theo', arrow='mũi tên đầu tiên', real='đường đi thật', hat='Oliver và chiếc mũ', four='4 m', oliver='nút của Oliver', alice='nút của Alice', start='thả ở', stick='cây gậy y = x + 1',
        up='mỗi lúc một xa về bắc', down='tụt lại dưới cây gậy', stay='ở lại trên gậy', flat='y = x: mọi vạch nằm ngang', along='y = x + 1: dọc theo đường', steep='y = x + 2: độ dốc 2', low='y = x − 1: độ dốc −1',
        copy='khoảng cách không đổi', trough="phương trình: y' = 2x",
        rule=("Phương trình y' = y − x", 'mỗi chỗ một hướng'), many=('Một họ đường cong', 'x + 1 + C eˣ'), pick=('Chỗ thả', 'cho biết số C'), outs=[('C > 0', 'xa dần lên phía bắc'), ('C = 0', 'dọc cây gậy'), ('C < 0', 'tụt lại dưới cây gậy')],
        titles=['Bồn nước nhìn từ trên xuống, 3 mét từ tây sang đông, 7 mét từ nam lên bắc, cứ nửa mét có một vạch nhỏ. Vạch chỉ lên ở góc trên bên trái và chỉ xuống ở góc dưới bên phải. Bên cạnh là một nút bấc phóng to',
                'Vẫn bồn nước ấy. Từ 0,9 và 1,1 ở tường phía tây có hai đường thẳng nét đứt đi đến 3,6 và 4,4, hai đường cong đi đến 2 và 6',
                'Chín đường cong xuất phát gần 1. Những đường phía trên đường thẳng y = x + 1 cong lên, những đường phía dưới cong xuống',
                'Bốn đường xiên trong bồn, trên mỗi đường các vạch nhỏ đều cùng một hướng',
                'Cái máng dài 1 mét, vạch càng sang phải càng dốc, và bốn đường cong cùng hình dạng nằm chồng lên nhau',
                'Các ô: phương trình dẫn đến một họ đường cong, chỗ thả chọn một đường, ba mũi tên dẫn lên phía bắc cây gậy, dọc theo gậy và tụt lại dưới gậy']),
}
U = 68


def basin(s, x0, y0, t, num, corks=True):
    def at(x, y):
        return x0 + U * x, y0 - U * y
    s.rect(x0, y0 - U * WIDE, U * LONG, U * WIDE, '#eef4fb', INK, 2)
    for k in range(WIDE + 1):
        s.text(x0 - 12, at(0, k)[1] + 5, num(k), at='end', size=14)
    for k in range(LONG + 1):
        s.text(at(k, 0)[0], y0 + 22, num(k), size=14)
    s.text(x0 + U * LONG / 2, y0 + 44, t['x'], size=15)
    s.text(x0 - 12, at(0, WIDE)[1] - 14, t['y'], at='end', size=15)
    if corks:
        for i in range(2 * LONG + 1):
            for j in range(1, 2 * WIDE):
                stripe(s, at, i / 2, j / 2, rule(i / 2, j / 2))
    return at


def stripe(s, at, x, y, k, colour=GREY, long=11, width=1.8, unit=U):
    size = hypot(1, k)
    px, py = at(x, y)
    s.line(px - long * 1 / size, py + long * k / size, px + long / size, py - long * k / size, colour, width)
    s.dot(px, py, colour, 2.4)


def way(at, f, end=LONG, low=0, high=WIDE):
    points = [(k / 60, f(k / 60)) for k in range(int(60 * end) + 1)]
    keep = []
    for x, y in points:
        if not low <= y <= high:
            break
        keep.append(at(x, y))
    return keep


def field(t, num):
    s = Sheet(700, 560)
    at = basin(s, 90, 506, t, num)
    s.text(92, 18, t['west'], at='start', size=14)
    s.text(294, 18, t['east'], size=14)
    x0, y0, big = 450, 400, 110
    s.text(530, 90, t['one'], bold=True)
    s.line(x0, y0, x0 + big, y0, INK, 1.8, '5 5')
    s.line(x0 + big, y0, x0 + big, y0 - 2 * big, INK, 1.8, '5 5')
    s.line(x0 - 22, y0 + 44, x0 + big + 22, y0 - 2 * big - 44, BLUE, 6)
    s.dot(x0, y0, SAND, 17)
    s.ring(x0, y0, 17, colour=INK, width=2, dash='')
    s.line(x0 - 7, y0 + 14, x0 + 7, y0 - 14, BLUE, 5)
    s.text(x0 + big / 2 + 14, y0 + 26, t['a'], size=15)
    s.text(x0 + big + 14, y0 - big, t['b'], at='start', bold=True)
    s.text(x0 + big + 14, y0 - big + 22, t['c'], at='start', size=15)
    s.text(530, 470, t['at'], size=15)
    s.text(530, 492, t['so'], size=15)
    s.ring(*at(1, 3), 15, colour=BLUE, width=2, dash='')
    s.line(at(1, 3)[0] + 15, at(1, 3)[1], x0 - 24, y0 - 6, BLUE, 1.4, '4 5')
    return s


def corks(t, num):
    s = Sheet(700, 560)
    at = basin(s, 210, 506, t, num)
    for start, colour in ((1.1, ORANGE), (.9, BLUE)):
        s.line(*at(0, start), *at(LONG, start + LONG * start), colour, 2.2, '7 6')
        s.curve(way(at, lambda x, start=start: path(start, x)), colour, 4)
        s.dot(*at(0, start), colour, 6)
        s.dot(*at(LONG, path(start, LONG)), colour, 7)
    s.text(150, at(0, 1.1)[1] - 18, t['oliver'], at='end', bold=True, size=15)
    s.text(150, at(0, 1.1)[1] + 1, num(1.1), at='end', size=15)
    s.text(150, at(0, .9)[1] + 22, t['alice'], at='end', bold=True, size=15)
    s.text(150, at(0, .9)[1] + 41, num(.9), at='end', size=15)
    s.line(156, at(0, 1.1)[1] - 6, 203, at(0, 1.1)[1] - 1, ORANGE, 1.5)
    s.line(156, at(0, .9)[1] + 16, 203, at(0, .9)[1] + 2, BLUE, 1.5)
    x = at(LONG, 0)[0]
    s.text(x + 14, at(0, 6)[1] + 5, num(6), at='start', bold=True)
    s.text(x + 14, at(0, 2)[1] + 5, num(2), at='start', bold=True)
    s.text(x + 20, at(0, 4.4)[1] + 5, num(4.4), at='start', size=15)
    s.text(x + 20, at(0, 3.6)[1] + 5, num(3.6), at='start', size=15)
    s.text(x + 72, at(0, 4)[1] + 5, t['hat'], at='start', bold=True, size=15)
    s.size(x + 58, at(0, 6)[1], x + 58, at(0, 4)[1])
    s.size(x + 58, at(0, 4)[1], x + 58, at(0, 2)[1])
    s.text(x + 72, at(0, 5)[1] + 5, '2 m', at='start', size=15)
    s.text(x + 72, at(0, 3)[1] + 5, '2 m', at='start', size=15)
    s.line(x + 60, 34, x + 90, 34, GREY, 3, '7 6')
    s.text(x + 98, 32, t['first'], at='start', size=14)
    s.text(x + 98, 50, t['arrow'], at='start', size=14)
    s.line(x + 60, 74, x + 90, 74, GREY, 4)
    s.text(x + 98, 79, t['real'], at='start', size=14)
    return s


def family(t, num):
    s = Sheet(700, 560)
    at = basin(s, 210, 506, t, num, corks=False)
    for start in (.5, .8, .9, .95, 1, 1.05, 1.1, 1.2, 1.5):
        colour = INK if start == 1 else ORANGE if start > 1 else BLUE
        s.curve(way(at, lambda x, start=start: path(start, x)), colour, 3.6 if start == 1 else 2.4)
        s.dot(*at(0, start), colour, 4)
    x = at(LONG, 0)[0]
    s.text(x + 14, at(0, 6)[1] + 5, t['up'], at='start', bold=True, size=15)
    s.text(x + 14, at(0, 5.7)[1] + 7, 'C > 0', at='start', size=15)
    s.text(x + 14, at(0, 4)[1] + 5, t['stick'], at='start', bold=True, size=15)
    s.text(x + 14, at(0, 3.7)[1] + 7, 'C = 0: ' + t['stay'], at='start', size=15)
    s.text(x + 14, at(0, 1.8)[1] + 5, t['down'], at='start', bold=True, size=15)
    s.text(x + 14, at(0, 1.5)[1] + 7, 'C < 0', at='start', size=15)
    s.text(176, at(0, 1.9)[1] + 5, t['start'], at='end', size=15)
    for start, dy, name in ((1.5, 5, ''), (1.1, 1, 'Oliver: '), (.9, 9, 'Alice: '), (.5, 5, '')):
        s.text(176, at(0, start)[1] + dy, name + num(start), at='end', size=15)
    return s


def rows(t, num):
    s = Sheet(700, 560)
    at = basin(s, 210, 506, t, num, corks=False)
    for c, name in ((2, 'steep'), (1, 'along'), (0, 'flat'), (-1, 'low')):
        colour = ORANGE if c == 1 else GREY
        first = max(0, -c)
        s.line(*at(first, first + c), *at(LONG, LONG + c), colour, 1.4, '6 5')
        for k in range(1, 12):
            x = k / 4 + .1
            if x > first + .15:
                stripe(s, at, x, x + c, c, ORANGE if c == 1 else BLUE, 7 if c == 1 else 10, 4 if c == 1 else 3)
        s.text(at(LONG, 0)[0] + 14, at(0, LONG + c)[1] + 5, t[name], at='start', bold=c == 1, size=15)
    return s


def boots(t, num):
    s = Sheet(700, 470)
    v = 190
    x0, y0 = 250, 412

    def at(x, y):
        return x0 + v * x, y0 - v * y
    s.rect(x0, y0 - 2 * v, v, 2 * v, '#eef4fb', INK, 2)
    for i in range(9):
        for j in range(1, 16):
            stripe(s, at, i / 8, j / 8, i / 4, long=9)
    for c, colour in ((.1, BLUE), (.3, BLUE), (.7, GREY), (.9, GREY)):
        s.curve([at(k / 40, trough(c, k / 40)) for k in range(41)], colour, 3.5 if colour == BLUE else 2)
        s.dot(*at(0, c), colour, 5)
        s.dot(*at(1, trough(c, 1)), colour, 5)
    s.size(x0 - 60, at(0, .3)[1], x0 - 60, at(0, .1)[1])
    s.text(x0 - 74, at(0, .2)[1] + 5, '20 cm', at='end', size=15)
    s.size(x0 + v + 16, at(0, 1.3)[1], x0 + v + 16, at(0, 1.1)[1], '20 cm', gap=14)
    s.text(x0 + v + 30, at(0, .95)[1] + 5, t['copy'], at='start', size=15)
    s.text(x0 + v + 30, at(0, 1.9)[1] + 5, t['trough'], at='start', bold=True)
    for k in (0, 1):
        s.text(at(k, 0)[0], y0 + 22, num(k), size=14)
    for k in (0, 1, 2):
        s.text(x0 - 12, at(0, k)[1] + 5, num(k), at='end', size=14)
    s.text(x0 + v / 2, y0 + 46, t['x'], size=15)
    s.text(x0 - 34, at(0, 2)[1] + 5, t['y'], at='end', size=15)
    return s


def box(s, x, y, w, words, fill=SAND, stroke=INK):
    s.rect(x, y, w, 64, fill, stroke, r=9)
    s.text(x + w / 2, y + 27, words[0], bold=True)
    s.text(x + w / 2, y + 49, words[1], size=14)


def road(t, num):
    s = Sheet(700, 300)
    box(s, 12, 118, 206, t['rule'])
    box(s, 260, 118, 178, t['many'])
    box(s, 260, 12, 178, t['pick'], '#fbeee2', ORANGE)
    s.arrow(222, 150, 256, 150, INK, 2)
    s.arrow(349, 80, 349, 114, ORANGE, 2)
    for k, words in enumerate(t['outs']):
        y = 12 + 106 * k
        box(s, 510, y, 178, words)
        s.arrow(442, 150, 506, y + 32, INK, 2)
    return s


def draw(lang, t, num):
    for n, picture in enumerate((field, corks, family, rows, boots, road)):
        picture(t, num).save(f'{n + 1:02d}', lang, t['titles'][n])


assert STARTS == (1.1, 1.0, .9)
both(draw, TEXT)
