"""The pictures of tale 3.5: Oliver behind the pump, the label that comes back on the belts, and two machines."""
from math import cos, radians, sin

from kit import BLUE, GOLD, INK, PAPER, RED, arrow, cat, line, person, save, text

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


def pot(x, y, n, s=1.0, c='#3a2f24', full=8):
    """A pot of glass with a scale, filled up to n. (x, y) is the middle."""
    w, h = 46*s, 58*s; f = max(0, min(h-4, (h-6)*n/full)) if n is not None else 0
    return [rect(x-w/2, y-h/2, w, h, PAPER, f'rx="5" opacity=".9" stroke="{INK}" stroke-width="2.4"'), rect(x-w/2+2, y+h/2-2-f, w-4, f, c, 'rx="3"')]+[line(x-w/2+2, y+h/2-2-(h-6)*k/4, x-w/2+9, y+h/2-2-(h-6)*k/4, IRON, 1.2) for k in range(1, 4)]


def belt(p, q, r=9, c='#8a6a4a', w=3):
    """A belt round two wheels: the upper half and the lower half."""
    (x1, y1), (x2, y2) = p, q; d = ((x2-x1)**2+(y2-y1)**2)**.5; nx, ny = -(y2-y1)/d*r, (x2-x1)/d*r
    return [line(x1+nx, y1+ny, x2+nx, y2+ny, c, w), line(x1-nx, y1-ny, x2-nx, y2-ny, c, w), dot(x1, y1, r-1, TIN, f'stroke="{INK}" stroke-width="1.6"'), dot(x2, y2, r-1, TIN, f'stroke="{INK}" stroke-width="1.6"')]


def between(p, q, t):
    return p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t


def tag(x, y, s, c, r=14, size=17):
    return [dot(x, y, r, PAPER, f'stroke="{c}" stroke-width="2.4"'), text(x, y+size*.35, minus(s), size, c, 'middle', 'font-weight="700"')]


