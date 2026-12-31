"""The seven pictures of N1 16.8: paint and chain, the two halves, slope and length, half of tap 1, circle and hyperbola, the lamp, the map."""
from math import cos, cosh, exp, pi, sin, sinh

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import HOOK, LAMP, painted

TEXT = {
    'en': dict(
        sep=', ', middle='metres from the middle', high='metres above the floor', paint='paint', chain='chain', hook='hook', slope='slope', length='length of the orange piece:', trust='(on trust)', half='half of e^x', lamp='lamp', circle='circle', hyper='hyperbola',
        boxes=dict(halves=('Two halves of tap 1', 'cosh x and sinh x'), slopes=('The slopes', 'cosh′ = sinh'), one=('The squares', 'cosh² − sinh² = 1'), u=('One unknown', 'u + 1/u = 4'), chain=('The chain', 'shape on trust'),
                   curve=('The hyperbola', 'a circle that opens'), back=('The way back', 'x = ln u')),
        titles=['A dashed parabola and a chain between two hooks at 3.76 metres. Both touch the height 1 in the middle, and the chain hangs lower in between',
                'The rising curve of e to the x, the falling curve of e to the minus x, and halfway between them the curve of cosh x with its lowest point 1',
                'The chain with the piece from the lowest point to one metre beside the middle in orange. The straight line that touches it there has the slope 1.1752',
                'cosh x begins at 1 and sinh x at 0. From x = 2 on, both are close to the dashed curve of half of e to the x',
                'On the left a circle with a point, on the right the right branch of a hyperbola between two dashed lines, with the point 1.543 and 1.175',
                'The chain between its hooks with a dashed line at 2 metres. It meets the chain at 1.317 on both sides, and a lamp hangs on the right',
                'A map with one box on top and three ways down: the slopes to the chain, the squares to the hyperbola, one unknown to the way back']),
    'vi': dict(
        sep='; ', middle='cách điểm giữa, tính bằng mét', high='độ cao so với sàn, tính bằng mét', paint='nét sơn', chain='xích', hook='móc', slope='độ dốc', length='độ dài đoạn màu cam:', trust='(tạm tin)', half='một nửa của e^x', lamp='đèn', circle='đường tròn',
        hyper='hypebol',
        boxes=dict(halves=('Hai nửa của vòi 1', 'cosh x và sinh x'), slopes=('Độ dốc', 'cosh′ = sinh'), one=('Bình phương', 'cosh² − sinh² = 1'), u=('Một số chưa biết', 'u + 1/u = 4'), chain=('Sợi xích', 'hình dạng: tạm tin'),
                   curve=('Đường hypebol', 'đường tròn mở ra'), back=('Đường về', 'x = ln u')),
        titles=['Parabol nét đứt và sợi xích giữa hai cái móc ở độ cao 3,76 mét. Cả hai chạm độ cao 1 ở chính giữa, còn ở quãng giữa thì xích võng thấp hơn',
                'Đường e mũ x đi lên, đường e mũ trừ x đi xuống, và ở chính giữa hai đường là cosh x với điểm thấp nhất bằng 1',
                'Sợi xích có đoạn từ điểm thấp nhất đến chỗ cách điểm giữa một mét được tô màu cam. Đường thẳng chạm xích tại đó có độ dốc 1,1752',
                'cosh x bắt đầu từ 1, sinh x bắt đầu từ 0. Từ x = 2 trở đi, cả hai đều sát đường nét đứt là một nửa của e mũ x',
                'Bên trái là đường tròn với một điểm, bên phải là nhánh phải của hypebol ở giữa hai đường nét đứt, với điểm 1,543 và 1,175',
                'Sợi xích giữa hai cái móc và một đường nét đứt ở độ cao 2 mét. Đường ấy gặp xích tại 1,317 ở cả hai bên, bên phải có treo một ngọn đèn',
                'Sơ đồ có một ô ở trên và ba đường đi xuống: độ dốc đến sợi xích, bình phương đến hypebol, một số chưa biết đến đường về']),
}


def frame(s, box, xs, ys, xname, yname, num):
    """A graph in the box (left, top, width, height) with the marks xs and ys. It returns the function from values to places."""
    (x0, y0, w, h), a, b, c, d = box, xs[0], xs[-1], ys[0], ys[-1]

    def at(x, y):
        return x0 + (x - a) / (b - a) * w, y0 + h - (y - c) / (d - c) * h
    for v in ys:
        s.line(*at(a, v), *at(b, v), GREY if v == 0 else PALE, 1.5 if v == 0 else 1)
        s.text(x0 - 9, at(a, v)[1] + 5, num(v), '#666', at='end', size=14)
    for v in xs:
        s.line(at(v, c)[0], y0 + h, at(v, c)[0], y0 + h + 5, GREY, 1.2)
        s.text(at(v, c)[0], y0 + h + 21, num(v), '#666', size=14)
    s.line(x0, y0 + h, x0 + w, y0 + h, GREY, 1.5)
    s.text(x0 + w, y0 + h + 42, xname, at='end', size=15)
    s.text(x0 - 24, y0 - 14, yname, at='start', size=15)
    return at


