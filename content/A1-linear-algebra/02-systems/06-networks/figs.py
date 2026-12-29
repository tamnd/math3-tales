"""The pictures of A1 2.6: the hole in front of the post office, Oliver's seven turns, the map with its letters, and the water that goes round the ring."""
from math import hypot

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

PERCY = ('dealer', dict(coat='#6b7280', hair='#4b5563', h=146))
PETRA = ('nell', dict(coat='#0f766e', hair='#b45309'))
WATER, STONE = '#5b9fc9', '#d9d2c0'


def pipe(p, q, w, c=WATER, gap=0, head=0):
    """A pipe of width w from p to q, with a dark edge; gap keeps it off the corners, head draws the direction of the water."""
    d = hypot(q[0]-p[0], q[1]-p[1])
    ux, uy = (q[0]-p[0])/d, (q[1]-p[1])/d
    a, b = (p[0]+ux*gap, p[1]+uy*gap), (q[0]-ux*gap, q[1]-uy*gap)
    g = line(*a, *b, INK, w+3)+line(*a, *b, c, w)
    if head:
        m = ((a[0]+b[0])/2, (a[1]+b[1])/2)
        g += arrow(m[0]-ux*head, m[1]-uy*head, m[0]+ux*head, m[1]+uy*head, PAPER if w > 8 else INK, 3, head*.9)
    return g


def corner(p, name, c, r=16):
    return f'<circle cx="{p[0]}" cy="{p[1]}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="1.5"/>'+text(p[0], p[1]+r*.36, name, r*1.05, '#fff', extra='font-weight="bold"')


def rest(x, y, z):
    return 100-x-y, x-z-40, y+z-60


def spanner(x, y, a, n):
    return f'<g transform="translate({x} {y}) rotate({a})"><rect x="-4" y="{-n}" width="8" height="{n}" rx="3" fill="#8b8f96" stroke="{INK}"/><path d="M-12 {-n-16} L-12 {-n+4} H12 L12 {-n-16} L5 {-n-16} L5 {-n-6} H-5 L-5 {-n-16} Z" fill="#8b8f96" stroke="{INK}"/></g>'


# 1. the hole in the pavement
b = ['<rect width="760" height="290" fill="#dfeaf0"/>', f'<rect y="290" width="760" height="110" fill="{STONE}"/>']
b += [line(0, 290+k*36, 760, 290+k*36, '#c2b9a2', 1.2) for k in range(4)]
b += [line(k*95+(47 if r % 2 else 0), 290+r*36, k*95+(47 if r % 2 else 0), 326+r*36, '#c2b9a2', 1.2) for r in range(3) for k in range(9)]
b += [f'<rect x="30" y="86" width="250" height="204" fill="#e9c98f" stroke="{INK}" stroke-width="1.5"/><path d="M14 88 L155 26 L296 88 Z" fill="#b5472f" stroke="{INK}" stroke-width="1.5"/>']
b += [f'<rect x="126" y="196" width="58" height="94" fill="#7a5230" stroke="{INK}"/><circle cx="174" cy="246" r="3" fill="{GOLD}"/>']
b += [f'<rect x="{x}" y="196" width="50" height="50" fill="#cfe4ee" stroke="{INK}"/>'+line(x+25, 196, x+25, 246)+line(x, 221, x+50, 221) for x in (52, 208)]
b += [f'<rect x="120" y="110" width="70" height="46" fill="#fffdf4" stroke="{INK}" stroke-width="2"/><path d="M120 110 L155 138 L190 110" fill="none" stroke="{INK}" stroke-width="2"/><circle cx="155" cy="140" r="6" fill="{RED}"/>']
b += [f'<rect x="420" y="130" width="150" height="160" fill="#d8dcc4" stroke="{INK}" stroke-width="1.5"/><path d="M408 132 L495 78 L582 132 Z" fill="#b5472f" stroke="{INK}" stroke-width="1.5"/>']
b += [f'<rect x="{x}" y="162" width="36" height="46" fill="#cfe4ee" stroke="{INK}"/>' for x in (442, 512)]
b += [f'<path d="M600 290 L612 236 H708 L720 290 Z" fill="#c9c4b6" stroke="{INK}" stroke-width="1.5"/><rect x="650" y="180" width="20" height="56" fill="#c9c4b6" stroke="{INK}" stroke-width="1.5"/><path d="M670 192 H690 V204" fill="none" stroke="{INK}" stroke-width="5"/><path d="M690 212 C686 220 686 226 690 226 C694 226 694 220 690 212 Z" fill="{WATER}"/>']
b += [f'<ellipse cx="322" cy="352" rx="46" ry="15" fill="#2b2a28" stroke="{INK}" stroke-width="2"/><ellipse cx="216" cy="372" rx="44" ry="14" fill="#8b8f96" stroke="{INK}" stroke-width="2"/>']
b += [line(216-30, 372, 216+30, 372, INK, 1.2), line(216-24, 366, 216+24, 366, INK, 1.2), line(216-24, 378, 216+24, 378, INK, 1.2), text(216, 354, 'A', 16)]
b += [person(PERCY, 74, 372, 1.0, 1), person(PETRA, 400, 368, 1.05, -1, 8)]
b += ['<path d="M384 342 h10 v24 h-20 v-8 h10 Z M400 342 h10 v24 h-20 v-8 h10 Z" fill="#d9a41c"/>', line(392, 226, 412, 232, GOLD, 4), line(388, 238, 374, 230, GOLD, 4)]
b += [f'<path d="M452 338 L590 338 L612 388 L440 388 Z" fill="#f3e6c4" stroke="{INK}" stroke-width="1.5"/>', line(470, 366, 540, 348, BLUE, 3), line(470, 366, 556, 381, BLUE, 3), line(540, 348, 556, 381, BLUE, 3)]
b += [f'<circle cx="{x}" cy="{y}" r="4" fill="{RED}"/>' for x, y in ((470, 366), (540, 348), (556, 381))]
b += [cat(588, 378, .72, look=-1), person('oliver', 660, 386, 1.05, -1, 20), spanner(622, 390, 0, 118), person('alice', 716, 384, 1.05, -1)]
save('1-lids.svg', 760, 400, b, 'A woman in rubber boots beside a hole in the pavement, with a map of three pipes, and the children with a long spanner')

