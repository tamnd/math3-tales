"""The pictures of tale 7.3."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import burn, pay, swap

LIGHT = '#f2c14e'
TEXT = {
    'en': dict(match='a match', match4='four matches', four='one four becomes a five', three='three fives become four fours', asks='11 would need lamp 7', near='89 is just before, but no help', by='90 = 9 · 10', nine='9 = 3 · 3', ten='10 = 2 · 5',
               a='A long arm', a1='From n - 4 to n', b='Enough matches', b1='Four in a row: 12 to 15', c='Induction with a longer sentence', c1='"All lamps up to n burn"', d='All amounts from 12 on', d1='and every other strong induction',
               t1='Twenty lamps, and those that burn are the amounts that can be paid', t2='Lamps 12 to 25 with arms that reach four steps; only 12, 16, 20 and 24 burn', t3='The same lamps with four lit by hand; all burn', t4='The stamps for 12, 13, 14, 15 and 16 pence', t5='Lamps 7 to 15; lamps 7, 11 and 15 are dark', t6='Lamp 90 gets its light from lamps 9 and 10', t7='Boxes that carry the result'),
    'vi': dict(match='một que diêm', match4='bốn que diêm', four='một con bốn xu thành con năm xu', three='ba con năm xu thành bốn con bốn xu', asks='số 11 cần đến đèn số 7', near='89 ở ngay trước, nhưng không giúp được', by='90 = 9 · 10', nine='9 = 3 · 3', ten='10 = 2 · 5',
               a='Cánh tay dài', a1='Từ n - 4 đến n', b='Đủ số que diêm', b1='Bốn que liền nhau: 12 đến 15', c='Phép quy nạp với một câu dài hơn', c1='"Mọi đèn từ đầu đến số n đều cháy"', d='Mọi số tiền từ 12 trở lên', d1='và mọi chứng minh bằng quy nạp mạnh',
               t1='Hai mươi ngọn đèn, ngọn nào cháy là số tiền ấy trả được', t2='Các đèn từ 12 đến 25 với cánh tay dài bốn bậc; chỉ có 12, 16, 20 và 24 cháy', t3='Cũng những đèn ấy, bốn ngọn được thắp bằng tay; tất cả đều cháy', t4='Những con tem cho 12, 13, 14, 15 và 16 xu', t5='Các đèn từ 7 đến 15; đèn 7, 11 và 15 tối', t6='Đèn số 90 lấy lửa từ đèn số 9 và số 10', t7='Các ô đỡ lấy kết luận'),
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


def long_arm(s, x1, x2, y, k, colour, high):
    """An arm that passes over the lamps between x1 and x2."""
    a, b, top = x1 + 6 * k, x2 - 2 * k, y - 66 * k
    s.path(f'M{a:.1f} {top + 6:.1f}C{a + 14:.1f} {top - high:.1f} {b - 14:.1f} {top - high:.1f} {b:.1f} {top:.1f}', stroke=colour, width=2.6)


def match(s, x, y):
    """A burning match, with the end of its stick at (x, y + 26)."""
    s.line(x, y, x, y + 26, '#a8763e', 3)
    s.dot(x, y - 2, ORANGE, 5)


def stamp(s, x, y, value):
    c = BLUE if value == 4 else ORANGE
    s.rect(x, y, 40, 46, '#fff', c, 2.4)
    s.body[-1] = s.body[-1].replace('/>', ' stroke-dasharray="4 3"/>')
    s.rect(x + 5, y + 5, 30, 36, c, opacity=.2)
    s.text(x + 20, y + 31, value, c, bold=True, size=20)


def row(s, first, last, x0, dx, y, on, k, reach=4, lit=()):
    s.line(x0 - 26, y, x0 + (last - first) * dx + 26, y, INK, 2)
    for n in range(first, last + 1):
        x = x0 + (n - first) * dx
        lamp(s, x, y, n in on, k)
        s.text(x, y + 22, n, bold=True)
        if n + reach <= last:
            long_arm(s, x, x + reach * dx, y, k, ORANGE if n in on else '#c4c4c4', 44)
    for n in lit:
        match(s, x0 + (n - first) * dx, y + 32)


def draw(lang, t, num):
    s = Sheet(700, 270)
    for n in range(1, 21):
        x, y = 48 + 67 * ((n - 1) % 10), 100 + 124 * ((n - 1) // 10)
        lamp(s, x, y, bool(pay(n)), .95)
        s.text(x, y + 22, n, bold=True)
    for y in (100, 224):
        s.line(14, y, 686, y, INK, 2)
    s.save('01', lang, t['t1'])

    for name, lit, title in (('02', [12], 't2'), ('03', [12, 13, 14, 15], 't3')):
        s = Sheet(700, 230)
        row(s, 12, 25, 40, 47, 146, burn(lit, 4, 25), .85, lit=lit)
        s.text(40 + 47 * (len(lit) - 1) + 18, 196, t['match'] if len(lit) == 1 else t['match4'], at='start', size=15)
        s.save(name, lang, t[title])

    s = Sheet(700, 372)
    held, y = (3, 0), 8
    for n in range(12, 17):
        s.text(150, y + 30, n, bold=True, size=20)
        for i, v in enumerate([4] * held[0] + [5] * held[1]):
            stamp(s, 190 + 50 * i, y, v)
        if n < 16:
            s.arrow(420, y + 26, 420, y + 92, INK, 2, head=9)
            s.text(436, y + 66, t['four'] if held[0] else t['three'], at='start', size=15)
        held, y = swap(*held), y + 74
    s.save('04', lang, t['t4'])

    s = Sheet(700, 246)
    on = burn([8, 9, 10], 4, 15)
    row(s, 7, 15, 82, 67, 156, on, 1, lit=(8, 9, 10))
    s.text(82 + 67 * 4 - 26, 206, t['asks'], at='start', bold=True)
    s.save('05', lang, t['t5'])

    s = Sheet(700, 290)
    s.line(14, 230, 686, 230, INK, 2)
    for n, x in ((8, 70), (9, 134), (10, 198), (11, 262), (88, 500), (89, 564), (90, 638)):
        lamp(s, x, 230, True)
        s.text(x, 254, n, bold=True)
    s.text(381, 206, '. . .', size=22)
    s.path('M140 164C200 40 560 20 632 160', stroke=ORANGE, width=3)
    s.path('M204 164C260 90 540 60 628 164', stroke=ORANGE, width=3)
    s.text(110, 120, t['nine'], at='middle')
    s.text(300, 152, t['ten'], at='start')
    s.text(640, 84, t['by'], at='middle', bold=True)
    s.text(684, 278, t['near'], at='end', size=14, italic=True)
    s.save('06', lang, t['t6'])

    s = Sheet(700, 330)
    s.rect(190, 14, 320, 76, '#fff', ORANGE, 2.5, r=9)
    s.text(350, 46, t['d'], bold=True, size=18)
    s.text(350, 71, t['d1'], size=15)
    for x, k in ((60, 'a'), (400, 'b')):
        s.rect(x, 142, 240, 68, SAND, INK, r=9)
        s.text(x + 120, 171, t[k], bold=True)
        s.text(x + 120, 194, t[k + '1'], size=15)
    s.arrow(180, 138, 280, 96, INK, 2)
    s.arrow(520, 138, 420, 96, INK, 2)
    s.rect(170, 252, 360, 66, SAND, INK, r=9)
    s.text(350, 280, t['c'], bold=True)
    s.text(350, 303, t['c1'], size=15)
    s.arrow(350, 248, 350, 96, INK, 2)
    s.save('07', lang, t['t7'])


both(draw, TEXT)
