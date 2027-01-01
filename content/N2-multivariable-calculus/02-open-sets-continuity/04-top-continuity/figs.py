"""The eight pictures of N2 2.4: the table by the post, the old wall and its ditch, and the wet grass, from sums.py."""
from math import cos, hypot, log10, pi, sin, sqrt
from random import Random

from sheet import BLUE, GREY, INK, ORANGE, SAND, Plane, Sheet, both
from sums import front, straight, wall

GRASS, WOOD = '#dcebd0', '#8a6237'
WALL, WATER = ('#f3e3c6', '#e3bf88', '#cf9a52'), ('#dfe9f5', '#b9d0ea', '#8fb4dc')
TEXT = {
    'en': dict(demand='demand', strip='less than 0.1 up or down', answer='answer', ground='the ground', map='the map', steps='x', height='height', ways=['y = x', 'y = 2x', 'y = 10x'], wall='wall', ditch='ditch', north='north', cuts=['y = 1', 'y = 1/2', 'y = 1/4'], crest='crest',
               grounds=['before the house', 'behind the house'], far='distance', goat='goat', east='x', up='y', divide='divide', harm=['lower number 0', 'only at the post'], wet='wet', dry='dry', level='height c',
               ask=[('Is there a', 'division by 0?'), ('Do two ways give', 'two numbers?'), ('Is there a bound', 'by the distance?')], result=[('continuous:', 'put the place in'), ('there is', 'no limit'), ('the limit', 'is there')], yes='yes', no='no', again='look for stranger ways',
               titles=['The height of the ground in a strip round 0, and the circle on the map that belongs to it', 'The heights along three straight ways, over the places from 10 to a thousandth of a step', 'Map of the wall and the ditch with the goat on the crest and three straight ways',
                       'Three cuts through the wall and the ditch. The heights are one half and the widths shrink', 'Many heights over their distance to the post, for both grounds', 'The rule built from x and y by products, a sum and a division', 'A hollow with its contour line from above and in a cut, with three sheep in the wet', 'Three questions about a limit and their answers']),
    'vi': dict(demand='mức bác đưa ra', strip='lệch chưa đến 0,1', answer='câu đáp', ground='mặt đất', map='bản đồ', steps='x', height='độ cao', ways=['y = x', 'y = 2x', 'y = 10x'], wall='bờ đất', ditch='rãnh', north='phía bắc', cuts=['y = 1', 'y = 1/2', 'y = 1/4'], crest='sống bờ',
               grounds=['trước nhà', 'sau nhà'], far='khoảng cách', goat='con dê', east='x', up='y', divide='chia', harm=['mẫu số bằng 0', 'chỉ ở cây cọc'], wet='ướt', dry='khô', level='độ cao c',
               ask=[('Có phép chia', 'cho 0 không?'), ('Có hai lối cho', 'hai số khác nhau?'), ('Có chặn trên theo', 'khoảng cách không?')], result=[('liên tục:', 'thay số vào là xong'), ('không có', 'giới hạn'), ('có', 'giới hạn')], yes='có', no='không', again='tìm lối lạ hơn',
               titles=['Độ cao mặt đất trong một dải quanh số 0, và vòng tròn tương ứng trên bản đồ', 'Độ cao dọc theo ba lối thẳng, từ chỗ 10 bước đến chỗ một phần nghìn bước', 'Bản đồ bờ đất và rãnh, con dê ở trên sống bờ, cùng ba lối thẳng',
                       'Ba nhát cắt ngang bờ đất và rãnh. Chiều cao là một phần hai, chiều rộng thu hẹp lại', 'Nhiều độ cao vẽ theo khoảng cách đến cây cọc, cho cả hai mảnh đất', 'Quy tắc được ghép từ x và y bằng phép nhân, phép cộng và phép chia', 'Một vùng trũng cùng đường mức, nhìn từ trên xuống và cắt ngang, có ba con cừu ở chỗ ướt', 'Ba câu hỏi về một giới hạn và các câu trả lời']),
}