# 2. the seven turns of Oliver
x = y = z = 0
b = []
for k in range(7):
    if k % 3 == 0: x = 40+z
    if k % 3 == 1: z = 60-y
    if k % 3 == 2: y = 100-x
    ox, oy = 26+(k % 4)*186, 34+(k//4)*200
    A, B, C = (ox+18, oy+86), (ox+128, oy+22), (ox+128, oy+150)
    ok = [r == 0 for r in rest(x, y, z)]
    b.append(text(ox, oy+8, f'{k+1}.', 18, INK, 'start', 'font-weight="bold"'))
    for i, (p, q, v, at) in enumerate(((A, B, x, (-14, -10)), (B, C, z, (24, 5)), (A, C, y, (-14, 22)))):
        b.append(pipe(p, q, 11 if (k % 3) == i else 3+v/25, WATER if v else SOFT))
        b.append(text((p[0]+q[0])/2+at[0], (p[1]+q[1])/2+at[1], v, 17, INK if (k % 3) != i else BLUE, extra='font-weight="bold"' if (k % 3) == i else ''))
    b += [corner(p, n, GREEN if o else RED, 13) for p, n, o in zip((A, B, C), 'ABC', ok, strict=True)]
b += [person('oliver', 668, 396, 1.0, -1, 14), f'<g transform="translate(626 326) rotate(-28)"><path d="M-14 0 H14 V-9 H2 L-2 -18 H-14 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/></g>']
b += [f'<path d="M612 334 C606 350 608 366 606 388" fill="none" stroke="{WATER}" stroke-width="4" stroke-linecap="round"/><ellipse cx="606" cy="392" rx="24" ry="5" fill="{WATER}"/>']
save('2-turns.svg', 760, 410, b, 'Seven small maps with the numbers of the three pipes; the seventh map is the same as the first one')

# 3. the map with its letters
A, B, C = (210, 170), (450, 66), (450, 274)
b = [f'<path d="M40 16 H640 V330 H40 Z" fill="#f3e6c4" stroke="{INK}" stroke-width="1.5"/><path d="M340 16 V330" stroke="#ddcba0" stroke-width="2"/><path d="M640 330 L596 330 L640 286 Z" fill="#d6c190" stroke="{INK}" stroke-width="1.5"/>']
b += [pipe(A, B, 14, head=22), pipe(A, C, 14, head=22), pipe(B, C, 14, head=22)]
b += [arrow(84, 170, 184, 170, BLUE, 5, 18), arrow(476, 66, 576, 66, BLUE, 5, 18), arrow(476, 274, 576, 274, BLUE, 5, 18)]
b += [corner(p, n, INK, 21) for p, n in ((A, 'A'), (B, 'B'), (C, 'C'))]
b += [text(130, 152, '100', 24), text(530, 50, '40', 24), text(530, 258, '60', 24)]
b += [text(314, 98, 'x', 30, extra='font-style="italic"'), text(314, 262, 'y', 30, extra='font-style="italic"'), text(480, 180, 'z', 30, extra='font-style="italic"')]
b.append(cat(96, 322, .8))
save('3-map.svg', 680, 346, b, 'A map with the corners A, B and C, the pipes x, y and z, and the numbers 100, 40 and 60 at the edge')

# 4. the easy answer, the ring, and the answer with a minus
b = []
for ox, (x, y, z) in ((28, (40, 60, 0)), (420, (30, 70, -10))):
    A, B, C = (ox+58, 190), (ox+226, 84), (ox+226, 296)
    b += [pipe(A, B, x/4, WATER if x == 30 else '#d98b6a', head=20), pipe(A, C, y/4, head=20)]
    b.append(pipe(C, B, 5, '#2f7fb0', head=22) if z < 0 else pipe(B, C, 4, SOFT))
    b += [arrow(ox-14, 190, ox+34, 190, BLUE, 4, 13), arrow(ox+248, 84, ox+298, 84, BLUE, 4, 13), arrow(ox+248, 296, ox+298, 296, BLUE, 4, 13)]
    b += [corner(p, n, GREEN, 18) for p, n in ((A, 'A'), (B, 'B'), (C, 'C'))]
    b += [text(ox+6, 174, 100, 19), text(ox+272, 70, 40, 19), text(ox+272, 282, 60, 19)]
    b += [text(ox+122, 118, x, 25, RED if x > 30 else INK, extra='font-weight="bold"'), text(ox+122, 278, y, 25, extra='font-weight="bold"'), text(ox+(262 if z >= 0 else 270), 198, z if z >= 0 else '−10', 25, extra='font-weight="bold"')]
for x, y in ((104, 74), (140, 48), (178, 30)):
    b.append(f'<ellipse cx="{x}" cy="{y+22}" rx="7" ry="5" fill="{RED}" transform="rotate(-18 {x} {y+22})"/>'+line(x+6, y+20, x+6, y-6, RED, 2.4)+f'<path d="M{x+6} {y-6} C{x+16} {y-2} {x+16} {y+6} {x+12} {y+12}" fill="none" stroke="{RED}" stroke-width="2.4"/>')
b += [arrow(566, 178, 532, 199, RED, 3, 11), arrow(532, 208, 566, 229, RED, 3, 11), arrow(604, 222, 604, 160, RED, 3, 11), text(576, 211, '10', 19, RED)]
save('4-ring.svg', 760, 370, b, 'Two answers of the three pipes: 40, 60, 0 with a singing pipe, and 30, 70, minus 10 without one')

# the first moment of the play
A, B, C = (96, 150), (290, 60), (290, 240)
b = [pipe(A, B, 13, head=18), pipe(A, C, 3, SOFT), pipe(B, C, 3, SOFT)]
b += [arrow(24, 150, 72, 150, BLUE, 4, 13), arrow(316, 60, 370, 60, BLUE, 4, 13), arrow(316, 240, 370, 240, BLUE, 4, 13)]
b += [corner(p, n, c, 20) for p, n, c in ((A, 'A', RED), (B, 'B', GREEN), (C, 'C', RED))]
b += [text(46, 134, 100, 20), text(343, 46, 40, 20), text(343, 226, 60, 20), text(180, 88, 40, 24), text(180, 222, 0, 24), text(314, 156, 0, 24)]
save('play-still.svg', 420, 300, b, 'Three corners and three pipes; only the corner B is right')
