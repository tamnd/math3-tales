"""The seven pictures of N2 6.2, drawn from the four heights of the table and from the two rules."""
from itertools import pairwise
from math import cos, radians, sin

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import CORNERS, f, odd, share, walk

WOOD = '#b9a27e'
TEXT = {
    'en': dict(
        n='north', e='east', gap='gap 4 cm', map='heights on the map (cm)', rows='by rows', cols='by columns', climb='climb', result='12 − 8 = 4', result2='10 − 6 = 4',
        first='the first way', second='the second way', one='D grows by the wobble', two='the slope east grows by D′(c)', across='D(x)', post='post', ten='10 m', smaller='smaller and smaller', share='side → wobble ÷ area', wide='wide field: {}', deep='deep field: {}',
        higher='higher', lower='lower', start='start', up='up', down='down', level='level', end='1 m above the start', walk='height on the way (m)',
        road=[('Table', 'one leg hangs'), ('Wobble', '+ − − +'), ('Two counts', 'rows or columns'), ('Divide by area', 'the field shrinks'), ('Any jump?', 'if none, go on'), ('Same number', 'the order is free')],
        titles=['A table whose northwest leg hangs above twisted ground, and a map with the four heights 0, 8, 6 and 18',
                'Two squares with the same four heights. On the left the climbs 8 and 12 to the east, on the right the climbs 6 and 10 to the north',
                'A field at the post with the heights 6, 6.662, 6.51 and 7.2051, and smaller and smaller fields in its southwest corner',
                'The field twice. First Oliver walks to the east and finds the line x = c. Then he walks to the north on this line and finds the place P',
                'A map of the strange ground in two colours, with a wide field whose number is 0.6 and a deep field whose number is -0.6',
                'A walk round a square with the climbs 0, 2, -1 and 0, and a graph of the height, which ends at 1',
                'Six steps: table, wobble, two counts, divide by the area, any jump, same number']),
    'vi': dict(
        n='bắc', e='đông', gap='hở 4 cm', map='độ cao trên bản đồ (cm)', rows='theo hàng', cols='theo cột', climb='lên', result='12 − 8 = 4', result2='10 − 6 = 4',
        first='quãng thứ nhất', second='quãng thứ hai', one='D tăng thêm độ kênh', two='độ dốc về đông tăng thêm D′(c)', across='D(x)', post='cột', ten='10 m', smaller='nhỏ dần', share='cạnh → độ kênh ÷ diện tích', wide='thửa rộng: {}', deep='thửa sâu: {}',
        higher='cao hơn', lower='thấp hơn', start='xuất phát', up='lên', down='xuống', level='đi ngang', end='cao hơn lúc đầu 1 m', walk='độ cao trên đường đi (m)',
        road=[('Chiếc bàn', 'một chân bị hở'), ('Độ kênh', '+ − − +'), ('Hai cách tính', 'theo hàng, theo cột'), ('Chia cho diện tích', 'ruộng co lại'), ('Có gì nhảy không?', 'không thì đi tiếp'), ('Cùng một số', 'thứ tự nào cũng được')],
        titles=['Một chiếc bàn có chân tây bắc hở trên mặt đất vặn, và bản đồ với bốn độ cao 0, 8, 6 và 18',
                'Hai ô vuông có cùng bốn độ cao. Bên trái là hai mức lên 8 và 12 về đông, bên phải là hai mức lên 6 và 10 về bắc',
                'Thửa ruộng ở chân cột với các độ cao 6, 6,662, 6,51 và 7,2051, và những thửa nhỏ dần ở góc tây nam',
                'Thửa ruộng vẽ hai lần. Trước hết Oliver đi về đông và tìm ra đường x = c. Sau đó cậu đi về bắc trên đường ấy và tìm ra chỗ P',
                'Bản đồ hai màu của mặt đất kỳ lạ, có một thửa rộng cho số 0,6 và một thửa sâu cho số -0,6',
                'Một vòng quanh ô vuông với các mức lên 0, 2, -1 và 0, và đồ thị độ cao kết thúc ở 1',
                'Sáu bước: chiếc bàn, độ kênh, hai cách tính, chia cho diện tích, có gì nhảy không, cùng một số']),
}
SW, SE, NW, NE = (CORNERS[k] for k in ('sw', 'se', 'nw', 'ne'))


