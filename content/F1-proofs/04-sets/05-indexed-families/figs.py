"""The pictures of F1 4.5. Box n is as long as 1/n of the shelf, and the beads lie where sums.py has them."""
from kit import GOLD, INK, PAPER, RED, cat, person, save, text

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


def lamp(x, y, s=1.0):
    """A hand lamp that hangs from the point (x, y)."""
    return f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="26" r="44" fill="{LIT}" opacity=".28"/><path d="M-8 12 C-10 -4 10 -4 8 12" fill="none" stroke="{INK}" stroke-width="2.4"/><path d="M-9 12 H9 L12 38 H-12 Z" fill="{LIT}" stroke="{INK}" stroke-width="1.6"/><rect x="-13" y="37" width="26" height="6" fill="{INK}"/><rect x="-10" y="8" width="20" height="5" fill="{INK}"/></g>'


COLS = ['#d9c08f', '#c9d3b0', '#b9cfd6', '#dcb9a4', '#c8bcd8', '#e6d27a']


def bead(x, y, r=7, c='#2f7d4f'): return f'<circle cx="{x:.1f}" cy="{y}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="1.4"/><circle cx="{x-r*.3:.1f}" cy="{y-r*.35:.1f}" r="{r*.28:.1f}" fill="#fff"/>'


def nest(x, y, w, h, ns, sw=1.6):
    """The covers one inside the other, all of them pushed up to the wall at x."""
    return ''.join(f'<rect x="{x}" y="{y-h*(1-i/(len(ns)+1.5)):.1f}" width="{w/n:.1f}" height="{h*(1-i/(len(ns)+1.5)):.1f}" fill="{COLS[i % 6]}" stroke="{INK}" stroke-width="{sw}"/>' for i, n in enumerate(ns))


def paper(w, h):
    return f'<rect width="{w}" height="{h}" fill="#dfe3cf"/>'+''.join(f'<path d="M{x} 0 V{h}" stroke="#cdd3b8" stroke-width="7"/>' for x in range(20, w, 44))


# ---- 1: the shelf at six in the morning
b = [paper(760, 430), '<rect y="322" width="760" height="108" fill="#a5795a"/><path d="M0 356 H760 M0 392 H760" stroke="#8a6146" stroke-width="1.6"/>', f'<rect width="64" height="330" fill="#c9b48e" stroke="{INK}" stroke-width="2"/>']
b += [f'<rect x="600" y="36" width="116" height="122" fill="#33415c" stroke="{INK}" stroke-width="3"/><path d="M658 36 V158 M600 97 H716" stroke="{INK}" stroke-width="3"/><path d="M600 128 Q658 104 716 128 V158 H600 Z" fill="#e8a13a" opacity=".7"/>']
b += [f'<path d="M84 262 V286 M396 262 V286" stroke="{INK}" stroke-width="4"/><rect x="64" y="250" width="360" height="12" fill="#8a5a33" stroke="{INK}" stroke-width="1.8"/>', nest(64, 250, 350, 74, (2, 3, 4, 5, 7, 10, 15, 25))]
for i, d in enumerate((.94, .87, .8, .72, .66, .6, .54)): b.append(bead(64+350*d, 243-(i % 3 == 1)*3, 6.6-(i % 2), ['#2f7d4f', '#3f6fa8', RED, GOLD][i % 4]))
b += [f'<g transform="rotate(-7 200 120)">{f"""<rect x="64" y="96" width="350" height="46" fill="#d9c08f" stroke="{INK}" stroke-width="2"/>"""}{text(240, 128, "1", 26)}</g>', lamp(500, 190, 1.0)]
b += [f'<g transform="translate(486 372) rotate(-90) scale(-1 1)">{quonna(0, 0, 1.12, 1, 60)}</g>', loxenn(668, 398, 1.12, -1, 12, skates=True), person('oliver', 548, 330, .95, -1), person('alice', 594, 334, .95, -1), cat(92, 318, .74)]
b += [f'<path d="M612 316 h13 l-2 18 h-9 Z" fill="#dfeef2" stroke="{INK}" stroke-width="1.4"/><path d="M613.500 323 h10 l-1.200 10 h-7.600 Z" fill="#5a3a22"/>']
b += [f'<g transform="rotate(4 250 380)"><rect x="206" y="352" width="92" height="50" rx="3" fill="#fffdf7" stroke="{INK}" stroke-width="2"/><path d="M218 368 H286 M218 380 H270 M218 391 H282" stroke="#8b8476" stroke-width="3"/></g>']
save('1-shelf.svg', 760, 430, b, 'A small shelf low on a wall. Boxes without a bottom stand on it, each one shorter than the one before and all of them pushed up to the wall on the left, and glass beads lie to the right of them. The longest box with the number 1 has been lifted off. In front of the shelf Quonna lies on the floor, and Oliver, Alice and Loxenn with a tooth glass are looking on')

