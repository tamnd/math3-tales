"""The pictures of F1 1.2: tea with cake, the bell in four states, the two garden paths and the board in the middle."""
from math import cos, pi, sin

from kit import BLUE, GREEN, INK, PAPER, RED, SKIN, SOFT, cat, line, person, save, text

OAK, DARK, BRASS, WALL = '#6b4a32', '#4a3323', '#c9a13b', '#efe6d2'
VERNAXA, EDMUND = ('officer', dict(h=112, coat='#3c7048', hair='#9a5a2e')), ('edmund', dict(coat='#a4552f', hair='#3d3128'))


def dovenn(x, y, s=1.0, look=1, arm=-62):
    """The toll keeper: tall and thin, a long grey coat, ink on the cuffs."""
    a = arm*pi/180; ax, ay = 6+44*cos(a), -114-44*sin(a); cx, cy = 6+34*cos(a), -114-34*sin(a)
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})">'+''.join(f'<path d="M{d} -22 V-3 H{d+11}" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>' for d in (-6, 5))
    g += '<path d="M-8 -118 L8 -118 L12 -20 L-13 -20 Z" fill="#85868d" stroke="#85868d" stroke-width="6" stroke-linejoin="round"/><path d="M3 -118 L4 -20" stroke="#5f6068" stroke-width="1.5"/>'
    g += ''.join(f'<circle cx="8" cy="{y0}" r="1.8" fill="{INK}"/>' for y0 in (-100, -84, -68))
    g += f'<path d="M6 -114 L{ax:.1f} {ay:.1f}" stroke="{PAPER}" stroke-width="11" stroke-linecap="round"/><path d="M6 -114 L{cx:.1f} {cy:.1f}" stroke="#74757d" stroke-width="8" stroke-linecap="round"/><path d="M{cx:.1f} {cy:.1f} L{ax:.1f} {ay:.1f}" stroke="#2b3a67" stroke-width="8"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="4.6" fill="{SKIN}"/>'
    g += f'<ellipse cx="1" cy="-139" rx="13" ry="17" fill="{SKIN}"/><path d="M12 -141 L20 -134 L12 -132 Z" fill="{SKIN}"/><path d="M-13 -136 C-18 -156 0 -162 13 -152 C4 -152 -6 -150 -8 -138 Z" fill="#4d4540"/>'
    return g+f'<circle cx="5" cy="-142" r="1.7" fill="{INK}"/><circle cx="11" cy="-142" r="1.7" fill="{INK}"/><path d="M5 -128 h8" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/></g>'


def scribble(x, y, w, c=INK, k=1.6):
    """A line of writing that cannot be read."""
    n = max(2, int(w/7)); return f'<path d="M{x:.1f} {y:.1f} '+' '.join(f'q{w/n/2:.1f} {-5 if i % 3 else -8} {w/n:.1f} 0' for i in range(n))+f'" fill="none" stroke="{c}" stroke-width="{k}" stroke-linecap="round"/>'


def paper(x, y, s='', turn=0, w=62, h=34, c=PAPER):
    inner = text(0, 6, s, 17) if s else scribble(-w/2+8, -3, w-16)+scribble(-w/2+8, 9, w-24)
    return f'<g transform="translate({x} {y}) rotate({turn})"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="1.2"/>{inner}</g>'


def fog(*bands): return ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#f6f6f2" opacity="{o}"/>' for x, y, rx, ry, o in bands)


def bulb(x, y, on, r=15, no=False):
    """A lamp on the board, with a small NOT in front of it or without."""
    b = f'<circle cx="{x}" cy="{y}" r="{r*2.1}" fill="#ffd95e" opacity=".35"/>' if on else ''
    b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{"#ffe27a" if on else "#8c8f93"}" stroke="{INK}" stroke-width="1.8"/><rect x="{x-r*.45}" y="{y+r*.85}" width="{r*.9}" height="{r*.55}" fill="{BRASS}" stroke="{INK}" stroke-width="1.2"/>'
    return b+(f'<path d="M{x-r*1.3} {y-r*.35} H{x+r*1.3} V{y+r*.35}" fill="none" stroke="{RED}" stroke-width="5"/>' if no else '')


