"""The six pictures of N1 17.7: the broken line, halving, two looks, the rule y' = y, the drop of tea, and the road."""
from math import exp

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import crossing, euler, heun, lake, same

TEXT = {
    'en': dict(
        hour='hours after midnight', y='height of the lake (m)', door='doorstep: 1.5 m', lake='the lake', line="Alice's line", late='46 minutes late',
        steps=('2 h', '1 h', '30 min'), trial='trial step', real='real step', first='first look: slope 0', second=('second look:', 'slope 0.1'), mean='mean: slope 0.05',
        t='time t', value='y', true='solution', step='step ', tea='degrees above the room', minute='time (minutes)', drop='steps of 7.5 minutes', cool='the drop',
        one=('One step', 'step times slope'), short=('Shorter steps', 'half the step: half the error'), good=('A better slope', 'the mean of both ends'),
        euler=('Many rows', '32 rows: 2.7 cm wrong'), heun=('Few rows', '4 rows, two looks: 1 mm'), stiff=('Strong pull', 'on both ways: too long a step goes wild'),
        titles=['A broken line with steps of two hours that lies flat at first and stays below the curve of the lake. A level line shows the doorstep at 1.5 metres',
                'The curve of the lake from hour 4 to hour 9 and three broken lines below it. The shorter the steps, the nearer they are',
                'From midnight to two o’clock: a flat trial step, a slanting arrow at its end, and the real step between the two, which meets the lake',
                'Three broken lines for the rule y prime equals y that start at 1 and end at 5.06, 5.96 and 6.73, below the curve that ends at 7.39',
                'A zigzag that jumps between plus and minus and grows from 10 to 50 degrees, and a curve that falls quickly to 0',
                'Boxes: from one step one way leads to shorter steps and many rows, another to a better slope and few rows. A warning about a strong pull stands below']),
    'vi': dict(
        hour='số giờ sau nửa đêm', y='độ cao mặt hồ (m)', door='bậc cửa: 1,5 m', lake='cái hồ', line='đường của Alice', late='muộn 46 phút',
        steps=('2 giờ', '1 giờ', '30 phút'), trial='bước thử', real='bước thật', first='nhìn lần đầu: độ dốc 0', second=('nhìn lần hai:', 'độ dốc 0,1'), mean='trung bình: độ dốc 0,05',
        t='thời gian t', value='y', true='nghiệm', step='bước ', tea='độ chênh so với căn phòng (độ)', minute='thời gian (phút)', drop='bước 7,5 phút', cool='giọt trà',
        one=('Một bước', 'bước nhân độ dốc'), short=('Bước ngắn hơn', 'bước còn nửa, sai số còn nửa'), good=('Độ dốc tốt hơn', 'trung bình của hai đầu'),
        euler=('Nhiều dòng', '32 dòng: sai 2,7 cm'), heun=('Ít dòng', '4 dòng, tính hai lần: 1 mm'), stiff=('Sức kéo mạnh', 'trên cả hai đường: bước quá dài thì số nhảy loạn'),
        titles=['Đường gấp khúc với bước hai giờ, lúc đầu nằm ngang rồi luôn ở dưới đường cong của hồ. Một đường ngang chỉ bậc cửa ở mức 1,5 mét',
                'Đường cong của hồ từ giờ thứ 4 đến giờ thứ 9 và ba đường gấp khúc ở phía dưới. Bước càng ngắn thì đường càng gần',
                'Từ nửa đêm đến hai giờ: bước thử nằm ngang, một mũi tên dốc ở cuối bước, và bước thật nằm giữa, gặp đúng mặt hồ',
                'Ba đường gấp khúc cho chỉ dẫn y phẩy bằng y, xuất phát từ 1, kết thúc ở 5,06, 5,96 và 6,73, dưới đường cong kết thúc ở 7,39',
                'Đường dích dắc nhảy giữa dương và âm, lớn dần từ 10 đến 50 độ, và một đường cong giảm nhanh về 0',
                'Các ô: từ một bước, một con đường dẫn đến bước ngắn hơn và nhiều dòng, con đường kia đến độ dốc tốt hơn và ít dòng. Phía dưới là lời nhắc về sức kéo mạnh']),
}
TRUE = heun(lake, 1 / 32, 10)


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


def broken(s, at, points, colour, width=3, dots=True):
    s.curve([at(*p) for p in points], colour, width)
    if dots:
        for p in points:
            s.dot(*at(*p), colour, 5)


def late(t, num):
    s = Sheet(700, 390)
    at = frame(s, num, (80, 46, 560, 280), (0, 2, 4, 6, 8, 10), (0, .5, 1, 1.5, 2), t['hour'], t['y'])
    s.line(*at(0, 1.5), *at(10, 1.5), INK, 2, '7 5')
    s.text(at(.15, 0)[0], at(0, 1.56)[1], t['door'], at='start', size=15)
    line = euler(lake, 2, 10)
    s.curve([at(*p) for p in TRUE if p[1] <= 2.02], BLUE, 4)
    broken(s, at, line, ORANGE)
    a, b = crossing(TRUE), crossing(line)
    s.line(at(a, 0)[0], at(0, 1.5)[1] - 3, at(b, 0)[0], at(0, 1.5)[1] - 3, INK, 6)
    s.text(at(8.95, 0)[0], at(0, 1.33)[1], t['late'], at='start', bold=True, size=15)
    s.text(at(6.2, 0)[0], at(0, 1.05)[1], t['lake'], BLUE, at='end', bold=True)
    s.text(at(7, 0)[0], at(0, .72)[1], t['line'], ORANGE, at='start', bold=True)
    return s