if __name__ == '__main__':
    # ---- 1: Oliver behind the pump
    W, H, FL = 760, 400, 330
    b = [rect(0, 0, W, H, BRICK), rect(0, FL, W, H-FL, '#4a4f57')]+[line(0, y, W, y, '#6a544a', 1.5) for y in range(20, FL, 20)]
    b += [rect(356, 214, 404, 130, '#3a2f2a'), rect(356, 340, 404, 60, '#7d838a'), rect(340, 0, 22, 214, '#7b6257', f'stroke="{INK}" stroke-width="2"'), rect(340, 214, 420, 10, '#7b6257', f'stroke="{INK}" stroke-width="2"')]
    b += belt((326, 262), (500, 246), 8)+belt((326, 284), (566, 246), 8)+belt((326, 270), (632, 246), 8)
    for x, n in ((500, 5), (566, 8), (632, 1)):
        b += pot(x, 288, n, .95, '#a9772e', 9)
    b += gauge(712, 262, 26, 4, IRON, -9, 9, 16)+tin(712, 312, (1, 0, -1), 21, 20, 13)
    b += [rect(186, 262, 148, 84, '#b5533c', f'rx="10" stroke="{INK}" stroke-width="3"')]+gauge(224, 304, 27, 1, INK, -9, 9, 17)+gauge(294, 304, 27, 4, INK, -9, 9, 17)
    # Oliver lies on his stomach, his boots to the left
    b += [f'<g transform="translate(420 374) rotate(84)">{person("oliver", 0, 0, 1.2, -1, 62)}</g>', dot(628, 376, 10, GOLD, f'stroke="{INK}" stroke-width="2"'), f'<circle cx="628" cy="372" r="52" fill="{GOLD}" opacity=".25"/>']
    b += [person('alice', 136, 384, 1.02, 1, -20), rect(140, 372, 42, 24, PAPER, f'stroke="{INK}" stroke-width="1.6" transform="rotate(-6 160 384)"'), text(161, 391, '4', 18, INK, 'middle', 'font-weight="700" transform="rotate(-6 160 384)"')]
    b += [person(IRMIRK, 56, 376, 1.04, 1, 20), cat(246, 256, .7)]
    save('1-crawl.svg', W, H, b, 'A wall cut open. In front of it stands the red pump with its dials on 1 and 4, and Alice has a slip of paper with a 4 on the floor. Behind the wall, in a low dark space, Oliver lies on his stomach with a lamp. Before him are three pots with oil and a gauge with the label 1, 0, −1 that shows 4')

    # ---- 2: there and back
    W, H = 760, 520
    b = [line(20, 262, W-20, 262, '#c9c2b0', 2)]
    for j, y0 in enumerate((36, 304)):
        L, R, P, G = (110, y0+48), (110, y0+142), [(400, y0+24+72*k) for k in range(3)], (640, y0+96)
        for p, q in ((L, P[0]), (L, P[2]), (R, P[0]), (R, P[1])):
            b += belt((p[0]+38, p[1]), (q[0]-40, q[1]), 7, '#b7a48c', 2.4)
        c = RED if j else BLUE
        for k in (0, 2):
            p, q = (P[k][0]+30, P[k][1]), (G[0]-42, G[1])
            b.append(arrow(*(q if j else p), *(p if j else q), c, 3, 11))
        if not j:
            b += gauge(*L, 30, 3, INK, -9, 9, 18)+gauge(*R, 30, 1, INK, -9, 9, 18)
            for (x, y), n in zip(P, (4, 2, 3), strict=True):
                b += pot(x, y, n, 1, '#a9772e', 7)+[text(x+13, y-10, str(n), 19, INK, 'middle', 'font-weight="700"')]
            b += gauge(*G, 38, 1, IRON, -9, 9, 22)
            for p, q in ((L, P[0]), (L, P[2]), (R, P[0]), (R, P[1])):
                p, q = (p[0]+38, p[1]), (q[0]-40, q[1]); b.append(arrow(*between(p, q, .3), *between(p, q, .7), BLUE, 3, 11))
            b += tag(*between((R[0]+38, R[1]), (P[1][0]-40, P[1][1]), .84), '2', INK, 12, 15)
        else:
            b += [dot(*L, 30, PAPER, f'stroke="{INK}" stroke-width="3"'), dot(*R, 30, PAPER, f'stroke="{INK}" stroke-width="3"')]
            b += [text(L[0], L[1]+8, '0', 26, RED, 'middle', 'font-weight="700"'), text(R[0], R[1]+8, '1', 26, RED, 'middle', 'font-weight="700"')]
            for (x, y), n in zip(P, (1, 0, -1), strict=True):
                b += pot(x, y, None)+[text(x+2, y+9, minus(n), 24, RED, 'middle', 'font-weight="700"')]
            b += [dot(*G, 38, PAPER, f'stroke="{IRON}" stroke-width="4"'), text(G[0], G[1]+10, '?', 28, INK)]+tin(G[0]+8, G[1]+66, (1, 0, -1), 30, 26, 18, RED)
            for p, q, n, t in ((L, P[0], 1, .5), (L, P[2], -1, .84), (R, P[0], 1, .8), (R, P[1], 0, .84)):
                p, q = (p[0]+38, p[1]), (q[0]-40, q[1]); b.append(arrow(*between(p, q, t-.09), *between(p, q, .08), RED, 3, 11)); b += tag(*between(p, q, t), n, RED)
    save('2-belts.svg', W, H, b, 'The same mill twice. Above, blue arrows lead from the dials 3 and 1 to the pots with 4, 2 and 3 and to the gauge, which shows 1. Below, red arrows lead back from the label 1, 0, −1. At the left dial arrive 1 and −1, which make 0, and at the right dial arrive 1 and 0, which make 1')

    # ---- 3: two machines
    W, H = 760, 300
    b = []
    X = (70, 300, 530, 690)
    b += [rect(140, 54, 100, 150, '#8b8f86', f'rx="10" stroke="{INK}" stroke-width="3"'), rect(372, 54, 100, 150, '#8b8f86', f'rx="10" stroke="{INK}" stroke-width="3"')]
    for cx in (190, 422):
        b += [dot(cx-16, 116, 22, TIN, f'stroke="{INK}" stroke-width="2.4"'), dot(cx+18, 146, 17, TIN, f'stroke="{INK}" stroke-width="2.4"'), dot(cx-16, 116, 5, INK), dot(cx+18, 146, 4, INK)]
    b += gauge(X[0], 92, 28, 3, INK, -9, 9, 17)+gauge(X[0], 162, 28, 1, INK, -9, 9, 17)
    for k, n in enumerate((4, 2, 3)):
        b += pot(X[1]+6, 70+60*k, n, .82, '#a9772e', 7)
    for k, n in enumerate((7, 5)):
        b += pot(X[2], 96+66*k, n, .9, '#a9772e', 9)
    b += gauge(X[3], 128, 34, 12, IRON, -15, 15, 20)
    b += [arrow(24, 22, W-24, 22, BLUE, 4, 14), arrow(W-24, 284, 24, 284, RED, 4, 14)]
    b += tin(X[3]-6, 240, (1, 1), 34, 28, 19, RED)+tin(X[2]-124+18, 240, (1, 1, 2), 32, 28, 19, RED)+tin(X[0]+46, 240, (3, 3), 34, 28, 19, RED)
    b += [arrow(640, 240, 482, 240, RED, 2.6, 10), arrow(364, 240, 162, 240, RED, 2.6, 10)]
    save('3-two.svg', W, H, b, 'Two machines in a row. The dials are on 3 and 1, the three pots have 4, 2 and 3, the two bottles have 7 and 5, and the last gauge shows 12. Below, the label goes back from right to left: first 1, 1, then 1, 1, 2, and at the dials 3, 3')

    # ---- the play
    W, H = 460, 250
    b = [rect(0, 0, W, H, '#f6f1e3')]
    L, R, P, G = (58, 76), (58, 172), [(232, 52+72*k) for k in range(3)], (386, 98)
    for p, q in ((L, P[0]), (L, P[2]), (R, P[0]), (R, P[1])):
        b += belt((p[0]+34, p[1]), (q[0]-32, q[1]), 6, '#b7a48c', 2.4)
    b += gauge(*L, 28, 3, INK, -9, 9, 17)+gauge(*R, 28, 1, INK, -9, 9, 17)
    for (x, y), n in zip(P, (4, 2, 3), strict=True):
        b += pot(x, y, n, .95, '#a9772e', 7)+[line(x+24, y, G[0]-38, G[1], IRON, 2)]
    b += gauge(*G, 36, 9, IRON, -12, 12, 21)+tin(G[0], 166, (1, 1, 1), 30, 26, 18)+tin(58, 226, ('?', '?'), 30, 26, 18)
    save('play-still.svg', W, H, b, 'Two dials, belts to three pots with oil, and behind them a gauge with the label 1, 1, 1 that shows 9. In front is a label with two empty windows')
