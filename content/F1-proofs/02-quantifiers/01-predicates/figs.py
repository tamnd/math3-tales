"""The pictures of F1 2.1. The numbers on the doors are the ones of sums.py."""
from fractions import Fraction as F

from kit import GOLD, INK, PAPER, WOOD, cat, line, person, save, text

SKY, ROAD, STONE, LIT = '#e4ecef', '#cbbfa6', '#8d8a82', '#ffd36b'
WALLS = ['#e9cfae', '#d9b7a0', '#cfd5c0', '#e6d9b8', '#c9c4d4']
DOORS = ['#7a4a2b', '#2f6b5e', '#8f2f3f', '#35557a', '#a8742e', '#5a4a72']


def door(x, y, w, h, c, s=None, lit=False):
    """A door on hinges; (x, y) is the left end of its sill."""
    g = f'<rect x="{x-3}" y="{y-h-3}" width="{w+6}" height="{h+3}" fill="{PAPER}" stroke="{INK}"/><rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{LIT if lit else c}" stroke="{INK}"/>'
    g += ''.join(f'<rect x="{x-2}" y="{y-h*k-3:.1f}" width="6" height="6" fill="{INK}"/>' for k in (.82, .2))+f'<circle cx="{x+w-6}" cy="{y-h*.45:.1f}" r="2.6" fill="{GOLD}" stroke="{INK}" stroke-width=".6"/>'
    return g+(text(x+w/2, y-h*.62, s, 14 if w < 40 else 17 if len(s) > 2 else 20, INK if lit else PAPER) if s is not None else '')


def paper(x, y, turn=0):
    """A signed paper with lines of writing."""
    g = f'<g transform="translate({x} {y}) rotate({turn})"><rect x="-15" y="-20" width="30" height="40" fill="#fff" stroke="{INK}"/>'
    return g+''.join(line(-10, k, 10 if k < 6 else 2, k, '#8a8678', 1.6) for k in (-12, -5, 2, 9))+'<path d="M-9 15 q4 -5 7 0 t8 -1" fill="none" stroke="#1d4ed8" stroke-width="1.6"/></g>'


def kennax(x, y, s=1.0, look=1, arm=None):
    """The locksmith: a dark green dress, a leather apron, black hands and three files in the belt."""
    g = person(('clara', dict(h=130, coat='#31564f', hair='#26211f')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})">'+''.join(f'<path d="M{k} -62 l2 -18" stroke="#c9cdd2" stroke-width="2.6"/><path d="M{k} -62 l-1 8" stroke="{WOOD}" stroke-width="4"/>' for k in (-9, -4, 1))+f'<path d="M-15 -60 L15 -60" stroke="{INK}" stroke-width="3"/></g>'


def mayor(x, y, s=1.0, look=1, arm=None, lean=7):
    """The mayor: a wine red coat, a chain, and a pocket full of keys that pulls to one side."""
    g = person(('abel', dict(h=132, coat='#8f2f3f', hair='#7d5a3c')), 0, 0, 1, 1, arm)
    g += f'<path d="M-9 -94 Q1 -66 11 -94" fill="none" stroke="{GOLD}" stroke-width="3.4"/><circle cx="1" cy="-78" r="5" fill="{GOLD}" stroke="{INK}" stroke-width=".8"/>'
    if lean: g += f'<path d="M-26 -46 L-10 -46 L-7 -16 C-10 -8 -25 -8 -28 -16 Z" fill="#6f2230" stroke="{INK}"/>'+''.join(f'<path d="M{k} -46 v-7" stroke="{GOLD}" stroke-width="2.4"/><circle cx="{k}" cy="-56" r="3.4" fill="none" stroke="{GOLD}" stroke-width="2"/>' for k in (-24, -18, -12))
    return f'<g transform="translate({x} {y}) scale({s*look} {s}) rotate({-lean})">{g}</g>'


