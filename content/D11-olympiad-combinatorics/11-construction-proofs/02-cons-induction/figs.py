"""The pictures of tale 11.2."""
from math import cos, pi, sin

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import BETWEEN, COUNT, OLIVER, gray, steps, turned

NOLBREN = ('bernard', dict(coat='#7c8a4a', hair='#a8713c'))
TEXT = {
    'en': dict(
        titles=['Three lamps with three switches show 011', 'The four pictures on the way from Boat 3 to Boat 4', 'The list of Oliver as a ring', 'The list for two lamps from the list for one lamp', 'The list for three lamps from the list for two lamps', 'The list for four lamps', 'A wheel with the eight pictures in three rings', 'Four pictures that are reached and four that are not', 'The road of this tale'],
        name='Nolbren', lamp='lamp', dark='0 = dark', lit='1 = lit', boat='Boat {}', switch='switch {}', three='3 switches', one='1 switch', hinge='hinge', paint='painted', print='print', new='new lamp', old='old lamps', olds='old lamp',
        last='last line to first: {}', onward='switch for the next picture', rings='rings from inside: c, b, a', arm='the arm with 3 feelers', doubt='between 001 and 011', even='0 or 2 lit: reached', odd='1 or 3 lit: never reached', wheel='lit', wheel0='dark', start='start',
        road=[('Counting', 'up to 3 switches at once'), ('Trying', 'the ring does not close'), ('One lamp', 'the list 0, 1'), ('Paint and fold', 'the list and its print'), ('Check the joints', 'one switch at each'), ('Ten lamps', '1,024 lines, all right')]),
    'vi': dict(
        titles=['Ba ngọn đèn có ba công tắc đang hiện 011', 'Bốn hình trên đường từ tàu 3 sang tàu 4', 'Danh sách của Oliver xếp thành vòng', 'Danh sách hai đèn dựng từ danh sách một đèn', 'Danh sách ba đèn dựng từ danh sách hai đèn', 'Danh sách bốn đèn', 'Bánh xe có tám hình trên ba vòng', 'Bốn hình tới được và bốn hình không tới được', 'Con đường của truyện này'],
        name='bác Nolbren', lamp='đèn', dark='0 = tối', lit='1 = sáng', boat='tàu {}', switch='công tắc {}', three='3 công tắc', one='1 công tắc', hinge='bản lề', paint='phần vẽ', print='bản in', new='đèn mới', old='đèn cũ', olds='đèn cũ',
        last='dòng cuối về dòng đầu: {}', onward='công tắc phải gạt để sang hình sau', rings='các vòng từ trong ra: c, b, a', arm='cần có 3 đầu dò', doubt='đang ở giữa 001 và 011', even='0 hoặc 2 đèn sáng: tới được', odd='1 hoặc 3 đèn sáng: không tới được', wheel='sáng', wheel0='tối', start='bắt đầu',
        road=[('Đếm theo số', 'có lúc gạt 3 công tắc'), ('Thử từng bước', 'vòng không khép lại'), ('Một đèn', 'danh sách 0, 1'), ('Vẽ và gập ván', 'danh sách và bản in'), ('Xem chỗ nối', 'mỗi chỗ một công tắc'), ('Mười đèn', '1024 dòng, đều đúng')]),
}


def lamp(s, x, y, on, r=13):
    """A lit lamp is filled and has rays, a dark one is an empty ring."""
    if on == '1':
        for i in range(8):
            a = i * pi / 4 + pi / 8
            s.line(x + (r + 2) * cos(a), y + (r + 2) * sin(a), x + (r + r * .45) * cos(a), y + (r + r * .45) * sin(a), ORANGE, 2)
        s.dot(x, y, ORANGE, r)
    else:
        s.dot(x, y, '#fff', r)
        s.ring(x, y, r, colour=INK, width=2, dash='')


def lamps(s, x, y, word, gap=36, r=11):
    """The lamps of a word. x is the place of the first one."""
    for i, on in enumerate(word):
        lamp(s, x + i * gap, y, on, r)


