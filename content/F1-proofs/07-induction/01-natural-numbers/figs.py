"""The pictures of tale 7.1."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import CAT, START

LIGHT = '#f2c14e'
TEXT = {
    'en': dict(book='40 lamps burn', dark='41: still dark', this='this step', next='the next step', if_='If this lamp burns,', then='it lights the next one.', arm='the brass arm', wick='wick',
               e3='third evening: nobody lit lamp 0', e4='fourth evening: Euclid sits on the arm of lamp 9', e5='fifth evening: both things are there', more='and so on',
               use='we may use, if lamp k burns', need='we need for lamp k + 1', k1='k + 1', dbl='doubled', two='k + 2', rest='another k',
               n='n', have='sweets', prom='2n', lit='lit by hand', broken='broken', first='first staircase', second='second staircase', never='no arm leads here',
               a='The base case', a1='Lamp 0 burns.', b='The inductive step', b1='If one burns, so does the next.', c='The whole numbers', c1='Each is reached from 0.', d='Every lamp burns.', d1='The sentence is true for all n.',
               t1='Oliver stands on step 40 with his book, lamp 41 is dark', t2='The drawing of a lamp whose arm lights the lamp on the next step', t3='Three rows of lamps for three evenings', t4='Bars that show the step of the doubling proof',
               t5='Lamps 0 to 6 for the claim that 2 to the n is more than 2n', t6='Two staircases, and only the first one is lit', t7='Three boxes that carry the result'),
    'vi': dict(book='40 đèn đang cháy', dark='41: vẫn tối', this='bậc này', next='bậc kế', if_='Nếu ngọn này cháy', then='thì ngọn kế được thắp.', arm='cánh tay đồng', wick='bấc',
               e3='tối thứ ba: chưa ai thắp đèn số 0', e4='tối thứ tư: Euclid ngồi trên cánh tay của đèn số 9', e5='tối thứ năm: có đủ cả hai điều', more='cứ thế mãi',
               use='điều được dùng, nếu đèn số k cháy', need='điều phải có cho đèn số k + 1', k1='k + 1', dbl='gấp đôi', two='k + 2', rest='thêm k nữa',
               n='n', have='số kẹo', prom='2n', lit='thắp bằng tay', broken='gãy', first='cầu thang thứ nhất', second='cầu thang thứ hai', never='không cánh tay nào sang đây',
               a='Bước cơ sở', a1='Đèn số 0 cháy.', b='Bước quy nạp', b1='Ngọn này thắp ngọn kế.', c='Các số tự nhiên', c1='Số nào cũng đến được từ 0.', d='Mọi ngọn đèn đều cháy.', d1='Câu nói đúng với mọi n.',
               t1='Oliver đứng ở bậc 40 với cuốn sổ, đèn số 41 vẫn tối', t2='Bản vẽ một ngọn đèn có cánh tay thắp ngọn đèn ở bậc kế', t3='Ba dãy đèn ứng với ba buổi tối', t4='Các thanh cho thấy bước quy nạp của phép gấp đôi',
               t5='Các đèn từ 0 đến 6 với câu: 2 mũ n lớn hơn 2n', t6='Hai cầu thang, chỉ cầu thang thứ nhất có ánh sáng', t7='Ba ô đỡ lấy kết luận'),
}


def lamp(s, x, y, on, k=1.0):
    """A lamp whose post stands at (x, y)."""
    s.line(x, y, x, y - 30 * k, INK, 3 * k)
    if on:
        s.dot(x, y - 43 * k, LIGHT, 21 * k)
        s.body[-1] = s.body[-1].replace('/>', ' fill-opacity="0.45"/>')
    s.rect(x - 8 * k, y - 54 * k, 16 * k, 23 * k, LIGHT if on else '#d5d5d5', INK, 1.6, r=2)
    s.poly([(x - 10 * k, y - 54 * k), (x + 10 * k, y - 54 * k), (x, y - 64 * k)], INK)
    if on:
        s.path(f'M{x} {y - 34 * k}q{-5 * k} {-6 * k} 0 {-14 * k}q{5 * k} {8 * k} 0 {14 * k}z', fill=ORANGE)


def arm(s, x1, y1, x2, y2, k=1.0, colour=ORANGE, up=26):
    """The arm from the lamp at (x1, y1) over to the lamp at (x2, y2)."""
    a, b, c, d = x1 + 9 * k, y1 - 58 * k, x2 - 4 * k, y2 - 66 * k
    s.path(f'M{a:.1f} {b:.1f}C{a + (c - a) * .3:.1f} {min(b, d) - up * k:.1f} {c - (c - a) * .2:.1f} {min(b, d) - up * k:.1f} {c:.1f} {d:.1f}', stroke=colour, width=3)


def stairs(s, x, y, n, w, h, base):
    """n steps to the right and upwards; the top of step i is y - i*h."""
    pts = [(x, base)]
    for i in range(n):
        pts += [(x + i * w, y - i * h), (x + (i + 1) * w, y - i * h)]
    s.poly(pts + [(x + n * w, base)], SAND, INK, 1.6)


def draw(lang, t, num):
    s = Sheet(700, 330)
    w, h, x0, y0 = 112, 26, 14, 285
    stairs(s, x0, y0, 6, w, h, 315)
    for i in range(6):
        n, x, y = 37 + i, x0 + i * w + 84, y0 - i * h
        lamp(s, x, y, n <= 40)
        s.text(x0 + i * w + 26, y + 20, n, bold=True)
    s.add(kit.person('oliver', x0 + 3 * w + 38, y0 - 3 * h, .95, 1, 20))
    s.rect(424, 106, 26, 18, '#fff', INK, 1.5, r=2)
    s.line(437, 106, 437, 124, INK, 1.2)
    s.rect(196, 30, 158, 38, '#fff', INK, 1.5, r=6)
    s.text(275, 55, t['book'], bold=True)
    s.line(330, 68, 372, 100, INK, 1.5)
    s.text(x0 + 4 * w + 60, 62, t['dark'], size=15)
    s.save('01', lang, t['t1'])

    s = Sheet(700, 300)
    s.rect(60, 14, 580, 272, '#fbfaf5', GREY, 1.5, r=6)
    s.poly([(110, 262), (110, 236), (330, 236), (330, 196), (590, 196), (590, 262)], SAND, INK, 1.6)
    lamp(s, 230, 236, True, 1.7)
    lamp(s, 450, 196, True, 1.7)
    arm(s, 230, 236, 450, 196, 1.7, ORANGE, 14)
    s.text(340, 60, t['arm'], size=15)
    s.text(176, 256, t['this'], bold=True)
    s.text(510, 224, t['next'], bold=True)
    s.text(76, 44, t['if_'], at='start', italic=True)
    s.text(624, 44, t['then'], at='end', italic=True)
    s.save('02', lang, t['t2'])

    s = Sheet(700, 392)
    for row, (words, lit, stop) in enumerate(((t['e3'], False, 99), (t['e4'], True, CAT), (t['e5'], True, 99))):
        y = 112 + 126 * row
        s.text(14, y - 82, words, at='start', bold=True, size=15)
        s.line(14, y, 640, y, INK, 2)
        for n in range(13):
            x = 34 + 48 * n
            on = lit and n <= stop
            lamp(s, x, y, on, .8)
            s.text(x, y + 19, n, size=14)
            if n < 12:
                arm(s, x, y, x + 48, y, .8, GREY if n == stop else (ORANGE if on else GREY), 12)
        if stop == CAT:
            s.add(kit.cat(34 + 48 * CAT + 24, y - 54, .42))
        s.arrow(636, y - 34, 660, y - 34, GREY, 2)
        s.text(664, y - 29, '...', at='start')
    s.save('03', lang, t['t3'])

    s = Sheet(700, 268)
    u = 56
    k = 3
    for y, parts in ((40, [(k + 1, t['k1'], BLUE)]), (110, [(k + 1, t['k1'], BLUE), (k + 1, t['k1'], BLUE)]), (196, [(k + 2, t['two'], ORANGE), (k, t['rest'], GREY)])):
        x = 130
        for size, words, c in parts:
            s.cell(x, y, size * u - 4, 34, words, c, .3)
            x += size * u
    s.text(130, 28, t['use'], at='start', size=15)
    s.text(130, 184, t['need'], at='start', size=15)
    s.arrow(100, 58, 100, 126, INK, 2)
    s.text(88, 98, t['dbl'], at='end', size=15)
    s.line(130 + 5 * u - 2, 176, 130 + 5 * u - 2, 246, INK, 1.5, '5 5')
    s.save('04', lang, t['t4'])

    s = Sheet(700, 262)
    s.line(110, 140, 640, 140, INK, 2)
    for n in range(7):
        x = 150 + 72 * n
        lamp(s, x, 140, 2 ** n > 2 * n, .95)
        s.text(x, 166, n, bold=True)
        s.text(x, 196, 2 ** n)
        s.text(x, 226, 2 * n)
        if n < 6 and n >= START:
            arm(s, x, 140, x + 72, 140, .95, ORANGE, 12)
        elif n == 0:
            s.path(f'M{x + 9} 85C{x + 16} 70 {x + 22} 64 {x + 30} 63', stroke=INK, width=3)
            s.path(f'M{x + 38} 74C{x + 50} 78 {x + 58} 84 {x + 62} 92', stroke=INK, width=3)
            s.text(x + 36, 44, t['broken'], size=15)
        elif n < 6:
            arm(s, x, 140, x + 72, 140, .95, '#c9c9c9', 12)
    for y, words in ((166, t['n']), (196, t['have']), (226, t['prom'])):
        s.text(96, y, words, at='end', size=15)
    s.text(150 + 72 * START, 40, t['lit'], size=15)
    s.arrow(150 + 72 * START, 46, 150 + 72 * START, 72, INK, 1.8, head=8)
    s.save('05', lang, t['t5'])

    s = Sheet(700, 330)
    for x, y, on, names in ((30, 300, True, [str(i) for i in range(6)]), (390, 158, False, ['½', '1½', '2½', '3½'])):
        n = len(names)
        w = 52 if on else 74
        stairs(s, x, y, n, w, 20, y + 20)
        for i, name in enumerate(names):
            lamp(s, x + (i + .62) * w, y - 20 * i, on, .75)
            s.text(x + (i + .22) * w, y - 20 * i + 17, name, size=14)
            if i + 1 < n:
                arm(s, x + (i + .62) * w, y - 20 * i, x + (i + 1.62) * w, y - 20 * i - 20, .75, ORANGE if on else GREY, 10)
    s.text(356, 304, t['first'], at='start', bold=True)
    s.text(390, 202, t['second'], at='start', bold=True)
    s.text(390, 224, t['never'], at='start', size=15)
    s.save('06', lang, t['t6'])

    s = Sheet(700, 250)
    for i, (a, b) in enumerate(((t['a'], t['a1']), (t['b'], t['b1']), (t['c'], t['c1']))):
        x = 10 + 230 * i
        s.rect(x, 160, 220, 72, SAND, INK, r=9)
        s.text(x + 110, 190, a, bold=True)
        s.text(x + 110, 214, b, size=14)
        s.arrow(x + 110, 156, 260 + 90 * i, 96, INK, 2)
    s.rect(200, 18, 300, 74, '#fff', ORANGE, 2.5, r=9)
    s.text(350, 49, t['d'], bold=True, size=18)
    s.text(350, 74, t['d1'], size=15)
    s.save('07', lang, t['t7'])


both(draw, TEXT)
