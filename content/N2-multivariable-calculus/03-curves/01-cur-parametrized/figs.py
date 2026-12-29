"""The pictures of N2 3.1. The places, the times and the drops are the numbers of sums.py."""
from math import sqrt

from kit import BLUE, GREEN, INK, PAPER, RED, SKIN, SOFT, WOOD, arrow, cat, line, person, save, text

FUR = '#8a7768'


def folk(x, y, s, look, h, w, coat, arm, hair, back='', front=''):
    """A person of this chapter in a winter coat: h is the height, w the half width, arm the place of the hand."""
    top, (ax, ay) = -h + 17, arm
    g = back + '<path d="M-7 -20 V-4 H1 M7 -20 V-4 H15" fill="none" stroke="#4b3a2e" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M{-w*.75:.0f} {top+21} H{w*.75:.0f} L{w} -18 H{-w} Z" fill="{coat}" stroke="{coat}" stroke-width="8" stroke-linejoin="round"/>' + front
    g += f'<path d="M6 {top+27} L{ax} {ay}" stroke="{PAPER}" stroke-width="12" stroke-linecap="round"/><path d="M6 {top+27} L{ax} {ay}" stroke="{coat}" stroke-width="9" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="5" fill="{SKIN}"/>'
    g += f'<circle cx="0" cy="{top}" r="15" fill="{SKIN}"/><g transform="translate(0 {top})">{hair}</g><circle cx="5" cy="{top-1}" r="1.7" fill="{INK}"/><circle cx="11" cy="{top-1}" r="1.7" fill="{INK}"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def barsev(x, y, s=1.0, look=1, arm=(32, -70)):
    """The mule driver: broad, with a felt hat and a short beard."""
    hair = '<path d="M-14 1 C-14 14 -4 20 5 18 C14 17 16 8 14 3 C8 7 0 7 -6 3 Z" fill="#7b5a3a"/><path d="M-14 -5 C-13 -24 12 -26 14 -6 Z" fill="#4d5a3a"/><path d="M-22 -5 H22" stroke="#4d5a3a" stroke-width="5" stroke-linecap="round"/>'
    front = f'<path d="M0 -100 V-20" stroke="{INK}" stroke-width="1.3"/><path d="M-17 -56 H17" stroke="#c9a66b" stroke-width="5"/>'
    return folk(x, y, s, look, 140, 19, '#8a5a3b', arm, hair, '', front)


def mule(x, y, s=1.0, look=1, sit=False, load=True):
    """Perhaps, the lead mule. (x, y) is on the ground under her middle. She stands, or she sits like a dog."""
    leg = lambda a, b, c, d: f'<path d="M{a} {b} L{c} {d}" stroke="{FUR}" stroke-width="8" stroke-linecap="round"/><path d="M{c} {d-3} V{d}" stroke="{INK}" stroke-width="8" stroke-linecap="butt"/>'  # noqa: E731
    if sit:
        g = f'<path d="M-46 -8 C-62 -6 -66 -18 -60 -26" stroke="{FUR}" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M-46 0 C-58 -26 -34 -44 -12 -58 C8 -70 30 -72 34 -58 C38 -42 22 -30 10 -14 C2 -2 -10 0 -46 0 Z" fill="{FUR}"/>'
        g += leg(24, -46, 27, 0) + leg(14, -44, 15, 0) + f'<path d="M-34 -4 H-6" stroke="{FUR}" stroke-width="10" stroke-linecap="round"/><path d="M-6 -4 H2" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>'
        hx, hy = 24, -62
    else:
        g = f'<path d="M-46 -58 C-58 -50 -56 -36 -54 -28" stroke="{FUR}" stroke-width="5" fill="none" stroke-linecap="round"/>' + leg(-36, -40, -40, 0) + leg(-26, -40, -24, 0) + leg(24, -40, 22, 0) + leg(34, -40, 38, 0)
        g += f'<path d="M-48 -52 C-46 -72 34 -72 42 -58 C46 -40 30 -34 0 -34 C-30 -32 -48 -34 -48 -52 Z" fill="{FUR}"/>'
        hx, hy = 34, -60
    g += f'<path d="M{hx-10} {hy+4} L{hx+14} {hy-40} L{hx+30} {hy-34} L{hx+10} {hy+16} Z" fill="{FUR}" stroke="{FUR}" stroke-width="4" stroke-linejoin="round"/><path d="M{hx+12} {hy-46} C{hx+30} {hy-52} {hx+44} {hy-36} {hx+54} {hy-24} C{hx+52} {hy-14} {hx+40} {hy-16} {hx+18} {hy-28} Z" fill="{FUR}"/>'
    g += f'<path d="M{hx+45} {hy-31} L{hx+54} {hy-23} C{hx+52} {hy-15} {hx+46} {hy-15} {hx+40} {hy-17} Z" fill="#e6d9cc"/><circle cx="{hx+29}" cy="{hy-38}" r="2" fill="{INK}"/>'
    g += ''.join(f'<path d="M{hx+a} {hy-44} C{hx+a-8} {hy-60} {hx+a-4} {hy-74} {hx+a+2} {hy-78} C{hx+a+10} {hy-66} {hx+a+9} {hy-54} {hx+a+8} {hy-46} Z" fill="{FUR}" stroke="{INK}" stroke-width=".8"/>' for a in (9, 19))
    if load: g += (f'<g transform="translate(-4 -62) rotate({-32 if sit else 0})">' + f'<rect x="-24" y="-26" width="44" height="28" rx="4" fill="#d9b878" stroke="{INK}"/><path d="M-24 -12 H20 M-10 -26 V2 M8 -26 V2" stroke="#8a6a48" stroke-width="2.4"/><rect x="-17" y="0" width="30" height="22" rx="5" fill="{RED}" stroke="{INK}"/></g>')
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'

