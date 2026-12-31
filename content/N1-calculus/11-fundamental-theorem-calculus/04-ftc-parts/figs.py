"""The six pictures of tale 11.4: the claimed corner, pasting once a week, pasting without a stop, the trade, the strip in one instant, the map."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from archive import BLUE, GREY, INK, ORANGE, SAND, Graph, forked, span
from sheet import Sheet, both

TEXT = {
    'en': dict(titles=['A square of 3 by 3 metres: the old map 1 by 1, a piece 2 by 1 at the right, a piece 1 by 2 at the top and a corner 2 by 2',
                       'The map in five pieces: the old square, two strips at the right of 1 and 1.5 square metres, two strips at the top of 1 and 4.5',
                       'The map with a curve from the corner (1, 1) to the corner (3, 3). Below it 10/3, above it 14/3',
                       'Two curves from 0 to 1 with the same land under them, one thirtieth',
                       'The map with a horizontal piece at the height 2. Under it lies a grey square of 2 by 2, above are strips of 1 and 3',
                       'A map: a product of width and height forks into two integrals, they meet in one subtraction, and then come the trade and the jump'],
               old='old map', right='right', top='top', claimed='claimed twice', width='width (m)', height='height (m)', at='pasted at the right', on='pasted at the top', path='the corner on its way',
               f=('x(1 − x)', '4', ''), g=('(1 − x)', '5', '/ 5'), land='area 1/30', missing='in neither integral', leap='the jump',
               road=[('A rectangle u · v grows', 'on two sides at once'), ('At the right', 'slope of u, times v'), ('At the top', 'u, times slope of v'), ('Both together', 'last minus first rectangle'),
                     ('The trade', 'give a hard one, take an easy one'), ('A jump of u or v', 'a piece is missing')]),
    'vi': dict(titles=['Hình vuông 3 nhân 3 mét: bản đồ cũ 1 nhân 1, một mảnh 2 nhân 1 bên phải, một mảnh 1 nhân 2 phía trên và một góc 2 nhân 2',
                       'Bản đồ gồm năm mảnh: hình vuông cũ, hai dải bên phải 1 và 1,5 mét vuông, hai dải phía trên 1 và 4,5 mét vuông',
                       'Bản đồ với một đường cong từ góc (1; 1) đến góc (3; 3). Bên dưới là 10/3, bên trên là 14/3',
                       'Hai đường cong từ 0 đến 1 có phần đất bên dưới bằng nhau, một phần ba mươi',
                       'Bản đồ với một đoạn nằm ngang ở độ cao 2. Bên dưới là hình vuông xám 2 nhân 2, phía trên là các dải 1 và 3',
                       'Bản đồ: tích của bề rộng và chiều cao rẽ thành hai tích phân, gặp lại trong một phép trừ, rồi đến cuộc đổi việc và bước nhảy'],
               old='bản đồ cũ', right='bên phải', top='phía trên', claimed='cả hai cùng nhận', width='bề rộng (m)', height='chiều cao (m)', at='dán bên phải', on='dán phía trên', path='góc bản đồ di chuyển',
               f=('x(1 − x)', '4', ''), g=('(1 − x)', '5', '/ 5'), land='diện tích 1/30', missing='ngoài cả hai tích phân', leap='bước nhảy',
               road=[('Hình chữ nhật u · v lớn lên', 'ở hai phía cùng lúc'), ('Bên phải', 'độ dốc của u, nhân v'), ('Phía trên', 'u, nhân độ dốc của v'), ('Gộp cả hai', 'hình chữ nhật cuối trừ đầu'),
                     ('Đổi việc', 'đưa cái khó, nhận cái dễ'), ('u hoặc v nhảy bậc', 'thiếu mất một mảnh')]),
}


class Wall(Graph):
    """The wall behind the map: width to the right, height to the top, 3 metres each."""

    def __init__(self, s, t, num, y0=310, u=86):
        super().__init__(s, 190, y0, u, u, (0, 3), (0, 3), (t['width'], t['height']), num, range(4), range(4), grid=False)

    def piece(self, a, b, c, d, colour, opacity=.24, words='', bold=True):
        """The piece from a to b and from c to d."""
        x, y = self.at(a, d)
        w, h = (b - a) * self.ux, (d - c) * self.uy
        self.s.rect(x, y, w, h, '#fff')
        self.s.rect(x, y, w, h, colour, opacity=opacity)
        self.s.rect(x, y, w, h, 'none', INK, width=1.8)
        if words:
            self.s.text(x + w / 2, y + h / 2 + 6, words, bold=bold)


def key(s, x, y, rows):
    for colour, words in rows:
        s.rect(x, y - 14, 24, 17, colour, opacity=.35)
        s.text(x + 34, y, words, at='start', size=15)
        y += 32


def wall(t, num):
    s = Sheet(700, 366)
    g = Wall(s, {**t, 'width': '', 'height': t['height']}, num)
    s.text(g.at(1.5, 0)[0], 352, t['width'], size=15)
    return s, g


def claims(t, num):
    s, g = wall(t, num)
    g.piece(0, 1, 0, 1, SAND, 1, t['old'], bold=False)
    g.piece(1, 3, 0, 1, BLUE, words=f'2 · 1 = {num(2)}')
    g.piece(0, 1, 1, 3, ORANGE, words=f'1 · 2 = {num(2)}')
    g.piece(1, 3, 1, 3, BLUE, .24)
    x, y = g.at(1, 3)
    s.rect(x, y, 2 * g.ux, 2 * g.uy, ORANGE, opacity=.24)
    s.text(x + g.ux, y + g.uy - 6, '2 · 2 = 4', bold=True)
    s.text(x + g.ux, y + g.uy + 18, t['claimed'], size=15)
    key(s, 500, 110, [(BLUE, t['at']), (ORANGE, t['on'])])
    return s


def weekly(t, num):
    s, g = wall(t, num)
    g.piece(0, 1, 0, 1, SAND, 1, t['old'], bold=False)
    g.piece(1, 2, 0, 1, BLUE, words=num(1))
    g.piece(0, 2, 1, 1.5, ORANGE, words=num(1))
    g.piece(2, 3, 0, 1.5, BLUE, words=num(1.5))
    g.piece(0, 3, 1.5, 3, ORANGE, words=num(4.5))
    key(s, 500, 110, [(BLUE, f"{t['at']}: {num(2.5)}"), (ORANGE, f"{t['on']}: {num(5.5)}")])
    return s


def smooth(t, num):
    s, g = wall(t, num)
    curve = [g.at(x, 1 + (x - 1)**2 / 2) for x in span(1, 3)]
    s.poly([g.at(1, 0), *curve, g.at(3, 0)], fill=BLUE, opacity=.26)
    s.poly([g.at(0, 1), *curve, g.at(0, 3)], fill=ORANGE, opacity=.26)
    s.rect(*g.at(0, 3), 3 * g.ux, 3 * g.uy, 'none', INK, width=1.8)
    s.rect(*g.at(0, 1), g.ux, g.uy, SAND, INK, width=1.8)
    s.text(g.at(.5, 0)[0], g.at(0, .43)[1], t['old'], size=15)
    s.curve(curve, INK, 3.4)
    s.dot(*g.at(2, 1.5), INK, 6)
    s.line(*g.at(2, 0), *g.at(2, 1.5), INK, 1.5, '4 4')
    s.line(*g.at(0, 1.5), *g.at(2, 1.5), INK, 1.5, '4 4')
    s.text(g.at(2.45, 0)[0], g.at(0, .55)[1], '10/3', bold=True, size=18)
    s.text(g.at(1, 0)[0], g.at(0, 2.15)[1], '14/3', bold=True, size=18)
    key(s, 500, 110, [(BLUE, t['at']), (ORANGE, t['on'])])
    s.line(500, 168, 524, 168, INK, 3.4)
    s.text(534, 173, t['path'], at='start', size=15)
    return s


def trade(t, num):
    s = Sheet(700, 300)
    for x0, f, colour, name in ((56, lambda x: x * (1 - x)**4, BLUE, t['f']), (404, lambda x: (1 - x)**5 / 5, ORANGE, t['g'])):
        g = Graph(s, x0, 246, 236, 860, (0, 1), (0, .2), ('x', ''), num, (0, .5, 1), (0, .1, .2))
        g.land(f, 0, 1, colour, .26)
        g.curve(f, 0, 1, colour)
        base, power, rest = name
        x = x0 + (182 if not rest else 166)
        s.text(x, 70, base, at='end', bold=True, size=18)
        s.text(x + 1, 61, power, at='start', bold=True, size=15)
        if rest:
            s.text(x + 14, 70, rest, at='start', bold=True, size=18)
        s.text(x0 + 150, 98, t['land'], size=16)
    return s


def blow(t, num):
    s, g = wall(t, num)
    g.piece(0, 1, 0, 1, SAND, 1, t['old'], bold=False)
    g.piece(0, 1, 1, 2, ORANGE, words=num(1))
    g.piece(0, 3, 2, 3, ORANGE, words=num(3))
    g.piece(1, 3, 0, 2, GREY, .3, words=num(4))
    s.line(*g.at(1, 1), *g.at(1, 2), INK, 4)
    s.line(*g.at(1, 2), *g.at(3, 2), INK, 4, '9 6')
    s.line(*g.at(3, 2), *g.at(3, 3), INK, 4)
    key(s, 500, 110, [(ORANGE, t['on']), (GREY, t['missing'])])
    s.line(500, 168, 524, 168, INK, 3.4)
    s.text(534, 173, t['path'], at='start', size=15)
    s.line(500, 200, 526, 200, INK, 3.4, '9 6')
    s.text(534, 205, t['leap'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 424)
    boxes = [(350, 14, *t['road'][0]), (176, 122, *t['road'][1]), (524, 122, *t['road'][2]), (350, 230, *t['road'][3]), (176, 342, *t['road'][4]), (524, 342, *t['road'][5])]
    forked(s, boxes, [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (3, 5)], w=264)
    return s


PICTURES = [claims, weekly, smooth, trade, blow, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
