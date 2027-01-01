"""The eight pictures of N2 2.1, drawn from the places of the sheep, the goat on the fence and the circles of sums.py."""
from math import atan2, cos, hypot, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import CIRCLES, GOAT, RADIUS, RINGS, ROPES, SHEEP, STRANGER, beside

GRASS, WOOD = '#dcebd0', '#8a6237'
TEXT = {
    'en': dict(post='middle post', goat='goat', fence='fence', sheep='sheep', twenty='20 times as large', rope='a rope of 1/2 step', steps='steps to the east', north='steps to the north',
               less20='less than 20', less100='less than 100', place='place x', meadow='meadow', out='outside', ropes=['rope 10', 'rope 1', 'rope 1/10'],
               panels=['without its fence', 'with its fence'], stranger='rope 20', strip='the strip', left='not its own', right='its own',
               four=['the set A', 'interior', 'closure', 'edge'], empty='empty', third='0.3 steps', radii=['1', '1/2', '1/3', '1/4'],
               road=[('Does a rope stay in?', 'then it is inside'), ('Each rope on both sides?', 'then it is on the edge'), ('Who owns the edge?', 'none: open, all: closed'),
                     ('And the untidy sets?', 'interior and closure'), ('And many together?', 'endlessly many: take care')],
               titles=['A round meadow with four sheep. Each has a circle that lies in the meadow. The smallest circle is shown again on the right',
                       'A triangle of the middle post, the sheep and a place near the sheep', 'The fence at the post of the goat in three magnifying glasses, each with grass of the meadow and grass outside',
                       'Two round meadows, the left one with a dashed line, the right one with a full line, and a sheep outside', 'A strip between a dashed line at 0 and a full line at 10, with three sheep',
                       'A meadow with half a fence and a path as thin as a line, each with its interior, its closure and its edge', 'Eight discs with the same middle and the radii 1, 1/2, 1/3 and so on', 'Five questions and their answers, joined by arrows']),
    'vi': dict(post='cọc giữa', goat='con dê', fence='hàng rào', sheep='cừu', twenty='to gấp 20 lần', rope='sợi dây 1/2 bước', steps='số bước về phía đông', north='số bước về phía bắc',
               less20='chưa đến 20', less100='chưa đến 100', place='điểm x', meadow='đồng cỏ', out='bên ngoài', ropes=['dây 10 bước', 'dây 1 bước', 'dây 1/10 bước'],
               panels=['không kể rào', 'kể cả rào'], stranger='dây 20 bước', strip='dải đất', left='không thuộc', right='thuộc dải đất',
               four=['tập hợp A', 'phần trong', 'bao đóng', 'biên'], empty='rỗng', third='0,3 bước', radii=['1', '1/2', '1/3', '1/4'],
               road=[('Dây nằm lọt bên trong?', 'vậy là ở phần trong'), ('Luôn dính cả hai bên?', 'vậy là nằm trên biên'), ('Giữ phần nào của biên?', 'không giữ: mở, giữ hết: đóng'),
                     ('Tập hợp lôi thôi?', 'lấy phần trong, bao đóng'), ('Ghép nhiều tập hợp?', 'vô số thì phải coi chừng')],
               titles=['Đồng cỏ tròn với bốn con cừu. Mỗi con có một vòng tròn nằm trong đồng cỏ. Vòng nhỏ nhất được vẽ lại ở bên phải',
                       'Tam giác gồm cọc giữa, con cừu và một chỗ gần con cừu', 'Hàng rào ở cây cọc của con dê nhìn qua ba kính lúp, lần nào cũng có cỏ bên trong và cỏ bên ngoài',
                       'Hai đồng cỏ tròn, bên trái viền nét đứt, bên phải viền nét liền, và một con cừu ở ngoài', 'Dải đất giữa nét đứt ở 0 và nét liền ở 10, với ba con cừu',
                       'Một đồng cỏ có nửa hàng rào và một lối đi mảnh như đường kẻ, cùng phần trong, bao đóng và biên', 'Tám hình tròn chung tâm với bán kính 1, 1/2, 1/3, ...', 'Năm câu hỏi và câu trả lời, nối bằng mũi tên']),
}


def sheep(s, x, y, k=1.0, dark='#4b423b'):
    """A small sheep that looks to the right; (x, y) is her middle."""
    legs = ''.join(f'<path d="M{a} 5V13" stroke="{dark}" stroke-width="2.6" stroke-linecap="round"/>' for a in (-6, -2, 4, 8))
    wool = ''.join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="#fffdf6" stroke="#8f8672" stroke-width="1.1"/>' for a, b, r in ((-8, 0, 6), (-3, -5, 6), (4, -5, 6), (8, 1, 6), (0, 3, 7)))
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({k})">{legs}{wool}<ellipse cx="1" cy="-1" rx="9" ry="5" fill="#fffdf6"/><ellipse cx="15" cy="-5" rx="5" ry="6.5" fill="{dark}"/><circle cx="16.5" cy="-7" r="1.1" fill="#fff"/></g>')