def compass(s, t, x, y):
    s.arrow(x, y, x, y - 42, INK, 2, head=9)
    s.arrow(x, y, x + 42, y, INK, 2, head=9)
    s.text(x, y - 49, t['n'], size=14)
    s.text(x + 47, y + 5, t['e'], at='start', size=14)


def table(t, num):
    s = Sheet(700, 360)
    a, b = radians(12), radians(40)

    def at(x, y, z):
        return 118 + 175 * x * cos(a) + 130 * y * cos(b), 290 + 175 * x * sin(a) - 130 * y * sin(b) - 5.6 * z

    def ground(x, y):
        return SW * (1 - x) * (1 - y) + SE * x * (1 - y) + NW * (1 - x) * y + NE * x * y

    def plane(x, y):
        return SW + (SE - SW) * x + (NE - SE) * y
    low, high = -.15, 1.15
    edge = [(low, low), (high, low), (high, high), (low, high), (low, low)]
    outline = [at(u + (w - u) * k / 12, v + (q - v) * k / 12, ground(u + (w - u) * k / 12, v + (q - v) * k / 12)) for (u, v), (w, q) in pairwise(edge) for k in range(12)]
    s.poly(outline, SAND, GREY, 1.5)
    for j in range(1, 6):
        v = low + (high - low) * j / 6
        s.line(*at(low, v, ground(low, v)), *at(high, v, ground(high, v)), '#d8cfbd', 1.2)
        s.line(*at(v, low, ground(v, low)), *at(v, high, ground(v, high)), '#d8cfbd', 1.2)
    tall = 16
    for x, y in ((0, 1), (1, 1), (0, 0), (1, 0)):
        s.line(*at(x, y, plane(x, y)), *at(x, y, plane(x, y) + tall), WOOD, 7)
    s.poly([at(x, y, plane(x, y) + tall) for x, y in ((-.06, -.06), (1.06, -.06), (1.06, 1.06), (-.06, 1.06))], '#cdb994', INK, 1.5, .3)
    x, y = at(0, 1, NW)
    top = at(0, 1, plane(0, 1))[1]
    s.line(x, y, x, top, ORANGE, 5)
    s.line(x - 8, (y + top) / 2, 92, (y + top) / 2, GREY, 1.3)
    s.text(87, (y + top) / 2 + 5, t['gap'], at='end', size=15, bold=True)
    x0, y0, u = 500, 265, 140
    s.text(x0 + u / 2, 40, t['map'], bold=True, size=15)
    s.rect(x0, y0 - u, u, u, SAND, INK, 1.5)
    for i, j, v, colour in ((0, 0, SW, INK), (1, 0, SE, INK), (0, 1, NW, ORANGE), (1, 1, NE, INK)):
        s.dot(x0 + i * u, y0 - j * u, colour, 7)
        s.text(x0 + i * u + (16 if i else -16), y0 - j * u + (22 if j == 0 else -8), v, at='start' if i else 'end', bold=True)
    compass(s, t, x0 + 48, y0 - 50)
    return s


def bills(t, num):
    s = Sheet(700, 330)
    u, y0 = 170, 240
    for x0, word, rows in ((85, t['rows'], True), (440, t['cols'], False)):
        s.text(x0 + u / 2, 30, word, bold=True)
        s.rect(x0, y0 - u, u, u, SAND)
        for i, j, v in ((0, 0, SW), (1, 0, SE), (0, 1, NW), (1, 1, NE)):
            s.dot(x0 + i * u, y0 - j * u, INK, 6)
            s.text(x0 + i * u + (16 if i else -16), y0 - j * u + (20 if j == 0 else -8), v, at='start' if i else 'end', bold=True)
        if rows:
            for j, v in ((0, SE - SW), (1, NE - NW)):
                s.arrow(x0 + 10, y0 - j * u, x0 + u - 10, y0 - j * u, ORANGE, 3)
                s.text(x0 + u / 2, y0 - j * u + (-10 if j == 0 else 24), f"{t['climb']} {v}")
        else:
            for i, v in ((0, NW - SW), (1, NE - SE)):
                s.arrow(x0 + i * u, y0 - 10, x0 + i * u, y0 - u + 10, BLUE, 3)
                s.text(x0 + i * u + (-10 if i else 10), y0 - u / 2 + (-16 if i else 26), f"{t['climb']} {v}", at='end' if i else 'start')
        s.text(x0 + u / 2, 300, t['result'] if rows else t['result2'], bold=True, size=18)
    return s


