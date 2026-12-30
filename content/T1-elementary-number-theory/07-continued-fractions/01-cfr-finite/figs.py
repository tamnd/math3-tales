"""The six pictures of T1 7.1, drawn from the strips of two wheels with 67 and 29 teeth."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import FLOORS, LONG, ROWS, SHORT

GREEN, BRASS, PLUM = '#398d76', '#b58b45', '#9670b5'
TEXT = {
    'en': dict(
        long='long strip', short='short strip', bits=['first bit', 'second bit', 'third bit'], times='times', over='left over', large='large wheel', small='small wheel',
        lengths='length', down='down: measure', up='up: multiply and add', unit='width of one tooth = 1', roof='roof', floor='floor', last='last floor', more=['the short strip', 'the first bit', 'the second bit', 'the third bit'],
        squares='squares of', whole='whole part', rest='rest', low='at or below', title='−7/3',
        road=[('Two strips', 'no ruler'), ('A bit is left', 'keep it'), ('Turn it round', 'the bit measures'), ('Nothing left', 'the longest measure'), ('The tower', '[2; 3, 4, 2]'), ('It ends', 'only for fractions')],
        titles=['Two smooth wheels and their paper strips. The short strip fits twice in the long one, and the first bit three times in the short one',
                'Five bars of the lengths 67, 29, 9, 2 and 1, which go down like stairs',
                'A tower of fractions that hangs from the number 2 and goes down over 3 and 4 to 2',
                'A rectangle 67 by 29 cut into two large squares, three middle ones, four small ones and two very small ones',
                'A number line from minus 4 to 0 with the point minus seven thirds between minus 3 and minus 2',
                'Six steps: two strips, a bit is left, turn the question round, nothing left, the tower, it ends']),
    'vi': dict(
        long='băng dài', short='băng ngắn', bits=['mẩu thứ nhất', 'mẩu thứ hai', 'mẩu thứ ba'], times='lần', over='còn thừa', large='bánh lớn', small='bánh nhỏ',
        lengths='độ dài', down='đi xuống: đo', up='đi lên: nhân rồi cộng', unit='bề rộng một răng = 1', roof='nóc', floor='tầng', last='tầng cuối', more=['băng ngắn', 'mẩu thứ nhất', 'mẩu thứ hai', 'mẩu thứ ba'],
        squares='hình vuông cạnh', whole='phần nguyên', rest='phần dư', low='', title='−7/3',
        road=[('Hai băng giấy', 'không có thước'), ('Thừa một mẩu', 'giữ lại'), ('Hỏi ngược lại', 'mẩu thừa đem đo'), ('Không còn thừa', 'cây thước dài nhất'), ('Ngọn tháp', '[2; 3, 4, 2]'), ('Tháp dừng', 'chỉ với phân số')],
        titles=['Hai bánh răng nhẵn thín và hai băng giấy. Băng ngắn đặt được hai lần trong băng dài, mẩu thứ nhất đặt được ba lần trong băng ngắn',
                'Năm thanh có độ dài 67, 29, 9, 2 và 1, thấp dần như bậc thang',
                'Một ngọn tháp phân số treo từ số 2 xuống, qua 3 và 4 rồi đến 2',
                'Hình chữ nhật 67 nhân 29 cắt thành hai hình vuông lớn, ba hình vừa, bốn hình nhỏ và hai hình rất nhỏ',
                'Trục số từ trừ 4 đến 0, điểm trừ bảy phần ba nằm giữa trừ 3 và trừ 2',
                'Sáu bước: hai băng giấy, thừa một mẩu, hỏi ngược lại, không còn thừa, ngọn tháp, tháp dừng']),
}


def disc(s, x, y, r):
    s.add(f'<circle cx="{x}" cy="{y}" r="{r:.1f}" fill="{BRASS}" fill-opacity=".45" stroke="{INK}" stroke-width="2"/>')
    for k in range(5):
        a = 2 * pi * k / 5 + .3
        s.add(f'<circle cx="{x + .6 * r * cos(a):.1f}" cy="{y - .6 * r * sin(a):.1f}" r="{.17 * r:.1f}" fill="#fff" stroke="{INK}" stroke-width="1.2"/>')
    s.dot(x, y, INK, 4)


def strips(t, num):
    s, k, x0 = Sheet(700, 430), 7.4, 170
    r = LONG * k / 2 / pi  # the edge of each wheel is as long as its strip
    disc(s, 270, 92, r)
    disc(s, 480, 92, r * SHORT / LONG)
    s.text(270 - r - 12, 97, t['large'], at='end')
    s.text(480 + r * SHORT / LONG + 12, 97, t['small'], at='start')
    y = 200
    s.text(x0 - 14, y + 20, t['long'], at='end')
    s.rect(x0, y, LONG * k, 28, SAND, INK)
    for i in range(2):
        s.rect(x0 + i * SHORT * k, y + 36, SHORT * k, 28, BLUE, INK, opacity=.3)
        s.text(x0 + (i + .5) * SHORT * k, y + 56, t['short'], size=15)
    s.rect(x0 + 2 * SHORT * k, y + 36, 9 * k, 28, ORANGE, INK, opacity=.45)
    s.text(x0 + (2 * SHORT + 4.5) * k, y + 84, t['bits'][0], size=15)
    y = 330
    s.text(x0 - 14, y + 20, t['short'], at='end')
    s.rect(x0, y, SHORT * k, 28, BLUE, INK, opacity=.3)
    for i in range(3):
        s.rect(x0 + i * 9 * k, y + 36, 9 * k, 28, ORANGE, INK, opacity=.45)
        s.text(x0 + (i + .5) * 9 * k, y + 56, str(i + 1), size=15)
    s.rect(x0 + 27 * k, y + 36, 2 * k, 28, GREEN, INK, opacity=.6)
    s.text(x0 + 29 * k + 12, y + 56, t['bits'][1], at='start', size=15)
    return s


def stairs(t, num):
    s, k, x0 = Sheet(700, 330), 6.4, 140
    names = [t['long'], t['short'], *t['bits']]
    values = [LONG, SHORT, 9, 2, 1]
    how = ['2 · 29 + 9', '3 · 9 + 2', '4 · 2 + 1', '2 · 1', '']
    for i, (v, name, c) in enumerate(zip(values, names, (GREY, BLUE, ORANGE, GREEN, PLUM), strict=True)):
        y = 44 + i * 46
        s.text(x0 - 12, y + 19, name, at='end', size=15)
        s.rect(x0, y, v * k, 28, c, INK, opacity=.4)
        s.text(x0 + v * k + 10, y + 19, f'{v} = {how[i]}' if how[i] and i else str(v), at='start', size=15, bold=i == 0)
    s.text(x0 + LONG * k / 2, 63, how[0], size=15)
    s.arrow(500, 110, 500, 262, INK, 2)
    s.text(488, 292, t['down'], size=15, at='end')
    s.arrow(620, 262, 620, 110, INK, 2)
    s.text(676, 292, t['up'], size=15, at='end')
    return s


def tower(t, num):
    s = Sheet(700, 330)
    x, y = 150, 60
    for i, a in enumerate(FLOORS):
        last = i == len(FLOORS) - 1
        s.rect(x - 24, y - 25, 48, 36, ORANGE, r=6, opacity=.22)
        s.text(x, y + 2, str(a), size=24, bold=True)
        s.line(x - 34, y - 7, 122, y - 7, PALE, 1.2) if i else None
        s.text(20, y + 1, t['roof'] if not i else (t['last'] if last else f"{t['floor']} {i}"), at='start', size=15)
        if not last:
            s.text(x + 42, y + 1, '+', size=22)
            right = 420
            s.line(x + 62, y - 7, right, y - 7, INK, 2)
            s.text((x + 62 + right) / 2, y - 14, '1', size=22)
        x, y = x + 86, y + 78
    for i, (words, a) in enumerate(zip(t['more'], FLOORS, strict=True)):
        s.text(456, 62 + 78 * i, f"{words}: {a} {t['times'] if a > 1 else ''}", at='start', size=15)
    return s


def squares(t, num):
    k, x0, y0 = 9.2, 34, 20
    s = Sheet(700, 370)
    x, y, w, h = x0, y0, LONG * k, SHORT * k
    colours = [BLUE, ORANGE, GREEN, PLUM]
    for (_, b, q, _), c in zip(ROWS, colours, strict=True):
        side = b * k
        for _ in range(q):
            s.rect(x, y, side, side, c, INK, opacity=.35)
            if b > 2:
                s.text(x + side / 2, y + side / 2 + 6, str(b), bold=True)
            if w >= h:
                x, w = x + side, w - side
            else:
                y, h = y + side, h - side
    s.size(x0, y0 + SHORT * k + 14, x0 + LONG * k, y0 + SHORT * k + 14, str(LONG), gap=5)
    s.size(x0 + LONG * k + 12, y0, x0 + LONG * k + 12, y0 + SHORT * k, '')
    s.text(x0 + LONG * k + 19, y0 + SHORT * k / 2 + 5, str(SHORT), at='start', size=15)
    for i, ((_, b, q, _), c) in enumerate(zip(ROWS, colours, strict=True)):
        x = 26 + 166 * i
        s.rect(x, 341, 16, 16, c, INK, opacity=.35)
        s.text(x + 22, 354, f"{q} {t['squares']} {b}", at='start', size=14)
    return s


def below(t, num):
    s = Sheet(700, 190)

    def at(v):
        return 620 + v * 140
    s.arrow(30, 100, 670, 100, GREY, 2)
    for v in range(-4, 1):
        s.line(at(v), 92, at(v), 108, INK, 2)
        s.text(at(v), 132, num(v))
    p = at(-7 / 3)
    s.line(at(-3), 100, p, 100, ORANGE, 6)
    s.dot(at(-3), 100, BLUE, 7)
    s.dot(p, 100, ORANGE, 7)
    s.text(p, 80, t['title'], bold=True)
    s.text(at(-3), 160, t['whole'], size=15)
    s.text((at(-3) + p) / 2, 54, f"{t['rest']} 2/3", size=15)
    s.line((at(-3) + p) / 2, 60, (at(-3) + p) / 2, 95, GREY, 1.2)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((strips, stairs, tower, squares, below, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
