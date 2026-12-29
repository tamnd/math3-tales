"""The pictures of D1 1.5. The council is the one of sums.py: ten members, fifteen committees, a colour for each member."""
from itertools import combinations, product

from kit import GOLD, INK, PAPER, RED, SOFT, WOOD, cat, line, person, save, text

MEMBERS = list(combinations(range(5), 2))
STARS = [[m for m in MEMBERS if p in m] for p in range(5)]
TRIANGLES = [[m for m in MEMBERS if set(m) <= set(t) or not set(m) & set(t)] for t in combinations(range(5), 3)]
COMMITTEES = STARS[:2] + TRIANGLES[:5] + STARS[2:4] + TRIANGLES[5:] + STARS[4:]
GRID = [[m in c for c in COMMITTEES] for m in MEMBERS]
COL = ('#c2410c', '#1d4ed8', '#4d7c5a', '#d9a41c', '#7a5aa0', '#be185d', '#3d9aa8', '#8a5a2b', '#5b626c', '#8f9a3c')


def card(x, y, c, w=20, h=14):
    return f'<rect x="{x-w/2:.1f}" y="{y-h/2:.1f}" width="{w}" height="{h}" rx="2" fill="{c}" stroke="{INK}" stroke-width="1"/><path d="M{x-w*.3:.1f} {y:.1f} H{x+w*.3:.1f}" stroke="#fff" stroke-width="2"/>'


def table(kind, x, y, s, c):
    """A table seen a little from above, with one card on it."""
    top = {'round': '<ellipse cx="0" cy="-30" rx="26" ry="9" fill="#c79a63" stroke="#6d4f30" stroke-width="1.6"/>',
           'square': '<path d="M-22 -37 H22 L27 -23 H-27 Z" fill="#b98a55" stroke="#6d4f30" stroke-width="1.6" stroke-linejoin="round"/>',
           'green': '<path d="M-22 -37 H22 L27 -23 H-27 Z" fill="#4d7c5a" stroke="#2f5140" stroke-width="1.6" stroke-linejoin="round"/>',
           'long': '<path d="M-26 -36 H26 L31 -24 H-31 Z" fill="#9fb0ba" stroke="#55636d" stroke-width="1.6" stroke-linejoin="round"/>',
           'ducks': '<path d="M-15 -26 H15 L18 -16 H-18 Z" fill="#f4e6b8" stroke="#8a6a2c" stroke-width="1.6" stroke-linejoin="round"/><path d="M-13 -10 q3 4 7 0 l3 -4 l-3 -1 l-2 3 Z M5 -10 q3 4 7 0 l3 -4 l-3 -1 l-2 3 Z" fill="#e2b320"/>'}[kind]
    low = kind == 'ducks'
    legs = ('<path d="M0 -24 V0 M-12 0 H12" stroke="#6d4f30" stroke-width="4"/>' if kind == 'round' else
            f'<path d="M-{14 if low else 22} -{18 if low else 24} V0 M{14 if low else 22} -{18 if low else 24} V0" stroke="#6d4f30" stroke-width="3.4"/>')
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.3f})">{legs}{top}{card(0, -27 if low else -36, c, 18, 13)}</g>'


# ---- 1: sixty tables
b = ['<rect width="760" height="508" fill="#dfe8ee"/><rect y="150" width="760" height="358" fill="#e6dcc6"/>']
for x, w, h, c in ((0, 120, 128, '#d9b8a0'), (120, 96, 146, '#c9d0b0'), (544, 110, 138, '#e3cf9c'), (654, 106, 120, '#b9c7d4')):
    b += [f'<rect x="{x}" y="{152-h}" width="{w}" height="{h}" fill="{c}" stroke="{SOFT}"/>', *(f'<rect x="{x+18+d}" y="{170-h}" width="22" height="30" fill="#fff" stroke="{SOFT}"/>' for d in (0, w-58))]