def shrink(t, num):
    s = Sheet(700, 370)
    x0, y0, u = 130, 310, 250
    s.rect(x0, y0 - u, u, u, SAND, INK, 2)
    for k, shade in ((2, '#e6dcc6'), (4, '#d8c9a8'), (8, '#c8b48a'), (16, WOOD)):
        s.rect(x0, y0 - u / k, u / k, u / k, shade, INK, 1.2)
    for i, j in ((0, 0), (1, 0), (0, 1), (1, 1)):
        x, y = x0 + i * u, y0 - j * u
        v = f(1 + i / 10, 2 + j / 10)
        s.dot(x, y, ORANGE if i == j == 0 else INK, 6)
        s.text(x + (14 if i else -14), y + (20 if j == 0 else -6), num(v, 4 if i and j else (0 if not i and not j else (3 if i else 2))), at='start' if i else 'end', bold=True)
    s.text(x0 - 14, y0 - 4, t['post'], at='end', size=15)
    s.size(x0, y0 + 34, x0 + u, y0 + 34)
    s.text(x0 + u + 14, y0 + 39, t['ten'], at='start', size=15)
    s.arrow(x0 + u * .8, y0 - u * .8, x0 + u * .18, y0 - u * .18, ORANGE, 3)
    s.text(x0 + u * .42, y0 - u * .84, t['smaller'], size=15)
    s.text(458, 130, t['share'], at='start', bold=True)
    for k, (side, v, d) in enumerate((('0.1', 3.31, 2), ('0.01', 3.0301, 4), ('0.001', 3.003001, 6))):
        y = 164 + 30 * k
        s.text(560, y, side if t['n'] == 'north' else side.replace('.', ','), at='end')
        s.arrow(570, y - 5, 592, y - 5, GREY, 1.5, head=8)
        s.text(600, y, num(v, d), at='start', bold=True)
    return s


def two_ways(t, num):
    s = Sheet(700, 350)
    u, y0, c, d = 190, 270, .56, .45
    for x0, word, below in ((90, t['first'], t['one']), (430, t['second'], t['two'])):
        s.text(x0 + u / 2, 30, word, bold=True)
        s.text(x0 + u / 2, y0 + 58, below, size=15)
        s.rect(x0, y0 - u, u, u, SAND, INK, 1.5)
        for w, h, at in ((-10, 20, 'a'), (u + 8, 20, 'a + h')):
            s.text(x0 + w, y0 + h, at, size=15)
        s.text(x0 - 10, y0 - 2, 'b', at='end', size=15)
        s.text(x0 - 10, y0 - u + 8, 'b + k', at='end', size=15)
        s.line(x0 + c * u, y0, x0 + c * u, y0 - u, ORANGE if x0 < 400 else GREY, 2 if x0 < 400 else 1.5, '6 5')
        s.text(x0 + c * u, y0 + 20, 'c', ORANGE, bold=True)
    for k in (.14, .28, .42, .7, .84):
        s.line(90 + k * u, y0 - 4, 90 + k * u, y0 - u + 4, '#cbbf9f', 1.5)
    s.arrow(90 + 6, y0 - u / 2, 90 + u - 6, y0 - u / 2, BLUE, 4)
    s.text(90 + .28 * u, y0 - u / 2 - 14, t['across'], BLUE, bold=True, size=15)
    x = 430 + c * u
    s.arrow(x, y0 - 6, x, y0 - u + 6, BLUE, 4)
    s.line(430, y0 - d * u, x, y0 - d * u, GREY, 1.5, '4 4')
    s.text(420, y0 - d * u + 5, 'd', ORANGE, at='end', bold=True)
    s.dot(x, y0 - d * u, ORANGE, 8)
    s.text(x + 16, y0 - d * u + 6, 'P', at='start', bold=True)
    return s


