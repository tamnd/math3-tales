"""The pictures of N1 4.1: the gap with the master's pile, the steps between two nails, and the pile inside the pile."""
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


def pile(x, base, steps, u, t):
    """Stones two metres long. The lowest one lies on `base`, and its right end is steps[-1] over the edge x."""
    out, body = x, []
    for i, a in enumerate(reversed(steps)):
        out += a*u
        body.append(f'<rect x="{out-2*u:.1f}" y="{base-(i+1)*t:.1f}" width="{2*u:.1f}" height="{t}" fill="{SLAB if i % 2 else STONE}" stroke="{INK}" stroke-width=".8"/>')
    return body


half = [.5**k for k in range(12)]
# 1: the gap, in true proportions
W, H, U = 640, 440, 56
E, B = 236, 356                                                               # the end of the bridge, and its height in the picture
T, F = B-4.5*U, E+5*U                                                         # the other bank
body = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', f'<path d="M0 230 Q90 190 180 226 T400 220 T640 180 V{H} H0 Z" fill="{SNOW}"/>']
body += [f'<rect y="404" width="{W}" height="{H-404}" fill="{WATER}"/>']+[f'<path d="M{x} {y} q12 -7 24 0 t24 0" fill="none" stroke="{PAPER}" stroke-width="2.4"/>' for x, y in ((262, 416), (340, 428), (420, 414), (300, 434))]
body += [f'<path d="M{F} {H} L{F+6} {T+60} L{F} {T} H{W} V{H} Z" fill="{STONE}" stroke="{INK}" stroke-width="1.8"/>', f'<path d="M{F-3} {T+3} V{T-8} H{W} V{T+3} Z" fill="{SNOW}" stroke="{INK}" stroke-width="1.4"/>']
body += [f'<path d="M0 {B} H{E} V{H} H{E-60} Q{E-90} {B+26} {E-150} {B+26} Q30 {B+26} 16 {H} H0 Z" fill="{STONE}" stroke="{INK}" stroke-width="1.8"/>']
cx, cy = 74, B-62                                                             # the crane with its wheel
body += [f'<circle cx="{cx}" cy="{cy}" r="58" fill="none" stroke="{WOOD}" stroke-width="7"/>', f'<circle cx="{cx}" cy="{cy}" r="50" fill="none" stroke="{WOOD}" stroke-width="2"/>']
body += [line(cx, cy, cx+dx, cy+dy, WOOD, 3) for dx, dy in ((54, 0), (-54, 0), (0, 54), (0, -54), (38, 38), (-38, 38), (38, -38), (-38, -38))]
body += [line(140, B, 140, B-200, INK, 7), line(140, B-196, 330, B-262, INK, 6), line(140, B-110, 236, B-228, INK, 3), line(330, B-262, 330, B-190, INK, 1.6), f'<path d="M330 {B-190} q9 8 0 14 q-8 0 -7 -7" fill="none" stroke="{INK}" stroke-width="3"/>']
body += pile(E, B, half[:9], U, 2.8)
body += [person('oliver', 254, B-26, .62, 1, 8), person(MASON, 168, B, .72, 1, 60), person('alice', 208, B-14, .6, 1, 30)]
body += [cat(24, B, .5)]
body += [sheep(F+22+i*32, T-8, .74, -1) for i in range(4)]
for a, b, s in ((E, E+2*U, '2 m'), (E, F, '5 m')):
    y = 388 if s == '2 m' else 326-26
    body += [arrow((a+b)/2-14, y, a+2, y, RED, 1.8), arrow((a+b)/2+14, y, b-2, y, RED, 1.8)] if s == '2 m' else []
body += [line(E+2*U, B-30, E+2*U, 382, RED, 1.6, 'stroke-dasharray="4 4"'), text(E+U, 393, '2 m', 16, RED), line(E+2*U, 388, E+2*U, 398, RED, 1.6)]
body += [arrow(E+3.5*U-20, 388, E+2*U+3, 388, INK, 1.8), arrow(E+3.5*U+20, 388, F-3, 388, INK, 1.8), text(E+3.5*U, 393, '3 m', 16)]
save('1-gap.svg', W, H, body, 'A stone bridge ends in the river. Nine flat stones hang out over the edge, not quite two metres, and the higher bank with the sheep is three metres further on')

