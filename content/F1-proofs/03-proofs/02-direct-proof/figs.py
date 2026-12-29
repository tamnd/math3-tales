"""The pictures of F1 3.2. The piles and the tray are the ones of sums.py."""
from kit import GOLD, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text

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


def heap(x, y, w, rows, turn=0):
    """A heap of planks, seen from the side; (x, y) is the left end of its foot."""
    g = ''
    for r in range(rows):
        d = (r*37 % 11)-5
        g += f'<rect x="{x+d+r*1.5:.1f}" y="{y-(r+1)*8}" width="{w-r*3}" height="8" fill="{("#c99f66", "#bd9058", "#d6b07a")[r % 3]}" stroke="{INK}" stroke-width=".9"/>'
    return g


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



def pair(x, y, w=46, c=DECK, one=False):
    """Two planks side by side, or one alone, seen from above at an angle; (x, y) is the left end of the front edge."""
    return ''.join(f'<path d="M{x+j*7} {y-j*8} h{w} l6 -7 h{-w} Z" fill="{c}" stroke="{INK}" stroke-width="1"/>' for j in range(1 if one else 2))


# ---- 1: Tuesday morning, two planks are not mentioned
b = [f'<rect width="760" height="400" fill="{SKY}"/><path d="M0 214 H612 L604 300 L596 306 L588 400 H0 Z" fill="{ROCK}" stroke="{INK}" stroke-width="1.6"/><path d="M0 206 H612 V222 L604 316 H0 Z" fill="{GRASS}"/>']
b += [heap(300, 214, 96, 13)]
b += [f'<path d="M{652+i*30} 222 V400" stroke="#8a6a44" stroke-width="9"/>' for i in range(3)]+[line(648, 280, 716, 320, '#8a6a44', 6), f'<rect x="600" y="214" width="160" height="11" fill="{DECK}" stroke="{INK}"/>']
b += [fog(760, 400, 344)]
b += [pair(34+(i % 5)*62, 250+(i//5)*28) for i in range(15)]                        # fifteen pairs of Alice
b += [pair(388+(i % 4)*54, 250+(i//4)*28, 38) for i in range(11)]                   # eleven pairs of Oliver
b += [f'<rect x="118" y="104" width="13" height="122" fill="#d6b07a" stroke="{INK}" stroke-width="1.2" transform="rotate(4 124 226)"/>', person('alice', 146, 228, 1.08, 1, 8)]
b += [f'<rect x="446" y="196" width="112" height="11" fill="#d6b07a" stroke="{INK}" stroke-width="1.2"/><path d="M466 207 v18 M540 207 v18" stroke="{WOOD}" stroke-width="8"/>', sitting('oliver', 506, 228, 1.05, -1, -14, 34, '#4a4a55', 24)]
b += [ponver(692, 214, 1.02, -1, 40), cat(258, 224, .66)]
save('1-hidden.svg', 760, 400, b, 'On the grass at the edge of the gorge fifteen pairs of planks lie in front of Alice and eleven pairs in front of Oliver; Alice leans on a single plank and hides it, Oliver sits on one, and Ponver calls from the trestle')


# ---- 2: the pairs stay pairs, and the two that were alone are a pair
def bars(x, y, c, one=False): return ''.join(f'<rect x="{x+j*17}" y="{y}" width="13" height="70" rx="2" fill="{c}" stroke="{INK}" stroke-width="1.3"/>' for j in range(1 if one else 2))


OL, AL = '#7fa8cc', '#efc75e'
b = ['<rect width="740" height="350" fill="#fffdf7"/><rect x="8" y="8" width="338" height="150" rx="10" fill="#e3ebf2"/><rect x="394" y="8" width="338" height="150" rx="10" fill="#f7ecd0"/><rect x="8" y="196" width="724" height="146" rx="10" fill="#efe3cd"/>']
b += [bars(30+i*52, 28, OL) for i in range(3)]+[text(204, 72, '...', 26), bars(296, 28, OL, True), text(118, 140, '2 · k', 24), text(302, 140, '1', 24), text(240, 140, '+', 24)]
b += [bars(416+i*52, 28, AL) for i in range(4)]+[text(640, 72, '...', 26), bars(692, 28, AL, True), text(526, 140, '2 · m', 24), text(698, 140, '1', 24), text(640, 140, '+', 24)]
b += [bars(30+i*52, 212, OL) for i in range(3)]+[text(204, 256, '...', 26)]+[bars(294+i*52, 212, AL) for i in range(4)]+[text(522, 256, '...', 26)]
b += [f'<rect x="632" y="204" width="56" height="86" rx="8" fill="none" stroke="{RED}" stroke-width="2.6"/>', bars(644, 212, OL, True), bars(661, 212, AL, True)]
b += [text(118, 324, '2 · k', 24), text(240, 324, '+', 24), text(394, 324, '2 · m', 24), text(580, 324, '+', 24), text(660, 324, '2', 24)]
b += [f'<path d="M302 162 C310 190 560 176 640 198" fill="none" stroke="{RED}" stroke-width="2.4"/><path d="M698 162 C698 176 690 188 682 198" fill="none" stroke="{RED}" stroke-width="2.4"/>']
save('2-pairs.svg', 740, 350, b, 'Above on the left k pairs of blue planks and one alone, on the right m pairs of yellow planks and one alone; below all pairs side by side, and the blue one and the yellow one that were alone make one more pair')

# ---- 3: five rows of seven biscuits
b = ['<rect width="560" height="330" fill="#fffdf7"/>', f'<rect x="60" y="14" width="440" height="302" rx="16" fill="#c9d3d6" stroke="{INK}" stroke-width="2"/><rect x="72" y="26" width="416" height="278" rx="10" fill="#e8eef0" stroke="{INK}" stroke-width="1"/>']
b += [f'<rect x="{80+i*116}" y="{33+r*54}" width="106" height="46" rx="23" fill="#7fa8cc" opacity=".55"/>' for r in range(5) for i in range(3)]
b += [f'<rect x="431" y="{33+i*108}" width="46" height="100" rx="23" fill="#efc75e" opacity=".7"/>' for i in range(2)]+[f'<circle cx="454" cy="272" r="25" fill="none" stroke="{RED}" stroke-width="3"/>']
b += [f'<circle cx="{104+c*58}" cy="{56+r*54}" r="17" fill="#d9a15f" stroke="{INK}" stroke-width="1.2"/><path d="M{98+c*58} {52+r*54} h.1 M{109+c*58} {54+r*54} h.1 M{102+c*58} {62+r*54} h.1" stroke="#7a4a2b" stroke-width="3" stroke-linecap="round"/>' for r in range(5) for c in range(6)]
b += [f'<circle cx="454" cy="{56+r*54}" r="17" fill="#d9a15f" stroke="{INK}" stroke-width="1.2"/><path d="M448 {52+r*54} h.1 M459 {54+r*54} h.1 M452 {62+r*54} h.1" stroke="#7a4a2b" stroke-width="3" stroke-linecap="round"/>' for r in range(5)]
save('3-tray.svg', 560, 330, b, 'A tray with five rows of seven biscuits; in each row three pairs are marked blue, in the last column two pairs are marked yellow, and one biscuit has a red ring')

# ---- 4: Tuesday evening, the needle
b = ['<defs><linearGradient id="dusk" x2="0" y2="1"><stop offset="0" stop-color="#5c6484"/><stop offset="1" stop-color="#c39a8b"/></linearGradient></defs>', *gorge(760, 460, 330, 210, 690, 'url(#dusk)', True)]
b += [f'<path d="M430 460 L446 330 L440 250 L454 170 L450 96 H606 L602 180 L616 262 L608 340 L628 460 Z" fill="#6f6470" stroke="{INK}" stroke-width="1.8"/><path d="M470 130 l8 60 M520 150 l-6 90 M572 120 l6 70 M480 260 l10 80 M560 250 l-8 100" stroke="#564d59" stroke-width="3" fill="none"/>']
b += [f'<path d="M462 96 L496 66 H588 L598 96 Z" fill="#efe9da" stroke="{INK}" stroke-width="1.4"/>', *(line(462+i*9.71, 96, 496+i*6.57, 66, '#8b857a', .6) for i in range(1, 14)), *(line(462+34*t, 96-30*t, 598-10*t, 96-30*t, '#8b857a', .6) for t in (i*1.47/(i*.47+14) for i in range(1, 14)))]
b += [f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="#e9e4e6" opacity=".93"/>' for x, y, w, h in ((388, 84, 74, 26), (330, 66, 60, 24), (420, 122, 50, 18), (664, 88, 60, 24), (716, 62, 60, 26), (640, 126, 44, 16), (440, 30, 90, 20), (620, 24, 90, 18))]
b += [f'<path d="M{236+i*22} 330 V460" stroke="#8a6a44" stroke-width="8"/>' for i in range(3)]+[line(232, 380, 284, 410, '#8a6a44', 5), line(280, 340, 440, 420, '#8a6a44', 6), f'<rect x="196" y="322" width="250" height="11" fill="{DECK}" stroke="{INK}"/>']
b += [rails(0, 210, 322), coach(-96, 322, 1, True), person('oliver', 252, 322, .98, 1, 48), person('alice', 212, 322, .98, 1, 30), ponver(318, 322, .98, 1, 10), cat(372, 322, .62)]
b += [f'<circle cx="730" cy="314" r="22" fill="{LIT}" opacity=".22"/><circle cx="730" cy="314" r="10" fill="{LIT}" opacity=".45"/><circle cx="730" cy="314" r="4" fill="{LIT}"/>', fog(760, 460, 416, '#8d8796', .85)]
save('4-needle.svg', 760, 460, b, 'Evening at the gorge; the deck reaches a tall tower of rock, the clouds have opened, and on the flat top lies a square floor of pale stones; Oliver, Alice, Ponver and the cat look up, and on the far side burns a small lamp')

# ---- the play, standing still
b = ['<rect width="420" height="236" fill="#e4ecef"/>']
b += [f'<rect x="{24+i*44+j*16}" y="{24}" width="12" height="62" rx="2" fill="{OL}" stroke="{INK}"/>' for i in range(3) for j in range(2)]+[f'<rect x="{24+3*44}" y="24" width="12" height="62" rx="2" fill="{OL}" stroke="{INK}"/>', text(330, 66, '7', 32)]
b += [f'<rect x="{24+i*44+j*16}" y="{106}" width="12" height="62" rx="2" fill="{AL}" stroke="{INK}"/>' for i in range(4) for j in range(2)]+[f'<rect x="{24+4*44}" y="106" width="12" height="62" rx="2" fill="{AL}" stroke="{INK}"/>', text(330, 148, '9', 32)]
b += [line(296, 182, 364, 182, INK, 2), text(330, 218, '?', 32, RED), text(280, 148, '+', 28), arrow(96, 202, 220, 202, INK, 3, 12)]
save('play-still.svg', 420, 236, b, 'Two piles of planks laid in pairs, seven blue ones and nine yellow ones, each with one plank left over; below stands a question mark for the sum')
