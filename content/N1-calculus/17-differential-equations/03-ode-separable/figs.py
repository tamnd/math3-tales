"""The seven pictures of N1 17.3: the southern heap, the two sheets, the two areas, the snowball, the rumour, its speed, and the road."""
from math import exp, log

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import VILLAGE, ball, rumour, snow, wrong

TEXT = {
    'en': dict(
        comma=',', y='snow (tonnes)', day='time (days)', oliver="Oliver's formula", heap='the heap', ten='day 10: 368 and not 135',
        left='What the snow does', right='What the day does', lfun='slope of ln y', rfun='slope of −t²/100', same='the same slope', rule="the rule: y' = −(t/50) · y",
        over='sum over the snow', days='sum over the days', area='area 1', inv='1 / y', part='t / 50',
        hour='time (hours after midnight)', ball='snowball (tonnes)', wall='midnight', exp="y' = y", sq="y' = y²", none='0 tonnes stay 0 tonnes',
        noon='time (hours after noon)', people='people who know', all='the village: 500', half='half: 250', ear='each story finds a new ear', real='y (1 − y)', when='after about 2.2 hours',
        speed='speed (part per hour)', know='part of the village that knows', few='few who tell', many='few who can hear it', top='half: fastest',
        rule2=("The rule y' = g(t) · h(y)", 'time times amount'), sort=('Sort', 'snow left, day right'), zero=('Look first: h(y) = 0', 'solutions that stand still'),
        outs=[('It dies away', 'snow under a stronger sun'), ('It ends in finite time', "snowball, y' = y²"), ('It levels off', 'rumour in a village')],
        titles=['A graph over 15 days. The curve of the heap falls slowly at first, and at day 10 it is at 368. A dashed curve falls faster and is at 135',
                'Two sheets of paper side by side. The left one shows y prime over y, the right one minus t over 50, with an equals sign between them',
                'Left: an area under the curve 1 over y between 368 and 1,000. Right: a triangle under the line t over 50 from 0 to 10. Both areas are 1',
                'A graph over 24 hours. A curve goes through 1, 2, 4 and 10 tonnes and rises along the wall at midnight. A second curve ends at 2.7, and a line lies at 0',
                'A graph over 8 hours. A dashed curve leaves the picture after 2.3 hours. A solid S goes through 250 and approaches 500',
                'A hill with its top at one half and the height one quarter',
                'Boxes: before sorting one looks for the solutions that stand still. After sorting three arrows lead to dying away, ending and levelling off']),
    'vi': dict(
        comma='', y='tuyết (tấn)', day='thời gian (ngày)', oliver='công thức của Oliver', heap='đống tuyết', ten='ngày 10: 368 chứ không phải 135',
        left='Phần của tuyết', right='Phần của ngày', lfun='độ dốc của ln y', rfun='độ dốc của −t²/100', same='cùng độ dốc', rule="chỉ dẫn: y' = −(t/50) · y",
        over='cộng theo tuyết', days='cộng theo ngày', area='diện tích 1', inv='1 / y', part='t / 50',
        hour='thời gian (số giờ sau nửa đêm)', ball='cầu tuyết (tấn)', wall='nửa đêm', exp="y' = y", sq="y' = y²", none='0 tấn thì mãi là 0 tấn',
        noon='thời gian (số giờ sau buổi trưa)', people='số người biết tin', all='cả làng: 500', half='nửa làng: 250', ear='lần kể nào cũng có người mới', real='y (1 − y)', when='sau khoảng 2,2 giờ',
        speed='tốc độ (phần làng mỗi giờ)', know='phần dân làng đã biết', few='ít người kể', many='còn ít người để nghe', top='nửa làng: nhanh nhất',
        rule2=("Phương trình y' = g(t) · h(y)", 'thời gian nhân đại lượng'), sort=('Xếp riêng', 'tuyết bên trái, ngày bên phải'), zero=('Tìm trước: h(y) = 0', 'những nghiệm đứng yên'),
        outs=[('Tắt dần', 'nắng mỗi ngày một gắt'), ('Chấm dứt sau hữu hạn ngày', "cầu tuyết, y' = y²"), ('Phẳng dần', 'tin đồn trong làng')],
        titles=['Đồ thị trong 15 ngày. Đường của đống tuyết lúc đầu giảm chậm, đến ngày 10 còn 368. Đường nét đứt giảm nhanh hơn và chỉ còn 135',
                'Hai tờ giấy đặt cạnh nhau. Tờ bên trái ghi y phẩy chia y, tờ bên phải ghi âm t chia 50, ở giữa có dấu bằng',
                'Bên trái: diện tích dưới đường 1 chia y, từ 368 đến 1000. Bên phải: tam giác dưới đường t chia 50, từ 0 đến 10. Cả hai diện tích bằng 1',
                'Đồ thị trong 24 giờ. Một đường cong đi qua 1, 2, 4, 10 tấn rồi dựng đứng sát bức tường nửa đêm. Đường thứ hai dừng ở 2,7, và một đường nằm ở mức 0',
                'Đồ thị trong 8 giờ. Đường nét đứt ra khỏi hình sau 2,3 giờ. Đường chữ S nét liền đi qua 250 và tiến về 500',
                'Một ngọn đồi có đỉnh ở một nửa, cao một phần tư',
                'Các ô: trước khi xếp phải tìm những nghiệm đứng yên. Sau khi xếp, ba mũi tên dẫn đến tắt dần, chấm dứt và phẳng dần']),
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


def heap(t, num):
    s = Sheet(700, 380)
    at = frame(s, num, (80, 46, 560, 270), (0, 5, 10, 15), (0, 250, 500, 750, 1000), t['day'], t['y'], t['comma'])
    s.curve(graph(at, wrong, 0, 15), ORANGE, 0.1)
    pts = graph(at, wrong, 0, 15, 48)
    for k in range(0, 48, 2):
        s.line(*pts[k], *pts[k + 1], ORANGE, 2.8)
    s.curve(graph(at, snow, 0, 15), BLUE, 4)
    s.line(*at(10, wrong(10)), *at(10, snow(10)), GREY, 1.5, '4 4')
    s.dot(*at(10, snow(10)), BLUE, 7)
    s.dot(*at(10, wrong(10)), ORANGE, 7)
    s.text(at(10.3, 0)[0], at(0, 400)[1], t['ten'], at='start', size=15)
    s.text(at(6.4, 0)[0], at(0, 760)[1], t['heap'], BLUE, at='start', bold=True)
    s.text(at(.4, 0)[0], at(0, 300)[1], t['oliver'], ORANGE, at='start', bold=True)
    return s


def sheets(t, num):
    s = Sheet(700, 330)
    s.rect(20, 12, 660, 300, '#d9cbb0', INK, 2, r=4)
    for x in (180, 350, 520):
        s.line(x, 12, x, 312, '#b9a77f', 1.5)
    s.text(350, 44, t['rule'], bold=True)
    for x, head, top, low, name, colour in ((60, 'left', "y'", 'y', 'lfun', BLUE), (390, 'right', '−t', '50', 'rfun', ORANGE)):
        s.rect(x, 66, 250, 220, '#fffdf8', INK, 1.5)
        s.dot(x + 125, 76, INK, 4)
        s.text(x + 125, 106, t[head], colour, bold=True)
        s.text(x + 125, 158, top, size=30)
        s.line(x + 98, 170, x + 152, 170, INK, 2.5)
        s.text(x + 125, 204, low, size=30)
        s.text(x + 125, 258, t[name], size=16)
    s.rect(322, 148, 56, 44, '#fffdf8', INK, 1.5, r=6)
    s.text(350, 182, '=', size=34, bold=True)
    return s


def areas(t, num):
    s = Sheet(700, 350)
    at = frame(s, num, (60, 70, 250, 210), (0, 200, 400, 600, 800, 1000), (0, .001, .002, .003, .004), t['y'], t['inv'], t['comma'])
    low = snow(10)
    s.poly([at(low, 0)] + graph(at, lambda y: 1 / y, low, 1000) + [at(1000, 0)], BLUE, None, opacity=.3)
    s.curve(graph(at, lambda y: 1 / y, 250, 1000), BLUE, 3.5)
    s.text(185, 24, t['over'], bold=True)
    s.text(at(620, 0)[0], at(0, .0005)[1], t['area'], bold=True, size=15)
    s.text(at(low, 0)[0], at(0, .003)[1], '368', bold=True, size=15, at='start')
    s.line(*at(low, 0), *at(low, 1 / low), BLUE, 2)
    at = frame(s, num, (410, 70, 250, 210), (0, 2, 4, 6, 8, 10), (0, .05, .1, .15, .2), t['day'], t['part'], t['comma'])
    s.poly([at(0, 0), at(10, .2), at(10, 0)], ORANGE, None, opacity=.3)
    s.line(*at(0, 0), *at(10, .2), ORANGE, 3.5)
    s.text(535, 24, t['days'], bold=True)
    s.text(at(7, 0)[0], at(0, .04)[1], t['area'], bold=True, size=15)
    return s


def snowball(t, num):
    s = Sheet(700, 410)
    at = frame(s, num, (70, 46, 520, 300), (0, 6, 12, 18, 24), (0, 2, 4, 6, 8, 10), t['hour'], t['ball'])
    x = at(24, 0)[0]
    s.line(x, 40, x, 346, INK, 2.5, '8 5')
    s.text(x + 10, 60, t['wall'], at='start', bold=True, size=15)
    s.curve(graph(at, lambda h: exp(h / 24), 0, 24), GREY, 2.5)
    s.text(x + 10, at(0, 2.7)[1] + 5, num(2.7), at='start', size=15)
    s.text(at(19, 0)[0], at(0, 1.25)[1], t['exp'], '#555', at='start', size=15)
    s.curve(graph(at, lambda h: ball(h / 24), 0, 21.6), BLUE, 4)
    for h in (0, 12, 18, 21.6):
        s.dot(*at(h, ball(h / 24)), BLUE, 6)
        s.text(at(h, 0)[0] + (-10 if h else 10), at(0, ball(h / 24))[1] - 10, num(round(ball(h / 24))), at='end' if h else 'start', bold=True, size=15)
    s.text(at(15.2, 0)[0], at(0, 5)[1], t['sq'], BLUE, at='end', bold=True)
    s.line(*at(0, 0), *at(24, 0), ORANGE, 4)
    s.text(at(1, 0)[0], at(0, .28)[1], t['none'], ORANGE, at='start', bold=True, size=15)
    return s


def village(t, num):
    s = Sheet(700, 400)
    at = frame(s, num, (70, 46, 560, 290), (0, 1, 2, 3, 4, 5, 6, 7, 8), (0, 100, 200, 300, 400, 500, 600), t['noon'], t['people'])
    s.line(*at(0, 500), *at(8, 500), INK, 2, '4 5')
    s.text(at(8, 0)[0], at(0, 520)[1], t['all'], at='end', size=15)
    pts = graph(at, lambda h: 50 * exp(h), 0, log(12), 24)
    for k in range(0, 24, 2):
        s.line(*pts[k], *pts[k + 1], ORANGE, 2.8)
    s.text(at(2.45, 0)[0], at(0, 565)[1], t['ear'], ORANGE, at='start', bold=True, size=15)
    s.curve(graph(at, lambda h: VILLAGE * rumour(h), 0, 8), BLUE, 4)
    s.dot(*at(log(9), 250), BLUE, 7)
    s.text(at(2.5, 0)[0], at(0, 246)[1], t['half'] + ',', at='start', size=15)
    s.text(at(2.5, 0)[0], at(0, 246)[1] + 20, t['when'], at='start', size=15)
    return s


def speed(t, num):
    s = Sheet(700, 350)
    at = frame(s, num, (90, 50, 520, 230), (0, .25, .5, .75, 1), (0, .05, .1, .15, .2, .25), t['know'], t['speed'])
    s.curve(graph(at, lambda y: y * (1 - y), 0, 1), BLUE, 4)
    s.line(*at(.5, 0), *at(.5, .25), GREY, 1.5, '5 5')
    s.dot(*at(.5, .25), BLUE, 7)
    s.text(at(.5, 0)[0] + 14, at(0, .25)[1] - 10, t['top'], at='start', bold=True, size=15)
    s.text(at(.2, 0)[0], at(0, .045)[1], t['few'], at='middle', size=15)
    s.text(at(.8, 0)[0], at(0, .045)[1], t['many'], at='middle', size=15)
    return s


def box(s, x, y, w, words, fill=SAND, stroke=INK):
    s.rect(x, y, w, 64, fill, stroke, r=9)
    s.text(x + w / 2, y + 27, words[0], bold=True, size=15)
    s.text(x + w / 2, y + 49, words[1], size=14)


def road(t, num):
    s = Sheet(700, 290)
    box(s, 8, 112, 224, t['rule2'])
    box(s, 236, 8, 200, t['zero'], '#fbeee2', ORANGE)
    box(s, 260, 112, 176, t['sort']) if t['comma'] else box(s, 254, 112, 192, t['sort'])
    s.arrow(150, 108, 232, 52, ORANGE, 2)
    s.arrow(234, 144, 258 if t['comma'] else 252, 144, INK, 2, head=8)
    for k, words in enumerate(t['outs']):
        y = 8 + 105 * k
        box(s, 474, y, 222, words)
        s.arrow(438 if t['comma'] else 448, 144, 472, y + 32, INK, 2)
    return s


def draw(lang, t, num):
    for n, picture in enumerate((heap, sheets, areas, snowball, village, speed, road)):
        picture(t, num).save(f'{n + 1:02d}', lang, t['titles'][n])


both(draw, TEXT)
