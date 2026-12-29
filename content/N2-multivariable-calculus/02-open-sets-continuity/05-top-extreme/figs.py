"""The pictures of N2 2.5. The heights come from the same formula as in sums.py, and x and y count lengths of a hundred metres."""
from math import cos, pi, sin

from kit import GOLD, GREEN, INK, PAPER, RED, SKIN, WOOD, arrow, cat, line, person, save, text

SKY, GRASS, MEADOW, SNOW = '#e4ebee', '#b9cfa0', '#dcebd0', '#f7fafb'


def folk(x, y, s, look, h, w, coat, arm, hair, back='', front=''):
    """A person of this chapter in a winter coat: h is the height, w the half width, arm the place of the hand."""
    top, (ax, ay) = -h + 17, arm
    g = back + '<path d="M-7 -20 V-4 H1 M7 -20 V-4 H15" fill="none" stroke="#4b3a2e" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M{-w*.75:.0f} {top+21} H{w*.75:.0f} L{w} -18 H{-w} Z" fill="{coat}" stroke="{coat}" stroke-width="8" stroke-linejoin="round"/>' + front
    g += f'<path d="M6 {top+27} L{ax} {ay}" stroke="{PAPER}" stroke-width="12" stroke-linecap="round"/><path d="M6 {top+27} L{ax} {ay}" stroke="{coat}" stroke-width="9" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="5" fill="{SKIN}"/>'
    g += f'<circle cx="0" cy="{top}" r="15" fill="{SKIN}"/><g transform="translate(0 {top})">{hair}</g><circle cx="5" cy="{top-1}" r="1.7" fill="{INK}"/><circle cx="11" cy="{top-1}" r="1.7" fill="{INK}"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def bold(x, y, s, size, c, anchor='middle'): return text(x, y, s, size, c, anchor, 'font-weight="bold"')
def dot(x, y, c, r=6): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="{PAPER}" stroke-width="1.5"/>'


