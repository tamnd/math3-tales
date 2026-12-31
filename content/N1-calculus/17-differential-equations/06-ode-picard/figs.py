"""The six pictures of N1 17.6: the bucket, three films, the rope, the guesses, the box, and the road."""
from math import exp, sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import STARTS, ball, bucket, film, guess

TEXT = {
    'en': dict(
        min='time (minutes)', h='height (cm)', back='minutes before six', y='height (cm)', names=('Alice', 'Oliver', 'Abel'), end='six o’clock: empty',
        withrope='Rule y: with a rope', without='Rule 2√y: without a rope', height='height y', rule='value of the rule', steep='steeper and steeper',
        t='time t', value='y', true='solution', time='time t', box='the box', life='lives until t = 1', quarter='safe up to 1/4',
        cont=('The rule is continuous', 'the start is given'), peano=('At least one solution', 'Peano, taken on trust'), rope=('The rule has a rope', 'a box, the constant L'),
        one=('Exactly one solution', 'for a certain time'), none=('No rope', 'as with the bucket'), many=('Perhaps many', 'the rule cannot choose'),
        titles=['Seven buckets with less and less water: 36, 25, 16, 9, 4, 1 and 0 centimetres after 0 to 6 minutes',
                'Three curves that lie at 0 first and leave it at 0, 2 and 4 minutes. Each one then rises like a parabola up to 36',
                'Two graphs. On the left a straight line. On the right a root curve with three lines from 0 to points on it, each one steeper than the last',
                'Five curves over time from 0 to 2 that start at 1: a level line, a sloping line, and curves that come nearer and nearer to the solution',
                'A square box around the point 0, 1. Two dashed lines with the slopes 4 and minus 4 leave it at one quarter. The solution stays between them and climbs out later',
                'Boxes: a continuous rule leads to at least one solution. With a rope there is exactly one, without a rope perhaps many']),
    'vi': dict(
        min='thời gian (phút)', h='độ cao (cm)', back='số phút trước sáu giờ', y='độ cao (cm)', names=('Alice', 'Oliver', 'Abel'), end='sáu giờ: rỗng',
        withrope='Chỉ dẫn y: có dây', without='Chỉ dẫn 2√y: không có dây', height='độ cao y', rule='giá trị chỉ dẫn', steep='mỗi lúc một dốc',
        t='thời gian t', value='y', true='nghiệm', time='thời gian t', box='chiếc hộp', life='sống đến t = 1', quarter='chắc chắn đến 1/4',
        cont=('Chỉ dẫn liên tục', 'biết chỗ xuất phát'), peano=('Có ít nhất một nghiệm', 'Peano, tạm tin'), rope=('Chỉ dẫn có dây', 'một chiếc hộp, hằng số L'),
        one=('Đúng một nghiệm', 'trong một thời gian'), none=('Không có dây', 'như với chiếc xô'), many=('Có thể nhiều nghiệm', 'chỉ dẫn không chọn được'),
        titles=['Bảy chiếc xô với nước ít dần: 36, 25, 16, 9, 4, 1 và 0 xentimét sau 0 đến 6 phút',
                'Ba đường cong lúc đầu nằm ở mức 0 rồi rời mức ấy ở phút 0, 2 và 4. Sau đó đường nào cũng dâng như một parabol đến 36',
                'Hai đồ thị. Bên trái là đường thẳng. Bên phải là đường căn với ba đoạn nối từ 0 đến các điểm trên đường, đoạn sau dốc hơn đoạn trước',
                'Năm đường theo thời gian từ 0 đến 2, cùng xuất phát từ 1: một đường nằm ngang, một đường dốc thẳng, rồi những đường cong tiến dần về nghiệm',
                'Một chiếc hộp vuông quanh điểm 0, 1. Hai đường nét đứt có độ dốc 4 và âm 4 ra khỏi hộp ở một phần tư. Nghiệm nằm giữa hai đường ấy và ra khỏi hộp muộn hơn',
                'Các ô: chỉ dẫn liên tục dẫn đến ít nhất một nghiệm. Có dây thì đúng một nghiệm, không có dây thì có thể nhiều nghiệm']),
}


