"""The pictures of D1 1.3. Each outfit is a pair (coat, head) of sums.py, and the hours are the hours of the card."""
from itertools import product

from kit import GOLD, INK, PAPER, RED, SOFT, WOOD, arrow, line, person, save, text

COATS = ('#b8372e', '#2f5f9e', '#e2b320')   # red, blue, and yellow with a hood
HATS = ('cap', 'straw', 'fur', 'tall')
HOURS = [(h-1) % 12+1 for h in range(18, 30)]


def hat(kind, x, y, s=1.0, look=1):
    """A hat; (x, y) is the middle of the head that wears it. The head has the radius 14."""
    g = {
        'cap': f'<path d="M-16 -4 C-17 -23 14 -24 15 -5 Z" fill="#5f6b52" stroke="{INK}" stroke-width="1.4"/><path d="M4 -5 L26 -3" stroke="{INK}" stroke-width="4.5" stroke-linecap="round"/><circle cx="0" cy="-19" r="2.2" fill="{INK}"/>',
        'straw': f'<ellipse cx="0" cy="-7" rx="29" ry="6" fill="#ecd07c" stroke="#8a6a2c" stroke-width="1.4"/><path d="M-14 -8 C-14 -28 14 -28 14 -8 Z" fill="#ecd07c" stroke="#8a6a2c" stroke-width="1.4"/><path d="M-14 -11 H14" stroke="{RED}" stroke-width="4"/>',
        'fur': '<path d="M-20 -3 q-5 -5 0 -9 q-3 -7 4 -10 q3 -6 9 -4 q6 -5 12 0 q7 -1 9 5 q6 4 3 9 q4 5 -1 9 q-18 -5 -36 0 Z" fill="#7a4f33" stroke="#4d3120" stroke-width="1.6"/><path d="M-13 -14 l3 -5 M-3 -18 l2 -5 M7 -16 l4 -4 M-7 -9 l2 -4 M3 -9 l3 -4 M12 -8 l3 -4" stroke="#4d3120" stroke-width="1.3"/>',
        'tall': f'<path d="M-13 -8 L-15 -46 H15 L13 -8 Z" fill="#2b2a2e" stroke="{INK}"/><path d="M-13 -13 H13" stroke="#8c8794" stroke-width="4"/><path d="M-23 -7 H23" stroke="#2b2a2e" stroke-width="5" stroke-linecap="round"/>',
    }[kind]
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


HOOD = '<path d="M-19 16 C-25 -6 -14 -18 1 -44 C9 -18 22 -8 18 16 Z" fill="#e2b320" stroke="#93700c" stroke-width="1.6" stroke-linejoin="round"/>'


