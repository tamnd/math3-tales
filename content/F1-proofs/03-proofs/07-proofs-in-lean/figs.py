"""The pictures of F1 3.7. The numbers are the ones of sums.py."""
from kit import GOLD, INK, PAPER, RED, SKIN, WOOD, arrow, cat, line, person, save, text

SKY, FOG, ROCK, ROCK2, GRASS, LIT, DECK = '#e4ecef', '#f3f1ea', '#a08f7b', '#7f705e', '#9fae78', '#ffd36b', '#c99f66'
OAK, GREEN = '#6d5138', '#3f7d4e'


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


def sitting(who, x, y, s, look, arm, hip, legs, seat=0):
    """A person who sits: the legs are cut off at the hip and drawn forward; seat is the height of the seat, 0 = the floor."""
    down = f'M2 {-seat-5} H26 V-3 H33' if seat else 'M2 -5 H38 v-7'
    return f'<clipPath id="sit-{who}"><rect x="-70" y="{-hip-160}" width="140" height="160"/></clipPath><g transform="translate({x} {y}) scale({s*look} {s})"><g transform="translate(0 {hip-seat})"><g clip-path="url(#sit-{who})">{person(who, 0, 0, 1, 1, arm)}</g></g><path d="{down}" fill="none" stroke="{legs}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></g>'


def coach(x, y, s=1.0, lit=False):
    """The end of the last coach with its three steps on the right; (x, y) is the point on the rail under the left end."""
    g = f'<rect x="-10" y="-176" width="196" height="118" rx="8" fill="#2f6b3e" stroke="{INK}" stroke-width="2"/><path d="M-10 -176 Q88 -206 186 -176 Z" fill="#26402c" stroke="{INK}" stroke-width="2"/><path d="M-10 -92 H186" stroke="{GOLD}" stroke-width="3"/>'
    g += ''.join(f'<rect x="{k}" y="-156" width="40" height="44" rx="4" fill="{LIT if lit else "#cfe0ea"}" stroke="{INK}"/>' for k in (12, 70, 128))
    g += f'<rect x="-10" y="-58" width="196" height="10" fill="#3b3a36"/><circle cx="50" cy="-26" r="24" fill="#59636c" stroke="{INK}" stroke-width="3"/><circle cx="50" cy="-26" r="6" fill="{INK}"/>'
    g += ''.join(f'<rect x="{186+i*16}" y="{-58+i*18}" width="30" height="7" fill="{WOOD}" stroke="{INK}"/>' for i in range(3))
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def scribble(x, y, w, c=INK, k=1.6):
    """A line of writing that cannot be read."""
    n = max(2, int(w/7)); return f'<path d="M{x:.1f} {y:.1f} '+' '.join(f'q{w/n/2:.1f} {-5 if i % 3 else -8} {w/n:.1f} 0' for i in range(n))+f'" fill="none" stroke="{c}" stroke-width="{k}" stroke-linecap="round"/>'


def window(x, y, w, h, bars=5, stamp=None):
    """The small window: a green shade, two hands in grey sleeves, a grille and a slot. stamp = height of the stamp over the desk."""
    m, d = x+w/2, y+h-14
    g = f'<rect x="{x-9}" y="{y-9}" width="{w+18}" height="{h+34}" fill="{OAK}" stroke="{INK}" stroke-width="2"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#5d4c33"/>'
    g += f'<path d="M{m-w*.17} {y+32} L{x+8} {y+h} H{x+w-8} L{m+w*.17} {y+32} Z" fill="#ffe9a8" opacity=".8"/><path d="M{m} {y} V{y+10}" stroke="{INK}" stroke-width="3"/><path d="M{m-w*.12} {y+9} H{m+w*.12} L{m+w*.22} {y+34} H{m-w*.22} Z" fill="#2f7a55" stroke="{INK}" stroke-width="2"/>'
    g += f'<rect x="{x}" y="{d}" width="{w}" height="14" fill="#8a6242"/>'
    g += f'<path d="M{x} {d-10} L{m-20} {d-7}" stroke="#8b8f94" stroke-width="19"/><circle cx="{m-15}" cy="{d-7}" r="9" fill="{SKIN}"/>'
    if stamp is None: g += f'<path d="M{x+w} {d-10} L{m+20} {d-7}" stroke="#8b8f94" stroke-width="19"/><circle cx="{m+15}" cy="{d-7}" r="9" fill="{SKIN}"/>'
    else:
        u = d-stamp; g += f'<path d="M{x+w} {d-22} L{m+45} {u-16}" stroke="#8b8f94" stroke-width="19"/><path d="M{m+24} {u} h34 v-10 h-12 v-24 h-10 v24 h-12 Z" fill="{RED}" stroke="{INK}" stroke-width="2"/><circle cx="{m+41}" cy="{u-20}" r="9" fill="{SKIN}"/>'
    g += ''.join(line(x+w*(k+1)/(bars+1), y, x+w*(k+1)/(bars+1), y+h, '#22262b', 4) for k in range(bars))+line(x, y+h*.5, x+w, y+h*.5, '#22262b', 4)
    return g+f'<rect x="{m-w*.32}" y="{y+h+7}" width="{w*.64}" height="9" rx="4" fill="#14161a"/>'


