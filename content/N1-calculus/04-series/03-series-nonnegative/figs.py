"""The pictures of N1 4.3: the horn over the river, the two bills side by side, and the first thirty stones."""
from kit import BLUE, GOLD, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

SKY, SNOW, STONE, SLAB, WATER = '#dce6ee', '#f6f8fa', '#b9b6ad', '#8f8a80', '#8fb3cf'
MASON = ('nell', dict(coat='#7d7466', hair='#5a5048'))


def sheep(x, y, s=1.0, look=1):
    """A sheep; (x, y) is on the ground under it."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look:.2f} {s:.2f})">'
    g += ''.join(f'<line x1="{d}" x2="{d}" y1="-14" y2="0" stroke="{INK}" stroke-width="3"/>' for d in (-11, -5, 7, 13))
    g += ''.join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>' for a, b, r in ((-12, -20, 8), (-4, -26, 9), (6, -26, 9), (13, -20, 8), (0, -17, 9)))
    g += f'<rect x="-12" y="-25" width="26" height="12" fill="{PAPER}"/><ellipse cx="22" cy="-27" rx="6" ry="8" fill="{INK}"/><circle cx="23" cy="-29" r="1.4" fill="{PAPER}"/></g>'
    return g


def pile(x, base, steps, u, t, w=.8):
    """Stones two metres long. The lowest one lies on `base`, and its right end is steps[-1] over the edge x."""
    out, body = x, []
    for i, a in enumerate(reversed(steps)):
        out += a*u
        body.append(f'<rect x="{out-2*u:.1f}" y="{base-(i+1)*t:.1f}" width="{2*u:.1f}" height="{t}" fill="{SLAB if i % 2 else STONE}" stroke="{INK}" stroke-width="{w}"/>')
    return body


# 1: one, two, three slices over an edge
W, H, U, T = 640, 214, 54, 17


def crane(x, base, s, tip, drop):
    """The iron crane with its wooden wheel; x is the middle of the wheel. The chain hangs down by `drop` from `tip`."""
    r = 58*s
    b = [f'<circle cx="{x}" cy="{base-r-4*s:.1f}" r="{r:.1f}" fill="none" stroke="{WOOD}" stroke-width="{7*s:.1f}"/>', f'<circle cx="{x}" cy="{base-r-4*s:.1f}" r="{r-8*s:.1f}" fill="none" stroke="{WOOD}" stroke-width="{2*s:.1f}"/>']
    b += [line(x, base-r-4*s, x+dx*s, base-r-4*s+dy*s, WOOD, 3*s) for dx, dy in ((54, 0), (-54, 0), (0, 54), (0, -54), (38, 38), (-38, 38), (38, -38), (-38, -38))]
    m = x+66*s
    return b+[line(m, base, m, base-200*s, INK, 7*s), line(m, base-196*s, *tip, INK, 6*s), line(m, base-110*s, m+(tip[0]-m)*.5, base-196*s+(tip[1]-base+196*s)*.5, INK, 3*s), line(*tip, tip[0], tip[1]+drop, INK, 1.6)]


def shepherd(x, y, s):
    """The shepherd in a long coat with a wide hat, seen from far away. The horn lies in front, and its bell is on the left."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M-13 0 L-8 -40 Q0 -46 8 -40 L13 0 Z" fill="#6b7d5c" stroke="{INK}" stroke-width="1.4"/><circle cy="-52" r="10" fill="#f0cba8"/><ellipse cy="-59" rx="19" ry="4.5" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/><path d="M-9 -60 Q0 -76 9 -60 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/><circle cx="-4" cy="-52" r="1.5" fill="{INK}"/>'
    return g+f'<path d="M-9 -47 L-92 -40 L-112 -56 L-112 -22 L-92 -34 L-9 -44 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/><path d="M-3 -38 L-22 -42" stroke="#f0cba8" stroke-width="5" stroke-linecap="round"/></g>'


