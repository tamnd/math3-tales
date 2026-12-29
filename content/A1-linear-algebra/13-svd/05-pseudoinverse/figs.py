"""The pictures of A1 13.5: the dark room, the gate and its way back, many rods and one pole, the nearest place, and the north hill."""
from math import cos, radians, sin, sqrt

from kit import BLUE, GOLD, INK, PAPER, RED, SOFT, WOOD, arrow, line, person, save, text

STONE, JOINT, BRASS, RIVER = '#f4f0e4', '#d9d2bf', '#b98d3c', '#a9cfdd'


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {extra}/>'


def nail(x, y, r=5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/>'


def field(x, y, w, h, cx, cy, k):
    """A piece of the floor with squares of chalk and the nail at (cx, cy)."""
    g = rect(x, y, w, h, STONE, f'rx="6" stroke="{SOFT}" stroke-width="1.4"')
    n = int(max(w, h)/k)+2
    for i in range(-n, n+1):
        if x < cx+k*i < x+w: g += line(cx+k*i, y, cx+k*i, y+h, '#b9b19c' if i == 0 else JOINT, 1.1)
        if y < cy-k*i < y+h: g += line(x, cy-k*i, x+w, cy-k*i, '#b9b19c' if i == 0 else JOINT, 1.1)
    return g


def wheel(x, y, r, at=0.0, teeth=16, gone=()):
    """A brass wheel with teeth, spokes and a red mark on the rim; at is the angle of the mark, gone are the teeth that are missing."""
    g = ''.join(f'<rect x="{-r*.09:.1f}" y="{-r*1.16:.1f}" width="{r*.18:.1f}" height="{r*.24:.1f}" fill="{BRASS}" stroke="{INK}" stroke-width="1.2" transform="rotate({360/teeth*i:.1f})"/>' for i in range(teeth) if i not in gone)
    g += f'<circle r="{r}" fill="#e3c877" stroke="{INK}" stroke-width="1.8"/><circle r="{r*.72:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>'
    g += ''.join(f'<path d="M0 0 L{r*.72*cos(radians(a)):.1f} {-r*.72*sin(radians(a)):.1f}" stroke="{BRASS}" stroke-width="{r*.11:.1f}"/>' for a in range(30, 390, 60))
    g += f'<circle r="{r*.17:.1f}" fill="{BRASS}" stroke="{INK}" stroke-width="1.2"/><circle cx="{r*.86*cos(radians(at)):.1f}" cy="{-r*.86*sin(radians(at)):.1f}" r="{r*.1:.1f}" fill="{RED}" stroke="{INK}" stroke-width="1"/>'
    return f'<g transform="translate({x:.1f} {y:.1f})">{g}</g>'


EDGE = f'stroke="{INK}" stroke-width="1.6"'

NIGHT = '#262c45'
LAMP = ('clara', dict(coat='#5b4a66', hair='#d9d6ce'))
YOUNG = ('nell', dict(coat='#2b3350', hair='#3a2a22', h=132))


def lamps(x, y, w, h, n):
    return [(x+w*i/n, y+h*i/n) for i in range(n+1)]


def hook(x, y):
    return f'<circle cx="{x}" cy="{y-7}" r="3.4" fill="{BRASS}"/><path d="M{x} {y-6} v11 a6 6 0 0 0 12 0" fill="none" stroke="{BRASS}" stroke-width="3.4" stroke-linecap="round"/>'


def frame(x, y, w=34, h=74):
    """A way back, as narrow as a picture frame, with its foot at (x, y)."""
    return rect(x-w/2, y-h, w, h, '#e7cf97', f'rx="4" stroke="{BRASS}" stroke-width="6"')


def ladder(x, y, h):
    g = ''.join(line(x+u, y, x+u*.7, y-h, WOOD, 6) for u in (-40, 40))
    return g+''.join(line(x-40+12*i*36/h, y-20-i*36, x+40-12*i*36/h, y-20-i*36, WOOD, 5) for i in range(int((h-20)/36)+1))


def letter(x, y, a):
    return f'<g transform="translate({x} {y}) rotate({a})"><rect x="-19" y="-11" width="38" height="22" fill="#fffdf7" {EDGE}/><path d="M-19 -11 L0 4 L19 -11" fill="none" stroke="{INK}" stroke-width="1.3"/></g>'


def dial(x, y, up, r=52):
    """A dial that is set to 63.4 degrees, to the left (up = 1) or to the right (up = -1)."""
    g = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fffdf7" stroke="{BRASS}" stroke-width="7"/>'
    g += ''.join(line(x+(r-9)*cos(radians(a)), y-(r-9)*sin(radians(a)), x+(r-16)*cos(radians(a)), y-(r-16)*sin(radians(a)), INK, 1.8) for a in range(0, 360, 30))
    p, q = x+30*cos(radians(63.4)), y-up*30*sin(radians(63.4))
    return g+line(x, y, x+30, y, SOFT, 3)+line(x, y, p, q, INK, 5)+f'<path d="M{x+18} {y} A18 18 0 0 {int(up < 0)} {x+18*cos(radians(63.4)):.1f} {y-up*18*sin(radians(63.4)):.1f}" fill="none" stroke="{RED}" stroke-width="3"/>'+nail(x, y, 4)


def glass(x, y, w, h):
    """The glass at the back of the camera: the river, the wall and the garden, all upside down and not sharp."""
    g = rect(-w/2, -h/2, w, h, '#dfe6df')+rect(-w/2, -h/2, w, 74, '#c3d2d8')
    g += ''.join(f'<circle cx="{u}" cy="{v}" r="{r}" fill="#8fa57c"/>' for u, v, r in ((-112, -30, 24), (-66, -44, 30), (98, -36, 28), (58, -50, 20)))
    g += rect(-w/2, -14, w, 46, '#a7a399', f'stroke="{INK}" stroke-width="1.4"')+'<path d="M-16 32 V4 A16 16 0 0 1 16 4 V32 Z" fill="#5d5a55"/>'
    g += '<ellipse cx="10" cy="-34" rx="30" ry="12" fill="#fff6cf"/>'+rect(-w/2, 32, w, h/2-32, RIVER)
    g += ''.join(f'<path d="M{u} {v} q9 -7 18 0 t18 0" fill="none" stroke="#fff" stroke-width="2.4"/>' for u, v in ((-110, 62), (-20, 84), (70, 58), (40, 112), (-90, 112)))
    return f'<g transform="translate({x+w/2} {y+h/2}) rotate(180)">{g}</g>'+rect(x, y, w, h, 'none', f'rx="3" stroke="{WOOD}" stroke-width="11"')


if __name__ == '__main__':
    # ---- 1: the dark room, forty hooks and forty letters
    W, H = 760, 420
    b = [rect(0, 0, W, H, NIGHT), rect(0, 340, W, 80, '#8a8594')]
    b += [f'<circle cx="{u}" cy="{v}" r="46" fill="#ffd95e" opacity=".10"/><circle cx="{u}" cy="{v}" r="7" fill="#ffd95e"/>' for u, v in lamps(60, 38, 340, 26, 6)]
    b += [line(40, 36.5, 420, 65.5, '#8f98b5', 1.6)]
    for r in range(2):
        for i in range(10):
            u, v = 60+i*48, 108+r*104
            b += [frame(u, v+66, 24, 56) if (i+r) % 4 == 1+r and i > 3*r else '', hook(u, v)]
    b += [ladder(596, 392, 330)]
    b += [person(LAMP, 596, 372, 1.36, -1, 26), f'<path d="M560 252 L528 236" stroke="{WOOD}" stroke-width="5" stroke-linecap="round"/>']
    b += [letter(u, v, a) for u, v, a in ((250, 376, 8), (300, 392, -14), (352, 372, 20), (398, 396, -6), (444, 378, 12), (492, 398, -18), (214, 398, -10), (330, 404, 4), (424, 404, 30), (470, 366, -4), (520, 380, 9), (278, 362, -22), (384, 360, 6))]
    b += [person('alice', 84, 400, 1.36, 1, 44), person('oliver', 158, 404, 1.42, 1, -20)]
    save('1-letters.svg', W, H, b, 'A dark wall with a garland of lamps, a few narrow frames and many empty hooks. An old woman with a stick stands at a ladder, letters lie on the floor, and Alice and Oliver look up')

    # ---- 2: the gate and its way back
    W, H = 760, 372
    b = [rect(0, 0, W, H, PAPER)]
    for y, c, w, s in ((100, BLUE, ('5', '0'), 1), (278, RED, ('1/5', '0'), -1)):
        b += [rect(20, y-80, 720, 160, STONE, f'rx="8" stroke="{SOFT}" stroke-width="1.4"')]
        b += [dial(130, y, -s), dial(630, y, s), wheel(330, y-4, 46, 60), wheel(446, y-4, 46, 90, teeth=0)]
        b += [f'<circle cx="{u}" cy="{y-4}" r="24" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>'+text(u, y+4, t, 23, INK) for u, t in zip((330, 446), w, strict=True)]
        q = ((198, 268), (506, 562))
        b += [arrow(u, y, v, y, c, 6, 16) if s > 0 else arrow(v, y, u, y, c, 6, 16) for u, v in q]
    save('2-wheels.svg', W, H, b, 'Two rows of machines. Above, arrows go to the right through a dial, a wheel with 5, a wheel with 0 and a dial. Below, arrows go to the left, and the wheels show 1/5 and 0')

    # ---- 3: many rods, one pole
    W, H, k = 760, 420, 52
    x, y = 84, 300
    b = [rect(0, 0, W, H, PAPER), field(14, 14, 380, 392, x, y, k)]
    b += [line(x-1.4*k, y-3.2*k, x+5.9*k, y+.45*k, SOFT, 2.4, 'stroke-dasharray="8 7"')]
    b += [arrow(x, y, x+k*p, y-k*q, RED, 3.4, 13) for p, q in ((5, 0), (-1, 3))]+[arrow(x, y, x+3*k, y-k, GOLD, 6, 16), arrow(x, y, x+k, y-2*k, BLUE, 8, 18)]
    ux, uy = k*.36/sqrt(5), k*.36/sqrt(5)
    tx, ty = x+k, y-2*k
    b += [f'<path d="M{tx-ux:.1f} {ty+2*uy:.1f} l{2*ux:.1f} {uy:.1f} l{ux:.1f} {-2*uy:.1f}" fill="none" stroke="{INK}" stroke-width="2"/>']
    b += [arrow(x+k+4, y-2*k+2, x+3*k-5, y-k-9, INK, 2.6, 11), nail(x, y)]
    b += [f'<path d="M424 330 V160 A46 46 0 0 1 516 160 V330" fill="#cdbb8f" stroke="{BRASS}" stroke-width="11"/>', field(546, 14, 200, 392, 572, 380, 31)]
    b += [arrow(572, 380, 572+5*31, 380-10*31, BLUE, 8, 19), nail(572, 380)]
    b += [line(392, 250, 412, 250, SOFT, 3), line(526, 250, 544, 250, SOFT, 3)]
    save('3-shortest.svg', W, H, b, 'On the left four rods from one nail with their tips on one dashed line. The shortest is thick and stands square on the line. A thin black arrow goes along the line to the tip of the lamplighter\'s rod. On the right, behind a gate, there is one long pole')

    # ---- 4: the nearest place
    W, H, k = 760, 440, 38
    x, y = 90, 404
    b = [rect(0, 0, W, H, PAPER), field(14, 14, 732, 412, x, y, k)]
    b += [line(x-.2*k, y+.4*k, x+5.1*k, y-10.2*k, BRASS, 15, 'opacity=".4"')]
    b += [arrow(x, y, x+15*k, y-5*k, BLUE, 7, 18), arrow(x, y, x+5*k, y-10*k, RED, 5, 17)]
    fx, fy, gx, gy = x+5*k, y-10*k, x+15*k, y-5*k
    b += [line(fx, fy, gx, gy, WOOD, 4), f'<path d="M{fx-.36*k:.1f} {fy+.72*k:.1f} l{.72*k:.1f} {.36*k:.1f} l{.36*k:.1f} {-.72*k:.1f}" fill="none" stroke="{INK}" stroke-width="2.2"/>']
    b += [line(x+a*k, y-2*a*k, gx, gy, WOOD, 1.6, 'stroke-dasharray="5 6"') for a in (2.6, 3.8)]
    b += [arrow(x, y, x+k, y-2*k, INK, 8, 18), nail(x, y)]
    save('4-nearest.svg', W, H, b, 'A broad line rises steeply from a nail. A long blue rod goes away flat to the right. Three strings go from its tip to the line, and the shortest one meets the line at a square corner')

    # ---- 5: the north hill, thirty years ago
    W, H = 760, 420
    b = [rect(0, 0, W, H, '#f4dfc0'), '<circle cx="96" cy="74" r="34" fill="#ffd95e"/>', f'<path d="M0 330 Q250 214 470 330 T760 372 V420 H0 Z" fill="#a9b98a" stroke="{INK}" stroke-width="1.4"/>']
    b += [f'<path d="M{u} 300 L{u-12} 402 M{u} 300 L{u+2} 402 M{u} 300 L{u+20} 398" stroke="{WOOD}" stroke-width="6" stroke-linecap="round" fill="none"/>' for u in (296,)]
    b += [rect(266, 236, 62, 62, WOOD, EDGE), rect(328, 250, 22, 34, INK), f'<circle cx="353" cy="267" r="15" fill="#cfe0ee" {EDGE}/>']
    b += [person(YOUNG, 228, 404, 1.36, 1, 60), f'<path transform="translate(100 0)" d="M100 214 Q122 184 168 222 L182 238 V300 Q160 286 158 262 Q124 250 98 268 Q88 238 100 214 Z" fill="#33323a" {EDGE}/>']
    b += [person(LAMP, 134, 408, 1.36, 1, 34)]
    b += [f'<path d="M328 236 L452 58 M328 298 L452 330" stroke="{SOFT}" stroke-width="1.6" stroke-dasharray="5 6"/>', glass(452, 58, 280, 272)]
    save('5-north-hill.svg', W, H, b, 'On a hill a young woman stands under a black cloth behind a camera on three legs, and an older woman holds the cloth. Beside them the glass of the camera is shown large: the river is at the top, and a long wall and trees hang down upside down')

    # ---- the play
    b = [rect(0, 0, 460, 270, PAPER), field(10, 10, 200, 210, 95, 130, 26), field(230, 10, 220, 210, 262, 190, 11)]
    b += [arrow(95, 130, 95+3*26, 130-26, RED, 5, 14), nail(95, 130, 4), line(258, 198, 262+8.6*11, 190-17*11+6, SOFT, 7, 'opacity=".6"')]
    b += [arrow(262, 190, 262+15*11, 190-55, BLUE, 5, 14), arrow(262, 190, 262+55, 190-110, RED, 5, 14), line(262+55, 80, 262+165, 135, INK, 2, 'stroke-dasharray="5 5"'), nail(262, 190, 4)]
    b += [line(120, u, 340, u, SOFT, 5)+f'<circle cx="{v}" cy="{u}" r="9" fill="{BRASS}" stroke="{INK}" stroke-width="1.4"/>' for u, v in ((236, 260), (258, 216))]
    save('play-still.svg', 460, 270, b, 'On the left a red rod. On the right the same rod after the gate, on a grey line, and a blue rod beside the line with a dashed gap. Below are two sliders')
