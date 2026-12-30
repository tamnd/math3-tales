"""The eight pictures of A1 4.1, drawn from the numbers in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ARROW, GLASSES, SHELF, TUESDAY, WEDNESDAY, add, lazy, times

TEXT = {
    'en': dict(
        things=['map', 'notebook', 'algebra', 'paints', 'music'], sure='surely a vector', unsure='?',
        adding='add', double='multiply by 2', first='first', second='second', sum='sum', parts=['Morning', 'Noon', 'Evening'], days=['to Tuesday', 'to Wednesday'],
        laws=['Law 2', 'Law 9', 'Law 10'], notes=['two orders, one end', 'twice the sum', '3 times = 1 time + 2 times'],
        shelf1='first shelf', shelf2='second shelf', floor='floor', right='steps to the right', up='steps up', half='½ of (1, 0)', whole='whole-number points',
        inn='goes in', out='comes out', times1='Oliver, times 1', lost='lost', laws8='law 8 says no', nine='nine laws say yes',
        strength='strength of the glass', zero='zero of this world', plus2='add the glass 2', smaller='makes smaller', larger='makes larger',
        keep0="0' changes nobody", keep1='0 changes nobody', so="so 0 = 0'",
        road=[('Five things', 'only one has arrows'), ('Add, multiply', 'what one does with it'), ('Ten laws', 'how it must behave'),
              ('Broken laws', 'what each one is for'), ('Odd worlds', 'zero is a job'), ('Proofs', 'true in all worlds')],
        titles=['A map, a notebook, a page of algebra, a box of paints, a sheet of music, and a magnifying glass',
                'Left: two arrows and their sum. Right: two changes of temperature and their sum',
                'Three drawings with arrows for the laws 2, 9 and 10',
                'Left: the sum of two arrows to the first shelf ends on the second shelf. Right: half of an arrow ends between the points',
                'The pair 3, 2 goes in and the pair 3, 0 comes out. Nine laws agree and law 8 does not',
                'A line with the numbers one quarter to 8, each twice as large as the one before',
                'Two members claim to be the zero, and their sum is both of them', 'Six steps from five things on a table to the proofs']),
    'vi': dict(
        things=['bản đồ', 'cuốn sổ', 'đại số', 'màu vẽ', 'bản nhạc'], sure='chắc chắn là vector', unsure='?',
        adding='cộng', double='nhân với 2', first='thứ nhất', second='thứ hai', sum='tổng', parts=['Sáng', 'Trưa', 'Tối'], days=['sang thứ ba', 'sang thứ tư'],
        laws=['Điều 2', 'Điều 9', 'Điều 10'], notes=['đổi thứ tự, cùng một đích', 'gấp đôi cả tổng', '3 lần = 1 lần + 2 lần'],
        shelf1='tầng thứ nhất', shelf2='tầng thứ hai', floor='sàn nhà', right='số bước sang phải', up='số bậc đi lên', half='½ của (1; 0)', whole='các điểm nguyên',
        inn='đi vào', out='đi ra', times1='Oliver nhân với 1', lost='bị mất', laws8='điều 8 không chịu', nine='chín điều đồng ý',
        strength='độ phóng to của kính', zero='vector-không', plus2='cộng thêm kính 2', smaller='làm nhỏ đi', larger='làm to lên',
        keep0="0' không làm ai đổi", keep1='0 không làm ai đổi', so="vậy 0 = 0'",
        road=[('Năm món đồ', 'một món có mũi tên'), ('Cộng và nhân', 'việc ta làm với chúng'), ('Mười điều luật', 'phải cư xử ra sao'),
              ('Khi luật bị phạm', 'mỗi điều để làm gì'), ('Thế giới lạ', 'vector-không là chức vụ'), ('Chứng minh', 'đúng cho mọi nơi')],
        titles=['Tấm bản đồ, cuốn sổ, trang đại số, hộp màu, bản nhạc và chiếc kính lúp',
                'Bên trái: hai mũi tên và tổng của chúng. Bên phải: hai mức thay đổi nhiệt độ và tổng của chúng',
                'Ba hình mũi tên cho các điều 2, 9 và 10',
                'Bên trái: tổng của hai mũi tên lên tầng thứ nhất lại lên đến tầng thứ hai. Bên phải: một nửa mũi tên rơi vào giữa các điểm',
                'Cặp số 3; 2 đi vào, cặp số 3; 0 đi ra. Chín điều đồng ý, điều 8 thì không',
                'Một trục có các số từ một phần tư đến 8, số sau gấp đôi số trước',
                'Hai vector cùng nhận là vector-không, tổng của chúng bằng cả hai', 'Sáu bước từ năm món đồ trên bàn đến chứng minh']),
}


def pair(num, v):
    comma = '; ' if num(.5) == '0,5' else ', '
    return '(' + comma.join(num(x) for x in v) + ')'


def paper(s, x, w=112, h=130, y=70):
    s.rect(x, y, w, h, SAND, INK, r=6)


def table(t, num):
    s = Sheet(700, 290)
    s.rect(10, 224, 680, 14, '#b58b5a', INK, r=3)
    xs = [22 + i * 134 for i in range(5)]
    for x, word in zip(xs, t['things'], strict=True):
        paper(s, x)
        s.text(x + 56, 264, word, bold=True)
    x = xs[0]
    s.path(f'M{x + 8} 175q20 -30 48 -14t48 -20', stroke=GREY)
    s.arrow(x + 18, 180, x + 48, 110, ORANGE)
    s.arrow(x + 48, 110, x + 96, 92, ORANGE)
    x = xs[1]
    for i, row in enumerate((TUESDAY, WEDNESDAY, add(TUESDAY, WEDNESDAY))):
        for j, v in enumerate(row):
            s.text(x + 24 + 32 * j, 104 + 32 * i, num(v, sign=True))
        s.line(x + 8, 112 + 32 * i, x + 104, 112 + 32 * i, GREY, 1)
    x = xs[2]
    for i, words in enumerate(('1 + 2x', f'3 {num(-1)[0]} x', '4 + x')):
        s.text(x + 56, 104 + 32 * i, words, italic=True, size=18)
    x = xs[3]
    for i, c in enumerate(('#b3372f', '#2a6fbb', '#6b3f8f', '#d9a21b', '#2f8f5b', '#ffffff')):
        s.dot(x + 30 + 52 * (i % 2), 96 + 38 * (i // 2), c, 13)
        s.ring(x + 30 + 52 * (i % 2), 96 + 38 * (i // 2), 13, colour=INK, dash='')
    x = xs[4]
    for i in range(5):
        s.line(x + 8, 104 + 13 * i, x + 104, 104 + 13 * i, GREY, 1.2)
    for a, b in ((24, 143), (48, 130), (72, 136), (92, 117)):
        s.dot(x + a, b, INK, 6)
        s.line(x + a + 5, b, x + a + 5, b - 34, INK, 2)
    s.text(xs[0] + 56, 56, t['sure'], size=15)
    for x in xs[1:]:
        s.text(x + 56, 58, t['unsure'], size=26, bold=True)
    s.path('M350 212l22 -14', stroke=INK, width=7)
    s.add(f'<circle cx="390" cy="186" r="21" fill="#cfe3f5" fill-opacity="0.6" stroke="{INK}" stroke-width="4"/>')
    return s


def two_things(t, num):
    s = Sheet(700, 420)
    # arrows
    a, b, c = (60, 180), (150, 140), (220, 60)
    s.text(150, 28, t['adding'], bold=True, size=17)
    s.arrow(*a, *b, BLUE)
    s.arrow(*b, *c, ORANGE)
    s.arrow(*a, *c, INK, 3)
    s.text(124, 186, t['first'], size=15)
    s.text(200, 122, t['second'], at='start', size=15)
    s.text(118, 98, t['sum'], size=15, at='end')
    s.text(150, 258, t['double'], bold=True, size=17)
    s.arrow(40, 360, 115, 315, BLUE)
    s.arrow(130, 386, 280, 296, INK, 3)
    s.line(338, 20, 338, 400, PALE, 2)
    # changes
    unit, y1, y2 = 17, 148, 346
    three = add(TUESDAY, WEDNESDAY)
    s.text(530, 28, t['adding'], bold=True, size=17)
    s.text(530, 258, t['double'], bold=True, size=17)
    for y, rows in ((y1, ((TUESDAY, BLUE), (WEDNESDAY, ORANGE), (three, INK))), (y2, ((TUESDAY, BLUE), (times(2, TUESDAY), INK)))):
        s.line(380, y, 690, y, GREY, 1.5)
        s.text(374, y + 5, '0', GREY, at='end', size=14)
        for j in range(3):
            middle = 430 + 104 * j
            for k, (row, colour) in enumerate(rows):
                x = middle + (k - (len(rows) - 1) / 2) * 27
                v = row[j]
                s.rect(x - 9, y - max(v, 0) * unit, 18, max(abs(v) * unit, 2), colour, r=2)
                s.text(x, y - max(v, 0) * unit - 6 if v >= 0 else y - v * unit + 17, num(v, sign=True), size=14)
    for x, colour, word in ((372, BLUE, t['days'][0]), (490, ORANGE, t['days'][1]), (612, INK, t['sum'])):
        s.rect(x, 46, 13, 13, colour, r=2)
        s.text(x + 19, 58, word, at='start', size=14)
    for y in (216, 412):
        for j, word in enumerate(t['parts']):
            s.text(430 + 104 * j, y, word, GREY, size=14)
    return s


def three_laws(t, num):
    s = Sheet(700, 290)
    s.text(116, 28, t['laws'][0], bold=True, size=17)
    o, u, v = (30, 210), (110, -40), (60, -110)
    end = (o[0] + u[0] + v[0], o[1] + u[1] + v[1])
    for one, c1, c2, w1, w2, p1, p2 in ((u, BLUE, ORANGE, 'u', 'v', (90, 212), (182, 122)), (v, ORANGE, BLUE, 'v', 'u', (44, 142), (134, 62))):
        mid = (o[0] + one[0], o[1] + one[1])
        s.arrow(*o, *mid, c1)
        s.arrow(*mid, *end, c2)
        s.text(*p1, w1, bold=True)
        s.text(*p2, w2, bold=True)
    s.arrow(*o, *end, INK, 3)
    s.text(116, 262, t['notes'][0], size=15)
    s.text(350, 28, t['laws'][1], bold=True, size=17)
    o, u, v = (262, 215), (44, -10), (32, -62)
    m, e = (o[0] + 2 * u[0], o[1] + 2 * u[1]), (o[0] + 2 * (u[0] + v[0]), o[1] + 2 * (u[1] + v[1]))
    s.arrow(*o, *m, BLUE)
    s.arrow(*m, *e, ORANGE)
    s.arrow(*o, *e, INK, 3)
    a, b = (o[0] + u[0], o[1] + u[1]), (o[0] + u[0] + v[0], o[1] + u[1] + v[1])
    s.arrow(*a, *b, ORANGE, 2, '5 4')
    s.dot(*b, INK, 5)
    s.text(334, 222, '2u', bold=True)
    s.text(282, 229, 'u', size=14)
    s.text(b[0] - 10, b[1] + 1, 'u + v', at='end', size=14)
    s.text(a[0] + 21, a[1] - 18, 'v', at='start', size=14)
    s.text(396, 142, '2v', bold=True)
    s.text(334, 100, '2(u + v)', bold=True, at='end')
    s.text(350, 262, t['notes'][1], size=15)
    s.text(584, 28, t['laws'][2], bold=True, size=17)
    x, w = 480, 66
    s.arrow(x, 100, x + 3 * w, 100, INK, 3)
    s.text(x + 1.5 * w, 86, '(1 + 2)v', bold=True)
    s.arrow(x, 170, x + w, 170, BLUE)
    s.arrow(x + w, 170, x + 3 * w, 170, ORANGE)
    s.text(x + w / 2, 194, '1v', bold=True)
    s.text(x + 2 * w, 194, '2v', bold=True)
    for k in (0, 3):
        s.line(x + k * w, 74, x + k * w, 206, GREY, 1.2, '4 4')
    s.text(584, 262, t['notes'][2], size=15)
    return s


def failures(t, num):
    s = Sheet(700, 330)
    p = s.plane(60, 260, 74, (0, 3), (0, 2), grid=False)
    s.line(*p(0, 0), *p(3.2, 0), '#b58b5a', 5)
    for y, word in ((1, t['shelf1']), (2, t['shelf2'])):
        s.line(*p(0, y), *p(3.2, y), '#b58b5a', 5)
        s.text(p(3.2 if y == 1 else 0, y)[0] + (8 if y == 2 else 0), p(0, y)[1] - 10, word, at='end' if y == 1 else 'start', size=15)
    s.text(p(3.2, 0)[0], 252, t['floor'], at='end', size=15)
    s.text(p(1.6, 0)[0], 308, t['right'], size=15)
    s.text(20, 60, t['up'], at='start', size=15)
    (a, b), total = SHELF, add(*SHELF)
    s.arrow(*p(0, 0), *p(*a), BLUE)
    s.arrow(*p(0, 0), *p(*b), BLUE)
    s.arrow(*p(*b), *p(*total), GREY, 2, '6 5')
    s.arrow(*p(0, 0), *p(*total), ORANGE, 3)
    s.text(p(*b)[0] - 2, p(*b)[1] - 10, pair(num, b), size=14, at='end')
    s.text(p(*a)[0] + 14, p(*a)[1] + 24, pair(num, a), size=14, at='start')
    s.text(p(*total)[0], p(*total)[1] - 12, pair(num, total), size=15, bold=True)
    s.line(352, 20, 352, 310, PALE, 2)
    q = s.plane(420, 230, 100, (0, 2), (0, 1), grid=False, numbers=False)
    for i in range(3):
        for j in range(2):
            s.dot(*q(i, j), BLUE, 7)
    s.arrow(*q(0, 0), *q(1, 0), BLUE, 3)
    s.arrow(*q(0, 0), *q(.5, 0), ORANGE, 5, head=16)
    s.text(q(.5, 0)[0], 262, t['half'], bold=True)
    s.text(q(1, 0)[0] + 6, 215, pair(num, (1, 0)), size=15, at='start')
    s.text(520, 100, t['whole'], size=15)
    return s


def court(t, num):
    s = Sheet(700, 270)
    out = lazy(1, ARROW)
    for x, v, word in ((30, ARROW, t['inn']), (300, out, t['out'])):
        s.text(x + 65, 30, word, bold=True)
        s.rect(x, 44, 130, 170, SAND, INK, r=8)
        for k, value in enumerate(v):
            lost = value != ARROW[k]
            s.cell(x + 30, 60 + 74 * k, 70, 62, num(value), ORANGE if lost else BLUE, .3 if lost else .2, bold=True)
        if v is out:
            s.text(x + 65, 240, f"{num(ARROW[1])}: {t['lost']}", size=15)
    s.arrow(168, 130, 292, 130, INK, 3)
    s.text(230, 112, t['times1'], size=14)
    for k in range(10):
        x, y = 478 + 42 * (k % 5), 92 + 66 * (k // 5)
        bad = k == 7
        s.rect(x - 18, y - 26, 36, 46, ORANGE if bad else BLUE, INK if bad else None, 3, 6, .35 if bad else .15)
        s.text(x, y + 1, k + 1, bold=True)
        s.text(x, y + 17, '✗' if bad else '✓', size=14)
    s.text(562, 50, t['nine'], size=15)
    s.text(562, 208, t['laws8'], size=15, bold=True)
    return s


def glasses(t, num):
    s = Sheet(700, 300)
    y, x0, step = 170, 120, 96
    values = [2.0 ** k for k in range(-2, 4)]
    s.arrow(50, y, 668, y, INK, 2)
    s.text(350, 284, t['strength'], size=15)
    for k, v in enumerate(values):
        x = x0 + step * k
        r = 9 + 5 * (k + .5)
        s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{ORANGE if v == 1 else BLUE}" fill-opacity="0.25" stroke="{INK}" stroke-width="2"/>')
        s.text(x, y + 62, {.25: '¼', .5: '½'}.get(v, num(v)), bold=True, size=18)
        if k + 1 < len(values):
            s.path(f'M{x + 6} {y - r - 6}Q{x + step / 2} {y - 82} {x + step - 10} {y - r - 18}', stroke=GREY, width=1.8)
            s.arrow(x + step - 14, y - r - 21, x + step - 7, y - r - 14, GREY, 1.8, head=9)
    s.text(x0 + step * 2.5, 60, f"{t['plus2']} (× 2)", size=15)
    s.text(x0 + step * 2, y + 84, t['zero'], size=15, bold=True)
    s.text(x0 + step * .5, y + 84, t['smaller'], size=14)
    s.text(x0 + step * 4, y + 84, t['larger'], size=14)
    assert GLASSES[0] * .5 == 1
    return s


def two_zeros(t, num):
    s = Sheet(700, 230)
    s.cell(290, 26, 120, 56, "0 + 0'", SAND, 1, bold=True)
    for x, word, reason, colour in ((90, '0', t['keep0'], BLUE), (490, "0'", t['keep1'], ORANGE)):
        s.cell(x, 140, 120, 56, word, colour, .25, bold=True)
        s.text(x + 60 + (-34 if x < 300 else 34), 98, reason, size=15)
    s.arrow(284, 72, 214, 140, INK)
    s.arrow(416, 72, 486, 140, INK)
    s.line(214, 162, 484, 162, INK, 2)
    s.line(214, 172, 484, 172, INK, 2)
    s.text(350, 206, t['so'], bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = [table, two_things, three_laws, failures, court, glasses, two_zeros, road]
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
