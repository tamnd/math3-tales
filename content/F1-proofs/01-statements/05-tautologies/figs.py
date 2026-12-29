"""The pictures of F1 1.5: two noses in the fog, two people who are sure, the dark lamp and the broken chain."""
from math import cos, pi, sin

from kit import BLUE, GREEN, INK, PAPER, RED, SKIN, arrow, cat, line, person, save, text

OAK, BRASS, WALL, BOARD, IRON = '#6b4a32', '#c9a13b', '#efe6d2', '#e8dcc0', '#4b5058'
VERNAXA = ('officer', dict(h=112, coat='#3c7048', hair='#9a5a2e'))


def fog(*bands): return ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#f6f6f2" opacity="{o}"/>' for x, y, rx, ry, o in bands)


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


def board(x, y, w, h, *inner, c=BOARD): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{c}" stroke="{INK}" stroke-width="2.2"/>'+''.join(inner)



def stove(x, y, s=1.0, lit=True):
    """A small house with a chimney. Smoke says that the stove is lit."""
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="10" y="-40" width="9" height="20" fill="#8a5a4a" stroke="{INK}" stroke-width="1.6"/>'
    if lit: g += '<path d="M14 -46 q-9 -8 0 -15 q9 -7 0 -15 q-7 -7 3 -14" fill="none" stroke="#8b8f94" stroke-width="5" stroke-linecap="round"/>'
    return g+f'<path d="M-27 -14 L0 -36 L27 -14 Z" fill="#8f3b34" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/><rect x="-20" y="-14" width="40" height="26" fill="#f1ead8" stroke="{INK}" stroke-width="1.8"/><rect x="-7" y="-7" width="14" height="19" fill="{"#ffb347" if lit else "#59616b"}" stroke="{INK}" stroke-width="1.4"/></g>'


def free(x, y, s=1.0):
    """Rails that divide, with nothing between them."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-24 -4 H24 M-24 8 H24 M-10 -4 C4 -5 12 -12 22 -20" fill="none" stroke="{IRON}" stroke-width="3.4" stroke-linecap="round"/></g>'


def platform(x, y, n, s=1.0):
    """The number of a platform on a plate."""
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-19" y="-19" width="38" height="38" rx="5" fill="#fffdf7" stroke="{INK}" stroke-width="2.4"/>{text(0, 9, n, 26)}</g>'


def vane(x, y, s=1.0):
    """The weathercock. The long arrow points to where the wind comes from, and here it is the west."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 44 V-6" stroke="{IRON}" stroke-width="4"/><path d="M-34 0 H30" stroke="{IRON}" stroke-width="4"/><path d="M-46 0 l16 -8 v16 Z" fill="{IRON}"/><path d="M30 -9 l12 -5 v28 l-12 -5 Z" fill="{IRON}"/><path d="M-13 -5 C-14 -18 -8 -26 -2 -20 C4 -14 10 -18 16 -28 C20 -16 14 -4 6 -4 Z" fill="{RED}" stroke="{INK}" stroke-width="1.6"/><path d="M-10 -20 l-7 1 l6 4 Z" fill="{BRASS}"/></g>'


def north(x, y, s=1.0):
    """A compass with a red mark at the top. The wind comes from there."""
    g = f'<g transform="translate({x} {y}) scale({s})"><circle r="26" fill="#fffdf7" stroke="{INK}" stroke-width="2.4"/><path d="M-6 -25 h12 l-6 -11 Z" fill="{RED}"/>'
    return g+''.join(arrow(d, a, d, a+26, BLUE, 3.4, 10) for d, a in ((-11, -10), (0, -18), (11, -10)))+'</g>'


