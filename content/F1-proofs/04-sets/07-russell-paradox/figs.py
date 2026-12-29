"""The pictures of F1 4.7. The table of figure 4 and its last row are the ones in sums.py."""
from kit import GOLD, GREEN, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text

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


def duck(x, y, s=1.0, c='#e0b23c', look=1):
    return f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-22 -2 C-24 14 14 18 18 2 C19 -4 12 -6 8 -8 C2 -4 -14 -2 -22 -2 Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/><circle cx="12" cy="-14" r="8.5" fill="{c}" stroke="{INK}" stroke-width="1.6"/><path d="M19 -15 L29 -12 L19 -9 Z" fill="{RED}" stroke="{INK}"/><circle cx="14" cy="-16" r="1.7" fill="{INK}"/><path d="M-12 2 Q-4 9 6 3" fill="none" stroke="{INK}" stroke-width="1.4"/><circle cx="-10" cy="16" r="4" fill="{WOOD}" stroke="{INK}"/><circle cx="9" cy="16" r="4" fill="{WOOD}" stroke="{INK}"/></g>'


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


def tick(x, y, s=1.0): return f'<path d="M{x-9*s:.1f} {y} l{7*s:.1f} {8*s:.1f} l{13*s:.1f} {-18*s:.1f}" fill="none" stroke="{GREEN}" stroke-width="{5*s:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'


def sheet(x, y, w, h, turn=0, inside=''):
    """A sheet of paper; (x, y) is its left upper corner."""
    return f'<g transform="translate({x} {y}) rotate({turn})"><rect x="3" y="4" width="{w}" height="{h}" fill="{INK}" opacity=".18"/><rect width="{w}" height="{h}" fill="#fffdf7" stroke="{INK}" stroke-width="1.5"/>{inside}</g>'


WALLP = '#dfe3cf'


def wall(w, h):
    return f'<rect width="{w}" height="{h}" fill="{WALLP}"/>'+''.join(f'<path d="M{x} 0 V{h}" stroke="#cdd3b8" stroke-width="7"/>' for x in range(20, w, 44))


def tiles(bottom, top, y0, y1, nx=10, ny=5):
    """The black and white floor: bottom and top are (left, right) at the heights y0 (near) and y1 (far)."""
    def p(u, v): return bottom[0]+(top[0]-bottom[0])*v+u*((bottom[1]-bottom[0])*(1-v)+(top[1]-top[0])*v), y0+(y1-y0)*v
    g = ''
    for i in range(nx):
        for j in range(ny):
            q = [p(i/nx, j/ny), p((i+1)/nx, j/ny), p((i+1)/nx, (j+1)/ny), p(i/nx, (j+1)/ny)]
            g += '<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in q)+f' Z" fill="{"#f6f0e0" if (i+j) % 2 else "#2f2d2b"}" stroke="{INK}" stroke-width=".8"/>'
    return g


def rows(n, w, y=12, step=9, c='#8b8476'):
    return ''.join(line(7, y+i*step, w-7-(i*5 % 11), y+i*step, c, 2.2) for i in range(n))


def strip(x, y, w, h, n, turn=0):
    """A long strip of wallpaper with n lines on it; (x, y) is its left upper corner."""
    return f'<g transform="translate({x} {y}) rotate({turn})"><rect width="{w}" height="{h}" fill="{WALLP}" stroke="{INK}" stroke-width="1.6"/><path d="M{w*.3:.1f} 0 V{h} M{w*.78:.1f} 0 V{h}" stroke="#cdd3b8" stroke-width="5"/>{rows(n, w)}</g>'


def peg(x, y): return f'<rect x="{x-3}" y="{y-7}" width="6" height="15" rx="2" fill="{WOOD}" stroke="{INK}"/>'


def hung(x, y, w=34, h=42, n=3):
    """A list on the string; (x, y) is the point where the peg is."""
    return sheet(x-w/2, y, w, h, 0, rows(n, w, 11, 9))+peg(x, y)


def plate(x, y, w, h, words, c='#fbf6ea'):
    """A sign: grey words on a plate, one row for each list of word lengths."""
    g = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{c}" stroke="{INK}" stroke-width="2.4"/>'
    for k, row in enumerate(words):
        full = sum(row)+8*(len(row)-1); u = x+w/2-full/2; v = y+h*(k+1)/(len(words)+1)
        for r in row: g += line(u, v, u+r, v, INK, 5); u += r+8
    return g


