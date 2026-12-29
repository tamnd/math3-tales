"""The pictures of F1 2.4. The five doors and the five keys of the grid are the ones of sums.py."""
from kit import GOLD, INK, PAPER, WOOD, arrow, cat, line, person, save, text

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


def key(x, y, teeth, s=1.0, turn=0, c=GOLD):
    """A key that lies with its ring at (x, y); the three teeth have heights from 1 to 5."""
    g = f'<circle cx="0" cy="0" r="9" fill="none" stroke="{INK}" stroke-width="7"/><circle cx="0" cy="0" r="9" fill="none" stroke="{c}" stroke-width="4.6"/><rect x="11" y="-3" width="52" height="6" fill="{c}" stroke="{INK}" stroke-width="1.2"/>'
    g += ''.join(f'<rect x="{31+i*11}" y="2" width="8" height="{2+h*3.4:.1f}" fill="{c}" stroke="{INK}" stroke-width="1.2"/>' for i, h in enumerate(teeth))
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({s})">{g}</g>'


def bucket(x, y, s=1.0):
    """A bucket full of keys; (x, y) is the middle of its base."""
    g = ''.join(key(a, -34+b, t, .5, r) for a, b, t, r in ((-12, 0, (2, 4, 1), -70), (0, -4, (3, 1, 5), -95), (11, 0, (5, 2, 2), -110), (-4, 2, (1, 3, 4), -50), (6, 2, (4, 4, 2), -130)))
    g += f'<path d="M-22 -36 L22 -36 L16 0 L-16 0 Z" fill="#8f979c" stroke="{INK}" stroke-width="1.4"/><path d="M-20 -26 H20 M-17 -8 H17" stroke="#6d757a" stroke-width="2"/><path d="M-21 -34 C-18 -70 18 -70 21 -34" fill="none" stroke="{INK}" stroke-width="2"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


GREEN, RED = '#4d7c5a', '#c2410c'


def tick(x, y, s=1.0): return f'<path d="M{x-9*s:.1f} {y} l{7*s:.1f} {8*s:.1f} l{13*s:.1f} {-18*s:.1f}" fill="none" stroke="{GREEN}" stroke-width="{5*s:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'


def cross(x, y, s=1.0): return line(x-8*s, y-8*s, x+8*s, y+8*s, RED, 5*s)+line(x+8*s, y-8*s, x-8*s, y+8*s, RED, 5*s)


def rack(x, y, w, tools):
    """A board on the wall with nails, and on each nail a key or a file."""
    g = f'<rect x="{x}" y="{y}" width="{w}" height="12" rx="3" fill="{WOOD}" stroke="{INK}"/>'
    for i in range(tools):
        a = x+18+i*(w-36)/(tools-1)
        g += f'<path d="M{a:.0f} {y+6} v12" stroke="{INK}" stroke-width="2.4"/><path d="M{a:.0f} {y+18} v{26+i*7 % 13}" stroke="{WOOD}" stroke-width="7" stroke-linecap="round"/><path d="M{a:.0f} {y+44+i*7 % 13} v{22+i*5 % 11}" stroke="#a9b0b5" stroke-width="5"/>'
    return g


def sitting(who, x, y, s, look, arm, hip, legs, seat=0):
    """A person who sits: the legs are cut off at the hip and drawn forward; seat is the height of the seat, 0 = the floor."""
    down = f'M2 {-seat-5} H26 V-3 H33' if seat else 'M2 -5 H38 v-7'
    return f'<clipPath id="sit-{who}"><rect x="-70" y="{-hip-160}" width="140" height="160"/></clipPath><g transform="translate({x} {y}) scale({s*look} {s})"><g transform="translate(0 {hip-seat})"><g clip-path="url(#sit-{who})">{person(who, 0, 0, 1, 1, arm)}</g></g><path d="{down}" fill="none" stroke="{legs}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></g>'


