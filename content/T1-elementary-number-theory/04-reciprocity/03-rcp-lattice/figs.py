"""The pictures of T1 4.3: the orchard with the ditch, and the trees counted from two sides."""
from math import cos, radians, sin

from kit import GOLD, INK, PAPER, RED, SKIN, WOOD, cat, person, save, text

ROPE, DARK = '#c9a66b', '#8a6a3a'


def pirra(x, y, s=1.0, look=1, arm=10):
    """Pirrakarr: small and square, a brown waistcoat, a plaited grey beard, a knitted cap."""
    a = radians(arm)
    ax, ay = 14+34*cos(a), -66-34*sin(a)
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-9 -26 V-3 H-2 M9 -26 V-3 H16" fill="none" stroke="#3b3a36" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M-22 -76 H20 L24 -20 H-24 Z" fill="#6f8f8a" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"/><path d="M-20 -76 H18 L21 -30 H-23 Z" fill="#7a5638" stroke="{INK}" stroke-width="1"/>'
    g += f'<line x1="14" y1="-66" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{PAPER}" stroke-width="13" stroke-linecap="round"/><line x1="14" y1="-66" x2="{ax:.1f}" y2="{ay:.1f}" stroke="#6f8f8a" stroke-width="10" stroke-linecap="round"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="5.6" fill="{SKIN}"/>'
    g += f'<ellipse cx="1" cy="-93" rx="16" ry="17" fill="{SKIN}"/><path d="M-15 -90 C-14 -72 -4 -66 3 -66 C12 -67 18 -76 17 -88 C10 -82 -4 -82 -15 -90 Z" fill="#b9b4a8" stroke="{INK}" stroke-width=".7"/>'
    g += ''.join(f'<ellipse cx="{4+(1.6 if i % 2 else -1.6)}" cy="{-63+i*7}" rx="6" ry="4.6" transform="rotate({24 if i % 2 else -24} 4 {-63+i*7})" fill="#c8c3b8" stroke="{INK}" stroke-width=".8"/>' for i in range(4))
    g += f'<circle cx="4" cy="-34" r="3.4" fill="{RED}"/><path d="M-17 -96 C-17 -120 17 -122 18 -98 C8 -102 -6 -102 -17 -96 Z" fill="#8f4331" stroke="{INK}" stroke-width="1"/><circle cx="6" cy="-92" r="1.8" fill="{INK}"/><circle cx="13" cy="-92" r="1.8" fill="{INK}"/><path d="M2 -98 h7 M11 -98 h6" stroke="#8d897f" stroke-width="2.4"/></g>'
    return g


def quenna(x, y, s=1.0, look=1, arm=20, ear=False):
    """Quennadom: broad, a green dress, a yellow headscarf; ear: the scarf pushed back from the ear."""
    a = radians(arm)
    ax, ay = 11+38*cos(a), -84-38*sin(a)
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-7 -14 V-3 H-1 M8 -14 V-3 H14" fill="none" stroke="#5a3a28" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M-13 -94 H13 C16 -70 24 -40 27 -12 H-27 C-24 -40 -18 -70 -13 -94 Z" fill="#5c7f4a" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"/><path d="M0 -76 H14 L22 -18 H-4 Z" fill="#efe3c8" stroke="{INK}" stroke-width=".8"/>'
    g += f'<line x1="11" y1="-84" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{PAPER}" stroke-width="12" stroke-linecap="round"/><line x1="11" y1="-84" x2="{ax:.1f}" y2="{ay:.1f}" stroke="#5c7f4a" stroke-width="9" stroke-linecap="round"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="5" fill="{SKIN}"/>'
    g += f'<ellipse cx="1" cy="-111" rx="15" ry="16.5" fill="{SKIN}"/><path d="M-13 -100 C-22 -118 -10 -134 4 -131 C14 -129 17 -122 16 -116 C6 -122 -2 -120 -6 -112 C-6 -104 -2 -98 2 -95 C-4 -93 -10 -95 -13 -100 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.1"/>'
    g += (f'<path d="M-15 -128 C-28 -122 -30 -104 -20 -94" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linecap="round"/><path d="M-4 -115 q-7 -2 -6 5 q1 7 6 5" fill="#e6b68c" stroke="{INK}" stroke-width="1.1"/>' if ear else f'<path d="M0 -95 l-5 12 M2 -95 l5 11" stroke="{GOLD}" stroke-width="5" stroke-linecap="round"/>')
    g += f'<circle cx="6" cy="-112" r="1.7" fill="{INK}"/><circle cx="12" cy="-112" r="1.7" fill="{INK}"/><path d="M5 -103 q4 2.5 7 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/></g>'
    return g