def chart(s, boxes, places, links, w=212, h=64):
    """The map of the steps. places: name to the middle of its box. links: pairs of names in one row or one column."""
    for name, (x, y) in places.items():
        s.rect(x - w / 2, y - h / 2, w, h, SAND, INK, r=9)
        s.text(x, y - 5, boxes[name][0], bold=True)
        s.text(x, y + 17, boxes[name][1], size=14)
    for a, b in links:
        (x1, y1), (x2, y2) = places[a], places[b]
        if y1 == y2:
            side = 1 if x2 > x1 else -1
            s.arrow(x1 + side * (w / 2 + 3), y1, x2 - side * (w / 2 + 3), y2, INK, 2)
        else:
            s.arrow(x1, y1 + h / 2 + 3, x2, y2 - h / 2 - 3, INK, 2)


def wall(s, t, num, box=(60, 40, 580, 300)):
    at = frame(s, box, (-2, -1, 0, 1, 2), (0, 1, 2, 3, 4), t['middle'], t['high'], num)
    for x in (-2, 2):
        s.dot(*at(x, HOOK), INK, 8)
    return at


def links(s, at, a=-200, b=200, colour=BLUE):
    """The chain from a to b hundredths, as a row of small rings."""
    s.curve([at(k / 100, cosh(k / 100)) for k in range(a, b + 1, 2)], colour, 7)
    s.add('<g stroke-dasharray="3 7">')
    s.curve([at(k / 100, cosh(k / 100)) for k in range(a, b + 1, 2)], '#fff', 3)
    s.add('</g>')


def chain(t, num):
    s = Sheet(700, 410)
    at = wall(s, t, num)
    s.add('<g stroke-dasharray="9 6">')
    s.curve([at(k / 50, painted(k / 50)) for k in range(-100, 101)], ORANGE, 3)
    s.add('</g>')
    links(s, at)
    s.text(at(1.3, 0)[0] - 8, at(0, 2.36)[1], t['paint'], ORANGE, at='end', bold=True)
    s.text(at(1.3, 0)[0] + 22, at(0, 1.72)[1], t['chain'], BLUE, at='start', bold=True)
    for x, side in ((-2, 1), (2, -1)):
        s.text(at(x, 0)[0] + 18 * side, at(0, HOOK)[1] - 2, t['hook'], at='start' if side == 1 else 'end')
    return s


def halves(t, num):
    s = Sheet(700, 410)
    at = frame(s, (60, 40, 560, 300), (-2, -1, 0, 1, 2), (0, 2, 4, 6, 8), 'x', '', num)
    for f, colour, width in ((exp, GREY, 2.5), (lambda x: exp(-x), GREY, 2.5), (cosh, BLUE, 4)):
        s.curve([at(k / 50, f(k / 50)) for k in range(-100, 101)], colour, width)
    s.line(*at(1.5, exp(-1.5)), *at(1.5, exp(1.5)), ORANGE, 2, '5 4')
    for f, colour in ((exp, INK), (lambda x: exp(-x), INK), (cosh, BLUE)):
        s.dot(*at(1.5, f(1.5)), colour, 5)
    s.text(at(1.5, 0)[0] - 10, at(0, exp(1.5))[1] - 4, 'e^x', at='end', bold=True)
    s.text(at(-1.5, 0)[0] + 12, at(0, exp(1.5))[1] - 4, 'e^(−x)', at='start', bold=True)
    s.text(at(2, 0)[0] + 10, at(0, cosh(2))[1] + 5, 'cosh x', BLUE, at='start', bold=True)
    return s


def slope(t, num):
    s = Sheet(700, 410)
    at = wall(s, t, num)
    links(s, at)
    s.curve([at(k / 50, cosh(k / 50)) for k in range(51)], ORANGE, 7)
    a, b = .5, 1.7
    s.line(*at(a, cosh(1) + sinh(1) * (a - 1)), *at(b, cosh(1) + sinh(1) * (b - 1)), INK, 2)
    s.dot(*at(1, cosh(1)), INK, 7)
    s.text(at(.95, 0)[0], at(0, 1.95)[1], f'{t["slope"]} {num(sinh(1), 4)}', at='end', bold=True)
    s.text(at(-.35, 0)[0], at(0, .45)[1], f'{t["length"]} {num(sinh(1), 4)} m', ORANGE, bold=True)
    s.text(at(-.35, 0)[0], at(0, .45)[1] + 24, t['trust'], size=15)
    return s


