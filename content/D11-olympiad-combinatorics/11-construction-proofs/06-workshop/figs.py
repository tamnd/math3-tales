"""The pictures of the workshop of Chapter 11."""
from math import cos, pi, sin

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import lay, words_of_ring

BEAN, RED = '#c98f4e', '#c62828'
TEXT = {
    'en': dict(
        titles=['The square button swaps two cups', 'The start 2, 1, 1 in three cups', 'A ring of eight coins', 'The stairs with the stuck cap', 'A heap and two stools'],
        before='before', after='A square', out='one bean into the tin', swap='the cups change places', start='start', order='read|clockwise', step='step {}', stuck='stuck', free='free cap: where?', oliver='Oliver', abel='Abel'),
    'vi': dict(
        titles=['Nút vuông đổi chỗ hai cái cốc', 'Bắt đầu với 2, 1, 1 trong ba cốc', 'Vòng tám đồng xu', 'Cầu thang có chụp bị kẹt', 'Một đống đậu và hai chiếc ghế đẩu'],
        before='trước', after='A vuông', out='một hạt vào hộp', swap='hai cốc đổi chỗ', start='bắt đầu', order='đọc theo chiều|kim đồng hồ', step='bậc {}', stuck='bị kẹt', free='chụp dời được: úp đâu?', oliver='Oliver', abel='giáo sư Abel'),
}


def cup(s, x, y, beans, letter, stripe=None):
    """A cup on its card. x is the middle, y the top. A stripe tells two cups apart."""
    s.rect(x - 42, y + 92, 84, 30, '#fff', GREY, 1.5, 3)
    s.text(x, y + 113, letter, bold=True, size=18)
    s.poly([(x - 38, y), (x - 28, y + 88), (x + 28, y + 88), (x + 38, y)], '#fff', INK, 2.5)
    if stripe:
        for k in range(stripe):
            s.line(x - 35 + k * .9, y + 16 + k * 8, x + 35 - k * .9, y + 16 + k * 8, BLUE, 3)
    for k in range(beans):
        a, b = x - 16 + k % 3 * 16, y + 79 - k // 3 * 14
        s.ring(a, b, 7.5, 5.5, INK, 1, '')
        s.dot(a, b, BEAN, 5.2)


def coin(s, x, y, digit, r=19):
    s.dot(x, y, SAND if digit == '1' else '#fff', r)
    s.ring(x, y, r, colour=INK, width=2.2, dash='')
    s.text(x, y + 7, digit, bold=True, size=20)


def lamp(s, x, y, red, r=14):
    if red:
        for i in range(8):
            a = i * pi / 4 + pi / 8
            s.line(x + (r + 2) * cos(a), y + (r + 2) * sin(a), x + r * 1.42 * cos(a), y + r * 1.42 * sin(a), RED, 2)
        s.dot(x, y, RED, r)
    else:
        s.dot(x, y, '#fff', r)
        s.ring(x, y, r, colour=INK, width=2, dash='')