def draw(lang, t, num):
    names = iter(t['titles'])

    s = Sheet(700, 290)
    s.rect(250, 150, 420, 14, '#a88a5c', r=3)
    for i, on in enumerate('011'):
        x = 320 + i * 120
        s.line(x, 150, x, 110, INK, 4)
        lamp(s, x, 80, on, 26)
        s.rect(x - 15, 186, 30, 46, '#fff', INK, 2, 5)
        s.dot(x, 197 if on == '1' else 221, INK, 8)
        s.text(x, 262, on, bold=True, size=22)
    s.add(person(NOLBREN, 110, 250, 1.35, 1, 10))
    s.text(110, 278, t['name'], bold=True)
    s.text(196, 30, t['boat'].format(3) + ': 011', bold=True, size=20, at='start')
    s.text(430, 30, t['dark'] + ',  ' + t['lit'], at='start')
    s.save('01', lang, next(names))

    s = Sheet(700, 200)
    for i, word in enumerate(BETWEEN):
        x = 20 + i * 178
        wrong = i in (1, 2)
        s.rect(x, 30, 126, 84, '#fff' if wrong else SAND, ORANGE if wrong else INK, 2.5, 9)
        lamps(s, x + 27, 72, word)
        s.text(x + 63, 140, word, bold=True, size=18)
        s.text(x + 63, 166, t['boat'].format(int(word, 2)), bold=not wrong)
        if wrong:
            s.line(x + 30, 178, x + 96, 178, ORANGE, 3)
        if i < 3:
            s.arrow(x + 131, 72, x + 173, 72, INK, 2.5)
    s.save('02', lang, next(names))

    s = Sheet(700, 360)
    for i, word in enumerate(OLIVER):
        a = -pi / 2 + i * pi / 4
        b = a + pi / 4
        x, y = 350 + 210 * cos(a), 180 + 138 * sin(a)
        u, v = 350 + 210 * cos(b), 180 + 138 * sin(b)
        bad = len(turned(word, OLIVER[(i + 1) % 8])) == 3
        dx, dy = u - x, v - y
        cut = .34
        s.arrow(x + cut * dx, y + cut * dy, u - cut * dx, v - cut * dy, ORANGE if bad else INK, 4 if bad else 2, '8 7' if bad else '')
        if bad:
            s.text((x + u) / 2 - 20, (y + v) / 2 - 20, t['three'], bold=True, at='end')
    for i, word in enumerate(OLIVER):
        a = -pi / 2 + i * pi / 4
        x, y = 350 + 210 * cos(a), 180 + 138 * sin(a)
        s.rect(x - 38, y - 19, 76, 38, SAND, INK, 2, 8)
        s.text(x, y + 7, word, bold=True, size=18)
    s.text(350, 82, t['start'], size=15)
    s.save('03', lang, next(names))

    for name, d in (('04', 2), ('05', 3)):
        words, row = gray(d), 46
        high = len(words) * row
        s = Sheet(700, high + 90)
        top, left, gap = 54, 250, 62
        width = d * gap + 60
        half = len(words) // 2
        s.rect(left - 20, top, width, high, SAND, INK, 2, 6)
        s.rect(left - 20 + 4, top + 4, gap + 4, high - 8, BLUE, r=4, opacity=.13)
        s.text(left + 14, 34, t['new'], bold=True, size=15, at='end' if d == 2 else 'middle')
        s.text(left + 20 + gap + (d - 2) * gap / 2 + 4, 34, t['olds'] if d == 2 else t['old'], bold=True, size=15, at='start' if d == 2 else 'middle')
        for i, word in enumerate(words):
            y = top + (i + .5) * row
            lamps(s, left + 20, y, word, gap, 13)
            s.text(left + width + 4, y + 6, word, bold=True, at='start', size=18)
        move = steps(words)
        for i in range(len(words) - 1):
            y = top + (i + 1) * row
            s.text(left + width + 62, y + 5, move[i][0], INK, 'start', 16, italic=True)
            s.line(left + width + 46, y - 12, left + width + 46, y + 12, GREY, 2)
        y = top + half * row
        s.line(left - 60, y, left + width - 14, y, ORANGE, 4)
        s.text(left - 68, y + 5, t['hinge'], bold=True, at='end')
        s.text(left - 68, top + half * row / 2 + 5, t['paint'], at='end')
        s.text(left - 68, top + 1.5 * half * row + 5, t['print'], at='end')
        s.arrow(left - 46, y - half * row / 2, left - 46, y + half * row / 2, GREY, 2, '5 5')
        s.text(350, high + 82, t['last'].format(move[-1][0]), size=15)
        s.save(name, lang, next(names))

    s = Sheet(700, 260)
    words, move = gray(4), steps(gray(4))
    left, gap = 62, 39
    s.rect(left - 18, 22, 16 * gap - 2, 38, BLUE, r=4, opacity=.13)
    for i, word in enumerate(words):
        for j, on in enumerate(word):
            lamp(s, left + i * gap, 41 + j * 38, on, 10)
        h = 'abcd'.index(move[i][0]) + 1
        x = left + (i + .5) * gap
        s.line(x, 186, x, 186 + h * 10, INK if h < 4 else ORANGE, 3)
        s.text(x, 244, move[i][0], italic=True, bold=h == 4)
    for j, letter in enumerate('dcba'):
        s.text(28, 46 + j * 38, letter, italic=True, bold=True)
    s.line(left + 7.5 * gap, 14, left + 7.5 * gap, 180, ORANGE, 3, '7 6')
    s.save('06', lang, next(names))

    s = Sheet(700, 370)
    words = gray(3)
    cx, cy, rings = 250, 185, (50, 90, 130, 170)
    for i, word in enumerate(words):
        a, b = -pi / 2 + i * pi / 4, -pi / 2 + (i + 1) * pi / 4
        for j, on in enumerate(word):
            r, q = rings[j], rings[j + 1]
            p = [(cx + r * cos(a), cy + r * sin(a)), (cx + q * cos(a), cy + q * sin(a)), (cx + q * cos(b), cy + q * sin(b)), (cx + r * cos(b), cy + r * sin(b))]
            s.path(f'M{p[0][0]:.1f} {p[0][1]:.1f}L{p[1][0]:.1f} {p[1][1]:.1f}A{q} {q} 0 0 1 {p[2][0]:.1f} {p[2][1]:.1f}L{p[3][0]:.1f} {p[3][1]:.1f}A{r} {r} 0 0 0 {p[0][0]:.1f} {p[0][1]:.1f}Z',
                   fill=ORANGE if on == '1' else '#fff', stroke=INK, width=1.5)
            m = (a + b) / 2
            s.text(cx + (r + q) / 2 * cos(m), cy + (r + q) / 2 * sin(m) + 6, on, '#fff' if on == '1' else INK, bold=True)
    assert (words[1], words[2]) == ('001', '011')  # the arm points to the right, at the line between these two
    s.line(cx + 62, cy, 462, cy, BLUE, 6)
    for j in range(3):
        s.dot(cx + (rings[j] + rings[j + 1]) / 2, cy, BLUE, 7)
    s.text(470, 181, t['arm'], at='start', bold=True)
    s.text(470, 203, t['doubt'], at='start', size=15)
    s.rect(470, 62, 30, 26, ORANGE, INK, 1.5)
    s.text(512, 81, '1 = ' + t['wheel'], at='start')
    s.rect(470, 100, 30, 26, '#fff', INK, 1.5)
    s.text(512, 119, '0 = ' + t['wheel0'], at='start')
    s.text(470, 280, t['rings'], at='start', size=15)
    s.save('07', lang, next(names))

    s = Sheet(700, 270)
    for k, label in ((0, t['even']), (1, t['odd'])):
        words = [w for w in COUNT if w.count('1') % 2 == k]
        y = 20 + k * 130
        for i, word in enumerate(words):
            x = 24 + i * 110
            s.rect(x, y, 96, 84, '#fff' if k else SAND, GREY if k else INK, 2, 8)
            lamps(s, x + 20, y + 32, word, 28, 9)
            s.text(x + 48, y + 72, word, bold=True)
        s.text(24, y + 108, label, bold=True, at='start')
    s.line(24, 138, 676, 138, ORANGE, 2.5, '9 7')
    for i, word in enumerate(('000', '011', '101')):
        s.text(480, 44 + i * 26, ['000 → 011: +2', '011 → 101: 0', '101 → 000: −2'][i], at='start')
        assert word
    s.save('08', lang, next(names))

    s = Sheet(700, 205)
    s.road(t['road'])
    s.save('09', lang, next(names))


if __name__ == '__main__':
    both(draw, TEXT)