def goat(s, x, y, k=1.0, look=1):
    """The goat sits on her post; (x, y) is the top of the post."""
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({k * look} {k})"><rect x="-3" y="0" width="6" height="17" rx="1.5" fill="{WOOD}"/>'
          '<path d="M-10 0C-12 -12 -4 -17 4 -16L9 -25C12 -28 18 -25 20 -20L13 -16C12 -8 11 -3 9 0Z" fill="#cfc4ae" stroke="#5a5147" stroke-width="1.3"/>'
          '<path d="M10 -26C8 -32 4 -34 1 -33M13 -27C12 -33 9 -36 6 -37" fill="none" stroke="#5a5147" stroke-width="1.8" stroke-linecap="round"/>'
          '<path d="M17 -18l-1 6" stroke="#5a5147" stroke-width="1.6"/><circle cx="14" cy="-22" r="1.2" fill="#3b3a36"/><path d="M7 -11l6 1-1 6h-6z" fill="#d6a531" stroke="#5a5147" stroke-width=".8"/></g>')


def round_meadow(s, x, y, r, dash='7 6'):
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{GRASS}"/>')
    s.ring(x, y, r, colour=WOOD, width=3, dash=dash)


def post(s, x, y):
    s.rect(x - 3, y - 7, 6, 14, WOOD, r=1)


def the_map(t, num):
    s, u, cx, cy = Sheet(700, 430), 1.7, 232, 205
    round_meadow(s, cx, cy, RADIUS * u)
    for v in (-100, -50, 50, 100):
        s.line(cx + v * u, cy - 4, cx + v * u, cy + 4, GREY, 1.5)
        s.line(cx - 4, cy - v * u, cx + 4, cy - v * u, GREY, 1.5)
        s.text(cx + v * u + (16 if v == 100 else -18 if v == -100 else 0), cy + 20, num(v), '#666', size=14)
        if abs(v) == 100:
            s.text(cx, cy - v * u + (-8 if v > 0 else 20), num(v), '#666', size=14)
    s.line(cx - 100 * u, cy, cx + 100 * u, cy, '#b7c6a6', 1)
    s.line(cx, cy - 100 * u, cx, cy + 100 * u, '#b7c6a6', 1)
    post(s, cx, cy)
    s.text(cx + 9, cy - 10, t['post'], at='start', size=14)
    beside_it = [(0, -24), (-32, 24), (22, -8), (-13, 2)]
    for i, ((x, y), r) in enumerate(zip(SHEEP, ROPES, strict=True)):
        px, py = cx + float(x) * u, cy - float(y) * u
        s.ring(px, py, max(float(r) * u, 1), colour=BLUE, width=2, dash='')
        if i < 2:
            sheep(s, px, py, .8 if i == 0 else .62)
        else:
            s.dot(px, py, INK, 3)
        s.text(px + beside_it[i][0], py + beside_it[i][1] + 6, i + 1, bold=True)
    gx, gy = cx + GOAT[0] * u, cy - GOAT[1] * u
    goat(s, gx, gy, .9)
    s.text(gx + 24, gy - 8, t['goat'], at='start', size=15)
    s.text(cx, 424, t['steps'], size=14)
    s.text(16, 24, t['north'], at='start', size=14)
    # sheep 4 once more, twenty times as large
    k, X, Y, R, (a, b) = 20 * u, 560, 225, 112, (float(c) for c in SHEEP[3])
    s.add(f'<defs><clipPath id="glass"><circle cx="{X}" cy="{Y}" r="{R}"/></clipPath></defs>')
    turn = atan2(b, a)
    bow = [(X + (RADIUS * cos(turn + d / 400) - a) * k, Y - (RADIUS * sin(turn + d / 400) - b) * k) for d in range(-20, 21)]
    far = [(X + (80 * cos(turn + d) - a) * k, Y - (80 * sin(turn + d) - b) * k) for d in (.3, -.3)]
    s.add(f'<g clip-path="url(#glass)"><rect x="{X - R}" y="{Y - R}" width="{2 * R}" height="{2 * R}" fill="#f6f3ea"/><polygon points="{" ".join(f"{p:.1f},{q:.1f}" for p, q in bow + far)}" fill="{GRASS}"/>'
          f'<polyline points="{" ".join(f"{p:.1f},{q:.1f}" for p, q in bow)}" fill="none" stroke="{WOOD}" stroke-width="4" stroke-dasharray="9 7"/></g>')
    s.ring(X, Y, R, colour=INK, width=2.5, dash='')
    s.ring(X, Y, float(ROPES[3]) * k, colour=BLUE, width=2.5, dash='')
    sheep(s, X, Y, .6)
    s.text(X - 30, Y + 6, 4, bold=True)
    s.text(X, Y - R - 14, t['twenty'], size=15)
    s.text(X, Y + R + 24, t['rope'], size=15)
    s.line(cx + a * u + 6, cy - b * u + 3, X - R - 2, Y - 20, GREY, 1.2, '3 4')
    return s


