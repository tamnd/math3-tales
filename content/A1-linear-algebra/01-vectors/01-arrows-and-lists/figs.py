"""The nine pictures of A1 1.1: the river, one second of the boat, arrows in several places, the length and the gull."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import BACK, BOAT, BUOY, GULL, OAK, POST, REEDS, SWAPPED

WATER = '#dcebf5'
TEXT = {
    'en': dict(
        oak='oak', reeds='reeds', landing='landing', planned='planned', real='what happened', river='river', east='east', north='north', up='up', s='s', c=',',
        first='first entry: east', second='second entry: north', legs=['1 m east', '2 m north'], buoy='buoy', post='post', a4=['the boat', 'numbers swapped', 'river runs back'],
        start=['at the landing', 'in the middle', 'near the far bank'], ends=['60 − 20 = 40', '50 − 30 = 20'], square='area', long='length √5', boat='boat (1, 2, 0)', gull='gull (1, 2, 2)',
        len3='length 3', len5='√5', m='m', road=[('Two motions', 'at the same time'), ('Agree', 'axes, order, unit'), ('Write the list', '(1, 2)'), ('Slide, subtract', 'tip minus tail'), ('Measure', 'Pythagoras: √5')],
        titles=['The river from above: a straight dashed path from the landing to the oak, and the real path to the reeds 50 metres to the east',
                'The places of the boat after 10, 20, 30, 40 and 50 seconds lie on one straight line',
                'An arrow that goes 1 to the east and 2 to the north, and beside it the list with the entries 1 and 2',
                'Three arrows from one point: (1, 2), (2, 1) and (-1, 2)',
                'The arrow (1, 2) drawn at three places on the river', 'The arrow from the buoy at (20, 30) to the post at (60, 50) goes 40 east and 20 north',
                'A triangle with the sides 1, 2 and root 5, and a square on each side with the areas 1, 4 and 5',
                'The boat moves along the water, and the gull goes 2 metres higher above it, so its arrow has the length 3',
                'Five steps: two motions, agree, write the list, slide and subtract, measure']),
    'vi': dict(
        oak='cây sồi', reeds='bụi lau', landing='bến', planned='đường định đi', real='đường đã đi', river='sông', east='đông', north='bắc', up='lên cao', s='s', c=';',
        first='thành phần thứ nhất: đông', second='thành phần thứ hai: bắc', legs=['sang đông 1 m', 'lên bắc 2 m'], buoy='phao', post='cọc', a4=['con thuyền', 'đổi chỗ hai số', 'sông chảy ngược'],
        start=['ở bến', 'ở giữa sông', 'gần bờ bên kia'], ends=['60 − 20 = 40', '50 − 30 = 20'], square='diện tích', long='độ dài √5', boat='thuyền (1; 2; 0)', gull='hải âu (1; 2; 2)',
        len3='độ dài 3', len5='√5', m='m', road=[('Hai chuyển động', 'cùng một lúc'), ('Thống nhất', 'trục, thứ tự, đơn vị'), ('Viết bộ số', '(1; 2)'), ('Trượt và trừ', 'ngọn trừ gốc'), ('Đo độ dài', 'Pythagoras: √5')],
        titles=['Dòng sông nhìn từ trên cao: đường đứt nét đi thẳng từ bến đến cây sồi, và đường thật đi đến bụi lau cách 50 mét về phía đông',
                'Vị trí con thuyền sau 10, 20, 30, 40 và 50 giây nằm trên một đường thẳng',
                'Một mũi tên sang đông 1 và lên bắc 2, bên cạnh là bộ số có hai thành phần 1 và 2',
                'Ba mũi tên từ cùng một điểm: (1; 2), (2; 1) và (-1; 2)',
                'Mũi tên (1; 2) vẽ ở ba chỗ trên dòng sông', 'Mũi tên từ chiếc phao ở (20; 30) đến cây cọc ở (60; 50) sang đông 40 và lên bắc 20',
                'Tam giác có ba cạnh 1, 2 và căn 5, trên mỗi cạnh có một hình vuông với diện tích 1, 4 và 5',
                'Con thuyền đi trên mặt nước, con hải âu bay cao thêm 2 mét phía trên, nên mũi tên của hải âu dài 3',
                'Năm bước: hai chuyển động, thống nhất, viết bộ số, trượt và trừ, đo độ dài']),
}


def pair(t, v):
    return '(' + (t['c'] + ' ').join(str(x).replace('-', '−') for x in v) + ')'


def rowing_boat(s, x, y, turn=0, k=1.0):
    s.add(f'<path d="M0 -20C11 -10 11 10 7 18H-7C-11 10 -11 -10 0 -20Z" fill="#b08a5b" stroke="{INK}" stroke-width="1.5" transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})"/>')


def tree(s, x, y):
    for dx, dy, r in ((-13, 3, 14), (12, 4, 15), (0, -10, 17)):
        s.add(f'<circle cx="{x + dx}" cy="{y + dy}" r="{r}" fill="#6f9a72"/>')
    s.add(f'<circle cx="{x}" cy="{y}" r="4" fill="#7a5a3a"/>')


def reeds(s, x, y):
    for i, dx in enumerate((-18, -11, -4, 3, 10, 17)):
        s.line(x + dx, y + 8, x + dx + (3 if i % 2 else -3), y - 22 - 4 * (i % 3), '#8a8a4a', 2)


def heron(s, x, y):
    s.line(x, y, x, y - 24, GREY, 2)
    s.path(f'M{x} {y - 22}L{x + 8} {y - 16}L{x + 3} {y - 24}', stroke=GREY, width=2)
    s.path(f'M{x - 18} {y - 24}Q{x - 2} {y - 46} {x + 10} {y - 34}Q{x + 4} {y - 20} {x - 18} {y - 24}Z', '#9fb0bd')
    s.path(f'M{x + 8} {y - 34}Q{x + 20} {y - 48} {x + 8} {y - 58}', stroke='#9fb0bd', width=5)
    s.add(f'<circle cx="{x + 7}" cy="{y - 60}" r="5.5" fill="#9fb0bd"/><circle cx="{x + 5}" cy="{y - 61}" r="1.4" fill="{INK}"/>')
    s.poly([(x + 3, y - 63), (x + 3, y - 58), (x - 16, y - 58)], fill='#d9a441')


def ground(s, x1, y1, x2, y2):
    s.rect(0, 0, 700, y1, SAND)
    s.rect(0, y1, 700, y2 - y1, WATER)
    s.rect(0, y2, 700, s.h - y2, SAND)


def river(t, num):
    s, k, x0, y0 = Sheet(700, 430), 2.5, 260, 360
    ground(s, 0, y0 - 100 * k, 700, y0)

    def at(x, y):
        return x0 + k * x, y0 - k * y
    tree(s, at(*OAK)[0], at(*OAK)[1] - 14)
    s.text(at(*OAK)[0] - 36, at(*OAK)[1] - 24, t['oak'], at='end', bold=True)
    reeds(s, at(*REEDS)[0] + 26, at(*REEDS)[1] - 6)
    heron(s, at(*REEDS)[0] + 74, at(*REEDS)[1] - 6)
    s.text(at(*REEDS)[0] + 26, at(*REEDS)[1] - 48, t['reeds'], bold=True)
    s.arrow(*at(0, 8), *at(0, 97), GREY, 2.5, '8 7')
    s.arrow(*at(0, 0), *at(50, 100), ORANGE, 4, head=16)
    rowing_boat(s, *at(20, 40))
    s.text(at(0, 60)[0] - 12, at(0, 60)[1], t['planned'], at='end', size=15)
    s.text(at(32, 52)[0] + 14, at(32, 52)[1] + 8, t['real'], at='start', size=15, bold=True)
    s.size(90, y0 - 100 * k, 90, y0, f"100 {t['m']}")
    s.size(at(0, 0)[0], 88 + 40, at(50, 0)[0] - 8, 88 + 40, f"50 {t['m']}")
    s.arrow(500, 290, 590, 290, BLUE, 4, head=14)
    s.text(545, 316, t['river'], size=15)
    s.rect(x0 - 26, y0 + 2, 52, 16, '#b08a5b', INK, 1.2)
    s.text(x0, y0 + 42, t['landing'], bold=True)
    s.add(kit.person('alice', 345, 424, .56, -1), kit.person('abel', 178, 424, .44, 1, 20), kit.person('oliver', 552, 106, .56, -1))
    for x, y, word, at in ((364, 416, 'Alice', 'start'), (160, 416, 'Abel', 'end'), (572, 96, 'Oliver', 'start')):
        s.text(x, y, word, at=at, size=14)
    s.arrow(640, 410, 640, 372, INK, 2)
    s.text(652, 386, t['north'], at='start', size=14)
    s.arrow(570, 410, 614, 410, INK, 2)
    s.text(564, 415, t['east'], at='end', size=14)
    return s


def seconds(t, num):
    s = Sheet(700, 400)
    p = s.plane(170, 350, 2.9, (0, 100), (0, 100), step=20, names=('', ''))
    s.text(315, 390, f"{t['east']} (m)", size=15)
    s.text(100, 200, f"{t['north']} (m)", at='end', size=15)
    s.line(*p(0, 0), *p(50, 100), ORANGE, 2)
    for i in range(1, 6):
        a, b = p(10 * i - 10, 20 * i - 20), p(10 * i, 20 * i)
        s.line(*a, b[0], a[1], GREY, 1.5, '4 4')
        s.line(b[0], a[1], *b, GREY, 1.5, '4 4')
        s.dot(*b, r=7)
        s.text(b[0] + 9, b[1] + 21, f"{10 * i} {t['s']}", at='start', bold=True, size=15)
    s.dot(*p(0, 0), INK, 6)
    x = 520
    s.line(x, 190, x + 40, 190, BLUE, 2.5)
    s.line(x + 40, 190, x + 40, 110, ORANGE, 2.5)
    s.arrow(x, 190, x + 40, 110, INK, 2.5)
    s.text(x + 20, 210, '10', size=15)
    s.text(x + 50, 156, '20', at='start', size=15)
    s.text(x + 20, 236, f"10 {t['s']}", size=15, bold=True)
    return s


def one_second(t, num):
    s, u = Sheet(700, 330), 105
    p = s.plane(70, 270, u, (0, 2), (0, 2), num=num)
    s.text(p(2, 0)[0] + 24, 275, t['east'], at='start', size=15)
    s.text(p(0, 2)[0], p(0, 2)[1] - 26, t['north'], size=15)
    s.line(*p(0, 0), *p(1, 0), BLUE, 5)
    s.line(*p(1, 0), *p(1, 2), GREY, 5)
    s.arrow(*p(0, 0), *p(*BOAT), ORANGE, 5, head=18)
    s.text(p(1, 1)[0] + 12, p(1, 1)[1] - 14, t['legs'][1], at='start', size=15)
    s.text(p(.5, 0)[0] + 6, 308, t['legs'][0], size=15)
    s.arrow(345, 165, 405, 165, INK, 3, head=13)
    s.arrow(405, 165, 345, 165, INK, 3, head=13)
    s.text(470, 172, 'v =', at='end', size=24, bold=True)
    for i, (v, colour, word) in enumerate(((1, BLUE, t['first']), (2, GREY, t['second']))):
        s.cell(500, 105 + 66 * i, 60, 54, '', colour, .22)
        s.text(530, 141 + 66 * i, v, size=26, bold=True)
        s.text(530, 88 if i == 0 else 256, word, size=15)
    s.path('M494 98H484V232H494', stroke=INK, width=2.5)
    s.path('M566 98H576V232H566', stroke=INK, width=2.5)
    return s


def three_arrows(t, num):
    s = Sheet(700, 330)
    p = s.plane(330, 270, 95, (-2, 3), (0, 2), num=num)
    s.text(p(3, 0)[0] + 24, 275, t['east'], at='start', size=15)
    s.text(p(0, 2)[0], p(0, 2)[1] - 26, t['north'], size=15)
    for v, colour, dash, word, (dx, dy), at in ((BOAT, ORANGE, '', t['a4'][0], (12, -14), 'start'), (SWAPPED, BLUE, '', t['a4'][1], (14, 0), 'start'), (BACK, INK, '', t['a4'][2], (-12, -14), 'end')):
        x, y = p(*v)
        s.arrow(*p(0, 0), x, y, colour, 4, dash, head=16)
        s.text(x + dx, y + dy, pair(t, v), at=at, size=18, bold=True)
        s.text(x + dx, y + dy + 20, word, at=at, size=15)
    return s


def slide(t, num):
    s = Sheet(700, 370)
    ground(s, 0, 40, 700, 320)
    s.rect(60, 322, 52, 14, '#b08a5b', INK, 1.2)
    for (x, y), word in zip(((86, 320), (270, 230), (470, 150)), t['start'], strict=True):
        s.line(x, y, x + 50, y, GREY, 2, '5 5')
        s.line(x + 50, y, x + 50, y - 100, GREY, 2, '5 5')
        s.arrow(x, y, x + 50, y - 100, ORANGE, 5, head=18)
        s.text(x + 25, y - 6 if y > 300 else y + 18, 1, size=15)
        s.text(x + 60, y - 45, 2, at='start', size=15)
        s.text(x + 78, y - 78, pair(t, BOAT), at='start', size=17, bold=True)
        s.text(x + 78, y - 58, word, at='start', size=15)
    s.arrow(560, 285, 640, 285, BLUE, 4, head=14)
    s.text(600, 309, t['river'], size=15)
    return s


def tip_minus_tail(t, num):
    s = Sheet(700, 400)
    p = s.plane(120, 340, 5.2, (0, 80), (0, 50), step=10)
    s.text(p(80, 0)[0] + 24, 345, t['east'], at='start', size=15)
    s.text(p(0, 50)[0], p(0, 50)[1] - 26, t['north'], size=15)
    a, b = p(*BUOY), p(*POST)
    s.line(*a, b[0], a[1], BLUE, 3)
    s.line(b[0], a[1], *b, GREY, 3)
    s.arrow(*a, b[0] - 5, b[1] + 3, ORANGE, 5, head=17)
    s.dot(*a, '#c0392b', 9)
    s.rect(b[0] - 4, b[1] - 18, 8, 22, '#7a5a3a', INK, 1)
    s.text(a[0], a[1] + 28, f"{t['buoy']} {pair(t, BUOY)}", bold=True, size=16)
    s.text(b[0], b[1] - 28, f"{t['post']} {pair(t, POST)}", bold=True, size=16)
    s.text((a[0] + b[0]) / 2 + 16, a[1] + 28, t['ends'][0], size=15)
    s.text(b[0] + 12, (a[1] + b[1]) / 2 + 5, t['ends'][1], at='start', size=15)
    s.text((a[0] + b[0]) / 2 - 14, (a[1] + b[1]) / 2 - 16, '(40' + t['c'] + ' 20)', at='end', size=18, bold=True)
    return s


def triangle(t, num):
    s, u, x, y = Sheet(700, 400), 72, 330, 290
    a, b, c = (x, y), (x + u, y), (x + u, y - 2 * u)
    s.poly([a, b, (b[0], y + u), (x, y + u)], BLUE, BLUE, 1.5, .25)
    s.poly([b, c, (c[0] + 2 * u, c[1]), (c[0] + 2 * u, y)], GREY, GREY, 1.5, .25)
    s.poly([a, c, (c[0] - 2 * u, c[1] - u), (a[0] - 2 * u, a[1] - u)], ORANGE, ORANGE, 1.5, .22)
    s.poly([(x + u - 13, y), (x + u - 13, y - 13), (x + u, y - 13)], stroke=INK, width=1.5, closed=False)
    s.line(*a, *b, BLUE, 4)
    s.line(*b, *c, GREY, 4)
    s.arrow(*a, *c, ORANGE, 5, head=17)
    s.text(x + u / 2, y - 8, 1, size=15, bold=True)
    s.text(x + u - 9, y - u + 6, 2, size=15, at='end', bold=True)
    s.text(x + u / 2, y + u / 2 + 6, 1, size=20, bold=True)
    s.text(x + 2 * u, y - u + 6, 4, size=20, bold=True)
    s.text(x - u / 2, y - 1.5 * u + 6, 5, size=20, bold=True)
    s.text(500, 330, f"{t['square']}: 1 + 4 = 5", at='start', size=17)
    s.text(500, 358, t['long'], at='start', size=17, bold=True)
    return s


def gull(t, num):
    s, ox, oy = Sheet(700, 400), 180, 330

    def at(e, n, u):
        return ox + 130 * e + 95 * n, oy - 48 * n - 92 * u
    s.poly([at(0, 0, 0), at(2, 0, 0), at(2, 2.4, 0), at(0, 2.4, 0)], WATER)
    for i in range(3):
        s.line(*at(i, 0, 0), *at(i, 2.4, 0), '#b9d2e2', 1)
        s.line(*at(0, i, 0), *at(2, i, 0), '#b9d2e2', 1)
    s.arrow(*at(0, 0, 0), *at(2.25, 0, 0), GREY, 1.5, head=9)
    s.text(at(2.25, 0, 0)[0] + 8, oy + 5, t['east'], at='start', size=15)
    s.arrow(*at(0, 0, 0), *at(0, 2.7, 0), GREY, 1.5, head=9)
    s.text(at(0, 2.7, 0)[0] - 6, at(0, 2.7, 0)[1] - 8, t['north'], at='end', size=15)
    s.arrow(*at(0, 0, 0), *at(0, 0, 2.5), GREY, 1.5, head=9)
    s.text(*(at(0, 0, 2.5)[0], at(0, 0, 2.5)[1] - 10), t['up'], size=15)
    foot, top = at(1, 2, 0), at(*GULL)
    s.line(*at(0, 0, 0), *at(1, 0, 0), BLUE, 3)
    s.line(*at(1, 0, 0), *foot, GREY, 3)
    s.text(at(.5, 0, 0)[0], oy + 21, 1, size=16, bold=True)
    s.text(at(1, 1, 0)[0] + 12, at(1, 1, 0)[1] + 14, 2, size=16, bold=True)
    s.line(*foot, *top, INK, 2.5, '7 6')
    k, d = .13, (at(0, 0, 0)[0] - foot[0], at(0, 0, 0)[1] - foot[1])
    s.poly([(foot[0] + k * d[0], foot[1] + k * d[1]), (foot[0] + k * d[0], foot[1] + k * d[1] - 20), (foot[0], foot[1] - 20)], stroke=INK, width=1.5, closed=False)
    s.text(foot[0] + 12, (foot[1] + top[1]) / 2 + 5, 2, at='start', size=16, bold=True)
    s.arrow(*at(0, 0, 0), *foot, BLUE, 4, head=15)
    s.arrow(*at(0, 0, 0), *top, ORANGE, 5, head=17)
    s.text(at(.5, 1, 0)[0] + 16, at(.5, 1, 0)[1] - 12, t['len5'], size=16, bold=True)
    s.text(at(.5, 1, 1)[0] - 12, at(.5, 1, 1)[1] - 14, t['len3'], at='end', size=17, bold=True)
    s.text(foot[0] + 26, foot[1] + 5, t['boat'], at='start', bold=True)
    x, y = top
    s.path(f'M{x - 26} {y - 20}Q{x - 12} {y - 34} {x} {y - 14}Q{x + 12} {y - 34} {x + 26} {y - 20}', stroke=INK, width=3)
    s.text(x + 36, y - 6, t['gull'], at='start', bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (river, seconds, one_second, three_arrows, slide, tip_minus_tail, triangle, gull, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
