"""The pictures of F1 7.1. The numbers are the ones of sums.py."""
from kit import GOLD, INK, PAPER, RED, SKIN, WOOD, line, person, save, text

NIGHT, DARK, ROCK, ROCK2, LIT, MOON = '#2f3a55', '#232b40', '#6d6577', '#544d60', '#ffd36b', '#f6efcf'


def lamp(x, y, s=1.0, on=False, to=None, glow=True):
    """A lamp on a step; its foot is at (x, y). `to` is the place that the brass hand reaches, from the foot; without it the hand is folded."""
    g = f'<circle cx="0" cy="-25" r="30" fill="{LIT}" opacity=".2"/><circle cx="0" cy="-25" r="19" fill="{LIT}" opacity=".25"/>' if on and glow else ''
    g += f'<path d="M-6 0 H6 M0 0 V-14" stroke="{INK}" stroke-width="3.4" stroke-linecap="round"/><path d="M-8 -14 L-9.5 -33 H9.5 L8 -14 Z" fill="{LIT if on else "#5b5a57"}" stroke="{INK}" stroke-width="1.8"/><path d="M-12 -33 L0 -43 L12 -33 Z" fill="{INK}"/>'
    if on: g += '<path d="M0 -17 C-6 -22 -1 -25 0 -30 C2 -25 6 -22 0 -17 Z" fill="#e8762c"/>'
    g += f'<path d="M-9 -23 h-5 m0 -3 v6" stroke="{GOLD}" stroke-width="2.4" fill="none"/>'
    if to:
        a, b = to
        g += f'<path d="M9 -22 Q{a*.55:.1f} {-24:.1f} {a:.1f} {b:.1f}" stroke="{GOLD}" stroke-width="3" fill="none"/><path d="M{a-1:.1f} {b+4:.1f} L{a+5:.1f} {b-3:.1f} M{a:.1f} {b:.1f} l6 2 M{a:.1f} {b:.1f} l1 -6" stroke="{GOLD}" stroke-width="2.4" stroke-linecap="round"/>'
    else: g += f'<path d="M9 -20 q6 2 5 10" stroke="{GOLD}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})">{g}</g>'