# ---- 1: two noses in the fog
b = ['<rect width="760" height="400" fill="#dcdfdb"/><path d="M0 330 C200 316 560 316 760 330 V400 H0 Z" fill="#b9b49f"/>']
b += ['<path d="M330 330 V150 L380 112 L430 150 V330 Z" fill="#a79c8c"/><rect x="362" y="222" width="36" height="108" fill="#ffe3a0" stroke="#7d7365" stroke-width="3"/><path d="M322 156 L380 108 L438 156" fill="none" stroke="#7d6a5e" stroke-width="8"/>', person(VERNAXA, 380, 332, .98, 1, -40)]
b += [fog((380, 250, 250, 90, .5), (120, 90, 220, 60, .8), (640, 70, 240, 60, .8), (380, 60, 260, 50, .7)), f'<path d="M214 262 C260 300 320 296 362 272 M400 272 C450 296 510 300 552 262" fill="none" stroke="#fffdf7" stroke-width="5"/><path d="M214 262 C260 300 320 296 362 272 M400 272 C450 296 510 300 552 262" fill="none" stroke="{OAK}" stroke-width="2.2"/>']
b += [f'<rect x="84" y="180" width="13" height="206" fill="#8a6242" stroke="{INK}" stroke-width="1.6"/>', board(14, 112, 152, 74, platform(44, 149, 1, .95), arrow(70, 149, 98, 149, INK, 3.6, 13), stove(132, 172, .66))]
b += [f'<rect x="664" y="180" width="13" height="206" fill="#8a6242" stroke="{INK}" stroke-width="1.6"/>', board(594, 112, 152, 74, north(622, 149, .82), arrow(650, 149, 672, 149, INK, 3.6, 13), no(691, 149, .75), platform(722, 149, 3, .85))]
b += [person('oliver', 190, 390, 1.5, -1, 8), person('alice', 574, 392, 1.5, 1, 8), cat(470, 384, .9)]
b += [fog((250, 372, 210, 20, .6), (560, 380, 230, 20, .6), (30, 300, 90, 30, .5), (740, 290, 90, 30, .5))]
save('1-fog.svg', 760, 400, b, 'Thick fog. Oliver stands on the left with his nose close to a sign that shows a 1, an arrow and a house with a smoking chimney. Alice stands on the right with her nose close to a sign that shows a compass with a wind from the top, an arrow, a sign for not and a 3. A clothes line goes from both of them to the door, where the guard stands')

# ---- 2: two people who are sure
b = ['<defs><linearGradient id="s" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#8fb0cc"/><stop offset=".6" stop-color="#f6d9a0"/></linearGradient></defs>', '<rect width="760" height="430" fill="url(#s)"/><path d="M0 190 C110 130 230 170 340 142 C470 112 620 158 760 132 V430 H0 Z" fill="#8ea583"/><path d="M0 306 C200 280 540 282 760 300 V430 H0 Z" fill="#b8a983"/>']
b += [f'<path d="{d}" fill="#dccda6"/>' for d in ('M330 430 C320 340 190 300 118 236 C96 216 90 200 88 180 H102 C108 204 130 222 160 242 C270 310 390 330 400 430 Z', 'M352 430 C360 330 390 240 384 158 H396 C410 240 412 330 420 430 Z', 'M372 430 C390 330 520 300 610 236 C640 214 652 190 654 170 H668 C668 200 654 226 630 248 C540 320 450 340 440 430 Z')]
b += [stove(92, 172, 1.15), platform(150, 160, 1, .62), stove(390, 148, .95, False), platform(438, 140, 2, .62), stove(662, 162, 1.1, False), platform(608, 154, 3, .62)]
b += [''.join(f'<path d="{d}" fill="none" stroke="#fffdf7" stroke-width="3" stroke-linecap="round" opacity=".8"/>' for d in ('M196 60 H330 q18 0 14 -15 q-6 -11 -15 -3', 'M226 82 H400', 'M470 44 H590 q18 0 14 -15 q-6 -11 -15 -3'))]
b += [person('oliver', 268, 412, 1.62, -1, 34), f'<g transform="translate(300 336)"><rect x="0" y="0" width="56" height="42" rx="5" fill="#a9743f" stroke="{INK}" stroke-width="2"/><path d="M19 0 v-9 h18 v9" fill="none" stroke="{INK}" stroke-width="3"/><path d="M10 0 v42 M46 0 v42" stroke="{OAK}" stroke-width="3"/></g>']
b += [person('alice', 500, 414, 1.62, 1, 34), vane(700, 338, 1.25), f'<rect x="690" y="390" width="20" height="40" fill="#8b8f8a" stroke="{INK}" stroke-width="1.4"/>']
b += [person('abel', 398, 408, 1.3, 1, -30), dovenn(54, 420, 1.3, 1, -66), cat(604, 418, 1.0)]
save('2-sure.svg', 760, 430, b, 'Evening sun over three roads. The house at the end of the left road, number 1, has a smoking chimney. Oliver points to it and has a suitcase. Alice points to the right, to number 3, and a weathercock beside her points to the west. The professor stands between them, and the toll keeper looks on')

