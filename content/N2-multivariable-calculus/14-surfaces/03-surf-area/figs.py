"""The eight pictures of N2 14.3, drawn from the numbers in sums.py."""
import sys
from math import cos, hypot, pi, sin
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import RINGS, TENT, boards, lantern, pole, ring, triangles

sys.path.append(str(Path(__file__).resolve().parents[1]))
from round import LINEN, RoundTent, cap, tent  # noqa: E402
from space import Space, steps  # noqa: E402

GREEN = '#3f7d4e'
TEXT = {
    'en': dict(
        bill='the bill: 28.27 m²', ground='the grass under the tent', need='the cloth: about 64.1 m²', one='1 board', four='4 boards', many='16 boards', sum='together', cloth='the cloth itself',
        east='u', north='v', above='the ground from above', tent='the tent', ring='ring', ball='the ball', wall='the wall round it', slices='5 slices of equal height',
        smooth='wall', layer='1 layer', layers='layers', side='cut from the side, much enlarged', top='seen from above', paper='paper', inside='0.076', up='0.0625', corner='corner', middle='middle of the base', wpole='pole of the wall', ppole='pole of the paper',
        road=[('The bill', 'ground is not cloth'), ('Small boards', 'add the poles’ lengths'), ('The whole tent', 'three rings by hand'),
              ('The ball', 'equal slices, equal cloth'), ('The lantern', 'touches and still fails'), ('The reason', 'the poles must agree')],
        titles=['The merchant kneels with his tape beside the tent, Nell stands on the other side: a thick line on the ground is what he measured, the curved line above it is the cloth',
                'The cloth over one square metre, covered by 1, by 4 and by 16 flat boards, each board fixed at the corner nearest to the mast',
                'On the left the ground in three rings of width 1, on the right the same rings on the tent, with the cloth of each',
                'The ball of radius 2 inside a round wall, both cut into five slices of equal height: each slice of the ball needs as much cloth as the slice of the wall beside it',
                'The smooth wall and three folded lanterns with 1, 4 and 16 layers, all at the same size',
                'One triangle of the lantern with 16 layers: from above the middle of its base lies 0.076 inside the wall, and from the side it is only 0.0625 high, so the paper lies flatter than half upright',
                'Bars for the area of the lanterns with 1, 4, 16 and 64 layers, and a line at 6.28 for the wall',
                'Six boxes: the bill, small boards, the whole tent, the ball, the lantern, the reason']),
    'vi': dict(
        bill='hóa đơn: 28,27 m²', ground='mặt cỏ dưới lều', need='vải: khoảng 64,1 m²', one='1 tấm ván', four='4 tấm ván', many='16 tấm ván', sum='cộng lại', cloth='chính tấm vải',
        east='u', north='v', above='mặt đất nhìn từ trên', tent='chiếc lều', ring='vòng', ball='quả bóng', wall='bức tường quanh bóng', slices='5 lát cao bằng nhau',
        smooth='bức tường', layer='1 tầng', layers='tầng', side='cắt ngang, nhìn từ bên, phóng to', top='nhìn từ trên xuống', paper='giấy', inside='0,076', up='0,0625', corner='góc', middle='trung điểm của đáy', wpole='sào của tường', ppole='sào của giấy',
        road=[('Tờ hóa đơn', 'đất không phải là vải'), ('Ván nhỏ', 'cộng độ dài các sào'), ('Cả chiếc lều', 'ba vòng tính tay'),
              ('Quả bóng', 'lát bằng nhau, vải bằng nhau'), ('Chiếc đèn', 'chạm tường mà vẫn sai'), ('Lý do', 'các cây sào phải khớp')],
        titles=['Người bán vải quỳ cầm thước dây cạnh chiếc lều, bà Nell đứng phía bên kia: đường đậm trên mặt đất là thứ ông đã đo, đường cong phía trên là vải',
                'Vải phía trên một mét vuông đất, được phủ bằng 1, 4 và 16 tấm ván phẳng, mỗi tấm gắn ở góc gần cột nhất',
                'Bên trái là mặt đất chia thành ba vòng rộng 1, bên phải là ba vòng ấy trên chiếc lều, có ghi số vải của từng vòng',
                'Quả bóng bán kính 2 nằm trong một bức tường tròn, cả hai cắt thành năm lát cao bằng nhau: mỗi lát của quả bóng cần đúng bằng số vải của lát tường bên cạnh',
                'Bức tường nhẵn và ba chiếc đèn gấp có 1, 4 và 16 tầng, vẽ cùng một cỡ',
                'Một tam giác của chiếc đèn 16 tầng: nhìn từ trên xuống, trung điểm của đáy lùi vào trong tường 0,076, còn nhìn từ bên thì tam giác chỉ cao 0,0625, nên tờ giấy gần nằm hơn là đứng',
                'Các thanh cho diện tích của đèn có 1, 4, 16 và 64 tầng, và vạch 6,28 của bức tường',
                'Sáu ô: tờ hóa đơn, ván nhỏ, cả chiếc lều, quả bóng, chiếc đèn, lý do']),
}