def tick(x, y, s=1.0):
    """The clerk says yes."""
    return f'<path d="M{x-10*s} {y} l{8*s} {9*s} l{15*s} {-21*s}" fill="none" stroke="{GREEN}" stroke-width="{5.6*s}" stroke-linecap="round" stroke-linejoin="round"/>'



def lantern(x, y): return f'<circle cx="{x+8}" cy="{y+10}" r="46" fill="{LIT}" opacity=".28"/><rect x="{x}" y="{y}" width="16" height="21" rx="4" fill="{LIT}" stroke="{INK}" stroke-width="1.4"/><path d="M{x+2} {y} q6 -11 12 0" fill="none" stroke="{INK}" stroke-width="1.6"/>'


def nail(x, y, s=1.0, turn=0): return f'<path d="M-5 0 H5 M0 0 V26" transform="translate({x} {y}) rotate({turn}) scale({s})" stroke="{INK}" stroke-width="3.4" stroke-linecap="round" fill="none"/>'


# ---- 1: a quarter past eleven at the window
b = [f'<rect width="760" height="430" fill="{SKY}"/><path d="M0 48 Q180 34 380 46 T760 38 V74 Q560 66 380 78 T0 80 Z" fill="#ecd27a" opacity=".85"/>', f'<path d="M0 356 H760 V430 H0 Z" fill="{GRASS}"/>']
b += [f'<path d="M470 372 V96 Q540 60 620 76 Q700 62 760 84 V372 Z" fill="{ROCK}" stroke="{INK}" stroke-width="2"/><path d="M490 330 l40 8 M700 320 l40 6 M520 100 l46 -6 M690 104 l40 6" stroke="{ROCK2}" stroke-width="3" fill="none"/>', window(520, 124, 190, 124)]
b += [person('abel', 438, 392, 1.06, 1, -20), f'<path d="M560 262 H670 L664 300 Q650 322 600 322 H236 V276 H560 Z" fill="#fffdf4" stroke="{INK}" stroke-width="1.8"/>']
b += [scribble(272+i*92, 293, 46, INK, 1.8)+scribble(272+i*92, 311, 34, INK, 1.8)+(tick(334+i*92, 304, .7) if i > 0 else '') for i in range(4)]+[f'<circle cx="294" cy="299" r="30" fill="none" stroke="{RED}" stroke-width="3.4"/>']
b += [f'<ellipse cx="236" cy="299" rx="15" ry="26" fill="#efe6cf" stroke="{INK}" stroke-width="1.8"/><ellipse cx="236" cy="299" rx="7" ry="12" fill="none" stroke="{INK}" stroke-width="1.4"/>']
b += [ponver(74, 384, 1.12, 1, 8), person('oliver', 136, 392, 1.12, 1, 20), person('alice', 190, 396, 1.12, 1, 4), vernaxa(728, 394, 1.12, -1, 10), cat(560, 398, .8, INK, 1)]
save('1-roll.svg', 760, 430, b, 'A small window with a grille in the rock, and behind it two hands in grey sleeves under a green lampshade; a long roll of paper comes out of the slot, three parts of it have a tick, and the part next to the roll has a red ring; Ponver, Oliver, Alice, the professor, Vernaxa and the cat stand around it')