SNOW, SKY, ROCK = '#f7fafb', '#cfe3ee', '#b9c6cf'
def bold(x, y, s, size=18, c=INK, anchor='middle'): return text(x, y, s, size, c, anchor, 'font-weight="bold"')
def note(x, y, s, size=16, c=INK, anchor='middle'): return text(x, y, s, size, c, anchor)
def part(tau): return 3*tau**2-2*tau**3
def drop(x, y, r=3.2): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#a3203a"/>'
def larch(x, y, s=1.0):
    g = f'<path d="M0 0 V-92" stroke="{WOOD}" stroke-width="7" stroke-linecap="round"/>'
    g += ''.join(f'<path d="M0 {-a} L{-w} {-a+12} M0 {-a} L{w} {-a+12}" stroke="#8f7a4a" stroke-width="4" stroke-linecap="round"/>' for a, w in ((88, 10), (74, 18), (58, 25), (42, 30)))
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})">{g}</g>'
def house(x, y, s=1.0): return f'<g transform="translate({x} {y}) scale({s})"><rect x="-62" y="-64" width="124" height="64" fill="#a07b55" stroke="{INK}" stroke-width="2"/><path d="M-62 -48 H62 M-62 -32 H62 M-62 -16 H62" stroke="#7a5a3a" stroke-width="2"/><rect x="28" y="-128" width="18" height="40" fill="#a5533a" stroke="{INK}"/><path d="M-80 -60 L0 -112 L80 -60 Z" fill="#fff" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/><rect x="-16" y="-46" width="28" height="46" fill="#5a4028" stroke="{INK}"/></g>'


# ---- 1: the mule goes off alone
b = [f'<rect width="800" height="440" fill="{SKY}"/>', '<path d="M330 300 L520 96 L640 40 L800 10 V320 H330 Z" fill="#fff"/><path d="M640 40 L800 10 V120 L720 96 L690 128 Z" fill="#b9c6cf"/>']
b += ['<path d="M508 296 L742 214" stroke="#c3d2db" stroke-width="7" stroke-linecap="round"/>', larch(748, 216, .75), f'<path d="M0 316 Q200 286 420 300 T800 292 V440 H0 Z" fill="{SNOW}"/>']
b += [house(96, 330, 1.15), barsev(214, 392, 1.2, 1, (40, -88)), mule(520, 372, 1.45), cat(506, 246, .72)]
b += [person('abel', 292, 404, 1.12, 1, 6), person('oliver', 664, 408, 1.12, -1, 28), person('alice', 738, 414, 1.12, -1, 18)]
b += [note(748, 130, 'the larch', 17)]
save('1-mule.svg', 800, 440, b, 'A mule with a bag and a black cat on her load stands in the snow before a steep slope. A broad man, a professor and two children look at her')

# ---- 2: the red drops of one leg
k, x0, y0 = .8, 40, 142
b = [f'<rect width="800" height="290" fill="{SNOW}"/>', line(x0, y0, x0+900*k, y0, '#d5e0e6', 16)]
at = [900*part(i/90) for i in range(91)]
b += [drop(x0+k*a, y0) for a in at]
for p, q in zip(at[::18], at[18::18], strict=False):
    u, v = x0+k*p+2, x0+k*q-2
    b += [f'<path d="M{u:.1f} 172 V184 H{v:.1f} V172" fill="none" stroke="{BLUE}" stroke-width="2.4"/>', bold((u+v)/2, 208, f'{q-p:.0f} m', 19, BLUE)]
b += [note(400, 246, 'Each piece has eighteen drops. That is three minutes.', 19)]
b += [larch(x0+720, 128, .62), line(x0, 128, x0, 86, '#8b98a3', 13), note(x0-12, 70, 'stone two', 16, INK, 'start'), note(x0+720, 52, 'the larch', 16), cat(400, 128, .66), note(400, 76, 'most apart: 15 m', 17)]
b += [arrow(292, 100, 340, 100, INK, 2.4, 11)]
save('2-drops.svg', 800, 290, b, 'A row of red drops from stone two to the larch. They lie close together at both ends and far apart in the middle')

