"""The pictures of D1 1.4. The ten nails stand in the order of sums.py, and a handful is a list of in and out."""
from itertools import product

from kit import GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, cat, line, person, save, text

NAILS = ('long', 'tack', 'bent', 'rusty', 'brass', 'square', 'headless', 'ring', 'twisted', 'fat')
SHELF = ('long', 'brass', 'twisted', 'fat')
STEEL, DARK, RUST, BRASS = '#8d97a3', '#4b525c', '#a4572b', '#d9a92e'


def nail(kind, x, y, s=1.0):
    """A nail that points down; (x, y) is the middle of its head."""
    def pin(length, w=6, c=STEEL): return f'<path d="M{-w/2} 0 L{-w/2} {length-10} L0 {length} L{w/2} {length-10} L{w/2} 0 Z" fill="{c}" stroke="{DARK}" stroke-width="1.2" stroke-linejoin="round"/>'
    def head(w=18, h=6, c=STEEL): return f'<rect x="{-w/2}" y="-3" width="{w}" height="{h}" rx="2.4" fill="{c}" stroke="{DARK}" stroke-width="1.2"/>'
    g = {
        'long': lambda: pin(104)+head(),
        'tack': lambda: pin(36, 5)+'<path d="M-15 4 C-14 -11 14 -11 15 4 Z" fill="#8d97a3" stroke="#4b525c" stroke-width="1.2"/>',
        'bent': lambda: f'<path d="M0 0 V34 L20 64" fill="none" stroke="{DARK}" stroke-width="8" stroke-linejoin="round"/><path d="M0 0 V34 L19 62" fill="none" stroke="{STEEL}" stroke-width="5.6" stroke-linejoin="round"/>'+head(),
        'rusty': lambda: pin(74, 6, RUST)+head(18, 6, RUST)+''.join(f'<circle cx="{dx}" cy="{dy}" r="1.3" fill="#5d2c12"/>' for dx, dy in ((-1, 14), (1, 25), (-1, 38), (1, 50), (-5, 0), (4, 0))),
        'brass': lambda: pin(66, 6, BRASS)+f'<circle cx="0" cy="-2" r="8.5" fill="{BRASS}" stroke="#7a5b0f" stroke-width="1.2"/><circle cx="-2.5" cy="-5" r="2.2" fill="#fff4c8"/>',
        'square': lambda: pin(74, 9, '#6b727c')+f'<rect x="-10" y="-12" width="20" height="16" fill="#6b727c" stroke="{DARK}" stroke-width="1.4"/>',
        'headless': lambda: pin(70),
        'ring': lambda: pin(66)+f'<circle cx="0" cy="-10" r="10" fill="none" stroke="{DARK}" stroke-width="5.6"/><circle cx="0" cy="-10" r="10" fill="none" stroke="{STEEL}" stroke-width="3.2"/>',
        'twisted': lambda: pin(80, 8)+head()+''.join(line(-4, d+4, 4, d-1, DARK, 1.6) for d in range(12, 68, 8)),
        'fat': lambda: pin(88, 17, '#5b626c')+head(34, 10, '#5b626c')}[kind]()
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


# ---- 1: the box
b = [f'<rect width="760" height="290" fill="#efe3cd"/><rect x="24" y="24" width="712" height="196" rx="8" fill="{WOOD}" stroke="#6d4f30" stroke-width="3"/><rect x="42" y="40" width="676" height="164" rx="4" fill="#5c4630"/>']
b += [nail(n, 80+67*i, 70, 1.12) for i, n in enumerate(NAILS)]
b += ['<rect x="300" y="208" width="160" height="58" rx="10" fill="#c9a03a" stroke="#6b5312" stroke-width="2.5"/>', *(f'<rect x="{322+42*i}" y="218" width="32" height="38" rx="5" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>'+text(338+42*i, 247, 9, 27) for i in range(3))]
save('4-box.svg', 760, 290, b, 'A flat open box with ten nails side by side: a long one, a tack, a bent one, a rusty one, a brass one with a round head, one with a square head, one without a head, one with a ring, a twisted one and a fat one. On the front is a lock with three wheels that show 999')

