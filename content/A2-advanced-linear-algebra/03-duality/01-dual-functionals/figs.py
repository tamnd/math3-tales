"""The pictures of A2 3.1: the wall, the inside of two gauges, and the settings that look alike to a gauge."""
from math import cos, radians, sin

from kit import BLUE, GOLD, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text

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


def oak(x, y, r):
    return [f'<ellipse cx="{x+r*sin(t):.1f}" cy="{y-r*cos(t):.1f}" rx="7" ry="4" fill="{GOLD}" stroke="{INK}" stroke-width=".8" transform="rotate({k*30} {x+r*sin(t):.1f} {y-r*cos(t):.1f})"/>' for k, t in ((k, radians(30*k)) for k in range(12))]


if __name__ == '__main__':
    # ---- 1: the wall
    W, H, FL = 760, 430, 372
    b = [rect(0, 0, W, H, BRICK), rect(0, FL, W, H-FL, FLOOR)]
    b += [line(0, y, W, y, '#6a544a', 1.5) for y in range(20, FL, 20)]
    P, X0, Y0, big = 14.4, 170, 40, (460, 124)
    for r in range(10):
        for c in range(40):
            x, y = X0+P*c, Y0+22*r
            if (x-big[0])**2+(y-big[1])**2 < 42**2:
                continue
            a = radians((c*47+r*83) % 260-130)
            b += [dot(x, y, 5.9, PAPER, f'stroke="{INK}" stroke-width="1"'), line(x, y, x+4*sin(a), y-4*cos(a), INK, 1)]
    b += gauge(*big, 27, 0, GOLD, 0, 9, show=False)+oak(*big, 32)
    # the ladder on wheels with Isolka
    b += [line(640, FL-8, 660, 150, WOOD, 6), line(690, FL-8, 676, 150, WOOD, 6)]+[line(641+i*2.9, FL-28-32*i, 689-i*2, FL-28-32*i, WOOD, 4) for i in range(6)]
    b += [dot(640, FL-2, 6, INK), dot(690, FL-2, 6, INK), person(ISOLKA, 662, 246, .95, -1, 28)]
    # the pump
    b += [rect(36, 296, 116, 76, RED, f'rx="8" stroke="{INK}" stroke-width="3"')]+gauge(66, 332, 21, 0, INK, 0, 9, 13)+gauge(122, 332, 21, 0, INK, 0, 9, 13)
    b += [f'<path d="M94 296 C94 268 130 262 168 262" fill="none" stroke="{IRON}" stroke-width="9"/>']
    b += [person('oliver', 200, 404, 1.1, -1, 5), person('alice', 276, 404, 1.1, 1, 25), person('abel', 372, 406, 1.0, 1, 10), person(DUNMIRRA, 474, 406, .98, 1), cat(560, 406, .8)]
    b += [rect(586, 384, 38, 22, WOOD, f'stroke="{INK}" stroke-width="1.6"'), rect(592, 374, 5, 14, TIN), rect(602, 371, 5, 16, TIN), rect(612, 375, 5, 12, TIN)]
    save('1-wall.svg', W, H, b, 'A brick wall with ten rows of small gauges and one large gauge with oak leaves in the middle. Isolka stands on a ladder with wheels and wipes a glass. On the left is the red oil pump with two dials, and Oliver, Alice, Professor Abel, Dunmirra and the cat stand in front of the wall')

    # ---- 2: the inside of the two gauges, at the setting (3, 2)
    W, H = 760, 420
    b = [rect(0, 0, W, H, '#f6f1e3'), line(380, 20, 380, 400, '#cfc6ae', 2)]
    b += gauge(190, 92, 72, 7, IRON, 0, 9, 28)
    ring = f'stroke="{INK}" stroke-width="3"'
    b += [line(190, 164, 190, 184, INK, 3)]
    links = [(BLUE, 3), (RED, 4)]
    x = 190-3.5*30+15
    for c, n in links:
        for _ in range(n):
            b += [f'<ellipse cx="{x:.1f}" cy="196" rx="16" ry="9" fill="none" stroke="{c}" stroke-width="5"/>']
            x += 30
    b += [dot(104, 268, 22, '#dbe4f8', ring), dot(104, 268, 4, INK), dot(250, 268, 44, '#f7ddd0', ring), dot(250, 268, 4, INK)]
    b += [line(104, 208, 104, 244, BLUE, 4), line(250, 208, 250, 222, RED, 4)]
    b += [text(104, 344, '3 · 1 = 3', 24, BLUE), text(250, 344, '2 · 2 = 4', 24, RED), text(190, 392, '3 + 4 = 7', 28, INK, 'middle', 'font-weight="700"')]
    b += oak(570, 92, 80)+gauge(570, 92, 72, 3, GOLD, 0, 9, 28)
    u = 26
    b += [line(570, 164, 570, 222, INK, 4), rect(490, 220, 160, 12, IRON, f'stroke="{INK}" stroke-width="2"'), rect(480, 232+3*u, 180, 10, INK)]
    for x, n, c in ((524, 3, BLUE), (616, 2, RED)):
        b += [rect(x-13, 232+(3-i)*u-u, 26, u, c, f'stroke="{PAPER}" stroke-width="2"') for i in range(n)]
        b += [text(x, 344, str(n), 24, c)]
    save('2-inside.svg', W, H, b, 'Left, the inside of number 7. A small wheel pulls three blue links and a large wheel pulls four red links, 3 + 4 = 7, and the hand is on 7. Right, the inside of the big gauge. A blue rod with three pieces carries a plate, a red rod with two pieces does not touch the plate, and the hand is on 3')

    # ---- 3: the settings, and the ones that look alike
    W, H, K = 760, 400, 32
    b = []
    for x0, big in ((48, False), (430, True)):
        at = lambda x, y, x0=x0: (x0+K*x, 344-K*y)
        b += [rect(x0-18, 36, 9*K+36, 9*K+38, '#f6f1e3')]
        if not big:
            for k in range(1, 27):
                p = [(k-2*y, y) for y in (max(0, (k-9)/2), min(9, k/2))]
                b += [line(*at(*p[0]), *at(*p[1]), RED if k == 7 else '#a9b3bd', 4 if k == 7 else 1.6)]
            hot = [(1, 3), (3, 2), (5, 1), (7, 0)]
        else:
            for k in range(1, 10):
                pts = [at(0, k), at(k, k), at(k, 0)]
                b += ['<path d="M'+' L'.join(f'{u} {v}' for u, v in pts)+f'" fill="none" stroke="{RED if k == 3 else "#a9b3bd"}" stroke-width="{4 if k == 3 else 1.6}"/>']
            hot = [(3, y) for y in range(4)]+[(x, 3) for x in range(3)]
        b += [dot(*at(x, y), 3, IRON) for x in range(10) for y in range(10)]+[dot(*at(*p), 7.5, RED, f'stroke="{PAPER}" stroke-width="1.6"') for p in hot]
        b += [text(at(x, 0)[0], 384, str(x), 15) for x in range(10)]+[text(x0-26, at(0, y)[1]+5, str(y), 15) for y in range(10)]
        b += [text(x0+4.5*K, 26, '3' if big else '7', 22, RED, 'middle', 'font-weight="700"')]
    save('3-lines.svg', W, H, b, 'Two fields with a hundred dots each. On the left straight lines at equal distances go through the dots, and the red line for the reading 7 goes through (1, 3), (3, 2), (5, 1) and (7, 0). On the right the lines have a corner, and the red line for the reading 3 goes from (0, 3) to (3, 3) and down to (3, 0)')

    # ---- the play
    W, H = 460, 230
    b = [rect(0, 0, W, H, '#f6f1e3'), rect(24, 74, 176, 104, RED, f'rx="10" stroke="{INK}" stroke-width="3"')]+gauge(68, 126, 34, 3, INK, 0, 9, 18)+gauge(156, 126, 34, 2, INK, 0, 9, 18)
    b += [arrow(208, 126, 254, 126, INK, 3, 12)]+gauge(340, 92, 70, 0, IRON, -9, 27, show=False)+[text(340, 142, '?', 30, INK, 'middle', 'font-weight="700"')]+tin(340, 200, ('?', '?'))
    save('play-still.svg', W, H, b, 'The pump with its two dials on 3 and 2, an arrow to a gauge with a question mark, and a label with two windows and two question marks')