def bill(t, num):
    s = Sheet(700, 300)
    ground, k, x0 = 240, 42, 350
    s.poly([(x0 + k * u, ground - k * (4.5 - u * u / 2)) for u in steps(-3, 3, 50)], SAND)
    s.curve([(x0 + k * u, ground - k * (4.5 - u * u / 2)) for u in steps(-3, 3, 50)], ORANGE, 5)
    s.line(20, ground, 680, ground, INK, 2), s.line(x0 - 3 * k, ground, x0 + 3 * k, ground, BLUE, 8)
    s.add(kit.person('dealer', 170, ground, .9, 1, 30), kit.person('nell', 540, ground, .9, -1))
    s.text(x0, ground + 30, t['ground'], BLUE, bold=True, size=15), s.text(150, 70, t['bill'], BLUE, bold=True)
    s.text(545, 70, t['need'], ORANGE, bold=True)
    return s


def tiles(t, num):
    s = Sheet(700, 376)
    for x0, n, name in ((120, 1, 'one'), (350, 2, 'four'), (580, 4, 'many')):
        p = Space(s, x0 - 30, 292, 92, 122, 20)
        q = lambda u, v, z, p=p: p(u, v, z)  # noqa: E731
        m = 24
        smooth = [[tent(a, c), tent(b, c), tent(b, d), tent(a, d)] for a, b in zip(steps(1, 2, m), steps(1, 2, m)[1:], strict=False)
                  for c, d in zip(steps(1, 2, m), steps(1, 2, m)[1:], strict=False)]
        p.faces(smooth, '#7f6f45', edge='none', width=0, shade=.1)
        h = 1 / n
        plates = []
        for i in range(n):
            for j in range(n):
                u, v = 1 + i * h, 1 + j * h
                z = tent(u, v)[2]
                plates.append([(u + a * h, v + b * h, z - (u * a + v * b) * h) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))])
        plates.sort(key=lambda c: sum(sum(x * y for x, y in zip(r, p.eye, strict=True)) for r in c))
        for c in plates:
            s.poly([q(*r) for r in c], ORANGE, INK, 1.5, .55)
        s.text(x0, 26, t[name], bold=True)
        s.text(x0, 360, t['sum'] + ' ' + num(boards(n), 2), ORANGE, bold=True)
    return s


