"""The seven pictures of tale 4.6: the printed arrows, the shadow, the circle of slopes, the bench and the pass, the right arrows, and the board with its pole."""
import os
import sys
from math import cos, hypot, radians, sin, sqrt

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mountain import SNOW, WOOD, Map, Space, arrow, compass, height
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import POSTS, slope

RED = '#b3261e'
TEXT = {
    'en': dict(
        N='N', E='E', km='km', top='summit', abel='1425 m', low='800 m', shadow='shadow: 420', long='arrow: 424', walk='direction (3/5, 4/5)', dec=['slopes, in metres', 'for a kilometre'],
        gradient='gradient: 424', flat='0', both='300', post='post (1, 0)', bench='bench', line='1400 m', passes='pass (1, −1)', same='1200 m', one='the same arrow on each post', own='each post has its own arrow',
        hollow='hollow', pas='pass', board='board', pole='pole', arrow='arrow', map='map', sw='southwest', ne='northeast',
        road=[('Two slopes', 'east and north'), ('One arrow', 'the gradient'), ('Its shadow', 'the slope in a direction'), ('Steepest way up', 'along the arrow'), ('Contour line', 'square to the arrow'), ('The place counts', 'next post, next arrow')],
        titles=['A map with 41 equal arrows to the northeast, and a way from the post (1.5, 1.5) to the corner, down to 800 metres',
                'The arrow (300, 300) and its shadow on the line in the direction (3/5, 4/5)',
                'Arrows in all uphill directions at the hut, each as long as the slope. Their tips lie on a circle',
                'Two pieces of the map: a bench on the contour line at (1, 0) with the arrow to the north, and the pass with two lines that cross',
                'The map with a different arrow on each post. The arrows stand square to the contour lines',
                'A flat board on the mountain with a pole square to it, and below it the map with the arrow. Beside it the same as an upright cut',
                'Six steps: two slopes, one arrow, its shadow, the steepest way up, the contour line, the place counts']),
    'vi': dict(
        N='bắc', E='đông', km='km', top='đỉnh', abel='1425 m', low='800 m', shadow='bóng: 420', long='mũi tên: 424', walk='hướng (3/5; 4/5)', dec=['độ dốc, tính bằng', 'mét mỗi kilômét'],
        gradient='gradient: 424', flat='0', both='300', post='cọc (1; 0)', bench='ghế', line='1400 m', passes='đèo (1; −1)', same='1200 m', one='cọc nào cũng một mũi tên ấy', own='mỗi cọc một mũi tên riêng',
        hollow='chỗ trũng', pas='đèo', board='tấm ván', pole='cây sào', arrow='mũi tên', map='bản đồ', sw='tây nam', ne='đông bắc',
        road=[('Hai độ dốc', 'về đông và về bắc'), ('Một mũi tên', 'gradient'), ('Cái bóng', 'độ dốc theo một hướng'), ('Lối lên dốc nhất', 'theo mũi tên'), ('Đường mức', 'vuông góc với mũi tên'), ('Nhớ nói ở đâu', 'cọc khác, mũi tên khác')],
        titles=['Bản đồ với 41 mũi tên giống nhau chỉ về đông bắc, và lối đi từ cọc (1,5; 1,5) đến góc, xuống còn 800 mét',
                'Mũi tên (300; 300) và bóng của nó trên đường thẳng theo hướng (3/5; 4/5)',
                'Các mũi tên theo mọi hướng lên dốc ở căn nhà gỗ, mỗi mũi dài bằng độ dốc. Đầu các mũi tên nằm trên một đường tròn',
                'Hai mảnh bản đồ: cái ghế trên đường mức tại (1; 0) với mũi tên chỉ về bắc, và đèo với hai đường cắt nhau',
                'Bản đồ với mỗi cọc một mũi tên khác nhau. Các mũi tên vuông góc với đường mức',
                'Tấm ván phẳng trên núi với cây sào vuông góc, bên dưới là bản đồ với mũi tên. Bên cạnh là nhát cắt thẳng đứng',
                'Sáu bước: hai độ dốc, một mũi tên, cái bóng, lối lên dốc nhất, đường mức, nhớ nói ở đâu']),
}