def watch(coat, head, x, y, s=1.0, look=1, lantern=False, arm=(24, -62), mood=0):
    """The night watch. coat is 0, 1, 2 or None for a man in his shirt; head is a hat, 'hood' or None."""
    c = '#f4efe2' if coat is None else COATS[coat]
    edge = '#a9a290' if coat is None else c
    g = '<path d="M-7 -26 V-3 H0 M7 -26 V-3 H14" fill="none" stroke="#3b3a36" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M-10 -100 H10 L19 -22 H-19 Z" fill="{c}" stroke="{edge}" stroke-width="{2 if coat is None else 6}" stroke-linejoin="round"/>'
    if coat is None: g += ''.join(f'<path d="M{d} -98 L{1.7*d} -24" stroke="#9db4c4" stroke-width="2"/>' for d in (-7, 0, 7))
    else: g += '<path d="M4 -98 L6 -24" stroke="#fff" stroke-width="1.4" opacity=".7"/>' + ''.join(f'<circle cx="{9+d/40}" cy="{-90+d}" r="1.8" fill="{PAPER}"/>' for d in (0, 16, 32))
    if coat == 2: g += f'<g transform="translate(0 -121)">{HOOD}</g>'
    ax, ay = arm
    g += f'<path d="M8 -92 L{ax} {ay}" stroke="{PAPER}" stroke-width="11" stroke-linecap="round"/><path d="M8 -92 L{ax} {ay}" stroke="{edge if coat is None else c}" stroke-width="8" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="4.5" fill="#f0cba8"/>'
    if lantern: g += f'<path d="M{ax} {ay} V{ay+7}" stroke="{INK}" stroke-width="2"/><circle cx="{ax}" cy="{ay+20}" r="25" fill="{GOLD}" opacity=".28"/><rect x="{ax-8}" y="{ay+8}" width="16" height="22" rx="3" fill="#ffe9a3" stroke="{INK}" stroke-width="2.4"/>'
    g += '<circle cx="0" cy="-119" r="14" fill="#f0cba8"/><path d="M13 -121 l6 5 l-6 2 Z" fill="#f0cba8"/>'
    if coat != 2: g += '<path d="M-14 -120 C-14 -108 -10 -106 -7 -106 L-9 -122 Z" fill="#6f6a63"/>'
    g += f'<circle cx="4" cy="-120" r="1.7" fill="{INK}"/><circle cx="10" cy="-120" r="1.7" fill="{INK}"/><path d="M3 {-111+mood} q4 {3-2*mood} 8 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
    if head in HATS: g += hat(head, 0, -125 if coat == 2 else -119)
    if head is None and coat != 2: g += '<path d="M-14 -119 C-17 -136 8 -139 13 -126 C5 -127 -6 -128 -14 -119 Z" fill="#6f6a63"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def hanger(coat, x, y, s=1.0):
    """A coat on a hanger. (x, y) is the point where the hanger hangs on the rope."""
    c = COATS[coat]
    g = f'<path d="M0 0 C9 -7 9 9 0 10 V18" fill="none" stroke="{INK}" stroke-width="2.6"/>'
    if coat == 2: g += f'<g transform="translate(0 46)">{HOOD}</g><path d="M-11 58 C-12 36 10 36 11 58 Z" fill="#93700c"/>'
    top = 58 if coat == 2 else 20
    g += f'<g transform="translate(0 {top})"><path d="M-9 0 H9 L24 10 L36 58 L25 62 L18 38 L23 98 H-23 L-18 38 L-25 62 L-36 58 L-24 10 Z" fill="{c}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/><path d="M2 2 L4 97" stroke="#fff" stroke-width="1.5" opacity=".7"/>'
    g += ''.join(f'<circle cx="8" cy="{d}" r="2.2" fill="{PAPER}"/>' for d in (18, 38, 58)) + '</g>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


# ---- 1: seven things on a rope
def sag(x): return 62+26*(1-((x-380)/350)**2)
pts = ' '.join(f'{x},{sag(x):.1f}' for x in range(30, 731, 20))
b = ['<rect width="760" height="380" fill="#eadfcb"/><rect y="326" width="760" height="54" fill="#b9966b"/>', *(line(0, y, 760, y, '#dccdb0', 1.5) for y in range(60, 320, 60))]
b += [f'<rect x="{x}" y="38" width="16" height="292" fill="{WOOD}" stroke="#6d4f30"/>' for x in (18, 726)]
b += [f'<polyline points="{pts}" fill="none" stroke="#8a6a3c" stroke-width="5"/><polyline points="{pts}" fill="none" stroke="#c9a66b" stroke-width="3" stroke-dasharray="5 3"/>', f'<circle cx="722" cy="{sag(722)+6:.0f}" r="7" fill="{RED}" stroke="{INK}"/>']
b += [hanger(i, x, sag(x), 1.05) for i, x in enumerate((88, 186, 284))]
for k, x in zip(HATS, (402, 482, 566, 648), strict=True): b += [line(x, sag(x), x, sag(x)+(40 if k != 'tall' else 26), INK, 1.6), f'<rect x="{x-3}" y="{sag(x)-7:.0f}" width="6" height="15" rx="2" fill="#e6cf9c" stroke="{INK}"/>', hat(k, x, sag(x)+(64 if k != 'tall' else 72), 1.1)]
b += [person('oliver', 372, 360, 1.12, 1, 52), person('alice', 470, 360, 1.12, 1, 62), watch(None, None, 640, 360, 1.18, -1)]
b += [f'<g transform="translate({x} {y}) rotate({a})"><path d="M0 0 C-10 -12 -20 -6 -13 2 C-18 8 -6 10 0 2 C6 10 18 8 13 2 C20 -6 10 -12 0 0 Z" fill="#b9a88c" stroke="{INK}" stroke-width="1"/><path d="M0 -5 V8" stroke="{INK}" stroke-width="2.4"/></g>' for x, y, a in ((560, 208, 20), (704, 176, -25))]
save('3-wardrobe.svg', 760, 380, b, 'Three coats and four hats hang on a rope: a red coat, a blue coat, a yellow coat with a pointed hood, a cap, a straw hat, a fur hat and a tall hat. Oliver and Alice look up at them, and a thin man in a striped shirt stands on the right. Two fat moths fly by')

