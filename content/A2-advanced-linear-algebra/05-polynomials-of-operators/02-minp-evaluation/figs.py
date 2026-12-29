"""The pictures of tale 5.2: four slips and one pot, three starts on the trainer, and the great crank."""
from math import cos, radians, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text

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


def plate(x, y, rows, s=1.0, c=GOLD):
    """A brass plate with two rows. (x, y) is the middle."""
    w, h = 74*s, 60*s
    b = [rect(x-w/2, y-h/2, w, h, c, f'rx="5" stroke="{INK}" stroke-width="2"')]
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            b += [text(x+(j-.5)*32*s, y+(i-.5)*26*s+7*s, minus(v), 21*s, INK, 'middle', 'font-weight="700"')]
    return b


def slip(x, y, v, name, c=INK):
    b = [rect(x-29, y-38, 58, 76, PAPER, f'stroke="{c}" stroke-width="2"')]
    return b+[text(x, y-9+i*30, minus(n), 23, c, 'middle', 'font-weight="700"') for i, n in enumerate(v)]+[text(x, y-48, name, 17, IRON)]


def dials(x, y, n, r=17, step=46):
    b = []
    for i, k in enumerate(n):
        a = radians(-130+260*k/10); u = x+i*step
        b += [dot(u, y, r, PAPER, f'stroke="{INK}" stroke-width="2.4"'), line(u, y, u+r*.72*sin(a), y-r*.72*cos(a), INK, 2), dot(u, y, 2.4, INK)]
    return b


