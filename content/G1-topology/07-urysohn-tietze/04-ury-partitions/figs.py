from math import cos, radians, sin

from kit import cat
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CENTRES, OUT, PAINTER2, REACH, WALL, brush, fair_green, green, shares

GREEN = '#2f8f5b'  # always with a label beside it, or as a mixture with blue
TEXT = {
    'en': dict(painter='painter', pillar='pillar', region='regions', river='river', seam='the seam', place='place on the wall', part='green part', equal='equal shares', brush='strength', stack='share', fade='from blue to green over 3 pillar widths',
               only0='share is 0 only at the edge', stops='share stops before the edge', edge='edge of the region', inside='inside', outside='outside', sh='share', pic='picture', prod='share × picture', supp='end of the support',
               before='before', turn1='after turn 1', turn2='after turn 2', keep='only one painter', both_='after both rounds: painter 2', sizes=['large', 'middle', 'small'],
               north='map 1', south='map 2', nomap1='without the south pole', nomap2='without the north pole', np='N', sp='S', sum_='together 1 everywhere', equator='equator: 1/2 and 1/2',
               road_=[('Six regions', 'open, they cover'), ('Equal shares', 'four new leaps'), ('Come in with nothing', 'share grows from 0'), ('Divide by the sum', 'the shares give 1'), ('Stop before', 'support in region'), ('Many pictures', 'become one')],
               titles=['A wall with thirteen pillars, six overlapping regions and a river that is blue on the left and green on the right', 'Steps of the green part at 4.2, 5.8, 6.2 and 7.8', 'Six brushes, and below them six shares that fill the height 1', 'The green part grows from 0 to 1 between the places 4.5 and 7.5, and the river below it',
                       'Two times a share, a picture and their product near the edge of a region', 'Three stages of the wall with regions that become smaller one after the other', 'Two globes with the two shares and a globe with their sum', 'Six steps of the tale']),
    'vi': dict(painter='họa sĩ', pillar='cột', region='vùng', river='sông', seam='chỗ giáp', place='chỗ trên tường', part='phần màu lục', equal='chia đều', brush='độ mạnh', stack='phần', fade='từ lam sang lục, dài ba khoảng cột',
               only0='phần chỉ về 0 ở đúng mép', stops='phần dừng trước mép', edge='mép của vùng', inside='trong vùng', outside='ngoài vùng', sh='phần', pic='tranh', prod='phần × tranh', supp='mép của giá',
               before='lúc đầu', turn1='sau lượt 1', turn2='sau lượt 2', keep='chỉ một họa sĩ', both_='sau cả hai lần thu: họa sĩ 2', sizes=['vùng lớn', 'vùng vừa', 'vùng nhỏ'],
               north='bản đồ 1', south='bản đồ 2', nomap1='trừ cực Nam', nomap2='trừ cực Bắc', np='B', sp='N', sum_='chỗ nào cũng bằng 1', equator='xích đạo: 1/2 và 1/2',
               road_=[('Sáu vùng', 'mở, phủ kín tường'), ('Chia đều', 'thêm bốn chỗ nhảy'), ('Bước vào tay không', 'phần lớn dần từ 0'), ('Chia cho tổng', 'cộng lại bằng 1'), ('Dừng trước mép', 'giá nằm trong vùng'), ('Nhiều bức tranh', 'thành một bức')],
               titles=['Bức tường có mười ba cột, sáu vùng chồng lên nhau và dòng sông bên trái xanh lam, bên phải xanh lục', 'Phần màu lục nhảy bậc ở 4,2; 5,8; 6,2 và 7,8', 'Sáu cây cọ, bên dưới là sáu phần lấp đầy chiều cao 1', 'Phần màu lục tăng từ 0 đến 1 giữa chỗ 4,5 và chỗ 7,5, bên dưới là dòng sông',
                       'Hai lần vẽ phần, tranh và tích của chúng ở gần mép vùng', 'Ba giai đoạn của bức tường, các vùng nhỏ lại lần lượt', 'Hai quả cầu với hai phần và một quả cầu với tổng', 'Sáu bước của truyện']),
}
X0, UNIT = 62, 49
FILLS = [('#2a6fbb', .85), ('#2a6fbb', .5), ('#2a6fbb', .22), (GREEN, .22), (GREEN, .5), (GREEN, .85)]


