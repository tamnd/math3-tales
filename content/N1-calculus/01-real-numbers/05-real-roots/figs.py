"""The pictures of N1 1.5. The strips at the hedge are drawn much wider than they are, or nobody would see them."""
from math import sin

from kit import BLUE, GOLD, INK, RED, WOOD, arrow, cat, line, person, save, text

SNOW, STAMPED, HEDGE, IRON = '#f7f9f8', '#c9d0d2', '#5d7d4c', '#3a4248'
FENOTH = ('officer', dict(coat='#2b4a8a', hair='#b9b4aa', h=126))
BOY = ('oliver', dict(coat='#8a5a2b', hair='#2f2a26', h=92))


def root(x, y, s, c=IRON, roof=60, w=6):
    """The sign on the gate; (x, y) is the foot of the hook."""
    return f'<path d="M{x-20*s:.1f} {y-20*s:.1f} l{8*s:.1f} {-5*s:.1f} L{x:.1f} {y:.1f} L{x+16*s:.1f} {y-52*s:.1f} h{roof*s:.1f}" fill="none" stroke="{c}" stroke-width="{w*s:.1f}" stroke-linejoin="round" stroke-linecap="round"/>'


def hedge(x1, y1, x2, y2, r=8, c=HEDGE):
    """A clipped hedge seen from above, or the top of one seen from the side."""
    n = max(2, int((abs(x2-x1)+abs(y2-y1))/(r*1.1)))
    return ''.join(f'<circle cx="{x1+(x2-x1)*i/n:.1f}" cy="{y1+(y2-y1)*i/n:.1f}" r="{r+1.4*sin(i*2.3):.1f}" fill="{c}"/>' for i in range(n+1))


def boots(x, y, turn=0, s=1.0, c='#8b979b'):
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({s})" fill="{c}"><ellipse cx="-4" cy="0" rx="2.6" ry="5"/><rect x="-6" y="6" width="4" height="4" rx="1.5"/><ellipse cx="4" cy="-7" rx="2.6" ry="5"/><rect x="2" y="-1" width="4" height="4" rx="1.5"/></g>'


# ---- 1: the gate
b = ['<rect width="760" height="400" fill="#d6e6ee"/>', '<rect y="170" width="760" height="230" fill="#eef3f3"/>']
b += [f'<path d="M96 178 L664 178 L760 262 L0 262 Z" fill="{SNOW}"/>', hedge(96, 176, 664, 176, 9), hedge(90, 182, -6, 262, 12), hedge(670, 182, 766, 262, 12)]
b += [line(560, 180, 560, 74, '#6d5138', 9)] + [line(560, y, 560+u, y-26, '#6d5138', 4) for y, u in ((140, 40), (128, -38), (108, 30), (100, -28), (84, 16))] + ['<path d="M520 101 q20 -10 40 2 M560 82 q18 -14 32 -8" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>']
b += [cat(330, 226, .62, look=1)] + [f'<circle cx="{330+18*i}" cy="{232-3*i}" r="1.8" fill="#9fb0b6"/>' for i in range(2, 13)]
b += [hedge(0, 292, 214, 292, 21), hedge(0, 318, 214, 318, 21, '#527043'), hedge(486, 292, 766, 292, 21), hedge(486, 318, 766, 318, 21, '#527043')] + [f'<path d="M{a} 274 q{(z-a)/2} -13 {z-a} 0" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round"/>' for a, z in ((0, 204), (500, 760))]
b += [f'<rect x="{x}" y="244" width="16" height="106" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>' for x in (222, 462)]
b += [f'<rect x="240" y="{y}" width="220" height="13" fill="{WOOD}" stroke="{INK}" stroke-width="1.3"/>' for y in (258, 326)] + [f'<rect x="{x}" y="254" width="12" height="90" fill="#c49a68" stroke="{INK}" stroke-width="1.1"/>' for x in range(248, 452, 24)]
b += ['<rect x="286" y="262" width="136" height="68" rx="4" fill="#e9dcc3" stroke="#7a5c36" stroke-width="1.6"/>', root(322, 324, 1), '<path d="M344 322 q-4 -40 24 -42 q30 0 28 24 q2 18 -14 19 Z" fill="#dff0f7" stroke="#a9cbd8" stroke-width="1.6"/>', text(368, 318, '2', 34, IRON)]
b += [person('oliver', 176, 386, 1, 1, -8), person('alice', 432, 390, 1, -1, -8), person(FENOTH, 108, 384, 1, 1, -40), person('abel', 640, 384, .95, -1, -70)]
b += [person(BOY, 540, 392, 1, -1, 34), '<circle cx="510" cy="332" r="6" fill="#c2410c"/>', '<path d="M566 390 H640 M572 380 H630 M578 380 V390 M622 380 V390 M640 390 q10 0 10 -10" stroke="#7a5c36" stroke-width="4" fill="none" stroke-linecap="round"/>', f'<path d="M556 352 Q578 366 572 380" stroke="{INK}" stroke-width="1.5" fill="none"/>']
save('1-gate.svg', 760, 400, b, 'A square garden full of snow with a hedge round it. On the gate is an iron sign, a tick with a long roof, and under the roof is a 2 in a lump of ice. Two children look at it, a boy with a sledge eats an apple, and a professor looks at a tree')

