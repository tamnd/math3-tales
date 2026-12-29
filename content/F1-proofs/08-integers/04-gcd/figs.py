"""The pictures of F1 8.4. The lengths of the cords and the stones come from sums.py."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, cat, line, person, save, text
from sums import LEFT, RIGHT, ROWS, cuts

NIGHT, ROCK, ROCK2, LIT, MOON = '#2f3a55', '#8b8793', '#6d6577', '#ffd36b', '#f6efcf'
GRASS, SKY, STONES = '#b9c49a', '#e6ebee', ['#c9c5ba', '#bdb8ab', '#d2cec3', '#b4afa4']
MASON = ('clara', dict(coat='#8a8f96', hair='#c9c6bd', h=128))
JEXVER = ('oliver', dict(h=142, coat='#b7a98a', hair='#d8c48a'))


def stone(x, y, w, h, c='#c3bfb4', sw=1.4): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2.5" fill="{c}" stroke="{INK}" stroke-width="{sw}"/>'


def professor(x, y, s=1.0, look=1, arm=None):
    """Professor Abel with a cold: two scarves."""
    return person('abel', x, y, s, look, arm)+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-12 -112 Q2 -102 16 -111 L15 -100 Q2 -92 -12 -101 Z" fill="{RED}" stroke="{INK}" stroke-width=".9"/><path d="M-12 -101 Q2 -91 15 -100 L14 -90 Q2 -83 -11 -91 Z" fill="{GOLD}" stroke="{INK}" stroke-width=".9"/><path d="M-9 -95 l-5 34 l9 1 l5 -32 Z" fill="{GOLD}" stroke="{INK}" stroke-width=".9"/><path d="M3 -96 l3 28 l9 -1 l-3 -28 Z" fill="{RED}" stroke="{INK}" stroke-width=".9"/></g>'


def gate(x, y, h):
    return ''.join(stone(x+d, y-24*(k+1), 26, 24, STONES[k % 4]) for d in (0, 66) for k in range(int(h/24)))+stone(x-8, y-h-15, 108, 15, '#a9a498')+''.join(line(x+29+a*8, y-h+8, x+29+a*8, y-3, WOOD, 4) for a in range(5))+line(x+27, y-h+34, x+65, y-h+34, WOOD, 4)+line(x+27, y-30, x+65, y-30, WOOD, 4)


def rock(x, y, w, h, c=ROCK): return f'<path d="M{x} {y} L{x+6} {y-h*.5} L{x+20} {y-h*.86} L{x+w*.5} {y-h} L{x+w} {y-h*.9} V{y} Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'


# 1. the two gaps
W, H, G, u = 760, 340, 226, 1.2
b = [f'<rect width="{W}" height="{H}" fill="{SKY}"/><path d="M0 {G-40} Q220 {G-66} 440 {G-44} T760 {G-56} V{H} H0 Z" fill="#cdd6b6"/><rect y="{G}" width="{W}" height="{H-G}" fill="{GRASS}"/>']
xl = 56; xg = xl+LEFT*u; xr = xg+92; xe = xr+RIGHT*u
b.append(''.join(stone(8+(k % 2)*(-9)+c*24, G-18*(k+1), 24, 18, STONES[(k+c) % 4], 1.1) for k in range(9) for c in range(2))+rock(xe, G, W-xe+4, 190))
b.append(''.join(stone(xl+k*LEFT*u/5, G-18, LEFT*u/5, 18, STONES[k % 4]) for k in range(5))+''.join(stone(xr+k*RIGHT*u/4, G-18, RIGHT*u/4, 18, STONES[(k+1) % 4]) for k in range(4))+gate(xg, G, 168))
b.append(f'<rect x="{xl}" y="{G-168}" width="{LEFT*u}" height="150" fill="none" stroke="{INK}" stroke-width="1.3" stroke-dasharray="5 6" opacity=".5"/><rect x="{xr}" y="{G-168}" width="{RIGHT*u}" height="150" fill="none" stroke="{INK}" stroke-width="1.3" stroke-dasharray="5 6" opacity=".5"/>')
b.append(text(xl+LEFT*u/2, G-112, str(LEFT), 38, BLUE)+text(xr+RIGHT*u/2, G-112, str(RIGHT), 38, GREEN))
b.append(f'<path d="M{xl} {G-24} Q{xl+LEFT*u/2} {G-14} {xg} {G-26}" fill="none" stroke="{RED}" stroke-width="3"/>'+person('alice', 330, G+62, 1.0, 1, 50)+f'<path d="M356 {G-16} Q366 {G-24} {xg} {G-26}" fill="none" stroke="{RED}" stroke-width="3"/>')
b.append(person('oliver', 92, G+92, 1.0, 1, -14)+stone(126, G+34, 76, 42, STONES[2], 1.6)+text(164, G+51, '1 2 3 4', 13)+text(164, G+68, '6 7 9 …'.replace(' …', ' 12'), 13)+stone(212, G+52, 60, 34, STONES[1])+text(242, G+74, '1 2 3', 13))
b.append(professor(486, G+82, 1.0, -1)+person(MASON, 592, G+80, 1.0, -1)+cat(404, G+88, .95, '#1f1e1c', 1))
save('1-gap.svg', W, H, b, 'The gate with one low row of stones on each side; dashed outlines show the missing wall, 252 on the left and 198 on the right; Alice stretches a red cord from the old wall to the gatepost, Oliver writes numbers on stones with chalk, Professor Abel stands there in two scarves beside the mason')

# 2. the cords, cut after cut
W, H = 760, 440
P = cuts(LEFT, RIGHT); u = 2.45; x0 = 66
b = [f'<rect width="{W}" height="{H}" fill="{PAPER}"/>']
for k, (m, n) in enumerate(P):
    y = 54+k*56
    if k:
        a, c = P[k-1]; w = a if a != m else c
        yy = y-9 if a != m else y+13
        b.append(line(x0+(m if a != m else n)*u, yy, x0+w*u, yy, SOFT, 1.8, 'stroke-dasharray="2 5"'))
    for v, yy, c in ((m, y-9, BLUE), (n, y+13, GREEN)):
        b.append(line(x0, yy, x0+v*u, yy, c, 6)+text(x0-14, yy+6, str(v), 16, c, 'end'))
b.append(f'<g transform="translate({x0+RIGHT*u} 45) rotate(90)"><path d="M-14 -7 L14 5 M-14 7 L14 -5" stroke="{INK}" stroke-width="2.6"/><circle cx="-19" cy="-9" r="6" fill="none" stroke="{INK}" stroke-width="2.6"/><circle cx="-19" cy="9" r="6" fill="none" stroke="{INK}" stroke-width="2.6"/></g>')
y = 54+6*56
b.append(f'<rect x="{x0-46}" y="{y-24}" width="{18*u+62}" height="50" rx="6" fill="none" stroke="{RED}" stroke-width="2.2"/>'+cat(640, y+34, 1.25, '#1f1e1c', -1))
save('2-cords.svg', W, H, b, 'Seven pairs of cords, one pair below the other: 252 and 198, 54 and 198, 54 and 144, 54 and 90, 54 and 36, 18 and 36, 18 and 18; a dotted line shows what has just been cut off, and the last pair has a frame')

# 3. the heaps in the evening
W, H, G = 760, 330, 206
b = [f'<rect width="{W}" height="{H}" fill="{NIGHT}"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="1.7" fill="{MOON}"/>' for x, y in ((40, 40), (130, 74), (230, 28), (520, 36), (610, 80), (716, 30)))]
b.append(f'<rect y="{G}" width="{W}" height="{H-G}" fill="#46523f"/>'+f'<g opacity=".8">{gate(336, G, 144)}</g>')
GREYS = ['#8d8a8c', '#9a9698', '#a29ea0', '#94908f']
for cx, n, step in ((24, 14, 37), (462, 11, 37)):
    for r in range(ROWS):
        for k in range(n): b.append(stone(cx+r*step, G+30-(k+1)*9.4, 31, 9.4, GREYS[(r+k) % 4], .9))
        b.append(text(cx+r*step+15.5, G+22-n*9.4, str(n), 14, MOON))
b.append(f'<circle cx="382" cy="{G+20}" r="96" fill="{LIT}" opacity=".16"/>'+professor(366, G+104, 1.0, 1, 30)+f'<rect x="402" y="{G-16}" width="15" height="22" rx="3" fill="{LIT}" stroke="{INK}" stroke-width="1.6"/>')
b.append(person(MASON, 452, G+108, 1.0, -1)+person(JEXVER, 262, G+108, .98, 1)+person('alice', 98, G+112, 1.0, 1)+person('oliver', 158, G+112, 1.0, 1)+cat(560, G+108, 1.0, '#1f1e1c', -1)+f'<path d="M534 {G+88} q-10 12 -24 6 t-22 10" fill="none" stroke="{RED}" stroke-width="3" stroke-linecap="round"/>')
save('3-heaps.svg', W, H, b, 'Night at the gate; on the left lie eight heaps of 14 stones and on the right eight heaps of 11; Professor Abel holds the lamp, and Euclid plays with a short red cord')

# the still of the play
W, H = 420, 260
b = [f'<rect width="{W}" height="{H}" fill="{PAPER}"/>'+line(30, 84, 390, 84, BLUE, 10)+line(30, 142, 174, 142, GREEN, 10)+line(174, 56, 174, 170, SOFT, 1.8, 'stroke-dasharray="4 5"')+line(318, 66, 318, 102, SOFT, 1.8, 'stroke-dasharray="4 5"')]
b.append(text(30, 62, '30', 22, BLUE, 'start')+text(30, 176, '12', 22, GREEN, 'start')+f'<g transform="translate(174 84) rotate(-90)"><path d="M-22 -9 L22 7 M-22 9 L22 -7" stroke="{INK}" stroke-width="3.4"/><circle cx="-30" cy="-12" r="8" fill="none" stroke="{INK}" stroke-width="3.4"/><circle cx="-30" cy="12" r="8" fill="none" stroke="{INK}" stroke-width="3.4"/></g>'+text(300, 224, '?', 40, RED))
save('play-still.svg', W, H, b, 'A long blue cord of 30 and a short green cord of 12, with scissors at the place where the short one ends')
