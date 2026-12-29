"""The pictures of F1 4.1. The list with six lines and the box with five things are the ones of sums.py."""
from kit import GOLD, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text

LIT = '#ffd36b'


def vernaxa(x, y, s=1.0, look=1, arm=None):
    """The guard of the train: short, a long green coat, a cap and a whistle."""
    g = person(('officer', dict(h=108, coat='#2f6b3e', hair='#8a4a2b')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M3 -74 Q9 -60 12 -52" fill="none" stroke="{PAPER}" stroke-width="1.4"/><rect x="9" y="-54" width="9" height="6" rx="2" fill="{GOLD}" stroke="{INK}" stroke-width=".7"/></g>'


def spoon(x, y, s=1.0, turn=0, c='#d5dbe0'):
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({s})"><path d="M-2 6 L-3.4 30 Q0 34 3.4 30 L2 6 Z" fill="{c}" stroke="{INK}" stroke-width="1.4"/><ellipse cx="0" cy="-8" rx="9" ry="14" fill="{c}" stroke="{INK}" stroke-width="1.6"/><path d="M-4 -14 Q-6 -8 -3 -2" fill="none" stroke="#fff" stroke-width="2.4"/></g>'


def kettle(x, y, s=1.0, c='#4a6b7c'):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-13 -20 C-14 -40 14 -40 13 -20" fill="none" stroke="{INK}" stroke-width="3.4"/><path d="M15 -6 L30 -20 L33 -15 L18 6 Z" fill="{c}" stroke="{INK}" stroke-width="1.5"/><path d="M-20 14 C-24 -10 -14 -20 0 -20 C14 -20 24 -10 20 14 Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/><path d="M-11 -20 H11" stroke="{INK}" stroke-width="3"/><circle cx="0" cy="-24" r="3" fill="{INK}"/></g>'


def ball(x, y, s=1.0, c='#c9a86a'):
    return f'<g transform="translate({x} {y}) scale({s})"><circle r="15" fill="{c}" stroke="{INK}" stroke-width="1.5"/><path d="M-13 -6 Q0 -16 13 -5 M-15 1 Q0 -8 15 3 M-12 9 Q2 0 13 9 M-4 -14 Q-12 0 -5 14 M4 -14 Q14 0 6 13" fill="none" stroke="#86683a" stroke-width="1.5"/><path d="M12 10 Q24 18 16 22 Q26 24 32 18" fill="none" stroke="{c}" stroke-width="2.4"/></g>'


def duck(x, y, s=1.0, c='#e0b23c', look=1):
    return f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-22 -2 C-24 14 14 18 18 2 C19 -4 12 -6 8 -8 C2 -4 -14 -2 -22 -2 Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/><circle cx="12" cy="-14" r="8.5" fill="{c}" stroke="{INK}" stroke-width="1.6"/><path d="M19 -15 L29 -12 L19 -9 Z" fill="{RED}" stroke="{INK}"/><circle cx="14" cy="-16" r="1.7" fill="{INK}"/><path d="M-12 2 Q-4 9 6 3" fill="none" stroke="{INK}" stroke-width="1.4"/><circle cx="-10" cy="16" r="4" fill="{WOOD}" stroke="{INK}"/><circle cx="9" cy="16" r="4" fill="{WOOD}" stroke="{INK}"/></g>'


def candle(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-14 16 H14 L10 10 H4 V-4 H9 V-9 H-9 V-4 H-4 V10 H-10 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/><rect x="-5" y="-27" width="10" height="18" fill="{PAPER}" stroke="{INK}" stroke-width="1.3"/><path d="M0 -27 v-5" stroke="{INK}" stroke-width="1.6"/></g>'


def crate(x, y, w, h, inside='', c='#c99f66', dark='#8f6b3c', lid=0, sheet=None):
    """An open box that one sees from the front, a little from above; (x, y) is the left lower corner of the front. The front is as low as a tray, so that one sees what is in it."""
    d = 16
    g = f'<path d="M{x} {y} L{x+d} {y-h} H{x+w-d} L{x+w} {y} Z" fill="{dark}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
    if lid: g += f'<path d="M{x+d} {y-h} L{x+d+lid*.25} {y-h-lid} H{x+w-d+lid*.25} L{x+w-d} {y-h} Z" fill="{c}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
    g += inside+f'<rect x="{x}" y="{y-h*.3:.1f}" width="{w}" height="{h*.3+10:.1f}" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'
    return g+(f'<path d="M{x+w*.5:.1f} {y-h*.3+4:.1f} v6" stroke="{INK}"/>' if sheet is None else sheet)


def lamp(x, y, s=1.0):
    """A hand lamp that hangs from the point (x, y)."""
    return f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="26" r="44" fill="{LIT}" opacity=".28"/><path d="M-8 12 C-10 -4 10 -4 8 12" fill="none" stroke="{INK}" stroke-width="2.4"/><path d="M-9 12 H9 L12 38 H-12 Z" fill="{LIT}" stroke="{INK}" stroke-width="1.6"/><rect x="-13" y="37" width="26" height="6" fill="{INK}"/><rect x="-10" y="8" width="20" height="5" fill="{INK}"/></g>'


def coach(x, y, w=190, s=1.0):
    """The last coach of the train; (x, y) is the left end of the rails under it."""
    g = f'<rect x="0" y="-130" width="{w}" height="98" rx="8" fill="#2f6b3e" stroke="{INK}" stroke-width="2"/><path d="M0 -130 Q{w/2} -154 {w} -130 Z" fill="#26402c" stroke="{INK}" stroke-width="2"/><path d="M0 -58 H{w}" stroke="{GOLD}" stroke-width="3"/>'
    n = int(w//62); g += ''.join(f'<rect x="{14+i*(w-14)/n:.1f}" y="-114" width="40" height="42" rx="4" fill="{LIT}" stroke="{INK}"/>' for i in range(n))
    g += f'<rect x="-4" y="-32" width="{w+8}" height="8" fill="{INK}"/>'+''.join(f'<circle cx="{k}" cy="-15" r="15" fill="#59636c" stroke="{INK}" stroke-width="3"/><circle cx="{k}" cy="-15" r="4" fill="{INK}"/>' for k in (34, w-34))
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def key(x, y, s=1.0, turn=0, c=GOLD):
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({s})"><circle cx="-14" cy="0" r="8" fill="none" stroke="{INK}" stroke-width="6.4"/><path d="M-5 0 H20 M12 0 V8 M19 0 V9" fill="none" stroke="{INK}" stroke-width="6.4"/><circle cx="-14" cy="0" r="8" fill="none" stroke="{c}" stroke-width="3.6"/><path d="M-5 0 H20 M12 0 V8 M19 0 V9" fill="none" stroke="{c}" stroke-width="3.6"/></g>'


def sheet(x, y, w, h, turn=0, inside=''):
    """A sheet of paper; (x, y) is its left upper corner."""
    return f'<g transform="translate({x} {y}) rotate({turn})"><rect x="3" y="4" width="{w}" height="{h}" fill="{INK}" opacity=".18"/><rect width="{w}" height="{h}" fill="#fffdf7" stroke="{INK}" stroke-width="1.5"/>{inside}</g>'


THINGS = {'kettle': kettle, 'silver spoon': spoon, 'ball of string': ball, 'wooden duck': duck, 'candlestick': candle}
LINES = ['kettle', 'silver spoon', 'ball of string', 'wooden duck', 'silver spoon', 'candlestick']

# ---- 1: Sunday evening, the house from the side
b = ['<rect width="760" height="430" fill="#31405c"/>', *(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f3ecd9"/>' for x, y, r in ((40, 40, 1.6), (110, 90, 1.2), (70, 160, 1), (700, 50, 1.8), (738, 120, 1.2), (668, 150, 1.2), (150, 34, 1), (720, 210, 1)))]
b += ['<path d="M0 392 H760 V430 H0 Z" fill="#4a4638"/>', f'<path d="M196 60 L380 8 L600 60 Z" fill="#6b3f33" stroke="{INK}" stroke-width="2"/><rect x="210" y="60" width="376" height="332" fill="#e9dcc0" stroke="{INK}" stroke-width="2.4"/>']
for i in range(8):
    y = 60+i*24; b.append(line(210, y+24, 586, y+24, WOOD, 3)); b.append(text(228, y+18, str(9-i), 14))
    for j in range(17):   # things on every floor: no piece of the floor can be seen
        k = (i*5+j*7) % 6; x = 250+j*20; h = 8+(i*3+j*5) % 11
        b.append(f'<rect x="{x-9}" y="{y+22.5-h}" width="18" height="{h}" fill="{["#a8742e", "#7d5a3c", "#8f2f3f", "#35557a", "#4d7c5a", "#b98a52"][k]}" stroke="{INK}" stroke-width=".8"/>' if k % 2 else f'<circle cx="{x}" cy="{y+22.5-h/2:.1f}" r="{h/2:.1f}" fill="{["#c9a86a", "", "#5b6f8a", "", "#9a6a86", ""][k]}" stroke="{INK}" stroke-width=".8"/>')
b += [text(228, 276, '1', 14), '<path d="M0 389 H760" stroke="#aeb4b8" stroke-width="5"/>', *(line(x, 392, x-4, 402, '#7d5a34', 6) for x in range(14, 760, 30))]
b += [f'<rect x="202" y="262" width="12" height="126" fill="#31405c"/><path d="M210 262 H586" stroke="{WOOD}" stroke-width="4"/>', coach(248, 388, 190, .82)]
heap = [(430, 388, 54, 40, '#7d5a3c'), (478, 388, 60, 34, '#8f2f3f'), (532, 388, 42, 48, '#35557a'), (446, 350, 44, 30, '#4d7c5a'), (488, 354, 50, 34, '#b98a52'), (536, 340, 36, 34, '#a8742e'), (470, 320, 40, 26, '#5b6f8a'), (510, 320, 48, 28, '#9a6a86'), (528, 292, 44, 26, '#c9a86a'), (494, 292, 32, 18, '#7d5a3c')]
b += [f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" rx="3" fill="{c}" stroke="{INK}" stroke-width="1.4"/>' for x, y, w, h, c in heap]
b += [f'<path d="M448 320 v-18 h16 v18 M448 311 h16" fill="none" stroke="{INK}" stroke-width="3"/><path d="M500 274 q12 -14 24 0" fill="none" stroke="{INK}" stroke-width="3"/><ellipse cx="458" cy="350" rx="14" ry="5" fill="#c9cdd2" stroke="{INK}"/>']
b += [f'<rect x="576" y="264" width="16" height="125" fill="#5f4526" stroke="{INK}" stroke-width="2"/><circle cx="572" cy="330" r="4" fill="{GOLD}" stroke="{INK}"/><path d="M566 268 A 118 118 0 0 0 470 300" fill="none" stroke="{PAPER}" stroke-width="2.6" stroke-dasharray="6 5"/>', arrow(484, 291, 470, 300, PAPER, 2.6, 11)]
b += [person('oliver', 60, 406, .92, 1, 20), person('alice', 112, 408, .92, 1, 34), vernaxa(166, 408, .96, -1, 20), person('abel', 636, 408, .8, -1, -30), cat(24, 408, .62, look=1)]
save('1-house.svg', 760, 430, b, 'A tall house at night, cut open from the side; the floors 9 to 2 are full of things from wall to wall; the rails go in on the left, in the hall stands a green coach, and behind it a heap of furniture lies against the shut door on the right; an arrow shows that the door would swing inwards; outside on the left stand the children, the guard and the cat')

# ---- 2: six lines, five things
b = ['<rect width="720" height="396" fill="#efe8d8"/>', sheet(34, 22, 196, 352, 0, ''.join(line(14, 54+i*52, 182, 54+i*52, '#c9bfa8', 1.2)+text(26, 40+i*52, str(i+1), 18, '#8b8476') for i in range(6)))]
spots = {'kettle': (430, 254), 'silver spoon': (486, 250), 'ball of string': (540, 262), 'wooden duck': (596, 262), 'candlestick': (650, 256)}
inside = ''.join(THINGS[t](x, y, 1.12) for t, (x, y) in spots.items())
b.append(crate(384, 306, 316, 124, inside, lid=54))
for i, t in enumerate(LINES):
    y = 50+i*52; b.append(THINGS[t](126, y+(2 if t != 'silver spoon' else -5), .82 if t != 'silver spoon' else .8)); x2, y2 = spots[t]
    red = t == 'silver spoon'; dy = {'kettle': -44, 'silver spoon': -30, 'ball of string': -22, 'wooden duck': -30, 'candlestick': -40}[t]
    if i == 0: b.append(f'<path d="M190 {y} C300 {y-24} 420 {y+30} {x2} {y2+dy}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-dasharray="2 5"/>')
    elif red and i == 1: b.append(f'<path d="M190 {y} C320 {y-10} 470 {y+20} {x2-2} {y2+dy}" fill="none" stroke="{RED}" stroke-width="3.4"/>')
    elif red: b.append(f'<path d="M190 {y} C270 {y+8} 330 {y+66} 372 326 C400 350 470 356 {x2} 312" fill="none" stroke="{RED}" stroke-width="3.4"/>')
b += [text(542, 352, '5', 34, INK), f'<circle cx="542" cy="341" r="24" fill="none" stroke="{INK}" stroke-width="2.6"/>', text(272, 362, '6', 34, INK), f'<circle cx="272" cy="351" r="24" fill="none" stroke="{INK}" stroke-width="2.6"/>', line(255, 368, 289, 334, RED, 4)]
save('2-spoon.svg', 720, 396, b, 'On the left a list with six lines: kettle, spoon, ball of string, duck, spoon, candlestick, and the number 6 is struck out; on the right an open box with five things and the number 5; from the second line and from the fifth line a red line runs to the same spoon')

# ---- 3: three lists, one box
b = ['<rect width="720" height="330" fill="#efe8d8"/>']
for x, turn, ts in ((40, -3, 'duck key duck'), (194, 2, 'key duck'), (330, -2, 'key key key duck')):
    ts = ts.split(); b.append(sheet(x, 30, 104, 52*len(ts)+16, turn, ''.join((duck(50, 38+i*52, .95) if t == 'duck' else key(48, 34+i*52, 1.05))+line(12, 60+i*52, 92, 60+i*52, '#c9bfa8') for i, t in enumerate(ts))))
b += [crate(482, 262, 208, 120, duck(546, 216, 1.5, look=-1)+key(630, 214, 1.5, 24), lid=50)]
b += [f'<path d="M96 206 C110 330 380 330 474 268" fill="none" stroke="{INK}" stroke-width="2"/>', f'<path d="M246 154 C262 300 380 306 474 258" fill="none" stroke="{INK}" stroke-width="2"/>', arrow(440, 226, 476, 244, INK, 2, 10), arrow(466, 272, 476, 266, INK, 2, 10)]
save('3-lists.svg', 720, 330, b, 'Three lists; the first has the lines duck, key, duck, the second key, duck, the third key, key, key, duck; three lines run from them to one and the same box with a duck and a key in it')

# ---- 4: the empty box
b = ['<rect width="720" height="330" fill="#6b5b48"/>', f'<rect y="276" width="720" height="54" fill="{WOOD}"/>', f'<circle cx="640" cy="60" r="150" fill="{LIT}" opacity=".16"/>', lamp(640, 34, 1.2)]
b += ['<g transform="translate(0 6)">', f'<path d="M210 262 L232 176 H470 L492 262 Z" fill="#59616a" stroke="{INK}" stroke-width="2"/><path d="M232 176 L246 62 H484 L470 176 Z" fill="#aab1b7" stroke="{INK}" stroke-width="2"/>']
b += ['<g transform="translate(355 126) rotate(-4)">'+text(0, 0, 'p · p = 2 · m', 30, '#fffdf7', 'middle', 'font-style="italic" opacity=".95"')+'</g>']
b += [f'<rect x="204" y="236" width="294" height="38" fill="#8b939a" stroke="{INK}" stroke-width="2"/>', '</g>']
b += ['<path d="M498 250 q30 -4 44 16" fill="none" stroke="#c9a86a" stroke-width="3"/>', sheet(538, 214, 78, 96, 9)]
b += ['<path d="M204 262 q-30 14 -44 0 q-12 -14 -30 6 q20 20 44 14" fill="none" stroke="#c9a86a" stroke-width="3"/>', cat(94, 300, 1.05, look=1)]
save('4-empty.svg', 720, 330, b, 'A flat grey box stands open on a shelf, and there is nothing in it; in its lid is one line in small slanting chalk writing; on a string hangs a sheet of paper, and it is blank; a cat looks into the box')

# ---- the play, standing still
b = ['<rect width="420" height="236" fill="#e9e2d0"/>', sheet(18, 14, 112, 208, 0, ''.join(line(10, 40+i*40, 102, 40+i*40, '#c9bfa8') for i in range(5)))]
b += [duck(72, 34, .8), key(74, 74, .82), duck(72, 114, .8), candle(74, 160, .72), arrow(142, 118, 184, 118, INK, 3, 12)]
b += [crate(200, 176, 204, 116, duck(256, 134, 1.2)+key(312, 134, 1.2, 20)+candle(362, 140, 1.1), lid=36), text(74, 212, '4', 20, '#8b8476'), text(302, 214, '3', 26)]
save('play-still.svg', 420, 236, b, 'On the left a list with four lines: duck, key, duck, candlestick; on the right a box with three things: duck, key, candlestick')