if __name__ == '__main__':
    # ---- 1: four slips and one pot
    W, H = 760, 400
    S, F = [(1, 0), (1, 1), (2, 1), (3, 2)], [-1, 1, 0, 1]
    b = [rect(0, 0, W, H, '#f6f1e3')]
    X = [80, 258, 436, 614]
    for k, x in enumerate(X):
        b += slip(x, 84, S[k], str(k))
        if k < 3:
            b += [arrow(x+34, 84, x+51, 84, INK, 2.4, 9), arrow(X[k+1]-55, 84, X[k+1]-34, 84, INK, 2.4, 9)]+plate(x+89, 84, [(1, 1), (1, 0)], .94)
        on = F[k] != 0; c = (RED if F[k] < 0 else GREEN) if on else '#b9b2a2'
        b += [arrow(x, 128, 330+(x-347)*.18, 282, c, 4 if on else 1.6, 13 if on else 8), dot(x+(330+(x-347)*.18-x)*.42, 128+154*.42, 19, PAPER, f'stroke="{c}" stroke-width="2.4"'), text(x+(330+(x-347)*.18-x)*.42, 128+154*.42+7, minus(F[k]), 21, c, 'middle', 'font-weight="700"')]
    b += [poly([(262, 286), (424, 286), (410, 376), (276, 376)], IRON, f'stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"'), rect(252, 278, 182, 12, DARK, 'rx="5"')]
    b += [arrow(420, 334, 486, 334, INK, 3, 12)]+slip(530, 338, (3, 3), '', RED)
    b += [text(660, 346, 'x³ + x − 1', 25, INK, 'middle', 'font-weight="700"')]
    save('1-slips.svg', W, H, b, 'Four slips in a row with the numbers 0 to 3 above them, 1 0, then 1 1, then 2 1, then 3 2, and between them the brass plate with the rows 1 1 and 1 0. From each slip an arrow goes down into one pot. The numbers on the arrows are −1, 1, 0 and 1. Out of the pot comes the slip 3 3, and beside it stands x³ + x − 1')

    # ---- 2: three starts
    W, H = 760, 256
    b = [rect(0, 0, W, H, '#f6f1e3')]
    u = 27
    for v, ox in (((1, 0), 60), ((0, 1), 300), ((1, 1), 540)):
        oy = 200
        b += [line(ox+k*u, oy, ox+k*u, oy-5*u, '#d8d2c2', .8) for k in range(8)]+[line(ox, oy-k*u, ox+7*u, oy-k*u, '#d8d2c2', .8) for k in range(6)]
        f = (v[0]+v[1], v[0]); m = (3*f[0]*u, 3*f[1]*u); L = (m[0]**2+m[1]**2)**.5; nx, ny = -m[1]/L*9, -m[0]/L*9
        b += [arrow(ox, oy, ox+m[0], oy-m[1], RED, 6, 18)]+[line(ox+m[0]*k/3-nx*.7, oy-m[1]*k/3-ny*.7, ox+m[0]*k/3+nx*.7, oy-m[1]*k/3+ny*.7, RED, 2.4) for k in (1, 2)]
        b += [arrow(ox+nx, oy+ny, ox+m[0]/3+nx, oy-m[1]/3+ny, INK, 3, 10), dot(ox, oy, 4, INK), dot(ox+v[0]*u, oy-v[1]*u, 6.5, BLUE), text(ox+3.5*u, 238, f'{v[0]}, {v[1]}', 22, BLUE, 'middle', 'font-weight="700"')]
    save('2-threefold.svg', W, H, b, 'Three grids. In each a blue dot shows the start, 1 0, then 0 1, then 1 1. A thin black arrow shows the first beat, 1 1, then 1 0, then 2 1. A thick red arrow in the same direction is three times as long')

    # ---- 3: the great crank
    W, H = 760, 470
    b = [rect(0, 0, W, H, BRICK), rect(0, 412, W, 58, FLOOR)]
    b += [line(0, y, W, y, '#4d3a33', 1.2) for y in range(30, 410, 34)]
    b += [rect(196, 30, 416, 382, DARK, f'rx="12" stroke="{INK}" stroke-width="4"')]+dials(243, 78, (5, 1, 8, 5, 7, 3, 2, 6), 19, 46.5)
    b += [f'<circle cx="400" cy="250" r="190" fill="{GOLD}" opacity=".10"/>']
    cx, cy, ax, ay = 394, 295, 80, 26
    b += [dot(cx, cy, 50, IRON, f'stroke="{INK}" stroke-width="3"')]+[dot(cx+40*cos(radians(t)), cy+40*sin(radians(t)), 3.4, DARK) for t in range(0, 360, 45)]
    b += [line(cx-ax, cy-ay, cx+ax, cy+ay, INK, 19), line(cx-ax, cy-ay, cx+ax, cy+ay, '#9aa2aa', 13), dot(cx, cy, 15, INK), dot(cx, cy, 7, GOLD)]
    b += [line(cx-ax-13, cy-ay, cx-ax+13, cy-ay, WOOD, 13), line(cx+ax-13, cy+ay, cx+ax+13, cy+ay, WOOD, 13)]
    b += [person('abel', 272, 416, 1.12, 1, 40), person('oliver', 516, 416, 1.12, -1, 14)]
    # the cracked gauge on the wall
    b += gauge(664, 92, 38, 7, INK)+[line(640, 66, 662, 90, IRON, 1.6), line(662, 90, 672, 116, IRON, 1.6)]
    # the brake with the strokes
    b += [line(96, 412, 74, 168, INK, 17), line(96, 412, 74, 168, '#8a6a45', 11)]
    for r in range(11):
        for k in range(5): b += [line(75.5+r*1.55+k*2.2-5, 188+r*17, 76.2+r*1.55+k*2.2-5, 199+r*17, PAPER, 1.2)]
    b += [person(DUNMIRRA, 40, 416, 1.06, 1, 40), person('alice', 664, 416, 1.12, -1, 30)]
    b += [rect(612, 316, 26, 34, PAPER, f'stroke="{INK}" stroke-width="1.6" transform="rotate(-8 625 333)"'), dot(716, 412, 46, GOLD, 'opacity=".45"'), cat(720, 440, .85, INK, -1)]
    save('3-crank.svg', W, H, b, 'The hall by night. In the middle the dark case of Number Eight with a row of eight dials and a long crank with a handle at each end. The professor holds one end and Oliver the other. Dunmirra stands on the left with her hand on the brake lever, which is full of strokes of chalk. Alice holds a slip of paper on the right, the cat sits beside her, and a cracked gauge on the wall shows 7')

    # ---- the play
    W, H = 460, 240
    b = [rect(0, 0, W, H, '#f6f1e3')]
    for k in range(4):
        x = 62+k*92
        b += slip(x, 84, S[k], str(k))
        b += [text(x, 156, ('1', 'x', 'x²', 'x³')[k], 19, IRON), rect(x-22, 170, 44, 36, PAPER, f'rx="6" stroke="{INK}" stroke-width="2"'), text(x, 196, ('?', '1', '0', '1')[k], 22, RED if k == 0 else INK, 'middle', 'font-weight="700"')]
    b += [text(414, 100, '= ?', 32, RED, 'middle', 'font-weight="700"')]
    save('play-still.svg', W, H, b, 'Four slips, 1 0, 1 1, 2 1 and 3 2. Under them stand the jars 1, x, x², x³ and the numbers question mark, 1, 0, 1. What does the sum give?')
