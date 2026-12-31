"""The six pictures of N1 16.4: the counters, the logarithms of both runners, the small race, the mirror and x^x."""
from math import exp, log

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CUBE, LAST, digits

TEXT = {
    'en': dict(
        x='minutes', digits='digits', tap='the tap', runner='x¹⁰⁰', cube='x³', litres='litres', ln='logarithm', most='largest lead: 360.5', zeros='zeros of x', root='x to the power 0.01', log='ln x', value='value',
        boxes=dict(race=('The race', 'x¹⁰⁰ against eˣ'), logs=('Take logarithms', '100 ln x against x'), pipe=('One pipe more', 'eˣ beats each power'), mirror=('In the mirror', 'ln x loses to each root'), zero=('Near 0', 'x ln x → 0, xˣ → 1'),
                   when=('The hour', 'minute 647.28')),
        titles=['Pairs of bars for the minutes 10, 100, 500, 720 and 1000. The runner has 101, 201, 270, 286 and 301 digits, the tap 5, 44, 218, 313 and 435',
                'A straight line for the tap and a bent curve for the runner. The gap is largest at minute 100, and they meet at minute 647.28',
                'The curves of x cubed and of the tap from minute 0 to 6. The cube is higher between 1.86 and 4.54',
                'Over the number of zeros of x, the logarithm is a straight line and the hundredth root a curve. The curve passes the line just after 281',
                'The curve of x to the power x from 0 to 1. It starts near 1, sinks to 0.69 and rises to 1',
                'A map: the race leads to the logarithms and to the pipe with one more. The logarithms give the hour. The pipe leads to the mirror race and from there to the limits near 0']),
    'vi': dict(
        x='phút', digits='số chữ số', tap='vòi', runner='x¹⁰⁰', cube='x³', litres='lít', ln='logarit', most='cách xa nhất: 360,5', zeros='số chữ số 0 của x', root='x mũ 0,01', log='ln x', value='giá trị',
        boxes=dict(race=('Cuộc đua', 'x¹⁰⁰ đấu với eˣ'), logs=('Lấy logarit', '100 ln x đấu với x'), pipe=('Ống hơn một bậc', 'eˣ thắng mọi lũy thừa'), mirror=('Trong gương', 'ln x thua mọi cái căn'), zero=('Gần 0', 'x ln x → 0, xˣ → 1'),
                   when=('Giờ vượt', 'phút 647,28')),
        titles=['Từng cặp cột ở các phút 10, 100, 500, 720 và 1000. Tay đua có 101, 201, 270, 286 và 301 chữ số, vòi có 5, 44, 218, 313 và 435',
                'Vòi là đường thẳng, tay đua là đường cong. Khoảng cách lớn nhất ở phút 100, hai đường gặp nhau ở phút 647,28',
                'Đường cong x mũ ba và đường cong của vòi từ phút 0 đến phút 6. Mũ ba cao hơn trong khoảng từ 1,86 đến 4,54',
                'Theo số chữ số 0 của x, logarit là đường thẳng, căn bậc một trăm là đường cong. Đường cong vượt đường thẳng ngay sau 281',
                'Đường cong x mũ x từ 0 đến 1. Đường này bắt đầu gần 1, xuống 0,69 rồi lên lại 1',
                'Sơ đồ: cuộc đua dẫn đến logarit và đến ống hơn một bậc. Logarit cho biết giờ vượt. Cái ống dẫn đến cuộc đua trong gương, rồi đến các giới hạn gần 0']),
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


def counters(t, num):
    s = Sheet(700, 380)
    base, k = 320, .58
    for i, x in enumerate((10, 100, 500, 720, 1000)):
        a, b = digits(x)
        left = 60 + 126 * i
        for j, (v, colour) in enumerate(((a, ORANGE), (b, BLUE))):
            s.rect(left + 48 * j, base - v * k, 42, v * k, colour, r=2)
            s.text(left + 21 + 48 * j, base - v * k - 9, num(v), size=15, bold=v == max(a, b))
        s.text(left + 45, base + 24, num(x), size=15)
    s.line(40, base, 670, base, GREY, 1.5)
    s.text(670, base + 46, t['x'], at='end', size=15)
    s.text(40, 28, t['digits'], at='start', size=15)
    s.rect(60, 48, 16, 16, ORANGE)
    s.text(84, 62, t['runner'], at='start', size=15)
    s.rect(60, 74, 16, 16, BLUE)
    s.text(84, 88, t['tap'], at='start', size=15)
    return s


def logs(t, num):
    s = Sheet(700, 410)
    at = frame(s, (70, 40, 520, 300), (0, 200, 400, 600, 800), (0, 200, 400, 600, 800), t['x'], t['ln'], num)
    s.line(*at(0, 0), *at(800, 800), BLUE, 3.5)
    s.curve([at(1.01 + k * k / 200, 100 * log(1.01 + k * k / 200)) for k in range(400)], ORANGE, 3.5)
    s.line(*at(100, 100), *at(100, 460.5), INK, 2, '5 4')
    s.text(at(112, 0)[0], at(0, 380)[1], t['most'], at='start', size=15)
    s.dot(*at(LAST, LAST), INK, 7)
    s.text(at(LAST, 0)[0] + 8, at(0, LAST)[1] + 26, num(LAST), at='start', bold=True)
    s.text(at(800, 0)[0] + 10, at(0, 800)[1] + 6, t['tap'], at='start', bold=True)
    s.text(at(800, 0)[0] + 10, at(0, 100 * log(800))[1] + 6, t['runner'], at='start', bold=True)
    return s


def small(t, num):
    s = Sheet(700, 400)
    at = frame(s, (70, 40, 520, 290), (0, 1, 2, 3, 4, 5), (0, 25, 50, 75, 100, 125, 150), t['x'], t['litres'], num)
    s.curve([at(k / 40, exp(k / 40)) for k in range(201)], BLUE, 3.5)
    s.curve([at(k / 40, (k / 40)**3) for k in range(201)], ORANGE, 3.5)
    for v in CUBE:
        s.dot(*at(v, v**3), INK, 6)
        s.line(at(v, 0)[0], at(v, v**3)[1] + 7, *at(v, 0), INK, 1.5, '4 4')
    s.text(at(CUBE[0], 0)[0] - 8, at(0, 16)[1], num(CUBE[0]), at='end', bold=True)
    s.text(at(CUBE[1], 0)[0] - 10, at(0, 101)[1], num(CUBE[1]), at='end', bold=True)
    s.text(at(5, 0)[0] + 10, at(0, 146)[1], t['tap'], at='start', bold=True)
    s.text(at(5, 0)[0] + 10, at(0, 121)[1], t['cube'], at='start', bold=True)
    return s


def mirror(t, num):
    s = Sheet(700, 400)
    at = frame(s, (70, 40, 470, 290), (0, 50, 100, 150, 200, 250, 300), (0, 250, 500, 750, 1000), t['zeros'], t['value'], num)
    s.line(*at(0, 0), *at(300, 300 * log(10)), BLUE, 3.5)
    s.curve([at(k, 10**(k / 100)) for k in range(301)], ORANGE, 3.5)
    k = LAST / log(10)
    s.dot(*at(k, LAST), INK, 7)
    s.text(at(k, 0)[0] - 12, at(0, LAST)[1] - 10, num(k, 1), at='end', bold=True)
    s.text(at(300, 0)[0] + 10, at(0, 690)[1] + 6, t['log'], at='start', bold=True)
    s.text(at(300, 0)[0] + 10, at(0, 1000)[1] + 6, t['root'], at='start', bold=True, size=15)
    return s


def itself(t, num):
    s = Sheet(700, 370)
    at = frame(s, (70, 40, 560, 270), (0, .2, .4, .6, .8, 1), (.6, .7, .8, .9, 1), 'x', 'xˣ', num)
    s.curve([at(v, v**v) for v in [k * k / 40000 + 1e-6 for k in range(201)]], BLUE, 3.5)
    for v, dx, dy in ((.1, 12, 2), (.01, 14, 6)):
        s.dot(*at(v, v**v), INK, 6)
        s.text(at(v, 0)[0] + dx, at(0, v**v)[1] + dy, num(v**v, 3), at='start', bold=True)
    return s


def road(t, num):
    s = Sheet(700, 300)
    left, mid, right = 116, 350, 584
    chart(s, t['boxes'], dict(race=(left, 98), logs=(mid, 46), when=(right, 46), pipe=(mid, 150), mirror=(right, 150), zero=(right, 254)), [('logs', 'when'), ('pipe', 'mirror'), ('mirror', 'zero')])
    s.arrow(left + 109, 84, mid - 109, 58, INK, 2)
    s.arrow(left + 109, 112, mid - 109, 138, INK, 2)
    return s


PICTURES = [counters, logs, small, mirror, itself, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
