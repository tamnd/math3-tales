"""The pictures of tale 10.2: two rows of posts, the garden, a place without a shallowest depth, a new post, posts that do not help, all the posts, the road."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from meadow import BLUE, DARK, GRASS, INK, ORANGE, RUST, Field, depth, flow, garden, key
from sheet import Sheet, both
from sums import ALL, BAD, RED, WHITE

RED_POST = '#b3261e'
TEXT = {
    'en': dict(titles=['Boards by the red posts at 0, 50 and 100, and sheets by the white posts at 0, 20, 80 and 100', 'The garden with posts at 0, 20, 40 and 60, a board in the middle strip and a sheet in each strip',
                       'The end of the garden much enlarged, with depths of 59, 30 and 6 centimetres and a fence at the end', 'The strip from 50 to 100 before and after a new post at 80',
                       'Boards by the posts 0, 5, 10, 100 and boards by the posts 0, 50, 100', 'Boards and sheets by all five posts',
                       'The road of the tale: from the red boards over all the posts to the white sheets'],
               road='metres from the gate', board='board', sheet='sheet', redrow='red posts: boards 3250', whiterow='white posts: sheets 7920', garden='the garden', road2='metres from the left end',
               deepest='deepest place: 9 m', wall='the fence: 1 m', end='cm from the end', near='the depth goes to 0', before='one board, one sheet', after='a new post at 80', more='more', less='less',
               four='4 posts: boards 2091.25', three='3 posts: boards 3250', red='red', white='white', all='boards 4150, sheets 6750',
               flow=[('Red boards', '3250'), ('Boards of all posts', '4150'), ('Sheets of all posts', '6750'), ('White sheets', '7920')],
               why=['posts added,', 'boards not smaller', 'same strip,', 'shallowest ≤ deepest', 'a post taken away,', 'sheets not smaller'],
               end2='Any red row, any white row: no lower sum is larger than any upper sum'),
    'vi': dict(titles=['Ván đặt theo cọc đỏ ở 0, 50, 100 và vải trải theo cọc trắng ở 0, 20, 80, 100', 'Khu vườn có cọc ở 0, 20, 40, 60, dải giữa có ván, dải nào cũng có vải',
                       'Đầu khu vườn phóng to, các chiều sâu 59, 30 và 6 xentimét, ở đúng đầu là hàng rào', 'Dải từ 50 đến 100 trước và sau khi có cọc mới ở 80',
                       'Ván theo các cọc 0, 5, 10, 100 và ván theo các cọc 0, 50, 100', 'Ván và vải theo cả năm cọc',
                       'Đường đi của câu chuyện: từ ván của hàng đỏ, qua hàng gồm mọi cọc, đến vải của hàng trắng'],
               road='số mét tính từ cổng', board='tấm ván', sheet='tấm vải', redrow='cọc đỏ: ván 3250', whiterow='cọc trắng: vải 7920', garden='khu vườn', road2='số mét tính từ đầu bên trái',
               deepest='chỗ sâu nhất: 9 m', wall='hàng rào: 1 m', end='số cm tính từ đầu vườn', near='chiều sâu tiến về 0', before='một ván, một vải', after='thêm cọc ở 80', more='thêm', less='bớt',
               four='4 cọc: ván 2091,25', three='3 cọc: ván 3250', red='đỏ', white='trắng', all='ván 4150, vải 6750',
               flow=[('Ván theo cọc đỏ', '3250'), ('Ván theo mọi cọc', '4150'), ('Vải theo mọi cọc', '6750'), ('Vải theo cọc trắng', '7920')],
               why=['thêm cọc thì', 'ván không ít đi', 'trong cùng một dải,', 'nông nhất ≤ sâu nhất', 'bớt cọc thì', 'vải không ít đi'],
               end2='Hàng cọc nào cũng vậy: không tổng dưới nào lớn hơn bất cứ tổng trên nào'),
}


def post(s, x, y, kind):
    """A post seen from above under the road: red ones are full, white ones are empty."""
    s.dot(x, y, RED_POST if kind == 'red' else '#ffffff', 7)
    s.ring(x, y, 7, colour=RED_POST if kind == 'red' else INK, width=2, dash='')


def posts(s, m, places, kind, dy=16):
    m.marks(places, dy=dy + 26)
    for x in places:
        post(s, m.at(x, 0)[0], m.y0 + dy, kind)


def rows(s, lang, t, num):
    for x0, places, kind, name in ((36, RED, 'red', t['redrow']), (376, WHITE, 'white', t['whiterow'])):
        m = Field(s, x0, 268, 2.9, 1.65, top=128)
        (m.boards if kind == 'red' else m.sheets)(places)
        m.edge(width=2.5)
        m.road()
        posts(s, m, places, kind)
        for i, a in enumerate(places[:-1]):
            b = places[i + 1]
            y = depth(a if kind == 'red' else b)
            s.text(m.at((a + b) / 2, 0)[0], m.at(0, y)[1] + (20 if kind == 'red' else -7), depth(a if kind == 'red' else b), RUST if kind == 'red' else DARK, bold=True)
        s.text(x0 + 145, 40, name, bold=True, size=17)
    s.text(350, 336, t['road'], size=15)


def bow(s, lang, t, num):
    m = Field(s, 70, 260, 8.6, 20, f=garden, b=60, river=False)
    p = [0, 20, 40, 60]
    m.boards(p, [0, 8, 0])
    m.sheets(p, [8, 9, 8])
    m.edge()
    m.road()
    m.marks(p)
    x, y = m.at(30, 9)
    s.dot(x, y, DARK, 6)
    s.text(x, y - 14, t['deepest'], DARK, bold=True)
    for a in (20, 40):
        s.dot(*m.at(a, 8), RUST, 5)
    s.text(m.at(10, 0)[0], m.at(0, 8)[1] - 8, '8 m', DARK, bold=True)
    s.text(m.at(50, 0)[0], m.at(0, 8)[1] - 8, '8 m', DARK, bold=True)
    s.text(x, m.at(0, 8)[1] + 24, '8 m', RUST, bold=True)
    s.text(x, 230, t['garden'], '#4a5d23')
    s.text(x, 306, t['road2'], size=15)
    key(s, 600, 60, t['board'], t['sheet'])


def glass(s, lang, t, num):
    # places in centimetres from the end, depths in centimetres
    x0, y0, sx, sy = 110, 250, 5.2, 2.2
    f = lambda x: 100 * float(garden(x / 100))
    pts = [(x0 + x * sx, y0 - f(x) * sy) for x in range(0, 101)]
    s.poly([(x0, y0), *pts, (pts[-1][0], y0)], fill=GRASS)
    s.curve(pts, DARK, 3)
    s.line(x0, y0, pts[-1][0], y0, INK, 4)
    s.line(x0, y0, x0, y0 - 100 * sy, RED_POST, 6)
    s.text(x0 + 14, 42, t['wall'], RED_POST, at='start', bold=True)
    for x in (100, 50, 10):
        px, py = x0 + x * sx, y0 - f(x) * sy
        s.line(px, py, px, y0, RUST, 2.5)
        s.dot(px, py, RUST, 5)
        s.text(px - 10, py - 12, f'{num(f(x), 0)} cm', bold=True)
    for x in (0, 10, 50, 100):
        s.text(x0 + x * sx, y0 + 24, x, size=15)
    s.text(x0 + 260, y0 + 50, t['end'], size=15)


def new(s, lang, t, num):
    for x0, places, name in ((40, [50, 100], t['before']), (390, [50, 80, 100], t['after'])):
        m = Field(s, x0, 280, 5.2, 1.8, a=50, top=134)
        m.boards(places)
        m.sheets(places)
        if len(places) == 3:
            x, y = m.at(80, 84)
            s.rect(x, y, 20 * m.sx, 39 * m.sy, ORANGE, RUST, 2.5, opacity=.5)
            s.text(x + 10 * m.sx, y + 42, f"+{39 * 20}", bold=True, size=17)
            x, y = m.at(50, 120)
            s.rect(x, y, 30 * m.sx, 36 * m.sy, '#ffffff', BLUE, 1.5, opacity=.75)
            s.text(x + 15 * m.sx, y + 38, f'\u2212{36 * 30}', DARK, bold=True, size=17)
        m.edge()
        m.road()
        m.marks(places)
        s.text(x0 + 130, 28, name, bold=True, size=17)
        s.text(m.at(56, 0)[0], m.at(0, 45)[1] + 22, '45', RUST, bold=True)
        if len(places) == 3:
            s.text(m.at(90, 0)[0], m.at(0, 84)[1] + 22, '84', RUST, bold=True)
            s.text(m.at(56, 0)[0], m.at(0, 84)[1] + 18, '84', DARK, bold=True)
            s.text(m.at(90, 0)[0], m.at(0, 120)[1] - 6, '120', DARK, bold=True)
        else:
            s.text(m.at(56, 0)[0], m.at(0, 120)[1] + 20, '120', DARK, bold=True)
    s.text(350, 326, t['road'], size=15)


def useless(s, lang, t, num):
    for x0, places, name in ((36, BAD, t['four']), (376, RED, t['three'])):
        m = Field(s, x0, 250, 2.9, 1.55, top=128)
        m.boards(places)
        m.edge(width=2.5)
        m.road()
        if places == BAD:
            for x in places:
                px = m.at(x, 0)[0]
                s.line(px, 246, px, 256, INK, 2)
            for x, dx in ((0, -6), (5, 0), (10, 8), (100, 0)):
                s.text(m.at(x, 0)[0] + dx, 274, x, size=15)
        else:
            m.marks(places, dy=24)
        s.text(x0 + 145, 36, name, bold=True, size=17)
    s.text(350, 300, t['road'], size=15)


def together(s, lang, t, num):
    m = Field(s, 60, 290, 4.6, 1.95, top=130)
    m.boards(ALL)
    m.sheets(ALL)
    m.edge()
    m.road()
    m.marks(ALL, dy=60)
    for x in RED:
        post(s, m.at(x, 0)[0], 308, 'red')
    for x in WHITE:
        post(s, m.at(x, 0)[0], 326, 'white')
    for a, b in zip(ALL, ALL[1:], strict=False):
        x = m.at((a + b) / 2, 0)[0]
        s.text(x, m.at(0, depth(a))[1] + 20, depth(a), RUST, bold=True)
        s.text(x, m.at(0, depth(b))[1] - 7, depth(b), DARK, bold=True)
    key(s, 568, 50, t['board'], t['sheet'])
    post(s, 582, 140, 'red')
    s.text(602, 145, t['red'], at='start', size=15)
    post(s, 582, 166, 'white')
    s.text(602, 171, t['white'], at='start', size=15)
    s.text(290, 28, t['all'], bold=True, size=17)
    s.text(290, 376, t['road'], size=15)


def road(s, lang, t, num):
    b, w = t['flow'], t['why']
    flow(s, {'a': (130, 200, *b[0]), 'b': (130, 20, *b[1]), 'c': (570, 20, *b[2]), 'd': (570, 200, *b[3])}, [('a', 'b'), ('b', 'c'), ('c', 'd')], w=210)
    s.text(142, 134, w[0], at='start', size=15)
    s.text(142, 156, w[1], at='start', size=15)
    s.text(350, 34, w[2], size=15)
    s.text(350, 82, w[3], size=15)
    s.text(558, 134, w[4], at='end', size=15)
    s.text(558, 156, w[5], at='end', size=15)
    s.rect(30, 290, 640, 40, '#ffffff', INK, 1.5, r=9)
    s.text(350, 316, t['end2'], bold=True)


def draw(lang, t, num):
    for i, (picture, h) in enumerate(((rows, 350), (bow, 320), (glass, 314), (new, 340), (useless, 316), (together, 390), (road, 344))):
        s = Sheet(700, h)
        picture(s, lang, t, num)
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