def herder(x, y, s=1.0, look=1, arm=(30, -74)):
    """The herder: broad, in a coat of several fleeces, with a hood and a long staff."""
    hair = '<path d="M-17 14 C-24 -10 -14 -24 2 -22 C16 -22 20 -8 15 -5 C6 -9 -4 -9 -8 -2 C-10 6 -11 10 -17 14 Z" fill="#6b4a33"/><path d="M4 7 q4 2 8 0" fill="none" stroke="#3b3a36" stroke-width="1.6" stroke-linecap="round"/>'
    wool = ''.join(f'<circle cx="{a}" cy="{b}" r="8" fill="#e9dfc8" stroke="#c4b697" stroke-width="1.2"/>' for b in range(-90, -18, 13) for a in range(-16 - (b+90)//26, 18 + (b+90)//26, 10))
    staff = f'<path d="M{arm[0]} 0 V-138 C{arm[0]} -156 {arm[0]+18} -154 {arm[0]+16} -140" fill="none" stroke="#8a6a48" stroke-width="5" stroke-linecap="round"/>'
    return folk(x, y, s, look, 132, 18, '#d8caa8', arm, hair, staff, wool)


def sheep(x, y, s=1.0, look=1, bell=False, face='#4b423b'):
    """A sheep; (x, y) is on the ground under her middle."""
    g = ''.join(f'<path d="M{a} -16 V-2" stroke="{face}" stroke-width="5" stroke-linecap="round"/>' for a in (-15, -8, 9, 16))
    g += ''.join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="#f4efe2" stroke="#b9ad93" stroke-width="1.6"/>' for a, b, r in ((-17, -24, 10), (-9, -34, 11), (4, -36, 11), (15, -30, 10), (16, -20, 9), (2, -18, 10), (-9, -18, 9)))
    g += '<ellipse cx="0" cy="-26" rx="19" ry="12" fill="#f4efe2"/>'
    g += f'<path d="M20 -42 C28 -48 38 -40 40 -30 C40 -24 34 -23 30 -26 L20 -31 Z" fill="{face}"/><path d="M22 -42 L12 -44 L20 -36 Z" fill="{face}"/><circle cx="30" cy="-37" r="1.8" fill="#fff"/>'
    if bell: g += '<path d="M21 -30 l8 4 l-2 9 h-9 z" fill="#d6a531" stroke="#3b3a36" stroke-width="1"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look} {s})">{g}</g>'


def goat(x, y, s=1.0, look=1, up=False):
    """Certainly, the lead goat: brown and white, horns, a beard and a bell. With up she stretches her neck."""
    g = ''.join(f'<path d="M{a} -28 L{a+d} -2" stroke="#7a5638" stroke-width="5.5" stroke-linecap="round"/>' for a, d in ((-20, -3), (-13, 2), (14, -2), (20, 3)))
    g += '<path d="M-26 -34 C-24 -48 14 -48 24 -44 C28 -34 22 -24 4 -24 C-14 -22 -26 -24 -26 -34 Z" fill="#fff" stroke="#7a5638" stroke-width="2"/><path d="M2 -46 C12 -48 26 -46 25 -36 C22 -26 10 -24 4 -24 Z" fill="#7a5638"/><path d="M-26 -38 L-33 -48" stroke="#7a5638" stroke-width="5" stroke-linecap="round"/>'
    hx, hy, r = (30, -76, -28) if up else (32, -62, 0)
    g += f'<path d="M14 -42 L{hx-5} {hy-2} L{hx+6} {hy+6} L26 -34 Z" fill="#7a5638"/><path d="M{hx-6} {(hy-40)//2+4} l10 5 l-3 11 h-10 z" fill="#d6a531" stroke="#3b3a36" stroke-width="1"/>'
    g += f'<g transform="translate({hx} {hy}) rotate({r})"><path d="M-6 -7 C0 -12 10 -8 20 2 C20 8 12 9 4 7 C-4 6 -8 0 -6 -7 Z" fill="#fff" stroke="#7a5638" stroke-width="1.8"/><path d="M-2 -9 C-8 -24 -18 -28 -24 -26 M3 -9 C0 -24 -8 -32 -14 -32" fill="none" stroke="#5c5248" stroke-width="4" stroke-linecap="round"/><path d="M-6 -3 L-16 1 L-6 4 Z" fill="#7a5638"/><path d="M8 7 l1 12 l5 -11 Z" fill="#fff" stroke="#7a5638" stroke-width="1.2"/><circle cx="6" cy="-2" r="1.9" fill="#3b3a36"/></g>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look} {s})">{g}</g>'


def fence(xs, y, h=62, c='#7d6a52', wires=(20, 44)):
    """Posts on the ground at y and wires between them."""
    g = [f'<path d="M{x:.0f} {y} V{y-h}" stroke="{c}" stroke-width="9" stroke-linecap="round"/>' for x in xs]
    return ''.join([f'<path d="M{xs[0]:.0f} {y-h+w} H{xs[-1]:.0f}" stroke="#5d6b75" stroke-width="2.2"/>' for w in wires]+g)


def mist(x, y, w, h, o=.75):
    """A soft band of fog."""
    return ''.join(f'<ellipse cx="{x+a*w:.0f}" cy="{y+b*h:.0f}" rx="{w*r:.0f}" ry="{h*r:.0f}" fill="#fff" opacity="{o}"/>' for a, b, r in ((.2, .5, .3), (.45, .35, .34), (.72, .5, .32), (.5, .7, .4)))


def height(x, y): return 9*y+20/(1+4*((x+1)**2+(y-.5)**2))-20/6  # noqa: E302


BANDS = ('#7fa487', '#92b48f', '#a5c398', '#b9d1a3', '#cddeb2', '#e0eac4', '#f1f3da')
TOP = 21.42


def land(cx, cy, s, step=2):
    """The round meadow in bands of seven and a half metres, and the strip above the top of the hill in yellow."""
    runs = {}
    for j in range(int(-3*s), int(3*s)+1, step):
        y, last, x0 = -j/s, None, 0
        half = int((max(0, 9-y*y))**.5*s)
        for i in range(-half, half+1):
            h = height(i/s, y)
            c = GOLD if h > TOP else BANDS[max(0, min(6, int((h+30)//7.5)))]
            if c != last:
                if last: runs.setdefault(last, []).append((x0, i, j))
                last, x0 = c, i
        if last: runs.setdefault(last, []).append((x0, half, j))
    return ''.join('<path d="' + ''.join(f'M{cx+a} {cy+j}H{cx+b}' for a, b, j in r) + f'" stroke="{c}" stroke-width="{step+.6}" fill="none"/>' for c, r in runs.items())


# ---- 1: the meadow from above
X, Y, S = 300, 296, 88
P = lambda x, y: (X+S*x, Y-S*y)  # noqa: E731
b = [f'<rect width="760" height="592" fill="{SNOW}"/>', land(X, Y, S), f'<circle cx="{X}" cy="{Y}" r="{3*S}" fill="none" stroke="#5d6b75" stroke-width="4"/>']
b += [f'<circle cx="{X+3*S*cos(a*pi/18):.1f}" cy="{Y+3*S*sin(a*pi/18):.1f}" r="4.5" fill="#7d6a52"/>' for a in range(36)]
b += [dot(X, Y, WOOD, 8), text(X+14, Y+22, 'the post', 18, INK, 'start'), person('alice', P(-1, .5)[0], P(-1, .5)[1]+20, .62, 1), bold(P(-1, .5)[0], P(-1, .5)[1]+44, '21 m', 19, INK)]
b += [arrow(*P(-.86, 1.05), *P(-.35, 2.3), RED, 4, 14)] + [sheep(P(x, y)[0], P(x, y)[1], .3, 1) for x, y in ((-.62, 1.42), (-.42, 1.85))]
b += [bold(600, 70, '24 m', 24, '#8a6414'), text(600, 96, 'higher than the hill', 18), line(520, 72, P(.62, 2.76)[0], P(.62, 2.76)[1], INK, 2)]
b += [bold(680, 212, 'north', 18, INK), arrow(680, 190, 680, 146, INK, 4, 14)]
save('5-map.svg', 760, 592, b, 'A round meadow from above. Alice sits on a hill in the west of it, and the strip at the northern fence is higher than the hill')

# ---- 2: one slope and two leases
b = [f'<rect width="760" height="400" fill="{SKY}"/>']
for k, (c, name) in enumerate(((RED, 'less than three'), (GREEN, 'at most three'))):
    x0, wire = 10+380*k, 310+380*k
    g = lambda x, x0=x0: 300-150*(x-x0)/300  # noqa: E731
    b += [f'<path d="M{x0} 400 V{g(x0)} L{wire} {g(wire)} V400 Z" fill="{MEADOW}"/><path d="M{wire} {g(wire)} L{x0+360} {g(x0+360)} V400 H{wire} Z" fill="#f4f6f3"/>', line(x0, g(x0), wire, g(wire), GREEN, 5), line(wire, g(wire)-10, wire, 40, '#5d6b75', 5)]
    spots = ((60, .62), (160, .44), (222, .3), (258, .2), (279, .13))
    if k == 0:
        b += [sheep(x0+x, g(x0+x)+1, s, 1) for x, s in spots]
        b += [f'<circle cx="{wire}" cy="{g(wire)}" r="9" fill="{PAPER}" stroke="{c}" stroke-width="4"/>', bold(x0+130, 90, 'always one higher', 20, c)]
    else:
        b += [f'<g transform="rotate(-26.6 {wire-44} {g(wire-44)})">{sheep(wire-44, g(wire-44)+11, .86, 1)}</g>', f'<path d="M{wire-84} {g(wire-84)} L{wire} {g(wire)} v34 L{wire-84} {g(wire-84)+34} Z" fill="{MEADOW}"/>', line(x0, g(x0), wire, g(wire), GREEN, 5), dot(wire, g(wire), c, 10), bold(x0+130, 90, 'the highest', 20, c)]
    b += [bold(x0+170, 372, name, 23, INK), text(wire-8, 54, 'the wire', 17, INK, 'end')]
b += [f'<rect x="377" width="6" height="400" fill="{PAPER}"/>']
save('5-lease.svg', 760, 400, b, 'Twice the same slope up to a wire. On the left the sheep get smaller and smaller towards an empty ring. On the right one sheep lies at a full dot')


# ---- 3: forty at the fence
def lying(x, y, s, look=1): return sheep(x, y+15*s, s, look) + f'<path d="M{x-44*s:.0f} {y+20*s:.0f} V{y+3*s:.0f} q{9*s:.0f} {-12*s:.0f} {15*s:.0f} 0 q{9*s:.0f} {-13*s:.0f} {16*s:.0f} 0 q{8*s:.0f} {-12*s:.0f} {15*s:.0f} 0 q{9*s:.0f} {-13*s:.0f} {16*s:.0f} 0 q{8*s:.0f} {-12*s:.0f} {15*s:.0f} 0 q{6*s:.0f} {-10*s:.0f} {11*s:.0f} 0 V{y+20*s:.0f} Z" fill="{GRASS}"/>'  # noqa: E302


b = [f'<rect width="800" height="430" fill="{SKY}"/><path d="M0 250 Q400 170 800 250 V430 H0 Z" fill="{GRASS}"/>', mist(-40, 90, 880, 150, .7)]
b += [fence([40, 160, 280, 400, 520, 640, 760], 252, 92, wires=(18, 46))]
b += [lying(x, 268+abs(x-400)*.05, .62, 1 if x < 400 else -1) for x in (46, 118, 190, 262, 538, 610, 682, 754)] + [lying(400, 268, .95, 1), cat(400, 164, .7)]
b += [f'<path d="M604 392 L664 322 M664 392 L604 322 M600 322 H668 M668 322 L676 262" stroke="{WOOD}" stroke-width="7" stroke-linecap="round" fill="none"/>', goat(634, 320, .95, -1)]
b += [herder(300, 404, 1.12, 1, (34, -60)), person('alice', 150, 408, 1.0, 1), person('oliver', 88, 408, 1.0, 1), mist(420, 330, 420, 80, .35), bold(400, 330, '40', 40, INK)]
save('5-row.svg', 800, 430, b, 'Sheep lie in a long row at a fence in the fog. The largest one lies in the middle under a cat on a post. A goat stands on a folding chair')

# ---- the still picture of the play
b = [f'<rect width="418" height="250" fill="{PAPER}"/>', land(209, 125, 38, 2), f'<circle cx="209" cy="125" r="114" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="4 6"/>']
b += [sheep(170, 106, .5, 1), sheep(216, 34, .36, 1), bold(272, 40, '?', 34, RED)]
save('play-still.svg', 418, 250, b, 'A round meadow with a sheep on a hill and another one at the fence')