def sheep(s, x, y, k=1.0, dark='#4b423b'):
    """A small sheep that looks to the right; (x, y) is her middle."""
    legs = ''.join(f'<path d="M{a} 5V13" stroke="{dark}" stroke-width="2.6" stroke-linecap="round"/>' for a in (-6, -2, 4, 8))
    wool = ''.join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="#fffdf6" stroke="#8f8672" stroke-width="1.1"/>' for a, b, r in ((-8, 0, 6), (-3, -5, 6), (4, -5, 6), (8, 1, 6), (0, 3, 7)))
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({k})">{legs}{wool}<ellipse cx="1" cy="-1" rx="9" ry="5" fill="#fffdf6"/><ellipse cx="15" cy="-5" rx="5" ry="6.5" fill="{dark}"/><circle cx="16.5" cy="-7" r="1.1" fill="#fff"/></g>')


def goat(s, x, y, k=1.0, look=1):
    """The goat walks; (x, y) is between her feet."""
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({k * look} {k})"><path d="M-7 -2V7M-3 -2V7M4 -2V7M8 -2V7" stroke="#5a5147" stroke-width="2.6" stroke-linecap="round"/>'
          '<path d="M-10 0C-12 -12 -4 -17 4 -16L9 -25C12 -28 18 -25 20 -20L13 -16C12 -8 11 -3 9 0Z" fill="#cfc4ae" stroke="#5a5147" stroke-width="1.3"/>'
          '<path d="M10 -26C8 -32 4 -34 1 -33M13 -27C12 -33 9 -36 6 -37" fill="none" stroke="#5a5147" stroke-width="1.8" stroke-linecap="round"/>'
          '<path d="M17 -18l-1 6" stroke="#5a5147" stroke-width="1.6"/><circle cx="14" cy="-22" r="1.2" fill="#3b3a36"/><path d="M7 -11l6 1-1 6h-6z" fill="#d6a531" stroke="#5a5147" stroke-width=".8"/></g>')


def post(s, x, y):
    s.rect(x - 3, y - 7, 6, 14, WOOD, r=1)


def bump(x):
    """A ground for the first picture."""
    return .34 * x + .22 * x ** 2 - .3 * x ** 3


def demand(t, num):
    s = Sheet(700, 300)
    p = Plane(190, 150, 150, 420)
    xs = [k / 100 for k in range(-100, 101)]
    good = next(k / 100 for k in range(1, 100) if max(abs(bump(k / 100)), abs(bump(-k / 100))) >= .1) - .01
    s.rect(40, p(0, .1)[1], 300, 84, '#dbe7f5', r=0)
    for h in (.1, -.1):
        s.line(40, p(0, h)[1], 340, p(0, h)[1], BLUE, 1.6)
        s.text(32, p(0, h)[1] + 5, num(h), at='end', size=14)
    s.text(32, 155, '0', at='end', size=14)
    s.line(40, 150, 340, 150, GREY, 1.3)
    s.curve([p(x, bump(x)) for x in xs if abs(bump(x)) < .32], WOOD, 4)
    for x in (-good, good):
        s.line(p(x, 0)[0], 102, p(x, 0)[0], 222, ORANGE, 2, '6 5')
    s.line(p(-good, 0)[0], 222, p(good, 0)[0], 222, ORANGE, 4)
    s.text(190, 244, t['answer'], ORANGE, bold=True)
    post(s, 190, 150)
    s.text(84, 84, t['demand'], BLUE, at='start', bold=True)
    s.text(84, 62, t['strip'], BLUE, at='start', size=15)
    s.text(190, 290, t['ground'], size=15)
    s.rect(400, 20, 270, 240, GRASS, r=0)
    r = good * 150
    s.add(f'<circle cx="535" cy="140" r="{r:.1f}" fill="#fbe9d3"/>')
    s.ring(535, 140, r, colour=ORANGE, width=3, dash='')
    s.rect(521, 126, 28, 28, '#fff', INK, 2, r=3)
    for a in (-10, 10):
        for b in (-10, 10):
            s.dot(535 + a, 140 + b, INK, 2.4)
    post(s, 535, 140)
    s.text(535, 140 - r - 12, t['answer'], ORANGE, bold=True)
    s.text(535, 290, t['map'], size=15)
    return s


