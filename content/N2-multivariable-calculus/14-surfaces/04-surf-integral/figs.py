"""The seven pictures of N2 14.4, drawn from the numbers in sums.py."""
import sys
from math import cos, pi, radians, sin, sqrt
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import BALL, CORNERS, LEVELS, TILTS, WATER, cut, height, shell, solid

sys.path.append(str(Path(__file__).resolve().parents[1]))
from space import Space, mix, steps  # noqa: E402

GREEN = '#3f7d4e'
WET = '#1f4e9c'
TEXT = {
    'en': dict(
        was='290 grams lighter', sail='the sail', metre='metres', wet='wetness in kg per m²', ground='the ground', square='a square of ground', piece='the piece above it', pole='pole (1, 1, 1)',
        seen='seen from above', side='seen from in front', strips='equal steps of the angle', bad='pins at 12.8 cm', good='pins at 10 cm', swings='swings back', stays='stays',
        shade='the shade, in cm²', pudding='the pudding, in cm³', centre='balance point', rim='rim', A='(1, 0, 0)', B='(0, 1, 0)', C='(0, 0, 1)',
        road=[('The lost soup', 'the water is in the sail'), ('Blotting paper', 'wetness at each height'), ('Four pieces', 'wetness times area'),
              ('From above', 'do not forget the pole'), ('The lamp', 'a fair average'), ('The pudding', 'full inside, lower')],
        titles=['The cook beside her kettle, Oliver on the other side points to a small sail over it that is dark with water near the top',
                'A triangular sail on the points (1, 0, 0), (0, 1, 0) and (0, 0, 1): it is darker near the top, and dashed lines join the places of the same height',
                'The sail flat, cut into four equal triangles with the wetness 2/3 at the top, 1/6 in both lower corners and 1/3 between them',
                'A small square on the ground and the slanted piece of the sail straight above it, with the pole (1, 1, 1)',
                'On the left the half ball in four strips of equal angle: the top strip is small and the lowest is long. On the right two lamp shades on pins: one swings back, one stays tilted',
                'The same half ball in four slices: bars of equal length for the thin shade, and bars that get shorter upward for the full pudding, with the balance points at 10 and 7.5 cm',
                'Six boxes: the lost soup, blotting paper, four pieces, from above, the lamp, the pudding']),
    'vi': dict(
        was='nhẹ đi 290 gam', sail='cánh buồm', metre='mét', wet='độ ướt, kg trên mỗi m²', ground='mặt đất', square='một ô đất', piece='mảnh buồm phía trên', pole='cây sào (1; 1; 1)',
        seen='nhìn từ trên', side='nhìn từ phía trước', strips='các bước góc bằng nhau', bad='chốt ở 12,8 cm', good='chốt ở 10 cm', swings='quay về', stays='đứng yên',
        shade='chao đèn, cm²', pudding='bánh pudding, cm³', centre='điểm cân bằng', rim='miệng', A='(1; 0; 0)', B='(0; 1; 0)', C='(0; 0; 1)',
        road=[('Súp bị hụt', 'nước nằm trong buồm'), ('Giấy thấm', 'độ ướt ở từng độ cao'), ('Bốn mảnh', 'độ ướt nhân diện tích'),
              ('Nhìn từ trên', 'đừng quên cây sào'), ('Chiếc đèn', 'trung bình cho công bằng'), ('Bánh pudding', 'đặc ruột nên thấp hơn')],
        titles=['Bà bếp đứng cạnh nồi súp, Oliver ở phía bên kia chỉ lên cánh buồm nhỏ phía trên, gần đỉnh buồm sẫm màu vì đẫm nước',
                'Cánh buồm tam giác trên ba điểm (1; 0; 0), (0; 1; 0) và (0; 0; 1): càng gần đỉnh càng sẫm, các đường đứt nối những chỗ cao bằng nhau',
                'Cánh buồm trải phẳng, cắt thành bốn tam giác bằng nhau với độ ướt 2/3 ở trên, 1/6 ở hai góc dưới và 1/3 ở giữa',
                'Một ô vuông nhỏ trên mặt đất và mảnh buồm nghiêng ngay phía trên, cùng cây sào (1; 1; 1)',
                'Bên trái là nửa quả bóng chia thành bốn dải có góc bằng nhau: dải trên cùng nhỏ, dải dưới cùng dài. Bên phải là hai chao đèn trên chốt: một chiếc quay về, một chiếc đứng yên khi nghiêng',
                'Nửa quả bóng ấy cắt thành bốn lát: với chao đèn mỏng các thanh dài bằng nhau, với bánh pudding đặc các thanh ngắn dần lên trên, điểm cân bằng ở 10 và 7,5 cm',
                'Sáu ô: súp bị hụt, giấy thấm, bốn mảnh, nhìn từ trên, chiếc đèn, bánh pudding']),
}


def colour(z):
    return mix(WET, .92 - .8 * z)