# ---- 2: Wednesday from the side
b = [f'<rect width="720" height="330" fill="{SKY}"/>', f'<path d="M0 330 V120 H84 L92 190 L80 330 Z" fill="{ROCK}" stroke="{INK}" stroke-width="1.6"/>']
P = ((46, 'n ≠ 2k'), (252, 'n = 2k + 1'), (408, 'n·n = 2(…) + 1'), (564, 'n·n ≠ 2m'))
b += [f'<path d="M{x} 118 V330" stroke="{WOOD}" stroke-width="11"/>' for x in (330, 486, 640)]
b += [f'<rect x="{x}" y="{100-(i % 2)*3}" width="150" height="34" rx="3" fill="{DECK if i else "#d6b07a"}" stroke="{INK}" stroke-width="1.6"/>'+text(x+75, 123-(i % 2)*3, s, 19) for i, (x, s) in enumerate(P)]
b += [f'<path d="M199 86 V146 H249 V86" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="6 5"/>', text(224, 74, '?', 40, RED), arrow(224, 214, 224, 156, INK, 3, 13)]
b += [f'<rect x="118" y="222" width="212" height="38" rx="3" fill="#e8c98f" stroke="{INK}" stroke-width="2"/>', line(224, 222, 224, 260, INK, 2), text(171, 248, '2k', 21), text(277, 248, '2k + 1', 21), nail(350, 228, 1.0)]
save('2-gap.svg', 720, 330, b, 'Four planks in a row: n is not 2k, n is 2k plus 1, n times n is 2 times something plus 1, n times n is not 2m. Between the first one and the second one there is a hole with a question mark. Under it lies a plank with two halves, 2k and 2k plus 1, and a nail beside it')

# ---- 3: under the needle, half past four
def under(x, y, w, s='', c=DECK, n=19):
    """A plank seen from below: its underside is a slanted face; (x, y) is the left end of the far edge."""
    return f'<path d="M{x} {y} H{x+w} l-14 40 H{x-14} Z" fill="{c}" stroke="{INK}" stroke-width="1.4"/>'+(text(x+w/2-7, y+27, s, n) if s else '')


b = ['<rect width="760" height="440" fill="#d5dde0"/><path d="M0 60 Q190 30 380 56 T760 44 V96 Q560 84 380 104 T0 98 Z" fill="#ecd27a" opacity=".8"/>']
b += [f'<path d="M0 440 V132 H112 L128 200 L108 290 L122 360 L112 440 Z" fill="{ROCK}" stroke="{INK}" stroke-width="1.8"/><path d="M16 200 l46 7 M30 290 l40 6" stroke="{ROCK2}" stroke-width="3" fill="none"/>']
b += [under(92, 132, 172, 'n ≠ 2k', '#d6b07a'), under(264, 132, 178, 'n = 2k + 1'), under(442, 132, 178), under(620, 132, 160), *(line(x, 172, x, 440, '#8a6a44', 10) for x in (560, 700))]
b += [f'<circle cx="258" cy="156" r="25" fill="#fffdf4" stroke="{RED}" stroke-width="3.4"/><circle cx="258" cy="156" r="6.5" fill="{INK}"/>']
b += [line(610, 130, 610, 22, '#8a6a44', 9), line(616, 24, 392, 24, '#8a6a44', 9), line(610, 66, 560, 26, '#8a6a44', 5), '<path d="M606 100 H616 M606 106 H616" stroke="#7d5a34" stroke-width="4"/><path d="M611 103 L470 30 H400 Q392 30 392 40 V230" fill="none" stroke="#7d5a34" stroke-width="3"/>']
b += [ponver(520, 130, .7, -1, -16), person('oliver', 306, 130, .74, 1, -20), f'<path d="M334 76 V204" stroke="{INK}" stroke-width="1.6"/><path d="M322 204 H346 L342 222 H326 Z" fill="#59636c" stroke="{INK}" stroke-width="1.4"/>', nail(334, 188, .8)]
b += [person('alice', 392, 330, 1.0, -1, 58), f'<path d="M392 220 L356 298 M392 220 L428 298" stroke="#7d5a34" stroke-width="2.4"/><path d="M350 296 H434 L424 344 H360 Z" fill="#b98a52" stroke="{INK}" stroke-width="1.6"/><path d="M354 310 H431 M357 325 H428" stroke="#7d5a34" stroke-width="2"/><rect x="346" y="291" width="92" height="9" rx="4" fill="#a4743f" stroke="{INK}" stroke-width="1.2"/>', lantern(430, 262)]
b += [f'<path d="M{x} {y} q26 -12 52 0 t52 0" fill="none" stroke="#8c989c" stroke-width="2.4"/>' for x, y in ((150, 232), (180, 390), (580, 236), (590, 300), (470, 392))]+[fog(760, 440, 404)]
save('3-nail.svg', 760, 440, b, 'Seen from under the bridge: Alice hangs in a coal basket on a rope that is tied to the mast of the crane, and holds one hand up to a round empty hole where two planks meet; Oliver lets down one nail in a coal shovel on a string, and Ponver looks on')