def three_ways(t, num):
    s = Sheet(700, 290)

    def at(z, h):  # z is the number of tens by which one is nearer
        return 90 + 120 * (z + 1), 220 - 320 * h
    for z in range(-1, 4):
        x = at(z, 0)[0]
        s.line(x, 50, x, 220, '#e6e6e6', 1)
        s.text(x, 242, num(10.0 ** -z, max(z, 0)), size=14)
    for h in (0, .25, .5):
        s.line(90, at(0, h)[1], 630, at(0, h)[1], GREY if h == 0 else '#e6e6e6', 1.3 if h == 0 else 1)
        s.text(80, at(0, h)[1] + 5, num(h), at='end', size=14)
    s.text(40, 30, t['height'], at='start', size=15)
    s.text(600, 242, 'x', italic=True)
    for m, colour, name in zip((1, 2, 10), (INK, BLUE, ORANGE), t['ways'], strict=True):
        s.curve([at(k / 50, straight(m, 10 ** (-k / 50))) for k in range(-50, 171)], colour, 3)
        x, y = at(2 * log10(m), .5)
        s.dot(x, y, colour, 5)
        s.text(x - (8 if m == 1 else -8 if m == 2 else 0), y - 14, name, colour, bold=True, at={1: 'end', 2: 'start', 10: 'middle'}[m])
    s.arrow(430, 268, 650, 268, GREY, 1.8)
    post(s, 666, 268)
    return s


def band(p, c, side, top):
    """The places where the wall is at least as high as c: between two parabolas."""
    lo, hi = (1 - sqrt(1 - 4 * c * c)) / (2 * c), (1 + sqrt(1 - 4 * c * c)) / (2 * c)
    ys = [top * k / 40 for k in range(-40, 41)]
    return [p(side * lo * y * y, y) for y in ys] + [p(side * hi * y * y, y) for y in reversed(ys)]


def wall_map(t, num):
    s = Sheet(700, 380)
    p = Plane(350, 185, 150)
    s.add('<clipPath id="wall"><rect x="20" y="15" width="660" height="340"/></clipPath><g clip-path="url(#wall)">')
    s.rect(20, 15, 660, 340, GRASS, r=0)
    for c, a, b in zip((.25, .4, .48), WALL, WATER, strict=True):
        s.poly(band(p, c, 1, 1.25), a)
        s.poly(band(p, c, -1, 1.25), b)
    for m, colour in ((1, INK), (2, BLUE), (.5, INK)):
        s.line(*p(-2.4, -2.4 * m), *p(2.4, 2.4 * m), colour if m != .5 else INK, 2)
    s.curve([p(y * y, y) for y in (k / 40 for k in range(-52, 53))], ORANGE, 3.5)
    s.add('</g>')
    s.rect(20, 15, 660, 340, 'none', INK, 1.5, r=0)
    for m in (1, 2):
        s.dot(*p(1 / m ** 2, 1 / m), ORANGE, 6)
    post(s, *p(0, 0))
    goat(s, *p(.49, -.7), .9)
    s.text(*p(1.35, -.85), t['wall'], WOOD, bold=True, size=18)
    s.text(*p(-1.3, -.5), t['ditch'], BLUE, bold=True, size=18)
    for m, x, y, at in ((1, 1.13, .95, 'start'), (2, .44, 1.04, 'end')):
        s.text(*p(x, y), t['ways'][m - 1], bold=True, at=at, size=15)
    s.text(*p(1.95, .72), 'y = x/2', bold=True, size=15)
    for x in (-2, -1, 1, 2):
        s.line(p(x, 0)[0], 355, p(x, 0)[0], 361, INK, 1.5)
        s.text(p(x, 0)[0], 377, num(x), size=14)
    s.text(350, 377, '0', size=14)
    for y in (-1, 1):
        s.line(14, p(0, y)[1], 20, p(0, y)[1], INK, 1.5)
        s.text(12, p(0, y)[1] + 5, num(y), size=14, at='end') if y == 1 else s.text(12, p(0, y)[1] - 6, num(y), size=14)
    return s