def frame(s, num, box, xs, ys, xname, yname, comma=','):
    """A small graph in the box (left, top, width, height). It returns the function from values to places."""
    (x0, y0, w, h), (a, b), (c, d) = box, (xs[0], xs[-1]), (ys[0], ys[-1])

    def at(x, y):
        return x0 + (x - a) / (b - a) * w, y0 + h - (y - c) / (d - c) * h
    for v in ys:
        s.line(*at(a, v), *at(b, v), PALE, 1)
        s.text(x0 - 8, at(a, v)[1] + 5, f'{v:,}'.replace(',', comma) if v >= 1000 else num(v, 3) if 0 < v < .01 else num(v), '#666', at='end', size=14)
    for v in xs:
        s.line(at(v, c)[0], y0 + h, at(v, c)[0], y0 + h + 5, GREY, 1.2)
        s.text(at(v, c)[0], y0 + h + 21, f'{v:,}'.replace(',', comma) if v >= 1000 else num(v), '#666', size=14)
    s.line(x0, y0 + h, x0 + w, y0 + h, GREY, 1.5)
    s.line(x0, y0 + h, x0, y0 - 8, GREY, 1.5)
    s.text(x0 + w / 2, y0 + h + 44, xname, size=15)
    s.text(x0 - 8, y0 - 18, yname, at='start', size=15)
    return at


def graph(at, f, a, b, n=90):
    return [at(a + (b - a) * k / n, f(a + (b - a) * k / n)) for k in range(n + 1)]


def buckets(t, num):
    s = Sheet(700, 300)
    base = 220
    for k in range(7):
        x, h = 50 + 90 * k, bucket(k) * 4
        s.rect(x, base - h, 56, h, BLUE, None, 0, opacity=.45)
        s.line(x, base - 164, x, base, INK, 3)
        s.line(x + 56, base - 164, x + 56, base, INK, 3)
        s.line(x, base, x + 24, base, INK, 3)
        s.line(x + 32, base, x + 56, base, INK, 3)
        if k < 6:
            s.line(x + 28, base, x + 28, base + 14, BLUE, 4)
        s.text(x + 28, base - h - 8, str(bucket(k)), bold=True)
        s.text(x + 28, base + 34, str(k), size=15)
    s.text(350, base + 62, t['min'], size=15)
    s.text(22, 34, t['h'], at='start', size=15)
    return s


def films(t, num):
    s = Sheet(700, 380)
    at = frame(s, num, (80, 46, 540, 270), (0, 2, 4, 6, 8, 10), (0, 9, 18, 27, 36), t['back'], t['y'])
    for start, colour, down in ((STARTS['abel'], INK, 0), (STARTS['oliver'], ORANGE, -5)):
        s.line(at(0, 0)[0], at(0, 0)[1] + down, at(start, 0)[0], at(0, 0)[1] + down, colour, 4)
    for name, start, colour in zip(t['names'], STARTS.values(), (BLUE, ORANGE, INK), strict=True):
        s.curve(graph(at, lambda u, start=start: film(u, start), start, start + 6), colour, 4)
        s.text(at(start + 5.1, 0)[0] - 12, at(0, 30)[1], name, colour, at='end', bold=True)
        s.dot(*at(start, 0), colour, 7)
    return s


def rope(t, num):
    s = Sheet(700, 350)
    at = frame(s, num, (60, 72, 250, 210), (0, 1, 2, 3, 4), (0, 1, 2, 3, 4), t['height'], t['rule'])
    s.line(*at(0, 0), *at(4, 4), BLUE, 4)
    for a, b in ((.6, 1.5), (2.2, 3.4)):
        s.line(*at(a, a), *at(b, a), GREY, 1.8)
        s.line(*at(b, a), *at(b, b), ORANGE, 3)
    s.text(at(2.5, 0)[0], at(0, 1.4)[1], 'L = 1', ORANGE, at='start', bold=True, size=15)
    s.text(185, 24, t['withrope'], bold=True)
    at = frame(s, num, (420, 72, 250, 210), (0, 1, 2, 3, 4), (0, 1, 2, 3, 4), t['height'], t['rule'])
    for y in (4, 1, .2):
        s.line(*at(0, 0), *at(y, 2 * sqrt(y)), ORANGE, 2.6)
        s.dot(*at(y, 2 * sqrt(y)), ORANGE, 6)
    s.curve([at(4 * (k / 90) ** 2, 4 * k / 90) for k in range(91)], BLUE, 4)
    s.text(545, 24, t['without'], bold=True)
    s.text(at(1.75, 0)[0], at(0, 1.05)[1], t['steep'], ORANGE, at='start', bold=True, size=15)
    return s


