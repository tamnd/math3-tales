"""The six pictures of tale 11.1: a strip with a moving end, its amount, the two books, the jump, two starts, the map."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from archive import BLUE, GREY, INK, ORANGE, Graph, amount, flow, forked
from sheet import Sheet, both
from sums import TABLE

TEXT = {
    'en': dict(titles=['The flow rises in a straight line from 1 to 3 in four days, and the land from 0 to 2 is coloured',
                       'The amount bends upwards through 1.25, 3, 5.25 and 8. A dashed line goes to 6',
                       'Above: the flow rises for four days, falls for four days, and jumps below 0. Below: the amount climbs until day 8 and then goes down',
                       'Left: the flow jumps from 1 to minus 1, and a strip that reaches from minus 3 to 3 stands on a short time. Right: the amount has a corner at 16',
                       'Two curves of the same shape, one 3 lower than the other', 'A map: flow, strip and moving end lead to the integral function, and three facts lie below it'],
               days='days', fast='How Fast (million m³ a day)', much='How Much (million m³)', end='the end: 2', walk='t walks', three='3 million', guess="Oliver's guess: 6", real='8',
               back='debt: 1 million', top='highest', turn='the water turns', box='h wide, at most 3 up or down', jump='a jump', corner='a corner',
               here='the archive, from day 0', lock='the lock, from day 2', down='3 lower',
               road=[('How Fast', 'a flow for each instant'), ('The land under it', 'is the water'), ('The end moves', 'it gets the letter x'), ('F(x)', 'an amount for each end'),
                     ('The flow changes', 'above 0: climb. Below: fall'), ('The flow jumps', 'a corner, and no jump'), ('Another start', 'same shape, other height')]),
    'vi': dict(titles=['Lưu lượng tăng theo đường thẳng từ 1 lên 3 trong bốn ngày, phần đất từ 0 đến 2 được tô màu',
                       'Lượng nước cong lên qua 1,25, 3, 5,25 và 8. Một đường nét đứt đi đến 6',
                       'Trên: lưu lượng tăng bốn ngày, giảm bốn ngày, rồi nhảy xuống dưới 0. Dưới: lượng nước leo lên đến ngày 8 rồi đi xuống',
                       'Trái: lưu lượng nhảy từ 1 xuống trừ 1, một dải từ trừ 3 đến 3 nằm trên một quãng thời gian ngắn. Phải: lượng nước gãy góc ở mức 16',
                       'Hai đường cong cùng hình dáng, đường này thấp hơn đường kia 3', 'Bản đồ: lưu lượng, dải nước và cận trên di chuyển dẫn đến hàm tích phân, bên dưới là ba điều rút ra'],
               days='ngày', fast='Sổ Nhanh (triệu m³ một ngày)', much='Sổ Nhiều (triệu m³)', end='cận trên: 2', walk='t đi', three='3 triệu', guess='Oliver đoán: 6', real='8',
               back='nợ 1 triệu', top='cao nhất', turn='nước quay đầu', box='rộng h, lên hay xuống nhiều nhất 3', jump='nhảy bậc', corner='gãy góc',
               here='kho lưu trữ, từ ngày 0', lock='trạm âu, từ ngày 2', down='thấp hơn 3',
               road=[('Sổ Nhanh', 'mỗi lúc một lưu lượng'), ('Phần đất bên dưới', 'chính là nước'), ('Cận trên di chuyển', 'và mang tên x'), ('F(x)', 'mỗi cận trên một lượng nước'),
                     ('Lưu lượng thay đổi', 'trên 0: lên, dưới 0: xuống'), ('Lưu lượng nhảy bậc', 'chỉ gãy góc, không nhảy'), ('Bắt đầu lúc khác', 'cùng hình, khác độ cao')]),
}


def strip(t, num):
    s = Sheet(700, 306)
    g = Graph(s, 80, 250, 138, 62, (0, 4), (0, 3), (t['days'], t['fast']), num, range(5), range(4))
    g.land(flow, 0, 2, opacity=.28)
    g.curve(flow, 0, 3.999)
    s.line(*g.at(2, 0), *g.at(2, 2), INK, 2.5)
    s.text(g.at(2, 0)[0] + 9, g.at(0, .72)[1], t['end'], at='start', bold=True)
    s.text(g.at(1, 0)[0], g.at(0, .72)[1], t['three'], bold=True)
    s.arrow(*g.at(.55, .3), *g.at(1.45, .3), INK, 2)
    s.text(g.at(.5, 0)[0], g.at(0, .22)[1], t['walk'], at='end', size=15)
    return s


def bend(t, num):
    s = Sheet(700, 330)
    g = Graph(s, 80, 276, 138, 28, (0, 4), (0, 8), (t['days'], t['much']), num, range(5), range(0, 9, 2))
    s.line(*g.at(0, 0), *g.at(4, 6), GREY, 2, '7 6')
    g.curve(amount, 0, 4, ORANGE)
    for x, _, _, _, whole in TABLE:
        g.dot(x, whole)
        s.text(g.at(x, 0)[0] - 13, g.at(0, whole)[1] - 9, num(float(whole)), at='end', bold=True)
    s.text(g.at(4, 0)[0] - 4, g.at(0, 3.7)[1], t['guess'], at='end', size=15)
    return s


def books(t, num):
    s = Sheet(700, 520)
    g = Graph(s, 80, 176, 62, 38, (0, 9), (-1, 3), (t['days'], t['fast']), num, range(10), range(-1, 4))
    g.land(flow, 0, 7.999)
    g.land(lambda x: -1, 8, 9, GREY, .35)
    g.curve(flow, 0, 7.999)
    g.curve(lambda x: -1, 8, 9)
    s.line(*g.at(8, 1), *g.at(8, -1), BLUE, 1.5, '4 5')
    s.text(g.at(7.9, 0)[0], g.at(0, -.8)[1], t['back'], at='end', size=15)
    g2 = Graph(s, 80, 484, 62, 11.5, (0, 9), (0, 16), (t['days'], t['much']), num, range(10), range(0, 17, 4))
    g2.curve(amount, 0, 9, ORANGE, n=180)
    for x in (4, 8):
        if x == 4:
            s.line(*g.at(x, 3), *g.at(x, -1), GREY, 1.4, '3 5')
        s.line(g.at(x, 0)[0], g.at(x, -1)[1] + 28, *g2.at(x, amount(x)), GREY, 1.4, '3 5')
        g2.dot(x, amount(x))
    s.text(g.at(4, 0)[0] + 16, g.at(0, 3)[1] - 5, t['top'], at='start', size=15)
    s.text(g2.at(8, 0)[0] - 10, g2.at(0, 16)[1] - 11, t['turn'], size=15, at='end')
    s.text(g2.at(9, 0)[0] + 12, g2.at(0, 15)[1] + 6, '15', at='start', bold=True)
    s.text(g2.at(8, 0)[0] + 12, g2.at(0, 16)[1] - 8, '16', at='start', bold=True)
    s.text(g2.at(4, 0)[0] - 12, g2.at(0, 8)[1] - 8, '8', at='end', bold=True)
    return s


def jump(t, num):
    s = Sheet(700, 292)
    g = Graph(s, 56, 131, 230, 31, (0, 1), (-3, 3), ('', t['fast']), num, (), range(-3, 4))
    for x, w in ((0, 7.5), (.5, 8), (1, 8.5)):
        s.text(g.at(x, 0)[0], 252, num(w), size=14)
    g.s.rect(*g.at(.5, 3), .16 * 230, 6 * 31, GREY, opacity=.22)
    s.text(g.at(1, 0)[0] + 14, g.at(0, -2.6)[1], t['box'], at='end', size=14)
    g.curve(lambda x: flow(7.5 + x), 0, .4999)
    g.curve(lambda x: -1, .5, 1)
    g.ring(.5, 1)
    g.dot(.5, -1, BLUE, 5.5)
    s.text(g.at(.25, 0)[0], g.at(0, .3)[1], t['jump'], bold=True)
    s.text(g.at(.5, 0)[0], 278, t['days'], size=15)
    h = Graph(s, 420, 226, 230, 130, (0, 1), (0, 1), ('', t['much']), num, (), ())
    for v in (15, 15.5, 16):
        s.line(*h.at(0, v - 15.2), h.at(0, 0)[0] + 230, h.at(0, v - 15.2)[1], '#e6e6e6', 1) if v > 15.2 else None
        if v > 15.2:
            s.text(h.at(0, 0)[0] - 10, h.at(0, v - 15.2)[1] + 5, num(v), at='end', size=14)
    for x, w in ((0, 7.5), (.5, 8), (1, 8.5)):
        s.text(h.at(x, 0)[0], 252, num(w), size=14)
    h.curve(lambda x: float(amount(7.5 + x)) - 15.2, 0, .5, ORANGE)
    h.curve(lambda x: float(amount(7.5 + x)) - 15.2, .5, 1, ORANGE)
    h.dot(.5, .8)
    s.text(h.at(.5, 0)[0], h.at(0, .8)[1] + 62, t['corner'], bold=True)
    s.text(h.at(.5, 0)[0], 278, t['days'], size=15)
    return s


def starts(t, num):
    s = Sheet(700, 326)
    g = Graph(s, 80, 270, 66, 13, (0, 8), (0, 16), (t['days'], t['much']), num, range(9), range(0, 17, 4))
    g.curve(amount, 0, 8, ORANGE)
    g.curve(lambda x: amount(x) - 3, 2, 8, INK, 3)
    g.dot(2, 0, INK)
    g.dot(8, 16)
    g.dot(8, 13, INK)
    s.text(g.at(8, 0)[0] + 12, g.at(0, 16)[1] + 5, '16', at='start', bold=True)
    s.text(g.at(8, 0)[0] + 12, g.at(0, 13)[1] + 9, '13', at='start', bold=True)
    s.arrow(*g.at(5, amount(5) - .3), *g.at(5, amount(5) - 2.8), GREY, 2)
    s.text(g.at(4.1, 0)[0], g.at(0, 11)[1], t['here'], at='end', bold=True)
    s.text(g.at(5.1, 0)[0], g.at(0, 4.6)[1], t['lock'], at='start', bold=True)
    s.text(g.at(5.1, 0)[0], g.at(0, 4.6)[1] + 21, t['down'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 316)
    spots = [(114, 14), (350, 14), (586, 14), (350, 126), (114, 238), (350, 238), (586, 238)]
    forked(s, [(*q, *w) for q, w in zip(spots, t['road'], strict=True)], [(0, 1), (1, 2), (2, 3), (3, 4), (3, 5), (3, 6)], w=208)
    return s


PICTURES = [strip, bend, books, jump, starts, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