def bands(n=30):
    """The sail in strips of equal height, each with its wetness."""
    for a, b in zip(steps(0, 1, n), steps(0, 1, n)[1:], strict=False):
        yield (a + b) / 2, [(1 - a, 0, a), (0, 1 - a, a), (0, 1 - b, b), (1 - b, 0, b)]


def soup(t, num):
    s = Sheet(700, 330)
    g = 290
    s.line(20, g, 680, g, INK, 2)
    k, x0, y0 = 196, 350, g
    for z, _ in bands():
        a, b = z - 1 / 60, z + 1 / 60
        s.poly([(x0 - k * (1 - a) * .7, y0 - k * a), (x0 + k * (1 - a) * .7, y0 - k * a), (x0 + k * (1 - b) * .7, y0 - k * b), (x0 - k * (1 - b) * .7, y0 - k * b)], colour(z), colour(z), 1)
    s.poly([(x0 - k * .7, y0), (x0 + k * .7, y0), (x0, y0 - k)], 'none', INK, 2)
    s.line(x0, y0 - k - 8, x0, g, '#7a5a3a', 6)
    for side in (-1, 1):
        s.line(x0 + side * k * .7, g - 12, x0 + side * (k * .7 + 8), g + 8, INK, 5)
    x1, y1 = x0 - 46, 246
    for x in (x1 - 14, x1, x1 + 14):
        s.path(f'M{x} {y1 - 8} q-7 -10 0 -19 q7 -9 0 -19', 'none', GREY, 2)
    s.path(f'M{x1 - 30} {y1} L{x1 - 27} 276 Q{x1 - 25} {g - 4} {x1 - 18} {g - 4} L{x1 + 18} {g - 4} Q{x1 + 25} {g - 4} {x1 + 27} 276 L{x1 + 30} {y1} Z', '#5d6670', INK, 2)
    s.line(x1 - 35, y1, x1 + 35, y1, INK, 5)
    s.add(kit.person(('clara', dict(coat='#8c9aa6', hair='#6b4a2f')), 130, g, 1.25, 1, 10), kit.person('oliver', 570, g, 1.2, -1, 45))
    s.text(x0 + 40, 110, t['sail'], BLUE, at='start', bold=True), s.text(x0, 320, t['was'], ORANGE, bold=True)
    return s


def sail(t, num):
    s = Sheet(700, 360)
    p = Space(s, 270, 236, 205, 118, 20)
    for z, pts in bands(40):
        s.poly([p(*q) for q in pts], colour(z), colour(z), 1)
    for a in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
        p.line((0, 0, 0), a, GREY, 1.5, '4 5')
    p.curve(list(CORNERS) + [CORNERS[0]], INK, 2.5)
    for z in (.25, .5, .75):
        p.line((1 - z, 0, z), (0, 1 - z, z), INK, 1.4, '7 5')
        x, y = p(0, 1 - z, z)
        s.text(x + 14, y + 4, num(z, 1 if z == .5 else 2), at='start', size=15)
    for c, n, dx, dy, at in zip(CORNERS, 'ABC', (-12, 10, 0), (22, 22, -12), ('middle', 'middle', 'middle'), strict=True):
        p.dot(c, INK, 5), p.text(c, t[n], dx, dy, at=at, bold=True)
    for i, z in enumerate((0, .25, .5, .75, 1)):
        s.rect(560, 250 - 44 * i, 30, 26, colour(z), INK, 1), s.text(602, 269 - 44 * i, num(z, 2 if z in (.25, .75) else 0 if z in (0, 1) else 1), at='start', size=15)
    s.text(590, 40, t['wet'], size=15, bold=True)
    return s


def four(t, num):
    s = Sheet(700, 330)
    k, x0, y0 = 300, 350, 296

    def flat(q):
        """East corner on the left, north corner on the right, lengths as on the cloth."""
        return x0 + k * float(q[1] - q[0]) / 2, y0 - k * float(q[2]) * sqrt(3) / 2
    names = {(1, 6): '1/6', (2, 3): '2/3', (1, 3): '1/3'}
    for tri in cut(CORNERS):
        h = height(tri)
        pts = [flat(q) for q in tri]
        s.poly(pts, colour(float(h)), INK, 2)
        x, y = sum(a for a, _ in pts) / 3, sum(b for _, b in pts) / 3
        light = h > .5
        s.dot(x, y, '#ffffff' if light else INK, 4)
        s.text(x, y + 26, names[(h.numerator, h.denominator)], '#ffffff' if light else INK, bold=True)
    for q, n, dx, dy, at in zip(CORNERS, 'ABC', (-12, 12, 14), (4, 4, 4), ('end', 'start', 'start'), strict=True):
        x, y = flat(q)
        s.text(x + dx, y + dy, t[n], at=at, size=15)
    return s


