"""The pictures of F1 8.6. The digits and the notches come from sums.py."""

from kit import BLUE, GOLD, INK, PAPER, RED, SOFT, WOOD, cat, line, person, save, text
from sums import LEFT, NOTCHES, RIGHT, ROW, digits, value
from sums import STONES as TOTAL

NIGHT, LIT, MOON, CLAY, MOSS = '#2f3a55', '#ffd36b', '#f6efcf', '#b98a5e', '#7f9a5c'
GREYS = ['#8d8a8c', '#9a9698', '#a29ea0', '#94908f']
MASON = ('clara', dict(coat='#8a8f96', hair='#c9c6bd', h=128))
JEXVER = ('oliver', dict(h=142, coat='#b7a98a', hair='#d8c48a'))
VERNAXA = ('officer', dict(h=108, coat='#2f6b3e', hair='#8a4a2b'))


def stone(x, y, w, h, c='#c3bfb4', sw=1.4): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2.5" fill="{c}" stroke="{INK}" stroke-width="{sw}"/>'


def rock(x, y, w, h, c): return f'<path d="M{x} {y} L{x+6} {y-h*.5} L{x+20} {y-h*.86} L{x+w*.5} {y-h} L{x+w} {y-h*.9} V{y} Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'


def trowel(x, y, s=1.0, c=INK):
    """The sign for eleven; (x, y) is its middle."""
    return f'<g transform="translate({x} {y}) scale({s}) rotate(48)"><path d="M0 19 L-9.5 0 Q0 -4 9.5 0 Z" fill="{c}"/><path d="M0 -2 V-7" stroke="{c}" stroke-width="2.6"/><path d="M0 -9 V-17" stroke="{c}" stroke-width="6" stroke-linecap="round"/></g>'


def hammer(x, y, s=1.0, c=INK): return f'<g transform="translate({x} {y}) scale({s})"><path d="M-10 -13 H7 L12 -8 V-5 H-10 Z" fill="{c}"/><path d="M0 -5 V14" stroke="{c}" stroke-width="4" stroke-linecap="round"/></g>'


def number(x, y, ds, size, c, gap):
    """Digits side by side, centred at x; 10 is a hammer and 11 is a trowel."""
    g, x0 = '', x-gap*(len(ds)-1)/2
    for k, d in enumerate(ds):
        X = x0+k*gap
        g += trowel(X+4*(len(ds) > 1), y-size*.36, size/36, c) if d == 11 else hammer(X, y-size*.36, size/30, c) if d == 10 else text(X, y, str(d), size, c, 'middle')
    return g


def sitting(who, x, y, s, look, arm, hip, legs, key, seat=0):
    """A person who sits: the legs are cut off at the hip and drawn forward; seat is the height of the seat, 0 = the floor."""
    down = f'M2 {-seat-5} H26 V-3 H33' if seat else 'M2 -5 H38 v-7'
    return f'<clipPath id="sit-{key}"><rect x="-70" y="{-hip-160}" width="140" height="160"/></clipPath><g transform="translate({x} {y}) scale({s*look} {s})"><g transform="translate(0 {hip-seat})"><g clip-path="url(#sit-{key})">{person(who, 0, 0, 1, 1, arm)}</g></g><path d="{down}" fill="none" stroke="{legs}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></g>'


# 1. the two books
W, H = 760, 470
b = [f'<rect width="{W}" height="{H}" fill="#cdb48d"/>'+''.join(line(0, y, W, y+3, '#b99c70', 2) for y in (90, 214, 338, 446))]
ITEMS = [('cart', 47), ('row', ROW), ('left', LEFT), ('right', RIGHT), ('wall', TOTAL)]


def small_wall(x, y, part):
    """A wall with its gate, seen from far away: the named part is dark."""
    on, off = '#7a6a55', '#e4ddcd'
    g = ''
    for r in range(4):
        for side, x0, m in (('left', x-54, 7), ('right', x+14, 5)):
            g += f'<rect x="{x0}" y="{y+12-r*8}" width="{m*6.4:.1f}" height="7" fill="{on if part in (side, "wall") or part == "row" and r == 1 else off}" stroke="{INK}" stroke-width=".8"/>'
    return g+f'<path d="M{x-7} {y+19} V{y-18} H{x+12} V{y+19}" fill="none" stroke="{INK}" stroke-width="2.2"/>'


def cart(x, y): return f'<rect x="{x-26}" y="{y-8}" width="50" height="16" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/>'+''.join(stone(x-22+k*11, y-17-(k % 2), 11, 9, '#e4ddcd', 1) for k in range(4))+f'<circle cx="{x-10}" cy="{y+11}" r="8" fill="{PAPER}" stroke="{INK}" stroke-width="2"/><circle cx="{x+13}" cy="{y+11}" r="8" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'+line(x+24, y+2, x+42, y-3, INK, 2.4)