def label(s, x, y, words, w=40, **how):
    """A word on a small piece of snow, so that no line runs through it."""
    s.rect(x - w / 2, y - 14, w, 19, SNOW, r=3, opacity=.9)
    s.text(x, y, words, **{'size': 14, **how})


def land(s, t):
    m = Map(s, 330, 240, 94)
    m.contours(height, [900, 1000, 1100, 1300, 1400, 1500])
    m.middle('#5b6b7a', 2)
    compass(s, 620, 150, t, 20)
    return m


def one(s, t, num):
    m = land(s, t)
    m.numbers([-2, -1, 0, 1, 2], [-2, -1, 0, 1, 2], num)
    s.text(560, 446, t['km'], GREY, at='start', size=14)
    for x, y in POSTS:
        x, y = float(x), float(y)
        m.arrow((x, y), (x + .22, y + .22), ORANGE, 2.5, 8)
        m.dot(x, y, INK, 3.5)
    m.arrow((1.5, 1.5), (1.97, 1.97), BLUE, 5, 13)
    m.dot(1.5, 1.5, BLUE, 7)
    m.dot(0, 0, RED, 7)
    label(s, *[v + d for v, d in zip(m.at(1.5, 1.5), (-2, 24), strict=True)], t['abel'], 54, bold=True)
    label(s, *[v + d for v, d in zip(m.at(1, 1), (-4, 24), strict=True)], t['top'], 54, bold=True)
    s.text(m.at(2, 2)[0] + 12, m.at(2, 2)[1] + 20, t['low'], at='start', bold=True)


def two(s, t, num):
    x0, y0, u = 210, 330, .68

    def at(a, b):
        return x0 + u * a, y0 - u * b
    foot = at(420 * .6, 420 * .8)
    s.line(*at(-60, -80), *at(330, 440), GREY, 1.5, '6 5')
    s.line(*at(300, 300), *foot, GREY, 1.5, '4 4')
    s.line(*at(0, 0), *foot, BLUE, 8)
    s.arrow(*at(0, 0), *at(300, 300), ORANGE, 3.5)
    s.dot(*at(0, 0), RED, 6)
    a, b = at(140, 190)
    s.text(a - 30, b, t['shadow'], at='end', bold=True)
    a, b = at(190, 170)
    s.text(a + 16, b, t['long'], at='start', bold=True)
    s.text(at(330, 440)[0] + 12, at(330, 440)[1] + 12, t['walk'], at='start')
    # the small square at the foot: along the line back, and along the ray to the tip
    bx, by, cx, cy = -.6, -.8, .8, -.6
    q = 20
    s.curve([at(252 + q * bx, 336 + q * by), at(252 + q * (bx + cx), 336 + q * (by + cy)), at(252 + q * cx, 336 + q * cy)], GREY, 1.5)
    compass(s, 560, 250, t, 20)
    for i, words in enumerate(t['dec']):
        s.text(560, 312 + 20 * i, words, GREY, size=14)


