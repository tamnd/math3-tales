"""The pictures of F1 1.4: two rooms with paint, the lamp at noon, the sawn board and the evening with the fog."""
from math import cos, pi, sin

from kit import BLUE, GREEN, INK, PAPER, RED, SKIN, SOFT, arrow, cat, line, person, save

OAK, BRASS, WALL, BOARD, IRON = '#6b4a32', '#c9a13b', '#efe6d2', '#e8dcc0', '#4b5058'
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


def no(x, y, s=1.0):
    """The sign for "not"."""
    return f'<path d="M{x-11*s} {y-5*s} H{x+11*s} V{y+7*s}" fill="none" stroke="{RED}" stroke-width="{5*s}"/>'


def lamp(x, y, s=1.0, on=True):
    """The red lamp as a small picture."""
    g = f'<g transform="translate({x} {y}) scale({s})">'+('<circle r="25" fill="#e2572f" opacity=".25"/>' if on else '')
    return g+f'<path d="M-11 13 H11 L9 19 H-9 Z M-8 -13 Q0 -24 8 -13 Z" fill="{IRON}"/><rect x="-12" y="-13" width="24" height="26" rx="4" fill="{"#d9402a" if on else "#8e6d67"}" stroke="{INK}" stroke-width="2"/>'+('<circle r="6" fill="#ffe9a8"/>' if on else '')+'</g>'


