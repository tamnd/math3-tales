"""The pictures of N2 3.4. The Elbow is y = x^2 with ten metres for one unit, as in sums.py."""
from kit import GOLD, GREEN, INK, PAPER, RED, SKIN, SOFT, WOOD, arrow, cat, line, person, save, text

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
def path(P, c, w, extra=''): return '<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in P)+f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def ring(x, y, r, c, w, extra=''): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="none" stroke="{c}" stroke-width="{w}" {extra}/>'
def dot(x, y, r, c, e='#fff'): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="{e}" stroke-width="2"/>'
def box(x, y, s=1.0, turn=0): return f'<g transform="translate({x} {y}) rotate({turn}) scale({s})"><rect x="-34" y="-46" width="68" height="46" rx="3" fill="#6f4a33" stroke="{INK}" stroke-width="2"/><path d="M-34 -30 H34 M-22 -46 V0 M22 -46 V0" stroke="#4b3121" stroke-width="3"/><path d="M-16 -20 H16 M-12 -12 H12" stroke="{GOLD}" stroke-width="3.4"/></g>'
def sledge(x, y, s=1.0, turn=0): return f'<g transform="translate({x} {y}) rotate({turn}) scale({s})"><path d="M-86 0 H70 Q92 0 92 -22" fill="none" stroke="{WOOD}" stroke-width="7" stroke-linecap="round"/><path d="M-80 -17 H74 M-60 -17 V0 M-10 -17 V0 M44 -17 V0" stroke="{WOOD}" stroke-width="6" stroke-linecap="round"/></g>'


# ---- 1: around the post
b = ['<rect width="800" height="470" fill="#cfe3ee"/>', f'<path d="M0 120 L150 40 L300 110 L470 30 L640 112 L800 56 V470 H0 Z" fill="{SNOW}"/>', '<path d="M0 150 Q400 110 800 150 V470 H0 Z" fill="#eef4f7"/>']
b += ['<ellipse cx="400" cy="282" rx="330" ry="112" fill="none" stroke="#b9c6cf" stroke-width="13"/><ellipse cx="400" cy="282" rx="330" ry="112" fill="none" stroke="#dfe9ef" stroke-width="5"/>']
b += [line(400, 284, 400, 178, WOOD, 12), line(400, 206, 566, 336, RED, 4), bold(520, 262, '8 m', 24, RED), barsev(452, 268, .78, -1, (30, -90))]
b += [person('alice', 200, 214, .74, 1, 20), person('abel', 142, 222, .78, 1, 40)]
b += [mule(560, 408, 1.1, 1, False, False), line(512, 360, 300, 388, INK, 3), sledge(218, 412, 1.0, 0), person('oliver', 180, 398, .92, 1, 10).replace('scale(', 'rotate(-13) scale(', 1), box(246, 394, .95), cat(640, 166, .66)]
save('1-meadow.svg', 800, 470, b, 'A mule runs in a circle around a post in the snow, on a rope of eight metres. Behind it a boy leans inwards on a sledge with a box. Three people and a cat look on')

