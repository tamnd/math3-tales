"""The pictures of A1 12.4: the bowl from above with the marble and the paw, twenty-four ways, the tub, the bowl, the gutter and the saddle."""
from kit import *

UMBER = ('clara', dict(coat='#a8492e', hair='#2f2320'))
FRED = ('bernard', dict(coat='#5f7480', hair='#8d8a86'))
CLAY, CLAY2 = '#d2a57c', '#b98a5e'
RING = '#5b7fb5'


def curve(pts, c=INK, w=2.0, extra='fill="none"'):
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'


def polar(ox, oy, r, d):
    """The point r away from the middle in the direction d, in degrees, for y to the top."""
    return ox + r * round(cos(radians(d)), 9), oy - r * round(sin(radians(d)), 9)


def marble(x, y, r=11):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#3f8285" stroke="{INK}" stroke-width="1.6"/><circle cx="{x-r*.3:.1f}" cy="{y-r*.35:.1f}" r="{r*.26:.1f}" fill="#fff"/>'


def bowl(x, y, s=1.0, ring=True, extra=''):
    """A bowl from the side; (x, y) is the middle of its foot."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s}) {extra}"><path d="M-30 -30 C-28 -8 -16 0 -10 0 L10 0 C16 0 28 -8 30 -30 Z" fill="{CLAY}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
    return g + f'<ellipse cx="0" cy="-30" rx="30" ry="7" fill="{CLAY2}" stroke="{INK}" stroke-width="2"/>' + ('<ellipse cx="0" cy="-29" rx="21" ry="4" fill="none" stroke="' + RING + '" stroke-width="2.4"/>' if ring else '') + '</g>'


# ---- 1. the bowl from above
b = ['<rect width="640" height="430" fill="#c9a877"/>'] + [line(0, y, 640, y, '#b99663', 1.6) for y in (72, 158, 244, 330, 416)]
ox, oy = 300, 214
b += [f'<circle cx="{ox}" cy="{oy}" r="196" fill="{CLAY}" stroke="{INK}" stroke-width="3"/><circle cx="{ox}" cy="{oy}" r="180" fill="#dcb58f" stroke="{CLAY2}" stroke-width="2"/><circle cx="{ox}" cy="{oy}" r="164" fill="none" stroke="{RING}" stroke-width="9"/>']
b += [line(ox - 118, oy, ox + 118, oy, '#8a5f3a', 4), line(ox, oy - 118, ox, oy + 118, '#8a5f3a', 4)]
for x, y in ((1, 0), (-1, 0), (0, 1), (0, -1)): b += [arrow(ox + 98 * x + 13 * y, oy - 98 * y + 13 * x, ox + 30 * x + 13 * y, oy - 30 * y + 13 * x, GREEN, 4, 13)]
b += [arrow(*polar(ox, oy, 22, -45), *polar(ox, oy, 120, -45), RED, 5, 17), arrow(*polar(ox, oy, 22, 135), *polar(ox, oy, 140, 135), RED, 5, 17)]
b += [f'<circle cx="{ox}" cy="{oy}" r="5" fill="#8a5f3a"/>', marble(*polar(ox, oy, 141, -45), 14)]
x, y = polar(ox, oy, 176, -45)
b += [f'<path d="M640 430 L640 330 C590 330 540 326 500 334 C470 326 446 340 450 362 C452 386 480 388 502 382 C540 404 580 430 600 430 Z" fill="{INK}"/>', paw(474, 358, 2.1, '#d99a94')]
save('1-paw.svg', 640, 430, b, 'A bowl from above with a cross in its bottom and a blue ring. Green arrows on the two lines of the cross point to the middle. Red arrows on one line between them point away, and there a marble lies at the wall, beside the paw of a black cat')

# ---- 2. twenty-four ways
b = []
ox, oy, U = 230, 226, 200
for i in range(24):
    d = 15 * i
    u, v = round(cos(radians(d)), 9), round(sin(radians(d)), 9)
    q = round(u * u + 4 * u * v + v * v, 6)
    c = GREEN if q > 0 else RED if q < 0 else '#9b968a'
    own = d % 90 == 0
    b += [arrow(*polar(ox, oy, 30, d), *polar(ox, oy, U - 14, d), c, 7 if own else 3.4, 20 if own else 14) if q else line(*polar(ox, oy, 30, d), *polar(ox, oy, U - 18, d), c, 3.4, 'stroke-dasharray="2 8"')]
b += [marble(ox, oy, 13), text(ox + U + 8, oy + 8, 'x', 28, INK, 'middle', 'font-style="italic"'), text(ox, oy - U - 2, 'y', 28, INK, 'middle', 'font-style="italic"')]
for x, n, c in ((484, '1', GREEN), (532, '1', GREEN), (580, '6', GREEN), (628, '−2', RED)): b += [text(x, 180, n, 28, c)]
A = 30
for x, d, c in ((484, 0, GREEN), (532, 90, GREEN), (580, 45, GREEN), (628, -45, RED)): b += [arrow(*polar(x, 224, -15, d), *polar(x, 224, 15, d), c, 3.4, 11)]
b += [person('oliver', 520, 430, 1.1, -1, 18)]
save('2-ways.svg', 670, 446, b, 'Twenty-four ways out of the middle, fifteen degrees apart. Fourteen are green, among them the four ways of the cross. Six are red, three on each side of the slanted line down to the right and up to the left. Four are grey. Beside it are the heights: 1 for x, 1 for y, 6 for both together, minus 2 for one forward and one back')

# ---- 3. the tub
b = ['<rect width="760" height="430" fill="#f1e6d2"/><rect y="336" width="760" height="94" fill="#cdb48d"/>']
b += [f'<rect x="24" y="116" width="430" height="13" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>'] + [line(x, 0, x, 116, '#8d6b43', 4) for x in (52, 426)]
b += [bowl(74 + 62 * i, 115, .92) for i in range(4)] + [bowl(74 + 62 * i, 88, .92) for i in range(3)]
b += ['<g stroke="#8d8a86" stroke-width="3" stroke-linecap="round">'] + [f'<path d="M{x} {y} v24 M{x+7} {y} v24 M{x+14} {y} v24 M{x+21} {y} v24 M{x-5} {y+20} L{x+27} {y+3}"/>' for y in (30, 68, 106, 144) for x in (520, 566, 612, 658)] + ['</g>']
b += [person(FRED, 210, 372, 1.2, 1, -26), person(UMBER, 566, 376, 1.12, -1, -6), person('alice', 646, 382, 1.1, -1, -4)]
b += [bowl(522, 312, .95), bowl(606, 322, .95)]
b += [f'<path d="M262 296 C300 280 356 274 392 288 C424 274 474 284 498 300 Z" fill="{CLAY2}" stroke="{INK}" stroke-width="2"/>', bowl(330, 300, 1.0, True, 'rotate(-14)'), curve([(400, 292), (420, 288), (440, 292)], RING, 3), curve([(438, 298), (454, 295)], RING, 3)]
b += [f'<path d="M250 296 L268 398 L490 398 L508 296 Z" fill="#8d6b43" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'] + [line(x, 298, 379 + (x - 379) * .87, 396, '#6f5434', 2) for x in (290, 334, 379, 424, 468)] + [line(253, 316, 505, 316, '#4a4a50', 5), line(264, 380, 494, 380, '#4a4a50', 5)]
b += [person('oliver', 146, 398, 1.12, 1, -18), bowl(204, 336, .95), cat(44, 402, .8)]
save('3-tub.svg', 760, 430, b, 'Forty bowls go back into a wooden tub with wet clay. Frederick bends over it. Oliver, Umber and Alice bring one bowl each, and all the bowls have a blue ring. On the wall are sixteen bundles of chalk marks')

# ---- 4. bowl, gutter, saddle
b = []
for ox, form, colour in ((132, (3, 1, 3), '#cfe0c4'), (390, (1, 1, 1), '#ece3cc'), (648, (1, 2, 1), '#eccdbb')):
    a, m, c = form
    k = 11 if a == 3 else 18 if m == 1 else 22
    def at(r, d):
        """The place of the surface r away from the middle, turned so that the slanted line runs from left to right."""
        u, v = r * round(cos(radians(d - 45)), 9), r * round(sin(radians(d - 45)), 9)
        q = a * u * u + 2 * m * u * v + c * v * v
        return ox + 112 * r * round(cos(radians(d)), 9), 150 - 56 * r * round(sin(radians(d)), 9) - k * q
    quads = []
    for i in range(6):
        for j in range(24):
            r1, r2, d1, d2 = i / 6, (i + 1) / 6, 15 * j, 15 * (j + 1)
            quads.append((-round((r1 + r2) / 2 * sin(radians(d1 + 7.5)), 6), [at(r1, d1), at(r2, d1), at(r2, d2), at(r1, d2)]))
    for _, q in sorted(quads, key=lambda t: t[0]):
        b.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in q)}" fill="{colour}" fill-opacity="0.93" stroke="#8d8a86" stroke-width="0.8" stroke-linejoin="round"/>')
    b.append(curve([at(1, 5 * j) for j in range(73)], INK, 2.4))
    path = [at(abs(s) / 20, 0 if s > 0 else 180) for s in range(-20, 21)]
    b.append(curve(path, GREEN if a == 3 else RED if m == 2 else GOLD, 4))
    if a == 3: b += [marble(ox, 141)]
    elif m == 1: b += [marble(ox + z, 141) for z in (-66, 8, 74)]
    else:
        x, y = at(.62, 0)
        b += [marble(x, y - 12), arrow(x + 15, y + 2, x + 40, y + 26, RED, 4, 13)]
save('4-three.svg', 780, 210, b, 'Three surfaces. The first is a bowl with a marble at its lowest place. The second is a gutter with three marbles that lie at rest on its lowest line. The third is a saddle, and a marble rolls down on one side')

# ---- the still picture of the play
b = [f'<circle cx="170" cy="170" r="150" fill="{CLAY}" stroke="{INK}" stroke-width="3"/><circle cx="170" cy="170" r="136" fill="#e5e3dc"/>']
for d, c in ((0, GREEN), (180, GREEN), (90, GREEN), (270, GREEN), (45, GREEN), (225, GREEN)): b += [arrow(*polar(170, 170, 112, d), *polar(170, 170, 70, d), c, 4, 13)]
b += [line(*polar(170, 170, 146, -30), *polar(170, 170, 146, 150), GOLD, 4, 'stroke-dasharray="9 8"'), marble(*polar(170, 170, 74, -30), 12), text(170, 178, '?', 44, INK)]
b += [bowl(420, 116, 1.5, False), text(486, 104, '✓', 34, GREEN), f'<path d="M376 206 L386 276 L460 276 L470 206 Z" fill="#8d6b43" stroke="{INK}" stroke-width="2.4"/><path d="M376 208 C396 194 450 194 470 208 Z" fill="{CLAY2}" stroke="{INK}" stroke-width="2"/>', text(500, 252, '✗', 34, RED)]
save('play-still.svg', 540, 340, b, 'A bowl from above, with fog in it. Green arrows show the ways that are already tested. A golden line shows the next way, with a marble on it. Beside it are a good bowl and the tub')