def at(x):
    return X0 + float(x) * UNIT


def mix(g):
    a, b = (0x2a, 0x6f, 0xbb), (0x4c, 0xb0, 0x5e)
    return '#' + ''.join(f'{round(p + (q - p) * float(g)):02x}' for p, q in zip(a, b, strict=True))


def water(s, y, h, part):
    for k in range(WALL * 10):
        x = k / 10
        s.rect(at(x), y, UNIT / 10 + .6, h, mix(part(x + .05)))


def scale(s, y, num, label):
    for k in range(WALL + 1):
        s.line(at(k), y, at(k), y + 5, GREY, 1.5)
        s.text(at(k), y + 21, num(k), size=14)
    s.text(at(WALL / 2), y + 42, label, size=14)


def wall(t, num):
    s = Sheet(700, 368)
    s.rect(at(0), 24, at(12) - at(0), 122, SAND, INK)
    water(s, 72, 44, lambda x: x > 6)
    for k in range(WALL + 1):
        s.rect(at(k) - 4, 24, 8, 122, '#fff', INK, 1, opacity=.8)
    s.line(at(6), 14, at(6), 156, ORANGE, 3)
    s.text(at(6) + 10, 17, t['seam'], at='start', size=14)
    scale(s, 150, num, t['pillar'])
    for i, c in enumerate(CENTRES):
        y = 222 + 22 * i
        a, b = max(0, c - REACH), min(12, c + REACH)
        s.line(at(a), y, at(b), y, BLUE if i < 3 else GREEN, 5)
        for x, end in ((a, a > 0), (b, b < 12)):
            if end:
                s.add(f'<circle cx="{at(x):.1f}" cy="{y}" r="5" fill="#fff" stroke="{BLUE if i < 3 else GREEN}" stroke-width="2.5"/>')
            else:
                s.dot(at(x), y, BLUE if i < 3 else GREEN, 5)
        s.dot(at(c), y, INK, 9)
        s.text(at(c), y + 5, str(i + 1), '#fff', size=14, bold=True)
    s.text(at(0) + 4, 340, t['region'], at='start', size=14)
    return s


def graph(s, top, bottom, num, label, marks=(0, .5, 1)):
    for v in marks:
        y = bottom - (bottom - top) * v
        s.line(at(0), y, at(12), y, PALE, 1)
        s.text(at(0) - 8, y + 5, num(v), at='end', size=14)
    s.line(at(0), bottom, at(12), bottom, GREY, 1.5)
    s.text(at(0), top - 10, label, at='start', size=14)


def fair(t, num):
    s = Sheet(700, 320)
    top, bottom = 50, 200
    graph(s, top, bottom, num, t['part'])
    leaps = [0, 4.2, 5.8, 6.2, 7.8, 12]
    y0 = None
    for a, b in zip(leaps, leaps[1:], strict=False):
        y = bottom - (bottom - top) * float(fair_green((a + b) / 2))
        if y0 is not None:
            s.line(at(a), y0, at(a), y, GREY, 1.5, '4 4')
        s.line(at(a), y, at(b), y, ORANGE, 3.5)
        y0 = y
        if a:
            s.text(at(a), bottom + 20, num(a), size=14, at='end' if a == 5.8 else 'start' if a == 6.2 else 'middle')
    water(s, 232, 30, fair_green)
    scale(s, 264, num, t['place'])
    return s


