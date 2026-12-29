"""The pictures of F1 7.7."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SKIN, WOOD, arrow, line, person, save, text

NIGHT, DARK, ROCK, ROCK2, LIT, MOON, SNOW = '#2f3a55', '#232b40', '#6d6577', '#544d60', '#ffd36b', '#f6efcf', '#f4f8fb'


def lamp(x, y, s=1.0, on=False, to=None, glow=True):
    """A lamp on a step; its foot is at (x, y). `to` is the place that the brass hand reaches, from the foot; without it the hand is folded."""
    g = f'<circle cx="0" cy="-25" r="30" fill="{LIT}" opacity=".2"/><circle cx="0" cy="-25" r="19" fill="{LIT}" opacity=".25"/>' if on and glow else ''
    g += f'<path d="M-6 0 H6 M0 0 V-14" stroke="{INK}" stroke-width="3.4" stroke-linecap="round"/><path d="M-8 -14 L-9.5 -33 H9.5 L8 -14 Z" fill="{LIT if on else "#5b5a57"}" stroke="{INK}" stroke-width="1.8"/><path d="M-12 -33 L0 -43 L12 -33 Z" fill="{INK}"/>'
    if on: g += '<path d="M0 -17 C-6 -22 -1 -25 0 -30 C2 -25 6 -22 0 -17 Z" fill="#e8762c"/>'
    g += f'<path d="M-9 -23 h-5 m0 -3 v6" stroke="{GOLD}" stroke-width="2.4" fill="none"/>'
    if to:
        a, b = to
        g += f'<path d="M9 -22 Q{a*.55:.1f} {-24:.1f} {a:.1f} {b:.1f}" stroke="{GOLD}" stroke-width="3" fill="none"/><path d="M{a-1:.1f} {b+4:.1f} L{a+5:.1f} {b-3:.1f} M{a:.1f} {b:.1f} l6 2 M{a:.1f} {b:.1f} l1 -6" stroke="{GOLD}" stroke-width="2.4" stroke-linecap="round"/>'
    else: g += f'<path d="M9 -20 q6 2 5 10" stroke="{GOLD}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})">{g}</g>'


def ixvern(x, y, s=1.0, look=1, plate=False):
    """The keeper of the lamps on his stool: thin and old, a cap, a brown coat, and one leg in plaster on a second stool."""
    g = ''.join(f'<path d="M{a} {b} H{a+w} M{a+4} {b} L{a+1} 0 M{a+w-4} {b} L{a+w-1} 0" stroke="{WOOD}" stroke-width="5" fill="none" stroke-linecap="round"/>' for a, b, w in ((-20, -40, 40), (62, -34, 26)))
    g += f'<path d="M4 -48 L30 -46 L30 -4 L38 -4" stroke="#4a4550" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M8 -50 L74 -43" stroke="{INK}" stroke-width="15" stroke-linecap="round"/><path d="M8 -50 L74 -43 L77 -55" stroke="#f7f5ee" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M-9 -44 L-8 -92 L8 -92 L11 -44 Z" fill="#7a5a3c" stroke="#7a5a3c" stroke-width="7" stroke-linejoin="round"/><circle cx="2" cy="-112" r="15" fill="{SKIN}"/>'
    g += f'<path d="M-13 -105 C-20 -108 -18 -120 -13 -121 Z" fill="#e9e6de" stroke="#bdb8aa" stroke-width=".8"/><path d="M-15 -119 C-15 -134 14 -135 17 -120 L25 -118 L-15 -118 Z" fill="#4a5560" stroke="{INK}" stroke-width="1"/><path d="M16 -112 l6 5 l-6 1" fill="{SKIN}" stroke="#b98a68" stroke-width="1"/>'
    g += f'<circle cx="6" cy="-113" r="1.7" fill="{INK}"/><circle cx="13" cy="-113" r="1.7" fill="{INK}"/><path d="M6 -103 q4 2.5 8 0" fill="none" stroke="{INK}" stroke-width="1.3" stroke-linecap="round"/>'
    g += f'<path d="M4 -86 L22 -64 L36 -66" stroke="{PAPER}" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M4 -86 L22 -64 L36 -66" stroke="#7a5a3c" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="38" cy="-66" r="4.4" fill="{SKIN}"/>'
    if plate: g += f'<path d="M30 -70 H62 Q58 -60 46 -60 Q34 -60 30 -70 Z" fill="#fff" stroke="{INK}" stroke-width="1.2"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def vernaxa(x, y, s=1.0, look=1, arm=None):
    """The guard of the train: short, a long green coat, a cap and a whistle."""
    g = person(('officer', dict(h=108, coat='#2f6b3e', hair='#8a4a2b')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M3 -74 Q9 -60 12 -52" fill="none" stroke="{PAPER}" stroke-width="1.4"/><rect x="9" y="-54" width="9" height="6" rx="2" fill="{GOLD}" stroke="{INK}" stroke-width=".7"/></g>'


def stairs(x, y, w, h, n, depth, c=ROCK, c2=ROCK2):
    """n steps that go up to the right from the foot (x, y); each step is w wide and h high."""
    d = f'M{x} {y}'+''.join(f' V{y-(k+1)*h:.1f} H{x+(k+1)*w:.1f}' for k in range(n))
    return f'<path d="{d} V{y+depth} H{x} Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'+''.join(line(x+k*w, y-k*h, x+k*w, y-(k+1)*h, c2, 3) for k in range(n))


def stars(p): return ''.join(f'<circle cx="{x}" cy="{y}" r="1.8" fill="{MOON}"/>' for x, y in p)


def cloud(x, y, s=1.0, c='#8d95a8', o=.95): return f'<path transform="translate({x} {y}) scale({s})" d="M-90 20 Q-112 -10 -74 -18 Q-66 -48 -30 -38 Q-8 -64 24 -40 Q62 -52 70 -20 Q106 -14 90 20 Z" fill="{c}" opacity="{o}"/>'


def mayor(x, y, s=1.0, look=1, arm=None):
    """Grovexa, the mayor: tall, a dark green gown, a silver chain."""
    g = person(('clara', dict(h=138, coat='#2f5d50', hair='#5a5550')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-11 -84 Q1 -58 13 -84" fill="none" stroke="#d9dde0" stroke-width="3.6"/><path d="M-11 -84 Q1 -58 13 -84" fill="none" stroke="{INK}" stroke-width=".7"/><circle cx="1" cy="-68" r="6" fill="#d9dde0" stroke="{INK}"/></g>'


def cutter(x, y, s=1.0, look=1, arm=None):
    """The ice cutter: old and broad, a white shawl, a grey coat, thick gloves."""
    g = person(('clara', dict(h=112, coat='#5f6f7d', hair='#e4e1d8')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-18 -72 Q0 -58 18 -72 L22 -58 Q0 -44 -22 -58 Z" fill="#c2410c" stroke="{INK}" stroke-width="1"/></g>'


def hand(x, y, s=1.0, look=1, turn=0):
    """A grey sleeve with a hand; one finger points. The tip of the finger is at (x, y)."""
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({s*look} {s})"><path d="M-96 -16 L-44 -13 L-44 15 L-96 20 Z" fill="#8d9096" stroke="{INK}" stroke-width="1.8"/><path d="M-46 -14 h9 v30 h-9 Z" fill="#a9acb2" stroke="{INK}" stroke-width="1.6"/><path d="M-37 -9 Q-22 -13 -14 -5 L-1 -3 Q3 0 -1 3 L-14 4 Q-12 12 -22 12 L-37 11 Z" fill="{SKIN}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/></g>'


def window(x, y, w, h, inside=()):
    """The small window of the clerk: a grille, a lamp with a green shade, a sill and a slot."""
    g = f'<rect x="{x-9}" y="{y-9}" width="{w+18}" height="{h+18}" rx="5" fill="#4a4450" stroke="{INK}" stroke-width="2"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#1e2a24"/>'
    g += f'<path d="M{x+w/2-w*.2} {y+h*.3} L{x+w*.12} {y+h} H{x+w*.88} L{x+w/2+w*.2} {y+h*.3} Z" fill="#cfe3a6" opacity=".55"/><path d="M{x+w/2} {y} V{y+h*.12}" stroke="{GOLD}" stroke-width="3"/><path d="M{x+w/2-w*.1} {y+h*.12} H{x+w/2+w*.1} L{x+w/2+w*.22} {y+h*.32} H{x+w/2-w*.22} Z" fill="{GREEN}" stroke="{INK}" stroke-width="1.8"/>'
    g += ''.join(inside)+''.join(line(x+w*k/6, y, x+w*k/6, y+h, '#9a948c', 2.4) for k in range(1, 6))+line(x, y+h/2, x+w, y+h/2, '#9a948c', 2.4)
    return g


# ---- 1: the roll
W, H = 760, 440
b = [f'<rect width="{W}" height="{H}" fill="#cfe3f1"/>', f'<path d="M0 0 H300 Q286 90 304 190 Q292 280 306 392 H0 Z" fill="{ROCK}" stroke="{INK}" stroke-width="2"/>', f'<path d="M34 20 L70 150 M250 24 L262 150 M20 260 L44 380" stroke="{ROCK2}" stroke-width="4" fill="none"/>', f'<path d="M0 388 Q180 374 380 388 T760 382 V440 H0 Z" fill="{SNOW}" stroke="#b9c9d4" stroke-width="2"/>']
b += [window(88, 96, 150, 116, (hand(154, 188, .62, 1, 4), hand(174, 194, .62, -1, -4)))]
b += [f'<rect x="80" y="18" width="166" height="60" rx="2" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>']+[line(94, v, u, v, '#8b8778', c) for v, u, c in ((32, 224, 4), (46, 150, 2), (57, 232, 1.4), (68, 232, 1.4))]
b += [f'<rect x="96" y="222" width="134" height="13" rx="3" fill="#1b1b1d" stroke="{INK}" stroke-width="1.6"/>']
# the roll comes out of the slot, runs to the ground and away through the snow
b += [f'<path d="M116 229 H212 L212 384 Q214 404 250 404 L680 404 Q716 404 716 386 L716 380 L734 380 L734 392 Q732 428 690 428 L206 428 Q116 430 116 384 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>']
b += [line(126, v, 196, v, '#a7a294', 1.6)+f'<path d="M200 {v-3} l3 4 l6 -8" stroke="{GREEN}" stroke-width="2.2" fill="none"/>' for v in range(248, 384, 13)]
b += [line(v, 411, v, 421, '#a7a294', 1.8) for v in range(232, 706, 11)]
b += [person('oliver', 268, 398, 1.06, -1, 60), person('alice', 338, 396, 1.06, -1), person('abel', 404, 394, 1.0, -1)]
b += [cutter(470, 392, 1.0, -1), mayor(548, 392, 1.0, -1), vernaxa(616, 392, 1.0, -1, 70), person(('clara', dict(h=112, coat='#a55a3a', hair='#6b5f57')), 680, 390, 1.0, -1)]
b += [f'<g transform="translate(526 300) rotate(24)"><rect x="-6" y="-6" width="62" height="12" fill="#a87446" stroke="{INK}" stroke-width="1.6"/><rect x="50" y="-8" width="14" height="16" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/></g>']
save('1-roll.svg', W, H, b, 'A small window with a grille and a green lamp in a wall of rock; two hands in grey sleeves lie behind it; a long roll of paper with a tick at each line hangs out of the slot and runs away through the snow; Oliver points at it, and Alice, the professor, the ice cutter, the mayor, Vernaxa and a man stand in a queue')

# ---- 2: the box of matches
W, H = 760, 430
b = [f'<rect width="{W}" height="{H}" fill="{DARK}"/>', f'<path d="M0 0 H560 Q540 150 566 330 H0 Z" fill="#4b4555" stroke="{INK}" stroke-width="2"/>', f'<path d="M560 0 Q540 150 566 330 H760 V0 Z" fill="{NIGHT}"/>', stars([(610, 40), (690, 90), (650, 150), (730, 30), (590, 110)]), f'<rect x="0" y="330" width="{W}" height="100" fill="#dfe6ee"/>']
b += [window(176, 30, 230, 168), '<path d="M200 232 L382 232 L470 330 L112 330 Z" fill="#cfe3a6" opacity=".3"/>', f'<rect x="190" y="212" width="202" height="22" rx="4" fill="#161618" stroke="{INK}" stroke-width="2"/>']
b += [f'<clipPath id="out"><rect x="150" y="224" width="300" height="120"/></clipPath><g clip-path="url(#out)">{hand(318, 276, 1.05, 1, 34)}</g>', f'<g transform="translate(312 264) rotate(6)"><rect x="0" y="0" width="58" height="34" rx="2" fill="#c9a25a" stroke="{INK}" stroke-width="1.8"/><rect x="20" y="0" width="18" height="34" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/><path d="M5 9 h10 M43 9 h10 M5 17 h10 M43 17 h10" stroke="{RED}" stroke-width="3"/></g>']
b += [person('alice', 452, 346, 1.3, -1, 40), person('oliver', 540, 350, 1.3, -1), lamp(690, 344, 1.5), person('abel', 90, 350, 1.2, 1)]
b += [line(66+i*15.7, 420, 66+i*15.7+(i*5 % 3)-1, 380-(i*3 % 4), '#c79a63', 4)+f'<circle cx="{66+i*15.7+(i*5 % 3)-1:.1f}" cy="{379-(i*3 % 4)}" r="4.4" fill="#17181d"/>' for i in range(41)]
b += [f'<path d="M50 396 H710 V424 H50 Z" fill="#c9a25a" stroke="{INK}" stroke-width="2"/>', line(60, 410, 700, 410, '#8a4a2a', 6)]
save('2-match.svg', W, H, b, 'Night in front of the small window; a hand in a grey sleeve pushes a new box of matches out through the slot, and Alice stretches out her hand for it; Oliver, the professor and a dark lamp stand beside her; in front, drawn large, an open box holds forty-one burnt matches')

# ---- 3: the way of the finger
W, H = 760, 420
b = [f'<rect width="{W}" height="{H}" fill="#fffdf7"/>']
b += [f'<g transform="rotate(-2 118 112)"><rect x="20" y="62" width="196" height="92" rx="3" fill="#fff7d8" stroke="{INK}" stroke-width="2"/></g>', text(118, 102, 'Lit 0', 32), hand(196, 128, .8, 1, -8)]
b += [f'<rect x="300" y="62" width="430" height="92" rx="3" fill="#e6f1fb" stroke="{INK}" stroke-width="2"/>', text(392, 116, 'Lit k', 32), text(490, 116, '→', 34), text(622, 116, 'Lit (k + 1)', 32)]
b += [arrow(206, 108, 326, 108, RED, 3.4), f'<path d="M640 134 C640 226 400 226 392 146" stroke="{BLUE}" stroke-width="4" fill="none"/>', f'<path d="M392 134 l-9 17 l17 1 Z" fill="{BLUE}"/>', text(516, 232, 'k = 0, 1, 2, 3, ...', 25, BLUE)]
b += [line(20, 372, 740, 372, INK, 3)]
for k in range(9):
    x = 58+k*76
    b += [lamp(x, 370, 1.35, True, (47, -26) if k < 8 else None), text(x, 402, str(k), 22)]
b += [text(728, 402, '...', 24), f'<path d="M90 158 Q62 214 58 290" stroke="{RED}" stroke-width="3" fill="none" stroke-dasharray="4 7"/>']
save('3-loop.svg', W, H, b, 'Two slips of paper: on the left one stands Lit 0, on the right one Lit k, an arrow, Lit k plus 1; a finger goes from the left slip to the right one, and from the end of the right slip a blue arrow goes back to its beginning, for k = 0, 1, 2, 3 and so on; below stands a row of burning lamps from 0 on, each with a brass hand on the next')

# ---- 4: all of them
W, H, w, h = 760, 520, 13.2, 10.1
N = 42
b = [f'<rect width="{W}" height="{H}" fill="#1c2438"/>', stars([(40, 50), (110, 130), (190, 40), (260, 170), (330, 70), (400, 130), (450, 30), (520, 90), (70, 230), (580, 30), (160, 260), (300, 20)])]
b += [stairs(150, 440, w, h, N, 90, '#4f4a5c', '#403b4c')]
b += [f'<path d="M206 440 L{150+N*w+60} {440-N*h+4}" stroke="#8d8a96" stroke-width="5"/>', f'<path d="M222 446 L{150+N*w+66} {440-N*h+14}" stroke="#6d6a78" stroke-width="3" stroke-dasharray="3 9"/>']
b += [lamp(150+k*w+6, 440-(k+1)*h, .42+.0*k, True) for k in range(N)]
# the cloud in two halves, and the plough between them
b += [cloud(262, 196, 1.25, '#aeb7c9', .96), cloud(196, 168, .8, '#8f9ab0', .96), cloud(640, 292, 1.2, '#aeb7c9', .96), cloud(716, 262, .9, '#8f9ab0', .96)]
px, py = 452, 244
b += [f'<path d="M{px-16} {py+26} C{px-70} {py+10} {px-120} {py-40} {px-92} {py-84} C{px-84} {py-40} {px-52} {py-20} {px-12} {py-8} Z" fill="{SNOW}" stroke="#a9b9cc" stroke-width="2"/>', f'<path d="M{px-8} {py+32} C{px+20} {py+60} {px+84} {py+58} {px+112} {py+22} C{px+78} {py+34} {px+46} {py+22} {px+20} {py+4} Z" fill="{SNOW}" stroke="#a9b9cc" stroke-width="2"/>']
b += [f'<g transform="translate({px} {py}) rotate(-37)"><rect x="2" y="-46" width="78" height="42" rx="5" fill="#b8452f" stroke="{INK}" stroke-width="2"/><rect x="42" y="-70" width="34" height="28" rx="3" fill="#8f3322" stroke="{INK}" stroke-width="2"/><rect x="48" y="-64" width="20" height="14" fill="{LIT}" stroke="{INK}" stroke-width="1.4"/><path d="M4 -52 Q-26 -30 -22 0 L4 0 Z" fill="#5d6a78" stroke="{INK}" stroke-width="2"/><circle cx="12" cy="-36" r="6" fill="{LIT}" stroke="{INK}" stroke-width="1.4"/><circle cx="27" cy="-36" r="6" fill="{LIT}" stroke="{INK}" stroke-width="1.4"/><circle cx="20" cy="0" r="7" fill="{INK}"/><circle cx="62" cy="0" r="7" fill="{INK}"/></g>']
b += [f'<path d="M0 438 Q200 430 420 440 T760 436 V520 H0 Z" fill="#cdd8e6" stroke="{INK}" stroke-width="1.6"/>', lamp(128, 446, 1.1, True)]


def seat(x, y, who, coat):
    """Somebody on a chair, seen from the side, who looks up."""
    return f'<path d="M{x-17} {y-68} V{y} M{x-17} {y-32} H{x+20} V{y}" stroke="{WOOD}" stroke-width="5" fill="none"/><clipPath id="s{x}"><rect x="{x-60}" y="{y-220}" width="130" height="{220-30}"/></clipPath><g clip-path="url(#s{x})">{who}</g><path d="M{x} {y-38} L{x+24} {y-38} L{x+24} {y-4} l8 0" stroke="{coat}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'


y = 506
b += [seat(222, y, person('oliver', 222, y+12, .84, 1), '#4a4a55'), seat(284, y, person('alice', 284, y+2, .84, 1), '#7a4a2b'), ixvern(362, y+2, .9, 1, False)]
b += [f'<path d="M392 {y-4} h34 q-4 8 -17 8 q-13 0 -17 -8 Z" fill="#fff" stroke="{INK}" stroke-width="1.2"/><ellipse cx="452" cy="{y+3}" rx="19" ry="5" fill="#e2b062" stroke="{INK}" stroke-width="1.2"/>']
b += [seat(506, y, person('abel', 506, y+16, .84, 1), '#3b3a36'), seat(572, y, mayor(572, y+16, .84, 1), '#2f5d50'), seat(640, y, cutter(640, y+4, .84, 1), '#6b5a48')]
save('4-all.svg', W, H, b, 'Night: a long staircase goes up from the left at the foot to the right at the top, and on each step a lamp burns; a red snow plough comes down beside it, snow flies up on both sides, and the cloud is cut into two halves; at the foot six people sit on chairs and look up, and a pancake lies in the snow')

# ---- the play
W, H = 720, 360
b = [f'<rect width="{W}" height="{H}" fill="#fffdf7"/>']
for i, (t, c) in enumerate((('0', 1), ('k → k + 1', 0), ('k → k + 2', 1))):
    x = 24+i*160
    b += [f'<rect x="{x}" y="{26 if c else 40}" width="146" height="58" rx="5" fill="{"#fff7d8" if c else "#fff"}" stroke="{RED if c else INK}" stroke-width="{3 if c else 1.6}"/>', text(x+73, (26 if c else 40)+37, t, 23)]
b += [window(560, 24, 124, 96), f'<rect x="536" y="130" width="172" height="44" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>', text(622, 160, '?', 27, RED)]
b += [stairs(20, 340, 56, 11, 12, 20, '#b9b0a4', '#8d8478')]+[lamp(20+k*56+28, 340-(k+1)*11, 1.0, k % 2 == 0) for k in range(12)]+[text(20+k*56+28, 351, str(k), 15) for k in range(12)]
save('play-still.svg', W, H, b, 'Three slips, two of them chosen: lamp 0, and from k to k plus 2; beside them the small window; below, a staircase on which the lamps 0, 2, 4, 6, 8 and 10 burn and the others are dark')