# ---- 2: the garden from above
b, L, T, S, q = [], 60, 40, 300, 240
b += [f'<rect x="{L}" y="{T}" width="{S}" height="{S}" fill="{SNOW}"/>', f'<rect x="{L}" y="{T+S-q}" width="{q}" height="{q}" fill="{STAMPED}"/>']
b += [boots(L+20+30*i, T+S-22-30*j, (17*i+29*j) % 90-45, .8) for i in range(7) for j in range(7)]
b += [f'<rect x="{L}" y="{T+S-q-30}" width="{q}" height="30" fill="{GOLD}" opacity=".45"/>', f'<rect x="{L+q}" y="{T+S-q}" width="30" height="{q}" fill="{GOLD}" opacity=".45"/>', f'<rect x="{L+q}" y="{T+S-q-30}" width="30" height="30" fill="{RED}" opacity=".5"/>']
b += [hedge(L-8, T-8, L+S+8, T-8), hedge(L+S+8, T-8, L+S+8, T+S+8), hedge(L-8, T-8, L-8, T+S+8), hedge(L+30, T+S+8, L+S+8, T+S+8)]
b += [person('oliver', L+q+15, T+S-q+6, .5, -1, 20)]
b += [arrow(L+q/2, T+S-q-3, L+q/2, T+S-q-27, INK, 2, 7), arrow(L+q+3, T+S-q/2, L+q+27, T+S-q/2, INK, 2, 7)]
for i, (side, left) in enumerate((('140', '400'), ('141', '119'), ('141.4', '6.04'))):
    y, w = 74+92*i, (50, 26, 9)[i]
    b += [f'<rect x="430" y="{y}" width="72" height="72" fill="{SNOW}" stroke="{HEDGE}" stroke-width="5"/>', f'<rect x="432" y="{y+w/4+2:.1f}" width="{68-w/4:.1f}" height="{68-w/4:.1f}" fill="{STAMPED}"/>']
    b += [text(524, y+30, side+' m', 18, INK, 'start'), f'<rect x="524" y="{y+44}" width="16" height="16" fill="{SNOW}" stroke="{INK}" stroke-width="1.3"/>', text(550, y+58, left+' m²', 18, BLUE, 'start')]
save('2-boots.svg', 720, 390, b, 'A square garden from above. A trampled grey square starts in one corner. Two golden strips and a small red corner make it larger, and white snow is still left at the hedge. At the side: 140 m leaves 400 square metres, 141 m leaves 119, and 141.4 m leaves 6.04')

# ---- 3: both ways are shut
b = []
for x, small in ((40, True), (420, False)):
    e = x+(170 if small else 256); n = x+(196 if small else 236); h = x+220; y0 = 300
    f = lambda v, x=x, y0=y0: f'x="{x}" y="{y0-(v-x)}" width="{v-x}" height="{v-x}"'
    b += [f'<rect {f(h)} fill="{SNOW}"/>', f'<rect {f(max(e, n))} fill="{GOLD if small else RED}" opacity=".4"/>', f'<rect {f(min(e, n))} fill="{STAMPED}"/>']
    b += [f'<rect {f(h)} fill="none" stroke="{HEDGE}" stroke-width="8"/>', f'<rect {f(e)} fill="none" stroke="{INK}" stroke-width="2.4"/>', f'<rect {f(n)} fill="none" stroke="{RED if small else BLUE}" stroke-width="3" stroke-dasharray="7 5"/>']
    b += [arrow(e, 212, n, 212, INK, 2.6, 9), text(e+(-22 if small else 22), 240, 'y', 19), text((e+n)/2, 200, 'h', 18)]
    b += [arrow(x, y0+26, n, y0+26, RED if small else BLUE, 2.4, 9), text((x+n)/2, y0+50, 'y + h' if small else 'y − h', 19, RED if small else BLUE)]
save('3-both.svg', 720, 366, b, 'Two gardens with a green hedge. On the left the side y leaves snow, and the longer side y + h still stays inside the hedge. On the right the side y goes over the hedge, and the shorter side y − h still covers the garden')

# ---- 4: the box of the baker
P = lambda x, y, z, ox, oy: (ox+x+.5*y, oy-z-.38*y)


