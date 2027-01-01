"""The pictures of S2 2.4: ivy hides the white line between 400 and 500, and a snail sits on it at 430.

The hops of Alice are half as wide as a step of the line, and the twig is exactly as wide. hops() gives the places where the hops land, and the asserts compare them with the words of the tale.
"""
from math import cos, sin

import kit
from lane import CREAM, DARK, GOLD, INK, RUST, WILLOW, WILLOW_EDGE, hanno, wall, willow
from sheet import Sheet, both

FROM, TO, SNAIL, LATER = 400, 500, 430, 431
SMALL, RIGHT = 5, 10                                                             # how wide a hop of Alice and a twig are, in ones of the line


def hops(width, n=10):
    return [FROM + width * i for i in range(1, n + 1)]


assert hops(RIGHT)[-1] == TO and hops(RIGHT)[2] == SNAIL                         # the tenth twig ends at 500, and the third one at the snail
assert hops(SMALL)[-1] == 450 and hops(SMALL)[5] == SNAIL                        # her tenth hop ends in the middle, and her sixth one, 460, at the snail
assert hops(RIGHT)[4] - FROM == TO - hops(RIGHT)[4] == 50 and LATER == SNAIL + 1

X0, UNIT, Y = 72, 5.2, 262                                                       # where 400 stands, and how wide one is


def at(n):
    return X0 + (n - FROM) * UNIT


def leaf(x, y, k, turn, colour):
    return f'<path transform="translate({x:.1f} {y:.1f}) rotate({turn:.0f}) scale({k:.2f})" d="M0 16 L-6 5 L-18 7 L-12 -5 L-15 -15 L-4 -11 L0 -20 L4 -11 L15 -15 L12 -5 L18 7 L6 5 Z M0 14 V-12" fill="{colour}" stroke="#2f5a34" stroke-width="1.5" stroke-linejoin="round"/>'


def ivy(lifted=False):
    """The leaves over the wall between the two thick marks. lifted: they have all flown up, and the line is free."""
    g, greens = '', ('#4f8a4b', '#5f9a55', '#437a45', '#6ba35c')
    left, right = at(FROM) + 44, at(TO) - 44
    for row in range(5):
        for i in range(17):
            x = left + (right - left) * (i + .5 * (row % 2)) / 16.5
            y = Y - 34 + 21 * row
            if lifted:
                x, y = x + 20 * sin(2.1 * i + row), Y - 130 - 27 * row + 16 * cos(1.7 * i + 2 * row)
                if (i + row) % 3:
                    continue
            g += leaf(x, y, .98, 34 * sin(5 * i + 3 * row), greens[(i * 3 + row) % 4])
    return g


def snail(x, y, k=1.0, out=True):
    """A snail that creeps to the right; (x, y) is the middle of its foot. out=False: only the shell."""
    g = f'<g transform="translate({x:.1f} {y}) scale({k})" stroke="{DARK}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round">'
    if out:
        g += '<path d="M-36 0 Q-20 -10 0 -9 L22 -11 Q24 -28 33 -28 Q43 -27 41 -14 Q39 0 26 0 Z" fill="#e6cfa2"/><path d="M33 -27 L29 -42 M37 -27 L42 -41" fill="none"/>'
        g += f'<circle cx="29" cy="-43" r="2.6" fill="{INK}"/><circle cx="42" cy="-42" r="2.6" fill="{INK}"/><path d="M33 -12 q4 2 6 -1" fill="none"/>'
    return g + '<circle cx="0" cy="-23" r="21" fill="#d98a4a"/><path d="M0 -23 q5 -5 7 1 q1 8 -8 8 q-10 -1 -9 -11 q2 -11 13 -10 q12 2 12 14" fill="none"/></g>'