def brushes(t, num):
    s = Sheet(700, 440)
    graph(s, 40, 130, num, '', (0, 1))
    s.text(at(0), 13, t['brush'], at='start', size=14)
    grid = [k / 20 for k in range(WALL * 20 + 1)]
    for i in range(6):
        fill, dark = FILLS[i]
        s.curve([(at(x), 130 - 90 * float(brush(i, x))) for x in grid if float(brush(i, x)) > 0 or abs(abs(x - CENTRES[i]) - 2.5) < .01], fill, 2.5)
        s.text(at(CENTRES[i]), 32, str(i + 1), bold=True, size=15)
    low = [0.0] * len(grid)
    graph(s, 200, 370, num, t['stack'])
    for i in range(6):
        high = [a + float(shares(x)[i]) for a, x in zip(low, grid, strict=True)]
        fill, dark = FILLS[i]
        s.poly([(at(x), 370 - 170 * v) for x, v in zip(grid, high, strict=True)] + [(at(x), 370 - 170 * v) for x, v in reversed(list(zip(grid, low, strict=True)))], fill, INK, 1, dark)
        k = CENTRES[i] * 20
        s.text(at(CENTRES[i]), 370 - 170 * (low[k] + high[k]) / 2 + 6, str(i + 1), bold=True)
        low = high
    scale(s, 372, num, t['place'])
    return s


def fade(t, num):
    s = Sheet(700, 330)
    graph(s, 50, 190, num, t['part'])
    s.curve([(at(k / 20), 190 - 140 * float(green(k / 20))) for k in range(WALL * 20 + 1)], ORANGE, 3.5)
    for x in (4.5, 5, 5.5, 6, 6.5, 7, 7.5):
        s.dot(at(x), 190 - 140 * float(green(x)), ORANGE, 5)
    for x in (4.5, 7.5):
        s.line(at(x), 50, at(x), 262, GREY, 1.5, '4 4')
    water(s, 212, 50, green)
    scale(s, 264, num, t['place'])
    s.text(at(0) + 4, 206, t['river'], at='start', size=14)
    s.add(cat(at(10.6), 211, .8))
    s.text(at(3.9), 90, t['fade'], at='end', size=14) if len(t['fade']) < 30 else None
    return s


def stop(t, num):
    s = Sheet(700, 414)
    for n, (x0, cut) in enumerate(((60, 0), (400, .35))):
        s.text(x0 + 120, 24, t['stops' if n else 'only0'], bold=True)
        edge = x0 + 160
        for k, name in enumerate(('sh', 'pic', 'prod')):
            base = 126 + 114 * k
            s.line(x0, base, x0 + 240, base, GREY, 1.5)
            s.text(x0, base - 82, t[name], at='start', size=14)
            pts = []
            for i in range(161):
                d = (160 - i) / 160  # the distance from the edge, 1 is the left end of the picture
                share = max(0, (d - cut) / (1 - cut)) if cut else d
                value = {'sh': share, 'pic': .12 / d if d > .001 else 99, 'prod': .12 * share / d if d > .001 else (.12 if not cut else 0)}[name]
                if value <= .8 if name == 'pic' else True:
                    pts.append((x0 + i, base - 74 * (value if name != 'prod' else value * 4)))
            s.curve(pts, {'sh': BLUE, 'pic': GREY, 'prod': ORANGE}[name], 3)
            if name != 'pic':
                s.line(edge, base, x0 + 240, base, {'sh': BLUE, 'prod': ORANGE}[name], 3)
            if name == 'prod' and not cut:
                s.line(edge, base - 74 * .48, edge, base, ORANGE, 1.5, '4 4')
        s.line(edge, 50, edge, 362, INK, 1.5, '6 5')
        s.text(edge + 2, 382, t['edge'], size=14)
        if cut:
            z = x0 + 160 * (1 - cut)
            s.line(z, 50, z, 390, GREY, 1.5, '3 4')
            s.text(z, 404, t['supp'], size=14)
    return s