# ---- 2: the list doubles
b = []
W, H, FIRST = 118, 40, NAILS[:3]
for c in range(4):
    x = 24+c*172
    n = 2**c
    if c: b += [f'<rect x="{x-6}" y="{16+H*n//2}" width="{W+12}" height="{H*n//2+2}" rx="6" fill="{RED}" fill-opacity=".1"/>', f'<path d="M{x-46} {14+H*n//4} H{x-14} M{x-46} {14+H*n//4} C{x-30} {14+H*n//4} {x-36} {16+3*H*n//4} {x-14} {16+3*H*n//4}" fill="none" stroke="#a39c8c" stroke-width="2.2"/>', f'<path d="M{x-14} {14+H*n//4} l-8 -4 v8 Z M{x-14} {16+3*H*n//4} l-8 -4 v8 Z" fill="#a39c8c"/>']
    for r in range(n):
        y = 18+H*r
        b += [f'<rect x="{x}" y="{y}" width="{W}" height="{H-6}" rx="4" fill="#fff" stroke="{SOFT}" stroke-width="1.6"/>']
        b += [nail(FIRST[k], x+22+37*k, y+(7 if k else 6), .26 if k == 0 else .5 if k == 1 else .38) for k in range(c) if r >> k & 1]
        if r == 0: b += [line(x+W/2-9, y+H/2-3, x+W/2+9, y+H/2-3, '#a39c8c', 2)]
    b += [text(x+W/2, 24+H*n+18, n, 24, INK)]
save('4-double.svg', 690, 384, b, 'Four lists of handfuls with 1, 2, 4 and 8 lines. Each list is the one before it, and then the same lines once more with a new nail: first the long one, then the tack, then the bent one')

# ---- 3: ten minutes to five
b = ['<rect width="760" height="390" fill="#efe3cd"/><rect y="344" width="760" height="46" fill="#b9966b"/>', *(line(0, y, 760, y, '#dfcfb2', 1.5) for y in range(60, 340, 60))]
b += [f'<circle cx="640" cy="78" r="46" fill="{PAPER}" stroke="{WOOD}" stroke-width="8"/>', *(f'<g transform="rotate({30*i} 640 78)">{line(640, 40, 640, 46, INK, 2.4)}</g>' for i in range(12)),
      f'<g transform="rotate({(16+50/60)*30} 640 78)">{line(640, 78, 640, 56, INK, 5)}</g><g transform="rotate(300 640 78)">{line(640, 78, 640, 44, INK, 3)}</g><circle cx="640" cy="78" r="4" fill="{INK}"/>']
b += [f'<rect x="90" y="262" width="560" height="14" fill="{WOOD}" stroke="#6d4f30" stroke-width="1.5"/>', *(f'<rect x="{x}" y="276" width="14" height="86" fill="#8f6d45"/>' for x in (108, 618))]
for i in range(16): b += [f'<rect x="{258+(i*7 % 5)}" y="{256-4.6*i:.1f}" width="86" height="5" fill="#fff" stroke="#a39c8c" stroke-width=".9"/>']
b += [nail(n, 112+15*i, 262-(96 if n == 'long' else 34 if n == 'tack' else 78)*.62, .62) for i, n in enumerate(NAILS[:9])]
b += [nail('fat', 440, 178, .94), person('oliver', 520, 366, 1.16, -1, 40), person('alice', 700, 366, 1.16, -1, 70)]
b += ['<g transform="translate(677 270) rotate(-18)"><rect x="-3" y="-52" width="6" height="40" rx="2" fill="#c9a66b" stroke="#6d4f30"/><rect x="-14" y="-66" width="28" height="15" rx="3" fill="#c9a66b" stroke="#6d4f30"/><path d="M-12 -66 V-76 M-7 -66 V-77 M-2 -66 V-77 M3 -66 V-77 M8 -66 V-77 M12 -66 V-76" stroke="#7a6a50" stroke-width="2.2"/></g>', cat(48, 346, .8)]
save('4-last.svg', 760, 390, b, 'A long table under a clock that shows ten to five. Nine nails stand on the left beside a pile of sixteen pages, and one fat nail stands alone. Oliver points at it, and Alice holds up a brush for the dishes')