def vernaxa(x, y, s=1.0, look=1, arm=None):
    """The guard of the train: short, a long green coat, a cap and a whistle."""
    g = person(('officer', dict(h=108, coat='#2f6b3e', hair='#8a4a2b')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M3 -74 Q9 -60 12 -52" fill="none" stroke="{PAPER}" stroke-width="1.4"/><rect x="9" y="-54" width="9" height="6" rx="2" fill="{GOLD}" stroke="{INK}" stroke-width=".7"/></g>'


# ---- 1: the street
b = [f'<rect width="760" height="400" fill="{SKY}"/>', f'<path d="M0 300 H760 V400 H0 Z" fill="{ROAD}"/>']
b += ['<path d="M300 300 L296 78 C340 40 420 40 464 78 L460 300 Z" fill="#9b968c" stroke="#3b3a36"/>', '<path d="M322 300 V98 C350 70 410 70 438 98 V300 Z" fill="#4c453d" stroke="#3b3a36"/>']
b += [line(x, 300, x, 92, '#2c2824', 5) for x in (345, 368, 392, 415)]+[line(322, y, 438, y, '#2c2824', 6) for y in (150, 236)]+[f'<rect x="368" y="180" width="24" height="34" rx="4" fill="{GOLD}" stroke="{INK}"/><circle cx="380" cy="192" r="4" fill="{INK}"/><path d="M378 193 h4 l2 12 h-8 Z" fill="{INK}"/>']
b += [line(362, 300, 330, 400, '#6b6459', 5), line(398, 300, 430, 400, '#6b6459', 5)]+[line(360-k*32-6, 300+k*100, 400+k*32+6, 300+k*100, '#8a6a48', 5) for k in (.12, .3, .52, .78)]
n = 0
for x0, w, h, k in ((0, 150, 210, 0), (150, 146, 176, 1), (464, 146, 182, 2), (610, 150, 220, 3)):
    b += [f'<rect x="{x0}" y="{300-h}" width="{w}" height="{h}" fill="{WALLS[k]}" stroke="{INK}"/>', f'<path d="M{x0-6} {300-h} L{x0+w/2} {300-h-42} L{x0+w+6} {300-h} Z" fill="#b4533a" stroke="{INK}"/>']
    for r in range(2):
        for c in range(3): b.append(door(x0+14+c*(w-20)/3, 300-r*96, 30, 70, DOORS[(n*5+n//6) % 6])); n += 1
    b.append(f'<rect x="{x0+w/2-9}" y="{300-h-22}" width="18" height="16" fill="#9cc3d8" stroke="{INK}"/>')
b += [mayor(286, 384, 1.05, 1, 28), paper(346, 262, -8), kennax(478, 384, 1.08, -1, 28), paper(416, 268, 8)]
b += [person('oliver', 176, 388, 1.0, 1, -30), person('alice', 122, 390, 1.0, 1), vernaxa(604, 388, 1.0, -1), person('abel', 684, 390, .98, -1), cat(56, 392, .8, look=1)]
save('1-street.svg', 760, 400, b, 'A street in which every house has six doors and one small window; rails run to a high locked gate; the mayor, who leans to one side, and the locksmith hold up papers in front of each other, and Oliver, Alice, the guard, the professor and the cat look on')


# ---- 2: what goes into the hole
def oven(x, y): return f'<rect x="{x-26}" y="{y-40}" width="52" height="40" fill="#8a5a48" stroke="{INK}"/><path d="M{x-15} {y-8} V{y-22} C{x-15} {y-34} {x+15} {y-34} {x+15} {y-22} V{y-8} Z" fill="#2c2824"/><path d="M{x-9} {y-10} q4 -14 9 -4 q5 -12 9 4 Z" fill="#e88b3a"/>'
def hens(x, y): return f'<rect x="{x-24}" y="{y-28}" width="48" height="28" fill="{WOOD}" stroke="{INK}"/><path d="M{x-30} {y-27} L{x} {y-46} L{x+30} {y-27} Z" fill="#b4533a" stroke="{INK}"/><rect x="{x-8}" y="{y-20}" width="16" height="20" fill="#2c2824"/><circle cx="{x}" cy="{y-10}" r="6" fill="#fff"/><path d="M{x+5} {y-11} l6 2 l-6 2 Z" fill="{GOLD}"/>'
def piano(x, y): return f'<rect x="{x-28}" y="{y-44}" width="56" height="44" fill="#3a2a22" stroke="{INK}"/><rect x="{x-30}" y="{y-22}" width="60" height="8" fill="#fff" stroke="{INK}"/>'+''.join(line(k, y-22, k, y-17, INK, 3) for k in range(x-24, x+28, 8))
def diary(x, y): return f'<rect x="{x-18}" y="{y-42}" width="36" height="42" rx="3" fill="#be185d" stroke="{INK}"/><rect x="{x+6}" y="{y-28}" width="16" height="13" rx="2" fill="{GOLD}" stroke="{INK}"/><circle cx="{x+14}" cy="{y-22}" r="2" fill="{INK}"/>'
def jam(x, y): return f'<rect x="{x-24}" y="{y-46}" width="48" height="46" fill="#cfa777" stroke="{INK}"/>'+line(x, y-46, x, y, INK, 1.4)+f'<rect x="{x-17}" y="{y-34}" width="11" height="14" rx="2" fill="#c2410c" stroke="{INK}"/><rect x="{x+6}" y="{y-34}" width="11" height="14" rx="2" fill="#7c3aed" stroke="{INK}"/><circle cx="{x-4}" cy="{y-12}" r="2" fill="{INK}"/><circle cx="{x+4}" cy="{y-12}" r="2" fill="{INK}"/>'
def flap(x, y): return f'<rect x="{x-20}" y="{y-40}" width="40" height="40" fill="#35557a" stroke="{INK}"/><path d="M{x-11} {y-4} V{y-20} C{x-11} {y-32} {x+11} {y-32} {x+11} {y-20} V{y-4} Z" fill="{PAPER}" stroke="{INK}"/>'+cat(x, y-5, .34)
def cello(x, y): return f'<path d="M{x} {y} C{x-24} {y} {x-22} {y-22} {x-13} {y-26} C{x-18} {y-38} {x-8} {y-42} {x-4} {y-42} V{y-56} H{x+4} V{y-42} C{x+8} {y-42} {x+18} {y-38} {x+13} {y-26} C{x+22} {y-22} {x+24} {y} {x} {y} Z" fill="#26211f" stroke="{INK}"/><rect x="{x+8}" y="{y-20}" width="8" height="6" fill="{GOLD}"/>'
def painted(x, y): return f'<rect x="{x-24}" y="{y-54}" width="48" height="54" fill="#d9b7a0" stroke="{INK}"/><rect x="{x-12}" y="{y-44}" width="24" height="44" fill="#5b86b8"/><circle cx="{x+7}" cy="{y-20}" r="2.4" fill="{GOLD}"/><path d="M{x+16} {y-50} l12 -12" stroke="{WOOD}" stroke-width="4"/><path d="M{x+16} {y-50} l5 -5" stroke="#5b86b8" stroke-width="6"/>'


b = [f'<rect x="16" y="16" width="348" height="296" rx="16" fill="#eef3ea" stroke="{INK}" stroke-width="1.6"/>', f'<rect x="384" y="16" width="250" height="296" rx="16" fill="#e8eef3" stroke="{INK}" stroke-width="1.6"/>']
numbers = [1, 2, 4, 7, 9, 12, 13, 16, 19, 21, 22, 26, 27, 30, 34, 35, 38, 41, 44, 47, 50, 53, 58, 60]
assert len(numbers) == 24
for i, m in enumerate(numbers): b.append(door(34+40*(i % 8), 98+94*(i//8), 26, 66, DOORS[i*5 % 6], str(m)))
b.append('<ellipse cx="327" cy="252" rx="22" ry="46" fill="none" stroke="#c2410c" stroke-width="3" stroke-dasharray="7 6"/>')
for i, f in enumerate((oven, hens, piano, diary, jam, flap, cello, painted)): b.append(f(424+84*(i % 3), 92+94*(i//3)))
b.append(f'<g fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="4 5"><circle cx="694" cy="70" r="38"/><circle cx="694" cy="164" r="38"/><circle cx="694" cy="258" r="38"/></g>')
b += [f'<rect x="674" y="48" width="40" height="42" fill="#fff" stroke="{INK}"/><rect x="674" y="48" width="40" height="11" fill="#c2410c"/>', text(694, 82, '17', 20), '<path d="M672 160 H716 C716 184 672 184 672 160 Z" fill="#7d9bb5" stroke="#3b3a36"/><ellipse cx="694" cy="160" rx="22" ry="5" fill="#d98b3a" stroke="#3b3a36"/>', *(f'<path d="M{x} 150 q-5 -7 0 -13 t0 -12" fill="none" stroke="#8d8a82" stroke-width="2"/>' for x in (686, 696, 706)), text(694, 272, '7', 40)]
save('2-lists.svg', 752, 328, b, 'On the left twenty-four doors with numbers, and number 60 has a ring of dashes; in the middle an oven, a hen house, a piano, a diary, a cupboard, a cat flap, a cello case and a painted door; on the right a leaf of a calendar, a plate of soup and the number 7')

# ---- 3: the painted door
b = ['<rect width="620" height="330" fill="#d9b7a0"/>', '<rect y="286" width="620" height="44" fill="#cbbfa6"/>']
for r in range(12):
    for c in range(-1, 11): b.append(f'<rect x="{c*62+31*(r % 2)}" y="{r*24-2}" width="60" height="22" fill="none" stroke="#c69f86" stroke-width="1.4"/>')
b += ['<rect x="250" y="66" width="112" height="220" fill="#3e6697"/><rect x="258" y="74" width="96" height="212" fill="#5b86b8"/>', *(f'<rect x="{x}" y="{y}" width="34" height="{h}" fill="none" stroke="#3e6697" stroke-width="3"/>' for x in (268, 312) for y, h in ((88, 76), (182, 86)))]
b += ['<ellipse cx="345" cy="182" rx="5" ry="3" fill="#3e6697"/>', f'<circle cx="340" cy="176" r="6" fill="{GOLD}"/><circle cx="338" cy="174" r="2" fill="#fff"/>', '<path d="M262 286 v8 M288 286 v13 M330 286 v6" stroke="#5b86b8" stroke-width="3.4" stroke-linecap="round"/>']
b += [line(258+k*3, 76, 262+k*3, 282, '#6d97c7', 1) for k in range(0, 32, 5)]
b += [person('oliver', 392, 316, 1.25, -1, 26), person('alice', 480, 318, 1.2, -1), kennax(146, 316, 1.25, 1, -50), f'<path d="M536 318 l4 -30 h34 l4 30 Z" fill="#8d8a82" stroke="{INK}"/><ellipse cx="557" cy="289" rx="17" ry="4.6" fill="#5b86b8" stroke="{INK}"/><path d="M563 286 l16 -40" stroke="{WOOD}" stroke-width="5" stroke-linecap="round"/>']
save('3-painted.svg', 620, 330, b, 'Oliver reaches for the handle of a blue door on a brick wall; the bricks show through the paint and drops run down from it; Alice and the locksmith look on, and a pot of the same blue paint stands on the ground')


# ---- 4: three streets of numbers
def num(q):
    q = F(q)
    if q.denominator == 1: return str(q).replace('-', '−')
    m = abs(q); w = m.numerator//m.denominator
    return ('−' if q < 0 else '')+(str(w) if w else '')+'½'


b = []
rows = [[F(i) for i in range(9)], [F(i) for i in range(-4, 5)], [F(i, 2) for i in range(-4, 5)]]
for r, who in enumerate(rows):
    y = 100+r*104
    b += [f'<rect x="20" y="{y-84}" width="580" height="88" fill="{WALLS[(3, 2, 4)[r]]}" stroke="{INK}"/>', f'<rect x="20" y="{y+2}" width="580" height="7" fill="{STONE}"/>']
    for i, q in enumerate(who): b.append(door(36+i*63, y, 42, 70, '#7a4a2b', num(q), 2*q == 1))
assert sum(2*q == 1 for who in rows for q in who) == 1
save('4-numbers.svg', 620, 330, b, 'Three rows of nine doors: 0 to 8, minus 4 to 4, and minus 2 to 2 in steps of one half; only the door with one half in the third row is bright')

# ---- the play, standing still
b = ['<rect width="420" height="170" fill="#e9e2d0"/><rect y="136" width="420" height="34" fill="#b9b1a0"/>']
for i in range(8): b.append(door(11+i*51, 136, 42, 98, '#7a4a2b' if i-3 not in (-2, 2) else GOLD, num(i-3), i-3 in (-2, 2)))
save('play-still.svg', 420, 170, b, 'Eight doors with the numbers minus 3 to 4, and the doors of minus 2 and 2 are bright')
