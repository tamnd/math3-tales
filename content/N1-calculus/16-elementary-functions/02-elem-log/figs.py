"""The six pictures of N1 16.2: the first tap read backwards, the strips under 1/t and the equal areas."""
from math import exp, log

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both

TEXT = {
    'en': dict(
        x='minutes', y='litres', tape='minutes on the tape', to='2 litres', three='3 litres', six='6 litres', high='height 1/t', each='0.693',
        boxes=dict(tap=('First tap', 'minutes to litres'), wall=('Area under 1/t', 'from 1 to x'), back=('Read backwards', 'litres to minutes'), strips=('Strips', 'low sum, high sum'),
                   ln=('One number: ln x', 'minutes and area agree'), add=('Rule for multiplying', 'ln(xy) = ln x + ln y'), slope=('Slope 1/x', 'minutes per litre')),
        titles=['The curve of the first tap. From 2, 3 and 6 litres one goes across to the curve and down to the minutes 0.693, 1.099 and 1.792',
                'The curve of the logarithm. It falls steeply near 0 litres, is 0 at 1 litre, 1 at 2.72 litres and about 2.3 at 10 litres',
                'A tape with minutes. The piece from 0 to 0.693 and a piece with the length 1.099 end together at 1.792',
                'The curve with the height 1 over t from 1 to 2, with ten low strips below it and ten high strips that stick out above it',
                'The curve with the height 1 over t from 1 to 8. The areas from 1 to 2, from 2 to 4 and from 4 to 8 have different colours and the same size',
                'A map with two roads. The first tap read backwards and the strips under 1 over t meet in one number, ln x. From there arrows go to the rule for multiplying and to the slope']),
    'vi': dict(
        x='phút', y='lít', tape='số phút trên thước dây', to='2 lít', three='3 lít', six='6 lít', high='độ cao 1/t', each='0,693',
        boxes=dict(tap=('Vòi thứ nhất', 'từ số phút ra số lít'), wall=('Diện tích dưới 1/t', 'từ 1 đến x'), back=('Đọc ngược', 'từ số lít ra số phút'), strips=('Các dải hẹp', 'tổng thấp, tổng cao'),
                   ln=('Cùng một số: ln x', 'số phút bằng diện tích'), add=('Logarit của tích', 'ln(xy) = ln x + ln y'), slope=('Đạo hàm 1/x', 'mỗi lít tốn mấy phút')),
        titles=['Đường cong của vòi thứ nhất. Từ 2, 3 và 6 lít đi ngang sang đường cong rồi đi xuống các phút 0,693; 1,099 và 1,792',
                'Đường cong logarit. Đường này tụt rất sâu ở gần 0 lít, bằng 0 tại 1 lít, bằng 1 tại 2,72 lít và khoảng 2,3 tại 10 lít',
                'Thước dây chia theo phút. Đoạn từ 0 đến 0,693 và đoạn dài 1,099 nối nhau, kết thúc ở 1,792',
                'Đường cong có độ cao 1 chia cho t từ 1 đến 2, với mười dải thấp nằm dưới và mười dải cao nhô lên trên',
                'Đường cong có độ cao 1 chia cho t từ 1 đến 8. Các mảnh từ 1 đến 2, từ 2 đến 4 và từ 4 đến 8 khác màu mà bằng nhau',
                'Sơ đồ hai con đường. Vòi thứ nhất đọc ngược và các dải dưới đường 1 chia cho t gặp nhau ở một số là ln x. Từ đó có mũi tên đến logarit của tích và đến đạo hàm']),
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


def backwards(t, num):
    s = Sheet(700, 400)
    at = frame(s, (70, 40, 560, 300), (0, .5, 1, 1.5, 2), (0, 1, 2, 3, 4, 5, 6, 7), t['x'], t['y'], num)
    s.curve([at(k / 100, exp(k / 100)) for k in range(195)], BLUE, 3.5)
    for v in (2, 3, 6):
        m = log(v)
        s.arrow(*at(0, v), at(m, v)[0] - 7, at(m, v)[1], ORANGE, 2)
        s.arrow(at(m, v)[0], at(m, v)[1] + 6, *at(m, 0), ORANGE, 2)
        s.dot(*at(m, v), INK, 6)
        s.text(at(m, 0)[0] + 6, at(0, .3)[1], num(m, 3), at='start', bold=True)
    return s


def second(t, num):
    s = Sheet(700, 400)
    at = frame(s, (70, 40, 590, 290), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10), (-3, -2, -1, 0, 1, 2, 3), t['y'], t['x'], num)
    s.curve([at(k / 100, log(k / 100)) for k in range(5, 1001)], BLUE, 3.5)
    for v, words, dy in ((1, '0', 24), (exp(1), '1', 26), (6, num(log(6), 3), 26), (10, num(log(10), 3), 26)):
        s.dot(*at(v, log(v)), INK, 6)
        s.text(at(v, 0)[0] + (6 if v < 10 else 2), at(0, log(v))[1] + dy, words, at='start' if v < 10 else 'end', bold=True)
    return s


