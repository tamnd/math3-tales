"""The pictures of tale 5.4: one line on an iron door, a window for one number, and the stair on which everything cancels."""
from math import cos, radians, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, arrow, cat, line, person, save, text

DARK, FLOOR, STEAM, IRON, BRICK, TIN = '#3f454d', '#2f343b', '#eef2f3', '#6d7680', '#5b463e', '#c9ced3'
DUNMIRRA = ('clara', dict(h=158, coat='#4b5a52', hair='#3b3a36'))
ISOLKA = ('nell', dict(h=126, coat='#7b5a74', hair='#5b4634'))
IRMIRK = ('dealer', dict(coat='#3f4f5c', hair='#35302c'))


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {extra}/>'


def poly(pts, c, extra=''):
    return '<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)+f' Z" fill="{c}" {extra}/>'


def dot(x, y, r, c, extra=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" {extra}/>'


def minus(n):
    return str(n).replace('-', '−')


def gauge(x, y, r, n, rim=INK, lo=-10, hi=10, size=None, show=True):
    """A gauge with a hand. Nought is at the top when lo = -hi."""
    a = radians(-130+260*(n-lo)/(hi-lo))
    b = [dot(x, y, r, PAPER, f'stroke="{rim}" stroke-width="{max(2, r*.12):.1f}"')]
    b += [line(x+(r*.76)*sin(t), y-(r*.76)*cos(t), x+(r*.88)*sin(t), y-(r*.88)*cos(t), INK, 1.1) for t in (radians(-130+260*k/10) for k in range(11))]
    b += [line(x, y, x+r*.7*sin(a), y-r*.7*cos(a), INK, max(2, r*.07)), dot(x, y, max(2.5, r*.09), INK)]
    return b+([text(x, y+r*.68, minus(n), size or r*.5, INK, 'middle', 'font-weight="700"')] if show else [])


def tin(x, y, row, w=34, h=30, size=20, c=INK):
    """A label: a strip of tin with one window for each dial. (x, y) is the middle."""
    n = len(row); x0 = x-n*w/2
    b = [rect(x0-7, y-h/2-5, n*w+14, h+10, TIN, f'rx="4" stroke="{INK}" stroke-width="1.6"')]
    for i, v in enumerate(row):
        b += [rect(x0+i*w+3, y-h/2, w-6, h, PAPER, f'stroke="{INK}" stroke-width="1.2"'), text(x0+i*w+w/2, y+size*.35, minus(v), size, c)]
    return b


def pane(x, y, s, rows, c=INK, size=24):
    """A square with four windows. (x, y) is the corner at the top left."""
    b = [rect(x, y, 2*s, 2*s, TIN, f'rx="6" stroke="{INK}" stroke-width="3"')]
    for i, r in enumerate(rows):
        for k, v in enumerate(r):
            b += [rect(x+k*s+7, y+i*s+7, s-14, s-14, PAPER, f'stroke="{INK}" stroke-width="1.8"'), text(x+k*s+s/2, y+i*s+s/2+size*.35, v, size, c, 'middle', 'font-weight="700"')]
    return b


if __name__ == '__main__':
    # ---- 1: one line on the iron door
    W, H = 760, 430
    b = [rect(0, 0, W, H, BRICK), rect(0, 372, W, 58, FLOOR)]+[line(0, y, W, y, '#4d3a33', 1.2) for y in range(28, 370, 34)]
    b += [rect(196, 30, 392, 342, IRON, f'rx="8" stroke="{INK}" stroke-width="5"'), rect(212, 46, 360, 326, '#59626b', f'stroke="{INK}" stroke-width="1.6"')]
    b += [dot(x, y, 3.6, INK) for x in (204, 580) for y in range(50, 370, 40)]
    b += [text(392, 122, 'det(A · I − A) = det(0) = 0', 27, PAPER, 'middle', 'font-weight="700"'), line(240, 140, 546, 137, PAPER, 2.6), text(496, 172, 'Oliver, 26. 12.', 19, PAPER, 'middle', 'font-style="italic" transform="rotate(-4 496 172)"')]
    b += [rect(552, 218, 12, 46, INK, 'rx="5"')]
    b += [person('oliver', 300, 376, 1.12, 1, 62), rect(334, 236, 16, 7, PAPER, f'stroke="{INK}" stroke-width="1" transform="rotate(-50 340 240)"')]
    b += [person(DUNMIRRA, 60, 376, 1.05, 1, -46), person('abel', 146, 376, 1.08, 1, 20), person('alice', 650, 376, 1.1, -1, -46)]
    b += [dot(446, 362, 40, GOLD, 'opacity=".28"'), cat(446, 396, .85, INK, 1), dot(440, 364, 3.4, RED), line(433, 369, 448, 361, RED, 3)]
    save('1-line.svg', W, H, b, 'The iron door of the crank house. High up on it is written in chalk det(A · I − A) = det(0) = 0, underlined, and below it Oliver, 26. 12. Oliver points up at it. Dunmirra and the professor stand on the left, Alice on the right. The cat sits in front of the door and looks away from the line')

    # ---- 2: a window is for one number
    W, H = 760, 330
    b = [rect(0, 0, W, H, '#f6f1e3')]
    b += pane(60, 78, 100, (('t − 2', '−1'), ('−1', 't − 1')), INK, 25)
    b += [rect(67, 85, 86, 86, 'none', f'stroke="{RED}" stroke-width="5" rx="3"')]
    b += pane(520, 82, 84, (('2', '1'), ('1', '1')), BLUE, 28)
    b += [f'<path d="M604 74 C560 0 160 6 119 60" fill="none" stroke="{RED}" stroke-width="4"/>', arrow(119, 58, 109, 82, RED, 4, 16), line(343, 6, 377, 40, RED, 6), line(377, 6, 343, 40, RED, 6)]
    b += [text(160, 310, 't', 28, INK, 'middle', 'font-weight="700" font-style="italic"'), text(604, 310, 'A', 28, BLUE, 'middle', 'font-weight="700" font-style="italic"')]
    save('2-window.svg', W, H, b, 'On the left is a square with four windows, in them t − 2, −1, −1 and t − 1. The first window has a red frame. On the right is the plate A with its own four windows, 2, 1, 1 and 1. A red arrow wants to push the whole plate into the one window, and the arrow is crossed out')

    # ---- 3: the stair
    W, H = 760, 460
    b = [rect(0, 0, W, H, '#f6f1e3')]
    X = (200, 372)
    rows = [((0, 'A²', BLUE),), ((0, '−A²', BLUE), (1, 'AC', GREEN)), ((1, '−AC', GREEN),)]
    right = ('A²', '−3A', 'I')
    for i in range(3):
        y, d = 22+i*112, i*16
        b += [rect(56-d, y, 648+2*d, 82, '#dfe3e6', f'stroke="{INK}" stroke-width="2"'), rect(56-d, y+82, 648+2*d, 30, IRON, f'stroke="{INK}" stroke-width="2"')]
        b += [dot(u, y+97, 2.6, INK) for u in range(80, 700, 40)]
        b += [text(470, y+52, '=', 30, INK, 'middle', 'font-weight="700"'), rect(520, y+16, 116, 50, PAPER, f'rx="5" stroke="{INK}" stroke-width="2.4"'), text(578, y+50, right[i], 27, INK, 'middle', 'font-weight="700"')]
    for i, r in enumerate(rows):
        y = 22+i*112
        for k, s, c in r:
            b += [rect(X[k]-56, y+16, 112, 50, PAPER, f'rx="5" stroke="{c}" stroke-width="3"'), text(X[k], y+50, s, 27, c, 'middle', 'font-weight="700"')]
    for k, i, c in ((0, 0, BLUE), (1, 1, GREEN)):
        y = 22+i*112
        b += [f'<path d="M{X[k]-60} {y+41} C{X[k]-94} {y+60} {X[k]-94} {y+134} {X[k]-60} {y+153}" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round"/>']
    b += [text(372, 432, '0', 34, INK, 'middle', 'font-weight="700"'), text(470, 431, '=', 30, INK, 'middle', 'font-weight="700"'), text(594, 431, 'A² − 3A + I', 27, INK, 'middle', 'font-weight="700"')]
    b += [dot(200, 418, 34, GOLD, 'opacity=".4"'), cat(200, 450, .8, INK, 1), dot(194, 420, 3.2, RED), line(187, 425, 202, 417, RED, 3)]
    save('3-stair.svg', W, H, b, 'Three steps of an iron stair. On the top step: A² = A². On the middle step: −A² and AC on the left, −3A on the right. On the lowest step: −AC on the left, I on the right. A blue bow joins A² with −A², and a green bow joins AC with −AC. Below stands 0 = A² − 3A + I, and beside it sits the cat')

    # ---- the play
    W, H = 460, 240
    b = [rect(0, 0, W, H, '#f6f1e3')]
    b += pane(30, 50, 66, (('2', '1'), ('1', '1')), BLUE, 26)+[arrow(176, 116, 276, 116, INK, 3, 12), text(226, 98, 't² − ?t + ?', 21, RED, 'middle', 'font-weight="700"')]+pane(294, 50, 66, (('0', '0'), ('0', '0')), GREEN, 26)
    save('play-still.svg', W, H, b, 'The plate 2, 1, 1, 1 goes into the recipe t² less so many t plus a number. The two numbers are question marks. On the right all four windows show nought')