def strange(t, num):
    s = Sheet(700, 430)
    cx, cy, u, n = 235, 215, 190, 38
    for i in range(n):
        for j in range(n):
            x, y = -1 + (2 * i + 1) / n, -1 + (2 * j + 1) / n
            v = odd(x, y)
            w = 2 * u / n
            s.add(f'<rect x="{cx + (x * u) - w / 2:.1f}" y="{cy - y * u - w / 2:.1f}" width="{w + .3:.1f}" height="{w + .3:.1f}" fill="{ORANGE if v > 0 else BLUE}" fill-opacity="{min(.62, abs(v) * 2.2):.2f}"/>')
    s.line(cx - u - 8, cy, cx + u + 8, cy, INK, 1.5)
    s.line(cx, cy + u + 8, cx, cy - u - 8, INK, 1.5)
    for k in (1, 2, 4):
        s.rect(cx, cy - .45 * u / k, .9 * u / k, .45 * u / k, 'none', INK, 2)
        s.rect(cx, cy - .9 * u / k, .45 * u / k, .9 * u / k, 'none', INK, 2, opacity=1)
    for h, k in ((.9, .45), (.45, .9)):
        s.dot(cx + h * u, cy - k * u, INK, 5)
    for y, h, k, word in ((150, 2, 1, t['wide']), (70, 1, 2, t['deep'])):
        s.text(460, y, word.format(num(float(share(h, k)), 1)), at='start', bold=True)
    s.line(452, 145, cx + .9 * u + 8, cy - .45 * u - 2, GREY, 1.3)
    s.line(452, 65, cx + .45 * u + 8, cy - .9 * u + 2, GREY, 1.3)
    for y, colour, word in ((250, ORANGE, t['higher']), (280, BLUE, t['lower'])):
        s.rect(460, y - 14, 18, 18, colour, r=3, opacity=.5)
        s.text(488, y, word, at='start', size=15)
    compass(s, t, 480, 380)
    return s


def round_walk(t, num):
    s = Sheet(700, 330)
    x0, y0, u = 80, 250, 160
    climbs = [int(v) for v in walk(lambda x, y: y, lambda x, y: 2 * x)]
    s.rect(x0, y0 - u, u, u, SAND)
    places = [(0, 0), (1, 0), (1, 1), (0, 1), (0, 0)]
    for (a, b), (c, d), v in zip(places[:-1], places[1:], climbs, strict=True):
        dx, dy = (c - a), (d - b)
        s.arrow(x0 + a * u + 9 * dx, y0 - b * u - 9 * dy, x0 + c * u - 9 * dx, y0 - d * u + 9 * dy, BLUE, 3)
        mx, my = x0 + (a + c) / 2 * u, y0 - (b + d) / 2 * u
        s.text(mx + (16 * dy), my + (26 if dx > 0 else -12 if dx < 0 else 5), num(v, 0, sign=True) if v else '0', at='middle' if dx else ('start' if dy > 0 else 'end'), bold=True)
    for a, b in places[:4]:
        s.dot(x0 + a * u, y0 - b * u, INK, 6)
    s.dot(x0, y0, ORANGE, 8)
    s.text(x0 - 10, y0 + 30, t['start'], size=15)
    gx, gy, w, v = 380, 250, 65, 75
    s.text(gx - 20, 36, t['walk'], at='start', size=15)
    for j in range(3):
        s.line(gx, gy - j * v, gx + 4 * w, gy - j * v, '#e6e6e6', 1)
        s.text(gx - 12, gy - j * v + 5, j, '#666', at='end', size=14)
    points = [(gx, gy)]
    for k, c in enumerate(climbs, 1):
        points.append((gx + k * w, points[-1][1] - c * v))
    s.curve(points, BLUE, 3.5)
    s.dot(*points[0], ORANGE, 8)
    s.dot(*points[-1], ORANGE, 8)
    s.line(points[0][0], points[0][1], points[-1][0], points[0][1], GREY, 1.5, '5 5')
    s.size(points[-1][0] + 16, points[0][1], points[-1][0] + 16, points[-1][1])
    s.text(gx + 4 * w + 22, gy + 32, t['end'], at='end', size=15, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((table, bills, shrink, two_ways, strange, round_walk, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
