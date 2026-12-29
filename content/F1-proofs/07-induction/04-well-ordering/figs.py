"""The pictures of F1 7.4."""
from kit import BLUE, GOLD, INK, PAPER, RED, SKIN, WOOD, cat, line, person, save, text

NIGHT, DARK, ROCK, ROCK2, LIT, MOON = '#2f3a55', '#232b40', '#6d6577', '#544d60', '#ffd36b', '#f6efcf'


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


def stairs(x, y, w, h, n, depth, c=ROCK, c2=ROCK2):
    """n steps that go up to the right from the foot (x, y); each step is w wide and h high."""
    d = f'M{x} {y}'+''.join(f' V{y-(k+1)*h:.1f} H{x+(k+1)*w:.1f}' for k in range(n))
    return f'<path d="{d} V{y+depth} H{x} Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'+''.join(line(x+k*w, y-k*h, x+k*w, y-(k+1)*h, c2, 3) for k in range(n))


def stars(p): return ''.join(f'<circle cx="{x}" cy="{y}" r="1.8" fill="{MOON}"/>' for x, y in p)


def cloud(x, y, s=1.0, c='#8d95a8', o=.95): return f'<path transform="translate({x} {y}) scale({s})" d="M-90 20 Q-112 -10 -74 -18 Q-66 -48 -30 -38 Q-8 -64 24 -40 Q62 -52 70 -20 Q106 -14 90 20 Z" fill="{c}" opacity="{o}"/>'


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