def scene(s, numbers=(400, 500), cover=True, people=(), before='', shift=SNAIL, out=True):
    """The wall with the ivy and the snail on top of it, and people behind the wall."""
    s.rect(0, 0, s.w, Y, '#dff0f4')
    s.path(f'M0 {Y - 110} Q{s.w * .3} {Y - 150} {s.w * .6} {Y - 115} T{s.w} {Y - 122} V{Y} H0 Z', fill='#c6d9c0')
    s.add(willow(30, Y - 42, .95))
    for who, x, look, arm in people:
        s.add(kit.person(who, x, Y + 26, 1.55, look, arm))
    s.add(before)
    here = wall(s, X0, Y, 100 * UNIT, FROM, TO, numbers=list(numbers))
    assert abs(here(SNAIL) - at(SNAIL)) < .01
    s.rect(0, Y + 62, s.w, s.h - Y - 62, '#b7cf96')
    s.add(ivy(not cover))
    s.add(snail(at(shift), Y - 46 if cover else Y - 40, .95, out))


def twig(s, a, b, y, dark=False):
    """A thin peeled twig that reaches from a to b."""
    s.rect(at(a) + 1, y - 7, at(b) - at(a) - 2, 14, '#8fa04e' if dark else WILLOW, WILLOW_EDGE, 2.4, r=5)
    s.line(at(a) + 14, y - 2, at(b) - 16, y - 2, CREAM, 1.6)


def beside(s):
    """From near by: the end of the ivy, the thick mark 500, and the twig under the ten tiny ticks up to the next thin mark."""
    x, unit = 196, 28
    s.rect(0, 0, s.w, Y, '#dff0f4')
    s.path(f'M0 {Y - 130} Q{s.w * .4} {Y - 170} {s.w} {Y - 120} V{Y} H0 Z', fill='#c6d9c0')
    s.add(kit.person('oliver', 540, Y + 70, 2.3, -1, -34))
    there = wall(s, x, Y, RIGHT * unit, TO, TO + RIGHT, numbers=[TO], size=26)
    s.rect(0, Y + 62, s.w, s.h - Y - 62, '#b7cf96')
    a, b = there(TO), there(TO + RIGHT)
    s.rect(a + 1, Y + 9, b - a - 2, 15, WILLOW, WILLOW_EDGE, 2.4, r=6)
    s.line(a + 16, Y + 14, b - 18, Y + 14, CREAM, 1.8)
    for row in range(5):
        for i in range(5):
            s.add(leaf(6 + 34 * i - 12 * (row % 2), Y - 46 + 30 * row, 1.5, 34 * sin(5 * i + 3 * row), ('#4f8a4b', '#5f9a55', '#437a45', '#6ba35c')[(i * 3 + row) % 4]))


def pointer(s, n, y1, y2):
    s.line(at(n), y1, at(n), y2, GOLD, 4, '5 6')
    s.poly([(at(n), y2 + 11), (at(n) - 9, y2 - 5), (at(n) + 9, y2 - 5)], fill=GOLD, stroke=DARK, width=1.5)


def tag(s, x, y, word, w=58):
    s.rect(x - w / 2, y - 22, w, 30, '#fffdf7', DARK, 2, r=5)
    s.text(x, y, word, size=22, bold=True)


TEXT = {
    'en': dict(where='Ivy covers a wall with a white line between the thick marks 400 and 500, and a snail sits on top, nearer to 400', small='Ten small hops over the ivy start at 400, the sixth ends under the snail and the tenth in the middle of the ivy',
               twig='From near by: a twig lies under the white line beside the ivy, and it reaches from 500 over ten tiny ticks to the next thin mark', three='Three equal twigs lie end to end from 400 to the place under the snail',
               ten='Ten equal twigs lie end to end over the ivy, from 400 to 500', sneeze='Hanno the donkey sneezes, the ivy flies up, and under the snail is the third thin mark after 400',
               home='A strip of paper has the numbers 0 and 100 at its ends, and below it lie a pencil and a pile of ten cards'),
    'vi': dict(where='Dây thường xuân phủ kín đoạn tường có đường sơn trắng giữa hai vạch to 400 và 500, một con ốc sên nằm ở trên, gần 400 hơn', small='Mười bước nhảy ngắn trên lá bắt đầu từ 400, bước thứ sáu tới chỗ ốc sên, bước thứ mười mới tới giữa đám lá',
               twig='Nhìn gần: một mẩu cành liễu nằm dưới đường sơn trắng, cạnh đám lá, dài đúng từ 500 qua mười vạch bé tí tới vạch nhỏ kế tiếp', three='Ba cành liễu bằng nhau đặt nối nhau từ 400 tới chỗ ốc sên',
               ten='Mười cành liễu bằng nhau đặt nối nhau trên đám lá, từ 400 tới 500', sneeze='Chú lừa Hanno hắt hơi, lá thường xuân bay lên, dưới chỗ ốc sên là vạch nhỏ thứ ba sau số 400',
               home='Một băng giấy có số 0 và số 100 ở hai đầu, bên dưới là một cái bút chì và một chồng mười lá bài'),
}


