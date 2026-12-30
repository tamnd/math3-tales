import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 4, 'figs'))
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ROOT

FENOTH = ('clara', dict(coat='#2c5f6e', hair='#4d3a2c', h=134))
WATER = '#dcebf0'

TEXT = {
    'en': dict(
        far='the far bank', near='this bank', flow='the river', gate='the gate', start='the start, mark 0', side='one length = 100 m', reeds='reeds',
        looks=['first look', 'second look', 'third look'],
        half='half a square', halfarea='area 1/2', big='the square on the rope', four='4 halves, area 2', one='side 1', rope='the rope',
        large='one square of 7 by 7', small='two squares of 5 by 5', sum1='49 tiles', sum2='25 + 25 = 50 tiles',
        basket=['The top is odd', 'The top is even'], like=['1/1, 3/2, 7/5, 41/29 ...', '2/1, 4/3, 10/7, 24/17 ...'],
        left=['a² is odd', 'half of a² is even'], right=['2b² is even', 'half of 2b² is odd'], never='never equal',
        early='marks before the gate', late='marks behind it', zoom='the middle, 100 times larger',
        steps=[('The bet', 'a mark for each fraction'), ('The crowd', 'a mark in each gap'), ('The gate', 'x² = 2'),
               ('Two baskets', 'even is never odd'), ('The recipe', 'no last mark'), ('The hole', 'no width, no mark')],
        titles=['The river from above, with the rope from the start to the gate and the marks 0, 1/2, 1, 7/5 and 3/2',
                'Three pieces of the rope, each closer than the one before, with a new mark in the middle of each gap',
                'A square with side 1 cut into two halves, and the square on the rope made of four such halves',
                'A square of 49 tiles beside two squares of 25 tiles',
                'Two baskets of fractions, one with an odd top and one with an even top, and the clash of even and odd in each',
                'Marks that come nearer to the gate from the left and from the right, and a closer look at the middle',
                'The steps of the tale in six boxes']),
    'vi': dict(
        far='bờ bên kia', near='bờ bên này', flow='dòng sông', gate='cánh cổng', start='chỗ xuất phát, vạch 0', side='một sải = 100 m', reeds='bãi sậy',
        looks=['nhìn lần một', 'nhìn lần hai', 'nhìn lần ba'],
        half='nửa hình vuông', halfarea='diện tích 1/2', big='hình vuông dựng trên dây', four='4 nửa, diện tích 2', one='cạnh 1', rope='sợi dây',
        large='một hình vuông 7 × 7', small='hai hình vuông 5 × 5', sum1='49 viên', sum2='25 + 25 = 50 viên',
        basket=['Tử là số lẻ', 'Tử là số chẵn'], like=['1/1, 3/2, 7/5, 41/29 ...', '2/1, 4/3, 10/7, 24/17 ...'],
        left=['a² là số lẻ', 'nửa của a² chẵn'], right=['2b² là số chẵn', 'nửa của 2b² lẻ'], never='không bao giờ bằng nhau',
        early='các vạch trước cổng', late='các vạch sau cổng', zoom='chỗ giữa, phóng to 100 lần',
        steps=[('Đánh cuộc', 'mỗi phân số một vạch'), ('Đám đông', 'khe nào cũng có vạch'), ('Cánh cổng', 'x² = 2'),
               ('Hai cái rổ', 'chẵn không bằng lẻ'), ('Công thức', 'không có vạch cuối'), ('Cái lỗ', 'không bề rộng, không vạch')],
        titles=['Khúc sông nhìn từ trên cao, sợi dây chạy từ chỗ xuất phát đến cổng, với các vạch 0, 1/2, 1, 7/5 và 3/2',
                'Ba khúc dây, khúc sau được nhìn gần hơn khúc trước, giữa mỗi khe có thêm một vạch mới',
                'Hình vuông cạnh 1 cắt làm hai nửa, và hình vuông dựng trên sợi dây gồm bốn nửa như thế',
                'Hình vuông 49 viên gạch bên cạnh hai hình vuông 25 viên',
                'Hai rổ phân số, một rổ có tử lẻ, một rổ có tử chẵn, và chỗ chẵn chọi với lẻ trong mỗi rổ',
                'Các vạch tiến lại gần cổng từ bên trái và từ bên phải, cùng một cái nhìn gần vào chỗ giữa',
                'Sáu ô ghi lại các bước của câu chuyện']),
}


