"""The pictures of F1 3.5. The numbers are the ones of sums.py."""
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
def cup(x, y): return f'<path d="M{x-9} {y-14} h18 l-2 14 h-14 Z" fill="#fff" stroke="{INK}" stroke-width="1.4"/><path d="M{x+9} {y-11} q8 3 -1 8 M{x-4} {y-20} q-4 -6 0 -11 M{x+3} {y-20} q-4 -6 0 -11" fill="none" stroke="{INK}" stroke-width="1.4"/>'


# ---- 1: the crane with two hooks
b = [*gorge(760, 440, 330, 330, 640), rails(0, 326, 324)]
b += [line(236, 326, 236, 72, WOOD, 13), line(236, 76, 236, 40, INK, 4), line(206, 326, 236, 270, WOOD, 8), line(266, 326, 236, 270, WOOD, 8)]
b += [line(66, 76, 406, 76, INK, 13), line(66, 76, 406, 76, '#bd9058', 9), line(236, 42, 78, 72, INK, 1.6), line(236, 42, 394, 72, INK, 1.6)]
for x in (78, 394): b += [f'<path d="M{x} 80 V128 M{x} 128 l-46 20 M{x} 128 l46 20" fill="none" stroke="{INK}" stroke-width="2"/><rect x="{x-56}" y="148" width="112" height="13" rx="2" fill="{DECK}" stroke="{INK}" stroke-width="1.4"/>']
b += [cat(330, 71, .76), fog(760, 440, 404), ponver(290, 322, 1.05, 1, -10), f'<path d="M322 268 Q470 218 632 310" fill="none" stroke="{INK}" stroke-width="1.6"/>']
b += [f'<circle cx="{x}" cy="{y}" r="3.6" fill="{RED}"/>' for x, y in ((362, 256), (402, 250), (442, 249), (482, 252), (522, 261), (562, 274), (600, 291))]
b += [f'<path d="M664 330 q-10 -26 4 -34 q6 -14 20 -6 q16 -4 16 12 q10 14 -4 28 Z" fill="#5f7f45" stroke="{INK}" stroke-width="1.2"/>', person('oliver', 90, 322, 1.05, 1, 40), person('alice', 150, 322, 1.05, 1, 10)]
save('1-crane.svg', 760, 440, b, 'A crane at the edge of the gorge; from its beam hangs one plank on the left and one plank on the right, and the cat sits on the beam; Ponver has thrown a line with red knots to a bush on the far side, and Oliver and Alice look on')

# ---- 2: pairs between the rows, and pairs inside the rows
b = ['<rect width="720" height="330" fill="#fffdf7"/>']
for x0, r, c in ((56, 4, 5), (392, 5, 6)):
    y0 = 36 if r == 5 else 58
    for i in range(r):
        b += [f'<rect x="{x0+j*46}" y="{y0+i*44}" width="38" height="34" rx="3" fill="{DECK}" stroke="{INK}" stroke-width="1.4"/>' for j in range(c)]
    if r % 2 == 0: b += [f'<rect x="{x0+j*46+11}" y="{y0+i*44+8}" width="16" height="62" rx="8" fill="{RED}" opacity=".85"/>' for i in range(0, r, 2) for j in range(c)]
    else: b += [f'<rect x="{x0+j*46+10}" y="{y0+i*44+9}" width="64" height="16" rx="8" fill="#2d6f94" opacity=".9"/>' for i in range(r) for j in range(0, c, 2)]
b += [text(167, 296, '4 · 5 = 2 · 10', 26, RED), text(526, 296, '5 · 6 = 2 · 15', 26, '#2d6f94')]
save('2-pairs.svg', 720, 330, b, 'On the left 4 rows of 5 short planks, and red pins join each plank with the one below it; on the right 5 rows of 6 short planks, and blue pins join the planks in pairs inside each row')

