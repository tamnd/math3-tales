"""The pictures of S5 2.2: a wheel prints a star at the start and after each full turn, one turn is a quarter of a cake, and it rolls on behind nail 1."""
# ruff: noqa: E501
import sys
from fractions import Fraction
from math import pi
from pathlib import Path

import kit
from cakes import CREAM, DARK, GOLD, INK, NAILS, RUST, TRAY, cloth, counter, fraction, guest, jump, shop
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from nails import star, wheel  # noqa: E402

TURN = Fraction(1, 4)
assert TURN * TRAY == 15 and NAILS / TURN == 20 and 4 * TURN == 1 and 5 * TURN * TRAY == 75 and 6 * TURN * TRAY == 90
PAPER = '#cfe3ea'

TEXT = {
    'en': dict(first='Anton pushes a wheel along the counter, which is covered with paper, and two stars are behind the wheel', five='From nail 0 to nail 1 there are five stars on the paper, and one of them is at nail 0',
               four='The same five stars, and between them four large steps from star to star', stop='Alice holds up a hand at nail 1, where the wheel stands, and behind nail 1 the paper is still empty',
               on='Stars from nail 0 to behind nail 1: under nail 1 stands 4/4, then 5/4 and 6/4', head='At the end of the counter, nail 5, the wheel has jumped off, and a star is on the bald head of Anton',
               home='A strip of paper on the floor with four marks, and a round lid with a piece of tape stands on the last mark'),
    'vi': dict(first='Bác Anton đẩy một chiếc bánh xe trên mặt quầy đã trải giấy, sau bánh xe có hai ngôi sao', five='Từ đinh 0 đến đinh 1 có năm ngôi sao trên giấy, một ngôi sao ở ngay đinh 0',
               four='Vẫn năm ngôi sao ấy, giữa chúng là bốn bước dài từ sao này đến sao kia', stop='Alice giơ tay chặn ở đinh 1, bánh xe đang ở đó, sau đinh 1 giấy còn trống',
               on='Các ngôi sao từ đinh 0 đến quá đinh 1: ở đinh 1 ghi 4/4, rồi đến 5/4 và 6/4', head='Ở cuối quầy, đinh 5, bánh xe đã nhảy khỏi quầy, trên đầu hói của bác Anton có một ngôi sao',
               home='Dải giấy trên sàn có bốn vạch, trên vạch cuối là một chiếc nắp tròn có dán băng dính'),
}


def paper(s, x1, x2, y, h=14):
    """The wrapping paper on the counter, seen from a little above."""
    s.rect(x1, y - h, x2 - x1, h, PAPER, DARK, 1.8)


def round_(unit):
    """The wheel is drawn true: after one turn it has gone exactly a quarter of the unit."""
    return unit * float(TURN) / (2 * pi)


def stars(s, at, y, first, last, r=10):
    for i in range(first, last + 1):
        s.add(star(at(i * TURN), y, r))


