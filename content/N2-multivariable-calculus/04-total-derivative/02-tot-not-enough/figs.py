"""The six pictures of tale 4.2: two models with a jump in the middle, their cuts, and the crest that bends."""
import os
import sys
from math import cos, pi, radians, sin, tan

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mountain import SNOW, STONE, Map, Space, compass, mix
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import first, second

GREEN = '#398d76'
TEXT = {
    'en': dict(
        N='N', E='E', map='the map', model='the model, 20 cm by 20 cm', ways=['to the east', 'to the north', 'to the northeast', 'to the southeast'], cm='cm',
        rise='5 cm', lines=['m = 1', 'm = 0.3', 'm = 0.1'], crest='the crest y = x²', side='way to the east, in units of 10 cm', high='height, in cm', slope='slope',
        road=[('Two cuts', 'slopes 0 and 0'), ('A diagonal', '5 cm, up to O'), ('All straight lines', 'each one comes down'), ('The ant', 'on y = x²: 5 cm'), ('What is missing?', 'one test for all ways')],
        titles=['A square model with two ridges and two trenches that meet in the middle O. Beside it a map whose lines of equal height are rays from O',
                'Four small charts of the height on cuts through O: level, level, 5 cm with a single point at 0, and −5 cm with a single point at 0',
                'Three ramps with the same rise of 5 cm and the ways 1 cm, 5 mm and 1 mm. Their slopes are 5, 10 and 50',
                'A square model with a bent crest and a bent trench that meet in the middle O. Beside it a map whose lines of equal height are parabolas',
                'On the left three straight lines from O cross the crest at 1, 0.3 and 0.1. On the right the heights on the lines, each with its highest point there',
                'Five steps: two cuts, a diagonal, all straight lines, the ant, what is missing']),
    'vi': dict(
        N='bắc', E='đông', map='bản đồ', model='mô hình, 20 cm × 20 cm', ways=['về đông', 'về bắc', 'về đông bắc', 'về đông nam'], cm='cm',
        rise='5 cm', lines=['m = 1', 'm = 0,3', 'm = 0,1'], crest='sống núi y = x²', side='sang đông, mỗi đơn vị 10 cm', high='độ cao, cm', slope='độ dốc',
        road=[('Hai nhát cắt', 'độ dốc 0 và 0'), ('Đường chéo', '5 cm, đến sát O'), ('Mọi đường thẳng', 'đường nào cũng hạ về 0'), ('Con kiến', 'trên y = x²: 5 cm'), ('Còn thiếu gì?', 'một phép thử cho mọi lối')],
        titles=['Một mô hình vuông có hai sống núi và hai rãnh gặp nhau ở điểm giữa O. Bên cạnh là bản đồ có các đường mức là những tia từ O',
                'Bốn biểu đồ nhỏ về độ cao trên các nhát cắt qua O: bằng phẳng, bằng phẳng, 5 cm với một điểm duy nhất ở 0, và −5 cm với một điểm duy nhất ở 0',
                'Ba con dốc cùng lên 5 cm, với quãng đường 1 cm, 5 mm và 1 mm. Độ dốc là 5, 10 và 50',
                'Một mô hình vuông có sống núi cong và rãnh cong gặp nhau ở điểm giữa O. Bên cạnh là bản đồ có các đường mức là parabol',
                'Bên trái, ba đường thẳng từ O cắt sống núi tại 1; 0,3 và 0,1. Bên phải là độ cao trên ba đường, chỗ cao nhất nằm đúng ở đó',
                'Năm bước: hai nhát cắt, đường chéo, mọi đường thẳng, con kiến, điều còn thiếu']),
}


def body(s, x0, y0, cells, f, turn=-24, lean=38):
    """A square model with the side 2 from cells of its own. cells has lists of four places (x, y, height)."""
    q = Space(s, x0, y0, 112, 104, turn, lean)
    def far(cell):
        return -sum(q.near(x, y) for x, y, _ in cell) / 4
    for cell in sorted(cells, key=far):
        z = sum(c[2] for c in cell) / 4
        tone = mix('#8fb3d3', '#f0c9a2', z + .5)
        at = ' '.join(f'{x:.1f},{y:.1f}' for x, y in (q.at(*c) for c in cell))
        s.add(f'<polygon points="{at}" fill="{tone}" stroke="#fff" stroke-width=".5" stroke-linejoin="round"/>')
    q.wall(f, ((-1, -1), (1, -1)), -1, n=60)
    q.wall(f, ((1, -1), (1, 1)), -1, '#c5cace', n=60)
    return q


def rays(n=64, m=5):
    """The first model is made of level rays, so its cells follow the rays."""
    cells = []
    for i in range(n):
        ends = []
        for a in (2 * pi * i / n, 2 * pi * (i + 1) / n):
            c, d = cos(a), sin(a)
            ends.append((c / max(abs(c), abs(d)), d / max(abs(c), abs(d)), c * d))
        (a, b, z), (c, d, w) = ends
        cells += [[(a * j / m, b * j / m, z), (a * (j + 1) / m, b * (j + 1) / m, z), (c * (j + 1) / m, d * (j + 1) / m, w), (c * j / m, d * j / m, w)] for j in range(m)]
    return cells