b += [f'<rect x="216" y="14" width="328" height="138" fill="#f3e3c4" stroke="{SOFT}"/><path d="M216 78 H544 L556 104 H204 Z" fill="#fff" stroke="{SOFT}"/>', *(f'<path d="M{216+82*i} 78 h41 l{(i-3.5)*1.6+6:.1f} 26 h-44 Z" fill="{RED}" opacity=".75"/>' for i in range(4)),
      f'<rect x="352" y="104" width="56" height="48" fill="#7b5a3a"/><rect x="236" y="108" width="100" height="36" fill="#fff" stroke="{SOFT}"/><rect x="424" y="108" width="100" height="36" fill="#fff" stroke="{SOFT}"/>',
      *(f'<ellipse cx="{x}" cy="135" rx="13" ry="7" fill="#c98f4a" stroke="#8a5a2b"/>' for x in (254, 286, 318, 442, 474, 506)),
      '<path d="M334 60 C326 30 350 26 380 26 C410 26 434 30 426 60 Z" fill="#c98f4a" stroke="#8a5a2b" stroke-width="3"/><path d="M356 34 l-8 16 M376 32 l-8 18 M396 32 l-8 18 M414 35 l-8 15" stroke="#f3d9a6" stroke-width="5" stroke-linecap="round"/>']
SPECIAL = {(5, 2): 'green', (4, 7): 'long', (5, 5): 'ducks'}
for r in range(6):
    s, y = .72+.075*r, 190+38*r
    for i in range(10):
        b += [table(SPECIAL.get((r, i), ('round', 'square')[(3*i+r*r) % 5 % 2]), 380+(i-4.5)*(58+4.3*r), y, s, COL[i])]
b += [person('oliver', 600, 496, .92, -1, 40), cat(150, 494, .8)]
save('5-square.svg', 760, 508, b, 'A square full of tables, in six rows of ten, between a bakery and Oliver. On each table is one card, and in each row the ten cards have ten different colours')

# ---- 2: the same cards, by members and by committees
b = [text(110, 34, '10 · 6', 27), text(560, 34, '15 · 4', 27), text(268, 236, '= 60 =', 27)]
for r, i in product(range(10), range(6)): b += [card(33+31*i, 66+35*r, COL[r], 26, 20)]
for k, com in enumerate(COMMITTEES):
    x, y = 392+84*(k % 5), 104+122*(k//5)
    b += [f'<circle cx="{x}" cy="{y}" r="38" fill="#ead2a6" stroke="#6d4f30" stroke-width="1.6"/>']
    b += [card(x+14.5*dx, y+11.5*dy, COL[MEMBERS.index(m)], 26, 20) for m, (dx, dy) in zip(com, ((-1, -1), (1, -1), (-1, 1), (1, 1)), strict=True)]
save('5-cards.svg', 780, 406, b, 'Sixty cards. On the left they lie in ten rows of six, and each row has one colour. On the right the same cards lie on fifteen round tables, four on each table, and the four colours are always different')

# ---- 3: five for each
b, at = [], 0
for k in range(13):
    x, y = 62+106*(k % 7), 66+118*(k//7)
    b += [f'<circle cx="{x}" cy="{y}" r="27" fill="#ead2a6" stroke="#6d4f30" stroke-width="1.6"/>']
    for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0)):
        full = at < 50
        b += [f'<rect x="{x+39*dx-9}" y="{y+39*dy-9}" width="18" height="18" rx="5" fill="{COL[at % 10] if full else "#fff"}" stroke="{INK if full else RED}" stroke-width="{1.2 if full else 2.4}"{"" if full else " stroke-dasharray=" + chr(34) + "4 3" + chr(34)}/>']
        if full: b += [card(x+15*dx, y+15*dy, COL[at % 10], 14, 10)]
        at += 1
save('5-half.svg', 760, 244, b, 'Thirteen round tables from above. Twelve have four chairs with a person and a card at each. At the last one two chairs are taken and two are empty')

# ---- 4: the counting room
def clerk(kind, x, y, look):
    """Sitting at a desk. The row clerk is broad, the column clerk is tall."""
    broad = kind == 'row'
    top, w, c = (-92, 27, '#6b5b4a') if broad else (-122, 14, '#4a6a78')
    g = f'<path d="M-{w+12} -108 V0 M-{w+12} -40 H{w-2} V0" fill="none" stroke="#6d4f30" stroke-width="6" stroke-linecap="round"/>'
    g += f'<path d="M4 -40 H{w+20} V-3 h9" fill="none" stroke="#3b3a36" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"/><path d="M-{w*.7:.0f} {top+22} H{w*.6:.0f} L{w} -36 H-{w} Z" fill="{c}" stroke="{c}" stroke-width="9" stroke-linejoin="round"/>'
    g += f'<path d="M2 {top+30} L{w+13} -62 L{w+36} -68" fill="none" stroke="{PAPER}" stroke-width="13" stroke-linejoin="round" stroke-linecap="round"/><path d="M2 {top+30} L{w+13} -62" stroke="{c}" stroke-width="10" stroke-linecap="round"/><path d="M{w+13} -62 L{w+34} -68" stroke="#2b2a2e" stroke-width="10" stroke-linecap="round"/><circle cx="{w+38}" cy="-69" r="5" fill="#f0cba8"/>'
    g += f'<circle cx="2" cy="{top}" r="{17 if broad else 15}" fill="#f0cba8"/>'
    g += (f'<path d="M-15 {top+4} C-20 {top-14} -8 {top-18} -3 {top-16} C-8 {top-6} -8 {top} -15 {top+4} Z" fill="#8d8a86"/><path d="M8 {top+7} q8 -4 14 2 q-8 3 -14 -2" fill="#8d8a86"/>' if broad else
          f'<path d="M-13 {top+5} C-20 {top-18} 12 {top-24} 17 {top-5} C6 {top-8} -4 {top-8} -13 {top+5} Z" fill="#8d4a2a"/><circle cx="-9" cy="{top-13}" r="8" fill="#8d4a2a"/>')
    return f'<g transform="translate({x} {y}) scale({look} 1)">{g}<circle cx="8" cy="{top-1}" r="1.7" fill="{INK}"/><circle cx="14" cy="{top-1}" r="1.7" fill="{INK}"/></g>'


