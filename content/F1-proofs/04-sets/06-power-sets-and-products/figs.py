"""The pictures of F1 4.6. The seven boxes hold twelve hats, and the digits on the cube are top hat, straw hat, nightcap, as in sums.py."""
from kit import GOLD, INK, PAPER, RED, arrow, cat, line, person, save, text

LIT = '#ffd36b'


def quonna(x, y, s=1.0, look=1, arm=None):
    """The packer: a brick red work dress, dark hair, and a pencil behind each ear."""
    g = person(('nell', dict(h=130, coat='#a5482f', hair='#2f2320')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-15 -124 L6 -112" stroke="{GOLD}" stroke-width="4" stroke-linecap="round"/><path d="M6 -112 l4 2" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/></g>'


def crate(x, y, w, h, inside='', c='#c99f66', dark='#8f6b3c', lid=0, sheet=None):
    """An open box that one sees from the front, a little from above; (x, y) is the left lower corner of the front. The front is as low as a tray, so that one sees what is in it."""
    d = 16
    g = f'<path d="M{x} {y} L{x+d} {y-h} H{x+w-d} L{x+w} {y} Z" fill="{dark}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
    if lid: g += f'<path d="M{x+d} {y-h} L{x+d+lid*.25} {y-h-lid} H{x+w-d+lid*.25} L{x+w-d} {y-h} Z" fill="{c}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
    g += inside+f'<rect x="{x}" y="{y-h*.3:.1f}" width="{w}" height="{h*.3+10:.1f}" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'
    return g+(f'<path d="M{x+w*.5:.1f} {y-h*.3+4:.1f} v6" stroke="{INK}"/>' if sheet is None else sheet)


def coach(x, y, w=190, s=1.0):
    """The last coach of the train; (x, y) is the left end of the rails under it."""
    g = f'<rect x="0" y="-130" width="{w}" height="98" rx="8" fill="#2f6b3e" stroke="{INK}" stroke-width="2"/><path d="M0 -130 Q{w/2} -154 {w} -130 Z" fill="#26402c" stroke="{INK}" stroke-width="2"/><path d="M0 -58 H{w}" stroke="{GOLD}" stroke-width="3"/>'
    n = int(w//62); g += ''.join(f'<rect x="{14+i*(w-14)/n:.1f}" y="-114" width="40" height="42" rx="4" fill="{LIT}" stroke="{INK}"/>' for i in range(n))
    g += f'<rect x="-4" y="-32" width="{w+8}" height="8" fill="{INK}"/>'+''.join(f'<circle cx="{k}" cy="-15" r="15" fill="#59636c" stroke="{INK}" stroke-width="3"/><circle cx="{k}" cy="-15" r="4" fill="{INK}"/>' for k in (34, w-34))
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def hat(x, y, s=1.0, kind='top', c='#26211f'):
    """A hat that stands on its brim at (x, y)."""
    g = {'top': f'<path d="M-12 0 L-10 -26 H12 L13 0 Z" fill="{c}" stroke="{INK}"/><path d="M-12 -5 H13" stroke="{PAPER}" stroke-width="3"/><path d="M-21 0 H22" stroke="{INK}" stroke-width="4.4" stroke-linecap="round"/>',
         'wide': f'<path d="M-13 -1 C-12 -17 13 -17 14 -1 Z" fill="{c}" stroke="{INK}"/><ellipse cx="1" cy="0" rx="29" ry="5" fill="{c}" stroke="{INK}"/><circle cx="-11" cy="-7" r="4.5" fill="{RED}"/><circle cx="-4" cy="-8" r="3.6" fill="{GOLD}"/>',
         'cone': f'<path d="M-13 1 L2 -34 L15 1 Z" fill="{c}" stroke="{INK}"/><circle cx="2" cy="-35" r="4" fill="{GOLD}" stroke="{INK}" stroke-width=".8"/>'}[kind]
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def sheet(x, y, w, h, turn=0, inside=''):
    """A sheet of paper; (x, y) is its left upper corner."""
    return f'<g transform="translate({x} {y}) rotate({turn})"><rect x="3" y="4" width="{w}" height="{h}" fill="{INK}" opacity=".18"/><rect width="{w}" height="{h}" fill="#fffdf7" stroke="{INK}" stroke-width="1.5"/>{inside}</g>'


def straw(x, y, s=1.0):
    """A straw hat with a red ribbon; it stands on its brim at (x, y)."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-13 -1 C-14 -19 14 -19 14 -1 Z" fill="#e6c568" stroke="{INK}" stroke-width="1.3"/><path d="M-13.400 -5 Q0 -1 14 -5" fill="none" stroke="{RED}" stroke-width="4.6"/><ellipse cx="0" cy="1" rx="27" ry="4.6" fill="#e6c568" stroke="{INK}" stroke-width="1.3"/><path d="M-22 1 H22" stroke="#b08d35" stroke-width="1" stroke-dasharray="4 3"/></g>'


def cap(x, y, s=1.0):
    """A nightcap whose point hangs down, with a tassel."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-14 0 C-13 -22 0 -34 18 -26 C26 -22 28 -14 27 -7 C22 -13 17 -14 13 0 Z" fill="#8fb3cf" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"/><path d="M-8 -16 L9 -4 M0 -25 L15 -13" stroke="#fff" stroke-width="2.4" opacity=".8"/><rect x="-16" y="-4" width="31" height="7" rx="3.5" fill="#fffdf7" stroke="{INK}" stroke-width="1.2"/><circle cx="27" cy="-3" r="5" fill="{GOLD}" stroke="{INK}" stroke-width="1.2"/><path d="M24 1 l-1 7 M27 2 v7 M30 1 l1 7" stroke="{GOLD}" stroke-width="2"/></g>'


def topper(x, y, s=1.0): return hat(x, y, s, 'top', '#3a3532')


def hatmaker(x, y, s=1.0, look=1, arm=None, hats=False):
    """The hat maker: a blue grey coat, and grey hair that stands up in three directions when there is no hat on it."""
    g = person(('clara', dict(h=126, coat='#4a6b7c', hair='#bdb7ab')), x, y, s, look, arm)
    over = topper(0, -119, 1.0)+straw(0, -146, .92)+cap(0, -160, .92) if hats else '<path d="M-15 -110 C-24 -114 -30 -122 -28 -132 C-22 -126 -14 -124 -9 -122 C-10 -132 -6 -139 1 -144 C0 -136 4 -129 5 -123 C12 -125 19 -129 21 -137 C26 -126 20 -115 13 -111 C4 -114 -6 -114 -15 -110 Z" fill="#bdb7ab" stroke="#8f897d" stroke-width="1" stroke-linejoin="round" transform="translate(0 -4)"/>'+f'<path d="M3 -108 q4 3 8 0" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/><circle cx="7" cy="-110" r="3" fill="#f0cba8"/><path d="M3 -110 q4 3 8 0" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/>'
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})">{over}</g>'


DRAW = {'t': topper, 's': straw, 'n': cap}


def wall(w, h):
    return f'<rect width="{w}" height="{h}" fill="#dfe3cf"/>'+''.join(f'<path d="M{x} 0 V{h}" stroke="#cdd3b8" stroke-width="7"/>' for x in range(20, w, 44))


def packed(x, y, w, h, what, s):
    """An open box with the hats side by side."""
    n = len(what); xs = {0: [], 1: [.5], 2: [.31, .69], 3: [.22, .5, .79]}[n]
    return crate(x, y, w, h, ''.join(DRAW[c](x+w*p, y-h*.3-4-(7 if n == 3 and i == 1 else 0), s) for i, (c, p) in enumerate(zip(what, xs, strict=True))))


# ---- 1: noon in the front door
b = [wall(760, 430), '<rect y="318" width="760" height="112" fill="#a5795a"/><path d="M0 352 H760 M0 390 H760" stroke="#8a6146" stroke-width="1.6"/>']
b += [f'<rect x="372" y="42" width="196" height="290" fill="#cfe3ea" stroke="{INK}" stroke-width="3"/><path d="M374 240 Q430 212 500 232 T566 226 V330 H374 Z" fill="#a9bd86"/><path d="M430 330 Q470 280 452 234 L470 232 Q510 280 520 330 Z" fill="#d9c79c"/>', f'<path d="M568 42 L664 20 V366 L568 332 Z" fill="#2f6b3e" stroke="{INK}" stroke-width="3"/><path d="M584 70 L648 56 V180 L584 184 Z M584 204 L648 202 V330 L584 310 Z" fill="none" stroke="#1f4a2a" stroke-width="3"/><circle cx="580" cy="196" r="6" fill="{GOLD}" stroke="{INK}"/>']
b += [hatmaker(468, 350, 1.22, -1, 14, hats=True), sheet(372, 230, 46, 26, -8, text(23, 19, '(2, 3)', 14))]
b += [person('oliver', 250, 376, 1.14, 1, 4)]
for i, (dx, c) in enumerate(((0, '#c99f66'), (4, '#b9cfd6'), (-3, '#dcb9a4'))): b.append(f'<rect x="{262+dx}" y="{274-i*32}" width="70" height="31" fill="{c}" stroke="{INK}" stroke-width="1.8"/><path d="M{262+dx} {283-i*32} h70" stroke="{INK}" stroke-width="1.2"/>')
b += [person('alice', 160, 384, 1.14, 1, 20), quonna(72, 374, 1.14, 1), cat(656, 404, .95, look=-1)]
save('1-door.svg', 760, 430, b, 'In the open front door stands a hat maker who wears three hats one on top of the other: a top hat, on it a straw hat with a red ribbon, and on that a nightcap with a tassel. The hat maker holds out a ticket with the pair (2, 3). Oliver carries three boxes, and Alice, Quonna and the cat look on')

# ---- 2: nine floors, three rooms on each
b = ['<rect width="760" height="470" fill="#cfe0e6"/><rect y="430" width="760" height="40" fill="#a9bd86"/>', f'<rect x="200" y="50" width="330" height="384" fill="#d8b48c" stroke="{INK}" stroke-width="2.4"/><path d="M184 52 L365 8 L546 52 Z" fill="#8f4a3a" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>']
for f in range(1, 10):
    y = 434-f*42
    b += [text(176, y+27, str(f), 19), f'<path d="M200 {y+40} H530" stroke="#b08a60" stroke-width="2"/>']
    for r in range(1, 4):
        x = 226+(r-1)*100; on = (f, r) in ((2, 3), (3, 2))
        b.append(f'<rect x="{x}" y="{y+3}" width="78" height="34" fill="{"#fbe6a2" if on else "#8fa9b3"}" stroke="{RED if (f, r) == (2, 3) else INK}" stroke-width="{3.4 if on else 1.6}"/>'+('' if on else f'<path d="M{x+39} {y+3} v34" stroke="{INK}" stroke-width="1.2"/>'))
        if (f, r) == (2, 3): b += [topper(x+17, y+33, .62), straw(x+38, y+34, .55), cap(x+60, y+34, .7)]
        if (f, r) == (3, 2): b += [person('oliver', x+39, y+36, .27, 1), f'<path d="M{x+64} {y+12} v6" stroke="{INK}" stroke-width="2.4"/>']
b += [text(265+(r-1)*100, 456, str(r), 19) for r in (1, 2, 3)]
b += [sheet(604, 292, 108, 58, 5, text(54, 39, '(2, 3)', 28)), arrow(600, 330, 516, 366, RED, 3.4, 13), sheet(36, 176, 108, 58, -5, text(54, 39, '(3, 2)', 28)), arrow(148, 222, 322, 316, INK, 3, 13)]
save('2-house.svg', 760, 470, b, 'The front of the house with nine floors and three windows on each. The floors have the numbers 1 to 9 on the left, the rooms the numbers 1 to 3 below. The ticket (2, 3) points to floor 2, room 3, where three hats hang. The ticket (3, 2) points to floor 3, room 2, where Oliver stands in an empty room')

# ---- 3: seven boxes and no hat left
b = [wall(760, 430), '<rect y="246" width="760" height="184" fill="#8d8069"/>', coach(470, 262, 330, 1.12), f'<rect x="560" y="22" width="150" height="56" rx="4" fill="#fffdf7" stroke="{INK}" stroke-width="2"/><path d="M582 22 V4 M688 22 V4" stroke="{INK}" stroke-width="2.4"/>'+line(576, 42, 694, 42, '#8b8476', 4)+line(576, 58, 660, 58, '#8b8476', 4)]
b += [f'<rect x="26" y="34" width="116" height="218" fill="#cfe3ea" stroke="{INK}" stroke-width="3"/><path d="M28 190 Q80 168 140 184 V250 H28 Z" fill="#a9bd86"/>', *(f'<path d="M{x} {y} q20 -10 40 0 t40 0 q12 -6 8 -13 q-7 -6 -11 1" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/>' for x, y in ((44, 84), (38, 118), (44, 150)))]
b += [hatmaker(212, 306, 1.16, -1), person('alice', 306, 306, 1.08, -1), person('oliver', 398, 306, 1.08, 1, -22), quonna(506, 304, 1.06, -1), cat(618, 306, .85, look=-1)]
b += [packed(18+i*104, 404, 98, 56, c, .72 if len(c) == 3 else .86) for i, c in enumerate(('t', 's', 'ts', 'tn', 'sn', 'tsn', 'n'))]
save('3-seven.svg', 760, 430, b, 'Seven open boxes in a row: one with a top hat, one with a straw hat, one with both, then top hat and nightcap, straw hat and nightcap, all three, and the nightcap by itself. Behind them the hat maker stands with a bare head and shut eyes in the wind of the open door, and grey hair stands up in three directions. Only Alice looks at the hat maker. Oliver counts the boxes')

# ---- 4: the cube
b = ['<rect width="760" height="470" fill="#efe8d8"/>']
def C(t, s, n): return 128+t*300+n*180, 402-s*240-n*92
AX = (('#35557a', (1, 0, 0)), ('#c98a1c', (0, 1, 0)), (RED, (0, 0, 1)))
ALL = [(t, s, n) for n in (1, 0) for s in (0, 1) for t in (0, 1)]
for c, d in AX:
    for p in ALL:
        if not p[d.index(1)]:
            q = tuple(i+j for i, j in zip(p, d, strict=True)); (x1, y1), (x2, y2) = C(*p), C(*q); b.append(line(x1, y1-14, x2, y2-14, c, 5))
for p in ALL:
    x, y = C(*p); what = ''.join(k for k, on in zip('tsn', p, strict=True) if on)
    b += [packed(x-46, y, 92, 46, what, .62 if len(what) == 3 else .76), f'<rect x="{x-24}" y="{y+14}" width="48" height="24" rx="4" fill="#fffdf7" stroke="{INK}" stroke-width="1.3"/>', text(x, y+32, ''.join(map(str, p)), 18)]
save('4-cube.svg', 760, 470, b, 'A cube with a box on each of its eight corners. Each box has three digits, for top hat, straw hat and nightcap: 000 is empty, 100 holds the top hat, 010 the straw hat, 110 both, 001 the nightcap, and so on up to 111 with all three. Blue edges change the top hat, golden edges the straw hat, red edges the nightcap')

# ---- the play, standing still
b = ['<rect width="420" height="236" fill="#dfe3cf"/>', topper(96, 62, 1.3), straw(210, 62, 1.3), cap(318, 62, 1.3)]
for y in (146, 218): b.append(f'<rect x="8" y="{y+7}" width="404" height="6" fill="#8a5a33" stroke="{INK}"/>')
for i, c in enumerate(('', 't', 's', 'ts', 'n', 'tn', 'sn', '?')):
    x, y = 14+i % 4*100, 146+i//4*72
    b.append(f'<rect x="{x}" y="{y-46}" width="92" height="52" fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="5 4"/>'+text(x+46, y-10, '?', 30, RED) if c == '?' else packed(x, y, 92, 44, c, .74))
save('play-still.svg', 420, 236, b, 'A top hat, a straw hat and a nightcap above a shelf with eight places. Seven of them hold boxes, one of these is empty, and in the last place there is a question mark')