def detour(t, num):
    s, u, cx, cy = Sheet(700, 400), 4.2, 90, 60
    a, turn = tuple(float(c) for c in SHEEP[1]), .38
    x = (a[0] + 16 * cos(turn), a[1] + 16 * sin(turn))
    assert hypot(*x) < 96

    def at(p):
        return cx + p[0] * u, cy - p[1] * u
    grass = [at((RADIUS * cos(-d / 60), RADIUS * sin(-d / 60))) for d in range(-4, 60)]
    grass = [(p, q) for p, q in grass if q < 395]
    s.poly([*grass, (grass[-1][0], 396), (20, 396), (20, 20), (grass[0][0], 20)], GRASS)
    s.curve(grass, WOOD, 3)
    s.ring(*at(a), 20 * u, colour=BLUE, width=2, dash='7 5')
    s.line(*at((0, 0)), *at(a), INK, 3)
    s.line(*at(a), *at(x), INK, 3)
    s.line(*at((0, 0)), *at(x), ORANGE, 3, '9 6')
    post(s, *at((0, 0)))
    s.text(cx - 2, cy - 16, t['post'], size=15)
    sheep(s, *at(a), .95)
    s.text(at(a)[0] - 4, at(a)[1] + 32, 'a', italic=True, size=17)
    s.dot(*at(x), ORANGE, 6)
    for (p, q), y, word in ((at(x), 200, t['place']), (((at(a)[0] + at(x)[0]) / 2, (at(a)[1] + at(x)[1]) / 2), 300, t['less20'])):
        s.line(p + 5, q + (2 if y > 250 else 0), 560, y, GREY, 1.2)
        s.text(567, y + 5, word, at='start', size=15)
    s.text(212, 185, '80', size=17, bold=True)
    s.text(300, 108, t['less100'], ORANGE, at='start', size=16, bold=True)
    s.text(560, 60, t['fence'], WOOD, at='start', size=15)
    return s


def glasses(t, num):
    s, R = Sheet(700, 275), 98
    turn = atan2(GOAT[1], GOAT[0])
    for i, rope in enumerate(RINGS):
        X, Y, k = 117 + 233 * i, 125, R / float(rope)
        wide = 1.6 * float(rope) / RADIUS

        def at(p, X=X, Y=Y, k=k):
            return X + (float(p[0]) - GOAT[0]) * k, Y - (float(p[1]) - GOAT[1]) * k
        bow = [at((RADIUS * cos(turn + wide * d / 20), RADIUS * sin(turn + wide * d / 20))) for d in range(-20, 21)]
        deep = [(p - cos(turn) * 2.5 * R, q + sin(turn) * 2.5 * R) for p, q in (bow[-1], bow[0])]
        s.add(f'<defs><clipPath id="g{i}"><circle cx="{X}" cy="{Y}" r="{R}"/></clipPath></defs><g clip-path="url(#g{i})"><rect x="{X - R}" y="{Y - R}" width="{2 * R}" height="{2 * R}" fill="#f6f3ea"/>'
              f'<polygon points="{" ".join(f"{p:.1f},{q:.1f}" for p, q in bow + deep)}" fill="{GRASS}"/><polyline points="{" ".join(f"{p:.1f},{q:.1f}" for p, q in bow)}" fill="none" stroke="{WOOD}" stroke-width="4"/></g>')
        s.ring(X, Y, R, colour=BLUE, width=2.5, dash='')
        for p, colour in zip(beside(rope), (BLUE, ORANGE), strict=True):
            s.dot(*at(p), colour, 6)
        goat(s, X, Y, .8)
        s.text(X - 42, Y + 66, t['meadow'], size=14)
        s.text(X + 22, Y - 70, t['out'], size=14)
        s.text(X, 250, t['ropes'][i], bold=True)
    return s