def fog(x, y, w, h, o=.8):
    return f'<g fill="#eef0ee" opacity="{o}">'+''.join(f'<ellipse cx="{x+w*((i*37) % 100)/100:.0f}" cy="{y+h*((i*61) % 100)/100:.0f}" rx="{w*.16+i % 3*14:.0f}" ry="{h*.24+i % 4*4:.0f}"/>' for i in range(12))+'</g>'


PEAR, QUINCE, WATER = '#5c7f4a', '#e0b53f', '#6fa3b8'


def tree(x, y, s, fruit, crown):
    """A small old fruit tree."""
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-5 0 C-3 -24 -6 -40 -4 -58 M0 -34 L18 -58 M-3 -40 L-20 -62" stroke="#6b4a2a" stroke-width="8" fill="none" stroke-linecap="round"/>'
    g += ''.join(f'<ellipse cx="{u}" cy="{v}" rx="{r}" ry="{r*.8}" fill="{crown}"/>' for u, v, r in ((-24, -76, 25), (22, -74, 26), (0, -94, 28), (0, -70, 24)))
    return g+''.join(f'<circle cx="{u}" cy="{v}" r="4.6" fill="{fruit}" stroke="{INK}" stroke-width=".9"/>' for u, v in ((-30, -70), (-12, -92), (10, -72), (28, -82), (4, -106)))+'</g>'