# ---- 3: the dark lamp
b = ['<rect width="760" height="430" fill="#222b45"/>', *(f'<circle cx="{(i*173+40) % 760}" cy="{(i*67+20) % 190}" r="{1.1+i % 3*.4}" fill="#fff" opacity=".85"/>' for i in range(34)), '<path d="M0 230 C140 190 300 214 420 194 C560 172 660 204 760 190 V430 H0 Z" fill="#313d58"/><path d="M0 312 C200 296 540 296 760 308 V430 H0 Z" fill="#4a4540"/>']
b += [*(line(x, 372, x-16, 398, '#332a22', 8) for x in range(20, 790, 38)), line(0, 374, 760, 374, '#8b929a', 5), line(0, 394, 760, 394, '#8b929a', 5)]
b += ['<rect x="374" y="60" width="9" height="310" fill="#7b828b"/>', '<circle cx="378" cy="64" r="42" fill="none" stroke="#dfe6f5" stroke-width="2.4" stroke-dasharray="5 8" opacity=".8"/>', lamp(378, 64, 1.8, False)]
b += [board(56, 158, 250, 78, no(82, 194, 1.0), lamp(118, 194, 1.15, False), arrow(148, 196, 184, 196, INK, 4.4, 16), no(208, 194, 1.0), points(258, 202, 1.1))]
b += [board(454, 158, 250, 78, no(480, 194, 1.0), points(530, 202, 1.1), arrow(574, 196, 616, 196, INK, 4.4, 16), platform(658, 197, 2, 1.25))]
b += [f'<path d="M306 197 h30 M422 197 h32" stroke="{BRASS}" stroke-width="7"/>', *(f'<ellipse cx="{x}" cy="197" rx="27" ry="14" fill="none" stroke="{c}" stroke-width="7"/>' for x, c in ((362, BRASS), (396, '#e3bd55')))]
b += [person('oliver', 246, 414, 1.5, 1, 52), person('alice', 480, 414, 1.5, -1, 52), person('abel', 660, 412, 1.1, -1, -30), cat(120, 412, 1.0)]
save('3-dark.svg', 760, 430, b, 'A starry night at the rails. The lamp on its pole is dark, and Oliver and Alice point up to it. Over them hang two signs. The first one goes from a dark lamp to points that are not stuck, the second one from points that are not stuck to the number 2, and two rings join the signs')

# ---- the still of the play
b = [f'<rect width="620" height="330" fill="{WALL}"/>']
for i in range(4):
    x = 90+i*42; b += [f'<rect x="{x}" y="34" width="54" height="30" rx="15" fill="none" stroke="{IRON}" stroke-width="7"/>']
b += [f'<path d="M264 34 h12 q14 0 15 12 M264 64 h10" fill="none" stroke="{IRON}" stroke-width="7" stroke-linecap="round"/>', stove(50, 66, .82), f'<path d="M300 26 l14 14 M330 22 l-4 16 M302 74 l14 -12 M334 76 l-6 -15" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>']
for i in range(4):
    x = 352+i*42; b += [f'<rect x="{x}" y="34" width="54" height="30" rx="15" fill="none" stroke="{IRON}" stroke-width="7"/>']
b += [platform(572, 49, 1, 1.15)]
for i, pic in enumerate((platform(0, 0, 2, 1.15), free(0, 4, 1.15), lamp(0, 0, 1.15, False), stove(0, 24, .82), vane(0, -4, .8))):
    x = 66+i*122; b += [f'<rect x="{x-52}" y="104" width="104" height="94" rx="7" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/><g transform="translate({x} 150)">{pic}</g>']
for i, pic in enumerate((points(0, 4, .95), lamp(0, 0, .9), stove(0, 20, .58), north(0, 2, .8))):
    x = 86+i*150; b += [board(x-64, 226, 128, 66, f'<g transform="translate({x-26} 258)">{pic}</g>'), f'<path d="M{x+16} 260 l9 10 l17 -22" fill="none" stroke="{GREEN}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>']
save('play-still.svg', 620, 330, b, 'A chain between a smoking house and the number 1 is broken in the middle. Under it lie five scraps with a night: the number 2, free points, a dark lamp, a lit stove and a wind from the west. Under the scraps four signs all have a tick')