def desk(x, y, look, n):
    g = f'<path d="M0 -62 H92 M10 -62 V0 M84 -62 V0" stroke="{WOOD}" stroke-width="9" fill="none"/>'
    slip = f'<rect x="{x+look*58-30}" y="{y-116}" width="60" height="44" rx="2" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'+text(x+look*58, y-85, n, 29)
    return f'<g transform="translate({x} {y}) scale({look} 1)">{g}</g>{slip}'


def spot(u, v):
    """The point of the sheet at u from left to right and v from the far edge to the near edge."""
    left, right = 176-62*v, 584+62*v
    return left+(right-left)*u, 262+134*v


b = ['<rect width="760" height="440" fill="#efe3cd"/><rect y="236" width="760" height="204" fill="#b9966b"/>', *(line(0, y, 760, y, '#dfcfb2', 1.5) for y in range(46, 236, 48))]
b += [f'<rect x="620" y="24" width="112" height="136" fill="#cfe3ee" stroke="{WOOD}" stroke-width="9"/><path d="M676 24 V160 M620 92 H732" stroke="{WOOD}" stroke-width="5"/><circle cx="650" cy="56" r="15" fill="{GOLD}"/>']
b += [desk(268, 226, -1, 60), clerk('row', 322, 226, -1), desk(470, 226, 1, 56), clerk('column', 424, 226, 1)]
b += ['<path d="M150 252 H610 L690 408 H70 Z" fill="#a5774a" stroke="#6d4f30" stroke-width="2"/><path d="M70 408 H690 V424 H70 Z" fill="#8a6038" stroke="#6d4f30" stroke-width="2"/>']
p = [spot(*q) for q in ((0, 0), (1, 0), (1, 1), (0, 1))]
b += [f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="#fff" stroke="{SOFT}" stroke-width="1.5"/>']
b += ['<polygon points="{}" fill="#fbe08a" opacity=".85"/>'.format(' '.join(f'{x:.1f},{y:.1f}' for x, y in (spot(13.8/15, 0), spot(1, 0), spot(1, 1), spot(13.8/15, 1))))]
b += [line(*spot(k/15, 0), *spot(k/15, 1), '#c4bcab', 1.1) for k in range(1, 15)] + [line(*spot(0, k/10), *spot(1, k/10), '#c4bcab', 1.1) for k in range(1, 10)]
for r, c in product(range(10), range(14)):
    if GRID[r][c]:
        (x1, y1), (x2, y2), (x3, y3), (x4, y4) = (spot((c+du)/15, (r+dv)/10) for du, dv in ((.25, .2), (.75, .8), (.75, .2), (.25, .8)))
        b += [line(x1, y1, x2, y2, RED, 2.4), line(x3, y3, x4, y4, RED, 2.4)]
(x0, y0), (x1, y1) = spot(14.5/15, .22), spot(14.5/15, .84)
b += [f'<path d="M{x1:.1f} {y1:.1f} q14 24 -6 30 q-16 3 -20 -8" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/><path d="M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}" stroke="{INK}" stroke-width="30" stroke-linecap="round"/>',
      f'<path d="M{x0-9:.1f} {y0:.1f} l-11 -26 M{x0+9:.1f} {y0:.1f} l-9 -27 M{x1-8:.1f} {y1:.1f} l5 24 M{x1+9:.1f} {y1:.1f} l7 20" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>',
      f'<path d="M{x0-14:.1f} {y0-14:.1f} l-3 -17 l12 8 h8 l11 -9 l-1 18 Z" fill="{INK}"/><circle cx="{x0:.1f}" cy="{y0-9:.1f}" r="15" fill="{INK}"/><path d="M{x0-9:.1f} {y0-9:.1f} q3 3 6 0 M{x0+3:.1f} {y0-9:.1f} q3 3 6 0" fill="none" stroke="#fff" stroke-width="1.7" stroke-linecap="round"/>']
save('5-cat.svg', 760, 440, b, 'Two clerks sit back to back at their desks. The slip of the broad one says 60, and the slip of the tall one says 56. In front of them is a table with a large sheet of crosses. A cat sleeps in the sun, exactly on the last column')


# ---- 5 and 6: sheets with two sets of sums
def sheet(rows, box, x0, y0, left, top, glow=None):
    m, n = len(rows), len(rows[0])
    out = [f'<rect x="{x0}" y="{y0}" width="{n*box}" height="{m*box}" fill="#fff" stroke="{INK}" stroke-width="2"/>']
    if glow is not None: out += [f'<rect x="{x0+glow*box}" y="{y0}" width="{box}" height="{m*box}" fill="#fbe08a"/>']
    out += [line(x0+k*box, y0, x0+k*box, y0+m*box, '#c4bcab', 1.2) for k in range(1, n)] + [line(x0, y0+k*box, x0+n*box, y0+k*box, '#c4bcab', 1.2) for k in range(1, m)]
    d = box*.24
    for r, c in product(range(m), range(n)):
        if rows[r][c]:
            x, y = x0+(c+.5)*box, y0+(r+.5)*box
            out += [line(x-d, y-d, x+d, y+d, INK, 3), line(x-d, y+d, x+d, y-d, INK, 3)]
    out += [left(x0-box*.62, y0+(r+.5)*box, r) for r in range(m)]+[top(x0+(c+.5)*box, y0-box*.5, c) for c in range(n) if top]
    out += [text(x0+n*box+box*.62, y0+(r+.5)*box+8, sum(rows[r]), 23, RED) for r in range(m)]
    out += [text(x0+(c+.5)*box, y0+m*box+box*.82, sum(q[c] for q in rows), 23, '#1d4ed8') for c in range(n)]
    x, y = x0+n*box+box*.72, y0+m*box+box*.72
    return out+[f'<circle cx="{x}" cy="{y}" r="22" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/>', text(x, y+8, sum(map(sum, rows)), 23)]


b = sheet(GRID, 36, 56, 14, lambda x, y, r: card(x, y, COL[r], 28, 20), None, 14)
save('5-grid.svg', 654, 432, b, 'A sheet with ten rows and fifteen columns and sixty crosses. At the end of each row stands 6, under each column stands 4, and in the corner stands 60')
b = sheet([[k % j == 0 for j in range(1, 13)] for k in range(1, 13)], 34, 52, 44, lambda x, y, r: text(x, y+7, r+1, 20), lambda x, y, c: text(x, y+7, c+1, 20))
save('5-twelve.svg', 518, 508, b, 'A square of 12 by 12 boxes with a cross wherever the number of the column goes into the number of the row. The rows give 1, 2, 2, 3, 2, 4, 2, 4, 3, 4, 2 and 6, and the columns give 12, 6, 4, 3, 2, 2 and six times 1. Both give 35')

# ---- the still picture of the play
b = [f'<rect x="{60+58*c}" y="{14+58*r}" width="54" height="54" rx="6" fill="#fff" stroke="{SOFT}" stroke-width="2"/>' for r, c in product(range(4), range(4))]
for r, c in ((0, 0), (0, 1), (0, 2), (1, 3), (2, 0)):
    x, y = 87+58*c, 41+58*r
    b += [line(x-12, y-12, x+12, y+12, RED, 5), line(x-12, y+12, x+12, y-12, RED, 5)]
b += [card(30, 41+58*r, COL[r], 34, 24) for r in range(4)] + [text(314, 50+58*r, n, 27, RED) for r, n in enumerate((3, 2, 2, 1))] + [text(87+58*c, 278, 2, 27, '#1d4ed8') for c in range(4)]
b += [person('alice', 374, 268, .98, -1, 34)]
save('play-still.svg', 418, 292, b, 'A square with four rows and four columns and five crosses in it. At the ends of the rows stand 3, 2, 2, 1, and under the columns stands 2 each time. Alice points at it')