# ---- 2: the Elbow from above with the thread
U, x0, y0 = 236, 400, 420
def G(x, y): return x0+U*x, y0-U*y
P = [G(k/50, (k/50)**2) for k in range(-70, 71)]
b = ['<rect width="800" height="520" fill="#d3e0e8"/>', '<path d="'+'M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in P)+' Z" fill="#a9b6bf"/>', path(P, '#8b98a3', 38), path(P, '#fff', 33)]
b += ['<path d="M0 520 V470 Q200 450 320 480 T560 478 T800 462 V520 Z" fill="#a9c6d7"/>', note(400, 508, 'the gully', 17), bold(400, 250-172, 'rock', 18, '#4b5660')]
b += [ring(*G(0, 1), U, RED, 3, 'stroke-dasharray="10 7"'), line(*G(-1, 1), *G(1, 1), RED, 4), line(*G(0, 1), *G(0, 0), RED, 4), *(dot(*G(*p), 9, RED) for p in ((-1, 1), (1, 1), (0, 0)))]
b += [bold(G(-.5, 1)[0], G(0, 1)[1]-12, '10 m', 22, RED), bold(G(.5, 1)[0], G(0, 1)[1]-12, '10 m', 22, RED), bold(G(0, .5)[0]+14, G(0, .5)[1], '10 m', 22, RED, 'start')]
b += [arrow(64, 150, 112, 276, INK, 3, 12), note(24, 306, 'from metre 6,600', 17, INK, 'start'), note(776, 130, 'to the hut', 17, INK, 'end'), arrow(690, 276, 738, 150, INK, 3, 12)]
save('2-elbow.svg', 800, 520, b, 'A bend seen from above. A red thread of twenty metres goes from one arm to the other, and from its middle it is ten metres to the tip. A dashed circle goes through the three places, but between them it does not lie on the path')

# ---- 3: the box goes
b = ['<rect width="800" height="470" fill="#cfe0d6"/>', '<path d="M0 0 H330 L300 120 L360 210 L300 300 H0 Z" fill="#8f9da7"/><path d="M120 0 L170 130 L120 290 M250 0 L230 90 L280 200" stroke="#7c8a94" stroke-width="3" fill="none"/>']
b += [f'<path d="M0 300 Q260 268 470 304 T800 262 V350 Q560 392 420 372 T0 386 Z" fill="{SNOW}"/>', '<path d="M0 366 Q260 340 420 352 T800 330 V470 H0 Z" fill="#a9c6d7"/><path d="M0 420 Q260 396 460 414 T800 392 V470 H0 Z" fill="#8fb0c4"/>']
b += [sledge(330, 334, 1.15, 4), person('oliver', 292, 324, 1.06, 1, -40).replace('scale(', 'rotate(-34) scale(', 1), box(506, 420, 1.25, 24)]
b += [f'<path d="M{a} {y} q-14 -4 -30 -2" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>' for a, y in ((432, 372), (424, 392), (438, 412))]
b += [person('alice', 716, 286, .74, -1, 40), person('abel', 768, 282, .78, -1, 10), cat(612, 302, .66).replace('scale(', 'scale(', 1)]
save('3-box.svg', 800, 470, b, 'A boy leans far over to the rock on a sledge that runs without its box. The box is already in the air over the edge of the path. On the other arm stand a girl, a professor and a cat')

# ---- 4: three places run together
U, x0, y0 = 250, 400, 470
P = [G(k/50, (k/50)**2) for k in range(-67, 68)]
b = [f'<rect width="800" height="520" fill="{PAPER}"/>', path(P, '#b9c6cf', 13)]
for h, c in ((1, SOFT), (.5, GOLD), (.25, GREEN)):
    r = (1+h*h)/2; b += [ring(*G(0, r), U*r, c, 3.4), dot(*G(-h, h*h), 8, c), dot(*G(h, h*h), 8, c)]
b += [ring(*G(0, .5), U/2, RED, 5), dot(*G(0, 0), 9, RED), line(*G(0, .5), *G(0, 0), RED, 3), bold(G(0, .3)[0]+10, G(0, .3)[1], '5 m', 22, RED, 'start')]
b += [bold(262, 84, '10 m', 20, '#8a8474', 'start'), bold(400, 148, '6.25 m', 20, '#96700f')]
save('4-circles.svg', 800, 520, b, 'A bend with four circles that touch its lowest place. They go through two more places of the bend, and when these come closer the circles get smaller. The last one, in red, has five metres')

# ---- the play
U, x0, y0 = 90, 200, 180
P = [G(k/50, (k/50)**2) for k in range(-68, 69)]
b = [f'<rect width="400" height="200" fill="{SNOW}"/>', path(P, '#b9c6cf', 9), ring(*G(0, .5), U/2, RED, 4), ring(*G(0, .85), U*.85, SOFT, 3, 'stroke-dasharray="7 6"'), ring(*G(0, .28), U*.28, SOFT, 3, 'stroke-dasharray="7 6"'), dot(*G(0, 0), 6, RED), bold(352, 112, '?', 40, RED)]
save('play-still.svg', 400, 200, b, 'A bend with a red circle that fits it and two dashed ones that do not')
