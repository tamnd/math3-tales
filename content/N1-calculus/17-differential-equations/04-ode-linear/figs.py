"""The six pictures of N1 17.4: the field in the rain, rain on the glass, two fields, snow and basin, the drip, and the road."""
from math import exp

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import drip, dry, fallen, field

TEXT = {
    'en': dict(
        comma=',', y='snow (tonnes)', day='time (days)', alice="Alice's sum", field='the field', low='least on day 24: 240 tonnes',
        fall='day on which the rain falls', count='what 1 tonne of rain counts', mark='day 10: 2.72',
        full='started with 1,000', bare='started with 0', line='the line 10t − 100', diff='gap 135',
        snow="Snow: y' + y/10 = t", basin="Basin: y' − y = −x", width='way across (m)', length='place of the cork (m)',
        dose='medicine (mg)', hour='time (hours)', level='level: 200 mg', first='with a first dose of 200 mg', without='without a first dose', ninety='90 percent after 23 hours',
        rule=("y' + p · y = q", 'q comes from outside'), glass=('Times the glass', 'e to the sum of p'), one=('One slope', 'add up: one solution per start'),
        ends=[('p positive', 'the start is forgotten'), ('p negative', 'the start grows')], side=('Same rain', 'drops out of the difference'),
        titles=['A graph over 30 days. The field falls from 1,000 to 240 tonnes on day 24 and then rises a little. The dashed sum is above it and rises to 500',
                'A graph over 20 days. A curve grows from 1 through 2.72 on day 10 to 7.39 on day 20',
                'Two curves over 40 days, one from 1,000 and one from 0. Both approach a rising straight line, and the gap between them shrinks',
                'Two graphs. On the left five curves run together. On the right five curves start close together and spread out',
                'A graph over 40 hours. One curve rises from 0 towards the level 200 and is at 180 after 23 hours. A second line lies at 200 from the start',
                'Boxes: the rule, times the glass, one slope. A second way starts at the rule: the same rain drops out of the difference, so with p positive the start is forgotten and with p negative it grows']),
    'vi': dict(
        comma='', y='tuyết (tấn)', day='thời gian (ngày)', alice='tổng của Alice', field='cánh đồng', low='ít nhất vào ngày 24: 240 tấn',
        fall='ngày mưa rơi', count='1 tấn mưa được tính là', mark='ngày 10: 2,72',
        full='xuất phát từ 1000', bare='xuất phát từ 0', line='đường thẳng 10t − 100', diff='hiệu 135',
        snow="Tuyết: y' + y/10 = t", basin="Bồn nước: y' − y = −x", width='chiều ngang (m)', length='vị trí nút bấc (m)',
        dose='thuốc (mg)', hour='thời gian (giờ)', level='mức 200 mg', first='có liều đầu 200 mg', without='không có liều đầu', ninety='90 phần trăm sau 23 giờ',
        rule=("y' + p · y = q", 'q từ bên ngoài đến'), glass=('Nhân cốc nước', 'e mũ tổng dồn của p'), one=('Một độ dốc', 'mỗi chỗ xuất phát một nghiệm'),
        ends=[('p dương', 'chỗ xuất phát bị quên'), ('p âm', 'chỗ xuất phát lớn lên')], side=('Mưa như nhau', 'biến mất khỏi hiệu'),
        titles=['Đồ thị trong 30 ngày. Cánh đồng giảm từ 1000 xuống 240 tấn vào ngày 24 rồi tăng lại một chút. Tổng nét đứt nằm phía trên và tăng đến 500',
                'Đồ thị trong 20 ngày. Đường cong tăng từ 1, qua 2,72 ở ngày 10, đến 7,39 ở ngày 20',
                'Hai đường cong trong 40 ngày, một đường từ 1000, một đường từ 0. Cả hai tiến về một đường thẳng đi lên và khoảng cách giữa chúng nhỏ dần',
                'Hai đồ thị. Bên trái năm đường cong chụm lại. Bên phải năm đường cong xuất phát gần nhau rồi tỏa ra',
                'Đồ thị trong 40 giờ. Một đường tăng từ 0 về mức 200 và đạt 180 sau 23 giờ. Đường thứ hai nằm ở mức 200 ngay từ đầu',
                'Các ô: phương trình, nhân cốc nước, một độ dốc. Đường thứ hai cũng đi từ phương trình: mưa như nhau thì biến mất khỏi hiệu, nên p dương thì chỗ xuất phát bị quên, p âm thì chỗ xuất phát lớn lên']),
}