# ---- 2: the green bead in the boxes 1, 2 and 3
b = [f'<rect width="760" height="400" fill="#efe8d8"/><rect width="50" height="400" fill="#a5795a"/><path d="M50 0 V400" stroke="{INK}" stroke-width="3"/>']
X, WID = 50, 670
for i, n in enumerate(range(1, 8)):
    y = 26+i*39; on = n <= 3
    b.append(f'<rect x="{X}" y="{y}" width="{WID/n:.1f}" height="29" fill="{COLS[i % 6]}" stroke="{RED if on else INK}" stroke-width="{3.4 if on else 1.4}"/>'+text(X+WID/n-(46 if n == 3 else 20), y+21, str(n), 19))
x = X+.3*WID
b += [f'<path d="M{x} 14 V306" stroke="#2f7d4f" stroke-width="3" stroke-dasharray="7 6"/>', bead(x, 318, 11), f'<rect x="{X}" y="330" width="{WID}" height="16" fill="#e6d27a" stroke="{INK}" stroke-width="1.6"/>']
b += [f'<path d="M{X+WID*k/10:.1f} 330 v{16 if k in (0, 5, 10) else 9}" stroke="{INK}" stroke-width="1.6"/>' for k in range(11)]
b += [text(X+10, 374, '0', 19), text(x, 374, '3/10', 19, '#2f7d4f'), text(X+WID/4-14, 374, '1/4', 19), text(X+WID/3+16, 374, '1/3', 19), text(X+WID/2, 374, '1/2', 19), text(X+WID-6, 374, '1', 19)]
b += [f'<path d="M{X+WID/k:.1f} 330 v26" stroke="{INK}" stroke-width="2"/>' for k in (2, 3, 4)]
save('2-bead.svg', 760, 400, b, 'Seven bars that all begin at the wall on the left. The first is as long as the shelf, the second half as long, the third a third, and so on. A dashed line goes up from a green bead at three tenths. It meets the bars 1, 2 and 3, which have a red edge, and it passes to the right of bar 4 and of all the shorter ones')

# ---- 3: one box is enough
b = [paper(760, 380), '<rect y="296" width="760" height="84" fill="#a5795a"/>', f'<rect width="64" height="300" fill="#c9b48e" stroke="{INK}" stroke-width="2"/>', f'<rect x="64" y="176" width="300" height="78" fill="#e9eedb"/><path d="M84 262 V286 M344 262 V286" stroke="{INK}" stroke-width="4"/><rect x="64" y="250" width="300" height="12" fill="#8a5a33" stroke="{INK}" stroke-width="1.8"/>']
b += [cat(80, 252, .9, look=-1), f'<rect x="560" y="60" width="150" height="150" fill="#bfe0e8" stroke="{INK}" stroke-width="3"/><path d="M635 60 V210 M560 135 H710" stroke="{INK}" stroke-width="3"/><rect x="540" y="210" width="196" height="14" fill="#8a5a33" stroke="{INK}" stroke-width="1.6"/>']
b += [quonna(650, 312, 1.1, -1), text(690, 110, 'z', 26, '#6d675c'), text(708, 88, 'z', 20, '#6d675c'), person('alice', 246, 348, 1.0, 1, 20), person('oliver', 196, 348, 1.0, 1)]
b += [person(('dealer', dict(h=132, coat='#59636c')), 436, 352, 1.12, 1, 0)]
b += [f'<g transform="rotate(-4 420 262)"><rect x="330" y="238" width="216" height="46" fill="#d9c08f" stroke="{INK}" stroke-width="2"/><rect x="326" y="282" width="224" height="7" fill="#8a5a33" stroke="{INK}" stroke-width="1.4"/><path d="M382 238 V289 M494 238 V289" stroke="{RED}" stroke-width="3"/>{text(438, 270, "1", 26)}</g>']
save('3-one.svg', 760, 380, b, 'The shelf is empty except for the cat, which pushes its nose against the wall. The carter carries one long box with the number 1 and two strings round it. Alice and Oliver look on, and Quonna is sleeping at the window')

