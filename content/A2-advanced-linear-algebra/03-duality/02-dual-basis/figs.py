"""The pictures of A2 3.2: two levers, the lines of the two gauges, and what a lighter lever does to the lines of the other gauge."""
from math import cos, radians, sin

from kit import GREEN, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text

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


def field(x0, y0, k, nx, ny, lines, hot=None):
    """Dots of the settings, and the lines (a, b, value) where a*x+b*y has the value. The field is cut at its edge."""
    at = lambda x, y: (x0+k*x, y0-k*y)
    b = [rect(x0-k*.6, y0-k*(ny+.6), k*(nx+1.2), k*(ny+1.2), '#f6f1e3')]
    for a, c, v, col in lines:
        lo, hi, pts = -.6, (nx+.6, ny+.6), []
        for x in (lo, hi[0]):
            if c and lo <= (v-a*x)/c <= hi[1]:
                pts.append((x, (v-a*x)/c))
        for y in (lo, hi[1]):
            if a and lo <= (v-c*y)/a <= hi[0]:
                pts.append(((v-c*y)/a, y))
        if len(pts) >= 2:
            p, q = min(pts), max(pts)
            b.append(line(*at(*p), *at(*q), col, 3.4 if v == hot else 1.7, '' if v == hot else 'opacity=".75"'))
    b += [dot(*at(x, y), 3, IRON) for x in range(nx+1) for y in range(ny+1)]
    b += [text(at(x, 0)[0], y0+k*.6+18, str(x), 15) for x in range(nx+1)]+[text(x0-k*.6-10, at(0, y)[1]+5, str(y), 15) for y in range(ny+1)]
    return at, b


def lever(x, y, c, tip=(0, -58)):
    return [line(x, y, x+tip[0], y+tip[1], IRON, 8), dot(x+tip[0], y+tip[1], 11, c, f'stroke="{INK}" stroke-width="2.4"')]


def pump(x, y, a, b_, s=1.0):
    """The red pump with its dials on a and b_. (x, y) is the left upper corner."""
    b = lever(x+48, y, RED, (-10, -52))+lever(x+112, y, GREEN, (10, -52))
    b += [rect(x, y, 160, 92, '#b5533c', f'rx="10" stroke="{INK}" stroke-width="3"')]
    return b+gauge(x+42, y+46, 29, a, INK, -9, 9, 17)+gauge(x+118, y+46, 29, b_, INK, -9, 9, 17)


