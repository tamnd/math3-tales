"""The pictures of A1 11.3: the willow with its stake, the line and the curve on their way to Saturday, the covered mark."""
from kit import *

YARROW = ('clara', dict(coat='#7a5a3a', hair='#a9a39a'))
WILLOW = [2, 3, 5, 5, 8]
SAT = 4+3/7
CURVE = lambda t: 2-2.5*t+17/3*t*t-2.5*t**3+t**4/3
FOUR = lambda t: 2-.5*t+2*t*t-.5*t**3


def dot(p, c=INK, r=7):
    return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{c}" stroke="#fff" stroke-width="1.5"/>'


def path(P, f, a, b, c, w=4, extra=''):
    return '<path d="M'+' L'.join('{:.1f} {:.1f}'.format(*P(a+(b-a)*i/80, f(a+(b-a)*i/80))) for i in range(81))+f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" {extra}/>'


def willow(x, y, h, wide=1.0):
    """A young willow with its foot at (x, y); h is its height in the picture."""
    b = [f'<path d="M{x} {y} C{x-6} {y-h*.35:.1f} {x+7} {y-h*.6:.1f} {x} {y-h}" fill="none" stroke="#8a6a3a" stroke-width="6" stroke-linecap="round"/>']
    for k, f in enumerate((.3, .42, .54, .66, .78, .9, 1)):
        for s in (-1, 1):
            L = (46-26*f)*wide; y0 = y-h*f
            b += [f'<path d="M{x} {y0:.1f} q{s*L*.7:.1f} {-10 if k < 6 else -4} {s*L:.1f} {16-6*f:.1f} q{-s*L*.45:.1f} {2} {-s*L:.1f} {-16+6*f:.1f} Z" fill="{GREEN}" opacity="{.8 if k % 2 else 1}"/>']
    return ''.join(b)

# ---- 1. the bed: wall, window, willow, stake with five notches, Yarrow, the children
G, H = 404, 14
b = ['<rect width="760" height="470" fill="#dcebf0"/>', f'<path d="M0 {G} C120 {G-26} 220 {G-8} 330 {G} L760 {G} L760 470 L0 470 Z" fill="#8a6a48"/>', f'<path d="M0 {G} C120 {G-26} 220 {G-8} 330 {G} L760 {G} L760 {G+12} L0 {G+12} Z" fill="#9db27c"/>']
b += [f'<path d="M470 92 C480 10 700 -20 800 0 L800 92 Z" fill="#6f8496" stroke="{INK}" stroke-width="2"/>', f'<rect x="470" y="88" width="300" height="{G-88}" fill="#efe3cc" stroke="{INK}" stroke-width="2"/>', f'<rect x="462" y="80" width="310" height="14" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/>']
b += [f'<path d="M{x} {y} h34" stroke="#d3c3a2" stroke-width="3" stroke-linecap="round"/>' for x, y in ((490, 130), (716, 380), (486, 330), (700, 150), (690, 196), (494, 226))]
sill = G-12*H
b += [f'<rect x="548" y="{sill-84}" width="120" height="80" fill="#2b3a55" stroke="{INK}" stroke-width="3"/>', line(608, sill-84, 608, sill-4, INK, 3), f'<rect x="536" y="{sill-6}" width="144" height="10" rx="2" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/>']
b += [f'<path d="M694 {sill-1} L694 {G}" stroke="{INK}" stroke-width="1.6" stroke-dasharray="5 5"/>', text(706, (sill+G)/2-30, '12', 24, INK, 'start')]
b += [willow(604, G+2, 8*H, .85)]
b += [f'<rect x="646" y="{G-9*H}" width="14" height="{9*H+8}" rx="3" fill="#d9b779" stroke="{INK}" stroke-width="1.6"/>']
for y, s in ((2, '2'), (3, '3'), (5, '5 5'), (8, '8')):
    b += [line(644, G-y*H, 662, G-y*H, RED, 3), text(666, G-y*H+5, s, 14, RED, 'start')]
b += [person(YARROW, 508, G+34, 1.72, 1, 6), f'<g transform="translate(508 {G+34}) scale(1.72)"><path d="M-23 -112 L25 -115" stroke="#d9b25a" stroke-width="6" stroke-linecap="round"/><path d="M-14 -113 C-13 -131 14 -133 15 -115 Z" fill="#d9b25a"/></g>']
b += [f'<path d="M{x} {G+2} L{x} {G-h}" stroke="#8a6a3a" stroke-width="4"/><circle cx="{x}" cy="{G-h-12}" r="{r}" fill="{GREEN}" opacity=".85"/>' for x, h, r in ((36, 74, 22), (92, 52, 17), (330, 66, 19))]
b += [f'<path d="M150 {G+4} L212 {G+4} L205 {G+48} L157 {G+48} Z" fill="#8fa0aa" stroke="{INK}" stroke-width="2"/>', person('oliver', 250, G+42, 1.75, 1, 14), person('alice', 374, G+46, 1.75, 1, 2), cat(180, G+4, .95)]
save('1-bed.svg', 760, 470, b, 'A garden bed under the wall of an observatory. A young willow of eight hands stands under a window, whose sill is at twelve hands. A stake beside it has notches at 2, 3, 5, 5 and 8. A gardener with a straw hat stands by the tree. Two children look on, and a cat sits on an upturned bucket')