def draw(lang, t, num):
    names = iter(t['titles'])

    s = Sheet(700, 250)
    for x0, beans, word in ((70, (2, 1, 5), 'before'), (430, (1, 5, 1), 'after')):
        s.text(x0 + 100, 30, t[word], bold=True)
        for i, n in enumerate(beans):
            stripe = (None, 1, 3)[i] if word == 'before' else (None, 3, 1)[i]
            cup(s, x0 + i * 100, 62, n, 'ABC'[i], stripe)
    s.arrow(326, 110, 372, 110, INK, 3)
    s.path('M530 194 C536 216 624 216 630 194', stroke=ORANGE, width=3)
    s.text(580, 236, t['swap'], size=15)
    s.text(170, 236, t['out'], size=15)
    s.arrow(70, 190, 70, 224, ORANGE, 3)
    s.save('01', lang, next(names))

    s = Sheet(700, 180)
    for i, n in enumerate((2, 1, 1)):
        cup(s, 180 + i * 170, 30, n, 'ABC'[i])
    s.save('02', lang, next(names))

    s = Sheet(700, 320)
    ring = lay(3)[0][:8]
    spots = [(210 + 110 * sin(k * pi / 4), 160 - 110 * cos(k * pi / 4)) for k in range(8)]
    s.ring(210, 160, 142, colour=GREY, width=2, dash='')
    s.ring(210, 160, 70, colour=GREY, width=1.5, dash='')
    a, b = pi / 4 * 2 - .32, pi / 4 * 4 + .32
    way = [(210 + 142 * sin(a + (b - a) * k / 24), 160 - 142 * cos(a + (b - a) * k / 24)) for k in range(25)]
    way += [(210 + 76 * sin(b - (b - a) * k / 24), 160 - 76 * cos(b - (b - a) * k / 24)) for k in range(25)]
    s.poly(way, PALE, ORANGE, 3.5)
    for (x, y), digit in zip(spots, ring, strict=True):
        coin(s, x, y, digit)
    for k, line in enumerate(t['order'].split('|')):
        s.text(210, 160 + k * 20, line, size=14)
    words = words_of_ring(ring, 3)
    for k, word in enumerate(words):
        x, y = 430 + k // 4 * 130, 80 + k % 4 * 50
        if k == 2:
            s.rect(x - 14, y - 26, 104, 38, PALE, ORANGE, 2.5, 4)
        s.text(x, y, f'{k + 1}.', GREY, at='start')
        s.text(x + 34, y, word, at='start', bold=True, size=20)
    s.text(44, 26, t['start'], bold=True, size=15)
    s.arrow(78, 26, 184, 45, INK, 2.5)
    s.save('03', lang, next(names))

    s = Sheet(700, 320)
    for i in range(1, 7):
        y = 34 + (i - 1) * 50
        s.rect(330 - i * 33 - 4, y - 24, i * 66 + 8, 48, SAND if i % 2 else PALE, r=4)
        s.text(30, y + 6, t['step'].format(i), at='start')
        for j in range(1, i + 1):
            lamp(s, 330 + (j - (i + 1) / 2) * 66, y, (i, j) in ((1, 1), (4, 2)))
        if i not in (1, 4):
            s.text(330 + i * 33 + 24, y + 7, '?', ORANGE, bold=True, size=20)
    x, y = 330 - .5 * 66, 34 + 150
    s.rect(x - 24, y - 22, 48, 44, 'none', INK, 2.5, 5)
    s.text(520, y + 6, t['stuck'], at='start', bold=True)
    s.arrow(514, y, 478, y, INK, 2.5)
    s.text(470, 40, '?', ORANGE, bold=True, size=20)
    s.text(488, 40, t['free'], at='start', size=15)
    s.save('04', lang, next(names))

    s = Sheet(700, 270)
    s.rect(230, 130, 240, 12, '#a88a5c', r=3)
    for x in (250, 440):
        s.rect(x, 142, 10, 88, '#a88a5c')
    for row, many in enumerate((5, 4, 2, 1)):
        for k in range(many):
            x, y = 350 + (k - (many - 1) / 2) * 17, 123 - row * 11
            s.dot(x, y, INK, 7.2)
            s.dot(x, y, BEAN, 6)
    s.add(person('oliver', 185, 236, 1.35, 1, 10), person('abel', 515, 236, 1.35, -1, 10))
    for x in (110, 590):
        s.rect(x - 28, 180, 56, 10, INK, r=3)
        s.line(x - 18, 190, x - 24, 236, INK, 5)
        s.line(x + 18, 190, x + 24, 236, INK, 5)
    s.text(185, 262, t['oliver'], bold=True)
    s.text(515, 262, t['abel'], bold=True)
    s.save('05', lang, next(names))


if __name__ == '__main__':
    both(draw, TEXT)
