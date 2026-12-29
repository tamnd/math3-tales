"""The pictures of A1 8.7: the ring round the farm, the herds as arrows, the quotients, the still of the play."""
from math import sqrt

from kit import *

PHI = (1+sqrt(5))/2
FIB = [1, 1]
while len(FIB) < 24: FIB.append(FIB[-1]+FIB[-2])


def rabbit(x, y, s=1.0, c='#cdb89a', look=1):
    """A sitting rabbit; (x, y) is the middle of its base."""
    return (f'<g transform="translate({x} {y}) scale({s*look} {s})"><g fill="{c}" stroke="{INK}" stroke-width="1.6">'
            '<ellipse cx="11" cy="-41" rx="4" ry="13" transform="rotate(-14 11 -41)"/><ellipse cx="19" cy="-41" rx="4" ry="13" transform="rotate(10 19 -41)"/>'
            '<ellipse cx="-4" cy="-13" rx="18" ry="14"/><circle cx="15" cy="-23" r="10.5"/></g>'
            f'<circle cx="-22" cy="-11" r="5.5" fill="#fff" stroke="{INK}" stroke-width="1.2"/><circle cx="19" cy="-25" r="1.8" fill="{INK}"/></g>')


def lantern(x, y):
    return f'<circle cx="{x}" cy="{y}" r="15" fill="#ffd977" opacity=".35"/><circle cx="{x}" cy="{y}" r="5.5" fill="#ffe9a8" stroke="{INK}" stroke-width="1.2"/>'

# ---- 1. Friday night on the hill
b = ['<rect width="760" height="430" fill="#33486b"/>', '<circle cx="650" cy="66" r="25" fill="#f6ecc4"/>'] + [f'<circle cx="{x}" cy="{y}" r="1.6" fill="#f6ecc4"/>' for x, y in ((60, 40), (150, 82), (250, 30), (410, 52), (520, 24), (590, 110), (714, 130), (330, 96))]
b += ['<path d="M0 178 C180 120 560 112 760 172 L760 430 L0 430 Z" fill="#6f8a5c"/>']
b += [f'<path d="M120 128 L170 88 L220 128 Z" fill="#a8492e" stroke="{INK}" stroke-width="2"/>', f'<rect x="128" y="128" width="84" height="54" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', '<rect x="154" y="142" width="32" height="40" fill="#5b4127"/>']
ring = [(262, 158, 'n'), (300, 152, 's'), (338, 149, 'n'), (376, 147, 'c'), (414, 147, 's'), (452, 149, 'n'), (490, 153, 'c'), (528, 158, 's'), (566, 165, 'n')]
for (x, y, _), (u, v, _) in zip(ring, ring[1:], strict=False): b.append(line(x+9, y-22, u-9, v-22, INK, 3))
for x, y, k in ring:
    c = dict(n='#5a7fa8', s='#b5533a', c='#c9a24a')[k]
    b.append(f'<path d="M{x-8} {y} L{x-6} {y-30} L{x+6} {y-30} L{x+8} {y} Z" fill="{c}" stroke="{INK}" stroke-width="1.4"/><circle cx="{x}" cy="{y-38}" r="8" fill="{SKIN if k != "c" else "#b98058"}" stroke="{INK}" stroke-width="1.2"/>' + lantern(x+19, y-18))
for x in range(34, 250, 36): b.append(f'<g transform="translate({x} {232+x*.05:.0f}) rotate({72 if x < 200 else 20})">{line(0, 0, 0, -44, WOOD, 7)}</g>')
b += [line(40, 226, 236, 238, WOOD, 4)]
for i, (x, y, s) in enumerate(((236, 292, .7), (352, 206, .5), (410, 212, .56), (466, 204, .5), (520, 218, .56), (580, 210, .5), (640, 226, .6), (380, 262, .68), (520, 276, .72), (590, 262, .68), (700, 270, .7), (450, 262, .66), (330, 390, .95), (470, 404, .95), (532, 356, .9))): b.append(rabbit(x, y, s, ('#cdb89a', '#f3efe6', '#8d7a68')[i % 3], -1 if x > 400 else 1))
for x, y in ((372, 398), (416, 398), (394, 360)):
    b.append(f'<rect x="{x-21}" y="{y-30}" width="42" height="30" fill="{WOOD}" stroke="{INK}" stroke-width="1.8"/>' + line(x-21, y-15, x+21, y-15, INK, 1.2) + ''.join(f'<circle cx="{x+d}" cy="{y-33}" r="8" fill="#9ccb7a" stroke="{INK}" stroke-width="1.2"/>' for d in (-12, 1, 13)))