def tape(t, num):
    s = Sheet(700, 210)
    left, unit, y = 60, 290, 110

    def place(v):
        return left + unit * v
    for a, b, colour, words in ((0, log(2), BLUE, t['to']), (log(2), log(6), ORANGE, t['three'])):
        s.rect(place(a), y - 44, place(b) - place(a), 34, colour, INK, 1.5, opacity=.35)
        s.text((place(a) + place(b)) / 2, y - 21, f"{words}: {num(b - a, 3)}", bold=True)
    s.line(place(0), y, place(2), y, INK, 2)
    for k in range(21):
        s.line(place(k / 10), y, place(k / 10), y + (12 if k % 5 == 0 else 6), INK, 1.5)
        if k % 5 == 0:
            s.text(place(k / 10), y + 30, num(k / 10), '#666', size=14)
    s.line(place(log(6)), y - 62, place(log(6)), y + 40, INK, 2, '5 4')
    s.text(place(log(6)), y + 60, f"{t['six']}: {num(log(6), 3)}", bold=True)
    s.text(place(0), y + 60, t['tape'], at='start', size=15)
    return s


def strips(t, num):
    s = Sheet(700, 370)
    at = frame(s, (70, 36, 580, 280), (1, 1.2, 1.4, 1.6, 1.8, 2), (0, .2, .4, .6, .8, 1), 't', t['high'], num)
    for k in range(10):
        a, b = 1 + k / 10, 1.1 + k / 10
        (x1, high), (x2, low), floor = at(a, 1 / a), at(b, 1 / b), at(a, 0)[1]
        s.rect(x1, high, x2 - x1, floor - high, BLUE, INK, .8, opacity=.18)
        s.rect(x1, low, x2 - x1, floor - low, BLUE, INK, .8, opacity=.4)
    s.curve([at(1 + k / 100, 1 / (1 + k / 100)) for k in range(101)], ORANGE, 3.5)
    return s


def equal(t, num):
    s = Sheet(700, 350)
    at = frame(s, (60, 36, 600, 260), (1, 2, 3, 4, 5, 6, 7, 8), (0, .25, .5, .75, 1), 't', t['high'], num)
    for a, colour, op in ((1, BLUE, .45), (2, ORANGE, .4), (4, GREY, .4)):
        points = [at(a + a * k / 60, 1 / (a + a * k / 60)) for k in range(61)]
        s.poly([at(a, 0), *points, at(2 * a, 0)], colour, INK, 1.2, op)
        s.text(at(1.45 * a, 0)[0], at(0, .3 / a if a < 4 else .06)[1], t['each'], bold=True)
    s.curve([at(1 + k / 40, 1 / (1 + k / 40)) for k in range(281)], INK, 3)
    return s


def road(t, num):
    s = Sheet(700, 300)
    left, mid, right = 116, 350, 584
    chart(s, t['boxes'], dict(tap=(left, 46), back=(mid, 46), wall=(left, 254), strips=(mid, 254), ln=(mid, 150), add=(right, 90), slope=(right, 210)), [('tap', 'back'), ('wall', 'strips'), ('back', 'ln')])
    s.arrow(mid, 219, mid, 185, INK, 2)
    s.arrow(mid + 109, 140, right - 109, 100, INK, 2)
    s.arrow(mid + 109, 160, right - 109, 200, INK, 2)
    return s


PICTURES = [backwards, second, tape, strips, equal, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
