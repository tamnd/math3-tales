"""The pictures of F1 2.5. The keys and the counts are the ones of sums.py."""
from itertools import product

from kit import GOLD, INK, PAPER, WOOD, cat, line, person, save, text

SKY, ROAD, STONE, LIT = '#e4ecef', '#cbbfa6', '#8d8a82', '#ffd36b'
WALLS = ['#e9cfae', '#d9b7a0', '#cfd5c0', '#e6d9b8', '#c9c4d4']
DOORS = ['#7a4a2b', '#2f6b5e', '#8f2f3f', '#35557a', '#a8742e', '#5a4a72']
GREEN, RED = '#4d7c5a', '#c2410c'


def door(x, y, w, h, c, s=None, lit=False):
    """A door on hinges; (x, y) is the left end of its sill."""
    g = f'<rect x="{x-3}" y="{y-h-3}" width="{w+6}" height="{h+3}" fill="{PAPER}" stroke="{INK}"/><rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{LIT if lit else c}" stroke="{INK}"/>'
    g += ''.join(f'<rect x="{x-2}" y="{y-h*k-3:.1f}" width="6" height="6" fill="{INK}"/>' for k in (.82, .2))+f'<circle cx="{x+w-6}" cy="{y-h*.45:.1f}" r="2.6" fill="{GOLD}" stroke="{INK}" stroke-width=".6"/>'
    return g+(text(x+w/2, y-h*.62, s, 14 if w < 40 else 17 if len(s) > 2 else 20, INK if lit else PAPER) if s is not None else '')


def kennax(x, y, s=1.0, look=1, arm=None):
    """The locksmith: a dark green dress, a leather apron, black hands and three files in the belt."""
    g = person(('clara', dict(h=130, coat='#31564f', hair='#26211f')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})">'+''.join(f'<path d="M{k} -62 l2 -18" stroke="#c9cdd2" stroke-width="2.6"/><path d="M{k} -62 l-1 8" stroke="{WOOD}" stroke-width="4"/>' for k in (-9, -4, 1))+f'<path d="M-15 -60 L15 -60" stroke="{INK}" stroke-width="3"/></g>'