b += [person('edmund', 290, 330, 1, 1, 62), '<g transform="translate(316 222) rotate(12)">' + f'<rect x="-15" y="-19" width="30" height="38" fill="#fff" stroke="{INK}" stroke-width="2"/>' + ''.join(line(-9, d, 9, d, INK, 1.2) for d in (-9, -1, 7)) + '</g>']
b += [person('oliver', 96, 404, 1.02, 1, 20), person('alice', 160, 406, 1.02, 1, 40), cat(664, 392, .95, '#22211f', -1), rabbit(700, 394, .52, '#f3efe6', -1)]
save('1-ring.svg', 760, 430, b, 'Night on the hill: thirty crews with lanterns hold hands in a ring, the fence lies down, Edmund holds up a notebook beside crates of cabbages, rabbits come from all sides, and a small one leans on the black cat')

# ---- 2. the herds as arrows
b = []; X, Y, u = 60, 330, 72
for i in range(10): b.append(line(X+u*i, 20, X+u*i, Y, SOFT, 1))
for i in range(5): b.append(line(X, Y-u*i, 740, Y-u*i, SOFT, 1))
b += [line(X, Y, 740, Y, INK, 1.8), line(X, Y, X, 20, INK, 1.8), line(X, Y, X+u*6.95, Y-u*6.95/PHI, GOLD, 5, 'stroke-dasharray="1 9"')]
herd = [(0, 1), (1, 0), (1, 1), (2, 1), (3, 2), (5, 3)]
for g, s in reversed(herd):
    c = BLUE if g < PHI*s else RED
    b.append(arrow(X, Y, X+u*g, Y-u*s, c, 3.2, 13))
for i, (dx, dy) in enumerate(((-22, 4), (4, 24), (-4, -14), (14, 18), (-6, -14), (20, 12))):
    g, s = herd[i]; b.append(text(X+u*g+dx, Y-u*s+dy, i+1, 19, BLUE if g < PHI*s else RED))
b += [text(X+u*7.3, Y-u*7/PHI+16, '1.618', 21, '#8a6a12')]
for x, y, s in ((716, 318, 1), (690, 318, 1)): b.append(rabbit(x-6, y+2, .62, '#cdb89a', s))
b += [rabbit(26, 44, .42, '#f3efe6'), rabbit(26, 72, .42, '#f3efe6')]
save('2-needle.svg', 760, 360, b, 'A chart with the grown pairs to the east and the small pairs to the north. The herds of the first six months are six arrows. They lie on one side and the other of a dotted road, nearer each time')

# ---- 3. the quotients
b = []; X, Y, w = 70, 300, 60


def h(r): return Y-(r-.9)*230


for r in (1, 1.5, 2): b += [line(X, h(r), 740, h(r), SOFT, 1), text(X-12, h(r)+6, f'{r:g}', 18, INK, 'end')]
b += [line(X, h(PHI), 740, h(PHI), GOLD, 3.5), text(X-12, h(PHI)+4, '1.618', 18, '#8a6a12', 'end')]
q = [FIB[k]/FIB[k-1] for k in range(1, 12)]; pts = [(X+34+w*i, h(r)) for i, r in enumerate(q)]
b.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{BLUE}" stroke-width="2.4"/>')
b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{RED if i == 2 else BLUE}"/>' for i, (x, y) in enumerate(pts)]
b += [f'<circle cx="{pts[2][0]:.1f}" cy="{pts[2][1]:.1f}" r="13" fill="none" stroke="{RED}" stroke-width="2"/>']
b += [text(x, Y+24, i+2, 17) for i, (x, _) in enumerate(pts)]
save('3-quotients.svg', 760, 340, b, 'The quotients of the herd from month 2 to month 12: 1, 2, 1.5, 1.667, 1.6 and so on. They jump above and below a golden line at 1.618, and the jumps become smaller. The value 1.5 has a red ring')

# ---- the still of the play: 1.500 in the box
b = [f'<rect x="230" y="14" width="180" height="50" fill="#fff" stroke="{INK}" stroke-width="2.5"/>', text(320, 48, '× 1.500', 28), '<rect x="30" y="166" width="580" height="16" fill="#cfe3c4"/>', line(30, 174, 610, 174, GREEN, 3)]
for n in range(1, 13):
    r = 144*1.5**n/FIB[11+n]; v = 120*sqrt(1-r); x = 30+(n-1)*49
    b += [f'<rect x="{x+6}" y="174" width="36" height="{v:.1f}" fill="{RED}" opacity=".85"/>', text(x+24, 160, n, 17)]
b += [rabbit(560, 72, .7), rabbit(604, 72, .7, '#f3efe6', -1)]
save('play-still.svg', 640, 310, b, 'A form with the number 1.500, a green line, and twelve red bars below it that become longer: each month more pairs have no cabbage')
