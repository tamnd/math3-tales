"""The pictures of A2 1.5. A panel is a row of three switches, and yellow is on."""
from math import cos, radians, sin

from kit import GREEN, INK, RED, SKIN, SOFT, arrow, cat, line, person, save, text

NIGHT = '#24262e'
GLOW = '#f6dd9a'
CREAM = '#f3ead6'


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


ON, OFF, PLATE = '#f2b632', '#3d4049', '#c9d0d6'
BAD = [('100', '110', '010'), ('010', '011', '001'), ('001', '101', '100'), ('100', '111', '011'), ('010', '111', '101'), ('001', '111', '110')]


def panel(x, y, s, w=126, rim=INK, label=True):
    """A panel with its middle at (x, y); s is a word like 101."""
    h = w*.42
    g = f'<rect x="{x-w/2:.1f}" y="{y-h/2:.1f}" width="{w}" height="{h:.1f}" rx="{w*.06:.1f}" fill="{PLATE}" stroke="{rim}" stroke-width="{w*.022:.1f}"/>'
    g += ''.join(f'<circle cx="{x+(k-1)*w*.3:.1f}" cy="{y}" r="{w*.115:.1f}" fill="{ON if c == "1" else OFF}" stroke="{INK}" stroke-width="{w*.016:.1f}"/>' for k, c in enumerate(s))
    return g + (text(x, y+h/2+w*.22, s, w*.19) if label else '')


def panels():
    W, H = 780, 400
    b = [f'<rect width="{W}" height="{H}" fill="#efe6d2"/>']
    b += [panel(110+187*(k % 4), 46+104*(k//4), f'{k:03b}', 134) for k in range(8)]
    b += [line(20, 226, 760, 226, '#b9ab8a', 2)]
    b += [panel(130, 300, '110', 168), text(260, 312, '+', 44), panel(390, 300, '101', 168), text(520, 312, '=', 44), panel(650, 300, '011', 168)]
    save('5-panels.svg', W, H, b, 'Eight panels with three switches each, in all settings from 000 to 111. Below, 110 and 101 pressed together make 011')


def made(front):
    out = [0]
    for p in front: out += [x ^ p for x in out]
    return out


def orders():
    W, H = 780, 372
    b = [f'<rect width="{W}" height="{H}" fill="#efe6d2"/>']
    for r, front in enumerate(([4, 2], [4, 2, 1], [4, 2, 1, 7])):
        y = 20+118*r; m = made(front); c = (RED, GREEN, RED)[r]
        b += [text(36, y+64, len(front), 46), arrow(66, y+48, 100, y+48, INK, 3, 11), text(140, y+63, len(m), 42, c)]
        for k in range(8):
            x, n = 190+72*k, m.count(k)
            b += [f'<rect x="{x}" y="{y+6}" width="64" height="62" rx="5" fill="{"#fffdf6" if n else "#cfc5ad"}" stroke="{INK}" stroke-width="1.6"/>', text(x+32, y+92, f'{k:03b}', 21, INK if n else '#7d745f')]
            b += [f'<circle cx="{x+32+(i-(n-1)/2)*28}" cy="{y+37}" r="11" fill="{c}"/>' for i in range(n)]
    save('5-orders.svg', W, H, b, 'Three rows with eight boxes. With two panels four boxes are empty, with three there is one dot in each box, and with four there are two dots in each box')


def plane():
    W, H = 780, 520
    cx, cy, R = 390, 316, 262
    A = {s: (cx+R*cos(radians(t)), cy+R*sin(radians(t))) for s, t in (('100', -90), ('010', 150), ('001', 30))}
    mid = lambda a, b: ((A[a][0]+A[b][0])/2, (A[a][1]+A[b][1])/2)  # noqa: E731
    P = {**A, '110': mid('100', '010'), '011': mid('010', '001'), '101': mid('100', '001'), '111': (cx, cy)}
    b = [f'<rect width="{W}" height="{H}" fill="#4a4844"/>', f'<circle cx="{cx}" cy="{cy}" r="{R/2}" fill="none" stroke="{GLOW}" stroke-width="5"/>']
    b += [line(*P[a], *P[c], CREAM, 5) for a, _, c in BAD]
    b += [panel(*P[s], s, 116, '#17181d', False) for s in P]
    save('5-plane.svg', W, H, b, 'A chalk drawing: a triangle, its three middle lines and a circle. On each line lie three of the seven panels')


def name():
    W, H = 780, 350
    b = [dark(W, H, [(400, 170, 250)], 'n')]
    for k in range(8):
        x = 62+94*k; b += [dial(x, 78, 38, 200+47*k, not 3 <= k <= 5)]
    b += [f'<rect x="0" y="128" width="{W}" height="6" fill="#3b3a3c"/>']
    b += [dunmirra(470, 336, 1.12, -1, -30), lamp(412, 336, 1.2), cat(344, 336, 1.05, '#121318'), person('oliver', 268, 336, 1.12, 1, 62), person('alice', 556, 336, 1.12, -1, 10)]
    b += [f'<g transform="translate(506 240) rotate(-8)"><rect x="-27" y="-20" width="54" height="36" rx="3" fill="#fffdf6" stroke="{INK}" stroke-width="1.5"/>' + line(-19, -9, 12, -9, RED, 3) + line(-19, 1, 19, 1, SOFT, 2) + '</g>']
    save('5-name.svg', W, H, b, 'Eight dials in a row, and only the middle ones are in the light. Oliver points at them, Dunmirra stands beside the lamp, Alice holds a card, and the cat sits below the fourth dial')


def still():
    W, H = 420, 250
    b = [f'<rect width="{W}" height="{H}" fill="{NIGHT}"/>']
    b += [panel(80+130*k, 74, s, 112, ON, False) for k, s in enumerate(('110', '101', '011'))]
    for k in range(8):
        hit = k in (0, 3, 5, 6); b += [f'<rect x="{14+50*k}" y="156" width="42" height="50" rx="5" fill="{GLOW if hit else "#3d4049"}"/>', text(35+50*k, 188, f'{k:03b}', 18, INK if hit else '#9a958a')]
    save('play-still.svg', W, H, b, 'Three panels in front, and only four of the eight settings are lit')


panels()
orders()
plane()
name()
still()