def halves(t, num):
    s = Sheet(700, 400)
    at = frame(s, num, (80, 46, 500, 290), (4, 5, 6, 7, 8), (0, .25, .5, .75, 1, 1.25, 1.5), t['hour'], t['y'])
    s.curve([at(*p) for p in TRUE if 4 <= p[0] <= 8], BLUE, 4)
    for h, colour, name in zip((2, 1, .5), (ORANGE, GREY, INK), t['steps'], strict=True):
        points = [p for p in euler(lake, h, 8) if p[0] >= 4]
        broken(s, at, points, colour, 2.6)
        s.text(at(8, 0)[0] + 12, at(*points[-1])[1] + {2: 6, 1: 14, .5: 5}[h], name, colour, at='start', bold=True, size=15)
    s.text(at(8, 0)[0] + 12, at(0, 1.423)[1] - 8, t['lake'], BLUE, at='start', bold=True, size=15)
    return s


def looks(t, num):
    s = Sheet(700, 370)
    at = frame(s, num, (90, 46, 500, 260), (0, .5, 1, 1.5, 2, 2.5), (0, .05, .1, .15, .2), t['hour'], t['y'])
    s.curve([at(*p) for p in TRUE if p[0] <= 2.5], BLUE, 4)
    s.line(*at(0, 0), *at(2, 0), ORANGE, 5)
    s.arrow(*at(2, 0), *at(2.5, .05), ORANGE, 4)
    s.line(*at(0, 0), *at(2, .1), INK, 3.5, '9 5')
    s.dot(*at(0, 0), INK, 7)
    s.dot(*at(2, 0), ORANGE, 7)
    s.dot(*at(2, .1), INK, 7)
    s.text(at(1.95, 0)[0], at(0, .008)[1], t['first'], ORANGE, at='end', bold=True, size=15)
    for k, words in enumerate(t['second']):
        s.text(at(2.44, 0)[0], at(0, .028 - .016 * k)[1], words, ORANGE, at='start', bold=True, size=15)
    s.text(at(.95, 0)[0], at(0, .07)[1], t['mean'], at='end', bold=True, size=15)
    s.text(at(2.35, 0)[0], at(0, .152)[1], t['lake'], BLUE, at='end', bold=True, size=15)
    return s


def growth(t, num):
    s = Sheet(700, 390)
    at = frame(s, num, (70, 46, 520, 280), (0, .5, 1, 1.5, 2), (0, 2, 4, 6, 8), t['t'], t['value'])
    s.curve(graph(at, exp, 0, 2), BLUE, 4)
    for h, colour in ((.5, ORANGE), (.25, INK), (.1, GREY)):
        points = euler(same, h, 2, 1)
        broken(s, at, points, colour, 2.6, h > .2)
        s.text(at(2, 0)[0] + 12, at(*points[-1])[1] + 6, t['step'] + num(h), colour, at='start', bold=True, size=15)
    s.text(at(2, 0)[0] + 12, at(0, exp(2))[1] + 2, t['true'], BLUE, at='start', bold=True, size=15)
    return s


def tea(t, num):
    s = Sheet(700, 380)
    at = frame(s, num, (80, 46, 540, 270), (0, 7.5, 15, 22.5, 30), (-40, -20, 0, 20, 40, 60), t['minute'], t['tea'])
    s.line(*at(0, 0), *at(30, 0), GREY, 1.5)
    broken(s, at, [(60 * x, y) for x, y in euler(lambda x, y: -20 * y, .125, .5, 10)], ORANGE)
    s.curve(graph(at, lambda m: 10 * exp(-m / 3), 0, 30), BLUE, 4)
    s.text(at(15.4, 0)[0], at(0, 29)[1], t['drop'], ORANGE, bold=True, size=15)
    s.text(at(3.2, 0)[0], at(0, 9)[1], t['cool'], BLUE, at='start', bold=True, size=15)
    return s


def box(s, x, y, w, words, fill=SAND, stroke=INK):
    s.rect(x, y, w, 64, fill, stroke, r=9)
    s.text(x + w / 2, y + 27, words[0], bold=True, size=15)
    s.text(x + w / 2, y + 49, words[1], size=14)


def road(t, num):
    s = Sheet(700, 310)
    box(s, 6, 66, 170, t['one'])
    box(s, 222, 14, 226, t['short'])
    box(s, 222, 118, 226, t['good'])
    box(s, 492, 14, 200, t['euler'])
    box(s, 492, 118, 200, t['heun'])
    box(s, 222, 222, 470, t['stiff'], '#fbeee2', ORANGE)
    s.arrow(178, 86, 220, 58, INK, 2)
    s.arrow(178, 110, 220, 140, INK, 2)
    s.arrow(450, 46, 490, 46, INK, 2)
    s.arrow(450, 150, 490, 150, INK, 2)
    return s


def draw(lang, t, num):
    for n, picture in enumerate((late, halves, looks, growth, tea, road)):
        picture(t, num).save(f'{n + 1:02d}', lang, t['titles'][n])


both(draw, TEXT)