if __name__ == '__main__':
    # ---- 1: Wednesday evening, the oil
    W, H, FL = 760, 400, 330
    b = [rect(0, 0, W, H, BRICK), rect(0, FL, W, H-FL, '#4a4f57')]+[line(0, y, W, y, '#6a544a', 1.5) for y in range(20, FL, 20)]
    b += gauge(430, 74, 34, 5, IRON, -9, 9, 19)+gauge(526, 74, 34, 2, RED, -9, 9, 19)+gauge(622, 74, 34, -1, GREEN, -9, 9, 19)
    b += tin(430, 130, (1, 2), 26, 22, 15)+tin(526, 130, (1, -1), 26, 22, 15)+tin(622, 130, (-1, 2), 26, 22, 15)
    b += [line(676, FL+30, 692, 150, WOOD, 6), line(730, FL+30, 716, 150, WOOD, 6)]+[line(678+i*2, FL+6-34*i, 728-i*2, FL+6-34*i, WOOD, 4) for i in range(5)]+[person(ISOLKA, 700, 262, .95, -1, 40)]
    b += ['<path d="M20 356 C80 330 330 334 440 350 C540 344 610 362 640 378 C560 392 300 398 150 392 C60 392 0 376 20 356 Z" fill="#23262b"/>', '<path d="M90 362 C160 350 260 352 320 360" fill="none" stroke="#5d6570" stroke-width="4" stroke-linecap="round"/>']
    b += pump(56, 262, 3, 1)+[person('oliver', 262, 372, 1.1, -1, 22), person('alice', 356, 376, 1.1, 1, 40), person(DUNMIRRA, 456, 366, .98, 1), cat(560, 338, .7)]
    save('1-oil.svg', W, H, b, 'The red pump with a red and a green lever stands in a puddle of oil, and its dials are on 3 and 1. Isolka reads three gauges from the ladder. Number 7 shows 5, the gauge with the red rim shows 2, and the one with the green rim shows minus 1')

    # ---- 2: the lines of the two gauges and the two arrows
    W, H, K = 760, 400, 50
    b = []
    at, f = field(66, 330, K, 5, 4, [(1, -1, v, RED) for v in range(-4, 6)], 2)
    b += f+[arrow(*at(0, 0), *at(2, 1), RED, 5, 16), arrow(*at(2, 1), *at(4, 2), RED, 5, 16), arrow(*at(4, 2), *at(3, 1), GREEN, 5, 16), dot(*at(3, 1), 8, INK)]
    b += gauge(66+K*2.5, 48, 40, 2, RED, -5, 5, 22)
    at, f = field(444, 330, K, 5, 4, [(-1, 2, v, GREEN) for v in range(-5, 9)], -1)
    b += f+[arrow(*at(0, 0), *at(2, 1), RED, 5, 16), arrow(*at(2, 1), *at(4, 2), RED, 5, 16), arrow(*at(4, 2), *at(3, 1), GREEN, 5, 16), dot(*at(3, 1), 8, INK)]
    b += gauge(444+K*2.5, 48, 40, -1, GREEN, -5, 5, 22)
    save('2-levers.svg', W, H, b, 'Two fields of dots. In both, two red arrows lead from the corner to (4, 2), and one green arrow goes back to (3, 1). On the left red lines run in the direction of the green arrow, and the red gauge shows 2. On the right green lines run in the direction of the red arrow, and the green gauge shows minus 1')

    # ---- 3: the lighter lever
    b = []
    at, f = field(66, 330, K, 5, 4, [(1, -1, v, RED) for v in range(-4, 6)], 1)
    b += f+[arrow(*at(0, 0), *at(2, 1), RED, 5, 16), arrow(*at(2, 1), *at(4, 2), RED, 5, 16), arrow(*at(4, 2), *at(4, 3), GREEN, 5, 16), dot(*at(4, 3), 8, INK)]
    b += gauge(66+K*2.5-52, 48, 40, 1, RED, -5, 5, 22)+tin(66+K*2.5+52, 48, (1, -1))
    at, f = field(444, 330, K, 5, 4, [(.5, 0, v, RED) for v in range(3)], 2)
    b += f+[arrow(*at(0, 0), *at(2, 1), RED, 5, 16), arrow(*at(2, 1), *at(4, 2), RED, 5, 16), arrow(*at(4, 2), *at(4, 3), GREEN, 5, 16), dot(*at(4, 3), 8, INK)]
    b += gauge(444+K*2.5-52, 48, 40, 2, RED, -5, 5, 22)+tin(444+K*2.5+52, 48, ('½', 0))
    save('3-lighter.svg', W, H, b, 'The same field twice, with two red arrows to (4, 2) and a green arrow straight up to (4, 3). On the left the red lines are slanted, the green arrow goes from one line to the next, and the gauge with the label 1, −1 shows 1. On the right the red lines go straight up like the green arrow, and the gauge with the label ½, 0 shows 2')

    # ---- the play
    W, H = 460, 250
    b = [rect(0, 0, W, H, '#f6f1e3')]+pump(22, 118, 0, 0)
    at, f = field(262, 200, 40, 4, 3, [(1, -1, v, RED) for v in range(-3, 5)])
    b += f+[arrow(*at(0, 0), *at(2, 1), RED, 5, 15), arrow(*at(0, 0), *at(1, 1), GREEN, 5, 15)]+[*tin(102, 34, ('?', '?'))]
    save('play-still.svg', W, H, b, 'The pump with a red and a green lever. Beside it a field of dots with a red arrow to (2, 1) and a green arrow to (1, 1), and thin lines that run along the green arrow')