# ---- 3: the zigzag and the arrows of the mule
m, ox, oy = 30, 100, 520
def P(e, n): return ox+m*e, oy-m*n
C = [(0, 0), (8, 4), (0, 8), (8, 12), (0, 16)]
b = [f'<rect width="440" height="560" fill="{SNOW}"/>', '<path d="M'+' L'.join('{:.0f} {:.0f}'.format(*P(*c)) for c in C)+f'" fill="none" stroke="{ROCK}" stroke-width="11" stroke-linejoin="round" stroke-linecap="round"/>']
for (a, c), (d, e) in zip(C, C[1:], strict=False): b += [drop(*P(a+part(i/30)*(d-a), c+part(i/30)*(e-c)), 2.4) for i in range(31)]
b += [line(*P(8, 4), *P(8, 12), BLUE, 2.4, 'stroke-dasharray="7 7"'), '<circle cx="{:.0f}" cy="{:.0f}" r="8" fill="{}" stroke="#fff" stroke-width="2"/>'.format(*P(8, 8), BLUE), bold(P(8, 8)[0]-14, P(8, 8)[1]+6, 'Oliver', 17, BLUE, 'end')]
for c, lab in zip(C, ('2:30', '2:45', '3:00', '3:15', '3:30'), strict=True):
    x, y = P(*c); left = c[0] == 0; b += [bold(x+(-16 if left else 16), y+6, lab, 19, INK, 'end' if left else 'start')]
b += [note(P(8, 4)[0]+16, P(8, 4)[1]+26, 'the larch', 15, INK, 'start'), note(P(8, 12)[0]+16, P(8, 12)[1]+26, 'flat stone', 15, INK, 'start'), note(P(0, 0)[0]+26, P(0, 0)[1]+18, 'stone two', 15, INK, 'start')]
b += [f'<rect x="440" width="360" height="560" fill="{PAPER}"/>', line(440, 0, 440, 560, SOFT, 2), bold(620, 40, 'Her arrow, minute by minute', 19), note(788, 74, 'metres a second', 15, INK, 'end')]
def v(tau): return 6*tau*(1-tau)
for i, k in enumerate((6, 4, 2, 0, -2, -4, -6)):
    hy, w = 136+62*i, v(abs(k)/15); s, c = 74*w/sqrt(5), RED if k < 0 else GREEN
    b += [bold(456, hy, f'{3 if k >= 0 else 2}:{k % 60:02d}', 18, INK, 'start'), note(788, hy, f'{w:.1f}' if k else '0', 18, INK, 'end'), line(500, hy+14, 788, hy+14, SOFT, 1)]
    b += [arrow(620, hy, 620+(2 if k > 0 else -2)*s, hy-s, c, 4.5, 14) if k else f'<circle cx="620" cy="{hy-6}" r="6" fill="{INK}"/>']
save('3-arrow.svg', 800, 560, b, 'On the left the zigzag path with the times of its corners. On the right the arrows of the mule, which point left before three o clock, shrink to nothing and point right afterwards')

# ---- 4: the bag at the flat stone
b = [f'<rect width="800" height="440" fill="{SKY}"/>', '<path d="M0 130 L160 70 L300 122 L470 40 L640 110 L800 62 V340 H0 Z" fill="#fff"/>', f'<path d="M0 330 L800 210 V440 H0 Z" fill="{SNOW}"/>']
b += [f'<path d="M560 330 L586 292 L728 284 L752 322 L744 350 H572 Z" fill="#8b98a3" stroke="{INK}" stroke-width="2.4"/><path d="M570 312 Q600 276 660 280 Q720 272 746 308 Q690 296 650 304 Q600 300 570 312 Z" fill="#fff"/>']
b += [mule(430, 366, 1.5, 1), cat(414, 236, .74), person('alice', 326, 390, 1.2, 1, 22)]
b += [f'<g transform="translate(378 316) rotate(-14)"><rect x="-15" y="-10" width="30" height="20" fill="#fff" stroke="{INK}" stroke-width="1.8"/><path d="M-15 -10 L0 2 L15 -10" fill="none" stroke="{INK}" stroke-width="1.5"/></g>']
b += [person('oliver', 106, 420, 1.15, 1, -30)]
b += [f'<ellipse cx="{x}" cy="{y}" rx="8" ry="4.5" fill="#c3d2db"/>' for x, y in ((66, 424), (36, 414), (12, 424))]
save('4-bag.svg', 800, 440, b, 'A mule stands still beside a flat stone in the snow. A girl holds a letter to her red bag, a cat sits on the load, and a boy is still far behind')

# ---- the play
b = [f'<rect width="400" height="200" fill="{SNOW}"/>', f'<path d="M30 180 L160 144 L30 108 L160 72 L30 36" fill="none" stroke="{ROCK}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/>']
b += [mule(300, 180, .9), cat(290, 102, .46), f'<circle cx="220" cy="44" r="28" fill="#fff" stroke="{INK}" stroke-width="3"/>', line(220, 44, 220, 24, INK, 3), line(220, 44, 233, 44, INK, 4)]
save('play-still.svg', 400, 200, b, 'A zigzag path, a clock that shows three, and a mule with a cat on her load')