# ---- 4: the pieces from 1/n to 1
b = [f'<rect width="760" height="360" fill="#efe8d8"/><rect width="50" height="360" fill="#a5795a"/><path d="M50 0 V360" stroke="{INK}" stroke-width="3"/>']
for i, n in enumerate(range(2, 9)):
    y = 24+i*34; a = X+WID/n
    b.append(f'<path d="M{a:.1f} {y} H{X+WID}" stroke="{["#7a4f74", "#35557a", "#4d7c5a", "#a8742e", "#a5482f", "#5b6f8a", "#8a5a33"][i]}" stroke-width="7"/><circle cx="{a:.1f}" cy="{y}" r="6.5" fill="#efe8d8" stroke="{INK}" stroke-width="2.4"/><circle cx="{X+WID}" cy="{y}" r="6.5" fill="{INK}"/>'+text(a-24, y+6, f'1/{n}', 16))
b += [f'<path d="M{X+60} 262 l0 14 M{X+60} 283 l0 1" stroke="{INK}" stroke-width="4" stroke-linecap="round" stroke-dasharray="1 10"/>', f'<path d="M{X} 306 H{X+WID}" stroke="{GOLD}" stroke-width="12"/><circle cx="{X}" cy="306" r="8" fill="#efe8d8" stroke="{INK}" stroke-width="2.6"/><circle cx="{X+WID}" cy="306" r="8" fill="{INK}"/>', text(X+12, 342, '0', 19), text(X+WID-2, 342, '1', 19)]
save('4-grow.svg', 760, 360, b, 'Seven bars that all end at 1 on the right. On the left they begin at a half, a third, a quarter and so on up to an eighth, each with an open circle. Below them a golden bar goes from the wall to 1, and at the wall it has an open circle too')

# ---- the play, standing still
b = [f'<rect width="420" height="236" fill="#efe3cb"/><rect width="30" height="236" fill="#a5795a"/><path d="M30 0 V236" stroke="{INK}" stroke-width="2.4"/>']
for i, n in enumerate((1, 2, 3, 4, 6, 10)):
    t = 34+i*25; b.append(f'<rect x="30" y="{t}" width="{372/n:.1f}" height="{196-t}" fill="{COLS[i]}" stroke="{RED if n <= 3 else INK}" stroke-width="{3 if n <= 3 else 1.4}"/>'+(text(30+372/n-(28 if n == 3 else 14), t+17, str(n), 14) if i < 5 else ''))
b += [f'<rect x="30" y="196" width="378" height="10" fill="#8a5a33" stroke="{INK}" stroke-width="1.4"/><path d="M{30+.3*372:.1f} 20 V180" stroke="#2f7d4f" stroke-width="1.8" stroke-dasharray="4 4"/>', bead(30+.3*372, 188, 8), text(36, 226, '0', 14), text(402, 226, '1', 14)]
save('play-still.svg', 420, 236, b, 'Boxes one inside the other, all pushed up to the wall on the left. A green bead lies at three tenths of the shelf, in the boxes 1, 2 and 3')