# ---- 1: a wet Thursday in the shop
b = ['<rect width="760" height="400" fill="#c9b48c"/><path d="M0 300 H760 V400 H0 Z" fill="#8a6b4a"/>', *(line(0, y, 760, y, '#775a3c', 1.4) for y in (326, 358))]
b += [f'<rect x="36" y="48" width="170" height="128" fill="#8fa3b3" stroke="{INK}" stroke-width="3"/>', *(line(x, y, x-7, y+22, '#dfe9ee', 2) for x, y in ((62, 58), (96, 84), (76, 128), (128, 60), (150, 104), (186, 70), (118, 138), (176, 142), (58, 98), (194, 112))), line(121, 48, 121, 176, INK, 3), line(36, 112, 206, 112, INK, 3), f'<rect x="28" y="174" width="186" height="10" fill="{WOOD}" stroke="{INK}"/>']
b += [rack(262, 60, 210, 7), door(664, 300, 78, 176, '#35557a'), f'<path d="M690 112 q13 -26 26 0 Z" fill="{GOLD}" stroke="{INK}"/><circle cx="703" cy="115" r="4" fill="{INK}"/>']
b += [person('dealer', 624, 300, 1.12, -1, -8), kennax(462, 292, 1.2, -1, 8)]
b += [f'<rect x="286" y="206" width="280" height="16" rx="3" fill="#a9794a" stroke="{INK}"/><rect x="298" y="222" width="256" height="100" fill="#8f6238" stroke="{INK}"/><path d="M362 222 V322 M426 222 V322 M490 222 V322" stroke="#6f4a28" stroke-width="2"/>', paper(334, 184, -4), paper(376, 184, 5), f'<rect x="506" y="184" width="44" height="22" rx="4" fill="#8f2f3f" stroke="{INK}"/><rect x="502" y="180" width="52" height="8" rx="3" fill="#a94a58" stroke="{INK}"/>']
b += [f'<rect x="40" y="318" width="76" height="46" fill="#a9794a" stroke="{INK}"/><path d="M40 332 H116 M40 350 H116" stroke="#6f4a28" stroke-width="2"/>', sitting('abel', 78, 366, 1.06, 1, 0, 30, '#3b3a36', 44)]
b += [bucket(262, 386, 1.2), person('alice', 200, 386, 1.2, 1, 22), key(304, 374, (2, 3, 4), .8, -6), sitting('oliver', 424, 388, 1.2, -1, 4, 40, '#4a4a55')]
b += ['<path transform="translate(22 0)" d="M470 384 q-4 -18 8 -20 l-1 -9 l7 6 l6 -6 l1 9 q10 3 7 20 M498 382 q16 2 13 -14" fill="none" stroke="#54402c" stroke-width="3.4" stroke-linecap="round"/>']
save('1-shop.svg', 760, 400, b, 'The shop of the locksmith on a rainy day; two papers lie side by side on the counter, the locksmith and a man with a hat look at them; on the floor Alice stands by a bucket of keys and has put one key down, and Oliver sits opposite and has drawn a cat with a wet finger; the professor sits on a box under the window')

# ---- 2: the two games
b = ['<rect width="760" height="380" fill="#fffdf7"/><rect x="8" y="8" width="366" height="364" rx="10" fill="#e4ebdf"/><rect x="386" y="8" width="366" height="364" rx="10" fill="#f0dfd4"/>']
b += [text(82, 48, '1', 26), text(250, 48, '2', 26), text(470, 48, '1', 26), text(642, 48, '2', 26), text(120, 47, '∀', 26, '#1d4ed8'), text(288, 47, '∃', 26, '#8a6a1c'), text(508, 47, '∃', 26, '#8a6a1c'), text(680, 47, '∀', 26, '#1d4ed8')]
for i, (d, k) in enumerate(((7, (2, 3, 4)), (12, (5, 1, 4)), (8, (3, 1, 2)))):
    y = 158+i*100
    b += [door(72, y, 46, 86, DOORS[(d+1) % 6], str(d)), arrow(136, y-42, 196, y-42, INK, 3, 13), key(222, y-50, k, 1.12), tick(330, y-42, 1.1)]
b.append(key(424, 204, (2, 3, 4), 1.35))
for d, y in ((7, 158), (12, 258), (8, 358)):
    ok = d == 7
    b += [arrow(530, 212+(y-258)*.18, 612, y-46, INK, 3, 13), door(630, y, 46, 86, DOORS[(d+1) % 6], str(d), ok), tick(712, y-42, 1.1) if ok else cross(712, y-42, 1.1)]
save('2-games.svg', 760, 380, b, 'Two halves; on the left the doors 7, 12 and 8 come first, and from each door an arrow goes to its own key; on the right one key comes first, and arrows go from it to the doors 7, 12 and 8; it opens only door 7')

# ---- 3: the grid of the town and the grid of another town
DS, KS = (4, 5, 7, 8, 12), ((2, 3, 4), (3, 1, 2), (5, 1, 4), (2, 3, 1), (4, 3, 2))
TOWN, OTHER = ('11100', '00010', '01001', '00100', '00000'), ('01000', '00100', '11111', '10010', '00000')


def grid(x0, y0, rows, heads, keys):
    g, full = '', [r for r in range(5) if '0' not in rows[r]]
    for r in range(5):
        for c in range(5):
            x, y = x0+c*48, y0+r*48
            g += f'<rect x="{x}" y="{y}" width="48" height="48" fill="{"#f3d58a" if r in full else "#fff"}" stroke="{INK}" stroke-width="1.2"/>'+(f'<circle cx="{x+24}" cy="{y+24}" r="11" fill="{GREEN}" stroke="{INK}"/>' if rows[r][c] == '1' else '')
        g += key(x0-74, y0+r*48+17, keys[r], .92)
    return g+''.join(door(x0+c*48+9, y0-12, 30, 50, DOORS[(d+1) % 6], str(d) if heads else None) for c, d in enumerate(DS))