def cuts(t, num):
    s = Sheet(700, 250)
    for j, (y, name) in enumerate(zip((1, .5, .25), t['cuts'], strict=True)):
        p = Plane(135 + 220 * j, 120, 46, 170)
        xs = sorted({k / 100 for k in range(-210, 211)} | {k / 1600 for k in range(-400, 401)})
        ups, downs = [x for x in xs if x >= 0], [x for x in xs if x <= 0]
        s.poly([p(0, 0), *[p(x, wall(x, y)) for x in ups], p(2.1, 0)], WALL[1])
        s.poly([p(-2.1, 0), *[p(x, wall(x, y)) for x in downs], p(0, 0)], WATER[1])
        s.line(*p(-2.1, 0), *p(2.1, 0), GREY, 1.2)
        s.curve([p(x, wall(x, y)) for x in xs], WOOD, 2.6)
        s.dot(*p(y * y, .5), ORANGE, 5)
        for x in (-2, -1, 1, 2):
            s.line(*p(x, 0), p(x, 0)[0], 126, GREY, 1.2)
            s.text(p(x, 0)[0], 142 if x > 0 else 110, num(x), size=14)
        s.text(135 + 220 * j, 240, name, bold=True)
    for h in (.5, -.5):
        s.line(38, 120 - 170 * h, 674, 120 - 170 * h, GREY, 1.2, '4 5')
        s.text(34, 125 - 170 * h, num(h), at='end', size=14)
    s.text(34, 125, '0', at='end', size=14)
    return s


def clouds(t, num):
    s, rng = Sheet(700, 340), Random(4)
    for j, name in enumerate(t['grounds']):
        p = Plane(60 + 345 * j, 165, 270, 130)
        s.line(*p(0, 0), *p(1.03, 0), GREY, 1.3)
        s.line(*p(0, -1), *p(0, 1), GREY, 1.3)
        for h in (-1, -.5, 0, .5, 1):
            s.text(p(0, 0)[0] - 8, p(0, h)[1] + 5, num(h), at='end', size=14)
        s.line(*p(0, -1), *p(1.03, -1), GREY, 1.3)
        for d in (.5, 1):
            s.line(*p(d, -1), p(d, 0)[0], 301, GREY, 1.3)
            s.text(p(d, 0)[0], 316, num(d), size=14)
        if j == 0:
            s.line(*p(0, 0), *p(1, 1), BLUE, 2.5)
            s.line(*p(0, 0), *p(1, -1), BLUE, 2.5)
            for _ in range(420):
                r, a = rng.random(), rng.random() * 2 * pi
                s.dot(*p(r, front(r * cos(a), r * sin(a))), INK, 2)
        else:
            for _ in range(420):
                y, q = rng.random(), 2 ** rng.uniform(-4, 4) * rng.choice((1, -1))
                x = q * y * y
                if hypot(x, y) <= 1:
                    s.dot(*p(hypot(x, y), wall(x, y)), INK, 2)
            for _ in range(320):
                r, a = rng.random() ** 1.5, rng.random() * 2 * pi
                s.dot(*p(r, wall(r * cos(a), r * sin(a))), INK, 2)
            s.line(*p(0, .5), *p(1, .5), ORANGE, 3)
            s.text(*p(.5, .58), t['goat'], ORANGE, bold=True)
        s.text(p(.5, 0)[0], 20, name, bold=True)
        s.text(p(.5, 0)[0], 334, t['far'], size=15)
    return s


