"""The pictures of tale 3.3: the inspector and his book, the six gauges at 4 and 1, and the table that is read both ways."""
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


L = [('red', (1, -1), RED, 3), ('green', (-1, 2), GREEN, -2), ('7', (1, 2), IRON, 6), ('12', (3, 0), IRON, 12), ('16', (3, -1), IRON, 11), ('19', (1, -2), INK, 3)]


def dials(x, y, a, b_, ask=False):
    b = [rect(x, y, 160, 92, '#b5533c', f'rx="10" stroke="{INK}" stroke-width="3"')]
    if not ask:
        return b+gauge(x+42, y+46, 29, a, INK, -9, 9, 17)+gauge(x+118, y+46, 29, b_, INK, -9, 9, 17)
    return b+[dot(x+c, y+46, 29, PAPER, f'stroke="{INK}" stroke-width="3"')+text(x+c, y+56, '?', 28, INK, 'middle', 'font-weight="700"') for c in (42, 118)]


def page(x, y, n, bad=False, w=46, h=40):
    """The number that the book has for a gauge."""
    b = [rect(x-w/2, y-h/2, w, h, '#f2e6c4', f'stroke="{INK}" stroke-width="1.6"'), text(x, y+8, minus(n), 22, RED if bad else INK, 'middle', 'font-weight="700"')]
    return b+([line(x-15, y+12, x+15, y-12, RED, 3)] if bad else [])


if __name__ == '__main__':
    # ---- 1: Thursday morning, half past five
    W, H, FL = 760, 400, 340
    b = [rect(0, 0, W, H, BRICK), rect(0, FL, W, H-FL, '#4a4f57')]+[line(0, y, W, y, '#6a544a', 1.5) for y in range(20, FL, 20)]
    for k in range(9):
        for r in range(2):
            c = {0: RED, 1: GREEN}.get(k, IRON) if r else IRON
            b += gauge(60+80*k, 54+82*r, 27, 0, c, -9, 9, 15)
            if k > 5 or (r and k == 5):
                b.append(poly([(66+80*k, 72+82*r), (88+80*k, 70+82*r), (90+80*k, 98+82*r), (68+80*k, 100+82*r)], '#c2410c', f'stroke="{INK}" stroke-width="1"'))
    b += [line(286, FL+30, 304, 176, WOOD, 6), line(342, FL+30, 326, 176, WOOD, 6)]+[line(289+i*2, FL+4-34*i, 339-i*2, FL+4-34*i, WOOD, 4) for i in range(5)]+[person(ISOLKA, 314, 268, .95, 1, 30)]
    b += dials(40, 268, 0, 0)+[cat(226, 356, .7)]
    b += [person(IRMIRK, 520, 380, 1.14, -1, 24), rect(556, 322, 60, 44, '#23262b', f'rx="4" stroke="{INK}" stroke-width="2"'), '<path d="M574 322 q12 -14 24 0" fill="none" stroke="#23262b" stroke-width="4"/>']
    b += [poly([(436, 262), (466, 270), (466, 304), (436, 296)], '#f2e6c4', f'stroke="{INK}" stroke-width="2"'), poly([(496, 262), (466, 270), (466, 304), (496, 296)], '#f7efd8', f'stroke="{INK}" stroke-width="2"')]
    b += [person('oliver', 658, 384, 1.05, -1, 10), person('alice', 716, 388, 1.0, -1, 20)]
    save('1-inspector.svg', W, H, b, 'The inspector stands in front of the wall with an open book, and a black case stands beside him. All gauges show 0, and red slips hang on many of them. Isolka stands on her ladder in front of the lowest row. Oliver and Alice look on')

    # ---- 2: the pump inside the book
    W, H = 760, 330
    b = dials(20, 122, 4, 1)
    for k, (_, l, c, n) in enumerate(L):
        x = 252+92*k; v = l[0]*4+l[1]
        b += tin(x, 32, l, 30, 26, 17)+gauge(x, 122, 38, v, c, -13, 13, 21)+page(x, 222, n, n != v)
        b.append(text(x, 292, '=' if n == v else '≠', 30, GREEN if n == v else RED, 'middle', 'font-weight="700"'))
    save('2-book.svg', W, H, b, 'The pump stands on 4 and 1. Beside it six gauges with their labels show 3, minus 2, 6, 12, 11 and 2. Under them stand the numbers of the book, 3, minus 2, 6, 12, 11 and 3. All agree except the last one, which is crossed out')

    # ---- 3: the table
    W, H = 760, 410
    S = [(3, 1), (4, 1), (5, 3)]
    R = [L[0], L[1], L[2], L[5]]
    x0, y0, w, h = 250, 104, 120, 62
    b = [rect(x0+w, y0-88, w, 88+4*h+14, '#f2dfae', f'rx="8" stroke="{GOLD}" stroke-width="3"'), rect(x0-210, y0+2*h+3, 210+3*w+12, h-6, '#cfe0e8', f'rx="8" stroke="{BLUE}" stroke-width="3" opacity=".75"')]
    for j, s in enumerate(S):
        for i in (0, 1):
            b += gauge(x0+w*j+34+52*i, y0-44, 23, s[i], INK, -9, 9, 14)
    for i, (_, l, c, _) in enumerate(R):
        y = y0+h*i+h/2
        b += gauge(x0-172, y, 25, 0, c, -9, 9, show=False)+tin(x0-84, y, l, 32, 28, 18)
        b += [text(x0+w*j+w/2, y+9, minus(l[0]*s[0]+l[1]*s[1]), 27, INK, 'middle', 'font-weight="700"') for j, s in enumerate(S)]
    b += [line(x0+w*j, y0-6, x0+w*j, y0+4*h+6, IRON, 1.2) for j in range(3)]+[line(x0-206, y0+h*i, x0+3*w+6, y0+h*i, IRON, 1.2) for i in range(4)]
    b += [arrow(x0+3*w+22, y0+2.5*h, x0+3*w+82, y0+2.5*h, BLUE, 5, 16), arrow(x0+1.5*w, y0+4*h+14, x0+1.5*w, y0+4*h+52, GOLD, 5, 14)]
    save('3-table.svg', W, H, b, 'A table with four gauges as rows and three settings of the pump as columns. The column of the setting 4 and 1 is marked and has 3, minus 2, 6 and 2. The row of the gauge with the label 1, 2 is marked and has 5, 6 and 11. They cross at 6')

    # ---- the play
    W, H = 460, 250
    b = [rect(0, 0, W, H, '#f6f1e3')]+dials(150, 146, 0, 0, True)
    for k, (_, _, c, n) in enumerate(L):
        b += gauge(45+74*k, 42, 28, 0, c, -13, 13, show=False)+page(45+74*k, 104, n, False, 42, 36)
    save('play-still.svg', W, H, b, 'Six gauges, and under each of them a page with a number, 3, minus 2, 6, 12, 11 and 3. Below them stands the pump, and on each of its dials is a question mark')