def plan(x0, y0, p, q, u, r=12, nums=False):
    """The field of p and q from above, with the ditch from the corner."""
    m, n = (p-1)//2, (q-1)//2
    w, h = (m+.6)*u, (n+.6)*u
    t = min(w, h*p/q)
    g = f'<rect x="{x0}" y="{y0-h:.1f}" width="{w:.1f}" height="{h:.1f}" fill="#dfe6cf" stroke="{INK}" stroke-width="2"/>'
    g += f'<path d="M{x0} {y0} L{x0+t:.1f} {y0-t*q/p:.1f}" stroke="{WATER}" stroke-width="4"/>'
    for i in range(1, m+1):
        for j in range(1, n+1): g += f'<circle cx="{x0+i*u}" cy="{y0-j*u}" r="{r}" fill="{PEAR if p*j < q*i else QUINCE}" stroke="{INK}" stroke-width="1.6" fill-opacity=".62"/><circle cx="{x0+i*u}" cy="{y0-j*u}" r="{max(2.4, r*.2):.1f}" fill="{INK}"/>'
    if nums:
        g += ''.join(text(x0+i*u, y0+34, i*q//p, 26, PEAR, 'middle', 'font-weight="700"') for i in range(1, m+1))
        g += ''.join(text(x0-26, y0-j*u+9, j*p//q, 26, '#8a6400', 'middle', 'font-weight="700"') for j in range(1, n+1))
    return g


# ---- 1: the valley in the fog
b = ['<rect width="720" height="420" fill="#e3e7e3"/>', '<path d="M0 190 C120 90 230 110 330 200 C450 90 600 80 720 180 V420 H0 Z" fill="#cbd5c8"/><path d="M0 292 C200 276 520 276 720 292 V420 H0 Z" fill="#a9bd98"/>']
b += [tree(60, 300, .9, '#b9c25a', '#8fa983'), tree(196, 292, .8, '#b9c25a', '#9ab08f'), tree(650, 296, .9, QUINCE, '#93a874')]
b += [fog(0, 180, 720, 90, .62)]
b += [f'<path d="M306 420 C330 372 366 332 420 290 H452 C424 332 404 376 396 420 Z" fill="{WATER}" stroke="{INK}" stroke-width="1.6"/>', f'<path d="M280 372 L450 362 V374 L280 384 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>']
# the drum with the whole rope
b += [f'<circle cx="72" cy="348" r="52" fill="{WOOD}" stroke="{INK}" stroke-width="2.4"/><circle cx="72" cy="348" r="43" fill="{ROPE}" stroke="{DARK}" stroke-width="2"/>']+[f'<circle cx="72" cy="348" r="{r}" fill="none" stroke="{DARK}" stroke-width="1.4"/>' for r in (36, 29, 22)]+[f'<circle cx="72" cy="348" r="14" fill="#6b4a2a" stroke="{INK}" stroke-width="2"/>']
b += [pirra(160, 400, 1.22, 1, -30)]
b += [person('abel', 362, 398, 1.05, 1, 52)]
# the tree with the ladder
b += [tree(596, 388, 1.75, QUINCE, '#7d9a5c')]
b += ['<path d="M494 398 L534 236 M526 402 L562 240" stroke="#8a6a3a" stroke-width="7" stroke-linecap="round"/>']+[f'<path d="M{494+k*9.6:.0f} {382-k*35} l33 2" stroke="#8a6a3a" stroke-width="6" stroke-linecap="round"/>' for k in range(5)]
b += [quenna(518, 314, 1.05, 1, 40), f'<path d="M556 200 l30 -17 M557 187 l31 9" stroke="#8d949b" stroke-width="5" stroke-linecap="round"/><circle cx="553" cy="203" r="6" fill="none" stroke="{INK}" stroke-width="3"/><circle cx="552" cy="187" r="6" fill="none" stroke="{INK}" stroke-width="3"/>']
b += [person('oliver', 232, 404, 1.08, 1, 20), person('alice', 462, 408, 1.08, 1, 40), cat(684, 408, .9, INK, -1), fog(0, 396, 720, 30, .5)]
save('1-valley.svg', 720, 420, b, 'A valley in the fog with a ditch in the middle and a plank over it, on which the professor stands; on the left Pirrakarr with a big drum full of rope under the pear trees, on the right Quennadom on a ladder with large scissors in a quince tree; Oliver on the left, Alice and the cat on the right')

# ---- 2: the orchard from above
b = [f'<rect width="640" height="400" fill="{PAPER}"/>', plan(96, 326, 11, 7, 84, 19, True)]
b += [text(604, 360, 7, 32, PEAR, 'middle', 'font-weight="700"'), text(70, 32, 8, 32, '#8a6400', 'middle', 'font-weight="700"')]
save('2-orchard.svg', 640, 400, b, 'Three rows of five trees from above with a slanting ditch from the lower left corner; below the ditch 0, 1, 1, 2, 3 trees in the columns, together 7; above it 1, 3, 4 trees in the rows, together 8')

# ---- 3: three more fields
b = [f'<rect width="720" height="290" fill="{PAPER}"/>', plan(24, 222, 5, 7, 54, 12), plan(218, 222, 13, 7, 46, 11), plan(576, 222, 3, 7, 54, 12)]
for x, s, t, c in ((94, 3, 3, INK), (370, 9, 9, INK), (619, 2, 1, RED)): b += [text(x-26, 262, s, 27, PEAR, 'middle', 'font-weight="700"'), text(x, 262, '+', 24, c), text(x+26, 262, t, 27, '#8a6400', 'middle', 'font-weight="700"')]
save('3-fields.svg', 720, 290, b, 'Three fields from above: 2 by 3 trees with 3 on each side of the ditch, 6 by 3 trees with 9 on each side, and 1 by 3 trees with 2 below and 1 above')

# ---- the still picture of the play
b = [f'<rect width="640" height="300" fill="{PAPER}"/>', plan(60, 262, 13, 7, 66, 16)]
b += [f'<circle cx="540" cy="110" r="14" fill="{PEAR}" stroke="{INK}" stroke-width="1.8"/>', text(588, 121, 9, 34, PEAR, 'middle', 'font-weight="700"'), f'<circle cx="540" cy="180" r="14" fill="{QUINCE}" stroke="{INK}" stroke-width="1.8"/>', text(588, 191, 9, 34, '#8a6400', 'middle', 'font-weight="700"')]
save('play-still.svg', 640, 300, b, 'A field of 6 by 3 trees with a ditch from the corner, 9 trees on each side')
