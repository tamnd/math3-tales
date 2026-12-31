"""The pictures of tale 10.3: two crowds of prices, the nearest wall, a gap or none, the doubt as a column, the bet, two rows put together, the sign, the road."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from meadow import BLUE, DARK, GREY, INK, ORANGE, RUST, SAND, Field, depth, equal, flow
from sheet import Sheet, both
from sums import high, low

ROWS = [[0, 100], [0, 50, 100], [0, 20, 50, 80, 100], equal(10), equal(20), equal(50)]
TEXT = {
    'en': dict(titles=['A line of prices from 60 to 360 crowns with six orange dots on the left and six blue dots on the right', 'Orange dots that come nearer and nearer to a wall at 160 without a last one',
                       'Two lines of prices, one with a gap between the crowds and one without', 'The doubt between boards and sheets for 4, 8 and 16 strips, each time also as one column',
                       'The bet in the right order: difference, posts, win; and in the wrong order: posts, difference, loss', 'A price from inside above 159.50, a price from outside below 160.50, and both for all posts together',
                       'A thin strip under the river line with its depth and its width dx, and the sign of the integral with its parts', 'The road of the tale'],
               inn='from inside', out='from outside', crowns='crowns', wall='nearest wall', far='another wall', strips='{} strips', gap='a gap stays', one='one wall for both',
               right='Right order', wrong='Wrong order', r=['he names', 'one penny', 'she answers with', '30,001 strips'], w=['she puts up', '301 strips', 'he names', 'one penny'], win='she wins', lose='she loses',
               first='first row', second='second row', both='all posts', room='less than 1 crown', add='add up', from_='from', to='to', height='depth', width='width', x='metres from the gate', strip='one strip: depth times width',
               flow=[('Prices from inside', 'least number above them'), ('Prices from outside', 'greatest number below'), ('Are the two equal?', 'then one price'),
                     ('The bet', 'for each number, posts'), ('The third row', 'all posts together'), ('Integral', 'the common number'), ('Which number?', 'the cubes: 5333⅓')]),
    'vi': dict(titles=['Đường ghi giá từ 60 đến 360 đồng, sáu chấm cam bên trái, sáu chấm xanh bên phải', 'Các chấm cam tiến sát dần bức tường ở 160 mà không có chấm cuối cùng',
                       'Hai đường ghi giá, một đường còn kẽ hở giữa hai đám chấm, một đường không còn', 'Phần còn ngờ giữa ván và vải với 4, 8, 16 dải, kèm theo cột dồn lại',
                       'Cuộc cược đúng thứ tự: độ chênh, cọc, thắng; và ngược thứ tự: cọc, độ chênh, thua', 'Một giá trong trên 159,50, một giá ngoài dưới 160,50, và cả hai giá khi gộp mọi cọc',
                       'Một dải mỏng dưới đường bờ sông với chiều sâu và bề rộng dx, cùng ký hiệu tích phân', 'Đường đi của câu chuyện'],
               inn='đo từ trong', out='đo từ ngoài', crowns='đồng vàng', wall='bức tường gần nhất', far='một bức tường khác', strips='{} dải', gap='còn một kẽ hở', one='chung một bức tường',
               right='Đúng thứ tự', wrong='Ngược thứ tự', r=['ông nói', 'một xu', 'cô trả lời bằng', '30\u2009001 dải'], w=['cô cắm cọc', '301 dải', 'ông nói', 'một xu'], win='cô thắng', lose='cô thua',
               first='hàng thứ nhất', second='hàng thứ hai', both='gộp mọi cọc', room='chưa tới 1 đồng', add='cộng lại', from_='từ', to='đến', height='chiều sâu', width='bề rộng', x='số mét tính từ cổng', strip='một dải: chiều sâu nhân bề rộng',
               flow=[('Các giá trong', 'số bé nhất chặn trên'), ('Các giá ngoài', 'số lớn nhất chặn dưới'), ('Hai số bằng nhau?', 'khi ấy có một giá'),
                     ('Cuộc cược', 'số nào cũng có cọc'), ('Hàng cọc thứ ba', 'gộp mọi cọc lại'), ('Tích phân', 'chính là số chung'), ('Số nào?', 'khối lập phương: 5333⅓')]),
}


def line(s, x, y, a, b, step, num, fmt=0):
    s.line(x(a), y, x(b), y, INK, 2)
    v = a
    while v <= b + 1e-9:
        s.line(x(v), y - 5, x(v), y + 5, INK, 1.5)
        s.text(x(v), y + 26, num(v, fmt), GREY, size=14)
        v += step


def crowds(s, lang, t, num):
    x = lambda v: 50 + (float(v) - 60) * 2
    line(s, x, 110, 60, 360, 50, num)
    for row in ROWS:
        s.dot(x(low(row)), 110, ORANGE, 7)
        s.dot(x(high(row)), 110, BLUE, 7)
    s.text(x(105), 60, t['inn'], RUST, bold=True, size=18)
    s.text(x(265), 60, t['out'], DARK, bold=True, size=18)
    s.text(x(210), 164, t['crowns'], size=15)


def wall(s, lang, t, num):
    x = lambda v: 60 + (float(v) - 150) * 40
    line(s, x, 150, 150, 164, 2, num)
    s.rect(x(160), 60, 7, 90, INK)
    s.rect(x(163), 60, 7, 90, GREY)
    for n in (16, 20, 25, 32, 40, 52, 70, 100, 150, 250, 450, 1000):
        s.dot(x(low(equal(n))), 150, ORANGE, 7 if n < 100 else 5)
    s.text(x(160) + 3, 48, t['wall'], bold=True, at='end')
    s.text(x(163) + 3, 48, t['far'], GREY)
    s.text(x(154), 110, t['inn'], RUST, bold=True, size=18)


def cases(s, lang, t, num):
    for y, half, name in ((86, 44, t['gap']), (210, 0, t['one'])):
        s.line(50, y, 650, y, INK, 2)
        for k in range(1, 16):
            d = 280 / k ** 1.45 * (.82 if half else 1)
            s.dot(350 - half - d, y, ORANGE, 7 if k < 6 else 5)
            s.dot(350 + half + d, y, BLUE, 7 if k < 6 else 5)
        if half:
            s.rect(350 - half, y - 26, 2 * half, 52, '#ffffff', INK, 2)
            s.line(350 - half, y, 350 + half, y, GREY, 2, '4 5')
        else:
            s.rect(347, y - 30, 6, 60, INK)
        s.text(350, y - 42, name, bold=True, size=17)
    s.text(110, 44, t['inn'], RUST, bold=True)
    s.text(590, 44, t['out'], DARK, bold=True)


def column(s, lang, t, num):
    for i, n in enumerate((4, 8, 16)):
        x0, p = 30 + 226 * i, equal(n)
        m = Field(s, x0, 210, 1.45, 1.4, river=False)
        for a, b in zip(p, p[1:], strict=False):
            x, y = m.at(a, depth(b))
            s.rect(x, y, float(b - a) * 1.45, float(depth(b) - depth(a)) * 1.4, BLUE, DARK, 1, opacity=.45)
            s.rect(x0 + 156, y, 145 / n, float(depth(b) - depth(a)) * 1.4, BLUE, DARK, 1, opacity=.45)
        m.edge(width=2.5)
        m.road(3)
        s.text(x0 + 90, 238, t['strips'].format(n), bold=True)
        s.text(x0 + 156 + 72 / n, 206, num(10000 / n, 0), size=15) if n < 16 else s.text(x0 + 163, 206, num(625, 0), size=15)


def bet(s, lang, t, num):
    for y, name, words, end, good in ((20, t['right'], t['r'], t['win'], True), (140, t['wrong'], t['w'], t['lose'], False)):
        s.text(20, y + 40, name, at='start', bold=True, size=17)
        for k in range(2):
            x = 160 + 220 * k
            he = (k == 0) == good
            s.rect(x, y, 170, 66, BLUE if he else ORANGE, DARK if he else RUST, 1.5, r=9, opacity=.16)
            s.text(x + 85, y + 27, words[2 * k], size=15)
            s.text(x + 85, y + 50, words[2 * k + 1], bold=True, size=17)
            s.arrow(x + 174, y + 33, x + 214, y + 33, INK, 2)
        s.text(642, y + 39, end, bold=True, size=17)


def union(s, lang, t, num):
    # another piece of land with the best prices 160 and 160, so that the two rows differ to the eye
    x = lambda v: 180 + (float(v) - 158.5) * 153
    s.rect(x(159.5), 20, x(160.5) - x(159.5), 190, SAND)
    for v in (159.5, 160.5):
        s.line(x(v), 20, x(v), 210, INK, 1.5, '6 5')
    line(s, x, 220, 158.5, 161.5, .5, num, 1)
    for y, name, a, b in ((56, t['first'], 159.62, 161.2), (112, t['second'], 158.8, 160.38), (168, t['both'], 159.7, 160.3)):
        s.text(20, y + 6, name, at='start', bold=True)
        s.line(x(a), y, x(b), y, GREY, 2)
        s.dot(x(a), y, ORANGE, 8)
        s.dot(x(b), y, BLUE, 8)
    s.text(x(160), 192, t['room'], bold=True, size=15)
    s.text(x(160), 272, t['crowns'], size=15)


def sign(s, lang, t, num):
    m = Field(s, 40, 260, 2.9, 1.75, river=False)
    x, y = m.at(68, depth(70))
    s.rect(x, y, 14, 260 - y, ORANGE, RUST, 1.5, opacity=.6)
    m.edge()
    m.road()
    m.marks([0, 100])
    s.text(x + 7, 284, 'dx', RUST, bold=True, size=17)
    s.text(x - 12, y + 78, t['height'], at='end')
    s.size(x - 6, y, x - 6, 258)
    s.text(185, 312, t['x'], size=15)
    # the sign with its parts
    x0, y0 = 440, 170
    s.text(x0, y0 + 26, '\u222b', size=110)
    s.text(x0 + 32, y0 - 66, '100', RUST, at='start', size=18, bold=True)
    s.text(x0 + 14, y0 + 62, '0', RUST, at='start', size=18, bold=True)
    s.text(x0 + 38, y0 + 4, 'f(x)', size=30, at='start', italic=True)
    s.text(x0 + 104, y0 + 4, 'dx', size=30, at='start', italic=True)
    s.text(x0 - 30, y0, t['add'], at='end')
    s.text(x0 - 14, y0 - 66, t['to'], at='end')
    s.text(x0 - 30, y0 + 62, t['from_'], at='end')
    s.line(x0 + 76, y0 + 14, x0 + 88, y0 + 80, GREY, 1.5)
    s.text(x0 + 92, y0 + 98, t['height'])
    s.line(x0 + 122, y0 + 14, x0 + 150, y0 + 40, GREY, 1.5)
    s.text(x0 + 160, y0 + 58, t['width'])


def road(s, lang, t, num):
    b = t['flow']
    flow(s, {'in': (120, 14, *b[0]), 'out': (580, 14, *b[1]), 'same': (350, 116, *b[2]), 'bet': (120, 218, *b[3]), 'third': (120, 320, *b[4]), 'int': (580, 218, *b[5]), 'which': (580, 320, *b[6])},
         [('in', 'same'), ('out', 'same'), ('same', 'bet'), ('same', 'int'), ('third', 'bet'), ('which', 'int')], w=212)
    s.arrow(183.6, 213, 286.4, 186, INK, 2)


def draw(lang, t, num):
    for i, (picture, h) in enumerate(((crowds, 180), (wall, 196), (cases, 260), (column, 256), (bet, 226), (union, 286), (sign, 326), (road, 400))):
        s = Sheet(700, h)
        picture(s, lang, t, num)
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