def vernaxa(x, y, s=1.0, look=1, arm=None):
    """The guard of the train: short, a long green coat, a cap and a whistle."""
    g = person(('officer', dict(h=108, coat='#2f6b3e', hair='#8a4a2b')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M3 -74 Q9 -60 12 -52" fill="none" stroke="{PAPER}" stroke-width="1.4"/><rect x="9" y="-54" width="9" height="6" rx="2" fill="{GOLD}" stroke="{INK}" stroke-width=".7"/></g>'


def key(x, y, teeth, s=1.0, turn=0, c=GOLD):
    """A key that lies with its ring at (x, y); the three teeth have heights from 1 to 5."""
    g = f'<circle cx="0" cy="0" r="9" fill="none" stroke="{INK}" stroke-width="7"/><circle cx="0" cy="0" r="9" fill="none" stroke="{c}" stroke-width="4.6"/><rect x="11" y="-3" width="52" height="6" fill="{c}" stroke="{INK}" stroke-width="1.2"/>'
    g += ''.join(f'<rect x="{31+i*11}" y="2" width="8" height="{2+h*3.4:.1f}" fill="{c}" stroke="{INK}" stroke-width="1.2"/>' for i, h in enumerate(teeth))
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({s})">{g}</g>'


def bucket(x, y, s=1.0):
    """A bucket full of keys; (x, y) is the middle of its base."""
    g = ''.join(key(a, -34+b, t, .5, r) for a, b, t, r in ((-12, 0, (2, 4, 1), -70), (0, -4, (3, 1, 5), -95), (11, 0, (5, 2, 2), -110), (-4, 2, (1, 3, 4), -50), (6, 2, (4, 4, 2), -130)))
    g += f'<path d="M-22 -36 L22 -36 L16 0 L-16 0 Z" fill="#8f979c" stroke="{INK}" stroke-width="1.4"/><path d="M-20 -26 H20 M-17 -8 H17" stroke="#6d757a" stroke-width="2"/><path d="M-21 -34 C-18 -70 18 -70 21 -34" fill="none" stroke="{INK}" stroke-width="2"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def carrot(x, y, s=1.0, turn=0, teeth=None, soot=False):
    """A carrot with its green end at (x, y); with teeth it is cut like a key."""
    g = ''.join(f'<path d="M0 0 q{-10-k} {k*5} {-20} {k*7}" fill="none" stroke="{GREEN}" stroke-width="3" stroke-linecap="round"/>' for k in (-1, 0, 1))
    if teeth is None: g += f'<path d="M0 -8 C14 -10 46 -5 60 0 C46 5 14 10 0 8 Q-4 0 0 -8 Z" fill="#e07b2a" stroke="{INK}" stroke-width="1.2"/><path d="M14 -7 l2 5 M28 6 l1 -5 M40 -4 l1 3" stroke="#b85c18" stroke-width="1.4"/>'
    else:
        c = '#4a3524' if soot else '#e07b2a'
        g += f'<path d="M0 -8 L62 -5 V2 H28 V8 L0 8 Q-4 0 0 -8 Z" fill="#e07b2a" stroke="{INK}" stroke-width="1.2"/>'+''.join(f'<rect x="{31+i*11}" y="1" width="8" height="{2+h*3.4:.1f}" fill="{c}" stroke="{INK}" stroke-width="1"/>' for i, h in enumerate(teeth))
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({s})">{g}</g>'


def bird(x, y, s=1.0): return f'<g transform="translate({x} {y}) scale({s})"><path d="M-3 0 v8 M3 0 v8" stroke="{INK}" stroke-width="1.6"/><path d="M-22 -8 L-10 -9 C-8 -20 6 -24 12 -16 C16 -4 2 4 -8 0 Z" fill="#5b6f8a" stroke="{INK}"/><path d="M15 -16 l8 3 l-9 3 Z" fill="{GOLD}" stroke="{INK}" stroke-width=".7"/><circle cx="10" cy="-15" r="1.6" fill="{INK}"/></g>'


def gate(x, y, w, h, bolt=0):
    """The high iron gate in the wall, with rails under it; (x, y) is the left end of its foot. The lock is at the left side."""
    g = f'<rect x="{x-14}" y="{y-h-16}" width="{w+28}" height="{h+16}" fill="#6f6a60" stroke="{INK}" stroke-width="2"/><rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="#27303a"/>'
    g += ''.join(line(x+k, y, x+k, y-h, '#59636c', 7) for k in range(10, int(w), 22))+''.join(f'<rect x="{x}" y="{y-h*k:.0f}" width="{w}" height="10" fill="#59636c" stroke="{INK}"/>' for k in (.95, .56, .1))
    g += f'<rect x="{x+4}" y="{y-h*.56-20:.0f}" width="46" height="52" rx="4" fill="#8f979c" stroke="{INK}" stroke-width="2"/><circle cx="{x+27}" cy="{y-h*.56:.0f}" r="5" fill="{INK}"/><path d="M{x+24} {y-h*.56:.0f} h6 l3 16 h-12 Z" fill="{INK}"/>'
    return g+f'<rect x="{x-16+bolt}" y="{y-h*.56-10:.0f}" width="22" height="13" fill="#c9cdd2" stroke="{INK}"/>'


def coach(x, y, s=1.0):
    """The end of the last coach with its three steps on the right; (x, y) is the point on the rail under the left end."""
    g = f'<rect x="-10" y="-176" width="196" height="118" rx="8" fill="#2f6b3e" stroke="{INK}" stroke-width="2"/><path d="M-10 -176 Q88 -206 186 -176 Z" fill="#26402c" stroke="{INK}" stroke-width="2"/><path d="M-10 -92 H186" stroke="{GOLD}" stroke-width="3"/>'
    g += ''.join(f'<rect x="{k}" y="-156" width="40" height="44" rx="4" fill="#cfe0ea" stroke="{INK}"/>' for k in (12, 70, 128))
    g += f'<rect x="-10" y="-58" width="196" height="10" fill="#3b3a36"/><circle cx="50" cy="-26" r="24" fill="#59636c" stroke="{INK}" stroke-width="3"/><circle cx="50" cy="-26" r="6" fill="{INK}"/>'
    g += ''.join(f'<rect x="{186+i*16}" y="{-58+i*18}" width="{30}" height="7" fill="{WOOD}" stroke="{INK}"/>' for i in range(3))
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def board(x, y, n):
    """The board of the train with a clock, a key and the number of days."""
    return f'<rect x="{x}" y="{y}" width="92" height="50" fill="#26302b" stroke="{WOOD}" stroke-width="5"/>'+key(x+15, y+22, (3, 2, 3), .62, 0, '#e8e6da')+text(x+74, y+34, str(n), 26, '#e8e6da')


def scene(sky, ground, night=False):
    """The end of the street: the wall, the gate, the rails and the coach."""
    b = [f'<rect width="760" height="400" fill="{sky}"/>', f'<rect x="300" y="92" width="460" height="238" fill="#a98d74" stroke="{INK}" stroke-width="2"/>']
    b += [f'<rect x="{x}" y="{y}" width="38" height="14" fill="#9a7d65" opacity=".7"/>' for x, y in ((330, 120), (392, 150), (336, 196), (720, 112), (706, 190), (716, 262), (330, 262), (386, 226), (704, 296))]
    b += [f'<rect x="292" y="84" width="468" height="14" fill="#8a7059" stroke="{INK}"/>', f'<path d="M0 326 H760 V400 H0 Z" fill="{ground}"/>', '<path d="M0 344 H590" stroke="#6b665c" stroke-width="5"/>', *(line(x, 340, x-6, 356, '#7d5a34', 7) for x in range(20, 590, 34))]
    return b


def lamp(x, y, s=1.0):
    """A hand lamp that hangs from the point (x, y)."""
    return f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="26" r="44" fill="{LIT}" opacity=".28"/><path d="M-8 12 C-10 -4 10 -4 8 12" fill="none" stroke="{INK}" stroke-width="2.4"/><path d="M-9 12 H9 L12 38 H-12 Z" fill="{LIT}" stroke="{INK}" stroke-width="1.6"/><rect x="-13" y="37" width="26" height="6" fill="{INK}"/><rect x="-10" y="8" width="20" height="5" fill="{INK}"/></g>'


KEYS = [''.join(k) for k in product('12345', repeat=3)]


def fits(k, lock): return all(w in ('.', t) for t, w in zip(k, lock, strict=True))


# ---- 1: Friday noon at the gate
b = scene(SKY, ROAD)
b += [gate(438, 332, 160, 214), coach(44, 344, 1.34), board(66, 212, 6)]
b += [vernaxa(246, 380, 1.24, 1, 34), lamp(300, 262, .95), bucket(306, 388, 1.0)]
b += [f'<g transform="rotate(7 366 338)">{person("alice", 366, 338, 1.2, 1, 25)}</g>', key(424, 250, (2, 5, 1), .8, -38)]
b += [person('oliver', 652, 372, 1.22, -1, 20), person('abel', 716, 374, 1.12, -1, 4), carrot(672, 262, .8, 160)]
b += [f'<path d="M660 264 h26 l5 46 h-36 Z" fill="#cbb489" stroke="{INK}"/>', *(carrot(x, 268, .5, r) for x, r in ((666, 75), (673, 95), (681, 108)))]
b += [f'<rect x="392" y="366" width="368" height="40" fill="#9a958a" stroke="{INK}" stroke-width="2"/><path d="M392 384 H760 M440 366 V384 M520 384 V400 M600 366 V384 M690 384 V400" stroke="#7a766c" stroke-width="1.6"/>']
b += [key(404+i*8.7, 336, tuple(int(c) for c in KEYS[(i*37+8) % 125]), .5, 84) for i in range(40)]
b.append(bird(566, 326, 1.1))
save('1-gate.svg', 760, 400, b, 'A high iron gate in a wall at the end of a street; Alice stands on the lowest step of a green railway coach and leans over with a key to the large lock; the guard of the train holds a lamp; forty keys lie in a row on a low wall, and a bird sits on them; Oliver and the professor stand behind it with a bag of carrots')


# ---- 2: two keys side by side
def bigkey(x, y, teeth, flip=1, c=GOLD):
    """A large key that lies; flip = -1 turns the teeth up. A tooth None has an unknown height and is drawn with a question mark."""
    g = f'<circle cx="{x}" cy="{y}" r="26" fill="none" stroke="{INK}" stroke-width="13"/><circle cx="{x}" cy="{y}" r="26" fill="none" stroke="{c}" stroke-width="10"/><rect x="{x+31}" y="{y-8}" width="330" height="16" fill="{c}" stroke="{INK}" stroke-width="1.4"/>'
    for i, h in enumerate(teeth):
        a, tall = x+110+i*88, (3 if h is None else h)*13
        g += f'<rect x="{a}" y="{y+7 if flip > 0 else y-7-tall}" width="40" height="{tall}" fill="{"#fffdf7" if h is None else c}" stroke="{INK}" stroke-width="1.4"'+(' stroke-dasharray="5 4"' if h is None else '')+'/>'+text(a+20, y+flip*(tall/2+7)+7, '?' if h is None else str(h), 21)
    return g


b = ['<rect width="720" height="440" fill="#fffdf7"/><rect x="8" y="8" width="704" height="206" rx="10" fill="#e4ebdf"/><rect x="8" y="224" width="704" height="208" rx="10" fill="#f0dfd4"/>']
for y0, tops, lows, want in ((52, (None,)*3, (None,)*3, (1, 1, 1)), (268, (2, 1, 4), (2, 5, 2), (1, 0, 0))):
    b += [bigkey(56, y0, tops), bigkey(56, y0+126, lows, -1)]
    for i, w in enumerate(want):
        x = 56+110+i*88+20
        if w: b.append(f'<circle cx="{x+36}" cy="{y0+63}" r="14" fill="#fff" stroke="{GREEN}" stroke-width="2"/>'+text(x+36, y0+70, '=', 24, GREEN))
    if want[1]: b += [f'<rect x="470" y="{y0-26}" width="96" height="160" rx="6" fill="#8f979c" stroke="{INK}" stroke-width="2"/><circle cx="518" cy="{y0+40}" r="9" fill="{INK}"/><path d="M512 {y0+40} h12 l6 36 h-24 Z" fill="{INK}"/>', text(612, y0+84, '1', 58, GREEN)]
    else: b += [door(484, y0+142, 74, 152, DOORS[1], '7'), text(630, y0+84, '25', 58, RED)]
save('2-two-keys.svg', 720, 440, b, 'Above, two keys lie with their teeth against each other; each tooth has a question mark, and between the teeth of each pair stands a sign of equality; at the side is the lock of the gate and the number 1; below, the keys 2 1 4 and 2 5 2 with a sign of equality only at the first tooth; at the side is door 7 and the number 25')


# ---- 3: half past four
b = scene('#ecdcc0', '#c4b493')
b += [gate(430, 332, 170, 214, 14), coach(-96, 344, 1.34), f'<rect x="206" y="314" width="78" height="54" fill="#b98a52" stroke="{INK}"/><path d="M206 332 H284 M206 350 H284" stroke="#7d5a34" stroke-width="2"/>']
b += [f'<g transform="translate(246 0)"><clipPath id="up"><rect x="-80" y="120" width="160" height="212"/></clipPath><g clip-path="url(#up)">{kennax(0, 372, 1.28, -1, -30)}</g><path d="M4 316 H-34 V364 H-46" fill="none" stroke="#31564f" stroke-width="17" stroke-linejoin="round"/><path d="M-34 356 V368 H-48" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/></g>']
b += [f'<path d="M{x} {y} v-24 l11 -3 v22" fill="none" stroke="{INK}" stroke-width="2.4"/><ellipse cx="{x-4}" cy="{y}" rx="5" ry="3.8" fill="{INK}"/><ellipse cx="{x+7}" cy="{y-5}" rx="5" ry="3.8" fill="{INK}"/>' for x, y in ((196, 184), (236, 158), (202, 124))]
b += [f'<rect x="346" y="340" width="66" height="30" fill="#8f979c" stroke="{INK}"/>', person('alice', 372, 342, 1.2, 1, 16), carrot(420, 255, .86, -44, (4, 1, 3), True)]
b += [person('oliver', 566, 384, 1.24, -1, 34), f'<path d="M522 270 l-26 -14 l4 -6 l26 12 Z" fill="#c9cdd2" stroke="{INK}"/>', vernaxa(660, 384, 1.24, -1, 30), lamp(607, 272, .95)]
b += [carrot(452, 374, .7, 8, (5, 5, 5), True), '<path d="M524 392 q6 -9 14 -2 M548 388 q6 -8 12 0" fill="none" stroke="#e07b2a" stroke-width="4"/>', cat(318, 390, .8)]
save('3-carrot.svg', 760, 400, b, 'Late afternoon at the iron gate; Alice stands on a box and puts a black carrot with three teeth into the lock, and the bolt has moved a little; Oliver holds a pocket knife and the guard a lamp; the locksmith sits on her box with her back to them and hums')

# ---- 4: 125 dots, three times
b, OPEN = ['<rect width="720" height="452" fill="#fffdf7"/>'], ('2..', '2.4', '413')
for r, lock in enumerate(OPEN):
    y0 = 44+r*138
    b.append(f'<rect x="8" y="{y0-10}" width="704" height="128" rx="8" fill="{("#eee6d2", "#e6eadf", "#e2e6ee")[r]}"/>')
    b.append(door(30, y0+104, 50, 96, DOORS[(1, 4)[r]], '74'[r]) if r < 2 else f'<g transform="translate(24 {y0+106}) scale(.42)">{gate(0, 0, 150, 214)}</g>')
    for k in KEYS:
        a, c, d = (int(t)-1 for t in k); on = fits(k, lock); x, y = 128+a*102+d*19, y0+14+c*20
        b.append(f'<circle cx="{x}" cy="{y}" r="{7.6 if on else 4.4}" fill="{GOLD if on else "#fff"}" stroke="{INK if on else "#a8a294"}" stroke-width="1.2"/>')
    b.append(text(676, y0+66, str(sum(fits(k, lock) for k in KEYS)), 36))
b += [text(166+a*102, 26, str(a+1), 20) for a in range(5)]
save('4-counts.svg', 720, 452, b, 'Three rows with 125 dots each, in five fields with the numbers 1 to 5; in the row of door 7 the whole second field is golden, 25 dots; in the row of door 4 five dots of the second field; in the row of the gate one single dot in the fourth field')

# ---- the play, standing still
b = ['<rect width="420" height="236" fill="#e9e2d0"/>', f'<rect x="24" y="24" width="150" height="188" rx="10" fill="#8f979c" stroke="{INK}" stroke-width="2"/>']
for i, w in enumerate('2.3'):
    b.append(f'<rect x="{40+i*42}" y="44" width="34" height="{(5 if w == "." else int(w))*22}" fill="#3b3a36"'+(' stroke="#fffdf7" stroke-dasharray="4 4"' if w == '.' else '')+'/>'+text(57+i*42, 190, '•' if w == '.' else w, 24, INK if w == '.' else PAPER))
b += [key(206, 62, (2, 1, 3), 1.7), key(206, 134, (2, 4, 3), 1.7), text(364, 78, '1', 30), text(364, 150, '2', 30), f'<ellipse cx="282" cy="76" rx="14" ry="23" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="6 5"/><ellipse cx="282" cy="152" rx="14" ry="27" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="6 5"/>']
save('play-still.svg', 420, 236, b, 'A lock with three slots, the first 2 deep, the second open to all heights, the third 3 deep; beside it two keys, 2 1 3 and 2 4 3, with a ring around the second tooth, where they differ')