def back(t, num):
    s = Sheet(700, 580)
    stages = [('before', [3.8, 5.8, 7.8], [.2, 2.2], (0, .2)), ('turn1', [2, 5.8, 7.8], [.2, 2.2], (2, 2.2)), ('turn2', [2, 4, 7.8], [1.2, 2.2], (4, 4.2))]
    u, x0 = 74, 40
    for n, (name, ends, starts, only) in enumerate(stages):
        y = 40 + 116 * n
        s.text(x0, y - 12, t[name], at='start', bold=True, size=15)
        for i in range(3):
            a, b = ([0] + starts)[i], ends[i]
            row = y + 8 + 22 * i
            small = i < n
            s.line(x0 + a * u, row, x0 + b * u, row, BLUE, 7 if small else 4, '')
            for x in ((a, b) if i else (b,)):
                s.add(f'<circle cx="{x0 + x * u:.1f}" cy="{row}" r="5" fill="#fff" stroke="{BLUE}" stroke-width="2.5"/>')
            s.dot(x0 + CENTRES[i] * u, row, INK, 9)
            s.text(x0 + CENTRES[i] * u, row + 5, str(i + 1), '#fff', size=14, bold=True)
        base = y + 72
        s.line(x0, base, x0 + 8 * u, base, INK, 3)
        a, b = only
        s.line(x0 + a * u, base, x0 + b * u, base, ORANGE, 9)
    s.text(x0 + 2.1 * u + 14, 40 + 116 + 88, t['keep'], size=14, at='start')
    s.text(x0, 392, t['both_'], at='start', bold=True, size=15)
    for k, (a, b) in enumerate(PAINTER2):
        row = 412 + 24 * k
        s.line(x0 + a * u, row, x0 + b * u, row, BLUE, 4 + 2 * k)
        for x in (a, b):
            s.add(f'<circle cx="{x0 + x * u:.1f}" cy="{row}" r="5" fill="#fff" stroke="{BLUE}" stroke-width="2.5"/>')
        s.text(x0 + 6 * u, row + 5, t['sizes'][k], at='start', size=14)
    (_, _), (a, b), (c, d) = PAINTER2
    for x in (a, b, c, d):
        s.line(x0 + x * u, 436 if x in (a, b) else 460, x0 + x * u, 538, GREY, 1.2, '3 4')
    s.curve([(x0, 538), (x0 + a * u, 538), (x0 + c * u, 488), (x0 + d * u, 488), (x0 + b * u, 538), (x0 + 8 * u, 538)], ORANGE, 3)
    s.text(x0 + 2.55 * u, 480, '1', size=14, bold=True)
    s.text(x0 + 6 * u, 526, t['brush'], at='start', size=14)
    for k in range(9):
        s.line(x0 + k * u, 540, x0 + k * u, 545, GREY, 1.5)
        s.text(x0 + k * u, 562, num(k), size=14)
    return s


def globe(t, num):
    s = Sheet(700, 290)
    r = 82

    def share(lat):
        return min(1, max(0, .5 + lat / 90))
    for n, cx in enumerate((115, 350, 585)):
        for k in range(36):
            a, b = radians(-90 + 5 * k), radians(-85 + 5 * k)
            v = share(-87.5 + 5 * k)
            part = [(v, BLUE)] if n == 0 else [(1 - v, ORANGE)] if n == 1 else [(1, '#8a9099')]
            for level, colour in part:
                if level > 0:
                    s.poly([(cx - r * cos(a), 140 - r * sin(a)), (cx + r * cos(a), 140 - r * sin(a)), (cx + r * cos(b), 140 - r * sin(b)), (cx - r * cos(b), 140 - r * sin(b))], colour, opacity=.85 * level)
        s.ring(cx, 140, r, colour=INK, width=2, dash='')
        s.line(cx - r, 140, cx + r, 140, INK, 1.5, '4 4')
        for lat, name in ((90, 'np'), (-90, 'sp')):
            y = 140 - r * lat / 90
            gone = (n == 0 and lat < 0) or (n == 1 and lat > 0)
            s.add(f'<circle cx="{cx}" cy="{y}" r="5" fill="{"#fff" if gone else INK}" stroke="{INK}" stroke-width="2"/>')
            s.text(cx + 14, y + (-4 if lat > 0 else 16), t[name], size=14, at='start')
    s.text(115, 32, t['north'], bold=True)
    s.text(350, 32, t['south'], bold=True)
    s.text(115, 262, t['nomap1'], size=14)
    s.text(350, 262, t['nomap2'], size=14)
    s.text(585, 32, t['sum_'], bold=True, size=15)
    s.text(585, 262, t['equator'], size=14)
    s.text(232, 146, '+', size=26)
    s.text(468, 146, '=', size=26)
    return s


def road(t, num):
    s = Sheet(700, 208)
    s.road(t['road_'])
    return s


def draw(lang, t, num):
    assert OUT < REACH
    for n, (picture, title) in enumerate(zip((wall, fair, brushes, fade, stop, back, globe, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
