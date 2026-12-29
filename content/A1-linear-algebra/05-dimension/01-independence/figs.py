"""The pictures of A1 5.1. The keys and the walk are drawn from the numbers of sums.py."""
from math import cos, radians, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, line, person, save, text

BRASS, STONE, RUST = '#d3a63c', '#cfc8b8', '#8d6a4f'
KEYS = {'T': ((2, 1, 0, 0, 0, 0, 0, 0), BLUE), 'W': ((-1, 0, 0, 0, 0, 0, 0, 0), GREEN), 'C': ((1, 1, 0, 0, 0, 0, 0, 0), RED)}


def key(x, y, teeth, c, u=13, w=13):
    """A key that lies with its bow on the left; (x, y) is the middle of the bow. A tooth is a number: down is forward, a cut is back."""
    n = len(teeth); x1 = x+58+n*w+8
    p = [(x+17, y-7), (x1, y-7), (x1, y+7)]
    for i in reversed(range(n)):
        a, b, d = x+58+(i+1)*w, x+58+i*w, y+7+(u if teeth[i] > 0 else u*.9)*teeth[i]
        if teeth[i]: p += [(a-1.5, y+7), (a-1.5, d), (b+1.5, d), (b+1.5, y+7)]
    p.append((x+17, y+7))
    return (f'<circle cx="{x}" cy="{y}" r="16" fill="none" stroke="{c}" stroke-width="7"/>'
            f'<polygon points="{" ".join(f"{q:.1f},{r:.1f}" for q, r in p)}" fill="{c}" stroke="{c}" stroke-width="1.5" stroke-linejoin="round"/>')


def cross(x, y, c=RED, r=9):
    return line(x-r, y-r, x+r, y+r, c, 4)+line(x-r, y+r, x+r, y-r, c, 4)


# ---- 1: three keys and the window
b = []
for i, (t, c) in enumerate(KEYS.values()):
    b += [key(40, 60+92*i, t, c), text(226, 67+92*i, '({}, {})'.format(*t[:2]).replace('-', '−'), 22, c, 'start')]
x0, y0, st = 340, 30, 27
b.append(f'<rect x="{x0}" y="{y0}" width="250" height="236" rx="8" fill="#efe6d2" stroke="{WOOD}" stroke-width="8"/>')
for i in range(8):
    y = y0+24+27*i; at, mark = KEYS['T'][0][i], KEYS['C'][0][i]
    b.append(line(x0+18, y, x0+232, y, STONE, 5))
    b += [line(x0+70+st*k, y-4, x0+70+st*k, y+4, '#a59c88', 1.4) for k in range(-1, 6)]
    if mark: b.append(line(x0+70+st*mark, y-13, x0+70+st*mark, y+13, RED, 4))
    if at: b.append(f'<rect x="{x0+57}" y="{y-8}" width="26" height="16" rx="3" fill="none" stroke="#a59c88" stroke-dasharray="3 3"/>')
    b.append(f'<rect x="{x0+57+st*at}" y="{y-8}" width="26" height="16" rx="3" fill="{BRASS}" stroke="{INK}"/>')
save('1-window.svg', 620, 300, b, 'On the left three keys with eight teeth each and their numbers (2, 1), (−1, 0) and (1, 1); on the right a window with eight brass bolts on rails; the first bolt has moved two steps and the second one step, and red marks stand at one step on both rails')

# ---- 2: the street, the kettle and the drain
b = ['<rect width="760" height="400" fill="#dfe9ee"/>', f'<rect x="0" y="0" width="560" height="312" fill="#e9d6b4"/><path d="M0 0 H560 V24 H0 Z" fill="{RED}" opacity=".85"/>', '<rect x="560" y="60" width="200" height="252" fill="#d9c4a4"/><path d="M546 60 H760 V84 H560 Z" fill="#a8492e"/>']
b += [f'<rect x="50" y="86" width="220" height="150" fill="#fff3cf" stroke="{WOOD}" stroke-width="10"/>', line(160, 86, 160, 236, WOOD, 6)]
b += [f'<rect x="60" y="206" width="200" height="26" fill="#4a4a55"/><path d="M176 206 L182 166 H232 L238 206 Z" fill="#8fa3ad" stroke="{INK}" stroke-width="1.6"/><path d="M236 190 L254 168" stroke="#8fa3ad" stroke-width="9"/><path d="M184 164 C184 142 230 142 230 164" fill="none" stroke="{INK}" stroke-width="4"/><circle cx="207" cy="162" r="5" fill="{INK}"/>']
b += [f'<path d="M{256+d} {162-d} c10 -10 -8 -18 4 -30 c10 -10 -4 -16 2 -24" fill="none" stroke="#b9c4c9" stroke-width="5" stroke-linecap="round"/>' for d in (0, 13)]
b += [f'<rect x="330" y="104" width="112" height="208" fill="{GREEN}" stroke="{INK}" stroke-width="2"/><rect x="344" y="118" width="84" height="66" fill="#6d9a78"/><circle cx="424" cy="214" r="6" fill="{INK}"/><path d="M422 216 h4 l2 12 h-8 Z" fill="{INK}"/>', f'<rect x="352" y="240" width="76" height="17" fill="#efe6d2" stroke="{WOOD}" stroke-width="3"/>', *(f'<rect x="{357+8.6*i:.1f}" y="245" width="5" height="7" fill="{BRASS}"/>' for i in range(8))]
b += ['<rect y="312" width="760" height="88" fill="#a7a294"/>', *(f'<ellipse cx="{18+38*i+(19 if j%2 else 0)}" cy="{324+21*j}" rx="17" ry="8.5" fill="{"#bab4a5" if (i+j)%3 else "#b0aa9b"}"/>' for i in range(20) for j in range(4))]
b += [f'<ellipse cx="560" cy="362" rx="62" ry="25" fill="#23262e" stroke="{INK}" stroke-width="4"/><g transform="translate(528 366) scale(.5)">{key(0, 0, KEYS["C"][0], "#c2683f")}</g>', *(line(x, 362-22*(1-((x-560)/62)**2)**.5, x, 362+22*(1-((x-560)/62)**2)**.5, '#6b6f78', 5) for x in range(512, 612, 16))]
b += [person('clara', 300, 384, 1.12, -1, 4), person('alice', 478, 376, 1.08, 1, -30), person('oliver', 648, 378, 1.1, -1, -48)]
save('2-drain.svg', 760, 400, b, 'A street with cobbles: through the window of a workshop one sees a steaming kettle on a stove; Clara looks at it; Alice and Oliver stand on both sides of a drain, and under its bars lies a key')

