"""The eight pictures of P1 3.5, drawn from the density of the mail boat, the lamp ship and Cantor's curve."""
from sheet import BLUE, GREY, INK, PALE, SAND, Plane, Sheet, both
from sums import BOOK, F, cantor, f, middle

JAM, TICKS = '#b8324f', ((-.5, '3.40'), (-.25, '3.55'), (0, '4.10'), (.25, '4.25'), (.5, '4.40'))
TEXT = {
    'en': dict(
        hour='chance for each hour', minute='for each minute', day='for each day', book='the harbour book', model="Alice's model", area='area = chance', line='a line: area 0', chance='chance of the piece', per='for each hour', whole='area 1',
        thick='thickness f', jam='jam so far, F', lump='weight 1/4, no width', layer='area 3/4', high='height 1/4 for each hour', level='level', h='.',
        road=[('Heaps', 'finer and finer'), ('Loaf and jam', 'one jar is 1'), ('Density f', 'chance for each hour'), ('Area', 'chance of an interval'), ('F', 'its slope is f'), ('Lumps', 'no density')],
        titles=['A hill over the hour from 3.40 to 4.40 with the height 1.5 at 4.10, and four boxes with the heights 0.625, 1.375, 1.375 and 0.625',
                'The hill with a dark area from 4.10 to 4.25, and a thin upright line at 3.55', 'Three pieces around 4.10 of 30, 12 and 6 minutes, with their chances and their heights',
                'The same hill three times. The top is 1.5 for each hour, 0.025 for each minute, 36 for each day', 'Above the hill, below the distribution function from 0 to 1. It is steepest at 4.10',
                'An upright arrow at 4.10 with the weight 1/4, and a low even layer from 4.10 to 7.10 with the height 1/4 and the area 3/4', "Cantor's curve from 0 to 1 with level pieces at 1/2, 1/4, 3/4 and smaller ones", 'Six steps: heaps, loaf and jam, density, area, F, lumps']),
    'vi': dict(
        hour='xác suất trên mỗi giờ', minute='trên mỗi phút', day='trên mỗi ngày', book='sổ của cảng', model='mô hình của Alice', area='diện tích = xác suất', line='một vạch: diện tích 0', chance='xác suất của khúc', per='trên mỗi giờ', whole='diện tích 1',
        thick='độ dày f', jam='số mứt đến lúc ấy, F', lump='nặng 1/4, không có bề rộng', layer='diện tích 3/4', high='cao 1/4 trên mỗi giờ', level='nằm ngang', h='h',
        road=[('Các đống', 'nhỏ dần mãi'), ('Bánh và mứt', 'một hũ là 1'), ('Hàm mật độ f', 'xác suất trên mỗi giờ'), ('Diện tích', 'xác suất của khoảng'), ('F', 'có độ dốc là f'), ('Cục mứt', 'không có mật độ')],
        titles=['Đường cong trên quãng từ 3 giờ 40 đến 4 giờ 40, cao 1,5 tại 4 giờ 10, và bốn hình chữ nhật cao 0,625, 1,375, 1,375 và 0,625',
                'Đường cong với phần diện tích đậm từ 4 giờ 10 đến 4 giờ 25, và một vạch đứng mảnh tại 3 giờ 55', 'Ba khúc quanh 4 giờ 10 dài 30, 12 và 6 phút, kèm xác suất và độ cao',
                'Cùng một đường cong ba lần. Đỉnh cao 1,5 trên mỗi giờ, 0,025 trên mỗi phút, 36 trên mỗi ngày', 'Phía trên là độ dày, phía dưới là hàm phân phối từ 0 đến 1, dốc nhất tại 4 giờ 10',
                'Một mũi tên đứng tại 4 giờ 10, ghi nặng 1/4, và một lớp thấp phẳng từ 4 giờ 10 đến 7 giờ 10, cao 1/4, diện tích 3/4', 'Đường cong của Cantor từ 0 đến 1, có các đoạn nằm ngang ở 1/2, 1/4, 3/4 và những đoạn ngắn hơn', 'Sáu bước: các đống, bánh và mứt, hàm mật độ, diện tích, F, cục mứt']),
}


def hill(p, a=-.5, b=.5, n=80):
    return [p(a + (b - a) * i / n, float(f(a + (b - a) * i / n))) for i in range(n + 1)]


