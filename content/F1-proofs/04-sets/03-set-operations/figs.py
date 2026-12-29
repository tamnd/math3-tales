"""The pictures of F1 4.3. The rings hold nine and eleven things, four of them both, as in sums.py."""
from kit import GOLD, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text

LIT = '#ffd36b'


def loxenn(x, y, s=1.0, look=1, arm=None, skates=False):
    """The keeper of the house: seventy-nine, a brown house coat, a white moustache, and often a pair of roller skates round his neck."""
    g = person(('edmund', dict(h=124, coat='#7d5a3c', hair='#f3f0e6')), x, y, s, look, arm)
    g += f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M0 -88 H14 L17 -14 H-7 Z" fill="#7d5a3c"/><path d="M4 -88 L6 -20" stroke="#5f4526" stroke-width="1.6"/><path d="M7 -103 C2 -105 -5 -101 -8 -92 C0 -92 6 -96 8 -99 C11 -96 17 -92 23 -93 C21 -101 14 -105 7 -103 Z" fill="#fbfaf5" stroke="#a9a498" stroke-width=".9"/><path d="M-16 -104 C-22 -114 -16 -124 -7 -120 L-9 -108 Z" fill="#fbfaf5" stroke="#a9a498" stroke-width=".9"/></g>'
    if arm is not None: g += f'<g transform="translate({x} {y}) scale({s*look} {s}) rotate({-arm} 7 -82)"><path d="M7 -82 H49" stroke="{PAPER}" stroke-width="11" stroke-linecap="round"/><path d="M7 -82 H49" stroke="#7d5a3c" stroke-width="8" stroke-linecap="round"/><circle cx="49" cy="-82" r="4.6" fill="#f0cba8"/></g>'
    if skates: g += f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-7 -88 Q-6 -70 -7 -62 M8 -88 Q9 -70 8 -62" fill="none" stroke="{INK}" stroke-width="1.6"/>{skate(-7, -48, .62)}{skate(8, -48, .62)}</g>'
    return g