def points(x, y, s=1.0):
    """Rails that divide, with a stone between them: stuck points."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-24 -4 H24 M-24 8 H24 M-10 -4 C4 -5 12 -12 22 -20" fill="none" stroke="{IRON}" stroke-width="3.4" stroke-linecap="round"/><path d="M-2 -8 l6 -10 l10 3 l3 8 l-9 4 Z" fill="#a9743f" stroke="{INK}" stroke-width="1.6"/></g>'


def dots(x, y): return ''.join(f'<circle cx="{x+d}" cy="{y}" r="2.6" fill="{INK}"/>' for d in (-8, 0, 8))


def board(x, y, w, h, *inner, c=BOARD): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{c}" stroke="{INK}" stroke-width="2.2"/>'+''.join(inner)


# ---- 1: two rooms and one door
b = ['<rect width="760" height="400" fill="#b98f63"/>', *(line(x, 0, x, 340, '#a37b51', 2) for x in range(24, 380, 38)), f'<rect x="384" width="376" height="400" fill="{WALL}"/><rect y="340" width="384" height="60" fill="#8f6f4c"/><rect x="384" y="340" width="376" height="60" fill="#cbb48c"/>']
for r, y in enumerate((324, 296, 268)):
    b += [f'<circle cx="{x}" cy="{y}" r="15" fill="#d8b98a" stroke="{OAK}" stroke-width="3"/><circle cx="{x}" cy="{y}" r="7" fill="none" stroke="#b18c5c" stroke-width="1.6"/>' for x in range(24+15*(r % 2), 128-14*r, 30)]
b += [f'<path d="M196 330 L214 268 M330 330 L312 268" stroke="{OAK}" stroke-width="8" stroke-linecap="round"/>', board(180, 206, 166, 62, lamp(222, 236, .95), arrow(250, 238, 280, 238, INK, 3.6, 13), points(312, 242, .82))]
b += [person('oliver', 150, 384, 1.42, 1, 12), f'<path d="M206 316 l22 -12" stroke="{OAK}" stroke-width="4"/>', dovenn(390, 392, 1.42, -1, -58)]
b += [f'<rect x="440" y="184" width="86" height="164" rx="8" fill="#5b6066" stroke="{INK}" stroke-width="2"/><rect x="458" y="248" width="50" height="40" rx="4" fill="#ffb347" stroke="{INK}" stroke-width="2"/><path d="M466 286 q8 -24 15 -8 q8 -22 18 8 Z" fill="#e2572f"/><path d="M470 184 V0 M496 184 V0" stroke="#5b6066" stroke-width="3"/><rect x="471" width="24" height="186" fill="#6b7076"/>']
b += [board(538, 150, 196, 62, no(556, 182), points(592, 186, .8), arrow(620, 182, 646, 182, INK, 3.6, 13), no(664, 182), lamp(698, 180, .95, True)), f'<path d="M548 340 L566 212 M724 340 L706 212" stroke="{OAK}" stroke-width="8" stroke-linecap="round"/>']
b += [person('alice', 632, 392, 1.42, 1, 38), cat(560, 388, .95), f'<rect x="378" width="12" height="142" fill="{OAK}"/>']
save('1-paint.svg', 760, 400, b, 'Two rooms side by side. On the left, in a woodshed, Oliver paints a board on which a red lamp points to blocked rails. On the right, behind a stove, Alice paints a board with the same two pictures in the other order, and each has a sign for not in front. The toll keeper stands between them')

# ---- 2: Thursday at noon
b = ['<rect width="760" height="420" fill="#cdd6d8"/><path d="M0 214 C140 172 260 200 400 176 C540 154 660 190 760 170 V420 H0 Z" fill="#a9b7a4"/><rect y="300" width="760" height="120" fill="#b3a58d"/>']
b += [*(line(x, 344, x-14, 366, '#6d5d4c', 7) for x in range(20, 760, 34)), line(0, 346, 760, 346, IRON, 5), line(0, 362, 760, 362, IRON, 5), f'<path d="M300 346 C420 344 520 326 620 300" fill="none" stroke="{IRON}" stroke-width="5"/><path d="M350 361 C480 358 580 336 690 300" fill="none" stroke="{IRON}" stroke-width="5"/>']
b += [f'<path d="M34 170 L112 126 L190 170 Z" fill="#7c4a3a" stroke="{INK}" stroke-width="2"/><rect x="46" y="170" width="132" height="158" fill="#b98f63" stroke="{INK}" stroke-width="2"/><rect x="66" y="192" width="92" height="136" fill="#4a3323"/>', f'<path d="M104 326 L122 214" stroke="{IRON}" stroke-width="8" stroke-linecap="round"/><circle cx="123" cy="208" r="8" fill="{RED}" stroke="{INK}" stroke-width="1.5"/>', person(VERNAXA, 158, 340, 1.32, -1, 12), f'<path d="M196 300 h30 l-4 30 h-22 Z" fill="#8d9aa0" stroke="{INK}" stroke-width="1.6"/><path d="M196 300 q15 -24 30 0" fill="none" stroke="{INK}" stroke-width="1.8"/>']
b += [f'<rect x="291" y="128" width="8" height="208" fill="{IRON}"/>', lamp(295, 106, 1.5), f'<path d="M244 380 q26 -16 52 0" fill="none" stroke="{BLUE}" stroke-width="4"/><path d="M244 380 l1 -13 l11 8 Z M296 380 l-1 -13 l-11 8 Z" fill="{BLUE}"/>']
b += [f'<rect x="570" y="190" width="13" height="204" fill="#8a6242" stroke="{INK}" stroke-width="1.6"/>', board(486, 160, 180, 60, no(503, 190, .9), points(538, 194, .76), arrow(562, 190, 586, 190, INK, 3.4, 12), no(604, 190, .9), lamp(636, 188, .85)), *(f'<circle cx="{x}" cy="{y}" r="2.8" fill="{IRON}"/>' for x, y in ((571, 166), (583, 166), (571, 214)))]
b += [person('oliver', 520, 396, 1.42, -1, 44), f'<g transform="translate(462 304) rotate(-30)"><rect x="-3" y="-30" width="6" height="42" fill="{OAK}"/><rect x="-13" y="-38" width="26" height="12" rx="2" fill="{IRON}"/></g>', person('alice', 414, 398, 1.32, -1, -20), '<path d="M376 336 q-14 8 -8 30 q8 6 14 -4 q6 4 8 -8 Z" fill="#2f2c29"/>', person('abel', 652, 398, 1.22, -1, -20), dovenn(722, 402, 1.3, -1, -60)]
save('2-lamp.svg', 760, 420, b, 'At the points. The red lamp burns on its pole. In the open hut the guard pulls a long lever with one hand, and an arrow at the rails shows that they move to and fro. Oliver stands at the new sign with a hammer and looks at the lamp, Alice holds a black cloth, the professor and the toll keeper stand behind them')

# ---- 3: two cuts
b = [f'<rect width="760" height="420" fill="{SOFT}"/>', line(0, 400, 760, 400, '#a08a62', 3)]
b += [board(150, 40, 66, 74, dots(183, 77)), board(222, 40, 170, 74, no(256, 76, 1.2), points(322, 82, 1.05)), board(398, 40, 170, 74, no(432, 76, 1.2), lamp(496, 76, 1.2))]
b += [f'<path d="M219 26 V128 M395 26 V128" stroke="{RED}" stroke-width="3" stroke-dasharray="7 6"/>']
b += [arrow(304, 128, 470, 206, INK, 4, 17), arrow(484, 128, 318, 206, INK, 4, 17), f'<path d="M183 124 C120 140 84 150 70 206" fill="none" stroke="{INK}" stroke-width="2.4" stroke-dasharray="4 6"/>']
b += [board(150, 218, 66, 74, dots(183, 255), c='#b9b2a2'), '<path d="M152 230 h60 M152 246 h22 M192 262 h22 M152 280 h60" stroke="#a19a89" stroke-width="1.6"/>', dots(183, 255), board(222, 218, 170, 74, no(256, 254, 1.2), lamp(320, 254, 1.2)), board(398, 218, 170, 74, no(432, 254, 1.2), points(498, 260, 1.05))]
b += [person('oliver', 650, 394, 1.5, -1, 20), person('alice', 92, 394, 1.42, 1, 12), board(40, 208, 52, 40, dots(66, 228)), dovenn(712, 398, 1.36, -1, 55), cat(330, 398, .9)]
b += [f'<g transform="translate(560 352) rotate(196)"><path d="M0 0 L98 -7 V13 L0 8 Z" fill="#c3c9cc" stroke="{INK}" stroke-width="1.5"/><path d="M2 8 {" ".join("l4 5 l4 -5" for _ in range(11))}" fill="none" stroke="{INK}" stroke-width="1.3"/><path d="M-26 -8 h26 v22 h-26 q-9 -11 0 -22 Z" fill="{OAK}" stroke="{INK}" stroke-width="1.5"/></g>']
save('3-saw.svg', 760, 420, b, 'Above lies the board of Alice in three pieces: three dots, not stuck points, not burning lamp. Two arrows cross, and below the two long pieces have changed places. In front of them lies an old grey piece with three dots. Oliver has a saw, Alice holds the piece that is left over')

# ---- 4: Thursday evening
b = ['<defs><linearGradient id="s" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#5b6588"/><stop offset=".55" stop-color="#d9a679"/></linearGradient></defs>', '<rect width="760" height="400" fill="url(#s)"/><path d="M0 200 C120 140 230 176 340 150 C470 122 620 168 760 146 V400 H0 Z" fill="#5d6a78"/><path d="M0 290 C200 256 520 262 760 276 V400 H0 Z" fill="#59665f"/>']
b += ['<path d="M300 400 C270 330 210 300 130 268 C80 246 60 226 48 196 L60 192 C74 218 100 232 150 250 C260 290 340 330 380 400 Z" fill="#b7ab8f"/>', f'<rect x="34" y="180" width="34" height="16" fill="#d8d2c2" stroke="{INK}" stroke-width="1"/><rect x="54" y="164" width="7" height="17" fill="#8a5a4a"/>']
b += [''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#f1f0ea" opacity="{o}"/>' for x, y, rx, ry, o in ((560, 250, 260, 40, .55), (680, 200, 170, 34, .6), (420, 214, 150, 24, .45), (330, 330, 250, 22, .35), (90, 236, 90, 14, .5)))]
b += [person(VERNAXA, 172, 306, .92, -1, 6), f'<path d="M116 250 h40 l-5 24 h-30 Z" fill="#c49a5c" stroke="{INK}" stroke-width="1.5"/><path d="M118 250 q18 -28 36 0" fill="none" stroke="{INK}" stroke-width="1.8"/>', *(f'<path d="M{x} 246 v{k} h8 v5 h-13 v-{k+5} Z" fill="{c}" stroke="{INK}" stroke-width=".9"/>' for x, k, c in ((122, 17, '#c2563a'), (134, 21, '#7fae7c'), (147, 15, '#d8c06a'))), f'<path d="M160 292 v16 h-9 v-6 h3 v-10 Z M176 292 v16 h-9 v-6 h3 v-10 Z" fill="{INK}"/>']
for x, first in ((470, True), (630, False)):
    b += [f'<rect x="{x-6}" y="150" width="12" height="236" fill="#8a6242" stroke="{INK}" stroke-width="1.5"/>']
    b += [board(x-76, 120, 152, 56, points(x-38, 152, .74), arrow(x-14, 148, x+10, 148, INK, 3.2, 12), lamp(x+42, 146, .85)) if first else board(x-76, 120, 26, 56, c='#b9b2a2')+board(x-49, 120, 64, 56, no(x-37, 148, .7), lamp(x-9, 146, .72))+board(x+16, 120, 64, 56, no(x+28, 148, .7), points(x+56, 152, .55))]
b += [person('alice', 392, 392, 1.42, -1, 40), person('oliver', 554, 394, 1.42, -1, -20), cat(690, 392, .95)]
save('4-basket.svg', 760, 400, b, 'Evening at the points. Two signs stand side by side again, and the second one is put together from three pieces. The guard walks away up the left road with a basket full of stockings. Alice points after her, and fog covers the other roads')

# ---- the still of the play
b = [f'<rect width="620" height="330" fill="{WALL}"/>', board(140, 22, 340, 78, points(212, 68, 1.2), arrow(262, 62, 338, 62, INK, 4.4, 17), lamp(402, 60, 1.25)), board(140, 118, 340, 78, dots(170, 158), no(222, 156, 1.1), lamp(272, 156, 1.2), arrow(312, 158, 344, 158, INK, 4, 15), no(376, 156, 1.1), points(434, 162, 1.0))]
for i, (s, q) in enumerate(((1, 1), (1, 0), (0, 1), (0, 0))):
    x = 34+i*142
    b += [f'<rect x="{x}" y="214" width="126" height="100" rx="7" fill="{PAPER}" stroke="{RED if i == 1 else INK}" stroke-width="{4 if i == 1 else 1.6}"/>', points(x+38, 256, .95) if s else f'<g transform="translate({x+38} 256)"><path d="M-24 -4 H24 M-24 8 H24 M-10 -4 C4 -5 12 -12 22 -20" fill="none" stroke="{IRON}" stroke-width="3.4" stroke-linecap="round"/></g>', lamp(x+92, 250, .9, bool(q))]
    b += [f'<path d="M{x+44+k} 286 l14 14 M{x+58+k} 286 l-14 14" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>' if i == 1 else f'<path d="M{x+42+k} 293 l6 7 l11 -14" fill="none" stroke="{GREEN}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>' for k in (-14, 24)]
save('play-still.svg', 620, 330, b, 'Two signs made of pictures. The first one says: if the points are blocked, the lamp burns. The second one has the two pictures in the other order, each with a sign for not. Under them are four nights. On the second night, with blocked points and a dark lamp, both signs have a cross')
