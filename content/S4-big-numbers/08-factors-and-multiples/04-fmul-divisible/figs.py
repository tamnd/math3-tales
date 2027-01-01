"""The pictures of tale S4 8.4. The program counts the mirrors in the pairs, the threes and the fives."""
# ruff: noqa: E501
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
import kit  # noqa: E402
from lighthouse import CREAM, DARK, INK, WOOD, _at, crate, room  # noqa: E402
from mirrors import glass, loaf  # noqa: E402
from sheet import Sheet, both  # noqa: E402

FIRST, SECOND, TRY = 3475, '20\u2009768', 13
CARDS = ('746', '315', '680', '1203', '5552', '9085')

TEXT = {
    'en': dict(t1='Clara with a cup, Oliver with a pencil, and between them a crate with the number 3475; at the left Euclid sits before a second crate', t2='Euclid lies on a slip of paper, and only the last digit, 8, can be seen', t3='A thumb lies on the slip, and only the 5 can be seen',
               t4='Ten mirrors in pairs, and ten mirrors in fives', t5='Thirteen mirrors: ten in threes, and three beside them', t6='Six cards with numbers and a thumb'),
    'vi': dict(t1='Bà Clara cầm tách trà, Oliver cầm bút chì, ở giữa là thùng gương ghi số 3475; bên trái, mèo Euclid ngồi trước thùng thứ hai', t2='Mèo Euclid nằm trên tờ giấy, chỉ thò ra chữ số cuối cùng là 8', t3='Ngón tay cái che tờ giấy, chỉ còn thấy số 5',
               t4='Mười tấm gương xếp từng đôi, và mười tấm gương xếp từng nhóm năm', t5='Mười ba tấm gương: mười tấm xếp từng nhóm ba, và ba tấm bên cạnh', t6='Sáu tấm thẻ ghi số và một ngón tay cái'),
}


def slip(s, x, y, w, h, words='', size=60, at=None):
    """A slip of paper with a number; at: the right end of the number."""
    s.rect(x + 4, y + 5, w, h, '#00000022', r=3)
    s.rect(x, y, w, h, '#fffdf4', DARK, 2.2, r=3)
    if words:
        s.text(at or x + w - 22, y + h / 2 + size * .36, words, size=size, bold=True, at='end')


def thumb(x, y, k=1.0):
    """A thumb that comes from the lower left; (x, y) is its tip at the right."""
    return _at(x, y, k, f'<path d="M-250 92 L-70 -34 Q0 -66 8 -18 Q12 14 -40 42 L-170 150 Z" fill="{kit.SKIN}" stroke-width="2.4"/><path d="M-34 -42 Q-4 -50 0 -20 Q-2 -2 -22 2 Q-44 -14 -34 -42 Z" fill="#f9e4d2" stroke-width="1.6"/>')


def bench(s, y):
    s.rect(0, 0, s.w, s.h, '#dcb98a')
    for v in range(y, s.h, 56):
        s.line(0, v, s.w, v, '#c49b66', 2)


def group(s, x, y, size, a=30):
    """Mirrors edge to edge with a band round them: one pair, one three or one five."""
    s.rect(x - 8, y - 8, size * (a + 4) + 12, a + 16, '#f6e7c6', DARK, 1.8, r=10)
    for i in range(size):
        glass(s, x + i * (a + 4), y, a)
    return size


def draw(lang, t, num):
    s = Sheet(700, 320)
    room(s, 300, 214, window=(600, 104))
    s.add(crate(56, 250, 1.0), kit.cat(58, 292, .9))                          # the second crate has lost its slip, and somebody sits before it
    s.add(crate(350, 292, 1.75, FIRST), kit.person('clara', 150, 300, 1.5, 1, 8), kit.person('oliver', 548, 300, 1.5, -1, 22), kit.person('alice', 640, 304, 1.5, -1))
    s.add(_at(221, 166, 1.1, '<path d="M-11 -14 H11 L8 2 H-8 Z" fill="#7fb0d6"/><path d="M11 -11 q9 2 0 9" fill="none" stroke-width="3"/><path d="M-4 -20 q4 -6 0 -12 M4 -20 q4 -6 0 -12" fill="none" stroke="#8a8a8a"/>'))
    s.add(_at(488, 152, 1.0, f'<path d="M-32 -7 H18 V7 H-32 Z" fill="#d9a441"/><path d="M-32 -7 H-27 V7 H-32 Z" fill="{CREAM}"/>', 12))     # the pencil has no point yet
    s.save('01', lang, t['t1'])

    s = Sheet(700, 290)
    bench(s, 30)
    slip(s, 130, 76, 440, 170, SECOND[-1], 108, 552)
    s.text(468, 199.9, SECOND[:-1], size=108, bold=True, at='end')          # the other digits lie under him, and their edges peep out
    s.add(loaf(302, 232, 1.86))
    s.save('02', lang, t['t2'])

    s = Sheet(700, 260)
    bench(s, 30)
    slip(s, 190, 50, 370, 160, 5, 130, 540)
    s.text(452, 176.8, FIRST // 10, size=130, bold=True, at='end')
    s.add(thumb(448, 126, 1.75))
    s.save('03', lang, t['t3'])

    s = Sheet(700, 250)
    bench(s, 40)
    n = sum(group(s, 50 + (i % 2) * 110, 30 + (i // 2) * 68, 2, 38) for i in range(5))
    m = sum(group(s, 420, 62 + i * 84, 5, 38) for i in range(2))
    assert n == m == 10
    s.line(338, 20, 338, 230, WOOD, 4)
    s.save('04', lang, t['t4'])

    s = Sheet(700, 250)
    bench(s, 40)
    a = 42
    n = sum(group(s, 50 + (i % 2) * 172, 40 + (i // 2) * 88, 3, a) for i in range(3))
    glass(s, 222 + a + 4, 128, a)
    rest = TRY - 10
    for i in range(rest):
        glass(s, 500 + i * (a + 14), 84, a)
    assert n + 1 == 10 and n + 1 + rest == TRY and TRY % 3 == 1
    s.line(436, 20, 436, 230, WOOD, 4)
    s.text(222, 226, 10, size=28, bold=True, colour=INK)
    s.text(576, 226, 3, size=28, bold=True, colour=INK)
    s.save('05', lang, t['t5'])

    s = Sheet(700, 290)
    bench(s, 40)
    for i, n in enumerate(CARDS):
        slip(s, 200 + (i % 3) * 164, 44 + (i // 3) * 116, 146, 88, n, 46, 200 + (i % 3) * 164 + 128)
    s.add(thumb(140, 196, 1.0))
    s.save('06', lang, t['t6'])


both(draw, TEXT)
