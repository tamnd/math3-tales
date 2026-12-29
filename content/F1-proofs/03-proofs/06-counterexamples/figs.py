"""The pictures of F1 3.6. The numbers are the ones of sums.py."""
from kit import GOLD, INK, PAPER, RED, WOOD, cat, line, person, save, text

SKY, FOG, ROCK, ROCK2, GRASS, LIT, DECK = '#e4ecef', '#f3f1ea', '#a08f7b', '#7f705e', '#9fae78', '#ffd36b', '#c99f66'


def ponver(x, y, s=1.0, look=1, arm=None):
    """The builder: broad, a sailcloth apron, a cap, and a pencil in his beard."""
    g = person(('boris', dict(h=138, coat='#5f7f8c', hair='#9a5a34', legs='#4a4a55')), 0, 0, 1, 1, arm)
    g += f'<path d="M-6 -94 L14 -94 L17 -28 L-9 -28 Z" fill="#eee3c6" stroke="{INK}" stroke-width=".9"/><path d="M-3 -58 H13 V-44 H-3 Z" fill="none" stroke="{INK}" stroke-width=".9"/>'
    g += f'<path d="M-17 -127 C-18 -144 12 -146 15 -129 L25 -126 L-17 -124 Z" fill="#6a4a33" stroke="{INK}" stroke-width="1"/><path d="M-3 -104 L17 -109" stroke="{GOLD}" stroke-width="3.4"/><path d="M17 -109 l4 -1" stroke="{INK}" stroke-width="2.4"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def vernaxa(x, y, s=1.0, look=1, arm=None):
    """The guard of the train: short, a long green coat, a cap and a whistle."""
    g = person(('officer', dict(h=108, coat='#2f6b3e', hair='#8a4a2b')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M3 -74 Q9 -60 12 -52" fill="none" stroke="{PAPER}" stroke-width="1.4"/><rect x="9" y="-54" width="9" height="6" rx="2" fill="{GOLD}" stroke="{INK}" stroke-width=".7"/></g>'


def gorge(w, h, top, edge, far, sky=SKY, night=False, steps=((0, 74), (34, 60), (30, 70), (38, 90))):
    """The gorge: the near side goes from 0 to edge, the far side begins at far; top is the height of the ground."""
    r1, r2, gr = ('#4a4550', '#393541', '#3f4a40') if night else (ROCK, ROCK2, GRASS)
    b = [f'<rect width="{w}" height="{h}" fill="{sky}"/>']
    b += [f'<path d="M{far} {top} L{w} {top-8} V{h} H{far-46} L{far-30} {top+120} L{far-10} {top+56} Z" fill="{r2}"/><path d="M{far-4} {top+3} L{w} {top-8} V{top+4} L{far} {top+9} Z" fill="{gr}"/>']
    x, y, d = edge, top, f'M0 {top} H{edge}'
    for a, k in steps: x -= a; y += k; d += f' L{x+a*.75 if a else x:.0f} {y-k:.0f} L{x:.0f} {y-k+6:.0f} L{x-3:.0f} {y:.0f}'
    b += [f'<path d="{d} L{x-4:.0f} {h} H0 Z" fill="{r1}" stroke="{INK}" stroke-width="1.6"/>', f'<path d="M0 {top} H{edge}" stroke="{gr}" stroke-width="9"/>']
    b += [f'<path d="M{k} {top+q} l{m} 7 M{k+14} {top+q+22} l{m+8} 5" stroke="{r2 if not night else INK}" stroke-width="2.4" fill="none" stroke-linecap="round"/>' for k, q, m in ((36, 40, 40), (120, 74, 52), (210, 36, 38), (60, 128, 46)) if k < edge-120]
    return b


def fog(w, h, y, c=FOG, o=.9): return ''.join(f'<path d="M-20 {y+k*20} Q{w*.12:.0f} {y+k*20-20} {w*.27:.0f} {y+k*20} T{w*.55:.0f} {y+k*20} T{w*.82:.0f} {y+k*20} T{w*1.1:.0f} {y+k*20} V{h} H-20 Z" fill="{c}" opacity="{o*(.36+.3*k):.2f}"/>' for k in range(3))


def rails(x1, x2, y): return f'<path d="M{x1} {y} H{x2}" stroke="#6b665c" stroke-width="5"/>'+''.join(line(x, y-4, x-5, y+8, '#7d5a34', 6) for x in range(int(x1)+8, int(x2)-10, 28))



# ---- 1: forty planks lie, seen from the side, and Oliver has the next one
b = [*gorge(760, 430, 316, 214, 640), '<path d="M0 60 Q180 48 380 58 T760 50 V74 Q560 66 380 76 T0 78 Z" fill="#ecd27a" opacity=".75"/>']
b += [f'<path d="M{x} 332 L{x-26} 430 M{x} 332 L{x+26} 430 M{x-14} 384 H{x+14}" stroke="{WOOD}" stroke-width="8"/>' for x in (268, 364, 460, 556)]
b += [f'<rect x="200" y="322" width="440" height="11" fill="#bd9058" stroke="{INK}" stroke-width="1.4"/>', fog(760, 430, 398)]
b += [f'<rect x="{216+i*9.6:.1f}" y="311" width="8.8" height="11" fill="{GOLD if i % 10 == 0 else DECK}" stroke="{INK}" stroke-width="1"/>' for i in range(40)]
b += [text(220.4+i*9.6, 354, str(i), 17) for i in (0, 10, 20, 30, 39)]
b += [f'<path d="M150 262 Q360 190 560 262" fill="none" stroke="{INK}" stroke-width="1.8"/>', person('oliver', 566, 311, 1.05, 1, 30)]
b += [f'<rect x="584" y="238" width="74" height="10" rx="2" fill="{DECK}" stroke="{INK}" stroke-width="1.4"/><rect x="650" y="246" width="26" height="20" rx="2" fill="#dfe3e4" stroke="{INK}" stroke-width="1.3"/>', text(663, 262, '40', 16)]
b += [f'<path d="M700 306 q-10 -26 4 -34 q6 -14 20 -6 q16 -4 16 12 q10 14 -4 28 Z" fill="#5f7f45" stroke="{INK}" stroke-width="1.2"/>', ponver(140, 312, 1.05, 1, 30), person('alice', 190, 312, 1.05, 1, 40)]
b += [f'<rect x="14" y="{300-i*11}" width="86" height="9" rx="2" fill="{DECK}" stroke="{INK}" stroke-width="1.2"/>' for i in range(6)]+[cat(118, 312, .72)]
save('1-forty.svg', 760, 430, b, 'The last span from the side; forty planks lie on it, numbered from 0 to 39, and Oliver stands on the last one with a rope round his middle and holds plank number 40 over the gap; Alice and Ponver stand on the near side beside a stack of six more planks, and there is a yellow stripe in the sky')

# ---- 2: number 40 has split
b = ['<rect width="720" height="500" fill="#e4ecef"/><g transform="translate(0 30)">', f'<path d="M0 118 H300 V142 H0 Z" fill="#bd9058" stroke="{INK}" stroke-width="1.6"/>']
b += [f'<rect x="{i*43-3}" y="100" width="41" height="19" fill="{DECK}" stroke="{INK}" stroke-width="1.5"/>' for i in range(7)]
b += [f'<path d="M{x} 142 L{x-60} 470 M{x} 142 L{x+44} 470" stroke="{WOOD}" stroke-width="13"/>' for x in (120,)]+[fog(720, 470, 408)]
b += [f'<path d="M0 86 H284 Q300 88 302 104 Q352 128 372 226" fill="none" stroke="{INK}" stroke-width="2.6"/>', person('oliver', 372, 330, 1.25, 1, 70)]
b += [f'<ellipse cx="372" cy="262" rx="19" ry="5" fill="none" stroke="{INK}" stroke-width="2.6"/>']
b += [f'<rect x="-55" y="-3.5" width="110" height="7" fill="{DECK}" stroke="{INK}" stroke-width="1.2" transform="translate({x} {y}) rotate({a})"/>' for x, y, a in ((520, 96, 14), (560, 150, -22), (500, 180, 40), (610, 214, 8), (540, 262, -38), (640, 300, 28), (500, 330, -12), (590, 372, 52), (450, 392, 20))]
b += [f'<g transform="translate(250 330) rotate(150)"><path d="M-20 -14 Q-26 20 0 24 Q26 20 20 -14 Z" fill="#8a6a4a" stroke="{INK}" stroke-width="1.6"/><path d="M-20 -14 H20" stroke="{RED}" stroke-width="4"/></g>']
b += [f'<path d="M{x} {y} l{u} {v}" stroke="{INK}" stroke-width="2.6"/>' for x, y, u, v in ((262, 366, 4, 13), (244, 372, -6, 12), (280, 380, 9, 10), (256, 398, 2, 14), (232, 396, -10, 9), (274, 410, -4, 13), (292, 404, 8, 11))]
b += [person('alice', 236, 100, .98, 1, 10), f'<rect x="390" y="178" width="32" height="22" rx="2" fill="#dfe3e4" stroke="{INK}" stroke-width="1.4"/>', text(406, 196, '40', 18), '</g>']
save('2-crack.svg', 720, 500, b, 'Oliver hangs on the rope under the end of the deck with the tin tag 40 in one hand; the plank has come apart into thin laths that fall beside him, the bag has turned over, and the nails fall into the fog; Alice stands at the edge above')

# ---- 3: the end of plank 40, fibre by fibre
b, u, X, Y = ['<rect width="640" height="440" fill="#fffdf7"/>'], 9, 120, 28
def dots(x, y, n, c, down=False): return f'<path d="M{x:.1f} {y:.1f} {"V" if down else "H"}{(y if down else x)+(n-1)*u+.1:.1f}" stroke="{c}" stroke-width="7.4" stroke-linecap="round" stroke-dasharray="0 {u}"/>'
b += [f'<rect x="{X-6}" y="{Y-6}" width="{41*u+3}" height="{41*u+3}" rx="4" fill="#f0dcb4" stroke="{INK}" stroke-width="2"/>']
b += [dots(X, Y+(j+1)*u, 40, '#b07a3c') for j in range(40)]+[dots(X+40*u, Y+u, 40, RED, True), dots(X, Y, 41, '#2d6f94')]
b += [text(X+178, Y+394, '40 · 40', 24, '#8a5a26'), text(X+418, Y+196, '40', 24, RED), text(X+418, Y+10, '41', 24, '#2d6f94')]
save('3-fibres.svg', 640, 440, b, 'The end of a plank with 1681 fibres; a brown square of 40 by 40 fibres, a red strip of 40 fibres at the right side and a blue strip of 41 fibres on top make a square of 41 by 41')

# ---- 4: the window in the rock
b = [*gorge(760, 430, 300, 150, 520, '#2f3a55', True), '<circle cx="250" cy="76" r="30" fill="#f6efcf"/>']
b += [f'<circle cx="{x}" cy="{y}" r="1.8" fill="#f6efcf"/>' for x, y in ((60, 50), (130, 110), (340, 40), (420, 96), (480, 38), (690, 44), (380, 150))]
b += [f'<path d="M{x} 316 L{x-24} 430 M{x} 316 L{x+24} 430" stroke="#6d5138" stroke-width="8"/>' for x in (220, 330, 440)]+[fog(760, 430, 392, '#aab3c4', .7)]
b += ['<rect x="140" y="306" width="392" height="10" fill="#8a6a48"/>', *(f'<rect x="{144+i*8.7:.1f}" y="296" width="7.9" height="10" fill="#d9bd8c"/>' for i in range(44))]
b += [f'<path d="M560 300 V150 Q600 110 670 128 Q730 120 760 140 V300 Z" fill="#4a4550" stroke="{INK}" stroke-width="2"/>']
b += [f'<rect x="604" y="176" width="104" height="82" rx="4" fill="#8f8777" stroke="{INK}" stroke-width="2"/><rect x="614" y="186" width="84" height="62" fill="#20242f"/>', *(line(x, 186, x, 248, '#8f8777', 3) for x in (628, 642, 670, 684))]
b += [f'<rect x="630" y="200" width="52" height="34" rx="2" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/><path d="M637 209 H675 M637 217 H669 M637 225 H673" stroke="{INK}" stroke-width="2"/><rect x="598" y="258" width="116" height="9" fill="#8f8777" stroke="{INK}" stroke-width="1.6"/>']
b += [f'<circle cx="566" cy="276" r="46" fill="{LIT}" opacity=".22"/><path d="M557 296 V266 H575 V296 Z M560 266 L566 256 L572 266" fill="{LIT}" stroke="{INK}" stroke-width="1.8"/><path d="M559 256 q7 -13 14 0" fill="none" stroke="{INK}" stroke-width="1.8"/>']
b += [cat(300, 296, .8)]
save('4-window.svg', 760, 430, b, 'Night; the bridge reaches from the near rock to the far one under the moon, and the cat sits on it; a lamp stands at the far end, and beside it there is a small shut window with a grille in the rock, with a card in it')

# ---- the play, standing still
b = ['<rect width="420" height="236" fill="#e4ecef"/>']
for x, on, w in ((112, True, 'n = 2k'), (308, False, 'n = 8k')): b += [f'<circle cx="{x}" cy="46" r="21" fill="{LIT if on else "#5b5a57"}" stroke="{INK}" stroke-width="2.4"/>', text(x, 100, w, 25)]
b += [f'<path d="M30 236 V178 H94 V236 Z M326 236 V178 H390 V236 Z" fill="{ROCK}" stroke="{INK}" stroke-width="1.6"/>']
b += [f'<rect x="56" y="{y}" width="150" height="7" fill="{DECK}" stroke="{INK}" stroke-width="1.3" transform="rotate({a} 56 {y})"/><rect x="214" y="{y}" width="150" height="7" fill="{DECK}" stroke="{INK}" stroke-width="1.3" transform="rotate({-a} 364 {y})"/>' for y, a in ((152, 13), (161, 17), (170, 22))]
b += [f'<circle cx="210" cy="148" r="25" fill="#fffdf4" stroke="{RED}" stroke-width="4"/>', text(210, 158, '12', 27, RED)]
save('play-still.svg', 420, 236, b, 'Two lamps, the first one lit and the second one dark; under them a plank has split at the number 12')