def above(t, num):
    s = Sheet(700, 380)
    p = Space(s, 260, 268, 235, 98, 20)
    for z, pts in bands(40):
        s.poly([p(*q) for q in pts], colour(z), opacity=.45)
    p.curve([(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 0)], GREY, 1.6)
    p.curve(list(CORNERS) + [CORNERS[0]], INK, 2.2)
    a, h = .22, .2
    low = [(a, a), (a + h, a), (a + h, a + h), (a, a + h)]
    s.poly([p(x, y, 0) for x, y in low], GREEN, INK, 1.5, .55)
    s.poly([p(x, y, 1 - x - y) for x, y in low], ORANGE, INK, 2, .9)
    for x, y in low:
        p.line((x, y, 0), (x, y, 1 - x - y), GREY, 1.3, '4 4')
    m = a + h / 2
    c = (m, m, 1 - 2 * m)
    p.arrow(c, tuple(q + .5 for q in c), GREEN, 4)
    x, y = p(*(q + .5 for q in c))
    s.text(x + 12, y + 2, t['pole'] + ', √3', GREEN, at='start', bold=True)
    x, y = p(a + h / 2, a, 1 - 2 * a - h / 2)
    s.text(190, 120, t['piece'], ORANGE, at='end', bold=True), s.line(150, 130, x - 2, y, ORANGE, 1.5)
    x, y = p(a + h / 2, a, 0)
    s.text(176, 262, t['square'], GREEN, at='end', bold=True), s.line(182, 260, x - 2, y, GREEN, 1.5)
    return s


def bowl(k, x0, y0, tilt=0, pin=0):
    """The outline of the half ball with its rim at height 0, turned by tilt around the pin."""
    out = []
    for a in steps(-90, 90, 60):
        x, h = BALL * sin(radians(a)), BALL * cos(radians(a)) - pin
        c, d = cos(radians(tilt)), sin(radians(tilt))
        out.append((x0 + k * (x * c + h * d), y0 - k * (h * c - x * d)))
    return out


def lamp(t, num):
    s = Sheet(700, 330)
    k, x0, y0 = 6.3, 152, 250
    colours = (ORANGE, BLUE, GREEN, GREY)
    for (a, b), c, share in zip(zip(TILTS, TILTS[1:], strict=False), colours, (8, 22, 32, 38), strict=True):
        for side in (-1, 1):
            s.curve([(x0 + side * k * BALL * sin(radians(v)), y0 - k * BALL * cos(radians(v))) for v in steps(a, b, 16)], c, 9)
            s.line(x0, y0, x0 + side * k * (BALL - .6) * sin(radians(b)), y0 - k * (BALL - .6) * cos(radians(b)), GREY, 1, '4 5')
        v = radians((a + b) / 2)
        s.text(x0 + k * (BALL + 2.2) * sin(v), y0 - k * (BALL + 2.2) * cos(v) + 4, f'{share} %', c if c != GREY else INK, at='start', size=15, bold=True)
    s.text(x0, 30, t['strips'], bold=True)
    k = 3.7
    for x, pin, name, word, tilt, faint in ((432, 12.8, 'bad', 'swings', 0, 50), (606, 10, 'good', 'stays', 50, 0)):
        y = 140
        s.poly(bowl(k, x, y, faint, pin), SAND, GREY, 1.5, .55)
        s.poly(bowl(k, x, y, tilt, pin), ORANGE, INK, 2.5, .6)
        s.line(x, 46, x, y, INK, 3), s.dot(x, y, INK, 6)
        s.text(x, 262, t[name], bold=True), s.text(x, 286, t[word], ORANGE if name == 'bad' else GREEN, bold=True)
    s.path('M404 206 q34 22 64 2', 'none', INK, 2), s.arrow(408, 209, 398, 200, INK, 2)
    return s


def halves(t, num):
    s = Sheet(700, 210)
    for x0, rule, name, k, mid, c in ((104, shell, 'shade', .12, 10, ORANGE), (450, solid, 'pudding', .0145, 7.5, BLUE)):
        unit, y0 = 4.3, 160
        half = [(x0 + unit * BALL * cos(radians(a)), y0 - unit * BALL * sin(radians(a))) for a in steps(0, 180, 60)]
        s.poly(half, c, INK, 1.5, .35 if rule is solid else .06)
        if rule is shell:
            s.curve(half, c, 6)
        for a, b in zip(LEVELS, LEVELS[1:], strict=False):
            w = unit * sqrt(BALL ** 2 - a * a)
            s.line(x0 - w, y0 - unit * a, x0 + w, y0 - unit * a, INK, 1.2)
            y = y0 - unit * (a + b) / 2
            s.bar(x0 + 98, y - 8, k * rule(a, b), 16, c, .7)
            s.text(x0 + 105 + k * rule(a, b), y + 5, f'{rule(a, b):.0f}', at='start', size=15)
        s.dot(x0, y0 - unit * mid, INK, 6), s.text(x0, y0 + 30, t['centre'] + ' ' + num(mid, 0 if mid == 10 else 1) + ' cm', size=15, bold=True)
        s.text(x0 + 60, 36, t[name], bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


assert round(WATER, 3) == .289 and pi > 3


def draw(lang, t, num):
    for i, make in enumerate((soup, sail, four, above, lamp, halves, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