b = ['<rect width="760" height="336" fill="#fffdf7"/>', grid(98, 78, TOWN, True, KS), grid(484, 78, OTHER, False, ((1, 4, 2), (3, 3, 5), (5, 2, 1), (2, 1, 1), (4, 5, 3))), line(376, 24, 376, 316, '#cbbfa6', 2)]
save('3-grid.svg', 760, 336, b, 'Two tables with five doors above and five keys at the side; on the left each column has a dot and no row is full; on the right the third row is full and yellow, and so each column has a dot')

# ---- 4: Thursday evening
b = ['<rect width="720" height="380" fill="#6b5a4c"/><path d="M0 296 H720 V380 H0 Z" fill="#4d3b2c"/>', *(f'<circle cx="372" cy="104" r="{r}" fill="#e7b75e" opacity="{o}"/>' for r, o in ((190, .14), (128, .16), (74, .24)))]
b += [f'<rect x="42" y="54" width="150" height="126" fill="#1f2a44" stroke="{INK}" stroke-width="3"/>', *(line(x, y, x-6, y+18, '#6f86a8', 2) for x, y in ((62, 64), (90, 96), (74, 134), (140, 70), (166, 108), (128, 142), (182, 66))), f'<rect x="104" y="116" width="66" height="34" fill="#2f6b3e" stroke="{INK}"/><rect x="112" y="122" width="13" height="12" fill="{LIT}"/><rect x="131" y="122" width="13" height="12" fill="{LIT}"/><rect x="150" y="122" width="13" height="12" fill="{LIT}"/><circle cx="118" cy="153" r="5" fill="{INK}"/><circle cx="156" cy="153" r="5" fill="{INK}"/>', line(117, 54, 117, 116, INK, 3)]
b += [line(372, 0, 372, 78, '#26211f', 2.6), f'<path d="M346 96 Q350 74 372 74 Q394 74 398 96 Z" fill="#2f4a44" stroke="{INK}"/><circle cx="372" cy="100" r="9" fill="{LIT}"/>', f'<rect x="484" y="60" width="190" height="12" rx="3" fill="{WOOD}" stroke="{INK}"/>', *(f'<path d="M{x} 66 v13" stroke="#26211f" stroke-width="3"/><rect x="{x-6}" y="84" width="12" height="54" rx="4" fill="#7d6a58"/>' for x in range(504, 670, 26))]
b += [kennax(330, 344, 1.5, 1, 24), f'<rect x="414" y="238" width="250" height="16" rx="3" fill="#a9794a" stroke="{INK}"/><rect x="430" y="254" width="14" height="92" fill="#8f6238" stroke="{INK}"/><rect x="634" y="254" width="14" height="92" fill="#8f6238" stroke="{INK}"/>']
b += [*(f'<path d="M{x} 210 L{x+t} 150" stroke="#c9cdd2" stroke-width="6"/><path d="M{x+t*.55:.0f} 177 L{x+t} 150" stroke="{WOOD}" stroke-width="9" stroke-linecap="round"/>' for x, t in ((522, -8), (546, 3), (568, -3), (592, 9), (614, 4))), f'<path d="M500 190 H640 L632 238 H508 Z" fill="#b98a52" stroke="{INK}" stroke-width="1.6"/><path d="M503 206 H637 M506 222 H634" stroke="#7d5a34" stroke-width="2"/>']
b += ['<path d="M399 188 q-6 12 -3 24" fill="none" stroke="#d9c9a4" stroke-width="2.4"/>', key(396, 219, (1, 3, 1), .55, 82), cat(220, 352, .9), bucket(258, 356, 1.0)]
save('4-packing.svg', 720, 380, b, 'Evening in the shop; the locksmith stands under the lamp beside a box full of files, and in her hand is a small key on a string; the nails on the wall are empty; through the window one sees the train with its lights on in the rain')

# ---- the play, standing still
b = ['<rect width="420" height="236" fill="#e9e2d0"/>']
for c, d in enumerate(DS): b.append(door(158+c*44, 48, 26, 40, DOORS[(d+1) % 6], str(d)))
for r in range(4):
    b.append(key(62, 68+r*42, KS[r], .86))
    for c in range(5):
        b.append(f'<rect x="{149+c*44}" y="{56+r*42}" width="44" height="42" fill="{"#f3d58a" if c == 2 else "#fff"}" stroke="{INK}"/>'+(f'<circle cx="{171+c*44}" cy="{77+r*42}" r="10" fill="{GREEN}" stroke="{INK}"/>' if TOWN[r][c] == '1' else ''))
save('play-still.svg', 420, 236, b, 'A table with five doors above and four keys at the side; the column of door 7 is yellow, and there are dots where a key opens a door')