# ---- 3: the fork, seen from above
b = ['<rect width="760" height="430" fill="#c9d3da"/>']
b += [f'<path d="M{x-90} {y} q30 -18 60 0 t60 0 t60 0" fill="none" stroke="#fffdf7" stroke-width="7" stroke-linecap="round" opacity=".7"/>' for x, y in ((330, 60), (470, 118), (400, 214), (300, 330), (500, 390), (560, 40), (450, 268))]
b += [f'<path d="M0 0 H214 L232 60 L208 130 L238 210 L214 300 L236 372 L216 430 H0 Z" fill="{ROCK}"/><path d="M0 0 H200 L216 60 L192 130 L222 210 L198 300 L220 372 L200 430 H0 Z" fill="{GRASS}"/><path d="M760 0 H604 L586 80 L612 160 L590 240 L614 330 L596 430 H760 Z" fill="{ROCK}"/><path d="M760 0 H620 L602 80 L628 160 L606 240 L630 330 L612 430 H760 Z" fill="{GRASS}"/>']
for d in ('M212 220 Q330 96 420 98 T646 206', 'M212 236 Q330 352 420 350 T646 226'): b += [f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="31"/><path d="{d}" fill="none" stroke="{DECK}" stroke-width="28"/>']
b += [f'<path d="M20 214 H226 V244 H20 Z" fill="#e2bd80" stroke="{INK}" stroke-width="2"/>', text(120, 236, '2k , 2k + 1', 21)]
b += [f'<circle cx="646" cy="216" r="26" fill="{DECK}" stroke="{INK}" stroke-width="1.6"/><circle cx="646" cy="216" r="6" fill="{INK}"/>', line(236, 206, 236, 78, WOOD, 9)]
b += [f'<path d="M236 82 H306 L322 97 L306 112 H236 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/><path d="M236 122 H306 L322 137 L306 152 H236 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>', text(272, 104, '2k', 20), text(274, 144, '2k + 1', 20)]
b += [person('oliver', 520, 134, .84, 1, 20), person('alice', 400, 358, .84, 1, 20), ponver(690, 222, 1, -1, -6), cup(646, 126), vernaxa(80, 212, 1, 1, 20), cat(140, 330, .9)]
save('3-fork.svg', 760, 430, b, 'The gorge from above; a plank with the words 2k and 2k plus 1 lies on the near rock, behind it stands a signpost with two arms, and two planks go apart over the fog and meet again on the far rock at one nail; Oliver walks on the upper road and Alice on the lower one, and Ponver is already across with his coffee')

# ---- 4: squares in fours
b = ['<rect width="720" height="340" fill="#fffdf7"/>']
C = ('#d9b98a', '#c08a52')
b += [f'<rect x="{50+i*40}" y="{26+j*40}" width="40" height="40" fill="{C[(i//2+j//2) % 2]}" stroke="#fffdf7" stroke-width="2"/>' for i in range(6) for j in range(6)]
b += [f'<rect x="{50+i*80}" y="{26+j*80}" width="80" height="80" fill="none" stroke="{INK}" stroke-width="2.4"/>' for i in range(3) for j in range(3)]
u, X, Y = 35, 410, 24
for (x, y, w, h), c in zip(((0, 0, 4, 3), (4, 0, 3, 4), (3, 4, 4, 3), (0, 3, 3, 4)), ('#d9b98a', '#a9c3cf', '#d9b98a', '#a9c3cf'), strict=True):
    b += [f'<rect x="{X+i*u}" y="{Y+j*u}" width="{u}" height="{u}" fill="{c}" stroke="#fffdf7" stroke-width="2"/>' for i in range(x, x+w) for j in range(y, y+h)]
    b += [f'<rect x="{X+x*u}" y="{Y+y*u}" width="{w*u}" height="{h*u}" fill="none" stroke="{INK}" stroke-width="2.4"/>']
b += [f'<rect x="{X+3*u}" y="{Y+3*u}" width="{u}" height="{u}" fill="{RED}" stroke="{INK}" stroke-width="2.4"/>', text(170, 316, '36 = 4 · 9', 26), text(X+122, 316, '49 = 4 · 12 + 1', 26)]
save('4-fours.svg', 720, 340, b, 'On the left a square of 6 by 6 slabs, cut into 9 blocks of four; on the right a square of 7 by 7 slabs with one red slab in the middle and four equal strips of 12 slabs round it like the sails of a mill')

# ---- the play, standing still
b = ['<rect width="420" height="236" fill="#c9d3da"/>', f'<path d="M0 0 H92 L100 236 H0 Z" fill="{GRASS}"/>']
for d in ('M60 118 H110 Q170 60 270 60', 'M60 118 H110 Q170 176 270 176'): b += [f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="27"/>']
for d in ('M60 118 H110 Q170 60 270 60', 'M60 118 H110 Q170 176 270 176'): b += [f'<path d="{d}" fill="none" stroke="{DECK}" stroke-width="24"/>']
b += [f'<rect x="276" y="{y}" width="120" height="44" rx="5" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>' for y in (38, 154)]+[text(336, 69, 'x > 0', 26), text(336, 185, 'x &lt; 0', 26), f'<circle cx="112" cy="118" r="24" fill="#fffdf4" stroke="{RED}" stroke-width="4"/>', text(112, 127, '0', 28, RED)]
save('play-still.svg', 420, 236, b, 'A fork with two signs, x larger than 0 and x smaller than 0, and the number 0 stands in the middle and has no road')