# ---- 4: the form
def form(x, y, step, marks, box=34, c=RED):
    out = []
    for i, on in enumerate(marks):
        cx = x+step*i
        out += [f'<rect x="{cx-box/2}" y="{y}" width="{box}" height="{box}" rx="3" fill="#fff" stroke="{INK}" stroke-width="2"/>']
        if on: d = box*.3; m = y+box/2; out += [line(cx-d, m-d, cx+d, m+d, c, 4), line(cx-d, m+d, cx+d, m-d, c, 4)]
    return out
b = [f'<rect x="14" y="14" width="692" height="206" rx="4" fill="#fff" stroke="{SOFT}" stroke-width="2.5"/>', *(nail(n, 60+66*i, 46, .92) for i, n in enumerate(NAILS)), *form(60, 160, 66, [n in SHELF for n in NAILS], 40)]
save('4-form.svg', 720, 234, b, 'A slip of paper with the ten nails in a row and a square under each. The squares under the long nail, the brass one, the twisted one and the fat one have a cross')

# ---- 5: who is asked, and how many answers
b = [text(40, 46, '10 · 10 · 10 = 1000', 25, INK, 'start'), text(40, 226, '2 · 2 · 2 · 2 · 2 · 2 · 2 · 2 · 2 · 2 = 1024', 25, INK, 'start')]
for i in range(3):
    x = 40+196*i
    b += [f'<rect x="{x}" y="66" width="176" height="84" rx="8" fill="#f3dfa6" stroke="#6b5312" stroke-width="2"/>', *(text(x+20+34*(d % 5), 98+34*(d//5), d, 23, '#6b5312') for d in range(10))]
for i in range(10):
    x = 40+58.4*i
    b += [f'<rect x="{x:.1f}" y="246" width="46" height="84" rx="8" fill="#dfe9dd" stroke="{GREEN}" stroke-width="2"/>', line(x+14, 260, x+32, 278, RED, 4), line(x+14, 278, x+32, 260, RED, 4), f'<rect x="{x+12:.1f}" y="298" width="22" height="22" rx="2" fill="#fff" stroke="{INK}" stroke-width="1.8"/>']
save('4-asked.svg', 650, 350, b, 'Above are three boxes, each with the ten digits, and 10 · 10 · 10 = 1000. Below are ten boxes, each with a cross and an empty square, and the product of ten twos is 1024')

# ---- the still picture of the play
SEE = ('#c2410c', '#1d4ed8', '#4d7c5a', '#7a5aa0', '#a87c10')
b = []
for k, (row, col) in enumerate(((0, 0), (0, 1), (0, 2), (1, 0), (1, 1))):
    x, y, own = 8+136*col, 8+126*row, [n for n in range(32) if n >> k & 1]
    b += [f'<rect x="{x}" y="{y}" width="130" height="118" rx="7" fill="#fff" stroke="{SEE[k]}" stroke-width="3"/>', *(text(x+20+30*i, y+27+26*j, own[4*j+i], 17, SEE[k]) for j, i in product(range(4), range(4)))]
b += [person('alice', 345, 248, .92, -1, 50), f'<circle cx="308" cy="150" r="5" fill="{GOLD}"/>', f'<circle cx="300" cy="166" r="3.4" fill="{GOLD}"/>']
save('play-still.svg', 418, 260, b, 'Five cards with sixteen numbers each. The first one begins with 1, 3, 5, the second one with 2, 3, 6, the third one with 4, 5, 6, the fourth one with 8 and the fifth one with 16. Alice stands beside them')