def bell(x, y, s=1.0, ring=False):
    b = f'<g transform="translate({x} {y}) scale({s})"><path d="M-20 10 C-14 4 -15 -20 0 -22 C15 -20 14 4 20 10 Z" fill="{BRASS}" stroke="{INK}" stroke-width="1.8"/><circle cx="0" cy="14" r="5" fill="{DARK}"/><circle cx="0" cy="-24" r="3.5" fill="{BRASS}" stroke="{INK}"/>'
    if ring: b += f'<g fill="none" stroke="{RED}" stroke-width="3" stroke-linecap="round"><path d="M-27 -20 Q-36 -6 -29 8 M-37 -26 Q-50 -6 -39 14 M27 -20 Q36 -6 29 8 M37 -26 Q50 -6 39 14"/></g>'
    return b+'</g>'


def cup(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="2" rx="19" ry="4" fill="#fff" stroke="{INK}" stroke-width="1.2"/><path d="M-12 -14 H12 Q11 0 5 1 H-5 Q-11 0 -12 -14 Z" fill="#fff" stroke="{INK}" stroke-width="1.4"/><path d="M12 -11 q8 0 5 6 q-2 3 -7 3" fill="none" stroke="{INK}" stroke-width="1.4"/><ellipse cx="0" cy="-14" rx="12" ry="2.6" fill="#a5642d"/></g>'


def slice_(x, y, s=1.0):
    g = f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="3" rx="27" ry="5" fill="#fff" stroke="{INK}" stroke-width="1.2"/><path d="M-20 0 V-17 L18 -21 V0 Z" fill="#c98a4b" stroke="{INK}" stroke-width="1.4"/><path d="M-20 -17 L18 -21 V-26 L-20 -22 Z" fill="#fffdf7" stroke="{INK}" stroke-width="1.2"/>'
    return g+''.join(f'<circle cx="{a}" cy="{b}" r="2.6" fill="#5b2d4a"/>' for a, b in ((-13, -7), (-3, -12), (4, -5), (12, -13)))+'</g>'


# ---- 1: four o'clock
b = [f'<rect width="760" height="400" fill="{WALL}"/><rect y="340" width="760" height="60" fill="#b99b72"/>', *(line(x, 340, x-30, 400, '#a3855e', 1.6) for x in range(40, 800, 80)), line(0, 340, 760, 340, '#8f7450', 3)]
b += [f'<rect x="60" y="50" width="120" height="120" fill="#dfe2de" stroke="{OAK}" stroke-width="8"/>', line(120, 50, 120, 170, OAK, 5), line(60, 110, 180, 110, OAK, 5), cat(148, 172, .9)]
b += [f'<rect x="300" y="42" width="190" height="66" rx="4" fill="#23211f" stroke="{OAK}" stroke-width="6"/>', text(326, 85, '4', 30, '#f3efe4'), scribble(350, 68, 118, '#f3efe4', 2.6), scribble(350, 92, 94, '#f3efe4', 2.6)]
b += ['<path d="M20 362 V214 Q20 196 40 196 H104 Q124 196 124 214 V362 Z" fill="#8a4b52" stroke="#5f3138" stroke-width="2"/>', f'<g transform="rotate(-9 74 360)">{person("abel", 72, 372, 1.0, 1, -75)}</g>', '<path d="M12 300 H52 V366 H12 Z M100 300 H138 V366 H100 Z" fill="#9c5860" stroke="#5f3138" stroke-width="2"/><path d="M36 318 h78 v26 h-78 Z" fill="#9c5860" stroke="#5f3138" stroke-width="2"/>']
b += [person('alice', 262, 358, 1.35, 1, -30), person('oliver', 424, 360, 1.3, 1, 8)]
b += [f'<path d="M190 268 H540 L560 290 H172 Z" fill="#a9794c" stroke="{INK}" stroke-width="1.8"/><rect x="172" y="290" width="388" height="12" fill="#8a6242" stroke="{INK}" stroke-width="1.6"/>', *(f'<rect x="{x}" y="302" width="14" height="82" fill="#8a6242" stroke="{INK}" stroke-width="1.4"/>' for x in (190, 528))]
b += [cup(312, 280, 1.15), cup(414, 280, 1.15), slice_(468, 281, 1.1)]
b += [f'<g transform="translate(504 272) rotate(3)"><path d="M0 0 H34 L42 24 V112 q-8 7 -18 0 t-18 0 V24 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.3"/>'+''.join(scribble(11, y, 24, '#5a5148', 1.5) for y in range(34, 104, 13))+'</g>']
b += [person(VERNAXA, 664, 384, 1.6, -1, 0), f'<path d="M548 254 H646 L640 262 H554 Z" fill="#9aa1a6" stroke="{INK}" stroke-width="1.5"/>']
b += [f'<ellipse cx="592" cy="252" rx="34" ry="6" fill="#fff" stroke="{INK}" stroke-width="1.2"/><path d="M566 250 V226 A26 7 0 0 1 618 226 V250 A26 6 0 0 1 566 250 Z" fill="#c98a4b" stroke="{INK}" stroke-width="1.4"/><ellipse cx="592" cy="226" rx="26" ry="7" fill="#fffdf7" stroke="{INK}" stroke-width="1.2"/>', *(f'<circle cx="{x}" cy="{y}" r="2.8" fill="#5b2d4a"/>' for x, y in ((574, 242), (586, 248), (598, 240), (609, 246)))]
save('1-tray.svg', 760, 400, b, 'Tea in the toll house. Alice sits behind a cup, Oliver behind a cup and a slice of plum cake, and beside his plate a long bill hangs over the edge of the table. The guard holds a tray with the cake, the professor sleeps in his chair, and the cat sits at the window')

# ---- 2: the bell in all four states
b = [f'<rect width="760" height="320" fill="{WALL}"/><rect y="270" width="760" height="50" fill="#cbb48c"/>', line(0, 270, 760, 270, '#a08a62', 2)]
for i, (l, r) in enumerate(((0, 0), (1, 0), (0, 1), (1, 1))):
    x = 148+i*134
    b += [f'<rect x="{x-56}" y="118" width="112" height="140" rx="8" fill="{OAK}" stroke="{INK}" stroke-width="2"/><rect x="{x-47}" y="127" width="94" height="122" rx="4" fill="#8a6242"/>', bulb(x-25, 164, l), bulb(x+25, 164, r)]
    b += [f'<rect x="{x-24}" y="203" width="48" height="26" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>', scribble(x-17, 219, 34), line(x, 194, x, 203, INK, 2), line(x, 118, x, 104, INK, 3), bell(x, 86, 1.0, i in (1, 2))]
    if i == 3: b += [text(x, 46, '?', 34, RED)]
b += [dovenn(40, 304, 1.28, 1, -50), person(EDMUND, 706, 304, 1.22, -1, 46)]
save('2-four.svg', 760, 320, b, 'Four boards in a row, each with two lamps and a bell. With both lamps out the bell is silent. With only the left lamp and with only the right lamp it rings. On the last board both lamps burn, and there is a question mark over the bell')


# ---- 3: the garden paths behind the board
def gate(x, y, wide=False):
    """A garden gate across a path that runs from left to right. wide means that it stands open."""
    b = ''.join(f'<rect x="{x-5}" y="{y+d-10}" width="10" height="18" fill="#fffdf7" stroke="{INK}" stroke-width="1.4"/>' for d in (-24, 28))
    if wide: return b+f'<path d="M{x} {y+20} L{x+36} {y+30} M{x+4} {y+13} L{x+38} {y+23} M{x+12} {y+10} V{y+28} M{x+24} {y+14} V{y+31}" stroke="#fffdf7" stroke-width="4"/><path d="M{x} {y+24} L{x+38} {y+34}" stroke="{INK}" stroke-width="1"/>'
    return b+f'<path d="M{x-4} {y-18} V{y+20} M{x+5} {y-18} V{y+20}" stroke="{INK}" stroke-width="6"/><path d="M{x-4} {y-18} V{y+20} M{x+5} {y-18} V{y+20} M{x-8} {y-10} H{x+9} M{x-8} {y+2} H{x+9} M{x-8} {y+13} H{x+9}" stroke="#fffdf7" stroke-width="3.6"/>'


def bush(x, y, r=16): return ''.join(f'<circle cx="{x+dx*r}" cy="{y+dy*r}" r="{r*k}" fill="{c}"/>' for dx, dy, k, c in ((-.8, .2, .8, '#6d9a62'), (.8, .2, .8, '#6d9a62'), (0, -.3, 1, '#7faa72')))


PATH = 'fill="none" stroke="#e6d3a5" stroke-width="30" stroke-linejoin="round" stroke-linecap="round"'
b = [f'<rect width="760" height="440" fill="{DARK}"/><rect x="14" y="14" width="732" height="186" rx="6" fill="#a9c79c"/><rect x="14" y="214" width="732" height="212" rx="6" fill="#a9c79c"/>']
b += [bush(x, y, r) for x, y, r in ((60, 50, 17), (180, 44, 14), (330, 48, 18), (560, 46, 15), (640, 168, 14), (250, 176, 15), (430, 172, 17), (60, 250, 15), (668, 250, 17), (356, 322, 20), (420, 326, 14), (60, 398, 16), (590, 406, 14))]
b += [f'<path d="M100 112 H650" {PATH}/>', gate(270, 112, True), gate(470, 112), bell(690, 110, 1.3), person('oliver', 104, 124, .62, 1, 10)]
b += [f'<path d="M100 320 H180 L240 262 H500 L560 320 H650 M180 320 L240 382 H500 L560 320" {PATH}/>', gate(370, 262), gate(370, 382, True), bell(690, 318, 1.3, True), person('oliver', 104, 332, .62, 1, 10), cat(500, 392, .55)]
b += [f'<path d="M300 118 H452" fill="none" stroke="{BLUE}" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round"/><path d="M126 118 H262" fill="none" stroke="{BLUE}" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round"/>', f'<path d="M126 326 H182 L240 388 H500 L562 326 H650" fill="none" stroke="{BLUE}" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round"/>']
save('3-paths.svg', 760, 440, b, 'Two gardens. In the upper one a single path leads through two gates to a bell. The first gate is open and the second one is shut, so the footprints end there. In the lower one the path divides, with one gate in each half. The upper gate is shut, the lower one is open, and the footprints reach the bell, which rings')

# ---- 4: the board in the middle
b = ['<defs><radialGradient id="l"><stop offset="0" stop-color="#ffd97a" stop-opacity=".62"/><stop offset="1" stop-color="#ffd97a" stop-opacity="0"/></radialGradient></defs>', '<rect width="760" height="420" fill="#2a3450"/>']
b += [f'<circle cx="{x}" cy="{y}" r="1.5" fill="#fff" opacity=".85"/>' for x, y in ((90, 50), (612, 40), (700, 96))]
b += ['<path d="M0 250 C110 190 210 224 300 196 C400 160 480 210 560 190 C640 170 700 190 760 180 V420 H0 Z" fill="#3b4763"/><path d="M0 330 C180 300 300 316 400 308 C540 298 660 314 760 304 V420 H0 Z" fill="#4b5a63"/>', '<path d="M250 420 C300 350 350 330 372 300 H400 C420 330 470 350 520 420 Z" fill="#b7ab8f"/>']
b += [''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#f6f6f2" opacity="{o}"/>' for x, y, rx, ry, o in ((90, 300, 170, 20, .16), (650, 290, 190, 24, .16), (380, 280, 160, 14, .12)))]
b += ['<circle cx="258" cy="212" r="190" fill="url(#l)"/>']
b += [f'<rect x="{x}" y="70" width="14" height="300" fill="#8a6242" stroke="{INK}" stroke-width="1.5"/>' for x in (276, 494)]
b += [f'<rect x="250" y="78" width="284" height="116" rx="4" fill="#e8dcc0" stroke="{INK}" stroke-width="2.4"/>', scribble(270, 112, 110, '#5a4632', 2.8), scribble(394, 112, 74, '#5a4632', 2.8), text(500, 122, '2', 36, '#5a4632'), scribble(270, 146, 50, '#a03a2a', 3), scribble(334, 146, 90, '#5a4632', 2.8), scribble(270, 174, 116, '#5a4632', 2.8)]
b += [f'<rect x="636" y="110" width="12" height="260" fill="#8a6242" stroke="{INK}" stroke-width="1.5"/>']
for y, turn, side, wide in ((140, -12, 1, 74), (176, 14, -1, 66), (214, 9, 1, 66)):
    b += [f'<g transform="translate(642 {y}) rotate({turn}) scale({side} 1)"><path d="M-12 -11 H{wide} L{wide+16} 0 L{wide} 11 H-12 Z" fill="#dccba6" stroke="{INK}" stroke-width="1.5"/>{scribble(6, 3, wide-14, "#5a4632", 1.8)}<path d="M{wide+24} 9 q3 -9 0 -18 M{wide+33} 6 q2 -6 0 -12" fill="none" stroke="#dfe6f5" stroke-width="2.4" stroke-linecap="round" opacity=".8"/></g>']
b += [person('oliver', 214, 398, 1.35, 1, 48), person('alice', 330, 404, 1.3, 1, -18), f'<path d="M370 316 l28 -7 v20 l-28 7 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>', person('abel', 446, 400, 1.12, -1, -40), person(VERNAXA, 548, 402, 1.32, -1, -60), cat(110, 404, .95)]
b += [f'<g transform="translate(255 262)"><path d="M-9 0 C-9 -18 9 -18 9 0" fill="none" stroke="{BRASS}" stroke-width="2.4"/><rect x="-11" y="0" width="22" height="28" rx="3" fill="#ffe08a" stroke="{BRASS}" stroke-width="3"/><path d="M0 22 q-5 -7 0 -15 q5 8 0 15" fill="#e58a2b"/></g>']
save('4-middle.svg', 760, 420, b, 'Night at the crossroads. Oliver holds a lantern up to a large board on two posts, and in the writing on it one can see a 2. Alice writes in her notebook, the professor and the guard look up. On a post beside them the wind turns three smaller signs')

# ---- the still of the play
b = [f'<rect width="620" height="330" fill="{WALL}"/><rect y="292" width="620" height="38" fill="#cbb48c"/>', f'<rect x="150" y="84" width="320" height="140" rx="10" fill="{OAK}" stroke="{INK}" stroke-width="2"/><rect x="162" y="96" width="296" height="116" rx="5" fill="#8a6242"/>']
b += [bulb(216, 146, True, 24), bulb(404, 146, False, 24, True), f'<rect x="268" y="130" width="84" height="44" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>', text(310, 163, '?', 30, RED), line(310, 96, 310, 130, INK, 2.4), line(310, 84, 310, 66, INK, 4), bell(310, 44, 1.25, True)]
for i, (l, r) in enumerate(((0, 0), (1, 0), (0, 1), (1, 1))):
    x = 190+i*80; b += [f'<rect x="{x-32}" y="240" width="64" height="42" rx="5" fill="{SOFT}" stroke="{INK}" stroke-width="1.3"/>', bulb(x-15, 254, l, 7), bulb(x+15, 254, r, 7), f'<circle cx="{x}" cy="274" r="4.5" fill="{GREEN if i in (1, 2) else "#fff"}" stroke="{INK}"/>']
b += [person(EDMUND, 66, 318, 1.2, 1, 24), dovenn(556, 320, 1.2, -1, -40)]
save('play-still.svg', 620, 330, b, 'The board with two lamps, a card with a question mark between them and a bell on top. Under it the four states of the lamps. Edmund stands on the left, the toll keeper on the right')