def rings(t, num):
    s = Sheet(700, 400)
    colours = (ORANGE, BLUE, GREEN)
    s.text(165, 26, t['above'], bold=True), s.text(520, 26, t['tent'], bold=True)
    for r, c in ((3, GREEN), (2, BLUE), (1, ORANGE)):
        s.add(f'<circle cx="165" cy="215" r="{r * 44}" fill="#fff" stroke="none"/><circle cx="165" cy="215" r="{r * 44}" fill="{c}" fill-opacity=".3" stroke="{INK}" stroke-width="1.5"/>')
    for r, c in zip(RINGS, colours, strict=True):
        y = 215 - 44 * r + (22 if r == .5 else 0) + 5
        s.text(165, y, num(ring(r)[0], 2), c, bold=True, size=15)
    p = RoundTent(s, 480, 288, 52, 72)
    shade = {0: '#e9a765', 1: '#7f9ccf', 2: '#8fb598'}
    for k in (2, 1, 0):
        faces = [[cap(a, c), cap(b, c), cap(b, d), cap(a, d)] for a, b in zip(steps(k, k + 1, 4), steps(k, k + 1, 4)[1:], strict=False)
                 for c, d in zip(steps(0, 2 * pi, 40), steps(0, 2 * pi, 40)[1:], strict=False)]
        p.faces(faces, shade[k], edge='none', width=0)
    for r in (1, 2):
        p.on(lambda a, r=r: (r * cos(a), r * sin(a)), -2.6, 3.7, INK, 1.3, 140)
    p.outline()
    for k, (r, c) in enumerate(zip(RINGS, colours, strict=True)):
        y = (76, 150, 265)[k]
        s.text(688, y, num(ring(r)[1], 2), c, at='end', bold=True)
        x1, y1 = p(*cap(r, 1.35))
        s.line(640, y - 5, x1, y1, c, 1.5), s.dot(x1, y1, c, 3)
    return s


def slices(t, num):
    s = Sheet(700, 360)
    k, x0, y0 = 66, 350, 186
    cut = steps(2, -2, 5)
    for i, (a, b) in enumerate(zip(cut, cut[1:], strict=False)):
        colour = (ORANGE, BLUE)[i % 2]
        edge = [hypot(0, max(4 - h * h, 0) ** .5) for h in steps(a, b, 14)]
        pts = [(x0 + k * w, y0 - k * h) for w, h in zip(edge, steps(a, b, 14), strict=True)]
        pts += [(x0 - k * w, y0 - k * h) for w, h in reversed(list(zip(edge, steps(a, b, 14), strict=True)))]
        s.poly(pts, colour, INK, 1.2, .35)
        for side in (-1, 1):
            s.rect(x0 + side * k * 2 - (0 if side > 0 else 12), y0 - k * a, 12, k * (a - b), colour, INK, 1.2, 0, .8)
        s.text(x0, y0 - k * (a + b) / 2 + 5, num(10.05, 2), size=15, bold=True)
        s.text(x0 + 2 * k + 24, y0 - k * (a + b) / 2 + 5, num(10.05, 2), at='start', size=15, bold=True)
    s.text(120, y0 - 5, t['ball'], bold=True), s.line(160, y0 - 10, x0 - 1.72 * k, y0 - 30, INK, 1.2)
    s.text(104, y0 - 136, t['wall'], bold=True), s.line(160, y0 - 120, x0 - 2 * k - 14, y0 - 90, INK, 1.2)
    s.text(600, 342, t['slices'], size=15)
    return s


def lanterns(t, num):
    s = Sheet(700, 268)
    for i, n in enumerate((0, 1, 4, 16)):
        x0 = 92 + 172 * i
        p = Space(s, x0, 184, 76, 20, 24)
        if n:
            p.faces(triangles(8, n), ORANGE, edge=INK, width=(1.2, .9, .5)[i - 1], shade=.7)
            s.text(x0, 28, t['layer'] if n == 1 else f'{n} ' + t['layers'], bold=True), s.text(x0, 248, num(lantern(8, n), 2), ORANGE, bold=True)
        else:
            p.cloth(lambda a, h: (cos(a), sin(a), h), steps(0, 2 * pi, 48), (0, 1), LINEN, edge='none', width=0, shade=.7)
            for h in (0, 1):
                p.curve([(cos(a), sin(a), h) for a in steps(*((0, 2 * pi) if h else (pi + .35, 2 * pi + .35)), 60)], INK, 1.5)
            for a in (.35, pi + .35):
                p.line((cos(a), sin(a), 0), (cos(a), sin(a), 1), INK, 1.5)
            s.text(x0, 28, t['smooth'], bold=True), s.text(x0, 248, num(2 * pi, 2), INK, bold=True)
    return s


