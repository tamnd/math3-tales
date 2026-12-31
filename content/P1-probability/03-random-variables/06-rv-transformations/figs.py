"""The eight pictures of P1 3.6, drawn from the fees of the salt boat."""
from math import sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Plane, Sheet, both
from sums import BAGS, EDGES, NOON, f, moved

JAM, WOOD, GREEN, GOLD = '#b8324f', '#d9b98c', '#7f9a4a', '#f5cf5b'
FOUR = (ORANGE, GOLD, GREEN, BLUE)
FEES = ('0', '1/4', '1/2', '3/4', '1')
TEXT = {
    'en': dict(
        upto='up to', over='over', h='.', bags='bags', time='arrival', fee='fee in sacks', delay='delay in hours', early='early', late='late', quarter='fee at most 1/4', hour='one hour', thick='chance for each sack', area='area 1/2',
        true='the true delay in hours', watch='the delay on the wet watch', jam='jam', zero='delay 0', ten='steps of 6 minutes', people='passengers', square='square of the mistake', add='added',
        road=[('Fee at most y?', 'the first question'), ('Which delays?', 'on both sides'), ('Their chance', 'gives F'), ('Slope', 'gives the density'), ('Short way', 'factor and all pieces'), ('Test', 'is the area 1?')],
        titles=['Four boxes for 50 bags with 100, 41, 32 and 27 bags. The first one is buried under a heap', 'Above, a strip of time from 3.10 to 5.10. Below, the fees twice, to the left for early boats and to the right for late ones. Bands join each piece of fee to its piece of time. The fees up to 1/4 come from the middle hour, the others from narrow pieces',
                'The curve of the square from -1 to 1 with a line at the height 1/4 that meets it at -1/2 and 1/2', 'A curve that falls from a great height near 0 to 1/2 at 1. The area from 0 to 1/4 is darker',
                'A loaf from -1 to 1 with jam of the thickness 1/2 and a loaf from -1 to 3 with jam of the thickness 1/4', 'Eleven equal steps of delay from 0 to 1, and below their squares, which crowd together near 0',
                'Four bars at 0, 1, 2, 3 passengers above, three bars at 0, 1, 4 below. The bar at 1 is built from two', 'Six steps: question, delays, chance, slope, short way, test']),
    'vi': dict(
        upto='không quá', over='hơn', h='h', bags='túi', time='giờ vào bến', fee='phí tính bằng bao', delay='độ trễ tính bằng giờ', early='sớm', late='muộn', quarter='phí không quá 1/4', hour='một giờ', thick='xác suất trên mỗi bao', area='diện tích 1/2',
        true='độ trễ thật, tính bằng giờ', watch='độ trễ trên đồng hồ ngấm nước', jam='mứt', zero='độ trễ 0', ten='mỗi bước 6 phút', people='số khách', square='bình phương số đệm lệch', add='cộng lại',
        road=[('Phí không quá y?', 'câu hỏi đầu tiên'), ('Độ trễ nào?', 'ở cả hai phía'), ('Xác suất', 'cho ta F'), ('Độ dốc', 'cho hàm mật độ'), ('Cách ngắn', 'nhân hệ số, cộng mọi mảnh'), ('Phép thử', 'diện tích có bằng 1?')],
        titles=['Bốn thùng, mỗi thùng chứa 50 túi, nhận 100, 41, 32 và 27 túi. Thùng đầu bị vùi dưới một đống', 'Phía trên là dải thời gian từ 3h10 đến 5h10. Phía dưới là phí, vẽ hai lần: bên trái cho tàu sớm, bên phải cho tàu muộn. Mỗi mảnh phí có dải màu nối với mảnh thời gian của nó. Phí không quá 1/4 đến từ một giờ ở giữa, các mức khác đến từ những mảnh hẹp',
                'Đường cong của phép bình phương từ -1 đến 1, và đường ngang ở độ cao 1/4 cắt nó tại -1/2 và 1/2', 'Đường cong đi xuống từ rất cao gần số 0 đến 1/2 tại 1. Diện tích từ 0 đến 1/4 được tô đậm',
                'Ổ bánh từ -1 đến 1 với mứt dày 1/2, và ổ bánh từ -1 đến 3 với mứt dày 1/4', 'Mười một độ trễ cách đều nhau từ 0 đến 1, và phía dưới là bình phương của chúng, chen chúc gần số 0',
                'Phía trên là bốn cột ở 0, 1, 2, 3 khách, phía dưới là ba cột ở 0, 1, 4. Cột ở 1 được ghép từ hai cột', 'Sáu bước: câu hỏi, độ trễ, xác suất, độ dốc, cách ngắn, phép thử']),
}


def bag(s, x, y):
    s.path(f'M{x - 5} {y}Q{x - 7} {y - 8} {x - 2} {y - 9}L{x - 3} {y - 12}H{x + 3}L{x + 2} {y - 9}Q{x + 7} {y - 8} {x + 5} {y}Z', '#fbf7ea', INK, 1.1)