def three(s, t, num):
    x0, y0, u = 250, 300, .6

    def at(a, b):
        return x0 + u * a, y0 - u * b
    s.ring(*at(150, 150), u * 150 * sqrt(2), u * 150 * sqrt(2), GREY, 1.5, '5 5')
    for v in range(-75, 76, 15):
        if v:
            d, w = slope((0, 0), v), radians(45 + v)
            s.arrow(*at(0, 0), *at(d * cos(w), d * sin(w)), BLUE, 2, head=8)
    s.arrow(*at(0, 0), *at(300, 300), ORANGE, 4)
    s.line(*at(-120, 120), *at(120, -120), INK, 2, '6 5')
    s.dot(*at(0, 0), RED, 6)
    a, b = at(300, 300)
    s.text(a + 12, b - 6, t['gradient'], at='start', bold=True)
    a, b = at(0, 300)
    s.text(a - 12, b, t['both'], at='end', bold=True)
    a, b = at(300, 0)
    s.text(a + 12, b + 12, t['both'], at='start', bold=True)
    for p, q in ((-120, 120), (120, -120)):
        a, b = at(p, q)
        s.text(a - 12 if p < 0 else a + 12, b + 5, t['flat'], at='end' if p < 0 else 'start', bold=True)
    compass(s, 590, 250, t, 20)
    for i, words in enumerate(t['dec']):
        s.text(590, 312 + 20 * i, words, GREY, size=14)


def four(s, t, num):
    u = 230
    m = Map(s, 200 - u, 200, u, (.4, 1.6), (-.6, .6))
    m.contours(height, [1300, 1350, 1450, 1500], n=60)
    m.contours(height, [1400], INK, 2.5, n=60)
    a, b = m.at(1, 0)
    s.rect(a - 42, b - 6, 84, 12, WOOD, INK, 1.5, r=3)
    m.arrow((1, 0), (1, .42), ORANGE, 4)
    m.dot(1, 0, RED, 5)
    s.text(a, b + 28, t['bench'])
    label(s, *m.at(1.45, .27), t['line'], 56, bold=True)
    s.text(a, 366, t['post'], bold=True)
    m = Map(s, 500 - u, 200 - u, u, (.4, 1.6), (-1.6, -.4))
    m.contours(height, [1100, 1150, 1180, 1220, 1250, 1300], n=60)
    # the two parts of the line of 1200 metres: x + y = 0 and the ring x^2 - xy + y^2 = 3
    m.line((.4, -.4), (1.6, -1.6), INK, 2.5)
    way = [(sqrt(3) * cos(w) + sin(w), sqrt(3) * cos(w) - sin(w)) for w in (radians(i / 2) for i in range(720))]
    s.curve([m.at(*q) for q in way if .4 <= q[0] <= 1.6 and -1.6 <= q[1] <= -.4], INK, 2.5)
    m.dot(1, -1, RED, 6)
    label(s, *m.at(1.38, -1.16), t['same'], 56, bold=True)
    s.text(m.at(1, -1)[0], 366, t['passes'], bold=True)


def five(s, t, num):
    m = land(s, t)
    for x, y in POSTS:
        a, b = (float(v) for v in arrow(x, y))
        x, y = float(x), float(y)
        if a or b:
            m.arrow((x, y), (x + a * .0007, y + b * .0007), ORANGE, 2.5, 7)
            m.dot(x, y, INK, 3.5)
        else:
            s.ring(*m.at(x, y), 7, 7, RED, 2.5, '')
    m.dot(0, 0, RED, 6)
    for x, y, key, w in ((1, 1, 'top', 54), (-1, -1, 'hollow', 72), (1, -1, 'pas', 36), (-1, 1, 'pas', 36)):
        a, b = m.at(x, y)
        label(s, a, b + 25, t[key], w, bold=True)


