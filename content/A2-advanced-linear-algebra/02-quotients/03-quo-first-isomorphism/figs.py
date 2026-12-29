"""The pictures of A2 2.3: the box with three levers, the wall with thirty-seven strokes, and one bundle on a string."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, arrow, cat, line, person, save, text

DARK, FLOOR, BRICK = '#3f454d', '#2f343b', '#5a4740'
GERDISK = ('officer', dict(h=146, coat='#3d4f6b', hair='#77736c'))
GILMIRK = ('magnus', dict(h=126, coat='#8a7345', hair='#6b4a2f'))


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {extra}/>'


def poly(pts, c, extra=''):
    return '<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)+f' Z" fill="{c}" {extra}/>'


def dot(x, y, r, c, extra=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" {extra}/>'


def minus(n):
    return str(n).replace('-', '−')
def dial(x, y, r, v, n=6):
    """A dial from 0 to n with the hand on v."""
    from math import cos, pi, sin
    turn = lambda q: pi*(1.25-1.5*q/n)
    b = [dot(x, y, r, '#fffdf7', f'stroke="{INK}" stroke-width="3"')]
    for q in range(n+1):
        a = turn(q)
        b += [line(x+cos(a)*r*.9, y-sin(a)*r*.9, x+cos(a)*r*.78, y-sin(a)*r*.78, INK, 1.6), text(x+cos(a)*r*.58, y-sin(a)*r*.58+4.5, str(q), 13, RED if q == v else INK, 'middle', 'font-weight="700"' if q == v else '')]
    a = turn(v)
    return b+[line(x, y, x+cos(a)*r*.42, y-sin(a)*r*.42, RED, 4), dot(x, y, 4, INK)]


def lever(x, y, v, c, s=1.0):
    """A lever with four notches from 0 (below) to 3 (above)."""
    b = [rect(x-6*s, y-90*s, 12*s, 96*s, '#23272c', f'rx="{5*s}"')]
    b += [text(x+24*s, y-28*s*q+4*s, str(q), 13*s, PAPER) for q in range(4)]
    return b+[rect(x-13*s, y-28*s*v-7*s, 26*s, 14*s, c, f'rx="{5*s}" stroke="{PAPER}" stroke-width="1.8"')]


if __name__ == '__main__':
    # ---- 1: the box with levers, ropes and dials
    W, H = 760, 410
    b = [rect(0, 0, W, H, DARK), rect(0, 352, W, 58, FLOOR), rect(196, 20, 368, 322, '#8b6a3c', f'rx="8" stroke="{INK}" stroke-width="3"')]
    xs = (260, 380, 500)
    for x, d, c in ((260, 310, BLUE), (380, 322, GOLD), (380, 438, GOLD), (500, 450, GREEN)):
        b += [f'<path d="M{x} 226 C{x} 190 {d} 200 {d} 146" fill="none" stroke="{PAPER}" stroke-width="7"/>', f'<path d="M{x} 226 C{x} 190 {d} 200 {d} 146" fill="none" stroke="{c}" stroke-width="4"/>']
    b += dial(316, 92, 54, 1)+dial(444, 92, 54, 3)
    for x, v, c in zip(xs, (0, 1, 2), (BLUE, GOLD, GREEN), strict=True):
        b += lever(x, 326, v, c)
    b += [person('oliver', 130, 400, 1.35, 1, 30), person('alice', 640, 402, 1.35, -1, 10), cat(66, 400, 1.0, INK, 1)]
    save('1-box.svg', W, H, b, 'A wooden box with three levers, which stand on 0, 1 and 2, and with two dials, which show 1 and 3. A rope goes from the first lever to the left dial, a rope from the third lever to the right dial, and two ropes from the middle lever to both dials')

    # ---- 2: the wall of Gilmirk: the cells of the two dials with their settings
    W, H, C = 760, 430, 46
    b = [rect(0, 0, W, H, BRICK), rect(0, 398, W, 32, FLOOR)]
    b += [line(0, y, W, y, '#4d3c36', 2) for y in range(24, 398, 28)]
    X0, Y0 = 226, 344
    b += [rect(X0-44, 12, 7*C+58, 376, '#463732', 'rx="6"')]
    n = 0
    for p in range(7):
        for q in range(7):
            k = sum(0 <= p-m <= 3 and 0 <= q-m <= 3 for m in range(4))
            x, y = X0+C*p, Y0-C*q
            if not k:
                continue
            n += 1
            hot = (p, q) == (4, 3)
            b += [rect(x+2, y-C+2, C-4, C-4, '#ffe08a' if hot else '#f3ead6', f'rx="4" stroke="{RED if hot else INK}" stroke-width="{3.4 if hot else 1}"')]
            b += [dot(x+C/2+(i-(k-1)/2)*9.5, y-C/2, 3.8, INK) for i in range(k)]
    assert n == 37
    b += [text(X0+C*p+C/2, Y0+24, str(p), 16, PAPER) for p in range(7)]+[text(X0-20, Y0-C*q-C/2+6, str(q), 16, PAPER) for q in range(7)]
    b += [text(660, 92, '37', 50, PAPER, 'middle', 'font-weight="700"')]
    b += [person(GERDISK, 90, 416, 1.4, 1, 20), person(GILMIRK, 658, 416, 1.4, -1)]
    save('2-wall.svg', W, H, b, 'A field of seven by seven cells for the two dials, on a wall of bricks. Thirty-seven cells form a slanting band and hold one, two, three or four dots. The cell for 4 and 3 is marked and holds three dots. The other cells are missing')

    # ---- 3: one bundle on a string
    W, H = 760, 350
    b = [rect(0, 0, W, H, '#f6f1e3'), rect(0, 312, W, 38, '#d9d0ba')]
    b += [f'<path d="M40 74 C200 104 420 44 560 78" fill="none" stroke="{GREEN}" stroke-width="5"/>', arrow(560, 78, 606, 88, GREEN, 5, 14)]
    for i, s in enumerate(((3, 1, 2), (2, 2, 1), (1, 3, 0))):
        x = 34+182*i
        b += [rect(x, 92, 160, 196, '#5a636c', f'rx="6" stroke="{INK}" stroke-width="2"'), line(x+80, 70, x+80, 94, GREEN, 4)]
        for m, (v, c) in enumerate(zip(s, (BLUE, GOLD, GREEN), strict=True)):
            b += lever(x+26+48*m, 212, v, c)+[text(x+26+48*m, 260, str(v), 24, PAPER, 'middle', 'font-weight="700"')]
    b += dial(662, 92, 46, 4)+dial(662, 206, 46, 3)
    b += [text(210-5, 306, '−1 +1 −1', 15), text(392-5, 306, '−1 +1 −1', 15)]
    save('3-bundle.svg', W, H, b, 'Three slips on one green string with the settings 3 1 2, then 2 2 1, then 1 3 0. From slip to slip the first lever goes down, the second one up and the third one down. The string leads to two dials, which show 4 and 3 for all of them')

    # ---- the play
    W, H = 460, 240
    b = [rect(0, 0, W, H, DARK), rect(20, 12, 200, 216, '#8b6a3c', f'rx="8" stroke="{INK}" stroke-width="2.4"')]
    for x, v, c in zip((60, 116, 172), (1, 0, 0), (BLUE, GOLD, GREEN), strict=True):
        b += lever(x, 176, v, c, 1.3)
    b += [text(60, 214, '1!', 20, PAPER)]+dial(290, 90, 52, 4)+dial(402, 90, 52, 3)+[text(346, 200, '1 + ? = 4', 24, PAPER)]
    save('play-still.svg', W, H, b, 'The box with three levers. The first one is stuck on 1. The two dials must show 4 and 3. How must the other two levers stand?')