def front(x, y):
    """The green front door; (x, y) is the middle of its sill."""
    return f'<rect x="{x-72}" y="{y-232}" width="144" height="232" fill="#8a7a5c" stroke="{INK}" stroke-width="2.4"/><rect x="{x-58}" y="{y-218}" width="116" height="218" fill="#2f6b3e" stroke="{INK}" stroke-width="2"/><path d="M{x-46} {y-70} h92 v56 h-92 Z" fill="none" stroke="#1f4a2a" stroke-width="3"/><circle cx="{x+46}" cy="{y-90}" r="6" fill="{GOLD}" stroke="{INK}"/>'


def carter(x, y, s=1.0, look=1, arm=None): return person(('dealer', dict(h=132, coat='#59636c')), x, y, s, look, arm)


# ---- 1: line eighty
b = [wall(760, 430), tiles((-120, 880), (40, 720), 430, 330), f'<path d="M0 66 Q380 104 760 66" fill="none" stroke="{INK}" stroke-width="2.4"/>']
b += [hung(x, 66+38*(1-((x-380)/380)**2)*.5, n=2+k % 3) for k, x in enumerate((34, 84, 134, 184, 584, 634, 684, 734))]
b += ['<rect x="282" y="26" width="196" height="372" fill="#fffdf7" opacity=".55"/>', strip(290, 34, 180, 356, 0)]
b += [line(306, 62+i*13, 452-(i*17 % 31), 62+i*13, '#6d675b', 3) for i in range(18)]
b += [f'<path d="M306 328 l10 -14 l16 5 l18 -9 l14 8 l20 -6 l16 6 l22 -4 l10 12 l-6 14 l-20 -2 l-14 9 l-22 -6 l-18 7 l-20 -8 l-20 2 Z" fill="#a9a48f" stroke="{INK}" stroke-width="1.6"/>', line(316, 368, 330, 368, '#6d675b', 4), line(338, 368, 344, 368, '#6d675b', 4)]
b += [f'<g transform="translate(412 338) rotate(-32)"><path d="M0 0 L14 -6 H92 V6 H14 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/><path d="M0 0 L6 -2.600 V2.600 Z" fill="{INK}"/><rect x="92" y="-6" width="7" height="12" fill="#c9cdd2" stroke="{INK}"/><rect x="99" y="-6" width="13" height="12" rx="3" fill="#d98c8c" stroke="{INK}"/></g>']
b += [quonna(548, 414, 1.32, -1, 42), person('oliver', 220, 414, 1.24, 1, 30), person('alice', 140, 418, 1.2, 1), carter(676, 412, 1.22, -1), cat(56, 414, .9, look=1)]
save('1-eighty.svg', 760, 430, b, 'In the hall a long strip of wallpaper hangs like a poster, full of lines; where the last line should be there is a hole with torn edges, and the packer holds a pencil with a rubber at its end next to it; on the left stand the boy, the girl and the cat, on the right the carter, and behind them hangs a string with lists')

# ---- 2: inside and outside
b = ['<rect width="760" height="430" fill="#cfe3ea"/><rect y="352" width="760" height="78" fill="#b9ab86"/>', f'<g transform="translate(24 60)">{wall(420, 292)}</g>', tiles((24, 444), (24, 444), 400, 352, 9, 2)]
b += [f'<path d="M8 62 L234 6 L460 62" fill="#8f5a45" stroke="{INK}" stroke-width="2.4"/><path d="M24 60 V402 H444 V60 Z" fill="none" stroke="{INK}" stroke-width="7"/>', f'<path d="M28 96 Q234 128 440 96" fill="none" stroke="{INK}" stroke-width="2.4"/>']
b += [strip(46, 104, 62, 224, 23), peg(77, 104), f'<path d="M100 308 C150 330 152 214 110 210" fill="none" stroke="{RED}" stroke-width="3.4"/>', arrow(118, 211, 107, 210, RED, 3.4, 12)]
b += [hung(144+k*42, 104+[2, 5, 7, 8, 8, 6, 3][k], n=2+(k*2) % 3) for k in range(7)]
b += [loxenn(266, 392, 1.14, -1, 12, skates=True), crate(300, 384, 124, 72, lid=0), person('abel', 184, 392, 1.1, 1)]
b += [f'<path d="M300 334 h124 v-14 h-124 Z" fill="#c99f66" stroke="{INK}" stroke-width="1.6"/>']
b += [f'<path d="M448 62 V392 H618 V62 Z" fill="#c9b48c" stroke="{INK}" stroke-width="2.4"/><path d="M448 62 L448 40 L600 40 L634 62 Z" fill="#8f5a45" stroke="{INK}" stroke-width="2.4"/>', *(f'<rect x="{x}" y="92" width="40" height="46" fill="#8fa9b5" stroke="{INK}" stroke-width="2"/>' for x in (478, 566)), front(544, 392), plate(494, 184, 100, 34, [(24, 14, 8), (28,)]), plate(486, 226, 116, 58, [(26, 34), (12, 36)], '#fbe6a2')]
b += [person('alice', 634, 412, 1.14, -1, 46), f'<g transform="translate(604 318) rotate(-24)"><rect x="-3" y="0" width="6" height="34" fill="{WOOD}" stroke="{INK}"/><rect x="-13" y="-8" width="26" height="12" rx="2" fill="#59636c" stroke="{INK}"/></g>']
b += [quonna(700, 416, 1.18, 1, 12), strip(724, 322, 24, 80, 6, 0)]
save('2-outside.svg', 760, 430, b, 'A house cut open. Inside, on a string across the hall, hang the lists, and one long strip among them has a red arrow that goes back to itself; the keeper and the professor stand next to the last box. Outside, two signs hang on the front door, and a girl with a hammer and the packer with one more strip in her hand stand in front of it')