def crossing(t, num):
    s = Sheet(700, 372)
    s.rect(0, 74, 700, 224, WATER)
    s.rect(0, 0, 700, 74, '#e4ecd4')
    s.rect(0, 298, 700, 74, '#e4ecd4')
    s.path('M466 76v-28q4 -14 20 -14h214v42z', fill=WATER)
    x0, y0, side = 230, 298, 224

    def at(q):
        return x0 + q / 2 ** .5 * side, y0 - q / 2 ** .5 * side
    for y in (120, 190, 262):
        s.path(f'M560 {y}q9 -7 18 0t18 0t18 0', stroke='#8fb8c6', width=2)
    s.arrow(566, 226, 626, 226, '#5d93a6', 2.5)
    s.text(596, 248, t['flow'], '#3c7488', size=15)
    for x, y in ((x0, y0), (x0 + side, y0), (x0, y0 - side), (x0 + side, y0 - side)):
        s.rect(x - 6, y - 6, 12, 12, '#fff', INK, 2)
    for a, b in (((x0, y0), (x0 + side, y0)), ((x0, y0), (x0, y0 - side)), ((x0 + side, y0), (x0 + side, y0 - side)), ((x0, y0 - side), (x0 + side, y0 - side))):
        s.line(*a, *b, GREY, 1.2, '4 5')
    s.line(*at(0), *at(1.62), '#8a5a2b', 5)
    for q in (0, .5, 1, 1.5):
        x, y = at(q)
        s.line(x - 7, y - 7, x + 7, y + 7, INK, 3)
    x, y = at(.5)
    s.text(x + 12, y + 22, '1/2', at='start', size=17, bold=True)
    x, y = at(1)
    s.text(x - 14, y - 6, '1', at='end', size=17, bold=True)
    x, y = at(1.5)
    s.line(x + 8, y + 8, x + 26, y + 22, GREY, 1.2)
    s.text(x + 30, y + 34, '3/2', at='start', size=17, bold=True)
    x, y = at(1.4)
    s.line(x + 1, y + 1, x + 9, y + 9, INK, 3)
    s.line(x + 9, y + 9, x + 40, y + 40, GREY, 1.2)
    s.text(x + 44, y + 52, '7/5', at='start', size=17, bold=True)
    x, y = at(ROOT)
    s.line(x, y, x - 13, y - 13, ORANGE, 4)
    s.dot(x - 13, y - 13, ORANGE, 5)
    s.text(x - 22, y - 18, t['gate'], '#a8492e', at='end', size=17, bold=True)
    s.add(kit.person(FENOTH, 270, 268, .42), kit.person('oliver', 292, 268, .42))
    s.path('M246 266h66l-9 14h-48z', fill='#7a4a2b')
    s.text(x0 - 14, y0 + 26, t['start'], size=16, at='middle')
    s.size(x0, y0 + 40, x0 + side, y0 + 40, t['side'])
    s.text(20, 40, t['far'], GREY, at='start')
    s.text(20, 346, t['near'], GREY, at='start')
    x, y = at(1.62)
    for i in range(7):
        s.line(x + 14 + i * 9, y + 26, x + 17 + i * 9, y + 4 - i % 3 * 5, '#6c8a4a', 2.2)
    s.text(x + 84, y + 14, t['reeds'], '#55753a', at='start', size=15)
    return s


def closer(t, num):
    s = Sheet(700, 330)
    spans = [((7, 5), (3, 2), (29, 20)), ((7, 5), (29, 20), (57, 40)), ((7, 5), (57, 40), (113, 80))]
    for i, (a, b, m) in enumerate(spans):
        y = 60 + i * 104
        s.text(20, y + 5, t['looks'][i], GREY, at='start', size=15)
        s.line(170, y, 660, y, '#8a5a2b', 7)
        for (p, q), x, c in ((a, 190, INK), (b, 640, INK), (m, 415, ORANGE)):
            s.line(x, y - 13, x, y + 13, c, 4)
            s.text(x, y - 22, f'{p}/{q}', c if c == INK else '#a8492e', size=17, bold=True)
        if i < 2:
            s.poly([(190, y + 16), (415, y + 16), (640, y + 74), (190, y + 74)], fill=SAND, opacity=.7)
    return s


def four_halves(t, num):
    s = Sheet(700, 330)
    x, y, u = 70, 220, 130
    s.poly([(x, y), (x + u, y - u), (x, y - u)], fill=BLUE, opacity=.10)
    s.poly([(x, y), (x + u, y), (x + u, y - u)], fill=BLUE, opacity=.35)
    s.poly([(x, y), (x + u, y), (x + u, y - u), (x, y - u)], stroke=INK)
    s.line(x, y, x + u, y - u, '#8a5a2b', 5)
    s.text(x + u / 2, y + 24, t['one'])
    s.text(x + u / 2, y - u - 14, t['half'] + ':', size=15)
    s.text(x + u / 2, y + 52, t['halfarea'], '#1f4f7a', bold=True)
    s.arrow(236, 156, 300, 156, GREY)
    cx, cy = 480, 156
    corner = [(cx - u, cy), (cx, cy - u), (cx + u, cy), (cx, cy + u)]
    for i in range(4):
        s.poly([(cx, cy), corner[i], corner[(i + 1) % 4]], fill=BLUE, stroke=INK, width=1.5, opacity=(.35, .22, .35, .22)[i])
        px = (corner[i][0] + corner[(i + 1) % 4][0] + cx) / 3
        py = (corner[i][1] + corner[(i + 1) % 4][1] + cy) / 3
        s.text(px, py + 6, '1/2', size=17)
    s.line(*corner[3], *corner[2], '#8a5a2b', 5)
    s.text(cx + 78, cy + 92, t['rope'], '#7a4a2b', at='start', size=15)
    s.text(cx - 100, 312, t['big'] + ':', at='middle', size=15)
    s.text(cx + 14 + 80, 312, t['four'], '#1f4f7a', bold=True)
    return s


