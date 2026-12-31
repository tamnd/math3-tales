"""The pictures of the workshop: envelopes with clips, cards in cups, the sieve of 120 squares, the path of the paver."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import EVENING, LAST, TALLY, WHITE

PLUM = '#8a4b8f'  # the paw prints, as in 5.1
CLIPS = (BLUE, ORANGE, PLUM)

TEXT = {
    'en': dict(
        titles=['Six envelopes with three clips each', 'All ways and one evening', 'One round with five cards', 'The sieve of thirty columns', 'The path and the stones'],
        lists=('wet', 'torn', 'paw prints'), right='right cards', ways='all 120 ways', evening='one evening', five='without the multiples of 2, 3 and 5', seven='and without the multiples of 7'),
    'vi': dict(
        titles=['Sáu phong bì, mỗi cái ba chiếc kẹp', 'Mọi cách và một buổi tối', 'Một lượt với năm tấm thẻ', 'Cái sàng ba mươi cột', 'Lối đi và những viên đá'],
        lists=('ướt', 'rách', 'dấu chân'), right='số thẻ đúng cốc', ways='cả 120 cách', evening='một buổi tối', five='đã bỏ các bội của 2, 3 và 5', seven='bỏ thêm các bội của 7'),
}


def clip(s, x, y, colour):
    s.path(f'M{x - 5} {y + 12} V{y - 8} a5 5 0 0 1 10 0 V{y + 14} a7.5 7.5 0 0 1 -15 0 V{y - 4}', stroke=colour, width=3)


def clips(t, num):
    s = Sheet(700, 250)
    for i in range(12):
        x, y = 22 + (i % 6) * 111, 26 + (i // 6) * 92
        s.rect(x, y, 100, 66, SAND, INK, 1.4)
        s.poly([(x, y), (x + 50, y + 34), (x + 100, y)], stroke=GREY, width=1.2, closed=False)
        s.text(x + 88, y + 58, i + 1, INK, size=14)
        for j, c in enumerate(CLIPS):
            if i < 6:
                clip(s, x + 22 + 28 * j, y + 4, c)
    for x, c, words in zip((150, 300, 440), CLIPS, t['lists'], strict=True):
        clip(s, x, 222, c)
        s.text(x + 18, 230, f'{words}: 6', INK, 'start', size=16)
    return s


def tally(t, num):
    s = Sheet(700, 290)
    X, Y = (lambda k: 110 + k * 98), (lambda v: 236 - v * 4)
    s.line(60, Y(0), 660, Y(0), INK, 1.5)
    for k in range(6):
        s.rect(X(k) - 30, Y(EVENING[k]), 60, 4 * EVENING[k], '#9dbfe0')
        s.rect(X(k) - 36, Y(TALLY[k]), 72, 4 * TALLY[k], stroke=ORANGE, width=2.5)
        for x, n, c in ((X(k) - 16, TALLY[k], ORANGE), (X(k) + 16, EVENING[k], BLUE)):
            s.text(x, Y(max(TALLY[k], EVENING[k])) - 9, n, c, bold=True, size=16)
        s.text(X(k), 260, k, INK, size=16)
    s.text(X(2.5), 282, t['right'], INK, size=15)
    s.rect(440, 34, 22, 16, stroke=ORANGE, width=2.5)
    s.text(474, 48, t['ways'], INK, 'start', size=15)
    s.rect(440, 62, 22, 16, '#9dbfe0')
    s.text(474, 76, t['evening'], INK, 'start', size=15)
    return s


def cups(t, num):
    s = Sheet(700, 210)
    for i, v in enumerate((2, 5, 3, 1, 4)):
        x, good = 100 + 125 * i, v == i + 1
        s.rect(x - 24, 26, 48, 74, ORANGE if good else '#fff', INK, 1.6, r=4)
        s.text(x, 62, v, '#fff' if good else INK, size=24, bold=True)
        s.poly([(x - 42, 84), (x + 42, 84), (x + 32, 170), (x - 32, 170)], '#cfe0f2', INK, 1.6)
        s.text(x, 138, i + 1, INK, size=24, bold=True)
    s.line(30, 171, 670, 171, INK, 2)
    return s


def sieve(t, num):
    s = Sheet(700, 330)
    w = 21
    for top, words, gone in ((46, t['five'], ()), (204, t['seven'], LAST)):
        s.text(35, top - 24, words, INK, 'start', bold=True, size=15)
        for m in range(1, 121):
            x, y = 35 + (m - 1) % 30 * w, top + (m - 1) // 30 * w
            s.rect(x, y, w, w, ORANGE if m in gone else '#fff' if m in WHITE else '#4a4a52', INK, .8)
            if m <= 30 and m in WHITE:
                s.text(x + w / 2, top - 5, m, INK, size=14)
        for r in range(4):
            s.text(29, top + r * w + 16, 30 * r + 1, GREY, 'end', size=14)
    return s


def paver(t, num):
    s = Sheet(700, 270)
    s.rect(0, 0, 700, 170, '#e6e0d2')
    s.rect(0, 170, 700, 100, '#ecd9a8')
    # the door of the sorting room
    s.rect(560, 40, 90, 134, '#7a4a2b', INK, 1.8)
    s.rect(574, 56, 62, 44, '#cfe0f2', INK, 1.2)
    s.dot(576, 122, '#f4c542', 4)
    s.rect(584, 110, 44, 8, '#3b3a36')
    # room for ten short stones, and no stone laid yet
    s.rect(110, 176, 450, 34, '#d8c08a', INK, 1.4)
    for i in range(1, 10):
        s.line(110 + 45 * i, 178, 110 + 45 * i, 208, '#b79c60', 1.3, '4 4')
    s.add(kit.person(('boris', dict(coat='#7d6a45', hair='#5a4632', h=134)), 300, 168, 1, 1, -35), kit.person('alice', 420, 168, 1, -1, 10), kit.person('oliver', 505, 168, 1, -1, -25))
    s.add(kit.cat(660, 210, .8, look=-1))
    for x, y in ((26, 142), (72, 142), (48, 122)):
        s.rect(x, y + 6, 44, 20, '#b7b2a8', INK, 1.4, r=3)
    for x, y in ((150, 142), (170, 122)):
        s.rect(x, y + 6, 88, 20, '#9fb0bb', INK, 1.4, r=3)
    s.rect(110, 226, 45, 26, '#b7b2a8', INK, 1.4, r=3)
    s.rect(200, 226, 90, 26, '#9fb0bb', INK, 1.4, r=3)
    s.text(132, 245, 1, INK, bold=True)
    s.text(245, 245, 2, INK, bold=True)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((clips, tally, cups, sieve, paver), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
