"""The pictures of F1 4.4. The four kinds of cup and what each sentence lets through are as in sums.py."""
from kit import GOLD, GREEN, INK, PAPER, RED, arrow, cat, line, person, save, text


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


def crate(x, y, w, h, inside='', c='#c99f66', dark='#8f6b3c', lid=0, sheet=None):
    """An open box that one sees from the front, a little from above; (x, y) is the left lower corner of the front. The front is as low as a tray, so that one sees what is in it."""
    d = 16
    g = f'<path d="M{x} {y} L{x+d} {y-h} H{x+w-d} L{x+w} {y} Z" fill="{dark}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
    if lid: g += f'<path d="M{x+d} {y-h} L{x+d+lid*.25} {y-h-lid} H{x+w-d+lid*.25} L{x+w-d} {y-h} Z" fill="{c}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
    g += inside+f'<rect x="{x}" y="{y-h*.3:.1f}" width="{w}" height="{h*.3+10:.1f}" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'
    return g+(f'<path d="M{x+w*.5:.1f} {y-h*.3+4:.1f} v6" stroke="{INK}"/>' if sheet is None else sheet)


def cup(x, y, s=1.0, c='#fffdf7', broken=False):
    """A cup on its saucer; a broken one has a crack and no handle."""
    g = '' if broken else f'<path d="M14 -10 C28 -14 26 8 11 6" fill="none" stroke="{INK}" stroke-width="5.4"/><path d="M14 -10 C28 -14 26 8 11 6" fill="none" stroke="{c}" stroke-width="2.6"/>'
    top = 'M-16 -14 H16' if not broken else 'M-16 -14 L-6 -14 L-2 -5 L3 -10 L7 -3 L10 -14 L16 -14'
    g += f'<path d="{top} C15 6 9 14 0 14 C-9 14 -15 6 -16 -14 Z" fill="{c}" stroke="{INK}" stroke-width="1.7" stroke-linejoin="round"/>'
    if broken: g += f'<path d="M-2 -5 L-5 3 L1 6 L-2 13" fill="none" stroke="{INK}" stroke-width="1.5"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}<ellipse cx="0" cy="16" rx="21" ry="3.6" fill="{c}" stroke="{INK}" stroke-width="1.4"/></g>'


def tick(x, y, s=1.0): return f'<path d="M{x-9*s:.1f} {y} l{7*s:.1f} {8*s:.1f} l{13*s:.1f} {-18*s:.1f}" fill="none" stroke="{GREEN}" stroke-width="{5*s:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'


def cross(x, y, s=1.0): return line(x-8*s, y-8*s, x+8*s, y+8*s, RED, 5*s)+line(x+8*s, y-8*s, x-8*s, y+8*s, RED, 5*s)


WHITE, BLU = '#fffdf7', '#3f6fa8'
KINDS = [(WHITE, False), (BLU, False), (WHITE, True), (BLU, True)]


def kind(k, x, y, s=1.0): return cup(x, y, s, KINDS[k][0], KINDS[k][1])