def guesses(t, num):
    s = Sheet(700, 400)
    at = frame(s, num, (70, 46, 520, 290), (0, .5, 1, 1.5, 2), (0, 2, 4, 6, 8), t['t'], t['value'])
    for n, colour in ((0, GREY), (1, GREY), (2, GREY), (3, GREY)):
        s.curve(graph(at, lambda u, n=n: guess(n, u), 0, 2), colour, 2.6)
        s.text(at(2, 0)[0] + 10, at(0, guess(n, 2))[1] + 5, num(n), at='start', bold=True, size=15)
    s.curve(graph(at, exp, 0, 2), BLUE, 4)
    s.text(at(2, 0)[0] + 10, at(0, exp(2))[1] - 4, t['true'], BLUE, at='start', bold=True, size=15)
    s.dot(*at(0, 1), INK, 7)
    return s


def within(t, num):
    s = Sheet(700, 410)
    at = frame(s, num, (90, 46, 520, 300), (-1, -.75, -.5, -.25, 0, .25, .5, .75, 1), (0, .5, 1, 1.5, 2, 2.5), t['time'], t['value'])
    (x0, y1), (x1, y0) = at(-1, 0), at(1, 2)
    s.rect(x0, y0, x1 - x0, y1 - y0, 'none', INK, 3)
    a, b = at(-.25, 0)[0], at(.25, 0)[0]
    s.rect(a, y0, b - a, y1 - y0, ORANGE, None, 0, opacity=.12)
    for up in (1, -1):
        s.line(*at(-.25, 1 - up), *at(.25, 1 + up), ORANGE, 2.6, '8 5')
    s.curve(graph(at, ball, -1, .6), BLUE, 4)
    s.dot(*at(0, 1), INK, 7)
    s.text(at(-.95, 0)[0], at(0, 1.8)[1], t['box'], at='start', bold=True)
    s.text(at(0, 0)[0], at(0, 2.12)[1], t['quarter'], ORANGE, bold=True, size=15)
    s.text(at(.56, 0)[0], at(0, 1.6)[1], t['life'], BLUE, at='start', bold=True, size=15)
    return s


def box(s, x, y, w, words, fill=SAND, stroke=INK):
    s.rect(x, y, w, 64, fill, stroke, r=9)
    s.text(x + w / 2, y + 27, words[0], bold=True, size=15)
    s.text(x + w / 2, y + 49, words[1], size=14)


def road(t, num):
    s = Sheet(700, 300)
    box(s, 8, 116, 192, t['cont'])
    box(s, 252, 14, 210, t['rope'])
    box(s, 252, 116, 210, t['peano'], '#fbeee2', ORANGE)
    box(s, 252, 218, 210, t['none'])
    box(s, 500, 14, 194, t['one'])
    box(s, 500, 218, 194, t['many'])
    s.arrow(202, 130, 250, 66, INK, 2)
    s.arrow(202, 148, 250, 148, ORANGE, 2)
    s.arrow(202, 166, 250, 230, INK, 2)
    s.arrow(464, 46, 498, 46, INK, 2)
    s.arrow(464, 250, 498, 250, INK, 2)
    return s


def draw(lang, t, num):
    for n, picture in enumerate((buckets, films, rope, guesses, within, road)):
        picture(t, num).save(f'{n + 1:02d}', lang, t['titles'][n])


both(draw, TEXT)
