"""The pictures of A2 1.1. The walks on the clocks are computed."""
from math import cos, hypot, radians, sin

from kit import BLUE, GREEN, INK, RED, SKIN, WOOD, arrow, line, person, save, text

NIGHT = '#24262e'
GLOW = '#f6dd9a'
CREAM = '#f3ead6'
BRASS = '#c79a2b'


def dark(w, h, lights, ident='g'):
    """A room without windows: night everywhere, and a circle of light (x, y, radius) for each lamp."""
    g = ''.join(f'<radialGradient id="{ident}{i}" gradientUnits="userSpaceOnUse" cx="{x}" cy="{y}" r="{r}"><stop offset="0" stop-color="{GLOW}"/><stop offset=".55" stop-color="#b9a06a"/><stop offset=".82" stop-color="#5a5348"/><stop offset="1" stop-color="{NIGHT}"/></radialGradient>' for i, (x, y, r) in enumerate(lights))
    b = f'<defs>{g}</defs><rect width="{w}" height="{h}" fill="{NIGHT}"/>'
    return b + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{ident}{i})"/>' for i, (x, y, r) in enumerate(lights))


def lamp(x, y, s=1.0, lit=True):
    """The one lamp, standing on its base or held at its ring; (x, y) is the middle of the base."""
    glass = GLOW if lit else '#6b7280'
    g = f'<path d="M-12 0 H12 L9 -9 H-9 Z M-8 -36 H8 L5 -45 H-5 Z" fill="#6b4a2a" stroke="{INK}" stroke-width="1.2"/><rect x="-9" y="-36" width="18" height="27" rx="4" fill="{glass}" stroke="{INK}" stroke-width="1.4"/>'
    if lit: g += '<path d="M0 -12 C-7 -18 -2 -23 0 -31 C3 -23 7 -18 0 -12 Z" fill="#e8762c"/>'
    g += f'<path d="M-6 -45 C-9 -62 9 -62 6 -45" fill="none" stroke="{INK}" stroke-width="2"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def dunmirra(x, y, s=1.0, look=1, arm=None):
    """The forewoman: tall, bent a little, a leather apron with chalk in the pocket, and shut eyes."""
    g = person(('clara', dict(h=154, coat='#44566b', hair='#6a4a35', legs='#2f2c2a')), 0, 0, 1, 1, arm)
    g += '<rect x="2" y="-66" width="9" height="11" fill="none" stroke="#7a552c" stroke-width="1.3"/><rect x="5" y="-72" width="3.4" height="10" rx="1" fill="#fff" stroke="#999" stroke-width=".5"/>'
    g += f'<path d="M1 -141 H7 V-135 H1 Z M9 -141 H14 V-135 H9 Z" fill="{SKIN}"/><path d="M1.5 -138 q2.5 2.4 5 0 M9 -138 q2.4 2.4 4.6 0" fill="none" stroke="{INK}" stroke-width="1.3" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s}) rotate(5)">{g}</g>'


def dial(x, y, r, a=0.0, dim=False):
    """A dial of Number Eight; its hand stands at the angle a, measured from the top."""
    face, rim, ink = ('#4a4844', '#4f463a', '#6a675f') if dim else (CREAM, '#8a6a2a', INK)
    t = radians(a-90)
    g = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{face}" stroke="{rim}" stroke-width="{r*.13:.1f}"/>'
    g += ''.join(line(x+r*.7*cos(radians(k)), y+r*.7*sin(radians(k)), x+r*.82*cos(radians(k)), y+r*.82*sin(radians(k)), ink, 1.3) for k in range(0, 360, 30))
    return g + line(x-r*.18*cos(t), y-r*.18*sin(t), x+r*.62*cos(t), y+r*.62*sin(t), ink if dim else '#9a6b10', r*.08) + f'<circle cx="{x}" cy="{y}" r="{r*.09:.1f}" fill="{ink}"/>'


def spot(x, y, n, k, r):
    """The place of hour k on a clock with n hours and radius r."""
    t = radians(360*k/n-90)
    return x+r*cos(t), y+r*sin(t)


def walk(n, a, start=0):
    """The hours that the hand visits with gear a, until it is back."""
    w = [start]
    while (h := (w[-1]+a) % n) != start: w.append(h)
    return w


def star(x, y, n, a, r, colours, size=15):
    """All walks with gear a on n hours, each in its own colour."""
    g, rest, i = f'<circle cx="{x}" cy="{y}" r="{r+22}" fill="#fff" stroke="{BRASS}" stroke-width="5"/>', set(range(n)), 0
    while rest:
        w = walk(n, a, min(rest)); rest -= set(w)
        for p, q in zip(w, w[1:]+w[:1], strict=False):
            (x1, y1), (x2, y2) = spot(x, y, n, p, r), spot(x, y, n, q, r)
            d = hypot(x2-x1, y2-y1); u, v = (x2-x1)/d, (y2-y1)/d
            if i < len(colours): g += arrow(x1+12*u, y1+12*v, x2-12*u, y2-12*v, colours[i], 2.6, 9)
        i += 1
    for k in range(n):
        u, v = spot(x, y, n, k, r)
        g += f'<circle cx="{u:.1f}" cy="{v:.1f}" r="11.5" fill="{GLOW if k == 1 else CREAM}" stroke="{INK}" stroke-width="1"/>' + text(u, v+5, k, size)
    return g