def draw(lang, t, num):
    # 1: where is the snail?
    s = Sheet(700, 360)
    scene(s, people=(('alice', 420, -1, 20),))
    s.save('01', lang, t['where'])

    # 2: ten hops that are too small
    s = Sheet(700, 360)
    scene(s, people=(('alice', 470, -1, 0),))
    start = FROM
    for n in hops(SMALL):
        arc = f'M{at(start):.1f} {Y + 16} Q{(at(start) + at(n)) / 2:.1f} {Y - 34} {at(n):.1f} {Y + 16}'
        s.add(f'<path d="{arc}" fill="none" stroke="{DARK}" stroke-width="7" stroke-linecap="round"/><path d="{arc}" fill="none" stroke="#fff2a8" stroke-width="4" stroke-linecap="round"/>')
        start = n
    tag(s, at(hops(SMALL)[-1]), Y + 52, '500')
    s.save('02', lang, t['small'])

    # 3: a twig as wide as a step
    s = Sheet(700, 360)
    beside(s)
    s.save('03', lang, t['twig'])

    # 4: three twigs
    s = Sheet(700, 360)
    scene(s, people=(('oliver', 380, -1, -10), ('alice', 500, -1, 10)))
    start = FROM
    for i, n in enumerate(hops(RIGHT)[:3]):
        twig(s, start, n, Y + 8, i % 2)
        start = n
    pointer(s, SNAIL, Y - 40, Y - 12)
    s.save('04', lang, t['three'])

    # 5: ten twigs
    s = Sheet(700, 360)
    scene(s, people=(('oliver', 400, 1, -10), ('alice', 520, 1, 10)))
    start = FROM
    for i, n in enumerate(hops(RIGHT)):
        twig(s, start, n, Y + 8, i % 2)
        start = n
    s.save('05', lang, t['ten'])

    # 6: the ivy flies up
    s = Sheet(700, 400)
    k = 1.9
    scene(s, cover=False, before=hanno(560, Y - 46 + 68 * k, k, -1), out=False)
    pointer(s, SNAIL, Y - 40, Y - 20)
    s.add(f'<path d="M382 {Y - 76} l-34 -12 M380 {Y - 62} l-40 2 M384 {Y - 90} l-26 -24" stroke="{RUST}" stroke-width="4" stroke-linecap="round"/>')
    s.save('06', lang, t['sneeze'])

    # 7: a strip at home
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#e9d3ac')
    s.rect(40, 54, 620, 50, '#fff7dc', DARK, 2.4)
    s.text(50, 88, '0', at='start', size=26, bold=True)
    s.text(650, 88, '100', at='end', size=26, bold=True)
    for i in range(10):
        s.rect(552 + 1.6 * i, 140 - 1.6 * i, 60, 88, '#fffdf7', DARK, 1.6, r=6)
    x, y = 552 + 1.6 * 9, 140 - 1.6 * 9
    s.rect(x + 8, y + 8, 44, 72, '#9cc3d8', r=4)
    s.poly([(x + 30, y + 20), (x + 44, y + 44), (x + 30, y + 68), (x + 16, y + 44)], fill='#fffdf7')
    s.add(f'<g transform="translate(330 168) rotate(-16)" stroke="{DARK}" stroke-width="2" stroke-linejoin="round"><path d="M-80 -8 H66 L90 0 L66 8 H-80 Z" fill="{GOLD}"/><path d="M66 -8 L90 0 L66 8 Z" fill="#f0d9b0"/><path d="M82 -3 L90 0 L82 3 Z" fill="{INK}"/></g>')
    s.save('07', lang, t['home'])


both(draw, TEXT)
