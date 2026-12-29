"""The pictures of A1 5.5. The maps, the list and the curve are drawn from the numbers of sums.py."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, line, person, save, text

BRASS, VELVET = '#d3a63c', '#a3243b'
THOMAS = ('officer', {'coat': '#2f5a86', 'hair': '#b9b4a8'})


def house(x, y, h, wall='#e6c79a'):
    """A house whose door stands on (x, y)."""
    w = h*.85
    return (f'<rect x="{x-w/2:.1f}" y="{y-h*.62:.1f}" width="{w:.1f}" height="{h*.62:.1f}" fill="{wall}" stroke="{INK}" stroke-width="1.6"/>'
            f'<polygon points="{x-w*.62:.1f},{y-h*.6:.1f} {x:.1f},{y-h:.1f} {x+w*.62:.1f},{y-h*.6:.1f}" fill="#a8492e" stroke="{INK}" stroke-width="1.6"/>'
            f'<rect x="{x-w*.14:.1f}" y="{y-h*.4:.1f}" width="{w*.28:.1f}" height="{h*.4:.1f}" fill="{GREEN}"/>')


def duck(x, y, s=1, d=1):
    return (f'<g transform="translate({x} {y}) scale({s*d} {s})"><path d="M-22 0 C-24 14 18 16 22 2 C16 -4 12 -2 6 -4 C-4 -8 -14 -2 -26 -8 Z" fill="#f4efe2" stroke="{INK}" stroke-width="1.8"/>'
            f'<circle cx="17" cy="-14" r="9" fill="#4f7d63" stroke="{INK}" stroke-width="1.8"/><path d="M25 -15 l12 3 l-12 4 Z" fill="#e0962f"/><circle cx="20" cy="-16" r="1.7" fill="{PAPER}"/><path d="M-10 0 C-2 8 6 6 10 0" fill="none" stroke="{INK}" stroke-width="1.5"/></g>')


# ---- 1: the pond at night
b = ['<rect width="760" height="400" fill="#33455c"/><circle cx="630" cy="70" r="30" fill="#f6ebc4"/><circle cx="643" cy="62" r="26" fill="#33455c"/>']
b += [f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f6ebc4"/>' for x, y, r in ((70, 60, 2), (150, 110, 1.6), (250, 46, 2.2), (330, 96, 1.5), (430, 54, 2), (520, 118, 1.7), (720, 130, 2), (560, 36, 1.5))]
b += [f'<path d="M0 220 C160 190 420 206 760 186 V400 H0 Z" fill="#53684f"/>', *(house(x, y, h, '#8f8574') for x, y, h in ((60, 214, 46), (112, 210, 40), (690, 194, 42)))]
b += ['<ellipse cx="500" cy="318" rx="236" ry="66" fill="#6f8fa8" stroke="#3d4f42" stroke-width="5"/><path d="M590 292 q22 6 44 0 M600 304 q14 4 30 0" stroke="#f6ebc4" stroke-width="3" fill="none"/>']
b += [f'<path d="M{x} {y} q-3 -34 {d} -58" stroke="#7f9a5c" stroke-width="4" fill="none"/><ellipse cx="{x+d}" cy="{y-62}" rx="4" ry="11" fill="#6b4a2f"/>' for x, y, d in ((700, 352, 8), (716, 344, 14), (684, 362, -4))]
b += [duck(430, 306, 1.15, -1), duck(560, 340, 1.15, -1), '<path d="M392 318 q40 10 78 0 M520 354 q40 10 80 0" stroke="#dfe9ee" stroke-width="2" fill="none"/>']
b += ['<ellipse cx="246" cy="372" rx="42" ry="9" fill="#6f8fa8"/>', person(THOMAS, 238, 376, 1.2, 1, -2)]
b += [f'<path d="M278 296 h58 l-8 16 h-42 Z" fill="#c9cdd0" stroke="{INK}" stroke-width="2"/><path d="M274 297 C280 274 334 274 340 297 Z" fill="#d79a4a" stroke="{INK}" stroke-width="2"/><path d="M292 290 l6 -8 M306 288 v-9 M321 290 l-5 -8" stroke="#8a5a2b" stroke-width="2.5"/>']
b += [f'<path d="M190 306 h30 v26 h-30 Z" fill="#8a5a2b" stroke="{INK}" stroke-width="2"/>', line(192, 306, 232, 280, '#6b4426', 4)]
b += [f'<path d="M318 244 l46 -8 l4 26 l-46 8 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>', text(343, 260, '3, 1', 17), line(330, 270, 318, 286, '#d8cba8', 2)]
save('1-pond.svg', 760, 400, b, 'Night at a pond with two ducks; Thomas the postman stands with one foot in the water and holds a pie, and beside it is a paper with the numbers 3, 1')

# ---- 2: one house, two maps
u = 46
b = []


def P(ox, oy, p):
    return ox+u*p[0], oy-u*p[1]


for ox in (44, 364):
    oy = 206
    b.append(f'<rect x="{ox-30}" y="14" width="284" height="240" rx="4" fill="{"#f3ecd9" if ox < 300 else "#ecdcb8"}" stroke="{INK}" stroke-width="2"/>')
    if ox < 300:
        b += [line(ox+u*i, 24, ox+u*i, 244, '#cfc5aa', 5) for i in range(6)]+[line(ox-22, oy-u*j, ox+246, oy-u*j, '#cfc5aa', 5) for j in range(4)]
        way, c = ((0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (4, 1), (4, 2)), (RED,)*4+(BLUE,)*2
    else:
        b.append(f'<clipPath id="map"><rect x="{ox-28}" y="16" width="280" height="236"/></clipPath><g clip-path="url(#map)">')
        for k in range(-8, 13, 2): b += [line(*P(ox, oy, (-2, -2-k)), *P(ox, oy, (7, 7-k)), '#c9ad78', 5), line(*P(ox, oy, (-2, k+2)), *P(ox, oy, (7, k-7)), '#c9ad78', 5)]
        b.append('</g>')
        way, c = ((0, 0), (1, 1), (2, 2), (3, 3), (4, 2)), (GREEN,)*3+(GOLD,)
    b.append(house(*P(ox, oy, (4, 2)), 44))
    b += [arrow(*P(ox, oy, p), *P(ox, oy, q), k, 5, 13) for p, q, k in zip(way, way[1:], c, strict=False)]
    b.append(f'<circle cx="{ox}" cy="{oy}" r="9" fill="{BRASS}" stroke="{INK}" stroke-width="2"/>')
b += [text(158, 284, '(4, 2)', 24), text(478, 284, '(3, 1)', 24)]
save('2-maps.svg', 632, 300, b, 'Two maps side by side with the same house; on the left the way goes four steps to the right and two up, on the right three steps slantwise up and one slantwise down; under them stand (4, 2) and (3, 1)')

# ---- 3: the list
LIST = ((0, 1, 1, 0, 0, 0, 0, 0), (0, 0, 1, -1, 0, 0, 0, 0), (0, 0, 0, 0, 0, 2, 0, 0), (0, 0, 0, 0, -1, 1, 1, 1), (0, 0, 0, 0, 1, 0, 0, 0))
RUNES = ('M0 0 v-18 l10 9 M18 0 v-18 M18 -10 l10 -8 M36 0 l6 -18 l6 18 M58 0 v-18 l8 6 l-8 5', 'M0 -18 l10 18 l10 -18 M30 0 v-18 h9 M30 -9 h8 M50 -18 v18 h9', 'M0 0 l6 -18 l6 18 M3 -7 h7 M22 0 v-18 l9 18 v-18 M42 -9 l12 -9 M42 -9 l12 9 M64 0 v-18',
         'M0 0 v-18 h10 v18 M20 -18 l10 18 M30 -18 l-10 18 M42 0 v-18 l9 9 l9 -9 v18')
b = [f'<rect x="8" y="8" width="604" height="254" rx="10" fill="{VELVET}"/><rect x="26" y="22" width="568" height="226" rx="6" fill="#dfb95c" stroke="#8a6a24" stroke-width="3"/>']
b += [f'<circle cx="{x}" cy="{y}" r="4" fill="#8a6a24"/>' for x in (38, 582) for y in (34, 236)]
cols = [186+38*i for i in range(4)]+[368]+[430+38*i for i in range(3)]
b += [line(334, 38, 334, 232, '#8a6a24', 1.5), line(400, 38, 400, 232, '#8a6a24', 1.5)]
for j, row in enumerate(LIST):
    y = 64+36*j+(14 if j == 4 else 0)
    if j < 4: b.append(f'<path transform="translate(62 {y})" d="{RUNES[j]}" fill="none" stroke="#5a4316" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>')
    b += [text(x, y, str(v).replace('-', '−'), 23, '#4a360f' if v else '#94712a') for x, v in zip(cols, row, strict=True)]
b.append('<polygon points="{}" fill="#f4f1ea" stroke="#5a4316" stroke-width="2"/>'.format(' '.join(f'{x},{y}' for x, y in ((92, 200), (96.5, 209.8), (107.2, 211), (99.3, 218.4), (101.4, 228.9), (92, 223.6), (82.6, 228.9), (84.7, 218.4), (76.8, 211), (87.5, 209.8)))))
save('3-list.svg', 620, 270, b, 'A brass plate under red velvet with five lines; four of them begin with signs that nobody can read, and the last one with a star; behind each stand eight numbers in groups of four, one and three, and behind the star they are 0, 0, 0, 0, then 1, then 0, 0, 0')

# ---- 4: one curve, two crosses
ux, uy, ox, oy = 62, 26, 330, 262


def Q(x, y):
    return ox+ux*x, oy-uy*y


b = [line(ox+ux*i, 14, ox+ux*i, 290, SOFT, 1.2) for i in range(-4, 4)]+[line(60, oy-uy*j, 540, oy-uy*j, SOFT, 1.2) for j in range(0, 10)]
b += [arrow(*Q(-4, 0), *Q(3.2, 0), INK, 2.5, 10), arrow(*Q(0, -1), *Q(0, 9.4), INK, 2.5, 10), arrow(*Q(-4, 2), *Q(2.4, 2), RED, 2.5, 10), arrow(*Q(-1, .4), *Q(-1, 9.4), RED, 2.5, 10)]
pts = [Q(-1+t/20, 2+(t/20)**2) for t in range(-53, 54)]
b.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{BLUE}" stroke-width="5"/>')
b += [f'<circle cx="{Q(-1, 2)[0]}" cy="{Q(-1, 2)[1]}" r="7" fill="{RED}" stroke="{INK}" stroke-width="2"/><circle cx="{ox}" cy="{oy}" r="6" fill="{INK}"/>']
b += [f'<rect x="{x}" y="{y}" width="92" height="32" rx="5" fill="{PAPER}" stroke="{c}" stroke-width="2.5"/>'+text(x+46, y+23, t, 19, c) for x, y, t, c in ((432, 246, '(3, 2, 1)', INK), (86, 194, '(2, 0, 1)', RED))]
save('4-curve.svg', 600, 300, b, 'A blue curve that has its lowest point at the middle of a red cross; a black cross lies further down on the right; at the black cross stands (3, 2, 1) and at the red one (2, 0, 1)')

# ---- the play, standing still
s, ox, oy = 40, 60, 180
b = ['<rect width="420" height="250" fill="#f3ecd9"/>', *(line(20+s*i, 8, 20+s*i, 242, '#ddd3b8', 1.6) for i in range(11)), *(line(8, 20+s*j, 412, 20+s*j, '#ddd3b8', 1.6) for j in range(6))]
b.append(house(ox+4*s, oy-2*s, 40))
way = ((0, 0), (1, 1), (2, 2), (3, 3), (4, 2))
b += [arrow(ox+s*p[0], oy-s*p[1], ox+s*q[0], oy-s*q[1], c, 5, 13) for p, q, c in zip(way, way[1:], (GREEN, GREEN, GREEN, GOLD), strict=False)]
b += [f'<circle cx="{ox}" cy="{oy}" r="8" fill="{BRASS}" stroke="{INK}" stroke-width="2"/>', f'<rect x="300" y="186" width="92" height="40" rx="6" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>', text(346, 214, '(3, 1)', 24)]
save('play-still.svg', 420, 250, b, 'A map with a house; a way of three steps slantwise up and one slantwise down leads to its door, and beside it stands (3, 1)')