def boxes(t, num):
    s = Sheet(700, 338)
    for i, n in enumerate(BAGS):
        x, y = 36 + i * 168, 236
        s.rect(x, y - 78, 124, 78, WOOD, opacity=.55)
        for j in range(min(n, 50)):
            bag(s, x + 8 + (j % 10) * 12, y - 4 - (j // 10) * 14)
        if n > 50:
            up = y - 74
            for row, many in enumerate((14, 12, 10, 8, 6)):
                for j in range(many):
                    bag(s, x + 62 - (many - 1) * 6 + j * 12, up - row * 13)
        s.path(f'M{x} {y - 78}V{y}H{x + 124}V{y - 78}', stroke=INK, width=2.6)
        if i:
            s.text(x + 62, y + 28, f"{t['over']} {FEES[i]},", size=17)
        s.text(x + 62, y + (50 if i else 28), f"{t['upto']} {FEES[i + 1]}", size=17)
        s.text(x + 62, y + 80, f"{n} {t['bags']}", size=17, bold=True)
    s.add(kit.person('oliver', 420, 146, .82, -1))
    return s


def strips(t, num):
    s, c, u = Sheet(700, 326), 350, 300
    for k in range(4):
        a, b = EDGES[k] / 60 * u, EDGES[k + 1] / 60 * u
        for side in (-1, 1):
            s.poly([(c + side * a, 106), (c + side * b, 106), (c + side * (k + 1) * 75, 200), (c + side * k * 75, 200)], FOUR[k], opacity=.25)
            s.rect(c + k * 75 if side > 0 else c - (k + 1) * 75, 200, 75, 44, FOUR[k], INK, 1.3, opacity=.85)
            if k:
                s.rect(c + a if side > 0 else c - b, 62, b - a, 44, FOUR[k], INK, 1.3, opacity=.85)
    s.rect(c - u / 2, 62, u, 44, FOUR[0], INK, 1.3, opacity=.85)
    s.text(c, 90, t['hour'], bold=True)
    s.line(c, 106, c, 200, INK, 1.2, '4 4')
    for x, w in ((-1, '3.10'), (-.5, '3.40'), (0, '4.10'), (.5, '4.40'), (1, '5.10')):
        s.line(c + x * u, 52, c + x * u, 62, INK, 1.3)
        s.text(c + x * u, 44, w.replace('.', t['h']), size=16)
    for k in range(-4, 5):
        s.text(c + k * 75, 268, FEES[abs(k)], size=16)
    s.text(24, 20, t['time'], at='start', size=15)
    s.text(c - 150, 294, t['early'], size=16, bold=True)
    s.text(c + 150, 294, t['late'], size=16, bold=True)
    s.text(c, 316, t['fee'], size=15)
    return s


def rule(t, num):
    s = Sheet(700, 380)
    p = Plane(350, 320, 250, 250)
    s.rect(*p(-.5, .25), 250, 62.5, ORANGE, opacity=.3)
    s.arrow(60, 320, 650, 320, GREY, 1.5, head=8)
    s.arrow(350, 326, 350, 30, GREY, 1.5, head=8)
    s.line(*p(-1.05, .25), *p(1.1, .25), ORANGE, 2.5)
    s.line(*p(-.5, .25), *p(-.5, 0), ORANGE, 2, '4 4')
    s.line(*p(.5, .25), *p(.5, 0), ORANGE, 2, '4 4')
    s.curve([p(i / 40, (i / 40) ** 2) for i in range(-40, 41)], BLUE, 3.5)
    s.line(*p(-.5, 0), *p(.5, 0), ORANGE, 6)
    for x, w in ((-1, '-1'), (-.5, '-1/2'), (0, '0'), (.5, '1/2'), (1, '1')):
        s.text(p(x, 0)[0], 346, w, size=16)
    for x in (-.5, .5):
        s.dot(*p(x, .25), ORANGE, 6)
    s.text(p(0, 1)[0] - 10, p(0, 1)[1] + 5, '1', at='end', size=16)
    s.line(345, 70, 355, 70, GREY, 1.5)
    s.text(p(0, 0)[0] - 10, p(0, .25)[1] - 8, '1/4', at='end', size=16)
    s.text(364, 40, t['fee'], at='start', size=15)
    s.text(676, 372, t['delay'], at='end', size=15)
    s.text(642, p(0, .25)[1] - 12, t['quarter'], at='end', size=16, bold=True)
    return s


def density(t, num):
    s = Sheet(700, 390)
    p = Plane(100, 330, 520, 72)
    xs = [1 / 64 + (1 - 1 / 64) * (i / 90) ** 2 for i in range(91)]
    dark = [x for x in xs if x < .25] + [.25]
    s.poly([p(0, 0), p(0, 4)] + [p(x, f(x)) for x in dark] + [p(.25, 0)], ORANGE, opacity=.5)
    s.poly([p(.25, 0), p(.25, 1)] + [p(x, f(x)) for x in xs if x > .25] + [p(1, 0)], ORANGE, opacity=.14)
    for h in (1, 2, 3, 4):
        s.line(96, p(0, h)[1], 104, p(0, h)[1], GREY, 1.5)
        s.text(88, p(0, h)[1] + 5, h, at='end', size=16)
    s.arrow(100, 330, 660, 330, GREY, 1.5, head=8)
    s.arrow(100, 330, 100, 22, GREY, 1.5, head=8)
    s.curve([p(x, f(x)) for x in xs], JAM, 3.5)
    s.line(*p(.25, 0), *p(.25, 1), INK, 1.5)
    for x, w in ((0, '0'), (.25, '1/4'), (.5, '1/2'), (1, '1')):
        s.text(p(x, 0)[0], 356, w, size=16)
    s.line(p(1, 0)[0], 330, p(1, .5)[0], p(1, .5)[1], INK, 1.2, '4 4')
    s.dot(*p(1, .5), JAM, 5)
    s.text(p(1, 0)[0] + 10, p(1, .5)[1] + 5, '1/2', at='start', size=16)
    s.text(118, 32, t['thick'], at='start', size=15)
    s.text(676, 382, t['fee'], at='end', size=15)
    for (x, y) in ((.625, .25),):
        s.text(p(x, y)[0], p(x, y)[1] + 5, t['area'], size=16)
    s.text(300, 190, t['area'], at='start', size=16, bold=True)
    s.arrow(294, 190, 196, 262, INK, 1.6, head=8)
    return s


def watch(t, num):
    s = Sheet(700, 330)
    for y, a, b, h, w in ((120, -1, 1, .5, t['true']), (270, -1, 3, .25, t['watch'])):
        p = Plane(210, y, 118, 130)
        s.rect(p(a, 0)[0], p(0, h)[1], 118 * (b - a), 130 * h, JAM, opacity=.6)
        s.rect(p(a, 0)[0] - 4, y, 118 * (b - a) + 8, 18, SAND, INK, 1.4, 7)
        for x in range(-1, 4):
            s.text(p(x, 0)[0], y + 38, x, size=16)
        s.text(24, y - 86 if h > .3 else y - 52, w, at='start', size=16, bold=True)
        s.text(p(a, 0)[0] - 12, p(0, h / 2)[1] + 5, '1/2' if h > .3 else '1/4', at='end', size=16, bold=True)
    return s


def crowd(t, num):
    s, x0, u = Sheet(700, 250), 50, 600
    s.line(x0, 70, x0 + u, 70, GREY, 2)
    s.line(x0, 190, x0 + u, 190, GREY, 2)
    for i in range(11):
        x = i / 10
        s.line(x0 + u * x, 70, x0 + u * x * x, 190, BLUE, 1.3)
        s.dot(x0 + u * x, 70, BLUE, 5)
        s.dot(x0 + u * x * x, 190, ORANGE, 5)
    for x, w in ((0, '0'), (.5, num(.5, 1)), (1, '1')):
        s.text(x0 + u * x, 54, w, size=16)
    for x, w in ((0, '0'), (.25, num(.25, 2)), (1, '1')):
        s.text(x0 + u * x, 216, w, size=16)
    s.text(x0, 28, f"{t['delay']}, {t['ten']}", at='start', size=15)
    s.text(x0, 240, t['fee'], at='start', size=15)
    return s


def bars(t, num):
    s, u, x0, step = Sheet(700, 410), 200, 170, 105
    top, low, colours = 150, 350, (GOLD, BLUE, ORANGE, GREEN)
    s.line(110, top, 640, top, GREY, 1.5)
    s.line(110, low, 640, low, GREY, 1.5)
    seen = {}
    for k, q in enumerate(NOON):
        h, x, to = u * float(q), x0 + k * step, (k - 1) ** 2
        s.rect(x - 24, top - h, 48, h, colours[k], INK, 1.3, opacity=.8)
        s.text(x, top - h - 8, str(q), size=15, bold=True)
        s.text(x, top + 24, k, size=16)
        base = seen.get(to, 0)
        s.rect(x0 + to * step - 24, low - base - h, 48, h, colours[k], INK, 1.3, opacity=.8)
        seen[to] = base + h
        s.arrow(x, top + 32, x0 + to * step + (0 if k != 2 else 14) - (14 if k == 0 else 0), low - (75 if to == 0 else 104 if to == 1 else 30) - 28, GREY, 1.6, '4 4', 8)
    for y in range(5):
        s.text(x0 + y * step, low + 24, y, size=16)
    for y, q in moved(NOON, lambda x: (x - 1) ** 2).items():
        s.text(x0 + y * step + 32, low - 14, {1: '4/8'}.get(y, str(q)), at='start', size=15, bold=True)
    s.text(24, 30, t['people'], at='start', size=16, bold=True)
    s.text(676, 402, t['square'], at='end', size=16, bold=True)
    return s


def draw(lang, t, num):
    for i, picture in enumerate((boxes, strips, rule, density, watch, crowd, bars)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])
    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('08', lang, t['titles'][-1])


assert sqrt(.25) == .5
both(draw, TEXT)
