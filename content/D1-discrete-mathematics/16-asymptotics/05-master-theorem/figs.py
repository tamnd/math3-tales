"""The six pictures of D1 16.5, drawn from the storeys of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import RULES, N, floors

TEXT = {
    'en': dict(
        storey='storey', clerks='clerks', sheets='sheets', each='{} sheets each', each1='1 sheet each', one='clerk', rules=['one stamp', 'each sheet', 'each with each'], total='together', top='the top storey', rest='all other storeys',
        sides=['40', '7', '60', '3'], middle='together 540', four='four below each door', three='three below each door', jobs='jobs at the bottom',
        road=[('The Bureau', '127 stamps for 64 sheets'), ('Three orders', 'three kinds of house'), ('The number r', 'from storey to storey'),
              ('Four products', 'the way from school'), ('Three products', '11 times 9 has all four'), ('A new power', 'about 1.585')],
        titles=['A house with seven storeys. The director sits at the top, and each clerk has two clerks below, down to 64 at the bottom',
                'Three times seven bars: growing downwards, all equal, and shrinking downwards', 'A square for the top storey, and beside it a second one that is filled by halves, quarters and eighths',
                'A rectangle with the sides 40 + 7 and 60 + 3 and the areas 2400, 120, 420 and 21',
                'Two houses with four storeys: 1, 4, 16, 64 jobs and 1, 3, 9, 27 jobs', 'Six steps: the Bureau, three orders, the number r, four products, three products, a new power']),
    'vi': dict(
        storey='tầng', clerks='thư ký', sheets='tờ', each='mỗi người {} tờ', each1='mỗi người 1 tờ', one='thư ký', rules=['một dấu', 'từng tờ', 'tờ gặp tờ'], total='tổng cộng', top='tầng trên cùng', rest='tất cả các tầng khác',
        sides=['40', '7', '60', '3'], middle='cộng lại 540', four='bốn người dưới mỗi cửa', three='ba người dưới mỗi cửa', jobs='việc ở tầng đáy',
        road=[('Phòng Chia Đôi', '127 dấu cho 64 tờ'), ('Ba đơn hàng', 'ba kiểu nhà'), ('Con số r', 'từ tầng trên xuống'),
              ('Bốn tích', 'như cách ở trường'), ('Ba tích', '11 nhân 9 chứa cả bốn'), ('Số mũ mới', 'khoảng 1,585')],
        titles=['Tòa nhà bảy tầng. Giám đốc ngồi trên cùng, mỗi thư ký có hai thư ký ở tầng dưới, cho đến 64 người ở dưới cùng',
                'Ba lần bảy thanh: dài dần xuống dưới, bằng nhau, và ngắn dần xuống dưới', 'Một hình vuông cho tầng trên cùng, bên cạnh là hình vuông thứ hai được lấp bằng một nửa, một phần tư, một phần tám',
                'Hình chữ nhật có hai cạnh 40 + 7 và 60 + 3, với các diện tích 2400, 120, 420 và 21',
                'Hai tòa nhà bốn tầng: 1, 4, 16, 64 việc và 1, 3, 9, 27 việc', 'Sáu bước: Phòng Chia Đôi, ba đơn hàng, con số r, bốn tích, ba tích, số mũ mới']),
}


def house(t, num):
    s, x0, w, h = Sheet(700, 400), 90, 390, 46
    s.poly([(x0 - 14, 52), (x0 + w / 2, 8), (x0 + w + 14, 52)], SAND, INK)
    middle = lambda k, i: x0 + w * (i + .5) / 2**k
    for k in range(7):
        y = 52 + k * h
        s.rect(x0, y, w, h, '#fff', INK, 1.5)
        s.text(x0 - 12, y + 30, k + 1, GREY, at='end')
        n = 2**k
        each = f"{N} {t['sheets']}" if n == 1 else t['each1'] if n == N else t['each'].format(N // n)
        s.text(x0 + w + 16, y + 30, f"{n} {t['clerks'] if n > 1 else t['one']}, {each}", at='start', size=15)
    for k in range(6):
        for i in range(2**k):
            for j in (2 * i, 2 * i + 1):
                s.line(middle(k, i), 52 + k * h + 24, middle(k + 1, j), 52 + (k + 1) * h + 24, GREY, 1)
    for k in range(7):
        for i in range(2**k):
            s.dot(middle(k, i), 52 + k * h + 24, ORANGE if k == 0 else BLUE, [9, 8, 7, 6, 5, 3.6, 2.4][k])
    return s


def loads(t, num):
    s = Sheet(700, 310)
    for c, (rule, word) in enumerate(zip(RULES, t['rules'], strict=True)):
        x, row = 122 + c * 226, floors(N, *rule)
        for k, v in enumerate(row):
            half = v / max(row) * 80
            s.rect(x - max(half, .8), 40 + k * 32, 2 * max(half, .8), 26, [BLUE, SAND, ORANGE][c], INK, 1, r=2, opacity=.85)
        s.line(x - 92, 266, x + 92, 266, INK, 2.5)
        s.text(x, 26, word, bold=True)
        s.text(x, 292, f"{t['total']} {sum(row)}", size=15)
    return s


def fill(t, num):
    s, a = Sheet(700, 270), 200
    s.rect(120, 20, a, a, ORANGE, INK, 1.5, opacity=.55)
    s.text(120 + a / 2, 126, 1, size=22, bold=True)
    x, y, w, h = 380, 20, a, a
    s.rect(x, y, w, h, 'none', INK, 2)
    for k in range(6):
        if k % 2 == 0:
            w /= 2
            s.rect(x, y, w, h, ORANGE, INK, 1.2, opacity=.55 - .06 * k)
            cx, cy, x = x + w / 2, y + h / 2, x + w
        else:
            h /= 2
            s.rect(x, y, w, h, ORANGE, INK, 1.2, opacity=.55 - .06 * k)
            cx, cy, y = x + w / 2, y + h / 2, y + h
        if k < 4:
            s.text(cx, cy + 6, f'1/{2**(k + 1)}', size=[20, 18, 16, 14][k], bold=True)
    s.text(220, 250, t['top'], size=16)
    s.text(480, 250, t['rest'], size=16)
    return s


def toll(t, num):
    s = Sheet(700, 330)
    x0, y0, w1, w2, h1, h2 = 170, 50, 260, 90, 170, 60
    for x, y, w, h, v, colour, o in ((x0, y0, w1, h1, 2400, BLUE, .3), (x0 + w1, y0, w2, h1, 120, ORANGE, .5), (x0, y0 + h1, w1, h2, 420, ORANGE, .5), (x0 + w1, y0 + h1, w2, h2, 21, BLUE, .3)):
        s.rect(x, y, w, h, colour, INK, 1.5, opacity=o)
        s.text(x + w / 2, y + h / 2 + 7, v, size=20, bold=True)
    s.text(x0 + w1 / 2, 38, t['sides'][2], size=18)
    s.text(x0 + w1 + w2 / 2, 38, t['sides'][3], size=18)
    s.text(x0 - 14, y0 + h1 / 2 + 6, t['sides'][0], at='end', size=18)
    s.text(x0 - 14, y0 + h1 + h2 / 2 + 6, t['sides'][1], at='end', size=18)
    s.path(f'M{x0 + w1 + w2 + 6} 135 C{x0 + w1 + w2 + 60} 170 {x0 + w1 + w2 + 60} 280 {x0 + w1 + w2 - 30} 296 C{x0 + w1} 306 {x0 + w1 / 2 + 60} 312 {x0 + w1 / 2} 286', None, ORANGE, 2)
    s.text(x0 + w1 + w2 + 56, 222, t['middle'], at='start', bold=True)
    return s


def dismissed(t, num):
    s = Sheet(700, 330)
    for c, (a, word) in enumerate(((4, t['four']), (3, t['three']))):
        x0, w = 20 + c * 345, 316
        middle = lambda k, i: x0 + w * (i + .5) / a**k
        s.text(x0 + w / 2, 28, word, bold=True)
        ys = [62, 128, 194, 260]
        for k in range(3):
            for i in range(a**k):
                for j in range(a):
                    s.line(middle(k, i), ys[k], middle(k + 1, a * i + j), ys[k + 1], GREY, 1)
        for k in range(4):
            for i in range(a**k):
                s.dot(middle(k, i), ys[k], BLUE if a == 4 else ORANGE, [9, 7, 4.5, 1.7][k])
        s.text(x0 + w / 2, 304, f"{a**3} {t['jobs']}", bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, picture in enumerate((house, loads, fill, toll, dismissed, road)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