def ixvern(x, y, s=1.0, look=1, plate=False):
    """The keeper of the lamps on his stool: thin and old, a cap, a brown coat, and one leg in plaster on a second stool."""
    g = ''.join(f'<path d="M{a} {b} H{a+w} M{a+4} {b} L{a+1} 0 M{a+w-4} {b} L{a+w-1} 0" stroke="{WOOD}" stroke-width="5" fill="none" stroke-linecap="round"/>' for a, b, w in ((-20, -40, 40), (62, -34, 26)))
    g += f'<path d="M4 -48 L30 -46 L30 -4 L38 -4" stroke="#4a4550" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M8 -50 L74 -43" stroke="{INK}" stroke-width="15" stroke-linecap="round"/><path d="M8 -50 L74 -43 L77 -55" stroke="#f7f5ee" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M-9 -44 L-8 -92 L8 -92 L11 -44 Z" fill="#7a5a3c" stroke="#7a5a3c" stroke-width="7" stroke-linejoin="round"/><circle cx="2" cy="-112" r="15" fill="{SKIN}"/>'
    g += f'<path d="M-13 -105 C-20 -108 -18 -120 -13 -121 Z" fill="#e9e6de" stroke="#bdb8aa" stroke-width=".8"/><path d="M-15 -119 C-15 -134 14 -135 17 -120 L25 -118 L-15 -118 Z" fill="#4a5560" stroke="{INK}" stroke-width="1"/><path d="M16 -112 l6 5 l-6 1" fill="{SKIN}" stroke="#b98a68" stroke-width="1"/>'
    g += f'<circle cx="6" cy="-113" r="1.7" fill="{INK}"/><circle cx="13" cy="-113" r="1.7" fill="{INK}"/><path d="M6 -103 q4 2.5 8 0" fill="none" stroke="{INK}" stroke-width="1.3" stroke-linecap="round"/>'
    g += f'<path d="M4 -86 L22 -64 L36 -66" stroke="{PAPER}" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M4 -86 L22 -64 L36 -66" stroke="#7a5a3c" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="38" cy="-66" r="4.4" fill="{SKIN}"/>'
    if plate: g += f'<path d="M30 -70 H62 Q58 -60 46 -60 Q34 -60 30 -70 Z" fill="#fff" stroke="{INK}" stroke-width="1.2"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def vernaxa(x, y, s=1.0, look=1, arm=None):
    """The guard of the train: short, a long green coat, a cap and a whistle."""
    g = person(('officer', dict(h=108, coat='#2f6b3e', hair='#8a4a2b')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M3 -74 Q9 -60 12 -52" fill="none" stroke="{PAPER}" stroke-width="1.4"/><rect x="9" y="-54" width="9" height="6" rx="2" fill="{GOLD}" stroke="{INK}" stroke-width=".7"/></g>'


def stairs(x, y, w, h, n, depth, c=ROCK, c2=ROCK2):
    """n steps that go up to the right from the foot (x, y); each step is w wide and h high."""
    d = f'M{x} {y}'+''.join(f' V{y-(k+1)*h:.1f} H{x+(k+1)*w:.1f}' for k in range(n))
    return f'<path d="{d} V{y+depth} H{x} Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'+''.join(line(x+k*w, y-k*h, x+k*w, y-(k+1)*h, c2, 3) for k in range(n))


def stars(p): return ''.join(f'<circle cx="{x}" cy="{y}" r="1.8" fill="{MOON}"/>' for x, y in p)
def cloud(x, y, s=1.0, c='#8d95a8', o=.95): return f'<path transform="translate({x} {y}) scale({s})" d="M-90 20 Q-112 -10 -74 -18 Q-66 -48 -30 -38 Q-8 -64 24 -40 Q62 -52 70 -20 Q106 -14 90 20 Z" fill="{c}" opacity="{o}"/>'


def barrier(x, y, w):
    """The seventh gate: a red and white bar on two posts."""
    k = w/7
    return ''.join(f'<rect x="{x+i*k:.1f}" y="{y-42}" width="{k:.1f}" height="11" fill="{RED if i % 2 == 0 else "#fffdf4"}" stroke="{INK}" stroke-width="1.2"/>' for i in range(7))+f'<path d="M{x-4} {y} V{y-50} M{x+w+4} {y} V{y-50}" stroke="{INK}" stroke-width="6"/>'


# ---- 1: step 40, and the next lamp is not lit yet
W, H, sw, sh = 760, 470, 104, 52
b = [f'<rect width="{W}" height="{H}" fill="{NIGHT}"/>', stars([(60, 50), (150, 110), (250, 34), (340, 92), (440, 40), (30, 190), (210, 180)]), cloud(660, 26, 1.5), cloud(500, 8, 1.1, '#7b8499')]
b += [stairs(-52, 470, sw, sh, 9, 40)]
at = lambda k: (-52+(k-36)*sw+30, 470-(k-36+1)*sh)                             # the lamp of step k, from 36 to 43
b += [lamp(*at(k), 1.15, k <= 40, (74, -58) if k < 40 else None) for k in range(36, 44)]
b += [f'<path d="M{at(40)[0]+9} {at(40)[1]-25} q20 -2 30 -20" stroke="{GOLD}" stroke-width="3.4" fill="none" stroke-linecap="round"/>']
x, y = at(41)
b += [f'<circle cx="{x+44}" cy="{y+22}" r="15" fill="none" stroke="#5f7f45" stroke-width="8"/><circle cx="{x+44}" cy="{y+22}" r="15" fill="none" stroke="#8fae5f" stroke-width="3" stroke-dasharray="3 6"/><path d="M{x+40} {y+37} l-5 12 M{x+48} {y+37} l5 12" stroke="{RED}" stroke-width="4"/>']
b += [person('oliver', at(39)[0]+58, at(39)[1], 1.0, 1, 40)]
ax, ay = at(37)
b += [person('alice', ax+50, ay, 1.0, 1, 60), f'<path d="M{ax+72} {ay-86} q8 -16 4 -30 m0 0 l-5 -8 m5 8 l1 -10 m-1 10 l7 -7" stroke="{GOLD}" stroke-width="4" fill="none" stroke-linecap="round"/>']
b += [f'<rect x="{ax+62}" y="{ay-86}" width="25" height="17" rx="2" fill="#dfe3e4" stroke="{INK}" stroke-width="1.2"/>', text(ax+74.5, ay-72.5, '40', 14)]
b += [text(at(k)[0]-12, at(k)[1]+34, str(k), 21, '#efe9f3') for k in range(37, 42)]
save('1-forty.svg', W, H, b, 'A steep staircase at night with a lamp on each step; the lamps up to number 40 burn, and each has a small brass hand that reaches the lamp on the next step; Oliver stands on step 39 and looks at lamp 40, whose hand is just opening, and Alice comes up behind him with a tin tag 40 and a brass hand; a wreath hangs on step 41, and above that all is dark')

# ---- 2: supper in the dark
W, H = 760, 430
b = [f'<rect width="{W}" height="{H}" fill="{DARK}"/>', stars([(330, 60)]), stairs(400, 352, 26, 22, 15, 90, '#3d3a4a', '#322f3e'), cloud(700, 30, 1.6, '#4c556b'), cloud(560, 6, 1.2, '#444c61')]
b += [f'<rect x="0" y="352" width="{W}" height="78" fill="#2c2a35"/>']
b += [lamp(414+k*26, 352-(k+1)*22, .62) for k in range(0, 13)]+[lamp(376, 354, .95)]
b += [f'<rect x="0" y="150" width="96" height="190" rx="8" fill="#5c2f2a" stroke="{INK}" stroke-width="2"/><rect x="20" y="176" width="54" height="58" rx="4" fill="#f2c665" stroke="{INK}" stroke-width="2"/><path d="M47 176 V234 M20 205 H74" stroke="{INK}" stroke-width="2"/><circle cx="26" cy="346" r="13" fill="{INK}"/><circle cx="76" cy="346" r="13" fill="{INK}"/>']
b += [f'<path d="M96 180 L260 392 H96 Z" fill="{LIT}" opacity=".07"/>']


def chair(x, y, who, s=.92, coat='#777', dress=False):
    """Somebody of the cast on a chair, with a plate on the knees."""
    return (f'<path d="M{x-17} {y-68} V{y} M{x-17} {y-32} H{x+20} V{y}" stroke="{WOOD}" stroke-width="5" fill="none"/>'
            f'<clipPath id="c{x}"><rect x="{x-60}" y="{y-220}" width="130" height="{220-30}"/></clipPath><g clip-path="url(#c{x})">{who}</g>'
            f'<path d="M{x} {y-38} L{x+26} {y-38} L{x+26} {y-4} l8 0" stroke="{coat}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M{x+12} {y-52} h32 q-4 10 -16 10 q-12 0 -16 -10 Z" fill="#fff" stroke="{INK}" stroke-width="1.2"/>')


y = 404
b += [chair(130, y, person('abel', 130, y+18, .92, 1, -30), coat='#3b3a36'), chair(196, y, vernaxa(196, y+6, .92, 1, -30), coat='#2f6b3e'), chair(258, y, person('alice', 258, y+2, .92, 1, -30), coat='#7a4a2b')]
b += [chair(322, y, person('oliver', 322, y+12, .92, 1, -30), coat='#4a4a55'), ixvern(404, y+8, .95, 1, True)]
b += [f'<rect x="354" y="404" width="22" height="12" rx="1.5" fill="#c9a25a" stroke="{INK}" stroke-width="1.2"/><path d="M357 407 h16" stroke="{RED}" stroke-width="3"/>', barrier(540, 398, 190)]
save('2-supper.svg', W, H, b, 'Night at the foot of the staircase; five people sit in a row with plates on their knees and look up, the keeper with his white leg on a stool; not one lamp burns, and the matchbox lies on the ground beside the first lamp')

# ---- 3: layers and folds
W, H = 640, 400
b, u, x0, y0 = [f'<rect width="{W}" height="{H}" fill="#fffdf7"/>'], 17, 70, 330
for n in range(5):
    x = x0+n*112
    b += [f'<rect x="{x}" y="{y0-(k+1)*u+2}" width="76" height="{u-4}" rx="6" fill="#d9e6ee" stroke="#2d6f94" stroke-width="1.8"/>' for k in range(2**n)]
    b += [line(x-10, y0-(n+1)*u, x+86, y0-(n+1)*u, RED, 4), text(x+38, y0+34, str(n), 26), text(x+38, y0-2**n*u-12, str(2**n), 24, '#2d6f94'), text(x+100, y0-(n+1)*u+7, str(n+1), 21, RED)]
b += [line(48, y0+3, 620, y0+3, INK, 2)]
save('3-folds.svg', W, H, b, 'Five stacks of paper with 1, 2, 4, 8 and 16 layers for 0, 1, 2, 3 and 4 folds; a red line at the height 1, 2, 3, 4 and 5 never comes above a stack')

# ---- 4: the light stops at the landing
W, H = 760, 460
b = [f'<rect width="{W}" height="{H}" fill="{NIGHT}"/>', stars([(60, 60), (160, 130), (260, 50), (370, 110), (90, 220), (450, 40)])]
n, a, h, X, Y = 64, 7.4, 4.6, 92, 424
b += [f'<path d="M{X} {Y}'+''.join(f' V{Y-(k+1)*h:.1f} H{X+(k+1)*a:.1f}' for k in range(n))+f' V{Y-n*h-h:.1f} H{X+n*a+96:.1f}'+''.join(f' V{Y-(n+1+k)*h:.1f} H{X+n*a+96+k*a:.1f}' for k in range(1, 16))+f' V{H} H{X} Z" fill="{ROCK}" stroke="{INK}" stroke-width="1.2"/>', f'<rect x="0" y="{Y}" width="{W}" height="40" fill="#3b3a44"/>']
b += [f'<circle cx="{X+(k-.5)*a:.1f}" cy="{Y-k*h-7:.1f}" r="{11 if k < 63 else 16}" fill="{LIT}" opacity=".18"/>' for k in range(64)]
b += [f'<rect x="{X+(k-.5)*a-1.8:.1f}" y="{Y-k*h-10:.1f}" width="3.6" height="7" rx="1.4" fill="{LIT}"/>' for k in range(64)]
lx, ly = X+63*a, Y-63*h
b += [f'<path d="M{lx-2:.1f} {ly-9:.1f} q12 -6 24 -14 m0 0 l-1 -7 m1 7 l6 -5 m-6 5 l7 1" stroke="{GOLD}" stroke-width="3" fill="none" stroke-linecap="round"/>']
px, py = X+n*a, Y-(n+1)*h
b += [''.join(f'<rect x="{px+8+i*11:.1f}" y="{py-3:.1f}" width="9" height="4" fill="{WOOD}" stroke="{INK}" stroke-width=".8"/>' for i in (0, 1, 3, 6)), f'<g transform="rotate(20 {px+86} {py})">{lamp(px+82, py+1, .8)}</g>']
b += [text(lx-26, ly-22, '63', 26, LIT), text(px+44, py-30, '64', 26, '#cfd3de'), text(X-6, Y-24, '0', 24, LIT), cloud(716, 34, 1.5)]
b += [ixvern(24, 452, .6, 1), person('oliver', 118, 454, .58, 1, 60), person('alice', 142, 454, .58, 1, 20)]
save('4-stop.svg', W, H, b, 'The whole lower staircase at night from far away; 64 lamps burn from the foot up to step 63, and the last brass hand reaches into the air, because on the landing 64 the floor is open and the lamp leans at the wall; above it all is dark')

# ---- the play, standing still
b = ['<rect width="420" height="236" fill="#2f3a55"/>', stairs(0, 226, 35, 14, 12, 20)]
b += [lamp(18+k*35, 226-(k+1)*14, .7, 4 <= k <= 8, (39, -42) if k != 8 else None) for k in range(12)]
b += [f'<path d="M{18+4*35-4} {226-5*14-52} l-16 -18" stroke="{WOOD}" stroke-width="4"/><circle cx="{18+4*35-3}" cy="{226-5*14-50}" r="6" fill="{RED}"/>', text(300, 200, '?', 40, PAPER)]
save('play-still.svg', 420, 236, b, 'Twelve steps with twelve lamps; a match was held to the fifth one, five lamps burn, and the next ones are waiting')