for x, w, base, cover, ink, d in ((28, 364, 12, '#5c4632', '#4b3a26', 13), (428, 304, 10, '#8c4a3a', BLUE, 6)):
    b.append(f'<rect x="{x-d}" y="30" width="{w+2*d}" height="412" rx="7" fill="{cover}" stroke="{INK}" stroke-width="2"/>'+''.join(f'<rect x="{x-d+4+k*3}" y="{36+k}" width="{w+2*d-8-6*k}" height="{398-2*k}" rx="4" fill="#efe6d0" stroke="{SOFT}" stroke-width=".8"/>' for k in range(3 if base == 12 else 1))+f'<rect x="{x}" y="40" width="{w}" height="388" rx="4" fill="#fdf8ea" stroke="{SOFT}" stroke-width="1"/>')
    for k, (what, n) in enumerate(ITEMS):
        y = 84+k*74+(10 if k == 4 else 0)
        b.append((cart(x+80, y) if what == 'cart' else small_wall(x+80, y, what))+number(x+w-96, y+15, digits(n, base), 40, RED if k == 4 else ink, 30))
        if k < 4: b.append(line(x+20, y+37, x+w-20, y+37, '#d9cfb8' if k < 3 else INK, 1.2 if k < 3 else 2.4))
save('1-books.svg', W, H, b, 'Two open books. For the load of the cart the thick one has a 3 and a small trowel, the thin one 47; for a row 21 and 25; for the left side 12 and 14; for the right side a trowel and 11; for the new wall 148 and 200')

# 2. the row on the old wall
W, H = 760, 330
b = [f'<rect width="{W}" height="{H}" fill="#dfe6df"/><rect y="282" width="{W}" height="48" fill="#b9c49a"/>']
for r in range(6):
    b.append(''.join(stone(k*112-56*(r % 2)-8, 42*r+30, 112, 42, ['#b9b4a8', '#c4bfb3', '#aeaa9f', '#bdb7aa'][(r*3+k) % 4], 1.6) for k in range(7)))
b.append('<path d="M0 0 H760 V30 H640 L560 24 L470 32 L330 22 L210 30 L90 20 L0 28 Z" fill="#dfe6df"/>')
b.append(stone(664, 20, 60, 262, '#a9a498', 2)+''.join(line(664, 20+k*52, 724, 20+k*52, INK, 1.4) for k in range(1, 5))+stone(652, 6, 108, 18, '#98938a', 2)+''.join(line(x, 34, x, 282, WOOD, 7) for x in (738, 754)))
b.append(f'<rect x="20" y="92" width="626" height="94" rx="6" fill="#cfcabd" stroke="{SOFT}" stroke-width="1"/>')
X = [52+k*51 for k in range(12)]
for k, d in enumerate(NOTCHES):
    b.append(line(X[k]+1.6, 104, X[k]+1.6, 178 if d else 130, '#f5f1e6', 9)+line(X[k], 104, X[k], 178 if d else 130, '#33302b', 8))
b.append(f'<path d="M34 190 q40 10 90 4 t120 3 t130 -2 t130 3 t136 -4 v20 q-60 10 -140 4 t-150 4 t-150 -4 t-166 2 Z" fill="{MOSS}" opacity=".75"/><rect x="24" y="233" width="618" height="27" rx="6" fill="{PAPER}" opacity=".93"/>')
for k, d in enumerate(NOTCHES): b.append(text(X[k], 252, str(2**(11-k)), 17, INK if d else '#8a8475', 'middle', 'font-weight="700"' if d else ''))
for p in range(4):
    x, m = X[11-p], 2**p; c = min(m, 4)
    b.append(f'<rect x="{x-20}" y="190" width="40" height="26" rx="8" fill="#cfcabd"/>'+''.join(f'<circle cx="{x-(c-1)*4.5+(i % 4)*9:.1f}" cy="{198+(i//4)*10+(5 if m < 8 else 0)}" r="3.1" fill="#33302b"/>' for i in range(m)))
b.append(text(333, 312, f'{" + ".join(str(2**(11-k)) for k, d in enumerate(NOTCHES) if d)} = {value(NOTCHES, 2)}', 22, RED, 'middle'))
save('2-notches.svg', W, H, b, f'Twelve notches in a row on the old wall: {", ".join("long" if d else "short" for d in NOTCHES)}. The gate is on the right. Under the last four notches there are eight, four, two and one dots. The place values go from 2048 on the left to 1 on the right, and the long notches make {value(NOTCHES, 2)}')

