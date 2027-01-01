"""The pictures of S5 2.4: a jug is a counter that stands up, a clock is one that is bent round, and a ruler is one for mice."""
# ruff: noqa: E501
import sys
from fractions import Fraction
from math import cos, pi, sin
from pathlib import Path

import kit
from cakes import CREAM, DARK, INK, RUST, cloth, counter, guest, shop, strip
from cakes import nail as brass
from landing import clock
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from nails import jug  # noqa: E402

WRONG, RIGHT, NAIL = Fraction(2, 4), Fraction(3, 4), Fraction(7, 10)
assert WRONG < RIGHT and 60 * Fraction(1, 4) == 15 and 60 * RIGHT == 45
RICE = '#f6ecc9'

TEXT = {
    'en': dict(listen='Oliver lies on the counter with an ear on the wood, Anton watches him, and at the far end of the counter stands a clock', jug='Alice beside a jug with five lines. The lowest is 0, the highest is 1, and the water stands at the line in the middle',
               lying='The jug lies on its side above a piece of the counter with nail 0 and nail 1, and the water ends in the middle between them', more='The jug with water up to the fourth line from below, and three steps from space to space',
               clocks='Two clocks with the large hand: on the first it has gone from the top to the 3, on the second from the top to the 9', ruler='A piece of a ruler, very large, from 0 to 1 centimetre with ten spaces, and a small nail from 0 to the seventh line behind 0',
               tick='Anton and Oliver look at the clock on the counter', home='A straight jar with a strip of paper beside it, folded into four equal parts'),
    'vi': dict(listen='Oliver nằm trên quầy, áp tai vào gỗ, bác Anton đứng nhìn, cuối quầy có một chiếc đồng hồ', jug='Alice đứng cạnh bình đong có năm vạch. Vạch thấp nhất là 0, vạch cao nhất là 1, nước đến vạch ở giữa',
               lying='Chiếc bình nằm ngang phía trên một đoạn quầy có đinh 0 và đinh 1, nước hết ở chính giữa hai đinh', more='Bình đong có nước đến vạch thứ tư từ dưới lên, và ba bước từ khoảng này sang khoảng kia',
               clocks='Hai chiếc đồng hồ có kim dài: ở chiếc thứ nhất kim đi từ trên cùng đến số 3, ở chiếc thứ hai kim đi từ trên cùng đến số 9', ruler='Một đoạn thước phóng thật to, từ 0 đến 1 cm có mười khoảng, và chiếc đinh nhỏ từ 0 đến vạch thứ bảy sau số 0',
               tick='Bác Anton và Oliver nhìn chiếc đồng hồ trên quầy', home='Chiếc lọ thẳng thành, bên cạnh là dải giấy gấp thành bốn phần bằng nhau'),
}


def table_clock(x, y, r, hour, minute):
    """The clock with two feet; (x, y) is the place where it stands."""
    return f'<path d="M{x - r * .5} {y - r * .25} L{x - r * .72} {y} M{x + r * .5} {y - r * .25} L{x + r * .72} {y}" stroke="{DARK}" stroke-width="{r * .16:.1f}" stroke-linecap="round"/>' + clock(x, y - r * 1.12, r, hour, minute)


def way(s, x, y, r, part):
    """The way of the large hand from the top, as an arc round the clock."""
    a = 2 * pi * float(part) - .07
    s.path(f'M{x} {y - r} A{r} {r} 0 {int(part > Fraction(1, 2))} 1 {x + r * sin(a):.1f} {y - r * cos(a):.1f}', stroke=RUST, width=9, opacity=0)
    b = 2 * pi * float(part)
    px, py = x + r * sin(b), y - r * cos(b)
    s.add(f'<path d="M0 0 L-9 -17 L9 -17 Z" fill="{RUST}" stroke="{CREAM}" stroke-width="1.5" transform="translate({px:.1f} {py:.1f}) rotate({360 * float(part) - 90:.1f})"/>')