def quonna(x, y, s=1.0, look=1, arm=None):
    """The packer: a brick red work dress, dark hair, and a pencil behind each ear."""
    g = person(('nell', dict(h=130, coat='#a5482f', hair='#2f2320')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-15 -124 L6 -112" stroke="{GOLD}" stroke-width="4" stroke-linecap="round"/><path d="M6 -112 l4 2" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/></g>'


def skate(x, y, s=1.0, c=RED):
    """One roller skate; (x, y) is the middle of its sole."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-14 -4 V-24 H-3 L0 -13 L15 -10 V-4 Z" fill="{c}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/><rect x="-16" y="-4" width="33" height="4" fill="#59636c" stroke="{INK}"/><circle cx="-10" cy="5" r="5" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/><circle cx="11" cy="5" r="5" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/></g>'


def spoon(x, y, s=1.0, turn=0, c='#d5dbe0'):
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({s})"><path d="M-2 6 L-3.4 30 Q0 34 3.4 30 L2 6 Z" fill="{c}" stroke="{INK}" stroke-width="1.4"/><ellipse cx="0" cy="-8" rx="9" ry="14" fill="{c}" stroke="{INK}" stroke-width="1.6"/><path d="M-4 -14 Q-6 -8 -3 -2" fill="none" stroke="#fff" stroke-width="2.4"/></g>'


def kettle(x, y, s=1.0, c='#4a6b7c'):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-13 -20 C-14 -40 14 -40 13 -20" fill="none" stroke="{INK}" stroke-width="3.4"/><path d="M15 -6 L30 -20 L33 -15 L18 6 Z" fill="{c}" stroke="{INK}" stroke-width="1.5"/><path d="M-20 14 C-24 -10 -14 -20 0 -20 C14 -20 24 -10 20 14 Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/><path d="M-11 -20 H11" stroke="{INK}" stroke-width="3"/><circle cx="0" cy="-24" r="3" fill="{INK}"/></g>'


def duck(x, y, s=1.0, c='#e0b23c', look=1):
    return f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-22 -2 C-24 14 14 18 18 2 C19 -4 12 -6 8 -8 C2 -4 -14 -2 -22 -2 Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/><circle cx="12" cy="-14" r="8.5" fill="{c}" stroke="{INK}" stroke-width="1.6"/><path d="M19 -15 L29 -12 L19 -9 Z" fill="{RED}" stroke="{INK}"/><circle cx="14" cy="-16" r="1.7" fill="{INK}"/><path d="M-12 2 Q-4 9 6 3" fill="none" stroke="{INK}" stroke-width="1.4"/><circle cx="-10" cy="16" r="4" fill="{WOOD}" stroke="{INK}"/><circle cx="9" cy="16" r="4" fill="{WOOD}" stroke="{INK}"/></g>'


def candle(x, y, s=1.0, c=GOLD):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-14 16 H14 L10 10 H4 V-4 H9 V-9 H-9 V-4 H-4 V10 H-10 Z" fill="{c}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/><rect x="-5" y="-27" width="10" height="18" fill="{PAPER}" stroke="{INK}" stroke-width="1.3"/><path d="M0 -27 v-5" stroke="{INK}" stroke-width="1.6"/></g>'


def lamp(x, y, s=1.0):
    """A hand lamp that hangs from the point (x, y)."""
    return f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="26" r="44" fill="{LIT}" opacity=".28"/><path d="M-8 12 C-10 -4 10 -4 8 12" fill="none" stroke="{INK}" stroke-width="2.4"/><path d="M-9 12 H9 L12 38 H-12 Z" fill="{LIT}" stroke="{INK}" stroke-width="1.6"/><rect x="-13" y="37" width="26" height="6" fill="{INK}"/><rect x="-10" y="8" width="20" height="5" fill="{INK}"/></g>'


def coach(x, y, w=190, s=1.0):
    """The last coach of the train; (x, y) is the left end of the rails under it."""
    g = f'<rect x="0" y="-130" width="{w}" height="98" rx="8" fill="#2f6b3e" stroke="{INK}" stroke-width="2"/><path d="M0 -130 Q{w/2} -154 {w} -130 Z" fill="#26402c" stroke="{INK}" stroke-width="2"/><path d="M0 -58 H{w}" stroke="{GOLD}" stroke-width="3"/>'
    n = int(w//62); g += ''.join(f'<rect x="{14+i*(w-14)/n:.1f}" y="-114" width="40" height="42" rx="4" fill="{LIT}" stroke="{INK}"/>' for i in range(n))
    g += f'<rect x="-4" y="-32" width="{w+8}" height="8" fill="{INK}"/>'+''.join(f'<circle cx="{k}" cy="-15" r="15" fill="#59636c" stroke="{INK}" stroke-width="3"/><circle cx="{k}" cy="-15" r="4" fill="{INK}"/>' for k in (34, w-34))
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def teapot(x, y, s=1.0, c='#d5dbe0'):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-17 -6 C-34 -12 -32 12 -15 8" fill="none" stroke="{INK}" stroke-width="5"/><path d="M-17 -6 C-34 -12 -32 12 -15 8" fill="none" stroke="{c}" stroke-width="2.4"/><path d="M15 6 C26 4 24 -10 34 -14 L30 -18 C18 -14 20 -4 13 -5 Z" fill="{c}" stroke="{INK}" stroke-width="1.5"/><path d="M-19 0 C-20 -20 20 -20 19 0 C18 16 8 18 0 18 C-8 18 -18 16 -19 0 Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/><path d="M-10 -14 H10" stroke="{INK}" stroke-width="1.6"/><circle cx="0" cy="-19" r="3.6" fill="{c}" stroke="{INK}" stroke-width="1.4"/><path d="M-11 -4 Q-12 4 -8 10" fill="none" stroke="#fff" stroke-width="2.6"/></g>'


def cup(x, y, s=1.0, c='#fffdf7', broken=False):
    """A cup on its saucer; a broken one has a crack and no handle."""
    g = '' if broken else f'<path d="M14 -10 C28 -14 26 8 11 6" fill="none" stroke="{INK}" stroke-width="5.4"/><path d="M14 -10 C28 -14 26 8 11 6" fill="none" stroke="{c}" stroke-width="2.6"/>'
    top = 'M-16 -14 H16' if not broken else 'M-16 -14 L-6 -14 L-2 -5 L3 -10 L7 -3 L10 -14 L16 -14'
    g += f'<path d="{top} C15 6 9 14 0 14 C-9 14 -15 6 -16 -14 Z" fill="{c}" stroke="{INK}" stroke-width="1.7" stroke-linejoin="round"/>'
    if broken: g += f'<path d="M-2 -5 L-5 3 L1 6 L-2 13" fill="none" stroke="{INK}" stroke-width="1.5"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}<ellipse cx="0" cy="16" rx="21" ry="3.6" fill="{c}" stroke="{INK}" stroke-width="1.4"/></g>'


def mirror(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-3" y="8" width="6" height="20" rx="2" fill="#d5dbe0" stroke="{INK}" stroke-width="1.4"/><ellipse cy="-6" rx="14" ry="16" fill="#d5dbe0" stroke="{INK}" stroke-width="1.6"/><ellipse cy="-6" rx="9.5" ry="11.5" fill="#bfe0e8" stroke="{INK}" stroke-width="1"/><path d="M-4 -4 L3 -13" stroke="#fff" stroke-width="2.4"/></g>'


def jug(x, y, s=1.0, c='#d5dbe0'):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M11 -10 C27 -14 25 12 11 8" fill="none" stroke="{INK}" stroke-width="5"/><path d="M11 -10 C27 -14 25 12 11 8" fill="none" stroke="{c}" stroke-width="2.4"/><path d="M-19 -20 L12 -18 C8 -8 15 0 13 8 C12 15 6 17 0 17 C-8 17 -14 14 -14 6 C-14 -4 -8 -8 -12 -14 Z" fill="{c}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/><path d="M-8 0 Q-10 6 -6 11" fill="none" stroke="#fff" stroke-width="2.6"/></g>'


def tongs(x, y, s=1.0, turn=0):
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({s})"><path d="M-9 20 C-14 -4 -5 -22 0 -22 C5 -22 14 -4 9 20" fill="none" stroke="{INK}" stroke-width="5.6" stroke-linecap="round"/><path d="M-9 20 C-14 -4 -5 -22 0 -22 C5 -22 14 -4 9 20" fill="none" stroke="#d5dbe0" stroke-width="2.8" stroke-linecap="round"/></g>'


def sieve(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M12 -4 H34" stroke="{INK}" stroke-width="5.6" stroke-linecap="round"/><path d="M12 -4 H34" stroke="#d5dbe0" stroke-width="2.8" stroke-linecap="round"/><path d="M-15 -6 C-14 14 13 14 14 -6 Z" fill="#d5dbe0" stroke="{INK}" stroke-width="1.6"/><path d="M-8 -1 v.1 M0 -1 v.1 M8 -1 v.1 M-4 4 v.1 M4 4 v.1" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/></g>'


def bell(x, y, s=1.0, c='#d5dbe0'):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -26 V-14" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><circle cy="16" r="4.4" fill="{INK}"/><path d="M-16 13 C-9 4 -12 -14 0 -14 C12 -14 9 4 16 13 Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/></g>'


def frame(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-15" y="-19" width="30" height="38" rx="2" fill="#d5dbe0" stroke="{INK}" stroke-width="1.6"/><rect x="-9" y="-13" width="18" height="26" fill="#f3ead6" stroke="{INK}"/><circle cy="-3" r="5" fill="#8b8476"/><path d="M-8 13 C-7 2 7 2 8 13 Z" fill="#8b8476"/></g>'


def caddy(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-14" y="-12" width="28" height="30" rx="2" fill="#a5482f" stroke="{INK}" stroke-width="1.6"/><rect x="-11" y="-20" width="22" height="9" rx="2" fill="#7d3220" stroke="{INK}" stroke-width="1.6"/><path d="M0 10 V0 M0 3 Q-8 2 -8 -5 Q0 -5 0 3 M0 1 Q8 0 8 -7 Q0 -7 0 1" fill="{GOLD}" stroke="{GOLD}" stroke-width="1.6"/></g>'


def bowl(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-10 -6 h9 v-9 h9 v9 h6" fill="#fffdf7" stroke="{INK}" stroke-width="1.3"/><path d="M-18 -6 H18 C17 10 8 13 6 14 L10 18 H-10 L-6 14 C-8 13 -17 10 -18 -6 Z" fill="#cfe3e6" stroke="{INK}" stroke-width="1.6"/></g>'


def rope(cx, cy, rx, ry, c=RED):
    """A ring of rope: a dark line, a light one, and turns of the strands."""
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{INK}" stroke-width="9"/><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{c}" stroke-width="6.4"/><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{PAPER}" stroke-width="6.4" stroke-dasharray="2.5 10"/>'


HEAP = [(0, 0, 60, 44, '#7d5a3c'), (62, 0, 56, 36, '#8f2f3f'), (120, 0, 70, 52, '#35557a'), (22, 46, 52, 34, '#4d7c5a'), (78, 38, 40, 40, '#b98a52'), (122, 54, 62, 34, '#a8742e'), (58, 82, 58, 34, '#5b6f8a'), (120, 90, 66, 34, '#9a6a86'), (84, 118, 50, 36, '#c9a86a'), (138, 126, 46, 38, '#7d5a3c')]


def heap(x, y, s=1.0):
    """The mountain of furniture, (x, y) is its left lower corner."""
    g = ''.join(f'<rect x="{a}" y="{-b-h}" width="{w}" height="{h}" rx="3" fill="{c}" stroke="{INK}" stroke-width="1.6"/><path d="M{a+8} {-b-h/2} H{a+w-8}" stroke="{INK}" opacity=".45"/>' for a, b, w, h, c in HEAP)
    return f'<g transform="translate({x} {y}) scale({s})">{g}<path d="M20 -80 v-26 h22 v26 M20 -92 h22" fill="none" stroke="{INK}" stroke-width="4"/></g>'


# ---- 1: two rings side by side, and the teapot between them
b = ['<rect width="760" height="430" fill="#d9ccb0"/><rect y="250" width="760" height="180" fill="#8d8069"/>', coach(-70, 262, 190, 1.05), heap(560, 272, 1.06)]
for k in range(5): b.append(f'<path d="M{70-k*2} {404-k*6} L{140-k} {262-k*6} H{640+k} L{712+k*2} {404-k*6} Z" fill="{["#7a4f74", "#c0a15a", "#4d7c5a", "#a5482f", "#35557a"][k]}" stroke="{INK}" stroke-width="1.6"/>')
b += [f'<path d="M84 370 L150 248 H630 L696 370 Z" fill="none" stroke="{GOLD}" stroke-width="3" stroke-dasharray="10 6"/>', rope(236, 318, 122, 42, '#c9cdd2'), rope(540, 318, 122, 42, '#c98a3c')]
b += [mirror(172, 314, .72), candle(214, 300, .8, '#d5dbe0'), bell(262, 304, .72), frame(306, 316, .7), teapot(480, 300, .74, '#5b8fc0'), cup(530, 310, .74), kettle(580, 304, .74), caddy(622, 318, .68)]
b += [f'<rect x="352" y="276" width="70" height="40" rx="3" fill="#fffdf7" stroke="{INK}" stroke-width="2"/><path d="M362 316 L354 338 M412 316 L420 338" stroke="{INK}" stroke-width="3"/>', *(line(362, 286+i*9, 412-(i % 2)*12, 286+i*9, '#8b8476', 2.4) for i in range(3))]
b += [f'<path d="M300 246 Q388 186 478 246" fill="none" stroke="{PAPER}" stroke-width="3.4" stroke-dasharray="7 6"/>', arrow(470, 240, 482, 250, PAPER, 3.4, 13), arrow(308, 240, 296, 250, PAPER, 3.4, 13), teapot(388, 196, 1.25)]
b += [person('oliver', 268, 268, .94, 1, 30), loxenn(514, 266, .96, -1, 30, skates=True), quonna(686, 420, 1.0, -1, 14), person('alice', 90, 420, 1.0, 1, 20), jug(148, 340, .8), person('abel', 170, 262, .82, 1), cat(388, 398, .7)]
save('1-between.svg', 760, 430, b, 'In the hall lies a pile of carpets, and on it two rings of rope side by side, silver things in the left one and things for tea in the right one; a boy and an old man carry a silver teapot from one ring to the other and back, between the rings stands a small sign; a girl with a milk jug in her hand looks at the rope')

# ---- 2: the rings across each other, seen from above
SILVER = [(mirror, 100, 164, 1.0), (candle, 158, 118, 1.0, '#d5dbe0'), (bell, 176, 200, .95), (frame, 112, 252, .95), (spoon, 182, 286, .95, 30)]
BOTH = [(teapot, 372, 118, .98), (jug, 338, 186, .9), (tongs, 412, 186, .85, 14), (sieve, 362, 306, .95)]
TEA = [(teapot, 540, 98, 1.0, '#5b8fc0'), (cup, 616, 130, 1.0), (cup, 510, 172, .95, '#d98c72'), (caddy, 588, 206, 1.0), (kettle, 658, 200, .95), (bowl, 512, 256, 1.0), (cup, 590, 294, 1.0, '#9cc08a')]
b = ['<rect width="760" height="430" fill="#35557a"/>', f'<rect x="12" y="12" width="736" height="406" fill="none" stroke="{GOLD}" stroke-width="4" stroke-dasharray="14 8"/>']
b += ['<ellipse cx="268" cy="206" rx="214" ry="168" fill="#c9d3dc"/><ellipse cx="492" cy="206" rx="214" ry="168" fill="#eed3a8"/><path d="M380 63 A214 168 0 0 1 380 349 A214 168 0 0 1 380 63 Z" fill="#f7efda"/>', rope(268, 206, 214, 168, '#c9cdd2'), rope(492, 206, 214, 168, '#c98a3c')]
b += [f(*a) for f, *a in SILVER+BOTH+TEA]+[cat(374, 268, .82), duck(62, 384, 1.15), skate(676, 392, 1.0), skate(714, 392, 1.0)]
save('2-rings.svg', 760, 430, b, 'A blue carpet from above with two rings of rope that lie across each other. Only in the left ring: a mirror, a candlestick, a bell, a frame and a spoon of silver. In both rings: a teapot, a milk jug, sugar tongs and a strainer, and also the cat. Only in the right ring: seven things for tea that are not silver. Outside lie a wooden duck and a pair of roller skates')

# ---- 3: the first piece of the floor
b = ['<rect width="760" height="430" fill="#5c5044"/><rect y="236" width="760" height="194" fill="#8d8069"/>', f'<circle cx="150" cy="150" r="230" fill="{LIT}" opacity=".12"/>', coach(-60, 250, 190, 1.1)]
def P(u, v):   # a point of the floor, u to the right and v to the back, both from 0 to 1
    y = 412-160*v; m = 60+70*v; return m+u*(560-60*v), y
for i in range(10):
    for j in range(5):
        q = [P(i/10, j/5), P((i+1)/10, j/5), P((i+1)/10, (j+1)/5), P(i/10, (j+1)/5)]
        b.append('<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in q)+f' Z" fill="{"#f6f0e0" if (i+j) % 2 else "#2f2d2b"}" stroke="{INK}" stroke-width=".8"/>')
b += [f'<path d="M92 398 Q300 420 420 340 Q500 290 640 296" fill="none" stroke="{RED}" stroke-width="4"/>', heap(548, 334, 1.3)]
for k, (x, y) in enumerate(((58, 424), (640, 424), (690, 404))): b.append(f'<rect x="{x-46}" y="{y-26}" width="112" height="26" rx="13" fill="{["#7a4f74", "#c0a15a", "#4d7c5a"][k]}" stroke="{INK}" stroke-width="1.6"/><circle cx="{x+53}" cy="{y-13}" r="8" fill="none" stroke="{INK}" stroke-width="1.6"/>')
b += [loxenn(336, 376, 1.12, 1), f'<path d="M326 366 h22 v10 h-22 Z M348 372 h16 v6 h-16 Z" fill="#c9cdd2" stroke="{INK}" stroke-width="1.2"/>', f'<path d="M124 268 q8 -9 18 0 l14 4 v6 h-32 Z M160 270 q8 -9 18 0 l14 4 v6 h-32 Z" fill="{INK}"/>']
b += [person('oliver', 232, 270, .9, 1), person('alice', 272, 270, .9, 1), quonna(470, 268, .92, -1), cat(420, 398, .8, c='#4a4743', look=1), lamp(150, 60, 1.0)]
save('3-floor.svg', 760, 430, b, 'Evening in the hall. Rolled carpets lie at the edge, and where they lay there is a floor of black and white squares. Loxenn stands on it in his socks. A long red line runs in a curve across the squares and disappears under the mountain of furniture')

# ---- 4: the four words
b = ['<rect width="760" height="250" fill="#efe8d8"/>']
COL = '#e8a13a'
for k, (name, on) in enumerate((('M7 8 V-2 a7 7 0 0 0 -14 0 V8', 'M'), ('M7 -9 V1 a7 7 0 0 1 -14 0 V-9', 'LMR'), ('M-5 -11 L5 10', 'L'), ('', 'RO'))):
    x = 14+k*184; cx, y, r, d, h = x+90, 100, 52, 28, 43.8
    part = {'O': f'M{x+4} 26 H{x+176} V174 H{x+4} Z M{cx-d-r} {y} a{r} {r} 0 1 0 {2*r} 0 a{r} {r} 0 1 0 {-2*r} 0 Z M{cx+d-r} {y} a{r} {r} 0 1 0 {2*r} 0 a{r} {r} 0 1 0 {-2*r} 0 Z', 'M': f'M{cx} {y-h} A{r} {r} 0 0 1 {cx} {y+h} A{r} {r} 0 0 1 {cx} {y-h} Z', 'L': f'M{cx} {y-h} A{r} {r} 0 1 0 {cx} {y+h} A{r} {r} 0 0 1 {cx} {y-h} Z', 'R': f'M{cx} {y-h} A{r} {r} 0 1 1 {cx} {y+h} A{r} {r} 0 0 0 {cx} {y-h} Z'}
    b.append(f'<rect x="{x+4}" y="26" width="172" height="148" fill="{COL if "O" in on else "#fffdf7"}"/><circle cx="{cx-d}" cy="{y}" r="{r}" fill="#fffdf7"/><circle cx="{cx+d}" cy="{y}" r="{r}" fill="#fffdf7"/>')
    b += [f'<path d="{part[c]}" fill="{COL}"/>' for c in on if c != 'O']
    b.append(f'<rect x="{x+4}" y="26" width="172" height="148" fill="none" stroke="{INK}" stroke-width="2"/><circle cx="{cx-d}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="2.4"/><circle cx="{cx+d}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="2.4"/>')
    b += [text(x+22, 50, 'A', 19, extra='font-style="italic"'), text(x+158, 50, 'B', 19, extra='font-style="italic"')]
    b.append(text(cx-22, 216, 'A', 26, extra='font-style="italic"')+text(cx+22, 216, 'B', 26, extra='font-style="italic"')+f'<path d="{name}" transform="translate({cx} 207)" fill="none" stroke="{INK}" stroke-width="2.2"/>' if k < 3 else text(cx-5, 216, 'A', 26, extra='font-style="italic"')+text(cx+11, 205, 'c', 17, extra='font-style="italic"'))
save('4-words.svg', 760, 250, b, 'Four small pictures with two rings A and B across each other. In the first the middle is coloured, in the second both rings with the middle, in the third only the part of A outside B, in the fourth everything outside A')

# ---- the play, standing still
b = ['<rect width="420" height="236" fill="#35557a"/><circle cx="160" cy="112" r="92" fill="#c9d3dc"/><circle cx="262" cy="112" r="92" fill="#eed3a8"/><path d="M211 35.400 A92 92 0 0 1 211 188.600 A92 92 0 0 1 211 35.400 Z" fill="#f7efda"/>', rope(160, 112, 92, 92, '#c9cdd2'), rope(262, 112, 92, 92, '#c98a3c')]
b += [mirror(104, 86, .9), candle(112, 150, .9, '#d5dbe0'), teapot(212, 86, .84), text(211, 156, '?', 34, RED), cup(310, 86, .9), teapot(310, 146, .84, '#5b8fc0'), duck(36, 206, .95), skate(384, 212, .9)]
save('play-still.svg', 420, 236, b, 'Two rings across each other on a carpet. On the left a mirror and a candlestick of silver, in the middle a silver teapot and a question mark, on the right a cup and a blue pot, and outside a duck and a roller skate')