def six(s, t, num):
    def ground(x, y):
        return (height(x, y) - 1200) / 1000 + .9
    q = Space(s, 200, 268, 185, 185, -28, 30)
    r = .6
    s.poly([q.at(x, y, 0) for x, y in ((-r, -r), (r, -r), (r, r), (-r, r))], SNOW, GREY, 1)
    q.line((-r, r, 0), (r, -r, 0), GREY, 1.5)
    q.arrow((0, 0, 0), (.42, .42, 0), ORANGE, 4)
    q.dot(0, 0, 0, RED, 5)
    q.hill(ground, (-r, r), (-r, r), 12)
    b = .34
    s.poly([q.at(x, y, .9 + .3 * x + .3 * y) for x, y in ((-b, -b), (b, -b), (b, b), (-b, b))], WOOD, '#6b4a2b', 1.5, .85)
    k = .5 / sqrt(1.18)
    q.line((0, 0, .9), (-.3 * k, -.3 * k, .9 + k), INK, 5)
    q.dot(0, 0, .9, RED, 5)
    q.line((0, 0, .9 - .2), (0, 0, 0), GREY, 1.2, '4 4')
    a, c = q.at(-.3 * k, -.3 * k, .9 + k)
    s.text(a - 10, c + 4, t['pole'], at='end')
    a, c = q.at(b, b, .9 + .6 * b)
    s.text(a + 8, c - 8, t['board'], at='start')
    a, c = q.at(.21, .21, 0)
    s.text(a + 10, c + 22, t['arrow'])
    # north and east on the lying map
    for (x, y), key, dx, dy in (((0, .2), 'N', 4, -5), ((.2, 0), 'E', 6, 8)):
        (a, c), (e, f) = q.at(0, 0, 0), q.at(x, y, 0)
        s.arrow(284, 360, 284 + e - a, 360 + f - c, GREY, 1.5, head=7)
        s.text(284 + e - a + dx, 360 + f - c + dy, t[key], at='start', size=14, bold=True)
    a, c = q.at(-r, -r, 0)
    s.text(a + 30, c + 30, t['map'], GREY, size=14)
    # the upright cut, with the same scale in both directions
    x0, y0, u = 520, 182, 230

    def at(d, z):
        return x0 + u * d, y0 - u * z
    ends = [(i / 40) * .62 for i in range(-40, 41)]
    s.poly([*[at(d, ground(d / sqrt(2), d / sqrt(2)) - .9) for d in ends], at(.62, -.42), at(-.62, -.42)], '#d9dde0')
    s.line(*at(-.4, -.4 * .3 * sqrt(2)), *at(.4, .4 * .3 * sqrt(2)), '#9a6a35', 6)
    w = hypot(.3 * sqrt(2), 1)
    s.line(*at(0, 0), *at(-.5 * .3 * sqrt(2) / w, .5 / w), INK, 5)
    # the sign of the right angle, between the pole and the upper half of the board
    e, f = (1 / w, .3 * sqrt(2) / w), (-.3 * sqrt(2) / w, 1 / w)
    c = .075
    s.curve([at(c * e[0], c * e[1]), at(c * (e[0] + f[0]), c * (e[1] + f[1])), at(c * f[0], c * f[1])], INK, 1.5)
    s.dot(*at(0, 0), RED, 6)
    base = -.52
    s.line(*at(-.62, base), *at(.62, base), GREY, 1.5)
    s.line(*at(0, -.42), *at(0, base), GREY, 1.2, '4 4')
    s.arrow(*at(0, base), *at(.5, base), ORANGE, 4)
    s.dot(*at(0, base), RED, 5)
    s.text(*at(.25, base - .11), t['arrow'])
    s.text(at(-.42, 0)[0], at(0, base - .11)[1], t['map'], GREY, size=14)
    s.text(at(-.62, 0)[0], 362, t['sw'], GREY, at='start', size=14)
    s.text(at(.62, 0)[0], 362, t['ne'], GREY, at='end', size=14)
    a, c = at(-.5 * .3 * sqrt(2) / w, .5 / w)
    s.text(a - 10, c + 10, t['pole'], at='end')
    a, c = at(.4, .17)
    s.text(a, c - 12, t['board'])


def draw(lang, t, num):
    for name, size, picture in (('01', 466, one), ('02', 400, two), ('03', 400, three), ('04', 384, four), ('05', 498, five), ('06', 388, six)):
        s = Sheet(700, size)
        picture(s, t, num)
        s.save(name, lang, t['titles'][int(name) - 1])
    s = Sheet(700, 220)
    s.road(t['road'])
    s.save('07', lang, t['titles'][6])


both(draw, TEXT)