def frame(s, num, box, xs, ys, xname, yname, comma=',', every=1):
    """A small graph in the box (left, top, width, height). It returns the function from values to places."""
    (x0, y0, w, h), (a, b), (c, d) = box, (xs[0], xs[-1]), (ys[0], ys[-1])

    def at(x, y):
        return x0 + (x - a) / (b - a) * w, y0 + h - (y - c) / (d - c) * h
    for v in ys:
        s.line(*at(a, v), *at(b, v), PALE, 1)
        s.text(x0 - 8, at(a, v)[1] + 5, f'{v:,}'.replace(',', comma) if v >= 1000 else num(v, 3) if 0 < v < .01 else num(v), '#666', at='end', size=14)
    for v in xs[::every]:
        s.line(at(v, c)[0], y0 + h, at(v, c)[0], y0 + h + 5, GREY, 1.2)
        s.text(at(v, c)[0], y0 + h + 21, f'{v:,}'.replace(',', comma) if v >= 1000 else num(v), '#666', size=14)
    s.line(x0, y0 + h, x0 + w, y0 + h, GREY, 1.5)
    s.line(x0, y0 + h, x0, y0 - 8, GREY, 1.5)
    s.text(x0 + w / 2, y0 + h + 44, xname, size=15)
    s.text(x0 - 8, y0 - 18, yname, at='start', size=15)
    return at


def graph(at, f, a, b, n=90):
    return [at(a + (b - a) * k / n, f(a + (b - a) * k / n)) for k in range(n + 1)]


def dashed(s, pts, colour, width=2.8):
    for k in range(0, len(pts) - 1, 2):
        s.line(*pts[k], *pts[k + 1], colour, width)


def rain(t, num):
    s = Sheet(700, 380)
    at = frame(s, num, (80, 46, 560, 270), (0, 5, 10, 15, 20, 25, 30), (0, 250, 500, 750, 1000), t['day'], t['y'], t['comma'])
    dashed(s, graph(at, lambda d: dry(d) + fallen(d), 0, 30, 60), ORANGE)
    s.curve(graph(at, field, 0, 30), BLUE, 4)
    s.dot(*at(24, field(24)), BLUE, 7)
    s.text(at(24, 0)[0], at(0, 160)[1], t['low'], size=15)
    s.text(at(23, 0)[0], at(0, 430)[1], t['alice'], ORANGE, at='middle', bold=True)
    s.text(at(5.2, 0)[0], at(0, 680)[1], t['field'], BLUE, at='start', bold=True)
    return s


def glass(t, num):
    s = Sheet(700, 360)
    at = frame(s, num, (80, 46, 560, 250), (0, 5, 10, 15, 20), (0, 2, 4, 6, 8), t['fall'], t['count'])
    s.curve(graph(at, lambda d: exp(d / 10), 0, 20), BLUE, 4)
    for d in (0, 10, 20):
        s.line(*at(d, 0), *at(d, exp(d / 10)), GREY, 1.5, '4 4')
        s.dot(*at(d, exp(d / 10)), BLUE, 7)
    s.text(at(.4, 0)[0], at(0, 1.5)[1], num(1), at='start', bold=True)
    s.text(at(9.7, 0)[0], at(0, 3.2)[1], t['mark'], at='end', bold=True)
    s.text(at(19.6, 0)[0], at(0, 7.4)[1], num(7.39), at='end', bold=True)
    return s


