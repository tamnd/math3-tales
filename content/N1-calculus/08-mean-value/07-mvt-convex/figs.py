import os
import sys
from math import sqrt

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 4, 'figs'))
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Plane, Sheet, both
from sums import TROUSERS, rope, rope_slope, stick

MUD, WOOD, SKY = '#8a6b4a', '#7a5a3a', '#eef3f5'

TEXT = {
    'en': dict(
        plan="Oliver's line", real='the real line', gap='0.5 m', hook='metres from the left hook', height='height (m)', chord='chord', line='line', mixed='mixed height 1.5', there='height 1',
        convex='convex: x²', concave='concave: √x', turn='x³: concave, then convex', broom='tangent at', square='side (cm)', area='area (cm²)', mean1='mean of the squares: 1000', of1='square of the mean: 900',
        speed='km an hour', hours='hours for 1 km', mean2='mean of the hours: ⅓', of2='at the mean speed: ¼',
        steps=[('Below the chord', 'between any two pegs'), ('Slopes', 'never fall'), ("f'' ≥ 0", 'one line of calculation'), ('Above tangents', 'level means lowest'),
               ('Two cakes', 'square of the mean is less'), ('Jensen', 'any number, any shares')],
        titles=['A yard with two hooks. The dashed straight line would hold the trousers above the ground, the sagging line lets the legs lie in the mud',
                'The curve of the line and the chord between its ends; at two metres the chord is at 1.5 and the curve at 1',
                'The curve of x squared below its chord, the curve of the root above its chord, the curve of x cubed that crosses its chord',
                'The sagging curve with its tangents at 0.4, 1 and 2 metres, all of them below it',
                'Left the curve of x squared with the chord from 20 to 40, right the curve of 1 over x with the chord from 2 to 6',
                'The steps of the tale in six boxes']),
    'vi': dict(
        plan='dây theo Oliver tính', real='dây thật', gap='0,5 m', hook='cách móc trái (m)', height='độ cao (m)', chord='dây cung', line='sợi dây', mixed='độ cao đem pha: 1,5', there='độ cao 1',
        convex='lồi: x²', concave='lõm: √x', turn='x³: lõm rồi lồi', broom='tiếp tuyến tại', square='cạnh (cm)', area='diện tích (cm²)', mean1='trung bình các bình phương: 1000', of1='bình phương của trung bình: 900',
        speed='km một giờ', hours='số giờ cho 1 km', mean2='trung bình số giờ: ⅓', of2='ở vận tốc trung bình: ¼',
        steps=[('Dưới dây cung', 'giữa hai cái kẹp bất kỳ'), ('Độ dốc', 'không bao giờ giảm'), ("f'' ≥ 0", 'chỉ một dòng tính'), ('Trên tiếp tuyến', 'nằm ngang là thấp nhất'),
               ('Hai cái bánh', 'trung bình trước thì nhỏ hơn'), ('Jensen', 'bao nhiêu số cũng được')],
        titles=['Sân có hai cái móc. Đường thẳng đứt nét sẽ giữ cái quần cao hơn mặt đất, sợi dây võng để hai ống quần nằm trong bùn',
                'Đường cong của sợi dây và dây cung nối hai đầu; ở mét thứ hai dây cung cao 1,5 còn đường cong cao 1',
                'Đường cong x bình phương nằm dưới dây cung, đường cong căn bậc hai nằm trên dây cung, đường cong x lập phương cắt dây cung',
                'Đường cong võng cùng các tiếp tuyến tại 0,4, 1 và 2 mét, tất cả nằm bên dưới',
                'Bên trái là đường cong x bình phương với dây cung từ 20 đến 40, bên phải là đường cong 1 chia x với dây cung từ 2 đến 6',
                'Sáu ô ghi lại các bước của câu chuyện']),
}


def trousers(s, x, y, k, low):
    """Trousers over a line at (x, y); k pixels for one metre; what is lower than `low` lies on the ground."""
    end = min(y + float(TROUSERS) * k, low)
    s.poly([(x - 24, y), (x + 24, y), (x + 27, end), (x + 5, end), (x, y + 42), (x - 5, end), (x - 27, end)], '#6d86a5', INK, 1.5)
    s.rect(x - 24, y, 48, 8, '#4c6482', INK, 1.2)
    return end


