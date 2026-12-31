"""The six pictures of tale 11.2: the mean and the slope, the strip between two rectangles, the page that is written again, the corner, one wrong entry, the map."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from archive import BLUE, GREY, INK, ORANGE, SOFT, Graph, amount, flow, forked
from sheet import Sheet, both
from sums import PAGE

TEXT = {
    'en': dict(titles=['The amount curve, a dashed line from 0 through the point at day 2 with slope 1.5, and a steeper line through the same point with slope 2',
                       'A strip of the flow from day 2 to day 2.5 between a rectangle of height 2 and one of height 2.25',
                       'Above: the amount curve with tangents at the days 0 to 3, each drawn one day long. Below: the flow, whose heights 1, 1.5, 2, 2.5, 3 are these slopes',
                       'The amount curve near day 8 with a line of slope 1 on the left and a line of slope minus 1 on the right',
                       'Left: the flow with one dot at 25 above the sheet and a hole at day 3. Right: the amount curve, unchanged',
                       'A map: the last strip, divided by its width, caught between two flows, leads to the slope, and then the road forks into three cases'],
               days='days', fast='How Fast (million m³ a day)', much='How Much (million m³)', mean='mean: 1.5 a day', now='at day 2 it climbs by 2 a day', low='lowest flow: 2', high='highest flow: 2.25', wide='h = 0.5',
               slope='slope', left='slope 1', right='slope −1', wrong='25', same='the same curve',
               road=[('The last strip', 'the water in the time h'), ('Divided by h', 'a rate, not an amount'), ('Caught', 'between lowest and highest'), ('h goes to 0', 'what does the slope say?'),
                     ('The flow is continuous', 'the slope is the flow'), ('The flow jumps', 'two slopes, a corner'), ('One wrong entry', 'no trace of it')]),
    'vi': dict(titles=['Đường cong lượng nước, một đường nét đứt từ 0 qua điểm ở ngày 2 với độ dốc 1,5, và một đường dốc hơn qua cùng điểm với độ dốc 2',
                       'Một dải của lưu lượng từ ngày 2 đến ngày 2,5 nằm giữa hình chữ nhật cao 2 và hình chữ nhật cao 2,25',
                       'Trên: đường cong lượng nước với các tiếp tuyến ở ngày 0 đến ngày 3, mỗi đoạn dài một ngày. Dưới: lưu lượng, có các độ cao 1, 1,5, 2, 2,5, 3 chính là các độ dốc ấy',
                       'Đường cong lượng nước gần ngày 8, bên trái có một đường độ dốc 1, bên phải có một đường độ dốc trừ 1',
                       'Trái: lưu lượng có một chấm ở mức 25 phía trên tờ giấy và một lỗ hổng ở ngày 3. Phải: đường cong lượng nước không thay đổi',
                       'Bản đồ: dải cuối cùng, chia cho chiều rộng, bị kẹp giữa hai lưu lượng, dẫn đến độ dốc, rồi đường rẽ thành ba trường hợp'],
               days='ngày', fast='Sổ Nhanh (triệu m³ một ngày)', much='Sổ Nhiều (triệu m³)', mean='trung bình: 1,5 một ngày', now='lúc hết ngày 2: tăng 2 triệu mỗi ngày', low='lưu lượng thấp nhất: 2', high='lưu lượng cao nhất: 2,25', wide='h = 0,5',
               slope='độ dốc', left='độ dốc 1', right='độ dốc −1', wrong='25', same='vẫn đường cong cũ',
               road=[('Dải nước cuối cùng', 'nước trong quãng h'), ('Chia cho h', 'ra tốc độ, không ra lượng'), ('Bị kẹp', 'giữa thấp nhất và cao nhất'), ('h tiến về 0', 'độ dốc cho biết điều gì?'),
                     ('Lưu lượng liên tục', 'độ dốc bằng lưu lượng'), ('Lưu lượng nhảy bậc', 'hai độ dốc, gãy góc'), ('Một số chép sai', 'không để lại dấu vết')]),
}


def slopes(t, num):
    s = Sheet(700, 330)
    g = Graph(s, 80, 276, 138, 28, (0, 4), (0, 8), (t['days'], t['much']), num, range(5), range(0, 9, 2))
    s.line(*g.at(0, 0), *g.at(4, 6), GREY, 2, '7 6')
    g.curve(amount, 0, 4, ORANGE)
    s.line(*g.at(1, 1), *g.at(3.4, 5.8), INK, 2.6)
    g.dot(2, 3)
    s.text(*g.at(2.93, 3.6), t['mean'], at='start', size=15)
    s.text(g.at(2.75, 0)[0], g.at(0, 6.4)[1], t['now'], at='end', bold=True)
    return s


def caught(t, num):
    s = Sheet(700, 336)
    a, b = 1.75, 2.75
    u, v, x0, y0 = 440, 100, 90, 284

    def at(x, y):
        return x0 + (x - a) * u, y0 - y * v
    x1, x2 = at(2, 0)[0], at(2.5, 0)[0]
    s.poly([at(2, 0), at(2, 2), at(2.5, 2.25), at(2.5, 0)], fill=BLUE, opacity=.25)
    s.poly([at(2, 2.25), at(2, 2), at(2.5, 2.25)], fill=ORANGE, opacity=.22)
    s.line(x1, at(0, 2)[1], x2, at(0, 2)[1], INK, 2)
    s.line(x1, at(0, 2.25)[1], x2, at(0, 2.25)[1], INK, 2, '6 5')
    s.line(*at(2, 0), *at(2, 2.25), INK, 2)
    s.line(*at(2.5, 0), *at(2.5, 2.25), INK, 2)
    s.line(*at(a, float(flow(a))), *at(b, float(flow(b))), BLUE, 3.2)
    s.arrow(x0, y0, at(b, 0)[0] + 24, y0, GREY, 1.5, head=8)
    s.text(at(b, 0)[0] + 24, y0 - 9, t['days'], at='end', size=15)
    s.arrow(x0, y0, x0, 34, GREY, 1.5, head=8)
    for y in (0, 1, 2):
        s.line(x0 - 5, at(0, y)[1], x0, at(0, y)[1], GREY, 1.2)
        s.text(x0 - 10, at(0, y)[1] + 5, num(y), SOFT, at='end', size=14)
    s.text(x0 + 10, 24, t['fast'], at='start', size=15)
    s.text(x1, y0 + 22, num(2), SOFT, size=15)
    s.text(x2, y0 + 22, num(2.5), SOFT, size=15)
    s.text((x1 + x2) / 2, y0 + 22, t['wide'], bold=True)
    s.text((x1 + x2) / 2, at(0, 1.72)[1], t['low'])
    s.text(x1 + 4, at(0, 2.25)[1] - 9, t['high'], at='start')
    return s


def page(t, num):
    s = Sheet(700, 520)
    g = Graph(s, 80, 270, 138, 28, (0, 4), (0, 8), (t['days'], t['much']), num, range(5), range(0, 9, 2))
    h = Graph(s, 80, 482, 138, 42, (0, 4), (0, 3), (t['days'], t['fast']), num, range(5), range(4))
    g.curve(amount, 0, 4, ORANGE)
    h.curve(flow, 0, 4)
    for x, y, m in PAGE:
        if x < 4:
            s.line(*g.at(x, y), *g.at(x + 1, y + m), INK, 2.4)
            s.line(*g.at(x, y), *g.at(x + 1, y), GREY, 1.6, '4 4')
            s.line(*g.at(x + 1, y), *g.at(x + 1, y + m), INK, 1.6)
            s.text(g.at(x + 1, 0)[0] + 8, g.at(0, y + m / 2)[1] + 6, num(float(m)), at='start', bold=True)
        g.dot(x, y)
        h.dot(x, m, BLUE)
        s.text(g.at(x, 0)[0] + (8 if x == 0 else -14), g.at(0, y)[1] - (24 if x == 0 else 12), f"{t['slope']} {num(float(m))}", at='start' if x == 0 else 'end', size=15)
        s.text(h.at(x, 0)[0] + (12 if x == 0 else -4), h.at(0, m)[1] - 12, num(float(m)), at='middle', bold=True)
    return s


def corner(t, num):
    s = Sheet(700, 300)
    g = Graph(s, 110, 226, 240, 80, (0, 2), (0, 2), (t['days'], t['much']), num, (), ())
    for v, w in ((0, 14.5), (1, 15.5), (2, 16.5)):
        if v:
            s.line(*g.at(0, v), *g.at(2, v), '#e6e6e6', 1)
        s.text(g.at(0, 0)[0] - 10, g.at(0, v)[1] + 5, num(w), SOFT, at='end', size=14)
    for x, w in ((0, 7), (1, 8), (2, 9)):
        s.text(g.at(x, 0)[0], 248, num(w), SOFT, size=14)
    lift = lambda x: float(amount(7 + x)) - 14.5
    s.line(*g.at(.1, .6), *g.at(1.42, 1.92), INK, 2, '7 6')
    s.line(*g.at(.58, 1.92), *g.at(1, 1.5), INK, 2, '7 6')
    g.curve(lift, 0, 1, ORANGE)
    g.curve(lift, 1, 2, ORANGE)
    g.dot(1, 1.5)
    s.text(g.at(.5, 0)[0], g.at(0, .55)[1], t['left'], at='start', bold=True)
    s.text(g.at(1.62, 0)[0], g.at(0, 1.1)[1], t['right'], at='start', bold=True)
    return s


def wrong(t, num):
    s = Sheet(700, 330)
    g = Graph(s, 50, 276, 73, 52, (0, 4), (0, 3), (t['days'], t['fast']), num, range(5), range(4))
    g.curve(flow, 0, 4)
    g.ring(3, 2.5)
    x = g.at(3, 0)[0]
    s.dot(x, 40, BLUE, 6)
    s.line(x, 50, x, 76, BLUE, 1.6, '3 5')
    s.line(x, 90, x, g.at(0, 2.5)[1] - 9, BLUE, 1.6, '3 5')
    for y in (79, 87):
        s.line(x - 9, y + 4, x + 9, y - 4, INK, 1.8)
    s.text(x + 14, 46, t['wrong'], at='start', bold=True)
    h = Graph(s, 424, 276, 60, 20, (0, 4), (0, 8), (t['days'], t['much']), num, range(5), range(0, 9, 2))
    h.curve(amount, 0, 4, ORANGE)
    h.dot(3, amount(3))
    s.text(h.at(2.75, 0)[0], h.at(0, 5.9)[1], t['same'], at='end', size=15)
    return s


def road(t, num):
    s = Sheet(700, 316)
    spots = [(114, 14), (350, 14), (586, 14), (350, 126), (114, 238), (350, 238), (586, 238)]
    forked(s, [(*q, *w) for q, w in zip(spots, t['road'], strict=True)], [(0, 1), (1, 2), (2, 3), (3, 4), (3, 5), (3, 6)], w=208)
    return s


PICTURES = [slopes, caught, page, corner, wrong, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