# 2: the steps between the nails
W, H, L, U = 640, 392, 70, 262
body, s = [], 0
for i in range(5):
    y = 52+62*i
    a = half[i]
    x0, x1, x2 = L+s*U, L+(s+a)*U, L+2*U
    body += [f'<rect x="{L}" y="{y}" width="{s*U:.1f}" height="30" fill="{SOFT}"/>' if s else '']
    body += [f'<rect x="{x0:.1f}" y="{y}" width="{a*U:.1f}" height="30" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/>', f'<rect x="{x1:.1f}" y="{y+3}" width="{x2-x1:.1f}" height="24" fill="none" stroke="{RED}" stroke-width="2" stroke-dasharray="6 4"/>']
    body += [f'<circle cx="{x1:.1f}" cy="{y+15}" r="6" fill="{BLUE}"/>', text(L-26, y+22, str(i+1), 19)]
    name = ('1', '1/2', '1/4', '1/8', '')[i]
    if name:
        body += [text((x0+x1)/2-(3 if i == 3 else 0), y+22, name, 18 if i < 3 else 15), text((x1+x2)/2+(4 if i == 3 else 0), y+22, name, 18 if i < 3 else 15, RED)]
    s += a
body += [line(L, 34, L, 360, INK, 3), line(L+2*U, 34, L+2*U, 360, INK, 3), text(L, 382, '0', 18), text(L+U, 382, '1', 18), text(L+2*U, 382, '2', 18), text(L-26, 34, 'n', 17, INK, 'middle', 'font-style="italic"')]
body += [line(L+U, 352, L+U, 362, INK, 2)]
save('2-missing.svg', W, H, body, 'Five rows. In each one the last step and the piece that is still missing to 2 have the same length')

# 3: the pile inside the pile
W, H, U, T3, X, Y = 640, 262, 80, 15, 174, 176
body = [f'<rect x="60" y="{Y}" width="{X-60}" height="70" fill="{STONE}" stroke="{INK}" stroke-width="1.6"/>']
st = pile(X, Y, half[:6], U, T3)
body += st[:-1]+[st[-1].replace(SLAB, GOLD).replace(STONE, GOLD)]
top, mid, end = Y-6*T3, X+U*.97, X+U*1.97
body += [line(mid, top-34, mid, top-2, INK, 1.4), line(end, top-34, end, top-2, INK, 1.4), arrow((mid+end)/2-14, top-20, mid+2, top-20, INK, 1.8), arrow((mid+end)/2+14, top-20, end-2, top-20, INK, 1.8), text((mid+end)/2, top-14, '1', 20)]
body += [f'<path d="M{X} 192 q0 10 10 10 h{U*.97/2-16:.0f} q6 0 6 8 q0 -8 6 -8 h{U*.97/2-16:.0f} q10 0 10 -10" fill="none" stroke="{BLUE}" stroke-width="2.4"/>', text(X+8, 232, '1/2 + 1/4 + 1/8 + . . .', 17, BLUE, 'start')]
body += [text(376, 146, '=', 32), f'<rect x="462" y="42" width="{U}" height="{T3}" fill="{GOLD}" stroke="{INK}" stroke-width=".8"/>', text(462+U/2, 32, '1', 20), text(502, 92, '+', 30)]
st = pile(520, Y+14, half[:6], U/2, T3/2)
body += [f'<rect x="463" y="{Y+14}" width="57" height="35" fill="{STONE}" stroke="{INK}" stroke-width="1.2"/>']+st[:-1]+[st[-1].replace(SLAB, GOLD).replace(STONE, GOLD), text(446, 154, '1/2 ×', 22, BLUE)]
save('3-again.svg', W, H, body, 'The pile is a metre and then half of the same pile')

# the play on paper: a strip, a fraction, and a dot where the row will end
W, H, L, U = 620, 200, 40, 200
body, s = [line(L, 130, 580, 130, INK, 2)], 0
for i in range(7):
    a = (2/3)**i*.62
    x = L+s*U
    body += [f'<path d="M{x:.1f} 130 q{a*U/2:.1f} {-a*76-14:.1f} {a*U:.1f} 0" fill="none" stroke="{GOLD}" stroke-width="3"/>', f'<circle cx="{x+a*U:.1f}" cy="130" r="4.4" fill="{BLUE}"/>']
    s += a
z = L+.62*3*U
body += [line(z, 82, z, 146, RED, 3), f'<circle cx="{z}" cy="80" r="7" fill="{RED}"/>', text(L+.31*U, 156, '1', 18), text(L+.62*1.33*U, 156, '2/3', 18), text(z, 172, '?', 26, RED)]
body += [person('oliver', 500, 188, 1.0, -1, 25), person('alice', 570, 188, 1.0, -1, 10), line(30, 188, 600, 188, GREEN, 1.2)]
save('play-still.svg', W, H, body, 'A row of steps, each two thirds of the one before, and a red nail where it will end')