def yard(t, num):
    s = Sheet(700, 370)
    p = Plane(110, 300, 160, 130)
    s.rect(0, 0, 700, 300, SKY)
    s.rect(0, 300, 700, 70, SAND)
    s.rect(80, p(0, 1)[1] - 24, 18, 124 + 30, WOOD)
    s.rect(602, p(3, 1.75)[1] - 24, 18, 300 - p(3, 1.75)[1] + 24, WOOD)
    s.line(98, p(0, 1)[1], 112, p(0, 1)[1], INK, 5)
    s.line(588, p(3, 1.75)[1], 602, p(3, 1.75)[1], INK, 5)
    s.add(f'<ellipse cx="{p(2, 0)[0]}" cy="306" rx="72" ry="13" fill="{MUD}"/>')
    x, y = p(2, rope(2))
    end = trousers(s, x, y, 130, 303)
    for side in (-1, 1):
        s.poly([(x + side * 5, end - 4), (x + side * 27, end - 4), (x + side * 44, end + 6), (x + side * 10, end + 6)], '#6d86a5', INK, 1.2)
    s.line(*p(0, stick(0)), *p(3, stick(3)), ORANGE, 3, '9 7')
    s.curve([p(k / 30, rope(k / 30)) for k in range(91)], BLUE, 4)
    s.size(x, p(2, 1.5)[1] + 4, x, y - 5, t['gap'], at='start')
    s.text(p(1.25, 0)[0], p(0, 1.5)[1], t['plan'], ORANGE, at='end', bold=True)
    s.text(p(.95, 0)[0], p(0, .52)[1], t['real'], BLUE, bold=True)
    s.add(kit.person('oliver', 560, 350, .82, look=-1, arm=40))
    s.add(kit.cat(205, 350, .8))
    for m in range(4):
        s.text(p(m, 0)[0], 362, num(m), size=15)
    return s


def axes(s, p, xs, ys, x_end, y_end, num):
    x0, y0 = p(0, 0)
    s.arrow(x0, y0, p(x_end, 0)[0], y0, GREY, 1.5, head=8)
    s.arrow(x0, y0, x0, p(0, y_end)[1], GREY, 1.5, head=8)
    for x in xs:
        s.line(p(x, 0)[0], y0, p(x, 0)[0], y0 + 5, GREY, 1.5)
        s.text(p(x, 0)[0], y0 + 21, num(x), GREY, size=14)
    for y in ys:
        s.line(x0 - 5, p(0, y)[1], x0, p(0, y)[1], GREY, 1.5)
        s.text(x0 - 10, p(0, y)[1] + 5, num(y), GREY, at='end', size=14)


def share(t, num):
    s = Sheet(700, 370)
    p = Plane(110, 310, 165, 145)
    axes(s, p, (0, 1, 2, 3), (.5, 1, 1.5), 3.3, 1.95, num)
    s.text(118, 30, t['height'], at='start', size=15)
    s.text(p(3.3, 0)[0], 354, t['hook'], at='end', size=15)
    s.line(*p(2, 0), *p(2, 1.5), GREY, 1.5, '4 5')
    s.line(*p(0, 1), *p(3, 1.75), ORANGE, 3.2)
    s.curve([p(k / 30, rope(k / 30)) for k in range(91)], BLUE, 4)
    for x, y, c in ((0, 1, INK), (3, 1.75, INK), (2, 1.5, ORANGE), (2, 1, BLUE)):
        s.dot(*p(x, y), c, 7)
    s.text(p(1.95, 0)[0], p(0, 1.64)[1], t['mixed'], ORANGE, at='end', bold=True)
    s.text(p(2.12, 0)[0], p(0, .92)[1], t['there'], BLUE, at='start', bold=True)
    s.text(p(.55, 0)[0], p(0, 1.24)[1], t['chord'], ORANGE)
    s.text(p(.8, 0)[0], p(0, .62)[1], t['line'], BLUE)
    s.size(p(0, 0)[0] + 3, p(0, .2)[1], p(2, 0)[0] - 3, p(0, .2)[1], '⅔')
    s.size(p(2, 0)[0] + 3, p(0, .2)[1], p(3, 0)[0], p(0, .2)[1], '⅓')
    return s