def block(ox, oy, a, d, h, c):
    """A block with the front lower left corner at (ox, oy)."""
    face = lambda pts, o: '<path d="M'+' L'.join(f'{u:.1f} {v:.1f}' for u, v in (P(*p, ox, oy) for p in pts))+f' Z" fill="{c}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/>'+('<path d="M'+' L'.join(f'{u:.1f} {v:.1f}' for u, v in (P(*p, ox, oy) for p in pts))+f' Z" fill="#000" opacity="{o}"/>' if o else '')
    return face(((0, 0, 0), (a, 0, 0), (a, 0, h), (0, 0, h)), 0)+face(((a, 0, 0), (a, d, 0), (a, d, h), (a, 0, h)), .16)+face(((0, 0, h), (a, 0, h), (a, d, h), (0, d, h)), .06)


q, t, FLOUR, PLATE, BAR = 130, 16, '#fbf3df', '#efc65a', '#7fa9d6'
b = [block(70, 270, q, q, q, FLOUR), text(135, 212, 'y', 24)]
b += [block(330, 156, q, q, t, PLATE), block(566, 270, t, q, q, PLATE), block(300, 330, q, t, q, PLATE)]
b += [block(330, 66, q, t, t, BAR), block(500, 300, t, t, q, BAR), block(536, 118, t, q, t, BAR), block(660, 124, t, t, t, RED)]
b += [text(292, 116, '+', 30)]
save('4-cube.svg', 760, 350, b, 'A cube with the side y. Beside it are the pieces that make it a little larger: three thin yellow plates, three blue bars and one small red cube')

# ---- 5: two squares become one
b, s = [], 110
tri = lambda pts, c: '<path d="M'+' L'.join(f'{u:.1f} {v:.1f}' for u, v in pts)+f' Z" fill="{c}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
for x, c, d in ((40, '#f2c14e', '#e0a92e'), (180, '#8db8e8', '#6b9fd8')):
    b += [tri(((x, 85), (x+s, 85), (x, 85+s)), c), tri(((x+s, 85), (x+s, 85+s), (x, 85+s)), d), line(x, 85+s, x+s, 85, RED, 3, 'stroke-dasharray="7 5"')]
b += [text(95, 222, '1', 19), arrow(320, 140, 392, 140, INK, 3, 11)]
u, m, y = s*2**.5, 520, 140
C = [(m-u/2, y-u/2), (m+u/2, y-u/2), (m+u/2, y+u/2), (m-u/2, y+u/2)]
b += [tri((C[i], C[(i+1) % 4], (m, y)), c) for i, c in enumerate(('#f2c14e', '#8db8e8', '#e0a92e', '#6b9fd8'))]
b += [line(*C[3], *C[2], RED, 4), root(m-6, 254, .42, RED, 46, 6), text(m+14, 253, '2', 19, RED)]
save('5-fold.svg', 640, 276, b, 'Two equal squares, each cut along a diagonal. The four triangles are laid with their right angles in the middle and make one larger square. Its side is the diagonal of a small square')

# ---- the still of the play
b, L, T, S, q = [f'<rect width="640" height="300" fill="{SNOW}"/>'], 40, 34, 230, 186
b += [f'<rect x="{L}" y="{T}" width="{S}" height="{S}" fill="#fff"/>', f'<rect x="{L}" y="{T+S-q-20}" width="{q+20}" height="{q+20}" fill="{GOLD}" opacity=".5"/>', f'<rect x="{L}" y="{T+S-q}" width="{q}" height="{q}" fill="{STAMPED}"/>', hedge(L-8, T-8, L+S+8, T-8), hedge(L+S+8, T-8, L+S+8, T+S+8), hedge(L-8, T-8, L-8, T+S+8), hedge(L-8, T+S+8, L+S+8, T+S+8)]
b += [arrow(L+q, 190, L+q+20, 190, INK, 2.6, 8), arrow(L+80, T+S-q, L+80, T+S-q-20, INK, 2.6, 8)]
for i, t in enumerate(('140 m', '142 m', '141.4 m', '141.43 m')):
    b += [f'<rect x="{324+148*(i % 2)}" y="{40+58*(i//2)}" width="132" height="44" rx="10" fill="#fffdf7" stroke="{INK}" stroke-width="1.6"/>', text(390+148*(i % 2), 68+58*(i//2), t, 18)]
b += [f'<rect x="324" y="156" width="132" height="44" rx="10" fill="#fdf0cf" stroke="{GOLD}" stroke-width="2.4"/>', root(382, 190, .5, INK, 44, 5), text(402, 189, '2', 20), arrow(380, 240, 336, 240, BLUE, 3, 10), arrow(550, 240, 594, 240, RED, 3, 10), f'<rect x="396" y="220" width="138" height="40" rx="8" fill="#fff" stroke="{INK}" stroke-width="1.6"/>', text(465, 247, '1 cm', 18)]
save('play-still.svg', 640, 300, b, 'A garden with a hedge and a trampled square whose edge can be moved. At the side are five cards with lengths, and an arrow in and an arrow out')