# 3. the bench
W, H, G = 760, 390, 218
b = [f'<rect width="{W}" height="{H}" fill="{NIGHT}"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="1.7" fill="{MOON}"/>' for x, y in ((30, 60), (96, 24), (190, 34), (262, 14), (470, 22), (520, 48), (720, 30), (604, 16)))+f'<circle cx="146" cy="44" r="24" fill="{MOON}"/><rect y="{G}" width="{W}" height="{H-G}" fill="#56665a"/>']
wall = ''
wall += ''.join(stone(k*24-10*(r % 2), G-17*(r+1), 24, 17, GREYS[(r+k) % 4], 1) for r in range(9) for k in range(3))
for x0, m in ((62, 7), (452, 5)): wall += ''.join(stone(x0+k*36, G-17*(r+1), 36, 17, GREYS[(k+r*2) % 4], 1.1) for r in range(9) for k in range(m))
wall += rock(632, G, 140, 184, '#6d6577')
b.append(wall)
# the gate stands open: two posts, a lintel, and the leaf turned towards us
b.append(''.join(stone(x, G-24*(k+1), 28, 24, GREYS[k % 4], 1.2) for x in (314, 424) for k in range(7))+stone(304, G-186, 158, 18, '#7f7b78')+f'<path d="M342 {G} V{G-168} H424 V{G} Z" fill="#3b4a6b"/><path d="M342 {G} L352 {G-26} H414 L424 {G} Z" fill="#56665a"/>')
b.append(f'<path d="M342 {G-164} L302 {G-150} V{G+22} L342 {G-2} Z" fill="none" stroke="{WOOD}" stroke-width="5" stroke-linejoin="round"/>'+''.join(line(342-d, G-164+d*.35, 342-d, G-2+d*.6, WOOD, 3.4) for d in (10, 20, 30))+line(342, G-120, 302, G-104, WOOD, 4)+line(342, G-44, 302, G-24, WOOD, 4))
# frost
b.append(''.join(f'<path d="M{x} {y} l-3 -7 M{x} {y} v-9 M{x} {y} l3 -7" stroke="#dfe8ee" stroke-width="1.1" stroke-linecap="round" opacity=".8"/>' for k in range(74) for x, y in [((k*97+31) % 756, G+12+(k*53) % 112)]))
b.append(''.join(line(x0+2, G-153, x0+w-2, G-153, '#eef3f6', 3) for x0, w in ((0, 62), (62, 252), (452, 180))))
# track and train
b.append(''.join(f'<rect x="{x}" y="354" width="12" height="26" fill="#4a3a2c"/>' for x in range(4, 760, 30))+line(0, 356, W, 356, '#a9b0b8', 4)+line(0, 374, W, 374, '#a9b0b8', 5))
b.append(f'<rect x="642" y="176" width="140" height="158" rx="8" fill="#2f6b3e" stroke="{INK}" stroke-width="2"/><path d="M632 178 Q700 150 790 156 V178 Z" fill="#26402c" stroke="{INK}" stroke-width="2"/><rect x="664" y="200" width="64" height="58" rx="4" fill="{LIT}" stroke="{INK}" stroke-width="2"/>'+line(642, 282, 760, 282, GOLD, 3)+f'<circle cx="686" cy="346" r="24" fill="#59636c" stroke="{INK}" stroke-width="3"/><circle cx="686" cy="346" r="6" fill="{INK}"/>')
b.append(f'<path d="M708 224 q15 2 10 15 t-10 8" fill="none" stroke="{INK}" stroke-width="5"/><path d="M687 217 H705 L704 225 Q715 240 707 257 H685 Q677 240 688 225 Z" fill="{CLAY}" stroke="{INK}" stroke-width="1.6"/>')
# the stone of 61 fingers
bx, by, bw, bh = 84, 304, 500, 20
b.append(stone(bx+48, by+bh, 40, 22, GREYS[0], 1.6)+stone(bx+bw-88, by+bh, 40, 22, GREYS[1], 1.6)+stone(bx, by, bw, bh, '#c3bfc0', 2))
floor, seat = by+bh+22, 42
b.append(sitting(MASON, 152, floor, 1.0, 1, 12, 20, '#3b3a36', 'mason', seat)+sitting(JEXVER, 236, floor, .98, 1, -8, 48, '#4a4a55', 'jexver', seat)+sitting('oliver', 326, floor, 1.0, 1, 16, 40, '#4a4a55', 'oliver', seat)+sitting('alice', 410, floor, 1.0, -1, 10, 35, '#7a4a2b', 'alice', seat)+sitting(VERNAXA, 498, floor, 1.0, -1, 14, 17, '#3b3a36', 'vernaxa', seat))
b.append(f'<g transform="rotate(-6 356 {by-42})"><rect x="350" y="{by-48}" width="26" height="17" fill="#f2d568" stroke="{INK}" stroke-width="1.2"/></g>'+cat(558, by+1, .72, '#1f1e1c', -1))
save('3-gate.svg', W, H, b, 'Moonlight and frost; the wall is finished, nine rows from the old piece to the gate and from the gate to the rock, and the gate is open; Jorvane, Jexver, Oliver, Alice, Vernaxa and Euclid sit on a long stone beside the track; behind the lit window of the train stands a brown jug')

# the still of the play
W, H = 420, 260
b = [f'<rect width="{W}" height="{H}" fill="#c9c4b7"/>'+line(0, 62, W, 62, '#aaa497', 2)+line(0, 218, W, 218, '#aaa497', 2)]
for k, d in enumerate(digits(13, 2)): b.append(line(84+k*68, 90, 84+k*68, 186 if d else 124, '#33302b', 13)+text(84+k*68, 246, str(2**(3-k)), 22, INK, 'middle'))
b.append(stone(352, 20, 50, 240, '#a9a498', 2)+text(186, 46, '13', 34, RED, 'middle'))
save('play-still.svg', W, H, b, 'Four notches in a stone, long, long, short, long, with the place values 8, 4, 2, 1, and above them the number 13')