# ---- 2: the card
X, Y, W, H = 116, 96, 126, 148
b = [f'<rect x="{X}" y="{Y}" width="{4*W}" height="{3*H}" fill="#fff"/>', *(hat(k, X+W*(j+.5), 72 if k == 'tall' else 64, 1.05) for j, k in enumerate(HATS)), *(hanger(i, 58, Y+H*i+(4 if i == 2 else 14), .86) for i in range(3))]
for n, (i, j) in enumerate(product(range(3), range(4))):
    x, y = X+W*j, Y+H*i
    b += [f'<rect x="{x}" y="{y}" width="{W}" height="{H}" fill="{COATS[i]}" fill-opacity=".1" stroke="{INK}" stroke-width="1.5"/>', watch(i, HATS[j], x+74, y+H-7, .77), text(x+22, y+30, HOURS[n], 24)]
save('3-card.svg', 640, 552, b, 'A table with three rows for the coats and four columns for the hats. In each of the twelve boxes stands one man with that coat and that hat, and a number for the hour: 6 to 9 in the first row, 10 to 1 in the second and 2 to 5 in the third')

# ---- 3: five o'clock
b = ['<rect width="760" height="390" fill="#33415c"/>']
for x, w, h, c in ((0, 120, 215, '#5a4a4a'), (120, 104, 180, '#4d5a52'), (224, 128, 232, '#5d5140'), (352, 98, 192, '#54485c'), (450, 126, 220, '#5a4a4a'), (576, 184, 186, '#4a5560')):
    b += [f'<rect x="{x}" y="{262-h}" width="{w}" height="{h}" fill="{c}"/><path d="M{x-6} {262-h} L{x+w/2} {226-h} L{x+w+6} {262-h} Z" fill="#7b3a2c"/>']
LIT = {(20, 80), (74, 140), (250, 66), (476, 74), (600, 110)}
for x, y in ((20, 80), (74, 80), (20, 140), (74, 140), (138, 112), (182, 112), (250, 66), (304, 66), (250, 130), (304, 130), (370, 104), (412, 104), (476, 74), (530, 74), (600, 110), (690, 110)):
    on = (x, y) in LIT
    b += [f'<rect x="{x}" y="{y}" width="26" height="34" fill="{"#ffd978" if on else "#28334a"}" stroke="#2a2622" stroke-width="2"/>']
    if on: b += [f'<circle cx="{x+13}" cy="{y+18}" r="6.5" fill="#6a4a2c"/><path d="M{x+3} {y+34} C{x+4} {y+23} {x+22} {y+23} {x+23} {y+34} Z" fill="#6a4a2c"/>']