# ---- 3: the scratch
b = [wall(760, 430), tiles((-60, 820), (90, 690), 430, 250, 11, 6)]
b += [f'<rect x="470" y="60" width="176" height="192" fill="#e8b36a" stroke="{INK}" stroke-width="3"/><circle cx="560" cy="196" r="28" fill="#f7dd8e"/><path d="M472 214 Q540 196 600 210 T644 204 V250 H472 Z" fill="#7d8a5c"/>', f'<path d="M470 60 L408 38 V284 L470 252 Z M646 60 L708 38 V284 L646 252 Z" fill="#2f6b3e" stroke="{INK}" stroke-width="2.6"/><path d="M460 78 L420 64 V150 L460 152 Z M460 170 L420 170 V260 L460 240 Z M656 78 L696 64 V150 L656 152 Z M656 170 L696 170 V260 L656 240 Z" fill="none" stroke="#1f4a2a" stroke-width="3"/>']
b += [f'<path d="M150 424 Q400 420 440 350 Q470 290 556 256" fill="none" stroke="{RED}" stroke-width="4"/>', coach(-120, 272, 250, 1.12)]
b += [f'<g transform="rotate(9 452 362)">{loxenn(452, 362, 1.3, 1, 56)}</g><g transform="translate(452 362)"><path d="M-22 -4 h30 l6 5 h-36 Z" fill="#7a4a2a" stroke="{INK}" stroke-width="1.4"/><path d="M4 -6 h26 l6 5 h-32 Z" fill="#7a4a2a" stroke="{INK}" stroke-width="1.4"/></g>']
b += [f'<circle cx="{452+x}" cy="366" r="4.6" fill="{RED}" stroke="{INK}" stroke-width="1.4"/>' for x in (-16, 6, 14, 28)]
b += [duck(330, 402, 1.2), f'<path d="M372 300 h-34 M366 322 h-44 M372 344 h-30 M300 392 h-26 M296 402 h-34" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>']
b += [person('oliver', 176, 318, 1.0, 1, 50), person('alice', 226, 312, 1.0, 1), quonna(288, 312, 1.0, 1), cat(88, 414, 1.0, look=1)]
save('3-skates.svg', 760, 430, b, 'The empty hall with its black and white floor. The old keeper glides on roller skates along a long red scratch towards a wide green gate that has opened into the room, with the evening sun behind it; a wooden duck slides after him, and two children, the packer and the cat look on')

# ---- 4: the diagonal
T = ((0, 1, 0, 1), (1, 1, 0, 0), (0, 0, 0, 1), (1, 0, 1, 1))
X, Y, W, H = 210, 62, 74, 54
b = [f'<rect width="760" height="{Y+5*H+42}" fill="#efe8d8"/>']
b += [f'<rect x="{X+j*W}" y="{Y+i*H+(14 if i == 4 else 0)}" width="{W}" height="{H}" fill="{"#fbe6a2" if i == j < 4 else "#d8e6d4" if i == 4 and j < 4 else "#f3cdbb" if i == j else "#fffdf7"}" stroke="{INK}" stroke-width="1.6"/>' for i in range(5) for j in range(5)]
for i in range(4):
    b += [text(X-28, Y+i*H+36, 'ABCD'[i], 24, extra='font-style="italic"'), text(X+i*W+W/2, Y-16, 'ABCD'[i], 24, extra='font-style="italic"')]
    b += [tick(X+j*W+W/2-2, Y+i*H+H/2+2, .95) for j in range(4) if T[i][j]]
    if not T[i][i]: b.append(tick(X+i*W+W/2-2, Y+4*H+14+H/2+2, .95))
