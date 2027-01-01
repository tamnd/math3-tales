"""The pictures of the workshop of S5 Chapter 2: the rolling wheel, a peg on the counter of paper, how to make this counter, and the puzzles."""
# ruff: noqa: E501
import sys
from fractions import Fraction
from math import cos, pi, sin
from pathlib import Path

from cakes import BRASS, CREAM, DARK, INK, PAPER_A, PAPER_B, RUST, cloth, counter, fraction, guest, plate, shop
from landing import clock
from market import brace
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from nails import BLUE, card, jug, peg, star, wheel  # noqa: E402

BLUE_PAPER = '#cfe2ea'
THIRD = Fraction(1, 3)
SIX = [(4, 2), (12, 4), (5, 5), (8, 4), (3, 3), (10, 5)]
assert sorted(Fraction(*p) for p in SIX) == [1, 1, 2, 2, 2, 3]
LINES = (('A', 5, 3, 1), ('B', 4, 3, 1), ('C', 4, 2, 1), ('D', 2, 3, 2))             # letter, spaces in one unit, the peg stands at this line behind 0, last number
assert [Fraction(k, n) for _, n, k, _ in LINES] == [Fraction(3, 5), Fraction(3, 4), Fraction(1, 2), Fraction(3, 2)]

TEXT = {
    'en': dict(wheel='Anton rolls the wheel from nail 0; two stars are one third of a cake apart', game='A card with 7/3 above the counter of paper, and a peg between nail 2 and nail 3',
               make='A strip with a line at 24 cm and a tab behind it, two strips glued together, and the counter half rolled up with the 0 outside', glue='glue',
               line='A line from 0 to 3 with equal steps, three of them from 0 to 1, and the letters A, B, C and D at four places', row='Eight places in a row: 3/5, 4/5, ?, 6/5, ?, ?, 9/5, ?',
               pegs='Four lines with a peg on each. A goes from 0 to 1 with five spaces, B and C from 0 to 1 with four, D from 0 to 2 with four', six='The counter with the nails 0 to 3, and below it the plates 4/2, 12/4, 5/5, 8/4, 3/3 and 10/5',
               scales='A jug with water, a clock whose large hand has gone from the top to the 4, and a nail on a ruler from 0 to 2', string='A string from 0 to 2/3, and the letters A, B and C further on'),
    'vi': dict(wheel='Bác Anton lăn bánh xe từ đinh 0; hai ngôi sao cách nhau một phần ba chiếc bánh', game='Tấm thẻ ghi 7/3 ở trên chiếc quầy giấy, một chiếc kẹp ở giữa đinh 2 và đinh 3',
               make='Dải giấy có vạch ở 24 cm và phần để dán ở sau vạch, hai dải đã dán nối nhau, và chiếc quầy cuộn dở với số 0 ở ngoài', glue='dán',
               line='Tia số từ 0 đến 3 có các bước bằng nhau, ba bước từ 0 đến 1, và các chữ A, B, C, D ở bốn chỗ', row='Tám chỗ thành một hàng: 3/5, 4/5, ?, 6/5, ?, ?, 9/5, ?',
               pegs='Bốn tia số, mỗi tia có một chiếc kẹp. A từ 0 đến 1 có năm khoảng, B và C từ 0 đến 1 có bốn khoảng, D từ 0 đến 2 có bốn khoảng', six='Chiếc quầy có đinh 0 đến đinh 3, bên dưới là các tấm biển 4/2, 12/4, 5/5, 8/4, 3/3 và 10/5',
               scales='Bình đong có nước, đồng hồ có kim dài đi từ trên cùng đến số 4, và chiếc đinh nằm trên thước từ 0 đến 2', string='Sợi dây từ 0 đến 2/3, các chữ A, B, C ở xa hơn'),
}


def letter(s, x, y, word, r=20):
    s.add(f'<circle cx="{x:.1f}" cy="{y}" r="{r}" fill="{CREAM}" stroke="{INK}" stroke-width="2.4"/>')
    s.text(x, y + r * .48, word, size=round(r * 1.35), bold=True)


