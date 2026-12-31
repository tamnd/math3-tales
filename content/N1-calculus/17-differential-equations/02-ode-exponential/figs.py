"""The six pictures of N1 17.2: the plan and the curve, the first day, the snow and the glass, the half-lives, the tea, and the road."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import COOL, HALF, HEAP, HOT, ROOM, K, glass, snow, tea

TEXT = {
    'en': dict(
        comma=',', y='snow (tonnes)', day='time (days)', plan="Alice's plan", heap='the heap', picnic='the picnic: 247 t', noon='one day', one='only one look: 900', two='again at noon: 902.5', always='at each moment: 904.8', hours='time in the first day (hours)',
        glass='glass (litres)', prod='snow times glass', left='The snow shrinks', mid='The glass grows', right='The product stays', half='half', week='6.93 days',
        minutes='time (minutes)', deg='degrees', oliver="Oliver's plan", tea='the tea', room='the room: 20 degrees', cup='27.5 min: 50 degrees', late='40 min: 40 degrees',
        rule=('The rule', "y' = −y/10"), curve=('The curve', 'a power of e, from 1,000'), glassb=('The growing glass', 'there is no other curve'),
        outs=[('Half-life', '6.93 days for each half'), ('Tea in a room', 'the excess dies away'), ('Old wood', '30 percent: 9,950 years')],
        titles=['A graph over 14 days. A dashed straight line goes from 1,000 over 497 down to 0 at day 14, and a curve ends at 247',
                'The first day from hour 12 to hour 24, between 900 and 950 tonnes. A dashed line ends at 900, a line that leaves it at noon ends at 902.5, and a curve ends at 904.8',
                'Three small graphs over 21 days: snow falling from 1,000, a glass rising from 1 to 8.2, and their product, a level line at 1,000',
                'Bars at the days 0, 6.93, 13.86, 20.79 and 27.73 with the heights 1,000, 500, 250, 125 and 62.5, and the curve through their tops',
                'A graph over 40 minutes. A dashed line falls to 50 degrees at 20 minutes, and the curve of the tea passes 50 degrees at 27.5 minutes and sinks toward the level 20',
                'Boxes: the rule leads to the curve, the growing glass points at the curve from below, and three arrows lead to half-life, tea and old wood']),
    'vi': dict(
        comma='', y='tuyết (tấn)', day='thời gian (ngày)', plan='kế hoạch của Alice', heap='đống tuyết', picnic='buổi dã ngoại: 247 tấn', noon='một ngày', one='tính một lần: 900', two='tính lại lúc trưa: 902,5', always='tính lại từng lúc: 904,8', hours='thời gian trong ngày đầu (giờ)',
        glass='cốc nước (lít)', prod='tuyết nhân cốc nước', left='Tuyết giảm dần', mid='Nước trong cốc tăng', right='Tích không đổi', half='một nửa', week='6,93 ngày',
        minutes='thời gian (phút)', deg='độ', oliver='Oliver tính', tea='tách trà', room='nhiệt độ phòng: 20 độ', cup='27,5 phút: 50 độ', late='40 phút: 40 độ',
        rule=('Chỉ dẫn', "y' = −y/10"), curve=('Đường cong', 'lũy thừa của e, từ 1000'), glassb=('Cốc nước dâng', 'không còn đường nào khác'),
        outs=[('Chu kỳ bán rã', '6,93 ngày cho mỗi nửa'), ('Trà trong phòng', 'độ chênh giảm dần'), ('Gỗ xưa', '30 phần trăm: 9950 năm')],
        titles=['Đồ thị trong 14 ngày. Đường thẳng nét đứt đi từ 1000 qua 497 xuống 0 ở ngày 14, đường cong dừng ở 247',
                'Ngày đầu tiên từ giờ 12 đến giờ 24, từ 900 đến 950 tấn. Đường nét đứt xuống 900, đường tách ra từ lúc trưa xuống 902,5, đường cong xuống 904,8',
                'Ba đồ thị nhỏ trong 21 ngày: tuyết giảm từ 1000, nước trong cốc tăng từ 1 đến 8,2, và tích của chúng là một đường ngang ở mức 1000',
                'Các cột ở ngày 0; 6,93; 13,86; 20,79 và 27,73 cao 1000, 500, 250, 125 và 62,5, đường cong đi qua các đỉnh cột',
                'Đồ thị trong 40 phút. Đường nét đứt xuống 50 độ ở phút 20, đường của tách trà qua 50 độ ở phút 27,5 rồi tiến dần về mức 20',
                'Các ô: chỉ dẫn dẫn đến đường cong, cốc nước dâng trỏ vào đường cong từ phía dưới, ba mũi tên dẫn đến chu kỳ bán rã, tách trà và gỗ xưa']),
}


def frame(s, num, box, xs, ys, xname, yname, comma=',', pad=0):
    """A small graph in the box (left, top, width, height). It returns the function from values to places."""
    (x0, y0, w, h), (a, b), (c, d) = box, (xs[0], xs[-1]), (ys[0], ys[-1])

    def at(x, y):
        return x0 + (x - a + pad) / (b - a + 2 * pad) * w, y0 + h - (y - c) / (d - c) * h
    for v in ys:
        s.line(x0, at(a, v)[1], x0 + w, at(a, v)[1], PALE, 1)
        s.text(x0 - 8, at(a, v)[1] + 5, f'{v:,}'.replace(',', comma) if v >= 1000 else num(v), '#666', at='end', size=14)
    for v in xs:
        s.line(at(v, c)[0], y0 + h, at(v, c)[0], y0 + h + 5, GREY, 1.2)
        s.text(at(v, c)[0], y0 + h + 21, num(v), '#666', size=14)
    s.line(x0, y0 + h, x0 + w, y0 + h, GREY, 1.5)
    s.line(x0, y0 + h, x0, y0 - 8, GREY, 1.5)
    s.text(x0 + w / 2, y0 + h + 44, xname, size=15)
    s.text(x0 - 8, y0 - 18, yname, at='start', size=15)
    return at


def graph(at, f, a, b, n=80):
    return [at(a + (b - a) * k / n, f(a + (b - a) * k / n)) for k in range(n + 1)]


def plan(t, num):
    s = Sheet(700, 380)
    at = frame(s, num, (80, 46, 540, 270), (0, 7, 14), (0, 250, 500, 750, 1000), t['day'], t['y'], t['comma'])
    s.line(*at(0, 1000), *at(14, 0), ORANGE, 2.5, '8 6')
    s.curve(graph(at, snow, 0, 14), BLUE, 4)
    s.dot(*at(0, 1000), BLUE)
    s.dot(*at(7, snow(7)), BLUE)
    s.dot(*at(14, snow(14)), BLUE, 7)
    s.dot(*at(14, 0), ORANGE, 7)
    s.text(at(4, 750)[0], at(4, 750)[1], t['plan'], ORANGE, at='start', bold=True)
    s.text(at(8.2, 480)[0], at(8.2, 480)[1], t['heap'], BLUE, at='start', bold=True)
    s.text(at(14, 0)[0], at(14, 390)[1], t['picnic'], at='end', size=15)
    return s


def first(t, num):
    s = Sheet(700, 400)
    at = frame(s, num, (80, 46, 360, 290), (12, 15, 18, 21, 24), (900, 910, 920, 930, 940, 950), t['hours'], t['y'], t['comma'])
    s.line(*at(12, 950), *at(24, 900), ORANGE, 2.5, '8 6')
    s.curve([at(12, 950), at(24, 902.5)], GREY, 2.5)
    s.curve(graph(at, lambda h: snow(h / 24), 12, 24), BLUE, 4)
    s.dot(*at(12, 950), GREY, 5)
    for value, name, colour, y in ((904.8, 'always', BLUE, 230), (902.5, 'two', GREY, 272), (900, 'one', ORANGE, 314)):
        s.dot(*at(24, value), colour, 5)
        s.line(at(24, value)[0] + 6, at(24, value)[1], 474, y - 5, colour, 1.3)
        s.text(480, y, t[name], INK, at='start', size=15, bold=name == 'always')
    return s


def product(t, num):
    s = Sheet(700, 300)
    for k, (name, f, ys, yname) in enumerate((('left', snow, (0, 500, 1000), 'y'), ('mid', glass, (0, 4, 8), 'glass'), ('right', lambda d: snow(d) * glass(d), (0, 500, 1000), 'prod'))):
        at = frame(s, num, (52 + 232 * k, 80, 160, 150), (0, 7, 14, 21), ys, t['day'], t[yname], t['comma'])
        s.text(132 + 232 * k, 26, t[name], bold=True)
        s.curve(graph(at, f, 0, 21), (BLUE, ORANGE, INK)[k], 4)
        for d in (0, 7, 14, 21):
            s.dot(*at(d, f(d)), (BLUE, ORANGE, INK)[k], 4.5)
    return s


def halves(t, num):
    s = Sheet(700, 390)
    at = frame(s, num, (80, 46, 580, 270), [round(k * HALF, 2) for k in range(5)], (0, 250, 500, 750, 1000), t['day'], t['y'], t['comma'], 1.5)
    for k in range(5):
        x, y = at(k * HALF, HEAP / 2**k)
        s.rect(x - 24, y, 48, at(0, 0)[1] - y, SAND, INK, 1.2)
        if k:
            top = at(0, HEAP / 2**(k - 1))[1]
            s.line(x, top, x, y, GREY, 1.3, '4 4')
            s.line(at((k - 1) * HALF, 0)[0] + 24, top, x, top, GREY, 1.3, '4 4')
            s.text(x - at(HALF / 2, 0)[0] + at(0, 0)[0] + 14, top + (-8 if k > 1 else 20), t['week'], size=14)
        s.text(x, at(0, 0)[1] - 3, num(HEAP / 2**k) if k else '1' + t['comma'] + '000', bold=True, size=14)
    s.curve(graph(at, snow, 0, 4 * HALF), BLUE, 3.5)
    return s


def cup(t, num):
    s = Sheet(700, 390)
    at = frame(s, num, (70, 46, 560, 280), (0, 5, 10, 15, 20, 25, 30, 35, 40), (0, 20, 40, 60, 80, 100), t['minutes'], t['deg'])
    s.line(*at(0, ROOM), *at(40, ROOM), INK, 2, '4 5')
    s.text(at(1, 0)[0], at(0, 9)[1], t['room'], at='start', size=15)
    s.line(*at(0, HOT), *at(20, 50), ORANGE, 2.5, '8 6')
    s.curve(graph(at, tea, 0, 40), BLUE, 4)
    s.dot(*at(20, 50), ORANGE, 6)
    s.dot(*at(27.5, 50), BLUE, 7)
    s.dot(*at(40, tea(40)), BLUE, 7)
    s.text(at(8, 0)[0], at(0, 56)[1], t['oliver'], ORANGE, bold=True)
    s.text(at(11, 0)[0], at(0, 77)[1], t['tea'], BLUE, at='start', bold=True)
    s.text(at(28, 0)[0], at(0, 54)[1], t['cup'], at='start', size=15)
    s.text(at(40, 0)[0], at(0, 29)[1], t['late'], at='end', size=15)
    return s


def box(s, x, y, w, words, fill=SAND, stroke=INK):
    s.rect(x, y, w, 64, fill, stroke, r=9)
    s.text(x + w / 2, y + 27, words[0], bold=True)
    s.text(x + w / 2, y + 49, words[1], size=14)


def road(t, num):
    s = Sheet(700, 290)
    box(s, 12, 112, 140, t['rule'])
    box(s, 198, 112, 206, t['curve'])
    box(s, 198, 218, 206, t['glassb'], '#fbeee2', ORANGE)
    s.arrow(156, 144, 194, 144, INK, 2)
    s.arrow(301, 214, 301, 180, ORANGE, 2)
    for k, words in enumerate(t['outs']):
        y = 8 + 105 * k
        box(s, 474, y, 214, words)
        s.arrow(408, 144, 470, y + 32, INK, 2)
    return s


def draw(lang, t, num):
    for n, picture in enumerate((plan, first, product, halves, cup, road)):
        picture(t, num).save(f'{n + 1:02d}', lang, t['titles'][n])


assert K == .1 and COOL > 0
both(draw, TEXT)