def three(t, num):
    s = Sheet(700, 270)
    root = [(k / 20) ** 2 for k in range(1, 41)]
    for x0, y0, u, v, a, b, xs, f, c in (
            (110, 210, 48, 38, -1.5, 2, [k / 20 for k in range(-38, 43)], lambda x: x * x, BLUE),
            (272, 210, 40, 74, .1, 3.6, root, sqrt, ORANGE),
            (575, 125, 56, 23, -1.3, 1.4, [k / 20 for k in range(-31, 32)], lambda x: x ** 3, INK)):
        p = Plane(x0, y0, u, v)
        s.line(p(min(xs[0], 0), 0)[0] - 8, y0, p(xs[-1], 0)[0] + 12, y0, GREY, 1.3)
        s.line(x0, 224 if y0 == 210 else 222, x0, 30, GREY, 1.3)
        s.line(*p(a, f(a)), *p(b, f(b)), GREY, 2.4, '7 5')
        s.curve([p(x, f(x)) for x in xs], c, 3.6)
        s.dot(*p(a, f(a)), INK, 5)
        s.dot(*p(b, f(b)), INK, 5)
    s.text(112, 256, t['convex'], BLUE, bold=True)
    s.text(350, 256, t['concave'], ORANGE, bold=True)
    s.text(575, 256, t['turn'], INK, bold=True)
    return s


def broom(t, num):
    s = Sheet(700, 370)
    p = Plane(100, 310, 168, 145)
    axes(s, p, (0, 1, 2, 3), (.5, 1, 1.5), 3.3, 1.95, num)
    s.text(108, 30, t['height'], at='start', size=15)
    s.text(p(3.3, 0)[0], 354, t['hook'], at='end', size=15)
    for c, a, b, dash, at, dx, dy in ((.4, 0, 1.75, '9 6', 1.75, 10, 14), (1, 0, 2.6, '', 2.6, 10, 5), (2, .55, 3.05, '3 5', 3.05, -4, 46)):
        f = [float(rope(c)) + float(rope_slope(c)) * (x - c) for x in (a, b)]
        s.line(*p(a, f[0]), *p(b, f[1]), ORANGE, 2.8, dash)
        s.text(p(at, 0)[0] + dx, p(0, f[1])[1] + dy, f'{t["broom"]} {num(c)}', at='start' if dx > 0 else 'middle', size=15)
    s.curve([p(k / 30, rope(k / 30)) for k in range(91)], BLUE, 4)
    for c in (.4, 1, 2):
        s.dot(*p(c, float(rope(c))), INK, 6)
    s.text(p(2.45, 0)[0], p(0, 1.48)[1], t['line'], BLUE, at='end', bold=True)
    return s


def means(t, num):
    s = Sheet(700, 380)
    p = Plane(66, 280, 5.9, .13)
    axes(s, p, (0, 20, 30, 40), (400, 900, 1600), 47, 1900, num)
    s.text(74, 26, t['area'], at='start', size=15)
    s.text(p(47, 0)[0], 322, t['square'], at='end', size=15)
    s.line(*p(30, 0), *p(30, 1000), GREY, 1.4, '4 5')
    s.line(*p(20, 400), *p(40, 1600), ORANGE, 3)
    s.curve([p(k, k * k) for k in range(0, 43)], BLUE, 3.6)
    for x, y, c in ((20, 400, INK), (40, 1600, INK), (30, 1000, ORANGE), (30, 900, BLUE)):
        s.dot(*p(x, y), c, 5.5)
    s.text(182, 350, t['mean1'], ORANGE, size=15, bold=True)
    s.text(182, 370, t['of1'], BLUE, size=15, bold=True)
    q = Plane(424, 280, 35, 400)
    axes(s, q, (0, 2, 4, 6), (), 7.4, .62, num)
    for y, w in ((.5, '½'), (1 / 3, '⅓'), (.25, '¼'), (1 / 6, '⅙')):
        s.line(419, q(0, y)[1], 424, q(0, y)[1], GREY, 1.5)
        s.text(414, q(0, y)[1] + 5, w, GREY, at='end', size=15)
    s.text(432, 26, t['hours'], at='start', size=15)
    s.text(q(7.4, 0)[0], 322, t['speed'], at='end', size=15)
    s.line(*q(4, 0), *q(4, 1 / 3), GREY, 1.4, '4 5')
    s.line(*q(2, .5), *q(6, 1 / 6), ORANGE, 3)
    s.curve([q(k / 20, 20 / k) for k in range(35, 143)], BLUE, 3.6)
    for x, y, c in ((2, .5, INK), (6, 1 / 6, INK), (4, 1 / 3, ORANGE), (4, .25, BLUE)):
        s.dot(*q(x, y), c, 5.5)
    s.text(550, 350, t['mean2'], ORANGE, size=15, bold=True)
    s.text(550, 370, t['of2'], BLUE, size=15, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['steps'], w=214)
    return s


PICTURES = [yard, share, three, broom, means, road]


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
