"""The eight pictures of D1 7.7. All weights and totals come from sums.py."""
import sys
from math import cos, e, pi, sin
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CATALAN, ONES, PATHS, R, exponential, label, root, totals

sys.path.append(str(Path(__file__).parents[1]))
from washing import washing

GREEN, RED, WOOD = '#398d76', '#c4573f', '#d8b98a'
TEXT = {
    'en': dict(
        scale='scale', weight='weight', gap='missing', peg='cards up to peg', shirts='shirts',
        lines=['line of ones', 'powers of two', 'the paver', 'shirts in shirts', 'one basket, E', 'all orders, n!'],
        label='the label', upto='up to peg', plus='with plus', minus='with minus',
        road=[('Turn the handle', 'aₙ weighs aₙxⁿ'), ('Add the weights', 'does the scale rest?'), ('The border R', 'how far one may turn'),
              ('Nearest zero', 'R from the label'), ('A function', 'values add and multiply'), ('The hooks', 'the share goes to 1/e')],
        titles=['A handle set to x = 1/2, a scale with a question mark, and a line of ones whose cards weigh 1, 1/2, 1/4, 1/8, 1/16',
                'A strip of length 2, filled by pieces of length 1, 1/2, 1/4, 1/8 and 1/16',
                'Two graphs of running totals. For x = −1 they jump between 1 and 0. For x = 2 they are 1, 3, 7, 15',
                'Bars from −R to R: ones 1, powers of two 1/2, paver 0.618, shirts in shirts 1/4, E without end, n! only the point 0',
                'The curve of 1/(1 − x − x²) goes up without end at 0.618. The totals up to peg 3 and up to peg 8 lie below it',
                'Two curves that meet at x = 1/4 at the height 2. The lower one starts at 1, the upper one goes up without end near 0',
                'The shares 1, 0, 0.5, 0.333, 0.375, 0.367, 0.368, 0.368 around the height 0.368',
                'Six steps: turn the handle, add the weights, the border R, nearest zero, a function, the hooks']),
    'vi': dict(
        scale='cân', weight='cân nặng', gap='còn thiếu', peg='cộng thẻ tới kẹp số', shirts='số áo',
        lines=['dây toàn số một', 'lũy thừa của hai', 'người lát đường', 'áo lồng trong áo', 'một cái giỏ, E', 'mọi thứ tự, n!'],
        label='nhãn', upto='đến kẹp số', plus='dấu cộng', minus='dấu trừ',
        road=[('Quay tay quay', 'aₙ nặng aₙxⁿ'), ('Cộng trọng lượng', 'cân có đứng yên không?'), ('Ranh giới R', 'quay được bao xa'),
              ('Nghiệm gần nhất', 'tìm R từ nhãn'), ('Một hàm số', 'cộng, nhân các giá trị'), ('Những cái móc', 'tỉ lệ tiến tới 1/e')],
        titles=['Tay quay đặt ở x = 1/2, một cái cân có dấu hỏi, và dây toàn số một có các thẻ nặng 1, 1/2, 1/4, 1/8, 1/16',
                'Một dải dài 2, được lấp bằng các mảnh dài 1, 1/2, 1/4, 1/8 và 1/16',
                'Hai đồ thị của tổng dồn. Với x = −1 chúng nhảy giữa 1 và 0. Với x = 2 chúng là 1, 3, 7, 15',
                'Các thanh từ −R đến R: dây toàn số một 1, lũy thừa của hai 1/2, người lát đường 0,618, áo lồng trong áo 1/4, E không có điểm cuối, n! chỉ có điểm 0',
                'Đường cong của 1/(1 − x − x²) đi lên mãi ở 0,618. Các tổng đến kẹp số 3 và đến kẹp số 8 nằm bên dưới',
                'Hai đường cong gặp nhau tại x = 1/4 ở độ cao 2. Đường dưới bắt đầu từ 1, đường trên đi lên mãi khi gần 0',
                'Các tỉ lệ 1; 0; 0,5; 0,333; 0,375; 0,367; 0,368; 0,368 quanh độ cao 0,368',
                'Sáu bước: quay tay quay, cộng trọng lượng, ranh giới R, nghiệm gần nhất, một hàm số, những cái móc']),
}
HALVES = ['1', '1/2', '1/4', '1/8', '1/16']