def tiles(t, num):
    s = Sheet(700, 290)

    def square(x, y, n, c):
        for i in range(n):
            for j in range(n):
                s.rect(x + i * 24, y + j * 24, 21, 21, c, r=3, opacity=.55)
    square(60, 52, 7, BLUE)
    square(330, 76, 5, ORANGE)
    square(490, 76, 5, ORANGE)
    s.text(143, 34, t['large'])
    s.text(470, 34, t['small'])
    s.text(143, 252, t['sum1'], bold=True, size=18)
    s.text(470, 252, t['sum2'], bold=True, size=18)
    s.text(276, 146, '≠', INK, size=30, bold=True)
    return s


def baskets(t, num):
    s = Sheet(700, 300)
    for i, c in enumerate((BLUE, ORANGE)):
        x = 20 + i * 340
        s.path(f'M{x} 48h320l-28 88h-264z', fill=c, stroke=INK, width=2, opacity=.14)
        s.path(f'M{x + 60} 48q100 -62 200 0', stroke=INK, width=3)
        s.text(x + 160, 82, t['basket'][i], size=18, bold=True)
        s.text(x + 160, 112, t['like'][i])
        s.arrow(x + 160, 144, x + 160, 170, GREY)
        s.cell(x + 4, 178, 150, 42, t['left'][i], c, .22)
        s.cell(x + 166, 178, 150, 42, t['right'][i], c, .22)
        s.line(x + 80, 228, x + 80, 240, GREY, 1.5)
        s.line(x + 240, 228, x + 240, 240, GREY, 1.5)
        s.line(x + 80, 240, x + 240, 240, GREY, 1.5)
        s.text(x + 160, 266, t['never'], '#a8492e', bold=True)
    return s


def both_sides(t, num):
    s = Sheet(700, 372)
    y = 138

    def big(v):
        return 50 + (v - 1) * 600
    s.poly([(big(ROOT) - 2, y + 14), (big(ROOT) + 2, y + 14), (670, 262), (30, 262)], fill=PALE, opacity=.7)
    s.line(30, y, 670, y, '#8a5a2b', 5)
    for v in (1, 4 / 3, 7 / 5, 2, 3 / 2, 10 / 7):
        s.line(big(v), y - 9, big(v), y + 9, BLUE if v < ROOT else ORANGE, 3)
    for v, w, dx in ((1, '1', 0), (4 / 3, '4/3', 0), (7 / 5, '7/5', -10), (10 / 7, '10/7', 14), (3 / 2, '3/2', 8), (2, '2', 0)):
        s.text(big(v) + dx, y + 32, w, '#1f4f7a' if v < ROOT else '#a8492e', bold=True)
    for a, b, c in ((1, 4 / 3, BLUE), (4 / 3, 7 / 5, BLUE), (2, 3 / 2, ORANGE), (3 / 2, 10 / 7, ORANGE)):
        p, q = big(a), big(b)
        h = 14 + abs(q - p) * .19
        n = 24
        points = [(p + (q - p) * i / n, y - 14 - 4 * h * i / n * (1 - i / n)) for i in range(n + 1)]
        s.curve(points[:-2], c, 2)
        s.arrow(*points[-3], q, y - 13, c, 2, head=9)
    s.line(big(ROOT), y - 80, big(ROOT), y + 12, INK, 2, '5 4')
    s.text(big(ROOT), y - 90, t['gate'], bold=True)
    s.text(130, 24, t['early'], '#1f4f7a')
    s.text(560, 24, t['late'], '#a8492e')

    def fine(v):
        return 350 + (v - 1.4142) * 60000
    y = 292
    s.line(30, y, 670, y, '#8a5a2b', 5)
    for v, w in ((24 / 17, '24/17'), (41 / 29, '41/29'), (58 / 41, '58/41'), (17 / 12, '17/12')):
        c = BLUE if v < ROOT else ORANGE
        s.line(fine(v), y - 10, fine(v), y + 10, c, 4)
        s.text(fine(v), y + 32, w, '#1f4f7a' if c == BLUE else '#a8492e', bold=True)
    for a, b, c in ((24 / 17, 41 / 29, BLUE), (17 / 12, 58 / 41, ORANGE)):
        p, q = fine(a), fine(b)
        s.arrow(p + (8 if q > p else -8), y - 18, q + (-3 if q > p else 3), y - 18, c, 2)
    s.line(fine(ROOT), y - 26, fine(ROOT), y + 12, INK, 2, '5 4')
    s.text(350, 356, t['zoom'], GREY, size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['steps'])
    return s


PICTURES = [crossing, closer, four_halves, tiles, baskets, both_sides, road]


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
