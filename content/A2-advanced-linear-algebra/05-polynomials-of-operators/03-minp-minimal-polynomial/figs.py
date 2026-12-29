"""The pictures of tale 5.3: Oliver after two hundred turns, two starts and two recipes, and the gauge as a witness."""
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


def slip(x, y, v, name='', c=INK, w=48, d=25, size=20):
    h = d*len(v)+12
    b = [rect(x-w/2, y-h/2, w, h, PAPER, f'rx="3" stroke="{c}" stroke-width="2"')]
    return b+[text(x, y-h/2+d*(i+.5)+13, minus(n), size, c, 'middle', 'font-weight="700"') for i, n in enumerate(v)]+[text(x, y-h/2-8, name, 16, IRON)]


def dials(x, y, n, r=17, step=46, quiet=()):
    b = []
    for i, k in enumerate(n):
        a = radians(-130+260*k/10); u = x+i*step; c = IRON if i in quiet else INK
        b += [dot(u, y, r, '#aab0b4' if i in quiet else PAPER, f'stroke="{INK}" stroke-width="2.4"'), line(u, y, u+r*.72*sin(a), y-r*.72*cos(a), c, 2.2), dot(u, y, 2.4, c)]
        if i not in quiet:
            b += [f'<path d="M{u-r-5:.1f} {y-9} q-5 9 0 18 M{u+r+5:.1f} {y-9} q5 9 0 18" fill="none" stroke="{GOLD}" stroke-width="2.4" stroke-linecap="round"/>']
    return b


def sit(x, y, s):
    """Oliver sits on the floor with his back against the iron and looks at his hands."""
    b = [line(x, y-56*s, x-3*s, y-12*s, PAPER, 32*s), line(x, y-54*s, x-3*s, y-12*s, '#2f6f8f', 27*s)]
    b += [line(x-13*s, y-k*s, x+11*s, y-k*s, '#ffffff', 3*s, 'opacity=".75"') for k in (22, 34, 46)]
    b += [f'<path d="M{x} {y-9*s} L{x+34*s} {y-34*s} L{x+58*s} {y-5*s}" fill="none" stroke="#4a4a55" stroke-width="{10*s}" stroke-linecap="round" stroke-linejoin="round"/>', line(x+56*s, y-4*s, x+68*s, y-4*s, INK, 8*s)]
    b += [line(x+4*s, y-52*s, x+32*s, y-52*s, PAPER, 12*s), line(x+4*s, y-52*s, x+32*s, y-52*s, '#2f6f8f', 8.5*s), dot(x+37*s, y-54*s, 6*s, '#e79a80'), dot(x+34*s, y-46*s, 5.4*s, '#e79a80')]
    b += [dot(x+3*s, y-80*s, 18*s, '#f0cba8'), f'<path d="M{x-16*s} {y-80*s} A19 19 0 0 1 {x+20*s} {y-88*s} L{x+8*s} {y-89*s} L{x+4*s} {y-104*s} L{x-2*s} {y-90*s} L{x-12*s} {y-76*s} Z" fill="#8a5a2b"/>']
    b += [dot(x+9*s, y-79*s, 1.9*s, INK), dot(x+16*s, y-79*s, 1.9*s, INK), line(x+8*s, y-69*s, x+15*s, y-70*s, INK, 1.6)]
    return b