def bank(E, B, F, top, H, far, near):
    """The end of the old bridge, the other bank and the water."""
    b = [f'<path d="M{F:.0f} {H} L{F+7:.0f} {top+80:.0f} L{F:.0f} {top:.0f} H640 V{H} Z" fill="{far}" stroke="{INK}" stroke-width="1.8"/>']
    return b+[f'<path d="M0 {B} H{E} V{H} H{E-60} Q{E-80} {B+30} {E-130} {B+30} Q26 {B+30} 14 {H} H0 Z" fill="{near}" stroke="{INK}" stroke-width="1.8"/>']


# 1: half past six on Wednesday
W, H, E, B, F, top = 640, 400, 214, 340, 450, 148
body = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', f'<path d="M0 240 Q90 196 190 232 T400 214 T640 170 V{H} H0 Z" fill="{SNOW}"/>', f'<rect y="372" width="{W}" height="{H-372}" fill="{WATER}"/>', *bank(E, B, F, top, H, STONE, STONE)]
body += crane(62, B, .9, (232, 112), 78)
body += [f'<path d="M190 206 L232 190 L274 206" fill="none" stroke="{INK}" stroke-width="1.4"/>', f'<rect x="168" y="206" width="128" height="8" fill="{SLAB}" stroke="{INK}" stroke-width="1.2"/>']
body += [f'<path d="M206 {B-66} Q330 {B-96} {F+16} {top-4}" fill="none" stroke="{INK}" stroke-width="1.2"/>', line(206, B, 206, B-68, WOOD, 4), line(F+16, top, F+16, top-12, WOOD, 4)]
body += [line(318, 247, 311, 262, INK, 1.2), line(318, 247, 325, 262, INK, 1.2), f'<path d="M304 262 H332 L328 280 H308 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/>', f'<rect x="311" y="252" width="14" height="11" fill="{PAPER}" stroke="{INK}" stroke-width="1"/>']
body += [person('oliver', 184, B, .66, 1, 60), person(MASON, 142, B, .74, 1, 50), person('alice', 22, B, .6, 1, 10), cat(108, B, .46)]
body += [shepherd(598, top, 1), sheep(500, top, .9, -1)]+[sheep(x, top, .72, -1) for x in (548, 566)]
body += [f'<path d="M476 {y0} Q{x} {(y0+y1)/2} 476 {y1}" fill="none" stroke="{RED}" stroke-width="2.4" stroke-linecap="round"/>' for x, y0, y1 in ((468, 100, 118), (456, 92, 126))]
save('1-horn.svg', W, H, body, 'On the left a crane holds a flat stone over the end of the bridge. On the right, on the high bank, the shepherd speaks through a horn that lies on the back of a sheep. Between them a basket with a letter hangs on a thin line')

# 2: the two bills. The one of the neighbour starts 12 crowns later, so that the first lines end at the same place
W, H, L, S = 640, 290, 40, 4.9
X = lambda v: L+v*S
his, hers = [100/(n*(n+1)) for n in range(1, 6)], [62, 14, 8, 2, 3.3]
body = []
for y, row, x0, c in ((62, his, 12, GOLD), (160, hers, 0, BLUE)):
    v = x0
    for i, a in enumerate(row):
        body += [f'<rect x="{X(v):.1f}" y="{y}" width="{a*S:.1f}" height="46" fill="{c}" opacity="{1 if i % 2 == 0 else .7}" stroke="{PAPER}" stroke-width="1.5"/>']
        if a > 7: body += [text(X(v+a/2), y+29, f'{a:.2f}'.replace('.00', '') if a > 10 else f'{a:.0f}' if a == 8 else f'{a:.2f}', 17 if a > 10 else 15, PAPER)]
        v += a
    body += [f'<rect x="{X(v):.1f}" y="{y+2}" width="{(112-v)*S:.1f}" height="42" fill="none" stroke="{RED}" stroke-width="2" stroke-dasharray="6 4"/>']
