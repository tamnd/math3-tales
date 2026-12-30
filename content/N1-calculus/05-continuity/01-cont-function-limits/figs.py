"""The eight pictures of N1 5.1, drawn from the sheets of the gauge house."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BLOT, STEP, flood, friday, monday, stone

GELSOTH = ('bernard', dict(coat='#3d5a66', hair='#9b9b96'))
BRASS = '#b8892b'
TEXT = {
    'en': dict(
        float='float', rod='rod', pen='pen', drum='drum with the sheet', wire='brass wire', well='well', pipe='pipe to the river', time='hours after noon', height='height (cm)',
        noon='noon', monday='Monday', eps5='closeness 5', eps1='closeness 1', win5='window: 1 hour', win1='window: 0.2 hour', blot='blot: 318', step='doorstep: 300',
        friday='Friday', left='from the left: 230', right='from the right: 238', days='days after the high water', limit='limit 200', band='closeness 10', day='from day 8 on',
        sec='seconds', speed='mean speed (m/s)', none='no value at 1', road=[('A hole', 'noon is not asked'), ('Name ε', 'how close?'), ('Answer δ', 'how near to noon?'),
              ('One rule for all ε', 'here δ = ε/5'), ('Both sides', 'one number or none')],
        titles=['A house with a well. A float on the water carries a rod with a pen, and the pen writes on a drum. A brass wire runs down the drum',
                'The curve of Monday from 237 to 245 with a ring at noon, where the brass wire hides the sheet',
                'The same curve two times: a band 5 wide on each side of 240 with a window of one hour, and a band 1 wide on each side with a window of 0.2 hour',
                'The curve of Monday near 240 and one blot far above it at 318, which is higher than the doorstep at 300',
                'The sheet of Friday: a level line at 230 before noon and a level line at 238 after noon',
                'The water sinks from 290 towards 200. After day 8 the curve stays in the band of 10 above 200',
                'A straight line for the mean speed of the stone, with a hole at the time 1 and the height 10',
                'Five steps: a hole, name epsilon, answer delta, one rule for all epsilon, both sides']),
    'vi': dict(
        float='phao', rod='thanh', pen='bút', drum='trống cuốn giấy', wire='dây đồng', well='giếng', pipe='ống thông ra sông', time='số giờ tính từ trưa', height='mực nước (cm)',
        noon='đúng trưa', monday='Thứ Hai', eps5='sai số 5', eps1='sai số 1', win5='khoảng: 1 giờ', win1='khoảng: 0,2 giờ', blot='vết mực: 318', step='bậc cửa: 300',
        friday='Thứ Sáu', left='từ bên trái: 230', right='từ bên phải: 238', days='số ngày sau đỉnh lũ', limit='giới hạn 200', band='sai số 10', day='sau ngày thứ 8',
        sec='giây', speed='vận tốc trung bình (m/s)', none='ở 1 không có giá trị', road=[('Cái lỗ', 'không hỏi đúng trưa'), ('Nêu ε', 'sát đến đâu?'), ('Đáp δ', 'gần trưa đến đâu?'),
              ('Một quy tắc', 'ở đây δ = ε/5'), ('Hai bên', 'cùng số mới có')],
        titles=['Ngôi nhà có cái giếng. Phao trên mặt nước đội một thanh gắn bút, bút viết lên trống giấy. Một sợi dây đồng chạy dọc thân trống',
                'Đường cong thứ Hai đi từ 237 lên 245, có một vòng tròn rỗng lúc đúng trưa, chỗ bị dây đồng che',
                'Cùng một đường cong vẽ hai lần: dải rộng 5 mỗi bên quanh 240 với khoảng 1 giờ, và dải rộng 1 mỗi bên với khoảng 0,2 giờ',
                'Đường cong thứ Hai ở gần 240 và một vết mực nằm tít trên cao ở 318, cao hơn bậc cửa ở 300',
                'Tờ giấy thứ Sáu: trước trưa là đường ngang ở 230, sau trưa là đường ngang ở 238',
                'Nước rút dần từ 290 về phía 200. Sau ngày thứ 8, đường cong nằm trong dải rộng 10 phía trên 200',
                'Đường thẳng vẽ vận tốc trung bình của hòn đá, có lỗ hổng ở thời điểm 1, độ cao 10',
                'Năm bước: cái lỗ, nêu epsilon, đáp delta, một quy tắc cho mọi epsilon, hai bên']),
}


def graph(s, x0, y0, w, h, xs, ys, xticks, yticks, num, names=('', '')):
    """A frame with its lower left corner at (x0, y0). It returns the map from a point (x, y) to its place on the sheet."""
    def p(x, y):
        return x0 + w * float(x - xs[0]) / (xs[1] - xs[0]), y0 - h * float(y - ys[0]) / (ys[1] - ys[0])
    for x in xticks:
        s.line(p(x, ys[0])[0], y0, p(x, ys[0])[0], y0 - h, PALE, 1)
        s.text(p(x, ys[0])[0], y0 + 20, num(x), size=14)
    for y in yticks:
        s.line(x0, p(xs[0], y)[1], x0 + w, p(xs[0], y)[1], PALE, 1)
        s.text(x0 - 8, p(xs[0], y)[1] + 5, num(y), at='end', size=14)
    s.line(x0, y0, x0 + w, y0, INK, 1.6)
    s.line(x0, y0, x0, y0 - h, INK, 1.6)
    s.text(x0 + w / 2, y0 + 42, names[0], size=15)
    s.text(x0 - 8, y0 - h - 12, names[1], at='start', size=15)
    return p


def points(p, f, a, b, n=80):
    return [p(a + (b - a) * k / n, f(a + (b - a) * k / n)) for k in range(n + 1)]


def house(t, num):
    s = Sheet(700, 400)
    s.poly([(60, 110), (330, 24), (600, 110)], SAND, INK, 2)
    s.rect(80, 110, 500, 160, '#fff', INK, 2)
    s.rect(140, 270, 90, 120, '#fff', INK, 2)
    s.rect(141, 340, 88, 49, BLUE, opacity=.3)
    s.rect(230, 356, 470, 26, BLUE, INK, 1.5, opacity=.3)
    s.rect(158, 328, 54, 16, ORANGE, INK, 1.5, r=5)
    s.line(185, 328, 185, 180, INK, 4)
    s.line(185, 180, 252, 180, INK, 3)
    s.poly([(252, 175), (252, 185), (268, 180)], ORANGE, ORANGE)
    s.rect(270, 128, 100, 130, SAND, INK, 2, r=6)
    s.curve([(270 + k, 186 - k * .12 + 3 * (k / 60) ** 2) for k in range(0, 101, 5)], BLUE, 2.5)
    s.line(338, 128, 338, 258, BRASS, 5)
    s.text(130, 312, t['well'], at='end', size=15)
    s.text(130, 340, t['float'], at='end', size=15)
    s.text(176, 230, t['rod'], at='end', size=15)
    s.text(228, 168, t['pen'], size=15)
    s.text(320, 288, t['drum'], size=15)
    s.text(380, 150, t['wire'], at='start', size=15)
    s.text(470, 346, t['pipe'], size=15)
    s.add(kit.person(GELSOTH, 520, 268, .82, -1), kit.cat(430, 268, .8, '#2b2b2b', -1))
    return s


def ring(s, xy, colour=BLUE):
    s.dot(*xy, colour, 7)
    s.dot(*xy, '#fff', 4.5)


def sheet_of_monday(t, num):
    s = Sheet(700, 330)
    p = graph(s, 80, 270, 580, 220, (-1, 1), (236, 246), (-1, -.5, 0, .5, 1), (236, 238, 240, 242, 244, 246), num, (t['time'], t['height']))
    x, _ = p(0, 236)
    s.line(x, 270, x, 50, BRASS, 5)
    s.curve(points(p, monday, -1, 1), BLUE, 3)
    ring(s, p(0, 240))
    s.text(x + 10, 66, t['wire'], at='start', size=15)
    return s


def two_bets(t, num):
    s = Sheet(700, 350)
    for x0, xs, xt, eps, d, word, win in ((60, (-1.5, 1.5), (-1, 0, 1), 5, 1, t['eps5'], t['win5']), (410, (-.3, .3), (-.2, 0, .2), 1, .2, t['eps1'], t['win1'])):
        ys = (240 - 1.6 * eps, 240 + 1.6 * eps)
        p = graph(s, x0, 280, 270, 220, xs, ys, xt, (240 - eps, 240, 240 + eps), num, (t['time'], t['height']))
        (xa, ya), (xb, yb) = p(-d, 240 + eps), p(d, 240 - eps)
        s.rect(x0, ya, 270, yb - ya, ORANGE, opacity=.16)
        s.rect(xa, 60, xb - xa, 220, BLUE, opacity=.13)
        a, b = (-1.5, 1.3) if d == 1 else (-.3, .3)
        s.curve(points(p, monday, a, b), BLUE, 3)
        ring(s, p(0, 240))
        s.text(x0 + 8, ya + 18, word, at='start', size=14)
        s.text(p(0, 240)[0], 272, win, size=14)
    return s


def the_blot(t, num):
    s = Sheet(700, 330)
    p = graph(s, 80, 270, 580, 220, (-1, 1), (220, 330), (-1, 0, 1), (220, 240, 260, 280, 300, 320), num, (t['time'], t['height']))
    x, _ = p(0, 240)
    s.line(x, 270, x, 50, BRASS, 5)
    s.line(*p(-1, STEP), *p(1, STEP), INK, 2, '7 5')
    s.text(p(-.96, 300)[0], p(0, 300)[1] - 8, t['step'], at='start', size=15)
    s.curve(points(p, monday, -1, 1), BLUE, 3)
    ring(s, p(0, 240))
    s.dot(*p(0, BLOT), INK, 9)
    s.text(x + 18, p(0, BLOT)[1] + 5, t['blot'], at='start', size=15, bold=True)
    return s


def gate(t, num):
    s = Sheet(700, 310)
    p = graph(s, 80, 250, 580, 190, (-1, 1), (226, 242), (-1, 0, 1), (226, 230, 234, 238, 242), num, (t['time'], t['height']))
    for a, b, word, dy in ((-1, 0, t['left'], 26), (0, 1, t['right'], -16)):
        y = friday((a + b) / 2)
        s.line(*p(a, y), *p(b, y), BLUE, 3.5)
        ring(s, p(0, y))
        s.text(*[c + d for c, d in zip(p((a + b) / 2, y), (0, dy), strict=True)], word, size=16)
    return s


def high_water(t, num):
    s = Sheet(700, 330)
    p = graph(s, 80, 270, 580, 220, (0, 20), (190, 290), (0, 4, 8, 12, 16, 20), (200, 210, 230, 250, 270, 290), num, (t['days'], t['height']))
    (xa, ya), (xb, yb) = p(8, 210), p(20, 200)
    s.rect(p(0, 0)[0], ya, 580, yb - ya, ORANGE, opacity=.18)
    s.line(xa, 270, xa, 50, INK, 1.8, '6 5')
    s.line(*p(0, 200), *p(20, 200), ORANGE, 2.5)
    s.curve(points(p, lambda x: float(200 + 90 / (x + 1)), 0, 20, 160), BLUE, 3)
    for d in (0, 2, 8):
        s.dot(*p(d, flood(d)), BLUE, 5)
    s.text(xa + 10, 120, t['day'], at='start', size=15)
    s.text(xb - 6, ya - 8, t['band'], at='end', size=15)
    s.text(xb - 6, yb + 17, t['limit'], at='end', size=15, bold=True)
    return s


def falling(t, num):
    s = Sheet(700, 320)
    p = graph(s, 80, 260, 580, 200, (0, 2), (0, 16), (0, .5, 1, 1.5, 2), (0, 5, 10, 15), num, (t['sec'], t['speed']))
    s.line(*p(0, 10), *p(1, 10), GREY, 1.6, '5 5')
    s.line(*p(1, 0), *p(1, 10), GREY, 1.6, '5 5')
    s.line(*p(0, 5), *p(2, 15), BLUE, 3)
    for x in (.9, 1.1):
        s.dot(*p(x, stone(x)), BLUE, 4.5)
    ring(s, p(1, 10))
    s.text(p(1, 10)[0] + 16, p(1, 10)[1] + 24, t['none'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (house, sheet_of_monday, the_blot, two_bets, gate, high_water, falling, road)
    order = (0, 1, 3, 2, 4, 5, 6, 7)
    for n, (picture, k) in enumerate(zip(pictures, order, strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][k])


both(draw, TEXT)