def built(t, num):
    s = Sheet(700, 230)

    def box(x, y, w, words, colour=INK, fill=SAND):
        s.rect(x, y, w, 46, fill, colour, 2, r=8)
        s.text(x + w / 2, y + 30, words, bold=True, size=18)
    box(20, 30, 60, 'x')
    box(20, 140, 60, 'y')
    box(190, 30, 130, 'x · y²')
    box(190, 140, 130, 'x² + y⁴')
    box(430, 85, 90, t['divide'], ORANGE, '#fbe9d3')
    box(600, 85, 80, 'f(x, y)')
    for a in (53, 163):
        for b in (53, 163):
            s.arrow(84, a, 186, b + (a - b) / 12, INK, 2)
    s.arrow(324, 53, 426, 98, INK, 2)
    s.arrow(324, 163, 426, 118, INK, 2)
    s.arrow(524, 108, 596, 108, INK, 2)
    for k, words in enumerate(t['harm']):
        s.text(475, 166 + 20 * k, words, ORANGE, size=15, bold=True)
    return s


def hollow(t, num):
    s = Sheet(700, 320)
    s.rect(14, 14, 400, 280, GRASS, r=0)
    cx, cy = 214, 154
    for r, colour in ((180, '#c9dfb6'), (140, '#8fb4dc'), (95, '#7aa5d4'), (50, '#6a97ca')):
        s.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r / 1.5:.1f}" fill="{"#dfe9f5" if r == 140 else "none"}" stroke="{colour}" stroke-width="1.3"/>')
    s.ring(cx, cy, 140, 140 / 1.5, colour=ORANGE, width=3.5, dash='')
    for x, y, r in ((0, 8, 56), (-98, -14, 24), (88, -38, 20)):
        s.ring(cx + x, cy + y, r, colour=BLUE, width=2, dash='')
        sheep(s, cx + x, cy + y, .9 if r > 30 else .62)
    s.text(cx, cy + 82, t['wet'], BLUE, bold=True)
    s.text(60, 46, t['dry'], WOOD, bold=True)
    s.line(338, 74, 322, 96, ORANGE, 1.5)
    s.text(346, 66, t['level'], ORANGE, bold=True)
    p = Plane(560, 250, 62, 42)
    edge = [p(k / 20, (k / 20) ** 2) for k in range(-40, 41)]
    s.poly([p(k / 20, (k / 20) ** 2) for k in range(-31, 32)], '#dfe9f5')
    s.line(*p(-1.55, 2.4), *p(1.55, 2.4), ORANGE, 3)
    s.curve(edge, WOOD, 4)
    s.text(560, 138, t['level'], ORANGE, bold=True)
    s.text(560, 205, t['wet'], BLUE, bold=True)
    return s


def questions(t, num):
    s = Sheet(700, 290)
    for j in range(3):
        x = 14 + 240 * j
        s.rect(x, 50, 192, 68, SAND, INK, 1.5, r=9)
        s.rect(x + 16, 205, 160, 62, '#dbe7f5', BLUE, 2, r=9)
        for k in (0, 1):
            s.text(x + 96, 79 + 22 * k, t['ask'][j][k], bold=True, size=15)
            s.text(x + 96, 231 + 22 * k, t['result'][j][k], size=15)
        s.arrow(x + 96, 122, x + 96, 201, INK, 2)
        s.text(x + 106, 166, t['no'] if j == 0 else t['yes'], at='start', size=15)
        if j < 2:
            s.arrow(x + 196, 84, x + 236, 84, INK, 2)
            s.text(x + 216, 72, t['yes'] if j == 0 else t['no'], size=14)
    s.path('M590 46C590 12 590 12 560 12H380C350 12 350 20 350 32', stroke=ORANGE, width=2, extra='stroke-dasharray="6 5"')
    s.arrow(350, 32, 350, 46, ORANGE, 2)
    s.text(470, 32, f'{t["no"]}: {t["again"]}', ORANGE, size=15, bold=True)
    return s


def draw(lang, t, num):
    pictures = (demand, three_ways, wall_map, cuts, clouds, built, hollow, questions)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