# ---- 4: Saturday night, nothing falls
b = [*gorge(760, 430, 262, 150, 470, '#2f3a55', True), '<circle cx="86" cy="62" r="26" fill="#f6efcf"/>']
b += [f'<circle cx="{(i*173+40) % 760}" cy="{(i*67+20) % 170}" r="{1.1+i % 3*.4}" fill="#f6efcf"/>' for i in range(24)]
b += [f'<path d="M{x} 280 L{x-24} 430 M{x} 280 L{x+24} 430 M{x-12} 352 H{x+12}" stroke="{OAK}" stroke-width="8"/>' for x in (200, 305, 410)]
b += ['<rect x="140" y="268" width="350" height="11" fill="#8a6a48"/>', *(f'<rect x="{144+i*8.7:.1f}" y="257" width="7.9" height="11" fill="#d9bd8c"/>' for i in range(40)), '<path d="M0 252 H760" stroke="#6b665c" stroke-width="4"/>']
b += [f'<path d="M{x} {y} q30 -16 60 0 t60 0 q18 -12 6 -20 q-12 -4 -12 8" fill="none" stroke="#aab3c4" stroke-width="2.4" stroke-linecap="round"/>' for x, y in ((170, 210), (230, 318), (190, 380), (330, 222), (350, 350), (60, 160))]
b += [coach(560, 252, .74, True), f'<path d="M460 262 L760 254 V430 H424 L440 382 L460 318 Z" fill="#4a4550" stroke="{INK}" stroke-width="1.6"/><path d="M458 262 L760 254 V270 L460 275 Z" fill="#3f4a40"/><path d="M424 430 L440 372 Q600 348 760 356 V430 Z" fill="#3f4a40" stroke="{INK}" stroke-width="1.4"/>']
b += [f'<path d="M474 396 l4 -26 h28 l4 26 Z" fill="#8f9ba3" stroke="{INK}" stroke-width="1.6"/>']
b += ['<g transform="translate(492 372)">'+ponver(0, 24, .92, -1, -16)+'</g>', '<path d="M468 306 Q492 290 516 308 L528 392 Q492 402 460 390 Z" fill="#a8604a" stroke="#3b3a36" stroke-width="1.6"/><path d="M466 326 H520 M463 350 H524 M461 374 H527" stroke="#e7c9a4" stroke-width="3"/>']
b += [sitting('oliver', 560, 404, .92, -1, -20, 40, '#4a4a55'), sitting('alice', 612, 408, .92, -1, -24, 35, '#7a4a2b'), cat(652, 408, .62, '#17161a', -1)]
save('4-wind.svg', 760, 430, b, 'Night on the far side of the gorge; the last coach stands on the rock with its lamps on, the wind goes through the trestles of the empty bridge, and all planks lie in their places; Ponver sits in a blanket at the edge, and Oliver, Alice and the cat sit beside him and listen')

# ---- the play, standing still
b = [f'<rect width="420" height="236" fill="{SKY}"/>']
for i, s in enumerate(('n ≠ 2k', 'n = 2k + 1', 'n·n = 2(…) + 1')): b += [f'<rect x="30" y="{16+i*74}" width="270" height="48" rx="4" fill="#fffdf4" stroke="{INK}" stroke-width="1.8"/>', text(165, 48+i*74, s, 25)]
b += [f'<circle cx="165" cy="77" r="9" fill="#5b5a57" stroke="{RED}" stroke-width="4"/>', nail(360, 60, 2.2), f'<path d="M322 84 Q250 92 184 79" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="6 5"/>']
b += [f'<circle cx="165" cy="151" r="6" fill="{GREEN}"/>', tick(352, 196, 1.5)]
save('play-still.svg', 420, 236, b, 'Three lines on slips, one under the other; between the first and the second there is a hole with a red ring, and a big nail beside it')