def handle(t, num):
    s = Sheet(700, 270)
    cx, cy = 84, 82
    s.ring(cx, cy, 46, 46, INK, 3, '')
    for k in range(6):
        a = k * pi / 3
        s.line(cx, cy, cx + 46 * cos(a), cy - 46 * sin(a), GREY, 1.5)
    s.dot(cx, cy, INK, 6)
    s.line(cx + 40, cy - 23, cx + 66, cy - 38, WOOD, 9)
    s.text(cx, cy + 74, 'x = 1/2', bold=True, size=18)
    s.rect(cx - 50, 194, 100, 48, SAND, INK, 1.5, 8)
    s.text(cx, 226, '?', size=22, bold=True)
    s.text(cx, 262, t['scale'], size=15)
    at = washing(s, 250, 70, [1] * 5, 80, w=40)
    s.text(206, 182, t['weight'], at='end', size=15, bold=True)
    for k in range(5):
        r = 34 * .5 ** (k / 2)
        s.line(at(k), 111, at(k), 176, GREY, 1.4, '3 4')
        s.add(f'<circle cx="{at(k):.1f}" cy="{176 + r:.1f}" r="{r:.1f}" fill="{ORANGE}" fill-opacity=".45" stroke="{INK}" stroke-width="1.3"/>')
        s.text(at(k), 262, HALVES[k], size=15, bold=True)
    return s


def strip(t, num):
    s = Sheet(700, 150)
    x, u = 40, 310
    for k, c in enumerate((BLUE, ORANGE, GREEN, RED, BLUE)):
        w = u * .5 ** k
        s.rect(x, 46, w, 54, c, INK, 1.3, 0, .4)
        if k < 4:
            s.text(x + w / 2, 79, HALVES[k], bold=True)
        x += w
    s.rect(40, 46, 2 * u, 54, 'none', INK, 2)
    s.arrow(610, 20, 652, 42, GREY, 1.8, head=8)
    s.text(602, 25, t['gap'], at='end', size=15)
    for total in totals(ONES, .5, 3):
        s.line(40 + u * total, 100, 40 + u * total, 110, INK, 1.5)
        s.text(40 + u * total, 128, num(total), size=15)
    s.text(40, 128, 0, size=15)
    s.text(660, 128, 2, size=15, bold=True)
    return s


def axes(s, x0, y0, xs, ys, unit, up, num, names=('', '')):
    """Axes for the marks xs and ys. It returns the place of a point."""
    def p(x, y):
        return x0 + unit * x, y0 - up * y
    for y in ys:
        s.line(*p(0, y), *p(xs[-1], y), PALE, 1)
        s.text(x0 - 10, p(0, y)[1] + 5, num(y), GREY, at='end', size=14)
    for x in xs:
        s.line(p(x, 0)[0], y0, p(x, 0)[0], y0 + 5, GREY, 1.2)
        s.text(p(x, 0)[0], y0 + 21, num(x), GREY, size=14)
    s.arrow(x0, y0, p(xs[-1], 0)[0] + 20, y0, GREY, 1.5, head=8)
    s.arrow(x0, y0, x0, p(0, ys[-1])[1] - 18, GREY, 1.5, head=8)
    s.text(p(xs[-1], 0)[0] + 18, y0 + 42, names[0], at='end', size=14)
    s.text(x0 + 10, p(0, ys[-1])[1] - 14, names[1], at='start', size=14)
    return p


def restless(t, num):
    s = Sheet(700, 300)
    for x0, x, ys, up, k, colour in ((52, -1, (0, 1), 180, 8, BLUE), (400, 2, (0, 5, 10, 15), 12, 4, ORANGE)):
        unit = 32 if k == 8 else 62
        p = axes(s, x0, 236, range(k), ys, unit, up, num, (t['peg'], ''))
        points = [p(n, v) for n, v in enumerate(totals(ONES, x, k))]
        s.curve(points, colour, 1.8)
        for q in points:
            s.dot(*q, colour, 5.5)
        s.text(x0 + 116, 26, f'x = {num(x)}', bold=True)
    return s


