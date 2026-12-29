"""The pictures of tale 3.4: the locked room, two planes that meet in one line, and the list against the room."""
from math import cos, radians, sin

from kit import BLUE, GOLD, INK, PAPER, RED, cat, line, person, save, text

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


def flat(x0, y0, k, yaw=28, tilt=20):
    """A view of space. at(a, b, c) is a point of the paper, and a third number says how near it is."""
    ca, sa, ct, st = cos(radians(yaw)), sin(radians(yaw)), cos(radians(tilt)), sin(radians(tilt))

    def at(a, b, c):
        u, v = a*ca-b*sa, a*sa+b*ca
        return x0+k*u, y0-k*(c*ct+v*st)
    return at


def hull(pts):
    """The corners of the outline of some points, once round."""
    half = []
    for q in (sorted(pts), sorted(pts, reverse=True)):
        h = []
        for p in q:
            while len(h) > 1 and (h[-1][0]-h[-2][0])*(p[1]-h[-2][1]) <= (h[-1][1]-h[-2][1])*(p[0]-h[-2][0]):
                h.pop()
            h.append(p)
        half += h[:-1]
    return half


def axes(at, r, names=('1', '2', '3')):
    b = []
    for i, n in enumerate(names):
        e = [0, 0, 0]; e[i] = r
        b += [line(*at(0, 0, 0), *at(*e), IRON, 1.6)]
        e[i] = r*1.16
        x, y = at(*e); b.append(text(x, y+6, n, 17, IRON, 'middle', 'font-weight="700"'))
    return b


def plane(at, u, v, r, c, op):
    p = [at(*[r*(s*u[i]+t*v[i]) for i in range(3)]) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    return [poly(p, c, f'opacity="{op}" stroke="{INK}" stroke-width="1.4"')]


if __name__ == '__main__':
    # ---- 1: the door
    W, H, FL = 760, 400, 340
    b = [rect(0, 0, W, H, BRICK), rect(0, FL, W, H-FL, '#4a4f57')]+[line(0, y, W, y, '#6a544a', 1.5) for y in range(20, FL, 20)]
    b += [rect(296, 116, 168, 224, '#59616a', f'stroke="{INK}" stroke-width="4"')]+[dot(x, y, 4, '#2f343b') for x in (308, 452) for y in range(130, 330, 24)]+[rect(300, 332, 160, 8, '#15171a'), dot(436, 232, 9, '#15171a'), rect(433, 232, 6, 18, '#15171a')]
    for k, l in enumerate([(1, -1, 0), (0, 1, -1), (1, 0, -1), (2, -1, -1), (1, -2, 1)]):
        b += gauge(50+92*k if k < 3 else 510+92*(k-3), 60, 29, 0, IRON, -16, 16, 16)+tin(50+92*k if k < 3 else 510+92*(k-3), 108, l, 21, 20, 13)
    for k, (l, n) in enumerate([((1, 1, 1), 12), ((1, 0, 0), 4)]):
        b += gauge(604+92*k, 170, 29, n, IRON, -16, 16, 16)+tin(604+92*k, 218, l, 21, 20, 13)
    b += [person(IRMIRK, 236, 378, 1.1, -1, 40), person('abel', 96, 380, 1.05, 1), person('oliver', 520, 384, 1.05, -1, 30), person('alice', 600, 386, 1.0, -1, 60), person(ISOLKA, 690, 384, 1.0, -1)]
    b += [cat(378, 372, .75)]
    save('1-door.svg', W, H, b, 'An iron door without a window, with a narrow gap at its foot, and the cat sits in front of it. Five gauges with the labels 1, −1, 0 and 0, 1, −1 and 1, 0, −1 and 2, −1, −1 and 1, −2, 1 show 0. The gauge with 1, 1, 1 shows 12, and the one with 1, 0, 0 shows 4')

    # ---- 2: two noughts, two planes, one line
    W, H = 760, 330
    b = []
    d1, u1, d2, u2 = (1, 1, 0), (0, 0, 1), (0, 1, 1), (1, 0, 0)
    for j, x in enumerate((128, 380, 632)):
        at = flat(x, 180, 52)
        if j != 1:
            b += plane(at, d1, u1, 1.45, RED, .45)
        if j != 0:
            b += plane(at, d2, u2, 1.45, BLUE, .4)
        b += axes(at, 2.0)
        if j == 2:
            b.append(line(*at(-1.6, -1.6, -1.6), *at(1.6, 1.6, 1.6), INK, 6))
        b += tin(x, 28, [(1, -1, 0), (0, 1, -1), (1, -1, 0)][j], 28, 24, 16) if j < 2 else tin(x-52, 28, (1, -1, 0), 27, 24, 16)+tin(x+52, 28, (0, 1, -1), 27, 24, 16)
    save('2-planes.svg', W, H, b, 'Space with one axis for each of the three dials. On the left is the plane where the gauge 1, −1, 0 shows nought. In the middle is the plane for 0, 1, −1. On the right are both planes, and they meet in one line that goes up at a slant')

    # ---- 3: the list and the room
    W, H = 760, 250
    b = []
    for j, x in enumerate((100, 288, 476, 664)):
        at = flat(x, 172, 32)
        c = [(p, q, r) for p in (-1.5, 1.5) for q in (-1.5, 1.5) for r in (-1.5, 1.5)]
        E = [(p, q) for i, p in enumerate(c) for q in c[i+1:] if sum(s != t for s, t in zip(p, q, strict=True)) == 1]
        if j == 0:
            b.append(poly(hull([at(*p) for p in c]), GOLD, 'opacity=".6"'))
        b += [line(*at(*p), *at(*q), IRON, 1.3) for p, q in E]
        if j == 1:
            b += plane(at, d1, u1, 1.5, GOLD, .7)
        if j == 2:
            b.append(line(*at(-1.5, -1.5, -1.5), *at(1.5, 1.5, 1.5), GOLD, 7))
        if j == 3:
            b.append(dot(*at(0, 0, 0), 8, GOLD, f'stroke="{INK}" stroke-width="1.6"'))
        for k in range(j):
            b += gauge(x+(k-(j-1)/2)*52, 34, 21, 0, IRON, size=13)
        if not j:
            b.append(text(x, 44, '–', 28, INK, 'middle'))
    save('3-list.svg', W, H, b, 'Four boxes. With no gauge on nought the whole box is gold. With one gauge a plane is left, with two gauges a line, and with three gauges one point')

    # ---- the play
    W, H = 460, 250
    at = flat(230, 128, 42)
    b = [rect(0, 0, W, H, '#f6f1e3')]
    for p in range(-2, 3):
        for q in range(-2, 3):
            for r in range(-2, 3):
                on = p == q
                b.append(dot(*at(p*.8, q*.8, r*.8), 5 if on else 2, RED if on else '#b9b4a6'))
    b += tin(62, 40, (1, -1, 0), 28, 26, 16)+tin(62, 88, (0, 1, -1), 28, 26, 16)+tin(398, 40, (1, 0, -1), 28, 26, 16)+tin(398, 88, (1, -2, 1), 28, 26, 16)
    save('play-still.svg', W, H, b, 'A cube of dots, one dot for each setting of the three dials. The dots on one slanted plane are large and red. At the sides are four labels with three windows')