def bows(n=20, m=24, k=6):
    """The second model is made of level parabolas y = ax^2, so its cells follow them. The strips beside the north axis are cut in k parts."""
    def line(x):
        """The places over one x, from south to north. In O all parabolas meet, and there the height is that of the parabola."""
        near = [radians(-90 + 180 * j / m) for j in range(1, m)]
        middle = [(x, max(-1, min(1, tan(a) * x * x)), sin(2 * a) / 2) for a in near]
        low, high = middle[0][1], middle[-1][1]
        whole = [(x, -1 + (low + 1) * j / k) for j in range(k)], [(x, high + (1 - high) * j / k) for j in range(1, k + 1)]
        south, north = ([(p, q, second(p, q)) for p, q in part] for part in whole)
        return [*south, *((p, q, z if abs(p) < 1e-9 else second(p, q)) for p, q, z in middle), *north]
    lines = [line(2 * i / n - 1) for i in range(n + 1)]
    cells = [[a[j], b[j], b[j + 1], a[j + 1]] for a, b in zip(lines, lines[1:], strict=False) for j in range(len(a) - 1)]
    return [c for c in cells if abs(c[0][1] - c[3][1]) + abs(c[1][1] - c[2][1]) > 1e-9]


def title(s, t, x, y, key):
    s.text(x, y, t[key], GREY, size=14)


def one(s, t, num):
    q = body(s, 188, 180, rays(), first)
    q.dot(0, 0, 0, '#b3261e', 5)
    q.text((0, 0, 0), 'O', -13, 5, colour='#b3261e', bold=True)
    title(s, t, 188, 378, 'model')
    m = Map(s, 530, 184, 130, (-1, 1), (-1, 1))
    for i in range(24):
        a = 2 * pi * i / 24
        c, d = cos(a), sin(a)
        k = 1 / max(abs(c), abs(d))
        z = c * d
        colour, width = (ORANGE, 3.5) if z > .49 else (BLUE, 3.5) if z < -.49 else (INK, 2) if abs(z) < .01 else ('#8fa3b5', 1.3)
        m.line((0, 0), (c * k, d * k), colour, width)
    for x, y, z in ((.72, .72, 5), (-.72, -.72, 5), (.72, -.72, -5), (-.72, .72, -5), (.78, 0, 0), (0, .78, 0), (-.78, 0, 0), (0, -.78, 0)):
        a, b = m.at(x, y)
        s.rect(a - 17, b - 11, 34, 22, SNOW, r=3)
        s.text(a, b + 5, num(z), bold=True)
    m.dot(0, 0, '#b3261e', 6)
    a, b = m.at(0, 0)
    s.rect(a + 12, b - 42, 20, 20, SNOW, r=3, opacity=.9)
    s.text(a + 22, b - 26, 'O', '#b3261e', bold=True)
    title(s, t, 530, 340, 'map')
    compass(s, 640, 358, t, 14)


def two(s, t, num):
    for i, z in enumerate((0, 0, 5, -5)):
        x, y = 62 + 164 * i, 104
        s.line(x - 6, y, x + 134, y, '#c9d0d5', 1.2, '3 4')
        if not i:
            for h in (5, 0, -5):
                s.text(x - 16, y - 9 * h + 5, num(h), GREY, at='end', size=14)
        if z:
            s.poly([(x, y + 78), (x, y - 9 * z), (x + 128, y - 9 * z), (x + 128, y + 78)], STONE, opacity=.8)
            s.line(x, y - 9 * z, x + 58, y - 9 * z, ORANGE if z > 0 else BLUE, 4)
            s.line(x + 70, y - 9 * z, x + 128, y - 9 * z, ORANGE if z > 0 else BLUE, 4)
            s.dot(x + 64, y - 9 * z, '#fff', 5.5)
            s.ring(x + 64, y - 9 * z, 5.5, 5.5, INK, 1.5, '')
        else:
            s.poly([(x, y + 78), (x, y), (x + 128, y), (x + 128, y + 78)], STONE, opacity=.8)
            s.line(x, y, x + 128, y, INK, 4)
        s.dot(x + 64, y, '#b3261e', 6)
        s.text(x + 64, y + (26 if z >= 0 else -14), 'O', bold=True)
        s.text(x + 64, 216, t['ways'][i], size=15)
    s.text(30, 30, t['high'], GREY, at='start', size=14)


def three(s, t, num):
    # 20 points for 1 mm to the side, and 30 points for 1 cm upwards: the ramps are drawn a little too flat
    x = 60
    for way, words, slope in ((200, f"1 {t['cm']}", 5), (100, '5 mm', 10), (20, '1 mm', 50)):
        s.poly([(x, 200), (x + way, 200), (x + way, 50)], '#f6dcc4', ORANGE, 2)
        s.line(x + way, 200, x + way, 50, INK, 2.5)
        s.dot(x, 200, '#b3261e', 5)
        s.text(x - 4, 222, 'O', at='end', bold=True)
        s.text(x + way / 2 + 4, 222, words, size=15, at='middle' if way > 30 else 'start')
        s.text(x + way + 8, 130, t['rise'], at='start', size=15)
        s.text(x + way / 2 + 10, 250, f"{t['slope']} {num(slope)}", bold=True)
        x += way + 110