def loaf(s, p, y0, marks, t, left=-.62, right=.62, size=15):
    """Axes with the loaf below the line. marks are pairs of a height and its words."""
    for h, w in marks:
        s.line(*p(left, h), *p(right, h), PALE, 1)
        s.text(p(left, 0)[0] - 8, p(0, h)[1] + 5, w, at='end', size=size)
    a, b = p(-.5, 0)[0], p(.5, 0)[0]
    s.rect(a - 4, y0, b - a + 8, 16, SAND, INK, 1.3, 7)
    s.arrow(*p(left, 0), *p(left, 1.72), GREY, 1.5, head=8)
    s.line(*p(left, 0), *p(right, 0), GREY, 1.5)
    for x, w in TICKS:
        s.text(p(x, 0)[0], y0 + 36, w.replace('.', t['h']), size=size)
    s.text(p(left, 0)[0], p(0, 1.8)[1], t['hour'], at='start', size=15)


def model(t, num):
    s = Sheet(700, 400)
    p = Plane(350, 340, 460, 170)
    loaf(s, p, 340, ((.5, num(.5, 1)), (1, 1), (1.5, num(1.5, 1))), t)
    for k, n in enumerate(BOOK):
        x, h = -.5 + k / 4, n / 320 * 4
        s.rect(*p(x, h), 115, 170 * h, BLUE, INK, 1.2, opacity=.3)
        s.text(p(x + .125, 0)[0], p(0, .28)[1], n, size=17, bold=True)
    s.curve(hill(p), JAM, 3.5)
    s.rect(500, 20, 16, 16, BLUE, INK, 1, opacity=.3)
    s.text(524, 34, t['book'], at='start', size=15)
    s.line(498, 54, 518, 54, JAM, 3.5)
    s.text(524, 59, t['model'], at='start', size=15)
    return s


def areas(t, num):
    s = Sheet(700, 400)
    p = Plane(350, 340, 460, 170)
    s.poly([p(-.5, 0), *hill(p), p(.5, 0)], JAM, opacity=.18)
    s.poly([p(0, 0), *hill(p, 0, .25), p(.25, 0)], JAM, opacity=.75)
    loaf(s, p, 340, ((.5, num(.5, 1)), (1, 1), (1.5, num(1.5, 1))), t)
    s.curve(hill(p), JAM, 3)
    s.line(*p(-.25, 0), *p(-.25, float(f(-.25))), INK, 1.6)
    s.rect(p(.125, 0)[0] - 30, p(0, .72)[1] - 18, 60, 26, '#fff', r=5)
    s.text(p(.125, 0)[0], p(0, .72)[1], num(11 / 32, 2), size=17, bold=True)
    s.text(676, 90, t['area'], at='end', size=15)
    s.arrow(610, 98, p(.21, 0)[0], p(0, .95)[1], INK, 1.8)
    s.text(p(-.6, 0)[0], p(0, 1.32)[1], t['line'], at='start', size=15)
    s.arrow(p(-.4, 0)[0], p(0, 1.27)[1], p(-.262, 0)[0], p(0, 1.02)[1], INK, 1.8)
    return s


def pieces(t, num):
    s = Sheet(700, 330)
    for i, m in enumerate((30, 12, 6)):
        p = Plane(128 + i * 226, 214, 180, 100)
        a = m / 120
        s.poly([p(-.5, 0), *hill(p), p(.5, 0)], JAM, opacity=.12)
        s.poly([p(-a, 0), *hill(p, -a, a), p(a, 0)], JAM, opacity=.75)
        s.curve(hill(p), JAM, 2.5)
        s.line(*p(-.52, 0), *p(.52, 0), GREY, 1.5)
        s.text(p(0, 0)[0], 236, f"4{t['h']}10", size=15)
        s.text(p(0, 0)[0], 36, f'{m} min' if t['per'] == 'for each hour' else f'{m} phút', size=17, bold=True)
        c = float(middle(m))
        s.text(p(0, 0)[0], 268, t['chance'], size=14.5)
        s.text(p(0, 0)[0], 288, num(c, 4 if m != 12 else 3), size=16, bold=True)
        s.text(p(0, 0)[0], 314, f"{t['per']}: {num(c * 60 / m, 3 if m != 12 else 2)}", size=15)
    return s