def two_papers(t, num):
    s, u = Sheet(700, 350), 1.2
    for i, dash in enumerate(('8 7', '')):
        cx, cy = 140 + 340 * i, 186
        round_meadow(s, cx, cy, RADIUS * u, dash)
        post(s, cx, cy)
        goat(s, cx + GOAT[0] * u, cy - GOAT[1] * u, .8, -1)
        x, y = cx + STRANGER[0] * u + (0), cy - STRANGER[1] * u
        s.ring(x, y, 20 * u, colour=ORANGE, width=2, dash='')
        sheep(s, x + 2, y, .7)
        s.text(x + 38, y + 6, t['stranger'], at='start', size=14)
        s.text(cx, 336, t['panels'][i], bold=True)
    return s


def strip(t, num):
    s, k, x0, y0 = Sheet(700, 330), 24, 235, 262
    s.rect(x0, 30, 10 * k, 232, GRASS)
    s.line(x0, 30, x0, y0, WOOD, 3.5, '9 8')
    s.line(x0 + 10 * k, 30, x0 + 10 * k, y0, WOOD, 3.5)
    s.arrow(x0 - 8 * k, y0, x0 + 17.5 * k, y0, GREY, 1.5, head=9)
    for v in (-5, 0, 5, 10, 15):
        s.line(x0 + v * k, y0 - 4, x0 + v * k, y0 + 4, GREY, 1.5)
        s.text(x0 + v * k, y0 + 22, num(v), '#555', size=14)
    s.text(x0 + 17.5 * k + 8, y0 + 5, 'x', italic=True, at='start')
    for v, y, colour in ((0, 90, ORANGE), (5, 145, BLUE), (10, 200, ORANGE)):
        s.ring(x0 + v * k, y, 36, colour=colour, width=2.2, dash='')
        sheep(s, x0 + v * k, y, .9)
    s.text(x0 + 5 * k, 54, t['strip'], bold=True)
    s.text(x0 - 46, 95, 'x = 0', at='end', size=15)
    s.text(x0 - 46, 115, t['left'], at='end', size=14)
    s.text(x0 + 10 * k + 46, 205, 'x = 10', at='start', size=15)
    s.text(x0 + 10 * k + 46, 225, t['right'], at='start', size=14)
    s.text(x0 + 5 * k, 316, t['steps'], size=14)
    return s


def four_sets(t, num):
    s, r = Sheet(700, 330), 64
    for i, word in enumerate(t['four']):
        x, y = 92 + 172 * i, 118
        s.text(x, 30, word, bold=True, size=17)
        if i < 3:
            s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{GRASS}"/>')
        if i < 2:
            s.ring(x, y, r, colour=WOOD, width=3, dash='7 7')
        if i == 0:
            s.arc(x, y, r, 180, 360, WOOD, 4)
        if i > 1:
            s.ring(x, y, r, colour=WOOD, width=4, dash='')
        y = 262
        if i == 1:
            s.text(x, y + 6, t['empty'], '#666', italic=True)
            continue
        s.line(x - 62, y, x + 62, y, WOOD, 4)
        s.dot(x - 62, y, WOOD, 6)
        if i == 0:
            s.add(f'<circle cx="{x + 62}" cy="{y}" r="6" fill="#fff" stroke="{WOOD}" stroke-width="2.5"/>')
        else:
            s.dot(x + 62, y, WOOD, 6)
    s.line(20, 212, 680, 212, '#ddd', 1)
    for v, word in ((0, '0'), (1, '30')):
        s.text(30 + 124 * v, 292, word, '#666', size=14)
    s.text(92, 316, t['steps'], '#666', size=14)
    return s


def nested(t, num):
    s, k, cx, cy = Sheet(700, 400), 180, 250, 200
    for r in CIRCLES:
        s.add(f'<circle cx="{cx}" cy="{cy}" r="{float(r) * k:.1f}" fill="{BLUE}" fill-opacity=".09"/>')
        s.ring(cx, cy, float(r) * k, colour=BLUE, width=1.8, dash='5 4')
    s.dot(cx, cy, WOOD, 4)
    for n, word in enumerate(t['radii']):
        y = 60 + 55 * n
        r, turn = float(CIRCLES[n]) * k, (38, 52, 28, -8)[n] * pi / 180
        s.line(cx + r * cos(turn), cy - r * sin(turn), 478, y, GREY, 1.2)
        s.text(488, y + 6, word, at='start', bold=True)
    s.dot(cx - .3 * k, cy, ORANGE, 6)
    s.line(cx - .3 * k, cy + 8, cx - 120, 352, ORANGE, 1.4)
    s.text(cx - 126, 372, t['third'], ORANGE, size=15, bold=True)
    s.line(cx, cy + 6, 478, 290, WOOD, 1.2)
    s.text(488, 296, t['post'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    pictures = (the_map, detour, glasses, two_papers, strip, four_sets, nested, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