def parabola(m, k, colour, width):
    """The line y = kx^2 on a map from -1 to 1."""
    end = min(1, (1 / abs(k)) ** .5) if k else 1
    m.s.curve([m.at(end * i / 20, k * (end * i / 20) ** 2) for i in range(-20, 21)], colour, width)


def four(s, t, num):
    q = body(s, 188, 180, bows(), second)
    q.curve([(i / 20, (i / 20) ** 2, .5) for i in range(1, 21)], ORANGE, 2.5)
    q.curve([(-i / 20, (i / 20) ** 2, .5) for i in range(1, 21)], ORANGE, 2.5)
    q.dot(0, 0, 0, '#b3261e', 5)
    q.text((0, 0, 0), 'O', -2, 20, colour='#b3261e', bold=True)
    title(s, t, 188, 378, 'model')
    m = Map(s, 530, 184, 130, (-1, 1), (-1, 1))
    for a in (15, 30, 60, 75):
        for sign in (1, -1):
            parabola(m, sign * tan(radians(a)), '#8fa3b5', 1.3)
    m.line((-1, 0), (1, 0), INK, 2)
    m.line((0, -1), (0, 1), INK, 2)
    parabola(m, 1, ORANGE, 4)
    parabola(m, -1, BLUE, 4)
    for x, y, z in ((.8, .64, 5), (-.8, .64, 5), (.8, -.64, -5), (-.8, -.64, -5), (.82, 0, 0), (0, .8, 0)):
        a, b = m.at(x, y)
        s.rect(a - 15, b - 11, 30, 22, SNOW, r=3)
        s.text(a, b + 5, num(z), bold=True)
    m.dot(0, 0, '#b3261e', 6)
    m.text(0, 0, 'O', 15, 24, colour='#b3261e', bold=True)
    title(s, t, 530, 340, 'map')
    compass(s, 640, 358, t, 14)


def five(s, t, num):
    p = s.plane(50, 300, 250, (0, 1), (0, 1), numbers=True, num=num)
    s.curve([p(i / 30, (i / 30) ** 2) for i in range(31)], ORANGE, 4)
    tones = (INK, BLUE, GREEN)
    places = ((.52, .52), (.72, .216), (.8, .08))
    for m, tone, words, (x, y) in zip((1, .3, .1), tones, t['lines'], places, strict=True):
        s.line(*p(0, 0), *p(1, m), tone, 2.5)
        s.dot(*p(m, m * m), tone, 5.5)
        a, b = p(x, y)
        s.text(a - 6, b - 12, words, tone, at='end' if m == 1 else 'middle', size=15, bold=True)
    s.text(p(0, 0)[0] + 14, p(0, .9)[1], t['crest'], ORANGE, at='start', size=15, bold=True)
    s.dot(*p(0, 0), '#b3261e', 6)
    # the heights: 250 points for one unit to the side, 30 points for 1 cm
    x0, y0 = 400, 300
    s.line(x0, y0, x0 + 262, y0, GREY, 1.5)
    s.line(x0, y0, x0, y0 - 180, GREY, 1.5)
    s.line(x0, y0 - 150, x0 + 262, y0 - 150, ORANGE, 1.5, '5 5')
    for h in (0, 5):
        s.text(x0 - 8, y0 - 30 * h + 5, num(h), GREY, at='end', size=14)
    for v in (.1, .3, 1):
        s.text(x0 + 250 * v, y0 + 20, num(v), GREY, size=14)
    for m, tone in zip((1, .3, .1), tones, strict=True):
        way = sorted({i / 250 for i in range(0, 50)} | {i / 40 for i in range(8, 41)})
        s.curve([(x0 + 250 * x, y0 - 300 * second(x, m * x)) for x in way], tone, 2.5)
        s.dot(x0 + 250 * m, y0 - 150, tone, 5.5)
    s.text(x0 - 20, y0 - 196, t['high'], at='start', size=14)
    s.text(x0 + 125, y0 + 44, t['side'], size=14)
    s.text(p(.5, 0)[0], y0 + 44, t['side'], size=14)
    for words, tone, x, z in zip(t['lines'], tones, (.33, .87, .87), (1.1, 3.9, 1.75), strict=True):
        s.text(x0 + 250 * x, y0 - 30 * z, words, tone, size=15, bold=True)


def draw(lang, t, num):
    for name, size, picture in (('01', 392, one), ('02', 236, two), ('03', 268, three), ('04', 392, four), ('05', 360, five)):
        s = Sheet(700, size)
        picture(s, t, num)
        s.save(name, lang, t['titles'][int(name) - 1])
    s = Sheet(700, 220)
    s.road(t['road'])
    s.save('06', lang, t['titles'][5])


both(draw, TEXT)