b += ['<rect y="262" width="760" height="76" fill="#8b8478"/><path d="M0 338 H760" stroke="#5f594f" stroke-width="8"/><rect y="342" width="760" height="48" fill="#24536b"/>', *(f'<path d="M{x} {y} q9 -6 18 0 t18 0" fill="none" stroke="#6fa0b5" stroke-width="2"/>' for x, y in ((40, 366), (180, 378), (300, 360), (520, 378), (700, 366)))]
b += [f'<g transform="translate(610 372) rotate(-16)">{hat("tall", 0, 0, .95)}</g><path d="M572 368 C590 376 632 376 650 368 L652 384 H570 Z" fill="#24536b"/><path d="M570 372 q10 -5 20 0 M630 372 q10 -5 20 0" fill="none" stroke="#cfe3ea" stroke-width="2"/>']
b += [line(x, y, x-6, y+18, '#a9bccd', 1.2, 'opacity=".75"') for x, y in ((37*i % 760, 53*i % 330) for i in range(1, 64))]
b += [person('oliver', 156, 330, 1.12, 1, 30), *(f'<path d="M{156+1.12*d-4} 316 V331 H{156+1.12*d+11}" fill="none" stroke="#f4efe2" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>' for d in (-6, 7)), person('alice', 92, 330, 1.08, 1, -40), watch(2, 'hood', 420, 332, 1.3, 1, True, (34, -76))]
save('3-five.svg', 760, 390, b, 'Night and rain. The night watch walks along the canal in a yellow coat with a pointed hood and no hat, with a lantern in his hand. Oliver stands in his socks beside Alice and points. A tall hat swims in the canal, and people look out of the lit windows')

# ---- 4: the tree
b, DY = [], 36
for i in range(3):
    yc = 28+DY*(4*i+1.5)
    b += [line(40, 226, 176, yc, SOFT, 3), f'<rect x="180" y="{yc-54}" width="66" height="108" rx="8" fill="{PAPER}"/>', hanger(i, 213, yc-(54 if i < 2 else 58), .84 if i < 2 else .7)]
    for j in range(4):
        y, last = 28+DY*(4*i+j), i == 2 and j == 3
        b += [arrow(252, yc, 404, y, RED if last else INK, 2.6 if last else 1.5), text(520, y+7, 4*i+j+1, 20, RED if last else INK)]
        b += [f'<g transform="translate(450 {y+6}) scale(.5)">{HOOD}<circle cx="0" cy="0" r="13" fill="#f0cba8"/></g>' if last else hat(HATS[j], 450, y+(14 if j == 3 else 10), .74 if j < 3 else .58)]
b += ['<circle cx="40" cy="226" r="7" fill="#3b3a36"/>']
save('3-tree.svg', 580, 452, b, 'A tree that grows to the right. From one point three branches go to the three coats. From each coat four branches go to its hats. The last branch of the yellow coat is red and ends in a bare hood. The ends are numbered from 1 to 12')

# ---- the still picture of the play: two coats, two hats, two scarves and three pairs of gloves
SC, GL = ('#c2410c', '#4d7c5a'), ('#3b3a36', '#be185d', '#1d4ed8')
b = [f'<rect x="8" y="8" width="402" height="244" rx="8" fill="#fff" stroke="{SOFT}" stroke-width="2"/>']
for n, (c, h, s, g) in enumerate(product(range(2), range(2), range(2), range(3))):
    x, y = 42+48*(n % 8), 84+78*(n//8)
    b += [watch(c, HATS[h], x, y, .48), f'<path d="M{x-6} {y-51} H{x+6} M{x+4} {y-50} V{y-38}" stroke="{SC[s]}" stroke-width="4.5" stroke-linecap="round"/>', *(f'<circle cx="{x+d}" cy="{y-29}" r="3.8" fill="{GL[g]}"/>' for d in (-11, 11.5))]
save('play-still.svg', 418, 260, b, 'Twenty-four small men in three rows. No two of them have the same coat, hat, scarf and gloves')