b += [text(X-28, Y+4*H+50, 'R', 24, RED, extra='font-style="italic"'), text(X+4*W+W/2, Y-16, 'R', 24, RED, extra='font-style="italic"'), text(X+4*W+W/2, Y+4*H+52, '?', 34, RED)]
save('4-diagonal.svg', 760, Y+5*H+42, b, 'A table with the rows and columns A, B, C, D and R and ticks in it. The four places on the diagonal are yellow. The last row has a tick exactly where the diagonal has none. In the corner, where the row R and the column R meet, there is a question mark')

# ---- 5: the house is empty
b = ['<rect width="760" height="430" fill="#6b6a8c"/><path d="M0 262 Q380 226 760 262 V346 H0 Z" fill="#a97f86"/><path d="M0 306 Q380 282 760 306 V346 H0 Z" fill="#d79a72"/><rect y="346" width="760" height="84" fill="#5a5c49"/>', *(f'<circle cx="{x}" cy="{y}" r="1.8" fill="{PAPER}"/>' for x, y in ((36, 60), (400, 150), (560, 140), (706, 120)))]
b += [f'<path d="M84 84 L214 24 L344 84 V360 H84 Z" fill="#b9a27a" stroke="{INK}" stroke-width="2.6"/>', *(f'<rect x="{x}" y="{y}" width="26" height="26" fill="#27324a" stroke="{INK}" stroke-width="1.6"/>' for x, y in ((104, 94), (154, 94), (248, 94), (298, 94), (102, 150), (102, 206), (300, 150), (300, 206), (300, 262))), f'<g transform="translate(-66 0)">{front(280, 360)}{plate(230, 166, 100, 34, [(24, 14, 8), (28,)])}{plate(222, 206, 116, 58, [(26, 34), (12, 36)], "#fbe6a2")}</g>']
b += [f'<circle cx="214" cy="216" r="96" fill="{LIT}" opacity=".13"/>', f'<path d="M0 382 H760" stroke="{INK}" stroke-width="0"/>', f'<path d="M348 366 H760 M348 374 H760" stroke="{INK}" stroke-width="3"/>', coach(380, 372, 210, .92), coach(584, 372, 210, .92)]
b += ['', person('edmund', 72, 398, 1.12, 1), f'<rect x="32" y="376" width="84" height="42" rx="3" fill="#7a4a2a" stroke="{INK}" stroke-width="2"/>']
b += [f'<g transform="rotate(-3 590 52)"><rect x="438" y="26" width="306" height="54" rx="4" fill="#9cc49a" stroke="{INK}" stroke-width="2"/>', *(f'<circle cx="{462+i*23.4:.1f}" cy="53" r="8.4" fill="{"#27324a" if i < 4 else "none"}" stroke="{INK}" stroke-width="1.6" {"" if i < 4 else "stroke-dasharray=" + chr(34) + "3 3" + chr(34)}/>' for i in range(12)), '</g>']
save('5-empty.svg', 760, 430, b, 'Evening. A tall house with dark windows; two signs hang on its front door, and in front of it a man with a moustache sits on a flat case and looks at them. On the right a green train with lit windows drives away, and above it there is a long green ticket with twelve places, four of them punched')

# ---- the play, standing still
b = ['<rect width="420" height="236" fill="#e9e2d0"/>']
P = ((1, 0, 1, 0), (0, 0, 1, 1), (1, 1, 0, 0), (0, 1, 0, 1))
for i in range(5):
    y = 30+i*37+(8 if i == 4 else 0)
    for j in range(5):
        b.append(f'<rect x="{96+j*54}" y="{y}" width="54" height="37" fill="{"#f3cdbb" if i == j == 4 else "#fbe6a2" if i == j else "#fffdf7"}" stroke="{INK}" stroke-width="1.4"/>')
        if i < 4 and j < 4 and P[i][j]: b.append(tick(121+j*54, y+20, .75))
    b += [text(78, y+26, 'ABCDL'[i], 19, RED if i == 4 else INK), text(123+i*54, 22, 'ABCDL'[i], 19, RED if i == 4 else INK)]
b.append(text(339, 214, '?', 28, RED))
save('play-still.svg', 420, 236, b, 'A small table with the lists A, B, C, D and L in rows and columns; ticks stand in the first four rows, the row L is still empty, and in its last place there is a question mark')
