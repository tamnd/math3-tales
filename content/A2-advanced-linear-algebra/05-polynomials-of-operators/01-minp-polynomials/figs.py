"""The eight pictures of A2 5.1: cards, divisions, a clock with five hours."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import AT_ONE, AT_TWO, PLUS_ONE, ROOTS, SILENT_CARD, value

TEXT = {
    'en': dict(
        push='the push itself', one='after 1 beat', two='after 2 beats', times='times', add='added up', card='the card',
        list='list of coefficients', at='value at hour {}', zero='0', q='17 = 3 · 5 + 2', whole='whole', minus='x times (x² − 1)', left='left', deg='degree {}',
        a='larger', b='smaller', rem='remainder', stop='nothing is left, so x − 1 is the largest common piece',
        x='x', y='value', r2='remainder by x − 2', r1='no remainder by x − 1',
        clock='x² + 1 at each hour', root='root', q_field='over the fractions', c_field='on the clock with five hours', same='the same as (x + 2)(x + 3)',
        road=[('A list', 'values do not decide'), ('Division', 'highest power goes'), ('Common piece', 'pairs get smaller'), ('Root', 'value 0 at c'),
              ('Last pieces', 'the field decides')],
        titles=['A card with the recipe 3 + 2x + x² and three lines: 3 times the push, 2 times the dials after one beat, once after two beats',
                'Two cards for the clock with two hours: x² + x with the list 0, 1, 1 and the card 0 with the list 0, 0, 0. All values are 0',
                '17 cut into three fives and a two, and below it x³ − 1 minus x times x² − 1 in four columns, which leaves x − 1',
                'Three pairs of recipes one below the other. The remainder of each pair goes into the next one',
                'The curve of x³ − 1 with the height 7 at x = 2 and the height 0 at x = 1',
                'A clock with the hours 0 to 4. Outside the hours stand 1, 2, 0, 0 and 2',
                'The recipe x⁴ − 1 with three pieces over the fractions and with four pieces on the clock with five hours',
                'Five boxes: a list, division, common piece, root, last pieces']),
    'vi': dict(
        push='chính cú đẩy', one='sau 1 nhịp', two='sau 2 nhịp', times='lần', add='cộng lại', card='tấm thẻ',
        list='danh sách hệ số', at='giá trị tại giờ {}', zero='0', q='17 = 3 · 5 + 2', whole='đem chia', minus='x lần (x² − 1)', left='còn lại', deg='bậc {}',
        a='lớn hơn', b='nhỏ hơn', rem='phần dư', stop='không còn dư, vậy mảnh chung lớn nhất là x − 1',
        x='x', y='giá trị', r2='phần dư khi chia cho x − 2', r1='chia cho x − 1 thì hết',
        clock='x² + 1 tại từng giờ', root='nghiệm', q_field='trên các phân số', c_field='trên đồng hồ năm giờ', same='cũng là (x + 2)(x + 3)',
        road=[('Danh sách', 'không xét giá trị'), ('Phép chia', 'bỏ lũy thừa cao nhất'), ('Mảnh chung', 'cặp thẻ nhỏ dần'), ('Nghiệm', 'giá trị tại c bằng 0'),
              ('Mảnh cuối cùng', 'tùy theo trường')],
        titles=['Tấm thẻ ghi công thức 3 + 2x + x² và ba dòng: 3 lần cú đẩy, 2 lần số trên mặt số sau một nhịp, 1 lần sau hai nhịp',
                'Hai tấm thẻ cho đồng hồ hai giờ: x² + x với danh sách 0, 1, 1 và tấm 0 với danh sách 0, 0, 0. Mọi giá trị đều là 0',
                'Số 17 cắt thành ba đoạn 5 và một đoạn 2, bên dưới là x³ − 1 bớt đi x lần x² − 1 theo bốn cột, còn lại x − 1',
                'Ba cặp công thức xếp từ trên xuống. Phần dư của mỗi cặp bước sang cặp sau',
                'Đường cong của x³ − 1, cao 7 tại x = 2 và bằng 0 tại x = 1',
                'Đồng hồ có các giờ từ 0 đến 4. Bên ngoài các giờ ghi 1, 2, 0, 0 và 2',
                'Công thức x⁴ − 1 có ba mảnh trên các phân số và bốn mảnh trên đồng hồ năm giờ',
                'Năm ô: danh sách, phép chia, mảnh chung, nghiệm, mảnh cuối cùng']),
}


def card(s, x, y, w, h, words, colour=BLUE, size=20, dash=False):
    s.rect(x, y, w, h, fill=SAND, stroke=colour, width=2, r=8)
    s.text(x + w / 2, y + h / 2 + size * .36, words, size=size, bold=True)


def recipe(t, num):
    s = Sheet(700, 270)
    card(s, 30, 95, 170, 80, '3 + 2x + x²', size=22)
    s.text(115, 82, t['card'], '#666', size=15)
    for i, (k, x, word) in enumerate(((3, '1', t['push']), (2, 'x', t['one']), (1, 'x²', t['two']))):
        y = 30 + i * 74
        s.arrow(206, 135, 262, y + 28, GREY, 2)
        s.cell(270, y, 56, 56, k, ORANGE, .3)
        s.text(358, y + 34, t['times'], size=16)
        s.cell(390, y, 56, 56, x, BLUE, .15)
        s.text(460, y + 34, word, at='start', size=17)
    s.line(612, 34, 612, 234, INK, 2)
    s.text(652, 139, t['add'], size=15)
    return s


def two_cards(t, num):
    s = Sheet(700, 250)
    for x, words, row in ((40, 'x² + x', [0, 1, 1]), (380, '0', [0, 0, 0])):
        card(s, x, 24, 280, 58, words, size=22)
        for hour in range(2):
            y = 112 + 28 * hour
            s.text(x + 6, y, t['at'].format(hour) + ':', at='start', size=16)
            s.text(x + 200, y, SILENT_CARD[hour], size=17, bold=True)
        s.text(x + 6, 206, t['list'] + ':', at='start', size=15)
        for j, v in enumerate(row):
            s.cell(x + 160 + 42 * j, 182, 37, 37, v, ORANGE if v else PALE, .45 if v else .8)
        for j, v in enumerate(('1', 'x', 'x²')):
            s.text(x + 178.5 + 42 * j, 239, v, '#666', size=14)
    return s


def division(t, num):
    s, u = Sheet(700, 380), 32
    for at, long in ((0, 5), (5, 5), (10, 5), (15, 2)):
        s.cell(78 + at * u, 40, long * u - 4, 40, long, ORANGE if long == 2 else BLUE, .4 if long == 2 else .18)
    s.text(350, 24, t['q'], size=17, bold=True)
    x0, y0 = 250, 146
    for j, v in enumerate(('x³', 'x²', 'x', '1')):
        s.text(x0 + 88 * j + 40, y0 - 10, v, '#666', size=16)
    rows = (([1, 0, 0, -1], t['whole'], BLUE), ([1, 0, -1, 0], t['minus'], GREY), ([0, 0, 1, -1], t['left'], ORANGE))
    for i, (row, word, colour) in enumerate(rows):
        y = y0 + i * 62 + (14 if i == 2 else 0)
        s.text(x0 - 18, y + 30, word, at='end', size=16)
        for j, v in enumerate(row):
            hide = i == 2 and j < 2
            s.cell(x0 + 88 * j, y, 80, 46, num(v), PALE if hide else colour, .6 if hide else .2)
        s.text(x0 + 378, y + 30, t['deg'].format((3, 3, 1)[i]), at='start', size=16)
    s.line(x0, y0 + 117, x0 + 344, y0 + 117, INK, 2)
    s.text(x0 - 12, y0 + 92 - 30, '−', at='end', size=20, bold=True)
    return s


def ladder(t, num):
    s = Sheet(700, 330)
    s.text(175, 24, t['a'], '#666', size=15)
    s.text(405, 24, t['b'], '#666', size=15)
    pairs = (('x³ − 1', 'x² − 1', 'x − 1'), ('x² − 1', 'x − 1', '0'), ('x − 1', '0', None))
    for i, (a, b, r) in enumerate(pairs):
        y = 38 + 90 * i
        card(s, 90, y, 170, 48, a, size=20)
        card(s, 320, y, 170, 48, b, ORANGE if b == 'x − 1' else BLUE, size=20)
        if r:
            s.arrow(330, y + 52, 250, y + 84, GREY, 2)
            s.text(600, y + 14, t['rem'], '#666', size=14)
            s.text(600, y + 38, r, ORANGE, size=20, bold=True)
            s.arrow(570, y + 46, 490, y + 88, ORANGE, 2)
    s.text(350, 304, t['stop'], size=16, bold=True)
    return s


def curve(t, num):
    s = Sheet(700, 445)
    p = s.plane(150, 345, 130, xs=(-1, 3), ys=(-2, 8), unit_y=36, step=1, names=(t['x'], t['y']), grid=False, num=lambda v: '' if v == -1 else num(v))
    s.text(p(-1, 0)[0], p(-1, 0)[1] + 20, num(-1), GREY, size=14)
    s.text(p(0, -1)[0] + 12, p(0, -1)[1] + 12, num(-1), GREY, at='start', size=14)
    s.line(*p(0, AT_TWO), *p(2, AT_TWO), GREY, 1, '4 4')
    s.curve([p(k / 40, value([-1, 0, 0, 1], k / 40)) for k in range(-40, 83)], BLUE, 3)
    s.line(*p(2, 0), *p(2, AT_TWO), ORANGE, 3)
    s.dot(*p(2, AT_TWO))
    s.dot(*p(1, AT_ONE))
    s.text(p(2, 0)[0] + 14, p(2, 4)[1], AT_TWO, ORANGE, at='start', size=22, bold=True)
    s.text(p(2, 0)[0] + 38, p(2, 4)[1] - 1, t['r2'], at='start', size=15)
    s.text(p(1, 0)[0] + 14, p(1, -1)[1] + 5, t['r1'], at='start', size=15)
    return s


def clock(t, num):
    s, cx, cy = Sheet(700, 330), 350, 172
    s.ring(cx, cy, 92, colour=INK, width=3, dash='')
    for c in range(5):
        a = -pi / 2 + 2 * pi * c / 5
        s.dot(cx + 92 * cos(a), cy + 92 * sin(a), INK, 15, c)
        x, y = cx + 137 * cos(a), cy + 137 * sin(a)
        s.cell(x - 17, y - 17, 34, 34, PLUS_ONE[c], ORANGE if c in ROOTS else PALE, .55 if c in ROOTS else .8)
    s.text(cx, cy + 6, t['clock'], size=14)
    for c, x, at in ((2, 482, 'start'), (3, 218, 'end')):
        s.text(x, 288, f"{t['root']}: {c}", ORANGE, at=at, size=17, bold=True)
    return s


def trees(t, num):
    s = Sheet(700, 270)
    for x, name, parts in ((15, t['q_field'], ('x − 1', 'x + 1', 'x² + 1')), (360, t['c_field'], ('x − 1', 'x − 4', 'x − 2', 'x − 3'))):
        s.text(x + 162, 24, name, size=16, bold=True)
        card(s, x + 92, 40, 140, 46, 'x⁴ − 1', size=19)
        w = 325 / len(parts)
        for i, part in enumerate(parts):
            cx = x + w * i + w / 2
            new = part in ('x² + 1', 'x − 2', 'x − 3')
            s.line(x + 162, 88, cx, 150, GREY, 2)
            card(s, cx - w / 2 + 5, 152, w - 10, 46, part, ORANGE if new else BLUE, size=17)
    s.text(360 + 162 + 81, 226, t['same'], ORANGE, size=15)
    return s


def way(t, num):
    s = Sheet(700, 250)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, picture in enumerate((recipe, two_cards, division, ladder, curve, clock, trees, way)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


if __name__ == '__main__':
    both(draw, TEXT)