ROW = [(9, 3), (8, 2), (7, 3)]
COL = [RED, BLUE, GREEN]


def dials():
    W, H = 760, 330
    b = [dark(W, H, [(470, 170, 215)]), f'<rect y="282" width="{W}" height="48" fill="#17181d" opacity=".55"/>']
    b += [line(20, 176, 740, 176, '#3a3b42', 5), line(330, 176, 610, 176, '#7a5c25', 6)]
    b += [dial(62+92*i, 110, 36, 200+47*i, i not in (3, 4, 5)) for i in range(8)]
    b += ['<path d="M62 146 L66 168" stroke="#55514a"/><rect x="50" y="168" width="34" height="20" fill="#4a4844" transform="rotate(8 66 178)"/>']
    b += [person('oliver', 446, 300, 1.0, 1, 38), lamp(481, 249, .85), person('alice', 120, 300, 1.0, 1, -40).replace('<g ', '<g opacity=".28" ', 1), dunmirra(664, 310, .93, -1, 40).replace('<g ', '<g opacity=".42" ', 1)]
    save('1-dials.svg', W, H, b, 'A dark wall with eight dials. A lamp lights three of them')


def clocks():
    W, H = 760, 380
    b = [dark(W, H, [(380, 215, 330)], 'h'), f'<rect y="336" width="{W}" height="44" fill="#17181d" opacity=".6"/>']
    for x, n in ((40, 5), (500, 6)):
        b += [f'<path d="M{x} 336 V26 Q{x+110} 2 {x+220} 26 V336 Z" fill="#59616b" stroke="#23262b" stroke-width="3"/>', *(f'<path d="M{x} {y} Q{x+110} {y-14} {x+220} {y}" fill="none" stroke="#3a4048" stroke-width="6"/>' for y in (58, 312))]
        b += [star(x+110, 160, n, 3, 62, [RED])]
        b += [f'<path d="M{x+95} 258 H{x+125} V276 H{x+140} V290 H{x+118} V276 H{x+95} Z" fill="{BRASS}" stroke="{INK}" stroke-width="1.5"/>', line(x+110, 258, x+84, 240, INK, 6)]
    b += ['<path d="M168 292 V324" stroke="#d9a41c" stroke-width="5" stroke-linecap="round"/>', '<path d="M150 336 H186 L181 322 H155 Z" fill="#8a6a48" stroke="#23262b"/>']
    b += [f'<rect x="398" y="190" width="84" height="146" fill="#1b1c20" stroke="{WOOD}" stroke-width="5" transform="rotate(4 440 260)"/>']
    b += [f'<path d="M{410+9*i+(j%2)} {208+20*j} l-1 12" stroke="#d8d2c2" stroke-width="1.5"/>' for j in range(6) for i in range(7)]
    b += [person('alice', 306, 350, 1.12, -1, 30), person('oliver', 370, 350, 1.12, 1, -10)]
    save('1-clocks.svg', W, H, b, 'Two iron barrels with clocks. The hand with five hours goes everywhere, the one with six hours only to three')


def walks():
    W, H = 780, 330
    b = []
    for (n, a), x in zip(ROW, (135, 390, 645), strict=False):
        b.append(star(x, 124, n, a, 82, COL))
        rest, i = set(range(n)), 0
        rows = []
        while rest:
            w = walk(n, a, min(rest)); rest -= set(w); rows.append(w)
        for i, w in enumerate(rows):
            for j, k in enumerate(w):
                u, v = x+(j-(len(w)-1)/2)*30, 256+27*i-(len(rows)-1)*3
                b += [f'<rect x="{u-13:.1f}" y="{v-12:.1f}" width="26" height="23" rx="3" fill="{GLOW if k == 1 else "#fff"}" stroke="{COL[i]}" stroke-width="2.2"/>', text(u, v+5.5, k, 16)]
    save('1-walks.svg', W, H, b, 'Nine hours in three walks, eight hours in two walks, seven hours in one walk')


def still():
    W, H = 420, 250
    b = [f'<rect width="{W}" height="{H}" fill="#e9e2d2"/>', star(130, 124, 7, 3, 84, [RED])]
    b += [f'<path d="M268 60 H330 V96 H352 V120 H318 V96 H268 Z" fill="{BRASS}" stroke="{INK}" stroke-width="2"/>', line(300, 60, 344, 28, INK, 8), f'<circle cx="346" cy="26" r="9" fill="{RED}"/>']
    b += ['<path d="M335 128 q-8 14 0 20 q8 -6 0 -20" fill="#d9a41c"/>', lamp(335, 224, 1.1)]
    save('play-still.svg', W, H, b, 'A clock with seven hours and an oil tap')


dials()
clocks()
walks()
still()