def borders(t, num):
    s = Sheet(700, 300)
    x0, u = 430, 205
    for v in (-1, -.5, 0, .5, 1):
        s.line(x0 + u * v, 16, x0 + u * v, 262, INK if v == 0 else PALE, 1.4)
        s.text(x0 + u * v, 286, num(v), size=14)
    for k, (name, r) in enumerate(zip(t['lines'], (1, .5, R, .25, None, 0), strict=True)):
        y = 34 + 42 * k
        s.text(16, y + 5, name, at='start', bold=True, size=15)
        if r is None:
            s.arrow(x0, y, x0 + 256, y, GREEN, 9, head=16)
            s.arrow(x0, y, x0 - 256, y, GREEN, 9, head=16)
        elif r:
            s.rect(x0 - u * r, y - 6, 2 * u * r, 12, BLUE, None, 0, 0, .7)
            for q in (-r, r):
                s.add(f'<circle cx="{x0 + u * q:.1f}" cy="{y}" r="6" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
            s.text(x0 + u * r + 12, y + 5, {1: '1', .5: '1/2', .25: '1/4'}.get(r, num(r, 3)), at='start', size=14)
        else:
            s.dot(x0, y, RED, 7)
    return s


def tearing(t, num):
    s = Sheet(700, 360)
    p = axes(s, 70, 310, (0, .2, .4, .6, .8), (0, 5, 10), 640, 25, num, ('x', ''))
    s.line(*p(R, 0), *p(R, 11.4), RED, 1.6, '6 5')
    s.text(p(R, 0)[0] + 8, 288, num(R, 3), RED, at='start', size=15, bold=True)
    for size, colour in ((4, ORANGE), (9, GREEN)):
        dots = [k / 200 for k in range(161)]
        points = [p(x, totals(PATHS, x, size)[-1]) for x in dots if totals(PATHS, x, size)[-1] <= 11.3]
        s.curve(points, colour, 2.2)
        x, y = points[-1]
        s.text(x - 6 if size == 4 else x + 8, y - 12 if size == 4 else y + 16, f"{t['upto']} {size - 1}", colour, at='end' if size == 4 else 'start', size=15, bold=True)
    points = [p(k / 500, label(k / 500)) for k in range(0, 300) if label(k / 500) <= 11.3]
    s.curve(points, BLUE, 3)
    s.text(points[-1][0] - 14, points[-1][1] + 18, t['label'], BLUE, at='end', size=15, bold=True)
    return s


def two(t, num):
    s = Sheet(700, 330)
    p = axes(s, 70, 280, (0, .1, .2, .25), (0, 1, 2, 5, 10), 2200, 23, num, ('x', ''))
    grid = [k / 1000 for k in range(1, 250)] + [.25]
    s.curve([p(0, 1)] + [p(x, root(x)) for x in grid], BLUE, 3)
    s.curve([p(x, root(x, 1)) for x in grid if root(x, 1) <= 10.9], RED, 2.4)
    for x in (0, .05, .1, .15, .2):
        s.dot(*p(x, totals(CATALAN, x, 100)[-1]), ORANGE, 5.5)
    s.text(p(.13, 0)[0], p(0, 7.1)[1], t['plus'], RED, at='start', size=15, bold=True)
    s.text(p(.13, 0)[0], p(0, .35)[1], t['minus'], BLUE, at='start', size=15, bold=True)
    return s


def jumps(t, num):
    s = Sheet(700, 330)
    p = axes(s, 70, 280, range(8), (0, .5, 1), 78, 230, num, (t['shirts'], ''))
    s.line(*p(0, 1 / e), *p(7.35, 1 / e), RED, 1.6, '6 5')
    s.text(p(7.4, 0)[0], p(0, 1 / e)[1] + 5, '1/e', RED, at='start', size=15, bold=True)
    points = [p(n, v) for n, v in enumerate(exponential(-1, 8))]
    s.curve(points, BLUE, 1.8)
    for n, ((x, y), v) in enumerate(zip(points, exponential(-1, 8), strict=True)):
        s.dot(x, y, BLUE, 5.5)
        if n > 1:
            s.text(x, y - 13 if n % 2 == 0 else y + 24, num(v) if n in (2, 4) else num(v, 5), size=14)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (handle, strip, restless, borders, tearing, two, jumps, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
