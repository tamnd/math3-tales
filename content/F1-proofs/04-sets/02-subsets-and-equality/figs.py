"""The pictures of F1 4.2. The big box, the tin and the lists are the ones of sums.py."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, arrow, cat, line, person, save, text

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


def sheet(x, y, w, h, turn=0, inside=''):
    """A sheet of paper; (x, y) is its left upper corner."""
    return f'<g transform="translate({x} {y}) rotate({turn})"><rect x="3" y="4" width="{w}" height="{h}" fill="{INK}" opacity=".18"/><rect width="{w}" height="{h}" fill="#fffdf7" stroke="{INK}" stroke-width="1.5"/>{inside}</g>'


def clock(x, y, s=1.0, c='#a8742e', hour=9):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-19 20 V-8 Q-19 -26 0 -26 Q19 -26 19 -8 V20 Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/><circle cy="-6" r="13" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/><path d="M0 -6 V-16" stroke="{INK}" stroke-width="2" stroke-linecap="round"/><path d="M0 -6 V-13" transform="rotate({hour*30} 0 -6)" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/><path d="M-8 14 H8" stroke="{GOLD}" stroke-width="3"/></g>'


def tin(x, y, s=1.0, shut=True):
    """The tin with a rose on its lid, seen from the front."""
    g = f'<rect x="-24" y="-8" width="48" height="26" rx="3" fill="#7f97a3" stroke="{INK}" stroke-width="1.6"/><g transform="translate(0 7)"><circle r="7" fill="{RED}" stroke="{INK}" stroke-width="1.2"/><path d="M-3 1 Q0 -5 3 0 Q1 4 -2 2" fill="none" stroke="#fff" stroke-width="1.3"/><path d="M7 3 q7 -1 8 4 q-6 2 -8 -4 M-7 3 q-7 -1 -8 4 q6 2 8 -4" fill="{GREEN}" stroke="{INK}" stroke-width=".8"/></g>'
    if shut: g += f'<rect x="-26" y="-15" width="52" height="8" rx="2.5" fill="#95abb6" stroke="{INK}" stroke-width="1.6"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def thimble(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-11 12 L-8 -8 Q0 -17 8 -8 L11 12 Z" fill="#d9c27a" stroke="{INK}" stroke-width="1.5"/><path d="M-10 6 H10" stroke="{INK}" stroke-width="1.4"/><path d="M-4 -6 v.1 M1 -8 v.1 M5 -4 v.1 M-5 0 v.1 M0 -2 v.1 M5 1 v.1" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/></g>'


def button(x, y, s=1.0, c='#3f6fa8'):
    return f'<g transform="translate({x} {y}) scale({s})"><circle r="11" fill="{c}" stroke="{INK}" stroke-width="1.6"/><circle r="7" fill="none" stroke="{PAPER}" stroke-width="1" opacity=".7"/><path d="M-2.6 -2.6 v.1 M2.6 -2.6 v.1 M-2.6 2.6 v.1 M2.6 2.6 v.1" stroke="{INK}" stroke-width="2.8" stroke-linecap="round"/></g>'


def grey(x, y, s=1.0, turn=0):
    """The empty box, shut or upside down: flat and grey."""
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({s})"><rect x="-38" y="-10" width="76" height="20" fill="#8b939a" stroke="{INK}" stroke-width="1.6"/><path d="M-38 -4 H38" stroke="{INK}" stroke-width="1.2"/><path d="M0 -10 V10" stroke="#c9a86a" stroke-width="2.4"/></g>'


def flute(x, y, s=1.0, turn=0):
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({s})"><rect x="-5" y="-42" width="10" height="84" rx="3" fill="#7d5a3c" stroke="{INK}" stroke-width="1.5"/><path d="M-5 -30 h10 M-5 32 h10" stroke="{GOLD}" stroke-width="3"/>'+''.join(f'<circle cy="{k}" r="2.2" fill="{INK}"/>' for k in (-20, -6, 4, 14, 24))+'</g>'


TIN = {'teaspoon': spoon, 'thimble': thimble, 'button': button}

# ---- 1: the list says no, the box says kling
b = ['<rect width="760" height="410" fill="#5c5044"/><rect y="336" width="760" height="74" fill="#9a7746"/>', f'<circle cx="640" cy="196" r="190" fill="{LIT}" opacity=".13"/>']
b += [f'<path d="M598 336 V92 H734 V336 Z" fill="#26344d" stroke="{INK}" stroke-width="3"/>', *(f'<circle cx="{x}" cy="{y}" r="1.6" fill="#f3ecd9"/>' for x, y in ((620, 116), (656, 134), (710, 110), (722, 170), (612, 190)))]
b += ['<path d="M0 336 V286 H46 V236 H92 V186 H138" fill="none" stroke="#7d5a34" stroke-width="7"/><path d="M0 336 V290 H42 V240 H88 V190 H134 V336 Z" fill="#7a6044"/>']
b += [f'<rect x="268" y="196" width="196" height="150" fill="#c99f66" stroke="{INK}" stroke-width="2.4"/><path d="M268 226 H464" stroke="{INK}" stroke-width="1.6"/><rect x="260" y="184" width="212" height="22" fill="#b98a52" stroke="{INK}" stroke-width="2.4"/>']
b += [f'<g fill="none" stroke="{LIT}" stroke-width="4" stroke-linecap="round"><path d="M322 150 q-8 -16 -2 -32 M366 142 v-34 M410 150 q8 -16 2 -32"/></g>', f'<path d="M352 84 v-24 l16 -5 v24" fill="none" stroke="{LIT}" stroke-width="3.4"/><ellipse cx="347" cy="85" rx="6.5" ry="5" fill="{LIT}"/><ellipse cx="363" cy="80" rx="6.5" ry="5" fill="{LIT}"/>']
b += [loxenn(236, 352, 1.08, 1, 6, skates=True), quonna(526, 352, 1.08, -1, 6), sheet(466, 226, 44, 58, -8, ''.join(line(7, 12+i*8, 37, 12+i*8, '#8b8476', 1.6) for i in range(6)))]
b += [person(('clara', dict(h=128, coat='#7a4f74', hair='#cfc9bd')), 668, 356, 1.02, -1, 20), lamp(620, 240, .8), person('oliver', 66, 236, .92, 1), person('alice', 112, 186, .92, 1, 10), cat(316, 184, .78, look=-1)]
save('1-kling.svg', 760, 410, b, 'Night in the hall. In the open door stands a lady with a lantern. In the middle is a large shut box, and an old man with roller skates round his neck shakes it, so that it rings; on the other side a woman with pencils behind her ears holds a list; two children look down from the stairs, and the cat sits on the box')

# ---- 2: put in, and poured out
b = ['<rect width="760" height="430" fill="#efe8d8"/>', line(380, 20, 380, 410, '#c9bfa8', 2)]
for k in (0, 1):
    x = 24+k*376
    inside = clock(x+50, 268, 1.05, hour=9)+clock(x+92, 268, 1.05, '#7d5a3c', 9)+clock(x+134, 268, 1.05, '#8f6b3c', 9)
    inside += tin(x+184, 266, 1.0) if k == 0 else spoon(x+168, 256, 1.05, 14)+thimble(x+192, 272, .95)+button(x+216, 276, .9)
    b.append(crate(x, 330, 240, 116, inside, lid=44))
    n = 1 if k == 0 else 3
    b.append(sheet(x+254, 224, 80, 24+36*n, 0, ''.join(line(8, 40+i*36, 72, 40+i*36, '#c9bfa8') for i in range(n))+(tin(40, 24, .62) if k == 0 else spoon(40, 18, .5)+thimble(40, 58, .7)+button(40, 94, .75))))
    b.append(text(x+294, 206, f'+ {n}', 28, RED))
b += [tin(208, 70, 1.15), arrow(208, 100, 208, 164, BLUE, 4, 14)]
b += [f'<g transform="translate(566 64) rotate(142)">{tin(0, 0, 1.1, shut=False)}</g>', spoon(566, 118, .8, 30), thimble(600, 122, .75, ), button(586, 156, .75), arrow(548, 124, 548, 172, RED, 4, 14)]
b += [f'<g transform="translate(650 60) rotate(-24)"><rect x="-26" y="-4" width="52" height="8" rx="2.5" fill="#95abb6" stroke="{INK}" stroke-width="1.6"/></g>']
b += [text(208, 388, '1', 30, BLUE), text(566, 388, '2', 30, RED)]
save('2-ways.svg', 760, 430, b, 'Two pictures side by side. On the left a shut tin with a rose is let down into a big box with clocks, and the list gets one line more, the tin. On the right the open tin is turned over above the same box, a teaspoon, a thimble and a button fall out, and the list gets three lines more')

# ---- 3: the empty box, in and out
b = ['<rect width="760" height="380" fill="#e9e2d0"/>']
b.append(crate(26, 326, 330, 124, clock(80, 240, 1.0)+clock(124, 240, 1.0, '#7d5a3c')+clock(168, 240, 1.0, '#8f6b3c')+clock(80, 280, 1.0, '#8f6b3c')+clock(124, 280, 1.0)+clock(168, 280, 1.0, '#7d5a3c')+grey(268, 274, 1.15), lid=46))
b.append(crate(414, 326, 320, 124, ''.join(flute(470+i*34, 252, .9, (i-3)*3) for i in range(7)), lid=46))
for x in (190, 574):
    b += [f'<g transform="translate({x} 62) rotate(180)"><path d="M-46 10 L-38 -14 H38 L46 10 Z" fill="#59616a" stroke="{INK}" stroke-width="1.8"/><rect x="-46" y="8" width="92" height="20" fill="#8b939a" stroke="{INK}" stroke-width="1.8"/></g>', *(line(x+d, 92, x+d, 136, INK, 2, 'stroke-dasharray="2 7"') for d in (-24, 0, 24))]
b += [f'<circle cx="268" cy="274" r="54" fill="none" stroke="{BLUE}" stroke-width="4"/>', f'<circle cx="190" cy="68" r="58" fill="none" stroke="{RED}" stroke-width="4"/><circle cx="574" cy="68" r="58" fill="none" stroke="{RED}" stroke-width="4"/>']
b += [cat(700, 196, .7, look=-1)]
save('3-empty.svg', 760, 380, b, 'Two open boxes. In the left one there are six clocks and the flat grey box, which has a blue ring round it. In the right one there are only flutes. Above each of them somebody holds the grey box upside down in a red ring, and nothing falls out')

# ---- 4: a set and a part of it
b = ['<rect width="640" height="330" fill="#efe8d8"/>', f'<ellipse cx="320" cy="165" rx="292" ry="146" fill="#fffdf7" stroke="{INK}" stroke-width="2.6"/><ellipse cx="216" cy="178" rx="146" ry="92" fill="#f6dcd0" stroke="{RED}" stroke-width="3"/>']
b += [spoon(140, 170, 1.05), thimble(214, 214, 1.1), button(278, 158, 1.2), clock(420, 108, 1.1), clock(500, 160, 1.1, '#7d5a3c'), clock(424, 226, 1.1, '#8f6b3c')]
b += [text(216, 130, 'A', 26, RED, extra='font-style="italic"'), text(568, 172, 'B', 26, INK, extra='font-style="italic"')]
save('4-rings.svg', 640, 330, b, 'A large ring B, and in it a smaller ring A. In the small ring there are a teaspoon, a thimble and a button, and in the large one there are three clocks more')

# ---- the play, standing still
b = ['<rect width="420" height="236" fill="#e9e2d0"/>', crate(18, 196, 230, 120, candle(66, 150, 1.05)+crate(110, 170, 112, 58, spoon(146, 134, .62)+button(186, 144, .72)), lid=38)]
b += [crate(284, 180, 118, 62, spoon(322, 142, .66)+button(362, 152, .78), lid=24), text(265, 160, '?', 34, RED), text(133, 228, 'B', 20), text(343, 212, 'A', 20)]
save('play-still.svg', 420, 236, b, 'On the left a large open box B with a candlestick and a smaller box in it, and in this one lie a spoon and a button. On the right a box A with a spoon and a button. Between them stands a question mark')