# ---- 1: the table of floor 5 with two people, two ways, and Oliver
b = ['<rect width="760" height="430" fill="#e4d6bb"/><rect y="292" width="760" height="138" fill="#b08a5b"/>']
b += [f'<path d="M0 {y} H760" stroke="#96713f" stroke-width="1.6"/>' for y in (330, 372)]
b += [f'<rect x="596" y="36" width="120" height="130" fill="#bfe0e8" stroke="{INK}" stroke-width="3"/><path d="M656 36 V166 M596 100 H716" stroke="{INK}" stroke-width="3"/><rect x="584" y="166" width="144" height="12" fill="#8a5a33" stroke="{INK}" stroke-width="1.6"/>', cup(656, 148, 1.0, BLU), '<path d="M648 128 q-7 -9 0 -18 q7 -9 0 -18 M662 128 q-7 -9 0 -18 q7 -9 0 -18" fill="none" stroke="#8b8476" stroke-width="2.4"/>']
b += [f'<rect x="52" y="40" width="128" height="252" fill="#8a5a33" stroke="{INK}" stroke-width="2.4"/><rect x="66" y="56" width="100" height="222" fill="none" stroke="#5f4526" stroke-width="2"/><circle cx="166" cy="186" r="5" fill="{GOLD}" stroke="{INK}"/>', f'<g transform="rotate(-5 90 96)"><path d="M60 74 H114 L108 88 L118 98 L110 118 H60 Z" fill="{WHITE}" stroke="{INK}" stroke-width="2"/><path d="M68 88 H100 M68 98 H106 M68 108 H98" stroke="#8b8476" stroke-width="2.6"/></g><g transform="rotate(6 146 96)"><path d="M124 74 H174 V118 H120 L128 98 L118 88 Z" fill="{WHITE}" stroke="{INK}" stroke-width="2"/><path d="M134 88 H166 M136 98 H160 M134 108 H164" stroke="#8b8476" stroke-width="2.6"/></g>']
b += [quonna(152, 322, 1.12, 1, 6), loxenn(618, 322, 1.12, -1, 6, skates=True), f'<rect x="196" y="246" width="376" height="16" rx="3" fill="#8a5a33" stroke="{INK}" stroke-width="2"/><path d="M212 262 V350 M556 262 V350" stroke="{INK}" stroke-width="9"/><path d="M212 262 V350 M556 262 V350" stroke="#8a5a33" stroke-width="6"/>']
for i, k in enumerate((0, 0, 0, 1, 2, 0, 1, 0, 0)): b.append(kind(k, 222+i*40.5, 227, .86))
for i in (0, 1, 2): b.append(f'<circle cx="{222+i*40.5:.1f}" cy="254" r="4" fill="#fff" stroke="{INK}"/>')
for i in (7, 8): b.append(f'<path d="M{241+i*40.5:.1f} 218 q9 6 3 14 q-5 8 3 14" fill="none" stroke="{RED}" stroke-width="2.6"/>')
b += [crate(330, 414, 150, 74, inside=kind(1, 372, 376, .9)+kind(2, 410, 376, .9)+kind(1, 446, 376, .9)), person('oliver', 298, 420, 1.0, 1, 26), cup(352, 330, .9, BLU), cat(560, 412, .9, look=-1)]
save('1-table.svg', 760, 430, b, 'A long table with cups. At the left end Quonna puts a dot of chalk under the cups that are left, at the right end Loxenn ties a red thread round the handles. In front Oliver is already packing blue cups and a broken one into a box. In the window stands a dark blue cup, and it is steaming. On the door hangs a sign in two pieces')

# ---- 2: four cups, three sentences
b = ['<rect width="760" height="430" fill="#efe8d8"/><rect x="150" y="18" width="590" height="96" rx="6" fill="#c9b48e" stroke="#8a5a33" stroke-width="2"/>']
b += [kind(k, 226+k*146, 64, 1.7) for k in range(4)]
LETS = [{0}, {0}, {0, 1, 2}]
for r in range(3):
    y = 126+r*100; b.append(f'<rect x="20" y="{y}" width="720" height="92" rx="6" fill="{["#f3dccf", "#f3dccf", "#d9e4f0"][r]}" stroke="{INK}" stroke-width="1.4"/>')
    b.append(f'<clipPath id="r{r}"><rect x="21" y="{y}" width="122" height="92"/></clipPath><g clip-path="url(#r{r})">'+[quonna, loxenn, lambda x, y, s, look: person('oliver', x, y, s, look)][r](84, y+[150, 146, 136][r], 1.1, 1)+'</g>')
    b += [tick(226+k*146, y+48, 1.6) if k in LETS[r] else cross(226+k*146, y+48, 1.6) for k in range(4)]
save('2-four.svg', 760, 430, b, 'A table with four cups at the top: white, blue, white and broken, blue and broken. Below there are three rows. In the row of Quonna and in the row of Loxenn there is a tick only at the first cup. In the row of Oliver there is a tick at the first three cups and a cross only at the last one')

# ---- 3: in with the blue ones, out with the blue ones
b = ['<rect width="760" height="330" fill="#efe8d8"/><rect y="244" width="760" height="86" fill="#b9a27c"/>']
W, Q = [(30, 0), (68, 0), (106, 0), (49, -34), (87, -34)], (144, 0)
def full(x, blue, both):
    g = ''.join(kind(2, x+20+u, 236+v, .92) for u, v in W)+(kind(3, x+20+Q[0], 236+Q[1], .92) if both else '')
    return g+(''.join(kind(1, x+20+u, 236+v, .92) for u, v in ((125, -34), (68, -68), (106, -68))) if blue else '')
