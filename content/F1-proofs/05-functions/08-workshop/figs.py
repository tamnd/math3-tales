"""The four pictures of the workshop of F1 Chapter 5: three coats on three hooks, beans in two orders, the sums of two dice, and the door to Chapter 6."""
import sys
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import later, sooner

sys.path.append(str(Path(__file__).resolve().parents[1]))
from cloak import BRASS, GREEN, LOXENN, RED, coat, rail  # noqa: E402

BEAN = '#8a4f3a'
TEXT = {
    'en': dict(double='double', add='add three', red='red', blue='blue', left='function', right='and this?',
               titles=['Three empty hooks on a rail. Below them the coats A, B and C lie on the counter',
                       'Upper row: 4 beans, doubled 8, with three more 11. Lower row: 4 beans, with three more 7, doubled 14',
                       'A square table with the sums of two dice from 2 to 12. The six fields with the sum 7 are coloured',
                       'On the left three coats with one arrow each to a hook. On the right Loxenn and four other people, with arrows in both directions between those who know each other. From each person one arrow goes back to the same person']),
    'vi': dict(double='nhân đôi', add='thêm ba', red='đỏ', blue='xanh', left='hàm', right='còn đây là gì?',
               titles=['Ba cái móc trống trên một thanh treo. Bên dưới, ba chiếc áo A, B và C nằm trên quầy',
                       'Hàng trên: 4 hạt đậu, nhân đôi thành 8, thêm ba thành 11. Hàng dưới: 4 hạt đậu, thêm ba thành 7, nhân đôi thành 14',
                       'Một bảng vuông với tổng của hai con xúc xắc, từ 2 đến 12. Sáu ô có tổng 7 được tô màu',
                       'Bên trái, ba chiếc áo, mỗi chiếc có một mũi tên đến một cái móc. Bên phải là ông Loxenn và bốn người khác, giữa những ai quen nhau có mũi tên theo cả hai chiều. Mỗi người có một mũi tên trở về chính mình']),
}


def three(t):
    s = Sheet(700, 270)
    xs = (170, 350, 530)
    rail(s, 90, 610, 56, xs, (1, 2, 3))
    for x, colour, name in zip((230, 350, 470), (RED, GREEN, BLUE), 'ABC', strict=True):
        coat(s, x, 122, colour, name, 1.3)
    s.rect(90, 236, 520, 18, '#8a6242', INK, 1.6)
    return s


def heap(s, x, y, n):
    """n beans in rows of four, with their number below."""
    for i in range(n):
        row, col = divmod(i, 4)
        here = min(4, n - 4 * row)
        s.add(f'<ellipse cx="{x + 22 * (col - (here - 1) / 2):.1f}" cy="{y - 16 * row}" rx="9" ry="6" fill="{BEAN}" stroke="{INK}" stroke-width="1" transform="rotate({-18 + 9 * (i % 5)} {x + 22 * (col - (here - 1) / 2):.1f} {y - 16 * row})"/>')
    s.text(x, y + 28, n, bold=True)


def beans(t):
    s = Sheet(700, 290)
    xs = (90, 350, 610)
    for y, counts, words in ((90, (4, 8, later(4)), (t['double'], t['add'])), (232, (4, 7, sooner(4)), (t['add'], t['double']))):
        for x, n in zip(xs, counts, strict=True):
            heap(s, x, y, n)
        for i, word in enumerate(words):
            s.arrow(xs[i] + 62, y - 14, xs[i + 1] - 62, y - 14, BLUE, 2.6)
            s.text((xs[i] + xs[i + 1]) / 2, y - 26, word, BLUE, bold=True)
    s.line(30, 146, 670, 146, PALE, 1.6)
    return s


def dice(t):
    s = Sheet(700, 330)
    x0, y0, w, h = 220, 58, 52, 42
    for r in range(1, 7):
        s.text(x0 - 24, y0 + h * (r - .5) + 6, r, RED, size=18, bold=True)
        s.text(x0 + w * (r - .5), y0 - 12, r, BLUE, size=18, bold=True)
        for b in range(1, 7):
            seven = r + b == 7
            s.rect(x0 + w * (b - 1), y0 + h * (r - 1), w, h, '#fbe3cc' if seven else '#ffffff', PALE, 1.4)
            s.text(x0 + w * (b - .5), y0 + h * (r - .5) + 6, r + b, ORANGE if seven else INK, bold=seven)
    s.rect(x0, y0, 6 * w, 6 * h, 'none', GREY, 2)
    s.text(x0 - 48, y0 + 3 * h + 6, t['red'], RED, 'end', bold=True)
    s.text(x0 + 3 * w, 22, t['blue'], BLUE, bold=True)
    return s


def door(t):
    s = Sheet(700, 300)
    s.text(150, 26, t['left'], bold=True)
    for i, (colour, hook) in enumerate(((RED, 1), (GREEN, 0), (BLUE, 2))):
        y = 48 + 80 * i
        coat(s, 60, y, colour, k=.78)
        s.arrow(98, y + 32, 208, 80 + 80 * hook, INK, 2.4)
    for i in range(3):
        s.rect(214, 64 + 80 * i, 44, 32, SAND, BRASS, 1.6, 6)
        s.text(236, 86 + 80 * i, i + 1, bold=True)
    s.line(312, 20, 312, 284, PALE, 1.8)
    s.text(510, 26, t['right'], bold=True)
    s.add(kit.person(LOXENN, 420, 236, 1.15, 1, -50))
    people = [('oliver', 630, 110, .7), ('alice', 540, 122, .7), (('nell', dict(coat='#7a4a72')), 646, 208, .7), (('dealer', dict(coat='#4c6b8a')), 560, 288, .7)]
    for who, x, y, k in people:
        s.add(kit.person(who, x, y, k, -1, -60))
    for x1, y1, x2, y2 in ((462, 141, 512, 96), (462, 154, 608, 172), (462, 165, 532, 244), (560, 80, 606, 76)):
        s.arrow(x1, y1, x2, y2, ORANGE, 2.4)
        s.arrow(x2, y2, x1, y1, ORANGE, 2.4)
    s.path('M398 112C330 60 400 34 418 72', 'none', ORANGE, 2.4)
    s.arrow(415, 66, 419, 78, ORANGE, 2.4)
    for _, x, y, _ in people:  # each of the others knows at least himself or herself
        s.path(f'M{x + 14} {y - 50}C{x + 62} {y - 48} {x + 52} {y - 94} {x + 22} {y - 80}', 'none', ORANGE, 2.2)
        s.arrow(x + 26, y - 82, x + 15, y - 76, ORANGE, 2.2)
    return s


def draw(lang, t, num):
    for i, (sheet, title) in enumerate(zip((three(t), beans(t), dice(t), door(t)), t['titles'], strict=True), 1):
        sheet.save(f'{i:02d}', lang, title)


both(draw, TEXT)