def draw(lang, t, num):
    # 1: Oliver listens
    s = Sheet(700, 430)
    shop(s, 380)
    s.add(guest('anton', 400, 356, 1.6, -1, 40), table_clock(622, 282, 38, 7, 15))
    counter(s, 40, 280, 124)
    s.add(f'<g transform="translate(330 262) rotate(-90)">{kit.person("oliver", 0, 0, 1.75, 1, -75)}</g>')
    s.save('01', lang, t['listen'])

    # 2: is this enough?
    s = Sheet(700, 470)
    shop(s, 520, lamp=False)
    s.rect(-10, 430, 720, 90, '#c99a62', DARK, 2.4)
    s.add(kit.person('alice', 180, 560, 3, 1, 24), jug(390, 428, 150, 300, 4, WRONG, size=34))
    s.save('02', lang, t['jug'])

    # 3: what Oliver sees
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#f8ead0')
    at = counter(s, 90, 312, 400, last=1, front=118, size=32)
    s.add(f'<g transform="translate({at(0)} 44) rotate(90)">{jug(0, 0, 150, 400, 4, WRONG, labels=False)}</g>')
    s.path(f'M{at(WRONG)} 200 V330', stroke=RUST, width=3.4, opacity=0, extra='stroke-dasharray="7 5"')
    s.save('03', lang, t['lying'])

    # 4: one space more
    s = Sheet(700, 440)
    cloth(s)
    s.add(jug(270, 400, 160, 300, 4, RIGHT, size=34))
    for i in range(3):
        a, b = 400 - 75 * i, 400 - 75 * (i + 1)
        s.path(f'M196 {a} Q120 {(a + b) / 2} 190 {b + 2}', stroke=RUST, width=3.6, opacity=0, extra='stroke-linecap="round" stroke-dasharray="1 7.5"')
        s.poly([(200, b), (184, b - 7), (184, b + 9)], fill=RUST, stroke=CREAM, width=1.5)
        s.text(132, (a + b) / 2 + 9, str(i + 1), colour=RUST, size=26, bold=True)
    s.save('04', lang, t['more'])

    # 5: two clocks
    s = Sheet(700, 340)
    cloth(s, '#f3e6c8')
    for x, part, hour, minute in ((185, Fraction(1, 4), 7, 15), (515, Fraction(3, 4), 7, 45)):
        s.add(clock(x, 176, 112, hour, minute))
        way(s, x, 176, 132, part)
    s.save('05', lang, t['clocks'])

    # 6: the ruler for mice
    s = Sheet(700, 290)
    cloth(s)
    x0, unit = 70, 500
    at = lambda v: x0 + unit * float(v)                                             # noqa: E731
    s.rect(30, 130, 690, 130, '#f4c53a', DARK, 2.6)
    for i in range(13):
        s.line(at(Fraction(i, 10)), 131, at(Fraction(i, 10)), 200 if i % 10 == 0 else 174, INK, 4 if i % 10 == 0 else 3)
    for n in (0, 1):
        s.text(at(n), 242, str(n), size=36, bold=True)
    s.add(f'<path d="M{x0} 82 V124" stroke="{INK}" stroke-width="2"/><path d="M{x0} 84 h12 v12 H{at(NAIL) - 34} L{at(NAIL)} 104 L{at(NAIL) - 34} 112 H{x0 + 12} v12 h-12 Z" fill="#9fb0b8" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>')
    s.save('06', lang, t['ruler'])

    # 7: tick, tick
    s = Sheet(700, 430)
    shop(s, 520)
    s.add(guest('anton', 180, 480, 2.6, 1, -30), kit.person('oliver', 560, 470, 2.6, -1, 10))
    s.rect(-10, 350, 720, 20, '#e2bd86', DARK, 2.4)
    s.rect(-10, 370, 720, 110, '#c99a62', DARK, 2.4)
    s.add(table_clock(376, 350, 74, 7, 15), brass(376, 361))
    s.rect(358, 378, 36, 40, CREAM, DARK, 2, r=5)
    s.text(376, 408, '5', size=29, bold=True)
    s.save('07', lang, t['tick'])

    # 8: at home
    s = Sheet(700, 380)
    cloth(s, '#dfe8d2')
    high = 260
    s.add(f'<path d="M210 54 V{60 + high - 12} q0 12 12 12 h156 q12 0 12 -12 V54" fill="#eef7fa" stroke="#7aa9bb" stroke-width="6"/>')
    s.add(f'<path d="M213 290 q40 -12 90 -2 t84 -3 V{60 + high - 12} q0 9 -9 9 H222 q-9 0 -9 -9 Z" fill="{RICE}" stroke="#c9b98a" stroke-width="2"/>')
    s.add('<g transform="translate(440 320) rotate(-90)">')
    strip(s, 0, 0, high, 4, h=50)
    s.add('</g>')
    s.save('08', lang, t['home'])


both(draw, TEXT)