def far(t, num):
    s = Sheet(700, 410)
    at = frame(s, (60, 40, 500, 300), (0, 1, 2, 3), (0, 2, 4, 6, 8, 10), 'x', '', num)
    s.add('<g stroke-dasharray="8 5">')
    s.curve([at(k / 50, exp(k / 50) / 2) for k in range(150)], INK, 2)
    s.add('</g>')
    s.curve([at(k / 50, cosh(k / 50)) for k in range(150)], BLUE, 3.5)
    s.curve([at(k / 50, sinh(k / 50)) for k in range(150)], ORANGE, 3.5)
    s.text(at(1.2, 0)[0], at(0, 2.7)[1], 'cosh x', BLUE, bold=True)
    s.text(at(1.45, 0)[0], at(0, .95)[1], 'sinh x', ORANGE, bold=True)
    s.text(at(3, 0)[0] + 10, at(0, 9.9)[1], t['half'], at='start', bold=True, size=15)
    return s


def pair(t, num):
    s = Sheet(700, 370)
    x0, y0, r = 160, 180, 105
    s.line(x0 - 130, y0, x0 + 130, y0, GREY, 1.2)
    s.line(x0, y0 - 130, x0, y0 + 130, GREY, 1.2)
    s.curve([(x0 + r * cos(k * pi / 60), y0 - r * sin(k * pi / 60)) for k in range(121)], BLUE, 3.5)
    a, b = x0 + r * cos(1), y0 - r * sin(1)
    s.line(x0, y0, a, b, INK, 1.5)
    s.dot(a, b, ORANGE, 8)
    s.text(a + 12, b - 6, f'({num(cos(1), 3)}{t["sep"]}{num(sin(1), 3)})', at='start', bold=True, size=15)
    s.text(x0, y0 + 160, t['circle'], bold=True)
    x0, r = 400, 70
    s.line(x0 - 20, y0, x0 + 270, y0, GREY, 1.2)
    s.line(x0, y0 - 150, x0, y0 + 150, GREY, 1.2)
    for side in (1, -1):
        s.line(x0, y0, x0 + 148, y0 - 148 * side, GREY, 1.5, '6 5')
    s.curve([(x0 + r * cosh(k / 40), y0 - r * sinh(k / 40)) for k in range(-56, 57)], BLUE, 3.5)
    a, b = x0 + r * cosh(1), y0 - r * sinh(1)
    s.line(x0, y0, a, b, INK, 1.5)
    s.dot(a, b, ORANGE, 8)
    s.text(a + 14, b + 6, f'({num(cosh(1), 3)}{t["sep"]}{num(sinh(1), 3)})', at='start', bold=True, size=15)
    s.text(x0 + 145, y0 + 180, t['hyper'], bold=True)
    return s


def lamp(t, num):
    s = Sheet(700, 410)
    at = wall(s, t, num)
    s.line(*at(-2, 2), *at(2, 2), ORANGE, 2, '7 5')
    links(s, at)
    for x in (-LAMP, LAMP):
        s.dot(*at(x, 2), INK, 7)
        s.line(*at(x, 0), *at(x, 2), GREY, 1.3, '3 4')
        s.text(at(x, 0)[0] - (8 if x > 0 else -8), at(0, .3)[1], num(x, 3), at='end' if x > 0 else 'start', bold=True)
    x, y = at(LAMP, 2)
    s.line(x, y, x, y + 34, INK, 2)
    s.poly([(x - 9, y + 34), (x + 9, y + 34), (x + 24, y + 62), (x - 24, y + 62)], ORANGE, INK, 1.5)
    s.text(x + 32, y + 60, t['lamp'], at='start')
    return s


def road(t, num):
    s = Sheet(700, 300)
    left, mid, right = 116, 350, 584
    chart(s, t['boxes'], dict(halves=(mid, 46), slopes=(left, 150), one=(mid, 150), u=(right, 150), chain=(left, 254), curve=(mid, 254), back=(right, 254)), [('halves', 'one'), ('slopes', 'chain'), ('one', 'curve'), ('u', 'back')])
    s.arrow(mid - 109, 62, left + 50, 113, INK, 2)
    s.arrow(mid + 109, 62, right - 50, 113, INK, 2)
    return s


PICTURES = [chain, halves, slope, far, pair, lamp, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