def fields(t, num):
    s = Sheet(700, 390)
    at = frame(s, num, (80, 46, 560, 280), (0, 10, 20, 30, 40), (0, 250, 500, 750, 1000), t['day'], t['y'], t['comma'])
    dashed(s, graph(at, lambda d: 10 * d - 100, 10, 40, 40), GREY, 2)
    s.line(*at(20, field(20)), *at(20, field(20, 0)), INK, 3)
    s.curve(graph(at, field, 0, 40), BLUE, 4)
    s.curve(graph(at, lambda d: field(d, 0), 0, 40), ORANGE, 4)
    s.text(at(4.6, 0)[0], at(0, 700)[1], t['full'], BLUE, at='start', bold=True)
    s.text(at(.8, 0)[0], at(0, 95)[1], t['bare'], ORANGE, at='start', bold=True, size=15)
    s.text(at(20.6, 0)[0], at(0, 168)[1], t['diff'], at='start', size=15)
    s.text(at(24.5, 0)[0], at(0, 60)[1], t['line'], '#555', at='start', size=15)
    return s


def pair(t, num):
    s = Sheet(700, 350)
    at = frame(s, num, (62, 72, 250, 210), (0, 10, 20, 30, 40), (0, 250, 500, 750, 1000), t['day'], t['y'], t['comma'])
    for start in (0, 250, 500, 750, 1000):
        s.curve(graph(at, lambda d, start=start: field(d, start), 0, 40), BLUE, 2.8)
    s.text(187, 24, t['snow'], bold=True)
    at = frame(s, num, (420, 72, 250, 210), (0, 1, 2, 3), (0, 1, 2, 3, 4, 5), t['length'], t['width'])
    for c in (-.1, -.05, 0, .05, .1):
        pts = [p for p in graph(at, lambda x, c=c: x + 1 + c * exp(x), 0, 3) if 70 < p[1] < 283]
        s.curve(pts, ORANGE, 2.8)
    s.text(545, 24, t['basin'], bold=True)
    return s


def tube(t, num):
    s = Sheet(700, 370)
    at = frame(s, num, (80, 46, 560, 260), (0, 10, 20, 30, 40), (0, 50, 100, 150, 200, 250), t['hour'], t['dose'])
    s.line(*at(0, 200), *at(40, 200), ORANGE, 4)
    s.curve(graph(at, drip, 0, 40), BLUE, 4)
    s.line(*at(23, 0), *at(23, 180), GREY, 1.5, '4 4')
    s.dot(*at(23, 180), BLUE, 7)
    s.dot(*at(0, 200), ORANGE, 7)
    s.text(at(.8, 0)[0], at(0, 213)[1], t['first'], ORANGE, at='start', bold=True, size=15)
    s.text(at(39.6, 0)[0], at(0, 213)[1], t['level'], at='end', size=15)
    s.text(at(8.6, 0)[0], at(0, 95)[1], t['without'], BLUE, at='start', bold=True, size=15)
    s.text(at(23.6, 0)[0], at(0, 150)[1], t['ninety'], at='start', size=15)
    return s


def box(s, x, y, w, words, fill=SAND, stroke=INK):
    s.rect(x, y, w, 64, fill, stroke, r=9)
    s.text(x + w / 2, y + 27, words[0], bold=True, size=15)
    s.text(x + w / 2, y + 49, words[1], size=14)


def road(t, num):
    s = Sheet(700, 290)
    box(s, 10, 112, 162, t['rule'])
    box(s, 214, 20, 196, t['glass'])
    box(s, 452, 20, 236, t['one'])
    box(s, 214, 204, 196, t['side'], '#fbeee2', ORANGE)
    box(s, 494, 112, 194, t['ends'][0])
    box(s, 494, 216, 194, t['ends'][1])
    s.arrow(174, 132, 212, 66, INK, 2)
    s.arrow(412, 52, 450, 52, INK, 2)
    s.arrow(174, 156, 212, 226, ORANGE, 2)
    s.arrow(412, 226, 492, 152, ORANGE, 2)
    s.arrow(412, 240, 492, 248, ORANGE, 2)
    return s


def draw(lang, t, num):
    for n, picture in enumerate((rain, glass, fields, pair, tube, road)):
        picture(t, num).save(f'{n + 1:02d}', lang, t['titles'][n])


both(draw, TEXT)