def tab(s, x, y, w, h):
    """The end of a strip, where the glue goes."""
    s.rect(x, y, w, h, PAPER_B, INK, 2.2)
    for i in range(1, int((w + h) // 16)):
        a, b = max(0, 16 * i - h), min(w, 16 * i)
        s.line(x + a, y + (16 * i - a), x + b, y + (16 * i - b), '#b5a36a', 1.6)


def draw(lang, t, num):
    # 1: one turn is one third
    s = Sheet(700, 430)
    shop(s, 384)
    unit = 300
    at = lambda v: 44 + unit * float(v)                                             # noqa: E731
    here = THIRD
    s.add(guest('anton', at(here) + 128, 330, 1.6, -1, -12))
    at = counter(s, 44, 290, unit, last=2, front=94, size=28)
    s.rect(26, 250, 680, 41, BLUE_PAPER, DARK, 2)
    for i in (0, 1):
        s.add(star(at(i * THIRD), 270, 14))
    s.add(wheel(at(here), 250, unit / 3 / (2 * pi), 1))
    brace(s, at(0), at(here), 206)
    s.add(fraction((at(0) + at(here)) / 2, 150, (1, 3), 30))
    s.save('01', lang, t['wheel'])

    # 2: is the peg near enough?
    s = Sheet(700, 360)
    cloth(s, '#dfe8d2')
    s.add(card(350, 84, (7, 3), 42))
    at = counter(s, 35, 222, 126, front=90, size=32, paper=True)
    s.add(peg(at((11, 4)), 222, up=True, k=1.3))
    s.save('02', lang, t['game'])

    # 3: the counter of paper
    s = Sheet(700, 560)
    cloth(s)
    u = 440
    k = u / 24
    s.rect(50, 74, u, 6 * k, PAPER_A, INK, 2.4)
    tab(s, 50 + u, 74, 5.7 * k, 6 * k)
    s.line(50 + u, 74, 50 + u, 74 + 6 * k, RUST, 4)
    brace(s, 50, 50 + u, 66, '24 cm')
    s.text(50 + u + 2.85 * k, 48, t['glue'], size=24, bold=True)
    letter(s, 88, 74 + 3 * k, '1')
    u = 250
    k = u / 24
    y = 250
    s.rect(50, y, u, 6 * k, PAPER_A, INK, 2.4)
    s.rect(50 + u, y, u, 6 * k, PAPER_A, INK, 2.4)
    tab(s, 50 + 2 * u, y, 5.7 * k, 6 * k)
    s.add(f'<path d="M{50 + u + 5.7 * k:.1f} {y} v{6 * k}" stroke="{INK}" stroke-width="1.8" stroke-dasharray="6 5"/>')
    for i in (1, 2):
        s.line(50 + i * u, y, 50 + i * u, y + 6 * k, RUST, 4)
    letter(s, 88, y + 3 * k, '2')
    y = 392
    s.rect(50, y, 440, 100, PAPER_A, INK, 2.4)
    for n in (0, 1):
        x = 50 + 240 * n
        s.line(x, y, x, y + 13, INK, 3)
        s.add(f'<circle cx="{x + (9 if n == 0 else 0)}" cy="{y + 18}" r="7" fill="{BRASS}" stroke="{INK}" stroke-width="2"/>')
        s.text(x + (18 if n == 0 else 0), y + 66, str(n), size=34, bold=True)
    s.path(f'M490 {y} q40 0 40 50 t-40 50 Z', fill=PAPER_B, stroke=INK, width=2.4)
    s.rect(470, y - 8, 78, 116, PAPER_B, INK, 2.4, r=0)
    s.add(f'<ellipse cx="509" cy="{y - 8}" rx="39" ry="13" fill="{PAPER_A}" stroke="{INK}" stroke-width="2.4"/><path d="M534 {y - 8} a25 8 0 1 0 -25 8 a17 5.5 0 1 0 -15 -9" fill="none" stroke="{INK}" stroke-width="1.8"/>')
    letter(s, 180, y + 50, '3')
    letter(s, 600, y + 50, '4')
    s.save('03', lang, t['make'])

    # 4: name the places
    s = Sheet(700, 210)
    s.rect(0, 0, 700, 210, '#f8ead0')
    at = lambda v: 50 + 200 * float(v)                                              # noqa: E731
    s.line(20, 130, 690, 130, INK, 4)
    for i in range(10):
        s.line(at(i * THIRD), 114 if i % 3 == 0 else 120, at(i * THIRD), 146 if i % 3 == 0 else 140, INK, 4 if i % 3 == 0 else 3)
    for n in range(4):
        s.text(at(n), 182, str(n), size=32, bold=True)
    for word, i in zip('ABCD', (2, 4, 5, 8), strict=True):
        letter(s, at(i * THIRD), 50, word, 22)
        s.line(at(i * THIRD), 72, at(i * THIRD), 106, RUST, 3.4)
        s.poly([(at(i * THIRD), 118), (at(i * THIRD) - 8, 103), (at(i * THIRD) + 8, 103)], fill=RUST)
    s.save('04', lang, t['line'])

    # 5: what is missing?
    s = Sheet(700, 190)
    s.rect(0, 0, 700, 190, '#f8ead0')
    s.rect(0, 30, 700, 26, '#e2bd86', DARK, 2.4)
    for i in range(3, 11):
        x = 56 + 84 * (i - 3)
        s.add(f'<circle cx="{x}" cy="43" r="7" fill="{BRASS}" stroke="{DARK}" stroke-width="2"/>')
        if i in (5, 7, 8, 10):
            s.rect(x - 29, 66, 58, 76, CREAM, DARK, 2.2, r=5)
            s.text(x, 118, '?', colour=RUST, size=40, bold=True)
        else:
            plate(s, x, 55, (i, 5), 29)
    s.save('05', lang, t['row'])

    # 6: which peg is at three quarters?
    s = Sheet(700, 500)
    s.rect(0, 0, 700, 500, '#f8ead0')
    x0, long = 130, 520
    for j, (word, n, here, last) in enumerate(LINES):
        y = 76 + 120 * j
        letter(s, 52, y, word, 22)
        s.line(x0, y, x0 + long, y, INK, 4)
        for i in range(n * last + 1):
            x, big = x0 + long * i / (n * last), i % n == 0
            s.line(x, y - (16 if big else 11), x, y + (16 if big else 11), INK, 4 if big else 3)
            if big:
                s.text(x, y + 50, str(i // n), size=32, bold=True)
        s.add(peg(x0 + long * here / (n * last), y, k=1.15, up=True))
    s.save('06', lang, t['pegs'])

    # 7: six plates
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#f8ead0')
    counter(s, 50, 40, 200, last=3, front=130, size=32)
    s.rect(0, 200, 700, 160, '#cfe2e3', DARK, 2)
    for i, p in enumerate(SIX):
        plate(s, 75 + 110 * i, 216, p, 40)
    s.save('07', lang, t['six'])

    # 8: three scales
    s = Sheet(700, 620)
    cloth(s)
    s.add(jug(110, 330, 130, 250, 5, Fraction(4, 5), size=32))
    letter(s, 44, 46, 'A', 22)
    x, y, r = 515, 200, 112
    s.add(clock(x, y, r, 10, 20))
    a, big = 2 * pi / 3, r + 20
    s.path(f'M{x} {y - big} A{big} {big} 0 0 1 {x + big * sin(a - .07):.1f} {y - big * cos(a - .07):.1f}', stroke=RUST, width=9, opacity=0)
    s.add(f'<path d="M0 0 L-9 -17 L9 -17 Z" fill="{RUST}" stroke="{CREAM}" stroke-width="1.5" transform="translate({x + big * sin(a):.1f} {y - big * cos(a):.1f}) rotate({360 / 3 - 90:.1f})"/>')
    letter(s, 350, 46, 'B', 22)
    letter(s, 44, 410, 'C', 22)
    x0, unit = 60, 290
    at = lambda v: x0 + unit * float(v)                                             # noqa: E731
    s.rect(28, 480, 690, 112, '#f4c53a', DARK, 2.6)
    for i in range(22):
        big = i % 10 == 0
        s.line(at(Fraction(i, 10)), 481, at(Fraction(i, 10)), 540 if big else 516, INK, 4 if big else 3)
    for n in range(3):
        s.text(at(n), 576, str(n), size=34, bold=True)
    e = at(Fraction(13, 10))
    s.add(f'<path d="M{x0} 434 h12 v12 H{e - 34} L{e} 454 L{e - 34} 462 H{x0 + 12} v12 h-12 Z" fill="#9fb0b8" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>')
    s.save('08', lang, t['scales'])

    # 9: where is one?
    s = Sheet(700, 200)
    cloth(s, '#dfe8d2')
    at = lambda v: 60 + 390 * float(v)                                              # noqa: E731
    s.line(at(0), 96, 690, 96, INK, 6)
    s.line(at(0), 96, 690, 96, BLUE, 3.4)
    for v in (0, Fraction(2, 3)):
        s.line(at(v), 80, at(v), 112, INK, 4)
    s.text(at(0), 150, '0', size=34, bold=True)
    s.add(fraction(at(Fraction(2, 3)), 146, (2, 3), 32))
    for word, v in zip('ABC', (Fraction(5, 6), 1, Fraction(4, 3)), strict=True):
        letter(s, at(v), 44, word, 21)
        s.line(at(v), 66, at(v), 94, RUST, 3.4)
        s.add(f'<circle cx="{at(v):.1f}" cy="96" r="6" fill="{RUST}" stroke="{INK}" stroke-width="2"/>')
    s.save('09', lang, t['string'])


both(draw, TEXT)