# ---- 2. line and curve up to the next Wednesday, with the sill
P = lambda t, y: (76+118*t, 420-26*y)
b = [f'<rect x="20" y="16" width="720" height="440" rx="10" fill="#fff" stroke="{SOFT}"/>'] + [line(*P(0, y), *P(5.2, y), '#eae4d4', 1.2) for y in range(0, 15)] + [line(*P(t, 0), *P(t, 14.6), '#eae4d4', 1.2) for t in range(6)]
b += [line(*P(0, 0), *P(5.2, 0), INK, 2)] + [text(P(0, y)[0]-14, P(0, y)[1]+6, y, 17, INK, 'end') for y in (0, 4, 8, 12)] + [text(P(t, 0)[0], 444, t, 17) for t in range(6)]
b += [f'<rect x="{P(3.55, 0)[0]:.1f}" y="{P(0, 12)[1]-6:.1f}" width="{P(5.2, 0)[0]-P(3.55, 0)[0]:.1f}" height="8" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/>', line(*P(SAT, 0), *P(SAT, 14.6), GOLD, 3, 'stroke-dasharray="7 6"')]
b += [path(P, lambda t: 1.8+1.4*t, 0, 5.1, GREEN, 5), path(P, CURVE, 0, 4, RED, 4.5), path(P, CURVE, 4, 4.53, RED, 4.5, 'stroke-dasharray="4 8"')]
b += [dot(P(t, y), INK, 8) for t, y in enumerate(WILLOW)]
q, r = P(SAT, CURVE(SAT)), P(SAT, 8)
b += [dot(q, RED, 9), text(q[0]+18, q[1]+7, '13.1', 23, RED, 'start'), dot(r, GREEN, 9), text(r[0]+14, r[1]+30, '8.0', 23, GREEN, 'start')]
save('2-curve.svg', 760, 472, b, 'Five black marks at 2, 3, 5, 5 and 8. A green straight line passes between them and is at 8.0 on Saturday. A red curve goes through all five marks, climbs over the sill at 12 and is at 13.1 on Saturday')

# ---- 3. the hand on the last mark
P = lambda t, y: (84+138*t, 380-34*y)
b = [f'<rect x="20" y="16" width="720" height="410" rx="10" fill="#fff" stroke="{SOFT}"/>'] + [line(*P(0, y), *P(4.4, y), '#eae4d4', 1.2) for y in range(0, 10)] + [line(*P(t, 0), *P(t, 9.6), '#eae4d4', 1.2) for t in range(5)]
b += [line(*P(0, 0), *P(4.4, 0), INK, 2)] + [text(P(0, y)[0]-14, P(0, y)[1]+6, y, 17, INK, 'end') for y in (0, 4, 8)] + [text(P(t, 0)[0]-(14 if t == 4 else 0), 408, t, 17) for t in range(5)]
b += [path(P, lambda t: 2.1+1.1*t, 0, 3, GREEN, 5), path(P, lambda t: 2.1+1.1*t, 3, 4, GREEN, 5, 'stroke-dasharray="4 9"'), path(P, FOUR, 0, 3, RED, 4.5), path(P, FOUR, 3, 4, RED, 4.5, 'stroke-dasharray="4 9"')]
b += [dot(P(t, y), INK, 8) for t, y in enumerate(WILLOW[:4])]
x, y = P(4, 8)
b += [f'<g transform="translate({x:.1f} {y:.1f})"><path d="M86 34 L34 22 C18 34 -14 34 -20 22 C-34 24 -40 16 -32 10 C-42 6 -40 -4 -30 -4 C-36 -12 -28 -20 -18 -16 C-16 -24 -4 -24 4 -18 L40 -14 L92 -6 Z" fill="#f0cba8" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/><path d="M-32 10 L-6 10 M-30 -4 L-4 -3 M-18 -16 L0 -13" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/><path d="M58 -12 L96 -7 L92 36 L54 26 Z" fill="#d9a41c" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/></g>']
b += [dot(P(4, 6.5), GREEN, 9), text(P(4, 0)[0]+18, P(4, 6.5)[1]+12, '6.5', 23, GREEN, 'start'), dot(P(4, 0), RED, 9), text(P(4, 0)[0]+18, P(4, 0)[1]-10, '0', 23, RED, 'start')]
save('3-covered.svg', 760, 442, b, 'Four marks at 2, 3, 5 and 5, and a hand that covers the fifth one at 8. The green line through the four marks reaches 6.5 at week 4. The red curve through all four falls to 0')

# ---- the still picture of the play
P = lambda t, y: (54+104*t, 292-19.5*y)
b = [line(*P(0, y), *P(5.1, y), '#eae4d4', 1.2) for y in range(0, 15, 2)] + [line(*P(t, 0), *P(t, 14.4), '#eae4d4', 1.2) for t in range(6)]
b += [line(*P(0, 0), *P(5.1, 0), INK, 2), line(*P(SAT, 0), *P(SAT, 14.4), GOLD, 3, 'stroke-dasharray="6 5"')] + [text(P(0, y)[0]-10, P(0, y)[1]+5, y, 14, INK, 'end') for y in (0, 4, 8, 12)] + [text(P(t, 0)[0], 316, t, 15) for t in range(6)]
b += [f'<rect x="{P(3.7, 0)[0]:.1f}" y="{P(0, 12)[1]-4:.1f}" width="{P(5.1, 0)[0]-P(3.7, 0)[0]:.1f}" height="7" fill="{WOOD}"/>', path(P, CURVE, 0, 4.5, RED, 4)] + [dot(P(t, y), INK, 7) for t, y in enumerate(WILLOW)] + [dot(P(SAT, CURVE(SAT)), RED, 7), text(P(SAT, 0)[0]+12, P(0, 13.1)[1]+5, '13.1', 17, RED, 'start')]
save('play-still.svg', 640, 330, b, 'Five marks and a curve that goes through all of them and rises to 13.1 on Saturday')