def draw(lang, t, num):
    # 1: the wheel rolls
    s = Sheet(700, 420)
    shop(s, 380)
    x0, unit = 50, 480
    at = lambda v: x0 + unit * float(v)                                             # noqa: E731
    here = TURN * Fraction(13, 5)
    s.add(guest('anton', at(here) - 128, 356, 1.6, 1, -12))
    counter(s, x0, 290, unit, last=1, front=84, size=26)
    s.rect(34, 276, 666, 15, PAPER, DARK, 1.8)
    stars(s, at, 283, 0, 2, 8)
    s.add(wheel(at(here), 276, round_(unit), 13 / 5, look=-1))
    s.save('01', lang, t['first'])

    # 2 and 3: five stars, and four turns
    for name, key in (('02', 'five'), ('03', 'four')):
        s = Sheet(700, 250 if name == '02' else 300)
        s.rect(0, 0, s.w, s.h, '#f8ead0')
        y = s.h - 130
        at = counter(s, 60, y, 560, last=1, front=130, size=32)
        s.rect(20, y - 44, 680, 45, PAPER, DARK, 2)
        stars(s, at, y - 22, 0, 4, 17)
        if name == '03':
            for i in range(4):
                jump(s, at(i * TURN), at((i + 1) * TURN), y - 50, 46, words=str(i + 1))
        s.save(name, lang, t[key])

    # 4: shall it stop?
    s = Sheet(700, 420)
    shop(s, 380)
    at = lambda v: 50 + 400 * float(v)                                              # noqa: E731
    s.add(guest('anton', 324, 356, 1.6, 1, -12), kit.person('alice', 580, 350, 1.6, -1, 62))
    counter(s, 50, 290, 400, last=1, front=84, size=26)
    s.rect(34, 276, 666, 15, PAPER, DARK, 1.8)
    stars(s, at, 283, 0, 4, 8)
    s.add(wheel(at(1), 276, round_(400), 4, look=-1))
    s.save('04', lang, t['stop'])

    # 5: on behind nail 1
    s = Sheet(700, 340)
    s.rect(0, 0, 700, 340, '#f8ead0')
    at = counter(s, 50, 150, 380, last=1, front=190, size=30)
    s.rect(16, 110, 684, 41, PAPER, DARK, 2)
    stars(s, at, 130, 0, 6, 15)
    s.add(wheel(at(6 * TURN), 110, round_(380), 6, look=-1))
    for i in range(1, 7):
        x = at(i * TURN)
        y = 250 if i != 4 else 262
        s.rect(x - 25, y - 34, 50, 68, CREAM, DARK, 2, r=5)
        s.add(fraction(x, y, (i, 4), 26, colour=RUST if i > 4 else INK))
    s.save('05', lang, t['on'])

    # 6: the last star
    s = Sheet(700, 400)
    shop(s, 520)
    s.add(guest('anton', 585, 548, 1.9, -1, -58))
    unit = 380
    at = lambda v: 440 - unit * (5 - float(v))                                      # noqa: E731
    s.rect(-20, 250, 492, 20, '#e2bd86', DARK, 2.4)
    s.rect(-20, 270, 470, 150, '#c99a62', DARK, 2.4)
    for n in (4, 5):
        s.add(f'<circle cx="{at(n)}" cy="261" r="7.5" fill="{GOLD}" stroke="{DARK}" stroke-width="2"/>')
        s.rect(at(n) - 17, 278, 34, 38, CREAM, DARK, 2, r=5)
        s.text(at(n), 306, str(n), size=27, bold=True)
    s.rect(-20, 236, 492, 15, PAPER, DARK, 1.8)
    stars(s, at, 243, 16, 20, 8)
    s.add(star(584, 298, 13))
    s.path('M448 222 Q520 140 580 276', stroke=INK, width=3, opacity=0, extra='stroke-dasharray="4 8" stroke-linecap="round"')
    s.path('M592 274 Q616 180 650 214', stroke=INK, width=3, opacity=0, extra='stroke-dasharray="4 8" stroke-linecap="round"')
    s.add(wheel(654, 250, round_(unit), .8, h=52))
    s.save('06', lang, t['head'])

    # 7: at home
    s = Sheet(700, 270)
    cloth(s, '#dfe8d2')
    unit = 560
    at = lambda v: 70 + unit * float(v)                                             # noqa: E731
    s.rect(24, 138, 652, 90, '#fffdf4', DARK, 2.2)
    for i in range(4):
        s.line(at(i * TURN), 138, at(i * TURN), 176, INK, 4.5)
    x, r = at(3 * TURN), round_(unit)
    s.add(f'<circle cx="{x}" cy="{138 - r:.1f}" r="{r:.1f}" fill="#c9503f" stroke="{INK}" stroke-width="2.6"/>')
    s.rect(x - 5, 138 - r * .9, 10, r * .9, '#fff6d8', INK, 1.8)
    s.arrow(x + r + 14, 138 - r, x + r + 66, 138 - r, INK, 3.4)
    s.save('07', lang, t['home'])


both(draw, TEXT)