if __name__ == '__main__':
    # ---- 1: after two hundred turns
    W, H = 760, 430
    b = [rect(0, 0, W, H, BRICK), rect(0, 372, W, 58, FLOOR)]
    b += [line(0, y, W, y, '#4d3a33', 1.2) for y in range(28, 370, 34)]
    b += [rect(176, 26, 420, 346, DARK, f'rx="12" stroke="{INK}" stroke-width="4"')]+dials(222, 76, (5, 5, 5, 5, 8, 2, 3.4, 6.6), 19, 47, (0, 1, 2, 3))
    b += [f'<circle cx="390" cy="270" r="150" fill="{GOLD}" opacity=".12"/>']
    cx, cy, ax, ay = 430, 236, 78, -30
    b += [dot(cx, cy, 50, IRON, f'stroke="{INK}" stroke-width="3"')]+[dot(cx+40*cos(radians(t)), cy+40*sin(radians(t)), 3.4, DARK) for t in range(0, 360, 45)]
    b += [line(cx-ax, cy-ay, cx+ax, cy+ay, INK, 19), line(cx-ax, cy-ay, cx+ax, cy+ay, '#9aa2aa', 13), dot(cx, cy, 15, INK), dot(cx, cy, 7, GOLD)]
    b += [line(cx-ax-13, cy-ay, cx-ax+13, cy-ay, WOOD, 13), line(cx+ax-13, cy+ay, cx+ax+13, cy+ay, WOOD, 13)]
    b += sit(262, 384, 1.12)
    # the brake lever: twenty rows are gone
    b += [line(100, 372, 78, 118, INK, 17), line(100, 372, 78, 118, '#8a6a45', 11)]
    for r in range(10):
        for k in range(5):
            b += [line(94+r*.72+k*2.2-4.4, 278+r*8.4, 94.5+r*.72+k*2.2-4.4, 283+r*8.4, PAPER, 1.1)]
    b += [person(DUNMIRRA, 42, 376, 1.04, 1, 34), person('alice', 656, 376, 1.1, -1, 18), person('abel', 536, 376, 1.08, -1, -50)]
    b += [dot(716, 366, 42, GOLD, 'opacity=".4"'), cat(718, 398, .85, INK, -1), dot(724, 366, 3.4, RED), line(716, 362, 733, 371, RED, 3)]
    save('1-tired.svg', W, H, b, 'The hall by night. Oliver sits on the floor with his back against the iron of Number Eight and looks at his red hands. The long crank above him stands still. Four of the eight dials point straight up and are grey, and the four others tremble. Dunmirra holds the brake lever, where only the lowest third still has strokes of chalk. Alice, the professor and the cat stand on the right')

    # ---- 2: two starts and two recipes
    W, H = 760, 400
    b = [rect(0, 0, W, H, '#f6f1e3')]
    A, B = '#7a4a72', BLUE
    Q = [['1', '0', '1'], ['0', '1', '0'], ['−1', '0', '0'], ['0', '−1', '0']]

    def three(x, y, v, dead):
        g = []
        for i, n in enumerate(v):
            c = GREEN if dead[i] else RED
            g += [rect(x-66+i*46, y-21, 40, 42, PAPER, f'rx="5" stroke="{c}" stroke-width="2.4"'), text(x-46+i*46, y+8, n, 22, c, 'middle', 'font-weight="700"')]
        return g
    b += [rect(24, 20, 712, 126, PAPER, f'rx="10" stroke="{RED}" stroke-width="2"'), rect(24, 166, 712, 214, PAPER, f'rx="10" stroke="{GREEN}" stroke-width="2"')]
    b += three(120, 84, Q[0], (0, 1, 0))+[arrow(196, 84, 470, 84, INK, 3, 12), text(332, 70, 'x² + x + 1', 24, INK, 'middle', 'font-weight="700"')]+three(556, 84, ('0', '1', '1'), (1, 0, 0))
    b += three(120, 226, Q[0], (0, 1, 0))+[arrow(196, 226, 470, 226, INK, 3, 12), text(332, 212, 'x', 24, INK, 'middle', 'font-weight="700"')]+three(556, 226, ('0', '1', '0'), (1, 0, 1))
    b += [arrow(196, 322, 470, 322, INK, 3, 12), text(332, 308, 'x² + 1', 24, INK, 'middle', 'font-weight="700"')]+three(120, 322, ('0', '1', '0'), (1, 0, 1))+three(556, 322, ('0', '0', '0'), (1, 1, 1))
    b += [f'<path d="M636 226 C706 226 706 274 556 274 L170 274 C60 274 30 282 44 312" fill="none" stroke="{IRON}" stroke-width="2.4" stroke-dasharray="3 6" stroke-linecap="round"/>', arrow(40, 306, 46, 318, IRON, 2.4, 10)]
    save('2-after.svg', W, H, b, 'Two rows. Above, the start 1 0 1 goes through the sum x² + x + 1, and 0 1 1 comes out, which is not nought. Below, the same start first goes through x, and 0 1 0 comes out, so the third dial is quiet. This then goes through x² + 1, and 0 0 0 comes out')

    # ---- 3: the gauge as a witness
    G, R = [7, 1, -4, 0, 4, -2, -1, 1], [0, 0, 0, 1, 1, 2, 1, 1]
    W, H = 760, 420
    b = [rect(0, 0, W, H, '#f6f1e3')]
    X = lambda k: 80+k*86
    for k, n in enumerate(G):
        on = R[k] > 0
        b += gauge(X(k), 66, 33, n, INK if on else '#a8a293')
        b += [text(X(k), 120, str(k), 17, IRON)]
        if on:
            b += [arrow(X(k), 128, X(k), 172, GREEN, 2.6, 9), rect(X(k)-20, 176, 40, 32, PAPER, f'rx="6" stroke="{GREEN}" stroke-width="2"'), text(X(k), 199, str(R[k]), 21, GREEN, 'middle', 'font-weight="700"')]
    y0, u = 314, 20
    b += [line(300, y0, 736, y0, INK, 2.4)]
    for k in range(3, 8):
        v = R[k]*G[k]; c = BLUE if v > 0 else RED
        if v:
            b += [rect(X(k)-22, y0-max(v, 0)*u, 44, abs(v)*u, c, f'opacity=".8" stroke="{INK}" stroke-width="1.6"')]
        b += [text(X(k), y0+(26 if v >= 0 else -10), minus(v), 21, c if v else INK, 'middle', 'font-weight="700"')]
    b += [text(180, y0-18, '0 + 4 − 4 − 1 + 1', 23, INK, 'middle', 'font-weight="700"'), text(180, y0+20, '= 0', 27, GREEN, 'middle', 'font-weight="700"')]
    save('3-witness.svg', W, H, b, 'Eight gauges in a row for the slips 0 to 7, with the numbers 7, 1, −4, 0, 4, −2, −1 and 1. Under the last five stand the numbers of the recipe, 1, 1, 2, 1, 1. Below, the parts 0, 4, −4, −1 and 1 are drawn as bars above and below a line, and their sum is nought')

    # ---- the play
    W, H = 460, 240
    b = [rect(0, 0, W, H, '#f6f1e3')]
    for k, v in enumerate(((1, 0, 1), (0, 1, 0), (-1, 0, 0), (0, -1, 0))):
        x = 52+k*78
        b += slip(x, 84, v, str(k))+[rect(x-21, 160, 42, 36, PAPER, f'rx="6" stroke="{INK}" stroke-width="2"'), text(x, 186, '?', 22, RED, 'middle', 'font-weight="700"')]
    b += [text(344, 92, '=', 28, INK, 'middle', 'font-weight="700"')]+slip(404, 84, (0, 0, 0), '', GREEN)
    save('play-still.svg', W, H, b, 'Four slips with the numbers 0 to 3, on them 1 0 1, then 0 1 0, then −1 0 0, then 0 −1 0. Under each is a box with a question mark, and after the equals sign stands the slip 0 0 0')
