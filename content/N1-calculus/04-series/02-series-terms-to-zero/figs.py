"""The pictures of N1 4.2: why a pile holds, the steps in bundles, and the ninety stones in true proportions."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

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
body = []
for k, x in enumerate((106, 300, 512)):
    n, base = k+1, 146
    steps = [1/i for i in range(1, n+1)]
    left = x-1.62*U
    body += [f'<rect x="{left:.1f}" y="{base}" width="{1.62*U:.1f}" height="30" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/>']
    st = pile(x, base, steps, U, T, 1.2)
    body += [s.replace(STONE, GOLD).replace(SLAB, '#e3c67c') for s in st]
    tip = x+U/n
    body += [line(x, base-n*T-34, x, base+30, RED, 1.8, 'stroke-dasharray="5 4"'), f'<circle cx="{x}" cy="{base-n*T/2:.1f}" r="6" fill="{RED}" stroke="{PAPER}" stroke-width="1.5"/>']
    y = base+16
    body += [line(tip, base-2, tip, y+8, INK, 1.4), arrow(x+2, y, tip-1, y, INK, 1.8, 7), text((x+tip)/2+(0 if k == 0 else 4), y+38, ('1', '1/2', '1/3')[k], 20)]
save('1-middle.svg', W, H, body, 'One, two and three slices at the edge of a table. Each time the middle of all of them lies exactly over the edge')

# 2: the bundles, laid under each other, each at least half a metre
W, H, L, S = 640, 330, 118, 560
body = []
for r, k in enumerate((0, 1, 2, 3, 4)):
    y = 36+54*r
    lo, hi = (1, 1) if k == 0 else (2**(k-1)+1, 2**k)
    x = L
    scale = S*.8
    for n in range(lo, hi+1):
        w = scale/n
        body += [f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="26" fill="{GOLD if r % 2 else BLUE}" opacity="{1 if n % 2 else .72}" stroke="{PAPER}" stroke-width="1.4"/>']
        if w > 36:
            body += [text(x+w/2, y+19, '1' if n == 1 else f'1/{n}', 16, PAPER)]
        x += w
    body += [text(L-14, y+20, ('1', '2', '3, 4', '5 . . . 8', '9 . . . 16')[r], 18, INK, 'end')]
h = L+S*.8/2
body += [line(h, 76, h, 296, RED, 2.4, 'stroke-dasharray="7 5"'), text(h, 318, '1/2', 20, RED), line(L, 24, L, 296, INK, 2.4), text(L, 318, '0', 18), text(L+S*.8, 318, '1', 18), line(L+S*.8, 30, L+S*.8, 296, INK, 1.2)]
save('2-bundles.svg', W, H, body, 'Five rows with the bundles 1, then 2, then 3 and 4, then 5 to 8, then 9 to 16. Each bundle gets at least to the mark one half')

# 3: ninety stones in true proportions
W, H, U, T = 640, 470, 66, 3.3
E, B = 196, 398
F = E+5*U
top = B-90*T
body = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', f'<path d="M0 300 Q120 250 240 290 T470 270 T640 240 V{H} H0 Z" fill="{SNOW}"/>', f'<rect y="440" width="{W}" height="{H-440}" fill="{WATER}"/>']
body += [f'<path d="M{F:.0f} {H} L{F+7:.0f} {top+80:.0f} L{F:.0f} {top:.0f} H{W} V{H} Z" fill="{STONE}" stroke="{INK}" stroke-width="1.8"/>', f'<path d="M0 {B} H{E} V{H} H{E-60} Q{E-80} {B+30} {E-130} {B+30} Q26 {B+30} 14 {H} H0 Z" fill="{STONE}" stroke="{INK}" stroke-width="1.8"/>']
steps = [1/n for n in range(1, 91)]
st = pile(E, B, steps, U, T, .35)
body += st[:-1]+[st[-1].replace(SLAB, RED).replace(STONE, RED)]
tip = E+sum(steps)*U
s = 0
for n in range(1, 84):                                                        # where the metres end, counted from the top
    s += 1/n
    if n in (4, 11, 31, 83):
        y = top+n*T
        body += [f'<circle cx="{tip-s*U:.1f}" cy="{y:.1f}" r="3.2" fill="{BLUE}"/>', line(tip-s*U+5, y, tip-s*U+26, y+(16 if n < 31 else 4), BLUE, 1.2), text(tip-s*U+30, y+(22 if n < 31 else 9), str(n), 18, BLUE, 'start')]
body += [arrow(E+2.5*U-22, 424, E+3, 424, RED, 1.8), arrow(E+2.5*U+22, 424, F-3, 424, RED, 1.8), text(E+2.5*U, 430, '5 m', 18, RED), line(E, 402, E, 432, RED, 1.4), line(F, 402, F, 432, RED, 1.4)]
body += [arrow(26, 216, 26, top+2, INK, 1.6), arrow(26, 246, 26, B-2, INK, 1.6), text(26, 237, '4.5 m', 17, INK, 'middle'), line(14, top, 60, top, INK, 1.2)]
body += [person(MASON, 118, B, .62, 1, 60), person('oliver', 156, B, .56, 1, 40), person('alice', 84, B, .56, 1, 40), cat(48, B, .4)]
body += [sheep(F+24+i*34, top, .7, -1) for i in range(3)]
save('3-ninety.svg', W, H, body, 'A pile of ninety flat stones rises from the end of the bridge and leans out in a curve, slowly at the bottom and fast at the top, until the last stone lies on the high bank')

# the play on paper: four books over the edge of a table
W, H, U, T = 620, 200, 92, 26
base, x = 152, 236
body = [f'<rect x="40" y="{base}" width="{x-40}" height="12" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/>', line(66, base+12, 66, 192, WOOD, 8), line(206, base+12, 206, 192, WOOD, 8)]
out = x
for i, n in enumerate((4, 3, 2, 1)):
    out += U/n
    c = (BLUE, GREEN, GOLD, RED)[i]
    body += [f'<rect x="{out-2*U:.1f}" y="{base-(i+1)*T}" width="{2*U}" height="{T-1}" rx="3" fill="{c}"/>', f'<rect x="{out-2*U+6:.1f}" y="{base-(i+1)*T+5}" width="{2*U-6}" height="{T-11}" fill="{PAPER}"/>']
    body += [text(out-2*U+46, base-(i+1)*T+18, f'1/{2*n}', 14)]
body += [line(x, 30, x, 184, INK, 1.6, 'stroke-dasharray="5 4"'), person('oliver', 510, 190, .9, -1, 30), person('alice', 574, 190, .9, -1, 10), cat(462, 190, .6, INK, -1)]
body += [line(24, 192, 604, 192, SOFT, 2)]
save('play-still.svg', W, H, body, 'Four books at the edge of a table. The top one is over the floor with its whole length')
