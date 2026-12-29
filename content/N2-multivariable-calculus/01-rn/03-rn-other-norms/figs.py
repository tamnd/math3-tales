"""The pictures of N2 1.3. All places are the numbers of sums.py, and one square is one length of a hundred metres."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SKIN, SOFT, WOOD, line, person, save, text

FUR, FROST = '#8a7768', '#c3c8cc'


def folk(x, y, s, look, h, w, coat, arm, hair, back='', front=''):
    """A person of this chapter in a winter coat: h is the height, w the half width, arm the place of the hand."""
    top, (ax, ay) = -h + 17, arm
    g = back + '<path d="M-7 -20 V-4 H1 M7 -20 V-4 H15" fill="none" stroke="#4b3a2e" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M{-w*.75:.0f} {top+21} H{w*.75:.0f} L{w} -18 H{-w} Z" fill="{coat}" stroke="{coat}" stroke-width="8" stroke-linejoin="round"/>' + front
    g += f'<path d="M6 {top+27} L{ax} {ay}" stroke="{PAPER}" stroke-width="12" stroke-linecap="round"/><path d="M6 {top+27} L{ax} {ay}" stroke="{coat}" stroke-width="9" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="5" fill="{SKIN}"/>'
    g += f'<circle cx="0" cy="{top}" r="15" fill="{SKIN}"/><g transform="translate(0 {top})">{hair}</g><circle cx="5" cy="{top-1}" r="1.7" fill="{INK}"/><circle cx="11" cy="{top-1}" r="1.7" fill="{INK}"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def barsev(x, y, s=1.0, look=1, arm=(32, -70)):
    """The mule driver: broad, with a felt hat and a short beard."""
    hair = '<path d="M-14 1 C-14 14 -4 20 5 18 C14 17 16 8 14 3 C8 7 0 7 -6 3 Z" fill="#7b5a3a"/><path d="M-14 -5 C-13 -24 12 -26 14 -6 Z" fill="#4d5a3a"/><path d="M-22 -5 H22" stroke="#4d5a3a" stroke-width="5" stroke-linecap="round"/>'
    front = f'<path d="M0 -100 V-20" stroke="{INK}" stroke-width="1.3"/><path d="M-17 -56 H17" stroke="#c9a66b" stroke-width="5"/>'
    return folk(x, y, s, look, 140, 19, '#8a5a3b', arm, hair, '', front)


def clearer(x, y, s=1.0, look=1, up=False):
    """A snow clearer of the railway: flat cap, sash, and a shovel that he holds level or upright."""
    hair = '<path d="M-15 -4 C-14 -20 12 -20 15 -5 Z" fill="#26365e"/><path d="M8 -5 H22" stroke="#26365e" stroke-width="4" stroke-linecap="round"/>' + f'<path d="M3 7 H11" stroke="{INK}" stroke-width="1.4"/>'
    front = f'<path d="M-9 -84 L13 -30" stroke="{GOLD}" stroke-width="6"/>'
    shovel = '<g transform="translate(26 -58)">' + ('<path d="M0 34 V-40" stroke="#8a6a48" stroke-width="5" stroke-linecap="round"/><path d="M-11 -68 H11 V-46 Q0 -34 -11 -46 Z" fill="#7d8790"/>' if up else '<path d="M-24 4 L30 -2" stroke="#8a6a48" stroke-width="5" stroke-linecap="round"/><path d="M28 -14 L54 -16 V10 L30 10 Q24 -2 28 -14 Z" fill="#7d8790"/>') + '</g>'
    return folk(x, y, s, look, 124, 14, '#36508a' if up else '#5b6f9a', (26, -58), hair) + f'<g transform="translate({x} {y}) scale({s*look} {s})">{front}{shovel}</g>'


def mule(x, y, s=1.0, look=1, sit=False, load=True):
    """Perhaps, the lead mule. (x, y) is on the ground under her middle. She stands, or she sits like a dog."""
    leg = lambda a, b, c, d: f'<path d="M{a} {b} L{c} {d}" stroke="{FUR}" stroke-width="8" stroke-linecap="round"/><path d="M{c} {d-3} V{d}" stroke="{INK}" stroke-width="8" stroke-linecap="butt"/>'  # noqa: E731
    if sit:
        g = f'<path d="M-46 -8 C-62 -6 -66 -18 -60 -26" stroke="{FUR}" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M-46 0 C-58 -26 -34 -44 -12 -58 C8 -70 30 -72 34 -58 C38 -42 22 -30 10 -14 C2 -2 -10 0 -46 0 Z" fill="{FUR}"/>'
        g += leg(24, -46, 27, 0) + leg(14, -44, 15, 0) + f'<path d="M-34 -4 H-6" stroke="{FUR}" stroke-width="10" stroke-linecap="round"/><path d="M-6 -4 H2" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>'
        hx, hy = 24, -62
    else:
        g = f'<path d="M-46 -58 C-58 -50 -56 -36 -54 -28" stroke="{FUR}" stroke-width="5" fill="none" stroke-linecap="round"/>' + leg(-36, -40, -40, 0) + leg(-26, -40, -24, 0) + leg(24, -40, 22, 0) + leg(34, -40, 38, 0)
        g += f'<path d="M-48 -52 C-46 -72 34 -72 42 -58 C46 -40 30 -34 0 -34 C-30 -32 -48 -34 -48 -52 Z" fill="{FUR}"/>'
        hx, hy = 34, -60
    g += f'<path d="M{hx-10} {hy+4} L{hx+14} {hy-40} L{hx+30} {hy-34} L{hx+10} {hy+16} Z" fill="{FUR}" stroke="{FUR}" stroke-width="4" stroke-linejoin="round"/><path d="M{hx+12} {hy-46} C{hx+30} {hy-52} {hx+44} {hy-36} {hx+54} {hy-24} C{hx+52} {hy-14} {hx+40} {hy-16} {hx+18} {hy-28} Z" fill="{FUR}"/>'
    g += f'<path d="M{hx+45} {hy-31} L{hx+54} {hy-23} C{hx+52} {hy-15} {hx+46} {hy-15} {hx+40} {hy-17} Z" fill="#e6d9cc"/><circle cx="{hx+29}" cy="{hy-38}" r="2" fill="{INK}"/>'
    g += ''.join(f'<path d="M{hx+a} {hy-44} C{hx+a-8} {hy-60} {hx+a-4} {hy-74} {hx+a+2} {hy-78} C{hx+a+10} {hy-66} {hx+a+9} {hy-54} {hx+a+8} {hy-46} Z" fill="{FUR}" stroke="{INK}" stroke-width=".8"/>' for a in (9, 19))
    if load: g += (f'<g transform="translate(-4 -62) rotate({-32 if sit else 0})">' + f'<rect x="-24" y="-26" width="44" height="28" rx="4" fill="#d9b878" stroke="{INK}"/><path d="M-24 -12 H20 M-10 -26 V2 M8 -26 V2" stroke="#8a6a48" stroke-width="2.4"/><rect x="-17" y="0" width="30" height="22" rx="5" fill="{RED}" stroke="{INK}"/></g>')
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'




SKY, SNOW, ICE = '#cfe3f3', '#f7fafb', '#b9c6cf'
def dot(x, y, c, r=6): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="{PAPER}" stroke-width="1.5"/>'
def hut(x, y, c=INK, s=1.0): return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M-20 9 L0 -9 L20 9 Z" fill="#fff" stroke="{c}" stroke-width="2.4" stroke-linejoin="round"/><rect x="-5" y="-17" width="10" height="16" fill="#a5533a" stroke="{INK}"/></g>'
def bale(x, y, s=1.0): return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><rect x="-22" y="-26" width="44" height="26" rx="4" fill="#e3b84c" stroke="{INK}" stroke-width="1.6"/><path d="M-10 -26 V0 M10 -26 V0" stroke="{RED}" stroke-width="2.4"/><path d="M-20 -8 l7 -5 M-6 -8 l9 -6 M13 -6 l7 -6 M-4 -20 l8 3 M-19 -20 l6 3" stroke="#9a6b12" stroke-width="1.4"/></g>'
def bold(x, y, s, size, c, anchor='middle'): return text(x, y, s, size, c, anchor, 'font-weight="bold"')


# ---- 1: three ways to the rock
u, X, Y = 128, 92, 452
P = lambda a, b: (X+a*u, Y-b*u)  # noqa: E731
b = [f'<rect width="760" height="540" fill="{SNOW}"/>']+[line(X+i*u, 20, X+i*u, 520, '#e3e8ea', 1.4) for i in range(6)]+[line(20, Y-j*u, 740, Y-j*u, '#e3e8ea', 1.4) for j in range(4)]
b += [f'<path d="M{X-34} {Y} H{X+4*u} V{Y-3*u}" fill="none" stroke="#dfe6ea" stroke-width="58" stroke-linejoin="round" stroke-linecap="round"/>', f'<path d="M{X} {Y} H{X+4*u} V{Y-3*u}" fill="none" stroke="{GREEN}" stroke-width="5" stroke-dasharray="2 12" stroke-linecap="round"/>']
b += [line(*P(.22, .165), *P(3.72, 2.79), BLUE, 4, 'stroke-dasharray="14 9"'), f'<path d="M{X+1.9*u:.0f} {Y-1.62*u:.0f} q12 -20 26 -2 q15 -18 30 -2 q-18 -2 -27 16 q-10 -14 -29 -12 Z" fill="{INK}"/>']
b += [f'<path d="M{X+4*u-46} {Y-3*u+12} C{X+4*u-60} {Y-3*u-52} {X+4*u+50} {Y-3*u-66} {X+4*u+92} {Y-3*u-24} L{X+4*u+84} {Y-3*u+12} L{X+4*u+46} {Y-3*u+8} C{X+4*u+30} {Y-3*u-24} {X+4*u-18} {Y-3*u-26} {X+4*u-24} {Y-3*u+12} Z" fill="#8b939b" stroke="{INK}" stroke-width="2"/>', bale(X+4*u+8, Y-3*u+14)]
b += [hut(X, Y-4, GREEN, 1.35), mule(X+1.32*u, Y+20, .86, 1), clearer(X+3.3*u, Y+22, .72, -1), clearer(X+4*u+4, Y-1.55*u, .72, 1, True)]
b += [bold(X, Y+46, 'First Hut', 17, INK), bold(X+2.35*u, Y+56, 'along: 4', 21, GREEN), bold(X+4*u+44, Y-.85*u, 'up: 3', 21, GREEN, 'start'), bold(X+1.62*u, Y-1.55*u, 'crow: 5', 21, BLUE, 'end'), bold(24, 50, 'mule: 4 + 3 = 7', 21, GREEN, 'start'), bold(24, 80, 'clearers: 4, the longer piece', 21, RED, 'start')]
save('3-ways.svg', 760, 540, b, 'The hut, the terrace, the ramp and the rock with the hay, four to the east and three to the north')

# ---- 2: Perhaps sits
b = [f'<rect width="800" height="430" fill="{SKY}"/><circle cx="118" cy="66" r="30" fill="#ffd95a"/><path d="M0 210 L90 120 L160 190 L260 90 L352 200 L430 140 L520 220 L640 110 L800 220 V430 H0 Z" fill="#e6eef3" stroke="{ICE}" stroke-width="2"/>']
b += [f'<path d="M0 300 H520 C580 296 640 210 700 150 H800 V430 H0 Z" fill="{SNOW}" stroke="{ICE}" stroke-width="2"/>', '<path d="M560 430 C600 340 690 250 716 158 L772 158 C770 260 760 340 750 430 Z" fill="#dfe6ea"/>', '<path d="M0 352 H612 V430 H0 Z" fill="#dfe6ea"/>']
b += [f'<path d="M672 150 C664 78 724 58 800 74 V150 H784 C780 112 712 108 704 150 Z" fill="#8b939b" stroke="{INK}" stroke-width="2"/>', bale(744, 152, 1.05)]
b += [line(x, 352, x, 292, '#a56a35', 5) for x in (66, 206)]+[line(700, 300, 700, 252, '#a56a35', 5), line(724, 218, 724, 180, '#a56a35', 4)]
b += [mule(648, 402, 1.25, -1, True), barsev(424, 404, 1.12, 1, (24, -98)), f'<path d="M452 293 q10 6 16 -3 v-6 h8 v9 q-8 12 -24 5" fill="{WOOD}" stroke="{INK}"/>', person('oliver', 512, 404, 1.12, 1, 20), person('alice', 338, 404, 1.12, 1, -35)]
b += [f'<path d="M86 404 H266 V366 Z" fill="none" stroke="{BLUE}" stroke-width="3.4" stroke-linejoin="round"/><path d="M255 404 V393 H266" fill="none" stroke="{BLUE}" stroke-width="2"/>', bold(176, 424, '4', 18, BLUE), bold(280, 392, '1', 18, BLUE), bold(164, 376, '4.1', 18, BLUE), bold(700, 208, '2 more', 17, RED, 'end')]
save('3-sits.svg', 800, 430, b, 'A mule with a load sits on the ramp. A boy explains a triangle to her, and the hay lies further up under a rock')


# ---- 3 and 4: the shapes
def shapes(u, X, Y, small=False):
    q = lambda r: f'M{X+r*u} {Y} L{X} {Y-r*u} L{X-r*u} {Y} L{X} {Y+r*u} Z'  # noqa: E731
    g = [f'<rect x="{X-5*u}" y="{Y-5*u}" width="{10*u}" height="{10*u}" fill="#fbe3da" stroke="{RED}" stroke-width="4" stroke-dasharray="14 7"/>', f'<circle cx="{X}" cy="{Y}" r="{5*u}" fill="#dfe8fb" stroke="{BLUE}" stroke-width="4"/>', f'<path d="{q(5)}" fill="#dcebdf" stroke="{GREEN}" stroke-width="5" stroke-linejoin="round"/>']
    if small: g += [f'<rect x="{X-2.5*u}" y="{Y-2.5*u}" width="{5*u}" height="{5*u}" fill="#fbe3da" stroke="{RED}" stroke-width="4" stroke-dasharray="14 7"/>']
    return g
u, X, Y = 36, 224, 216
b = [f'<rect x="{X-5.8*u:.0f}" y="{Y-5.8*u:.0f}" width="{11.6*u:.0f}" height="{11.6*u:.0f}" fill="{SNOW}"/>']+shapes(u, X, Y)
b += [dot(X+i*u, Y-j*u, GREEN, 5) if abs(i)+abs(j) == 5 else f'<circle cx="{X+i*u}" cy="{Y-j*u}" r="2" fill="#8a9398"/>' for i in range(-5, 6) for j in range(-5, 6)]
b += [hut(X, Y+2, INK, .9)]
for y, c, s, (px, py) in ((62, RED, 'clearers: the longer one is 5', (X+5*u, Y-4.3*u)), (128, BLUE, 'crow: the straight way is 5', (X+4*u, Y-3*u)), (216, GREEN, 'mule: along and up make 5', (X+4.0*u, Y-1*u))): b += [line(px+6, py, 446, y-5, c, 1.8), bold(452, y, s, 18, c, 'start')]
save('3-shapes.svg', 716, 432, b, 'A square on its corner in a circle in a square, all with the hut in the middle')

u, X, Y = 34, 200, 196
b = shapes(u, X, Y, True)+[hut(X, Y+2, INK, .9)]
for y, c, s, (px, py) in ((46, RED, 'clearers say 5', (X+5*u, Y-4.7*u)), (100, BLUE, 'crow says 5', (X+4*u, Y-3*u)), (156, GREEN, 'mule says 5', (X+4.1*u, Y-.9*u)), (252, RED, 'clearers say 2.5', (X+2.5*u, Y+1.6*u))): b += [line(px+4, py, 398, y-5, c, 1.8), bold(404, y, s, 19, c, 'start')]
b += [dot(X+2.5*u, Y-2.5*u, INK, 6), text(404, 312, 'Near for the clearers,', 17, INK, 'start'), text(404, 335, 'twice as near as needed:', 17, INK, 'start'), text(404, 358, 'then she arrives.', 17, INK, 'start')]
save('3-nested.svg', 620, 392, b, 'A small square in a square on its corner, in a circle, in a big square')

# ---- the still picture of the play
u, X, Y = 17, 205, 98
b = [f'<rect x="{X-5.5*u}" y="{Y-5.5*u}" width="{11*u}" height="{11*u}" fill="{SNOW}"/>']+[line(X+i*u, Y-5.5*u, X+i*u, Y+5.5*u, SOFT, 1) for i in range(-5, 6)]+[line(X-5.5*u, Y+i*u, X+5.5*u, Y+i*u, SOFT, 1) for i in range(-5, 6)]
b += [f'<path d="M{X} {Y} H{X+4*u} V{Y-3*u}" fill="none" stroke="{GREEN}" stroke-width="4" stroke-dasharray="1 7" stroke-linecap="round"/>', line(X, Y, X+4*u, Y-3*u, BLUE, 3, 'stroke-dasharray="9 6"'), hut(X, Y, INK, .8), bale(X+4*u, Y-3*u+8, .6)]
save('play-still.svg', 410, 196, b, 'Squares of snow with a hut in the middle and a bale of hay at four east and three north')