for i, (blue, both) in enumerate(((0, 1), (1, 1), (0, 0))): b.append(crate(14+i*252, 284, 214, 92, inside=full(14+i*252, blue, both)))
b += [arrow(196, 92, 252, 92, INK, 4, 14), ''.join(kind(1, 128+i*34, 60-(i % 2)*6, .72) for i in range(3)), arrow(500, 92, 556, 92, INK, 4, 14), ''.join(kind(1, 568+i*36, 60-(i % 2)*6, .72) for i in range(3)), kind(3, 706, 60, .78), f'<circle cx="706" cy="60" r="27" fill="none" stroke="{RED}" stroke-width="3.4"/>']
save('3-back.svg', 760, 330, b, 'Three times the same box. First there are white broken cups in it, and one that is blue and broken. Then three blue ones have been put in. At the end all that is blue has been taken out, and the blue broken cup has gone with it, in a red circle')

# ---- 4: the two laws
b = ['<rect width="760" height="330" fill="#efe8d8"/>']
COL, CAP, CUP = '#e8a13a', 'M7 8 V-2 a7 7 0 0 0 -14 0 V8', 'M7 -9 V1 a7 7 0 0 1 -14 0 V-9'
for side, x in enumerate((14, 390)):
    cx, y, r, d, h = x+178, 124, 82, 44, 69.2
    b.append(f'<rect x="{x}" y="16" width="356" height="216" fill="{COL}"/><circle cx="{cx-d}" cy="{y}" r="{r}" fill="{COL if side else WHITE}"/><circle cx="{cx+d}" cy="{y}" r="{r}" fill="{COL if side else WHITE}"/><path d="M{cx} {y-h} A{r} {r} 0 0 1 {cx} {y+h} A{r} {r} 0 0 1 {cx} {y-h} Z" fill="{WHITE}"/>')
    b.append(f'<rect x="{x}" y="16" width="356" height="216" fill="none" stroke="{INK}" stroke-width="2"/><circle cx="{cx-d}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="2.6"/><circle cx="{cx+d}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="2.6"/>')
    b += [text(x+34, 48, 'A', 22, extra='font-style="italic"'), text(x+322, 48, 'B', 22, extra='font-style="italic"'), kind(2, cx-d-32, y+2, 1.0), kind(1, cx+d+30, y+2, 1.0), kind(3, cx, y+2, 1.0), kind(0, x+36, 204, 1.0)]
    it = lambda u, s, z=25, v=284: text(cx+u, v, s, z, extra='font-style="italic"')
    op = lambda u, p: f'<path d="{p}" transform="translate({cx+u} 276)" fill="none" stroke="{INK}" stroke-width="2.2"/>'
    b += [text(cx-140, 285, '(', 27), it(-120, 'A'), op(-94, CAP if side else CUP), it(-68, 'B'), text(cx-51, 285, ')', 27), it(-39, 'c', 17, 271), text(cx-5, 284, '=', 25), it(30, 'A'), it(46, 'c', 17, 271), op(74, CUP if side else CAP), it(104, 'B'), it(120, 'c', 17, 271)]
save('4-laws.svg', 760, 330, b, 'Two pictures with the rings A for broken and B for blue. On the left everything outside both rings is coloured, and only the white whole cup stands there. On the right everything except the middle is coloured, and only the broken blue cup stands in the middle. Below are the two laws of De Morgan')

# ---- the play, standing still
b = ['<rect width="420" height="236" fill="#efe3cb"/><rect y="170" width="420" height="66" fill="#b08a5b"/>']
for t, (on, off) in enumerate((((0,), (1, 2, 3)), ((0, 1, 2), (3,)))):
    x = 10+t*206
    b.append(f'<path d="M{x+12} 126 V214 M{x+182} 126 V214" stroke="{INK}" stroke-width="7"/><rect x="{x}" y="114" width="194" height="14" rx="3" fill="#8a5a33" stroke="{INK}" stroke-width="1.6"/><path d="M{x+24} 226 L{x+32} 184 H{x+162} L{x+170} 226 Z" fill="#c99f66" stroke="{INK}" stroke-width="1.6"/>')
    b += [kind(k, x+32+48*i, 95, .92) for i, k in enumerate(on)]+[kind(k, x+52+30*i, 196, .62) for i, k in enumerate(off)]
b += [f'<rect x="{x}" y="16" width="110" height="38" rx="4" fill="{WHITE}" stroke="{INK}" stroke-width="1.6"/><path d="M{x+12} 30 H{x+98} M{x+12} 41 H{x+74}" stroke="#8b8476" stroke-width="3"/>' for x in (52, 258)]
save('play-still.svg', 420, 236, b, 'Two tables with a slip of paper above each. On the left table stands one white cup, and three cups lie in the box below. On the right table stand three cups, and only the broken blue one lies in the box below')
