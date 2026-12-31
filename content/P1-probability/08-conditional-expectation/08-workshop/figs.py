"""The six pictures of the workshop of P1 Chapter 8: the places for a stop, two years of a tree, two cuts, the second year over the first, the last lengths, and two dice beside a cupboard."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import LAST, LONG, MOST, second

GREEN, WOOD, IRON, REED = '#5b8a3c', '#8f6a3d', '#3d4147', '#c79a3a'
PIPS = {1: '5', 2: '19', 3: '159', 4: '1379', 5: '13579', 6: '134679', 8: '12346789'}
TEXT = {
    'en': dict(n='baskets filled', score='score', iron='iron +3', reed='wicker -3', stop='stop here',
               soil='soil', luck='luck', year=['first year', 'second year'], same='the soil stays', new='the luck is thrown again', sum='harvest {}',
               hat=['slips 1 to 24', 'slips 1 to 15'], cut=['drawn: 15', 'drawn: 6'], last='the last piece', eaten='eaten', cm='{} cm',
               one='harvest of the first year', two='mean of the second year', again='the same again', guess='the best guess', fall='falls back', rise='gets better',
               length='length of the last piece (cm)', chance='chance', mean='mean 6.75', first='first die', other='second die', sums='number of pairs for each sum',
               titles=['The places at which an evening can stop, by the number of baskets and the score. Stops are marked at each place that has had an iron basket',
                       'A tree in two years. The soil die shows 4 in both years, the luck die shows 6 in the first year and 3 in the second',
                       'A cucumber of 24 centimetres is cut to 15 and then to 6, and beside each cut stands the hat with the slips',
                       'The mean of the second year is a line with half the slope. It meets the line for the same harvest at 7',
                       'The chances of the last lengths fall from about 16 percent at 1 to nearly 0 at 24. The mean stands at 6.75',
                       'The 36 pairs of two dice with their sums, the number of pairs for each sum from 2 to 12, and a locked cupboard with two dice in its door']),
    'vi': dict(n='số giỏ đã xếp', score='điểm', iron='đai sắt +3', reed='giỏ mây -3', stop='dừng ở đây',
               soil='đất', luck='hên xui', year=['năm thứ nhất', 'năm thứ hai'], same='đất giữ nguyên', new='hên xui thì tung lại', sum='{} giỏ',
               hat=['mảnh 1 đến 24', 'mảnh 1 đến 15'], cut=['bốc được 15', 'bốc được 6'], last='khúc cuối cùng', eaten='ăn mất', cm='{} cm',
               one='số giỏ năm thứ nhất', two='trung bình năm thứ hai', again='y như năm trước', guess='phỏng đoán tốt nhất', fall='tụt xuống', rise='khá lên',
               length='độ dài khúc cuối (cm)', chance='xác suất', mean='trung bình 6,75', first='con thứ nhất', other='con thứ hai', sums='số cặp cho mỗi tổng',
               titles=['Những chỗ một buổi tối có thể dừng, xếp theo số giỏ và điểm. Mọi chỗ đã có một giỏ đai sắt đều được đánh dấu dừng',
                       'Một cái cây trong hai năm. Con xúc xắc đất ra 4 ở cả hai năm, con hên xui ra 6 năm thứ nhất và ra 3 năm thứ hai',
                       'Quả dưa chuột 24 xăng-ti-mét được cắt còn 15 rồi còn 6, bên cạnh mỗi lần cắt là chiếc mũ đựng các mảnh giấy',
                       'Trung bình năm thứ hai là một đường thẳng dốc bằng một nửa. Đường ấy gặp đường y như năm trước tại 7',
                       'Xác suất của các độ dài cuối giảm từ khoảng 16 phần trăm ở 1 đến gần 0 ở 24. Trung bình đứng ở 6,75',
                       '36 cặp của hai con xúc xắc với tổng của chúng, số cặp cho mỗi tổng từ 2 đến 12, và một chiếc tủ khóa có hai con xúc xắc trên cánh cửa']),
}


def die(s, x, y, size, n, fill='#fffdf5'):
    """A die with n dots, its middle at (x, y). The places of the dots are numbered like the keys of a telephone."""
    s.rect(x - size / 2, y - size / 2, size, size, fill, INK, 1.8, r=size / 6)
    step = size * .27
    for key in PIPS[n]:
        k = int(key) - 1
        s.dot(x + (k % 3 - 1) * step, y + (k // 3 - 1) * step, INK, size * .085)


def places(t, num):
    s = Sheet(700, 370)
    at = lambda n, score: (110 + 100 * n, 172 - 9.2 * score)
    s.text(16, 24, t['score'], at='start')
    for score in range(-15, 16, 3):
        s.text(62, at(0, score)[1] + 5, f'{score:+d}' if score else '0', at='end', size=14)
    s.line(at(0, 0)[0], at(0, 0)[1], at(MOST, 0)[0] + 30, at(0, 0)[1], PALE, 3)
    for n in range(MOST):
        for iron in range(n + 1):
            x, y = at(n, 6 * iron - 3 * n)
            s.line(x, y, *at(n + 1, 6 * iron - 3 * n + 3), IRON, 2.6)
            s.line(x, y, *at(n + 1, 6 * iron - 3 * n - 3), REED, 2.6)
    for n in range(MOST + 1):
        s.text(at(n, 0)[0], 342, n, size=15)
        for iron in range(n + 1):
            x, y = at(n, 6 * iron - 3 * n)
            if n == MOST:
                s.rect(x - 8, y - 8, 16, 16, '#fffdf5', GREY, 2)
            elif iron:
                s.rect(x - 10, y - 10, 20, 20, ORANGE, INK, 1.5, r=3)
            else:
                s.dot(x, y, '#fffdf5', 10)
                s.ring(x, y, 10, colour=INK, width=2, dash='')
    s.text(at(2.5, 0)[0], 364, t['n'], size=15)
    s.line(96, 34, 130, 34, IRON, 3)
    s.text(138, 39, t['iron'], at='start', size=15)
    s.line(96, 58, 130, 58, REED, 3)
    s.text(138, 63, t['reed'], at='start', size=15)
    s.rect(104, 74, 18, 18, ORANGE, INK, 1.5, r=3)
    s.text(138, 88, t['stop'], at='start', size=15)
    return s


def years(t, num):
    s = Sheet(700, 270)
    for k, (luck, x) in enumerate(((6, 175), (3, 525))):
        s.text(x, 30, t['year'][k], bold=True, size=18)
        die(s, x - 62, 104, 74, 4, '#ecdcc0')
        die(s, x + 62, 104, 74, luck)
        s.text(x, 112, '+', bold=True, size=24)
        s.text(x - 62, 166, t['soil'])
        s.text(x + 62, 166, t['luck'])
        s.text(x, 204, t['sum'].format(4 + luck), bold=True, size=19)
    s.line(350, 20, 350, 210, GREY, 1.5, '6 5')
    s.text(350, 236, t['same'], '#7a4a2b', size=15)
    s.text(350, 258, t['new'], size=15)
    return s


def hat(s, x, y, word):
    s.poly([(x - 34, y), (x - 27, y - 40), (x + 27, y - 40), (x + 34, y)], '#e3c77f', '#7a4a2b', 1.8)
    s.rect(x - 58, y - 4, 116, 12, '#e3c77f', '#7a4a2b', 1.8, r=6)
    s.rect(x - 30, y - 13, 60, 8, '#8a3c2f', '#8a3c2f', 0)
    s.text(x, y + 32, word, size=15)


def cucumber(s, x, y, cm, rest, u):
    if rest:
        s.rect(x + cm * u, y - 17, rest * u, 34, '#eef3e2', GREY, 1.5, r=15)
        s.line(x + cm * u, y - 28, x + cm * u, y + 28, ORANGE, 2.5, '6 4')
    s.rect(x, y - 17, cm * u, 34, '#6f9f4a', '#34572a', 2, r=15)
    for k in range(1, cm):
        s.line(x + k * u, y + 9, x + k * u, y + 16, '#dfeccb', 1.3)


def cuts(t, num):
    s, x, u = Sheet(700, 326), 200, 19
    for k, (cm, rest) in enumerate(((24, 0), (15, 9), (6, 9))):
        y = 48 + 102 * k
        cucumber(s, x, y, cm, rest, u)
        s.text(x + cm * u / 2, y + 38, t['cm'].format(cm), bold=True)
        if rest:
            s.text(x + (cm + rest / 2) * u, y + 5, t['eaten'], size=15)
            s.text(x + cm * u, y - 34, t['cut'][k - 1], '#9a4d05', size=15)
    hat(s, 86, 100, t['hat'][0])
    hat(s, 86, 204, t['hat'][1])
    s.text(x + 6 * u / 2, 312, t['last'], size=15)
    return s


def back(t, num):
    s = Sheet(700, 400)
    at = lambda a, b: (70 + 37 * (a - 1), 340 - 27 * (b - 1))
    for v in range(2, 13):
        s.line(*at(1, v), *at(12.4, v), PALE, 1.2)
        s.line(*at(v, 1), *at(v, 12.3), PALE, 1.2)
        s.text(at(v, 1)[0], 360, v, size=15)
        s.text(60, at(1, v)[1] + 5, v, at='end', size=15)
    s.line(*at(1, 1), *at(12.4, 1), INK, 2)
    s.line(*at(1, 1), *at(1, 12.4), INK, 2)
    s.line(*at(2, 2), *at(12, 12), GREY, 2.4, '8 6')
    s.line(*at(2, 4.5), *at(12, 9.5), BLUE, 4)
    for v, colour in ((2, GREEN), (4, GREEN), (10, ORANGE), (12, ORANGE)):
        new, way = float(second(v)), 1 if second(v) > v else -1
        s.arrow(*at(v, v + .1 * way), *at(v, new - .3 * way), colour, 3)
    for v in range(2, 13):
        s.dot(*at(v, float(second(v))), BLUE, 6)
    s.text(at(1, 0)[0] + 230, 388, t['one'])
    s.text(16, 20, t['two'], at='start')
    x = at(12.4, 0)[0] + 10
    s.text(x, at(0, 12)[1] + 5, t['again'], '#6b675d', at='start', size=15)
    s.text(x, at(0, 9.5)[1] + 5, t['guess'], BLUE, at='start', bold=True, size=15)
    s.text(at(10, 0)[0] - 8, at(0, 10)[1] - 6, t['fall'], '#9a4d05', at='end', size=15)
    s.text(at(4, 0)[0] + 12, at(0, 4)[1] + 8, t['rise'], '#3f6a26', at='start', size=15)
    return s


def lengths(t, num):
    s = Sheet(700, 330)
    x0, y0, u, v = 80, 270, 24.5, 1450
    for p in (.05, .1, .15):
        s.line(x0, y0 - p * v, x0 + 24.6 * u, y0 - p * v, PALE, 1.5)
        s.text(x0 - 8, y0 - p * v + 5, num(p), at='end', size=15)
    for y, p in LAST.items():
        s.rect(x0 + (y - .85) * u, y0 - float(p) * v, .7 * u, float(p) * v, BLUE, BLUE, 0)
        if y in (1, 6, 12, 18, LONG):
            s.text(x0 + (y - .5) * u, y0 + 22, y, size=15)
    s.line(x0, y0, x0 + 24.6 * u, y0, INK, 2)
    s.line(x0 + 6.25 * u, 40, x0 + 6.25 * u, y0, ORANGE, 2.6, '7 5')
    s.text(x0 + 6.25 * u + 10, 52, t['mean'], '#9a4d05', at='start', bold=True)
    s.text(20, 22, t['chance'], at='start')
    s.text(x0 + 12.3 * u, 318, t['length'])
    return s


def cupboard(t, num):
    s = Sheet(700, 380)
    x0, y0, u = 62, 76, 31
    for a in range(1, 7):
        die(s, x0 + (a - .5) * u, y0 - 20, 22, a)
        die(s, x0 - 20, y0 + (a - .5) * u, 22, a)
        for b in range(1, 7):
            seven = a + b == 7
            s.rect(x0 + (a - 1) * u, y0 + (b - 1) * u, u, u, '#f3d9b8' if seven else '#fffdf5', GREY, 1)
            s.text(x0 + (a - .5) * u, y0 + (b - .5) * u + 5, a + b, size=15, bold=seven)
    s.text(x0 + 3 * u, 24, t['first'], size=15)
    s.text(14, y0 + 6 * u + 26, t['other'], at='start', size=15)
    bx, by, w = 286, 262, 18
    for total in range(2, 13):
        n = 6 - abs(total - 7)
        for k in range(n):
            s.rect(bx + (total - 2) * w + 1, by - (k + 1) * 28, w - 2, 26, ORANGE if total == 7 else BLUE, BLUE if total != 7 else ORANGE, 0, r=2)
        s.text(bx + (total - 1.5) * w, by + 20, total, size=14)
    s.text(bx + 5.5 * w, by + 48, t['sums'], size=15)
    s.rect(530, 60, 150, 270, WOOD, INK, 2.5, r=6)
    s.rect(518, 48, 174, 16, '#a67c49', INK, 2, r=4)
    s.rect(543, 78, 124, 220, '#a67c49', INK, 1.8, r=4)
    for x in (542, 652):
        s.rect(x, 330, 16, 18, WOOD, INK, 1.8)
    die(s, 575, 136, 42, 3)
    die(s, 635, 136, 42, 8)
    s.dot(605, 222, IRON, 9)
    s.rect(602.5, 222, 5, 17, IRON, IRON, 0)
    s.line(20, 348, 690, 348, GREY, 1.5)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((places, years, cuts, back, lengths, cupboard), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