def mayor(x, y, s=1.0, look=1, arm=None):
    """Grovexa, the mayor: tall, a dark green gown, a silver chain."""
    g = person(('clara', dict(h=138, coat='#2f5d50', hair='#5a5550')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-11 -84 Q1 -58 13 -84" fill="none" stroke="#d9dde0" stroke-width="3.6"/><path d="M-11 -84 Q1 -58 13 -84" fill="none" stroke="{INK}" stroke-width=".7"/><circle cx="1" cy="-68" r="6" fill="#d9dde0" stroke="{INK}"/></g>'


def tube(x, y, s=1.0):
    """The speaking tube in the rock, with a whistle on a chain."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-46 0 H-14" stroke="{GOLD}" stroke-width="9"/><path d="M-16 -6 L6 -17 V17 L-16 6 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/><ellipse cx="6" cy="0" rx="5" ry="17" fill="#8a6a1c" stroke="{INK}" stroke-width="1.6"/><path d="M0 17 q4 14 10 16" stroke="{INK}" stroke-width="1.4" fill="none"/><rect x="7" y="31" width="13" height="7" rx="2" fill="#dfe3e4" stroke="{INK}"/></g>'


def flame(x, y, h):
    """A flame of height h on a wick at (x, y)."""
    w = h*.2
    return f'<path d="M{x} {y} C{x-w*1.7:.2f} {y-h*.3:.2f} {x-w*.5:.2f} {y-h*.6:.2f} {x} {y-h:.2f} C{x+w*.5:.2f} {y-h*.6:.2f} {x+w*1.7:.2f} {y-h*.3:.2f} {x} {y} Z" fill="#f0a02c" stroke="#c2410c" stroke-width="{min(1.6, h*.05):.2f}"/>'


# ---- 1: the mayor and the telescope
W, H, w, h = 760, 450, 21, 13
b = [f'<rect width="{W}" height="{H}" fill="{NIGHT}"/>', stars([(40, 40), (130, 90), (220, 36), (330, 70), (420, 30), (90, 170), (300, 150)]), stairs(290, 396, w, h, 23, 60)]
b += [lamp(290+k*w+12, 396-(k+1)*h, .56, k != 14) for k in range(23)]+[cloud(716, 62, 1.15), f'<rect x="0" y="396" width="290" height="54" fill="#dfe6ee" stroke="{INK}" stroke-width="1.4"/>']
b += [lamp(262, 398, 1.15, True), ixvern(110, 416, 1.05, -1), tube(32, 300, .95)]
b += [mayor(200, 420, 1.12, 1, 40), f'<g transform="translate(216 288) rotate(-27)"><rect x="0" y="-6" width="40" height="12" fill="#a87446" stroke="{INK}" stroke-width="1.6"/><rect x="40" y="-9" width="40" height="18" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/><rect x="78" y="-11" width="7" height="22" fill="#8a6a1c" stroke="{INK}" stroke-width="1.4"/></g>', line(296, 246, 582, 178, '#9fb0cf', 1.6, 'stroke-dasharray="3 8"')]
save('1-telescope.svg', W, H, b, 'Night at the foot of the cliff: the mayor with her silver chain looks through a telescope up the staircase, where one lamp among the burning ones is dark; Ixvern sits beside her with his leg in plaster at the speaking tube')

# ---- 2: the lowest dark one
W, H, w, h = 760, 430, 92, 44
b = [f'<rect width="{W}" height="{H}" fill="{DARK}"/>', stairs(16, 414, w, h, 8, 60), f'<rect x="0" y="414" width="{W}" height="16" fill="{ROCK2}"/>']
on = {0, 1, 2, 3, 4, 6}
at = lambda k: (16+k*w+34, 414-(k+1)*h)
for k in range(8):
    x, y = at(k)
    b += [lamp(x, y, 1.05, k in on, (80, -50) if k in on and k < 7 else None)]
x, y = at(5)
b += [f'<circle cx="{x}" cy="{y-24}" r="35" fill="none" stroke="{RED}" stroke-width="5"/>', text(x+4, y+34, 'k + 1', 24, '#fff'), text(at(4)[0]+4, at(4)[1]+34, 'k', 24, '#fff'), text(at(0)[0]+4, at(0)[1]+34, '0', 24, '#fff')]
save('2-culprit.svg', W, H, b, 'A staircase with eight lamps; the lamps on the steps 0 to k burn, the lamp on step k plus 1 is dark and has a red ring round it, and the brass hand of lamp k reaches its key; further up there is one more dark lamp')

# ---- 3: in the telescope
W, H = 760, 400
b = [f'<rect width="{W}" height="{H}" fill="#14161c"/>', '<clipPath id="eye"><circle cx="380" cy="200" r="184"/></clipPath>', f'<g clip-path="url(#eye)"><rect width="{W}" height="{H}" fill="{NIGHT}"/>{stars([(260, 70), (330, 110), (300, 160)])}{stairs(96, 400, 142, 76, 4, 60)}']
b += [lamp(196, 330, 2.0, True, (66, -40)), lamp(338, 254, 2.0, True, (66, -40)), lamp(480, 178, 2.0, True, (66, -40)), cat(334, 253, 1.7, '#17181d', -1), '</g>', f'<circle cx="380" cy="200" r="184" fill="none" stroke="{GOLD}" stroke-width="10"/>', f'<circle cx="380" cy="200" r="176" fill="none" stroke="{INK}" stroke-width="3"/>']
save('3-euclid.svg', W, H, b, 'The round picture in the telescope: three steps with lamps, and in front of the middle one sits a black cat, so that only the edge of the light is seen behind it')

# ---- 4: two ways down
W, H, w, h = 760, 300, 38, 27
b = [f'<rect width="{W}" height="{H}" fill="#fffdf7"/>', line(372, 24, 372, 276, '#d8d2c2', 2), stairs(24, 246, w, h, 8, 22, '#b9b0a4', '#8d8478'), line(12, 268, 350, 268, INK, 4)]
b += [text(24+k*w+w/2, 246-(k+1)*h+22, str(k+1), 18) for k in range(8)]+[text(8, 262, '0', 18, RED, 'start')]
b += [f'<path d="M{24+(k+1)*w+14} {246-(k+2)*h-6} q-2 -18 -20 -10 q-12 6 -13 {h+6}" stroke="{BLUE}" stroke-width="2.6" fill="none"/>' for k in range(7)]
for k, (x, t) in enumerate(((424, '1'), (490, '1/2'), (556, '1/4'), (614, '1/8'), (664, '1/16'), (708, ''))):
    b += [flame(x, 226, 180/2**k), line(x, 226, x, 238, INK, 3 if k < 4 else 2)]+([text(x, 262, t, 20)] if t else [])
b += [text(738, 262, '. . .', 22)]
save('4-down.svg', W, H, b, 'On the left a staircase with the steps 8 down to 1 and the ground 0, and arrows that go down one by one; on the right a row of flames, each half as high as the one before, with the heights 1, 1/2, 1/4, 1/8, 1/16 and so on')

# ---- the play, standing still
b = ['<rect width="420" height="260" fill="#fffdf7"/>', f'<path d="M112 70 Q90 150 100 226 Q210 250 320 226 Q330 150 308 70 Q210 92 112 70 Z" fill="#c9a66b" stroke="{INK}" stroke-width="2.4"/><path d="M112 70 Q210 48 308 70 Q210 92 112 70 Z" fill="#6b5030" stroke="{INK}" stroke-width="2.4"/>']
b += [f'<circle cx="{x}" cy="{y}" r="27" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'+text(x, y+8, t, 22) for x, y, t in ((150, 158, '11'), (210, 178, '8'), (270, 154, '20'))]+[text(210, 44, '?', 44, RED)]
save('play-still.svg', 420, 260, b, 'An open bag with three round tokens on it, with the numbers 11, 8 and 20, and a question mark above')