def close(t, num):
    s = Sheet(700, 360)
    s.text(165, 26, t['top'], bold=True), s.text(515, 26, t['side'], bold=True)
    k = 390
    x0, y0 = 165, 545

    def q(r, a):
        return x0 + k * r * sin(a), y0 - k * r * cos(a)
    s.curve([q(1, a) for a in steps(-.43, .43, 40)], INK, 3)
    a = pi / 8
    s.poly([q(1, -a), q(1, a), q(1, 0)], ORANGE, INK, 2, .5)
    for b in (-a, a, 0):
        s.dot(*q(1, b), INK, 5)
    s.dot(*q(cos(a), 0), BLUE, 6)
    s.text(x0, q(cos(a), 0)[1] + 28, t['middle'], BLUE, size=15)
    s.text(x0, q(1, 0)[1] - 12, t['corner'], size=15), s.text(x0 - 105, q(1, .27)[1] - 14, t['smooth'], size=15)
    s.line(*q(1, 0), *q(cos(a), 0), INK, 1.5, '4 3')
    s.text(x0 + 112, q(1, 0)[1] - 24, t['inside'], size=15), s.line(x0 + 90, q(1, 0)[1] - 24, x0 + 3, q(.965, 0)[1], GREY, 1.2)
    k2, wall, low = 1500, 520, 200
    deep, high = 1 - cos(a), 1 / 16
    s.line(wall, 60, wall, 330, INK, 4), s.text(wall, 350, t['smooth'], size=15)
    m, c = (wall - k2 * deep, low), (wall, low - k2 * high)
    s.line(*m, *c, ORANGE, 6), s.line(*m, wall, low, GREY, 1.5, '5 5')
    s.dot(*m, BLUE, 6), s.dot(*c, INK, 5)
    s.text(m[0] + 30, low + 20, t['inside'], size=15)
    s.text(wall + 9, low - k2 * high / 2 + 5, t['up'], at='start', size=15)
    mid = ((m[0] + c[0]) / 2, (m[1] + c[1]) / 2)
    size = hypot(deep, high)
    s.arrow(*mid, mid[0] + 72 * high / size, mid[1] + 72 * deep / size, GREEN, 4)
    s.text(wall + 9, mid[1] + 72 * deep / size + 8, t['ppole'], GREEN, at='start', size=15, bold=True)
    s.arrow(wall, 265, wall + 72, 265, GREEN, 4), s.text(wall + 9, 290, t['wpole'], GREEN, at='start', size=15, bold=True)
    s.text(m[0] - 8, m[1] + 22, t['middle'], BLUE, at='end', size=15)
    return s


def bars(t, num):
    s = Sheet(700, 230)
    x0, k = 110, 17
    for i, n in enumerate((1, 4, 16, 64)):
        y = 34 + 42 * i
        s.text(x0 - 12, y + 15, t['layer'] if n == 1 else f'{n} ' + t['layers'], at='end', size=15)
        s.bar(x0, y, k * lantern(8, n), 22, ORANGE, .75)
        s.text(x0 + k * lantern(8, n) + 9, y + 16, num(lantern(8, n), 2), at='start', size=15, bold=True)
    x = x0 + k * 2 * pi
    s.line(x, 22, x, 194, INK, 2, '6 5'), s.text(x, 216, t['smooth'] + ' ' + num(2 * pi, 2), size=15, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


assert round(TENT, 1) == 64.1 and pole(0, 0) == 1


def draw(lang, t, num):
    for i, make in enumerate((bill, tiles, rings, slices, lanterns, close, bars, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