body += [text(X(12+100-100/12), 91, '16.67', 17, RED)]
body += [line(X(62), 40, X(62), 226, INK, 1.8, 'stroke-dasharray="5 4"'), line(X(112), 40, X(112), 226, RED, 3)]
body += [arrow(X(62)-120, 38, X(12)+2, 38, INK, 1.6), arrow(X(62)+110, 38, X(112)-3, 38, INK, 1.6), line(X(62)-120, 38, X(62)-0, 38, INK, 1.6), line(X(62), 38, X(62)+110, 38, INK, 1.6), f'<rect x="{X(62)-24:.1f}" y="24" width="48" height="26" fill="{PAPER}"/>', text(X(62), 44, '100', 19)]
body += [arrow(X(56)-26, 246, X(0)+2, 246, INK, 1.6), arrow(X(56)+26, 246, X(112)-3, 246, INK, 1.6), text(X(56), 253, '112', 20, RED), line(X(0), 238, X(0), 254, INK, 1.6), line(X(112), 238, X(112), 254, INK, 1.6)]
save('2-bills.svg', W, H, body, 'Two long bars of blocks. The upper one has 50, 16.67, 8.33, 5 and 3.33, and 16.67 are left to a hundred. The lower one starts with 62, and then its blocks 14, 8, 2 and 3.30 are smaller than the ones above. Both stay below the same red line at 112')

# 3: thirty stones on Wednesday evening, in true proportions
W, H, U, T = 640, 400, 62, 3.1
E, B = 214, 340
F, top = E+5*U, B-90*T
dusk = '#56657f'
body = [f'<rect width="{W}" height="{H}" fill="{dusk}"/>', f'<path d="M0 262 Q120 214 240 250 T470 232 T640 200 V{H} H0 Z" fill="#93a0b4"/>', f'<rect y="372" width="{W}" height="{H-372}" fill="#3f5a78"/>', *bank(E, B, F, top, H, '#7d7c78', '#8b8982')]
body += [f'<circle cx="{x}" cy="{y}" r="1.6" fill="{PAPER}"/>' for x, y in ((60, 40), (150, 74), (282, 30), (352, 84), (430, 44), (590, 24))]
out, st = E, pile(E, B, [1/n for n in range(61, 91)], U, T, .5)
body += crane(48, B, .74, (206, 142), 58)+st
body += ['<circle cx="206" cy="142" r="20" fill="#f6d77a" opacity=".35"/>', f'<circle cx="206" cy="142" r="6" fill="#f6d77a" stroke="{INK}" stroke-width="1"/>']
tip = E+sum(1/n for n in range(61, 91))*U
body += [line(E, B-30*T-6, E, B-30*T-30, PAPER, 1.6), line(tip, B-30*T-6, tip, B-30*T-30, PAPER, 1.6), arrow(tip+44, B-30*T-18, tip+4, B-30*T-18, PAPER, 1.8), text(tip+50, B-30*T-12, '40 cm', 18, PAPER, 'start')]
body += [arrow(E+2.5*U-22, 358, E+3, 358, PAPER, 1.8), arrow(E+2.5*U+22, 358, F-3, 358, PAPER, 1.8), text(E+2.5*U, 364, '5 m', 18, PAPER)]
body += [person(MASON, 66, B, .6, 1, 20), cat(22, B, .42), shepherd(604, top, .72)]+[sheep(x, top, .62, -1) for x in (532, 556, 582)]
save('3-thirty.svg', W, H, body, 'Evening. Thirty flat stones lie on the end of the bridge and lean out by forty centimetres. The other bank is still far away, and high above')

# the play on paper: a bill under a bill
W, H = 620, 200
body = [f'<rect x="40" y="18" width="330" height="164" rx="6" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>', line(40, 72, 370, 72, SOFT, 2), line(40, 126, 370, 126, SOFT, 2)]
for i, (a, b) in enumerate((('50', '40'), ('16.67', '16'), ('8.33', '2'), ('5', '4.90'))):
    x = 84+i*76
    body += [text(x, 53, a, 21, GOLD), text(x, 107, b, 21, BLUE), line(x+38, 26, x+38, 118, SOFT, 1.5) if i < 3 else '']
body += [text(84, 162, '62.90', 22, BLUE), text(330, 162, '100', 22, RED), text(212, 162, '&lt;', 22)]
body += [person('oliver', 452, 188, .92, -1, 24), person('alice', 526, 188, .92, -1, 10), cat(588, 188, .6, INK, -1), line(24, 191, 604, 191, SOFT, 2)]
save('play-still.svg', W, H, body, 'A sheet of paper with a line of prices. Under each price somebody has written a smaller one, and the total is still under a hundred')