def units(t, num):
    s = Sheet(700, 250)
    for i, (words, top) in enumerate(((t['hour'], num(1.5, 1)), (t['minute'], num(.025, 3)), (t['day'], '36'))):
        p = Plane(140 + i * 226, 196, 150, 86)
        s.poly([p(-.5, 0), *hill(p), p(.5, 0)], JAM, opacity=.45)
        s.curve(hill(p), JAM, 2.5)
        s.arrow(*p(-.6, 0), *p(-.6, 1.72), GREY, 1.5, head=8)
        s.line(*p(-.6, 0), *p(.55, 0), GREY, 1.5)
        s.line(*p(-.6, 1.5), *p(0, 1.5), INK, 1, '3 4')
        s.text(p(-.6, 0)[0] - 7, p(0, 1.5)[1] + 5, top, at='end', size=16, bold=True)
        s.text(p(-.6, 0)[0] - 7, p(0, 0)[1] + 5, 0, at='end', size=15)
        s.text(p(0, 0)[0], p(0, .45)[1], t['whole'], size=15)
        s.text(p(-.05, 0)[0], 26, words if i else t['per'], size=15)
        for x, w in ((-.5, '3.40'), (.5, '4.40')):
            s.text(p(x, 0)[0], 218, w.replace('.', t['h']), size=14)
    return s


def two(t, num):
    s = Sheet(700, 500)
    p, q = Plane(350, 216, 460, 100), Plane(350, 446, 460, 170)
    s.poly([p(-.5, 0), *hill(p, -.5, .1), p(.1, 0)], JAM, opacity=.4)
    s.curve(hill(p), JAM, 3)
    for y in (216, 446):
        s.line(60, y, 640, y, GREY, 1.5)
    for h, w in ((.5, '1/2'), (1, '1')):
        s.line(*q(-.62, h), *q(.62, h), PALE, 1)
        s.text(q(-.62, 0)[0] - 8, q(0, h)[1] + 5, w, at='end', size=15)
    s.curve([q(-.62, 0), *[q(-.5 + i / 80, float(F(-.5 + i / 80))) for i in range(81)], q(.62, 1)], BLUE, 3.5)
    s.line(*p(.1, float(f(.1))), *q(.1, 0), INK, 1.4, '4 4')
    s.dot(*q(.1, float(F(.1))), BLUE, 6)
    s.text(p(-.07, 0)[0], p(0, .55)[1], num(float(F(.1)), 3), size=17, bold=True)
    s.text(q(.1, 0)[0] + 14, q(0, float(F(.1)))[1] + 18, num(float(F(.1)), 3), at='start', size=17, bold=True)
    s.text(64, 34, t['thick'], at='start', size=17, bold=True)
    s.text(64, 262, t['jam'], at='start', size=17, bold=True)
    for x, w in TICKS:
        s.line(q(x, 0)[0], 446, q(x, 0)[0], 452, GREY, 1.5)
        s.text(q(x, 0)[0], 474, w.replace('.', t['h']), size=15)
    s.text(q(.1, 0)[0], 492, f"4{t['h']}16", size=15)
    return s


def lamp(t, num):
    s = Sheet(700, 330)
    p = Plane(130, 260, 150, 260)
    s.rect(p(0, 0)[0], 260, 450, 16, SAND, INK, 1.3)
    s.rect(*p(0, .25), 450, 65, JAM, INK, 1.2, opacity=.5)
    s.line(40, 260, 670, 260, GREY, 1.5)
    s.arrow(p(0, 0)[0], 260, p(0, 0)[0], 60, JAM, 5, head=16)
    s.text(154, 84, t['lump'], at='start', size=17, bold=True)
    s.text(p(1.5, 0)[0], p(0, .125)[1] + 6, t['layer'], size=17, bold=True)
    s.text(p(1.5, 0)[0], p(0, .25)[1] - 12, t['high'], size=16)
    for k in range(4):
        s.text(p(k, 0)[0], 300, f"{4 + k}{t['h']}10", size=16)
    return s


def staircase(t, num):
    s = Sheet(700, 400)
    p = Plane(110, 350, 520, 310)
    for h, w in ((.25, '1/4'), (.5, '1/2'), (.75, '3/4'), (1, '1')):
        s.line(*p(0, h), *p(1, h), PALE, 1)
        s.text(98, p(0, h)[1] + 5, w, at='end', size=15)
    s.arrow(*p(0, 0), *p(1.07, 0), GREY, 1.5, head=8)
    s.arrow(*p(0, 0), *p(0, 1.1), GREY, 1.5, head=8)
    s.curve([p(i / 2187, cantor(min(i / 2187, 1 - 1e-12))) for i in range(2188)], BLUE, 3)
    for x, w in ((0, 0), (1 / 3, '1/3'), (2 / 3, '2/3'), (1, 1)):
        s.text(p(x, 0)[0], 376, w, size=16)
    s.text(p(.5, 0)[0], p(0, .5)[1] - 12, t['level'], size=15)
    return s


def draw(lang, t, num):
    for i, picture in enumerate((model, areas, pieces, units, two, lamp, staircase)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])
    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('08', lang, t['titles'][7])


both(draw, TEXT)
