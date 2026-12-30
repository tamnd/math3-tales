"""The six pictures of T1 7.2, drawn from the convergents of the tower [2; 3, 4, 2]."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import FLOORS, MISSES, PAIRS

GREEN, BRASS = '#398d76', '#b58b45'
TEXT = {
    'en': dict(
        days=['before', 'morning 1', 'morning 2', 'morning 3'], eaten='eaten', small='too small', large='too large', exact='exact', dist='distance from 67/29',
        floor='floor', new='new floor', last='last', before='one before', times='times', plus='plus', hole='everything below', gives='= (7t + 2) / (3t + 1)',
        seven='from the last: 7/3', two='from the one before: 2/1', big='large wheel: 67 teeth', little='small wheel: 29 teeth', turns='13 turns', turns2='30 turns', one='one tooth more', teeth='teeth',
        road=[('The mouse', 'eats from below'), ('Convergents', 'the upper floors'), ('The rule', 'times and plus'), ('The hole', 'why it is right'), ('Crosswise', 'always 1 apart'), ('67x − 29y = 1', 'x = 13, y = 30')],
        titles=['Four strips of paper with the towers 2 3 4 2, then 2 3 4, then 2 3, then 2, each with its fraction',
                'Three bars: the distances 0.31034, 0.02299 and 0.00265 from the true ratio',
                'The table of the rule. Arrows show that 30 is 4 times 7 plus 2',
                'A tower with the floors 2 and 3 and below them a hole with the letter t',
                'A long band of 871 teeth is as long as 30 bands of 29 teeth and one tooth more',
                'Six steps: the mouse, convergents, the rule, the hole, crosswise, the equation']),
    'vi': dict(
        days=['lúc đầu', 'sáng thứ nhất', 'sáng thứ hai', 'sáng thứ ba'], eaten='đã bị gặm', small='nhỏ quá', large='lớn quá', exact='đúng', dist='khoảng cách tới 67/29',
        floor='tầng', new='tầng mới', last='vừa có', before='trước đó', times='nhân', plus='cộng', hole='tất cả phần dưới', gives='= (7t + 2) / (3t + 1)',
        seven='từ giản phân vừa có: 7/3', two='từ giản phân trước đó: 2/1', big='bánh lớn: 67 răng', little='bánh nhỏ: 29 răng', turns='13 vòng', turns2='30 vòng', one='thêm một răng', teeth='răng',
        road=[('Con chuột', 'gặm từ dưới lên'), ('Giản phân', 'những tầng trên'), ('Quy tắc', 'nhân rồi cộng'), ('Cái lỗ', 'vì sao đúng'), ('Nhân chéo', 'luôn lệch 1'), ('67x − 29y = 1', 'x = 13, y = 30')],
        titles=['Bốn dải giấy với các tháp 2 3 4 2, rồi 2 3 4, rồi 2 3, rồi 2, dưới mỗi tháp là phân số của nó',
                'Ba thanh: các khoảng cách 0,31034, 0,02299 và 0,00265 tới tỉ số đúng',
                'Bảng của quy tắc. Các mũi tên cho thấy 30 bằng 4 nhân 7 cộng 2',
                'Một ngọn tháp có tầng 2 và tầng 3, bên dưới là một cái lỗ ghi chữ t',
                'Một dải dài 871 răng bằng 30 dải 29 răng và thêm một răng',
                'Sáu bước: con chuột, giản phân, quy tắc, cái lỗ, nhân chéo, phương trình']),
}


def mouse(s, x, y, look=1):
    """A small mouse whose nose is on the side of look."""
    s.path(f'M{x - 20 * look} {y - 4}C{x - 44 * look} {y - 2} {x - 40 * look} {y - 26} {x - 56 * look} {y - 18}', stroke=GREY, width=2.5)
    s.path(f'M{x + 30 * look} {y - 4}C{x + 20 * look} {y - 26} {x - 18 * look} {y - 30} {x - 22 * look} {y}Z', '#a9a39a', INK, 1.5)
    s.add(f'<circle cx="{x + 6 * look}" cy="{y - 24}" r="7" fill="#cfc8bd" stroke="{INK}" stroke-width="1.5"/>')
    s.dot(x + 18 * look, y - 11, INK, 2)
    s.dot(x + 30 * look, y - 4, INK, 2.5)


def eaten(t, num):
    s = Sheet(700, 360)
    s.line(20, 304, 680, 304, GREY, 2)
    for i in range(4):
        n, x = 4 - i, 60 + 165 * i
        s.text(x + 45, 26, t['days'][i], bold=True)
        if n == 4:
            s.rect(x, 40, 90, 264, SAND, INK)
        else:
            top = 40 + 62 * n + 6
            edge = [(x + 90 - 15 * j, top + (8 if j % 2 else -2)) for j in range(7)]
            s.poly([(x, 40), (x + 90, 40), *edge], SAND, INK, 1.5)
        for j in range(n):
            s.text(x + 45, 80 + 62 * j, str(FLOORS[j]), size=26, bold=True)
        p, q = PAIRS[n - 1]
        s.text(x + 45, 338, f'{p}/{q}', size=20, bold=True)
    mouse(s, 620, 303, -1)
    return s


def bars(t, num):
    s = Sheet(700, 200)
    s.text(110, 26, t['dist'], at='start', bold=True)
    for i, m in enumerate(MISSES):
        v, y = abs(float(m)), 44 + 38 * i
        p, q = PAIRS[i]
        s.text(98, y + 19, f'{p}/{q}', at='end', bold=True)
        if v:
            s.bar(110, y, v * 1300, 26, BLUE if m < 0 else ORANGE, .75)
        word = t['exact'] if not v else t['small'] if m < 0 else t['large']
        s.text(122 + v * 1300, y + 19, f'{num(v, 5) if v else 0}, {word}' if t['exact'] == 'exact' else f'{num(v, 5) if v else 0}; {word}', at='start', size=15)
    s.line(110, 38, 110, 192, GREY, 1.5)
    return s


def rule(t, num):
    s = Sheet(700, 280)
    x0, w, h, y0 = 150, 80, 46, 60
    s.text(130, y0 + 29, t['floor'], at='end')
    s.text(130, y0 + 29 + 74, 'p', at='end', bold=True)
    s.text(130, y0 + 29 + 134, 'q', at='end', bold=True)
    ps, qs = [0, 1] + [p for p, _ in PAIRS], [1, 0] + [q for _, q in PAIRS]
    for i in range(6):
        x = x0 + i * w
        hot = {2: BLUE, 3: ORANGE, 4: GREEN}.get(i)
        if i > 1:
            s.cell(x, y0, w - 8, h, FLOORS[i - 2], GREEN if i == 4 else SAND, .4 if i == 4 else 1, bold=True)
        for y, v in ((y0 + 74, ps[i]), (y0 + 134, qs[i])):
            s.cell(x, y, w - 8, h, v, hot or SAND, .3 if hot else 1, bold=bool(hot))
    c = [x0 + i * w + w / 2 - 4 for i in range(6)]
    s.arrow(c[4], y0 + h + 3, c[4], y0 + 71, INK, 2)
    s.text(c[4], 44, t['new'], size=15)
    s.text(c[3], y0 + 206, t['last'], size=15)
    s.text(c[2], y0 + 206, t['before'], size=15)
    s.text(690, 30, '30 = 4 · 7 + 2', at='end', bold=True)
    s.text(690, 52, '13 = 4 · 3 + 1', at='end', bold=True)
    return s


def hole(t, num):
    s = Sheet(700, 250)
    x, y = 60, 56
    for a in (2, 3):
        s.rect(x - 24, y - 25, 48, 36, ORANGE, r=6, opacity=.22)
        s.text(x, y + 2, a, size=24, bold=True)
        s.text(x + 42, y + 1, '+', size=22)
        s.line(x + 62, y - 7, 300, y - 7, INK, 2)
        s.text((x + 362) / 2, y - 14, '1', size=22)
        x, y = x + 100, y + 76
    s.rect(212, 176, 90, 54, SAND, ORANGE, 2.5, 10)
    s.text(257, 212, 't', size=26, bold=True, italic=True)
    s.text(316, 208, t['hole'], at='start', size=15)
    s.text(330, 58, t['gives'], at='start', size=22, bold=True)
    s.text(334, 104, t['seven'], at='start', size=15)
    s.text(334, 130, t['two'], at='start', size=15)
    return s


def gear(s, x, y, r, teeth, colour, turn=0):
    pts = []
    for i in range(teeth):
        for part, radius in ((0, r - 4), (.25, r - 4), (.32, r + 4), (.68, r + 4), (.75, r - 4)):
            a = 2 * pi * (i + part) / teeth + turn
            pts.append((x + radius * cos(a), y + radius * sin(a)))
    s.poly(pts, colour, INK, 1, .5)
    s.dot(x, y, INK, 4)


def turns(t, num):
    s = Sheet(700, 330)
    k = 1.42
    gear(s, 150, 100, 67 * k * .9, 67, BRASS)
    gear(s, 150 + 96 * k * .9 + 1, 100, 29 * k * .9, 29, BLUE, pi / 29 + pi)
    s.text(330, 84, t['big'], at='start')
    s.text(330, 124, t['little'], at='start')
    x0, w = 30, 610
    s.rect(x0, 214, w, 24, BRASS, INK, opacity=.5)
    for i in range(1, 13):
        s.line(x0 + w * i / 13, 214, x0 + w * i / 13, 238, INK, 1)
    s.text(x0, 206, f"{t['turns']}: 13 · 67 = 871", at='start', size=15)
    rest = w * 870 / 871
    s.rect(x0, 258, rest, 24, BLUE, INK, opacity=.35)
    for i in range(1, 30):
        s.line(x0 + rest * i / 30, 258, x0 + rest * i / 30, 282, INK, 1)
    s.text(x0, 306, f"{t['turns2']}: 30 · 29 = 870", at='start', size=15)
    s.rect(x0 + rest, 258, 2.5, 24, ORANGE)
    s.text(x0 + w + 6, 306, t['one'], at='end', size=15)
    s.arrow(x0 + w + 24, 298, x0 + w + 5, 284, ORANGE, 2, head=8)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((eaten, bars, rule, hole, turns, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