# ---- 3: the walk on the cobbles
u = 92
ox, oy = 150, 236


def at(p):
    return ox+u*p[0], oy-u*p[1]


b = []
for i in range(-1, 5):
    for j in range(-1, 3): b.append(f'<rect x="{ox+u*i-u/2+3}" y="{oy-u*j-u/2+3}" width="{u-6}" height="{u-6}" rx="20" fill="#efeadd" stroke="{SOFT}"/>')
b += [f'<ellipse cx="{ox}" cy="{oy}" rx="30" ry="24" fill="#4a4d55"/>', *(line(ox+d, oy-17, ox+d, oy+17, '#8b8f99', 4) for d in (-16, -5.5, 5.5, 16))]
O, P, Q = (0, 0), (2, 1), (1, 1)
for s, e, c, dx, dy, name in ((O, P, BLUE, 26, 24, '(2, 1)'), (P, Q, GREEN, 0, -16, '(−1, 0)'), (Q, O, RED, -48, -8, '−(1, 1)')):
    (x1, y1), (x2, y2) = at(s), at(e)
    b += [arrow(x1, y1, x2, y2, c, 6, 20), text((x1+x2)/2+dx, (y1+y2)/2+dy, name, 20, c)]
save('3-walk.svg', 620, 330, [f'<g transform="translate(0 4)">{"".join(b)}</g>'], 'Cobbles as a grid with a drain; a blue arrow goes from the drain two to the right and one up, a green one goes one back to the left, and a red one goes back to the drain')

# ---- 4: two threads and three threads on a ring
b = []
for x0, y0, pulls in ((105, 120, ((0, 1), (180, 1))), (310, 120, ((20, 1), (140, 1), (260, 1))), (515, 120, ((-10, 1), (200, 1), (90, 1)))):
    up = x0 == 515
    b.append(f'<ellipse cx="{x0}" cy="{y0+(46 if up else 0)}" rx="94" ry="{34 if up else 94}" fill="#eadfc8" stroke="{WOOD}" stroke-width="3"/>')
    y = y0+(46 if up else 0)
    for i, (a, r) in enumerate(pulls):
        c = (BLUE, GREEN, RED)[i]; dy = -r*sin(radians(a))*(1 if a == 90 or not up else .35)
        b.append(arrow(x0+12*cos(radians(a)), y+12*dy, x0+76*cos(radians(a)), y+76*dy*(1.5 if a == 90 else 1), c, 5, 16))
    b.append(f'<ellipse cx="{x0}" cy="{y}" rx="12" ry="{12 if not up else 6}" fill="{PAPER}" stroke="{GOLD}" stroke-width="5"/>')
save('4-ring.svg', 620, 240, b, 'Three tables with a small ring: two threads that pull in opposite directions; three threads that pull in three directions of the table; two threads along the table and a third one straight up')

# ---- the play, standing still
W, H, s = 420, 280, 40
b = [f'<rect width="{W}" height="{H}" fill="#efe6d2"/>', *(line(10+s*i, 10, 10+s*i, 270, SOFT, 1.4) for i in range(11)), *(line(10, 30+s*j, 410, 30+s*j, SOFT, 1.4) for j in range(7))]
ox, oy = 170, 190
b += [cross(ox+s, oy-s), arrow(ox, oy, ox+2*s, oy-s, BLUE, 4, 13), f'<circle cx="{ox}" cy="{oy}" r="5" fill="{INK}"/><circle cx="{ox+2*s}" cy="{oy-s}" r="8" fill="{BRASS}" stroke="{INK}" stroke-width="2"/>']
save('play-still.svg', W, H, b, 'Squared paper with a red mark one step to the right and one step up; a blue arrow goes two steps to the right and one step up, and a brass point stands at its tip')
