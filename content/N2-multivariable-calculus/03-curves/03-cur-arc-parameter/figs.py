"""The pictures of N2 3.3. The places on the path are the numbers of sums.py."""
from kit import BLUE, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

FUR = '#8a7768'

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
def larch(x, y, s=1.0):
    g = f'<path d="M0 0 V-92" stroke="{WOOD}" stroke-width="7" stroke-linecap="round"/>'
    g += ''.join(f'<path d="M0 {-a} L{-w} {-a+12} M0 {-a} L{w} {-a+12}" stroke="#8f7a4a" stroke-width="4" stroke-linecap="round"/>' for a, w in ((88, 10), (74, 18), (58, 25), (42, 30)))
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})">{g}</g>'
WALK = (('Oliver', 40, BLUE), ('Alice', 30, '#b8860b'), ('the professor', 20, '#7b4a8f'))
def path(P, c, w, extra=''): return '<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in P)+f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def fog(x, y, w, h=16, o=.8): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="#fff" opacity="{o}"/>'


# ---- 1: three people at half way
C = [(140, 520), (610, 420), (190, 320), (610, 220), (190, 120)]
b = ['<rect width="800" height="560" fill="#dfe9ef"/>', f'<path d="M0 90 L230 40 L520 70 L800 20 V560 H0 Z" fill="{SNOW}"/>']
b += ['<path d="M'+' L'.join(f'{x} {y}' for x, y in C)+f'" fill="none" stroke="{ROCK}" stroke-width="12" stroke-linejoin="round" stroke-linecap="round"/>']
b += [larch(650, 424, .7), f'<path d="M632 226 L642 206 H704 L714 226 L708 236 H638 Z" fill="#8b98a3" stroke="{INK}" stroke-width="2"/>']
b += [person('oliver', 150, 142, .82, 1, -30), person('alice', 596, 246, .82, 1, 20), person('abel', 146, 344, .82, 1, 0), cat(664, 206, .5)]
b += [fog(x, y, w, h, o) for x, y, w, h, o in ((240, 88, 420, 34, .9), (330, 138, 200, 22, .8), (-40, 190, 440, 30, .92), (420, 272, 400, 28, .85), (-30, 402, 400, 34, .9), (430, 350, 420, 26, .75), (250, 470, 420, 30, .85))]
b += [bold(222, 112, 'metre 3,600', 18, INK, 'start'), bold(512, 227, 'metre 2,700', 18, INK, 'end'), bold(286, 327, 'metre 1,800', 18, INK, 'start'), note(160, 546, 'stone two', 16, INK, 'start'), note(690, 434, 'the larch', 16, INK, 'start')]
b += [note(110, 52, '&quot;Hello?&quot;', 17), note(714, 160, '&quot;Hello?&quot;', 17), note(92, 246, '&quot;Hello?&quot;', 17)]
save('1-halfway.svg', 800, 560, b, 'A zigzag path in the fog. A boy waits at the top, a girl at the third corner beside a flat stone, and a professor at the second corner')

# ---- 2: metres against minutes
x0, y0, u, v = 104, 420, 13.2, .3
def G(t, s): return x0+u*t, y0-v*s
b = [f'<rect width="800" height="490" fill="{PAPER}"/>']
b += [line(*G(t, 0), *G(t, 1300), SOFT, 1) for t in (10, 30, 40)] + [line(*G(0, s), *G(42, s), SOFT, 1) for s in (200, 400, 800, 1000, 1200)]
b += [line(*G(0, 600), *G(42, 600), RED, 4), line(*G(20, 0), *G(20, 1300), '#8b98a3', 3, 'stroke-dasharray="9 7"')]
b += [arrow(*G(0, 0), *G(43, 0), INK, 2, 10), arrow(*G(0, 0), *G(0, 1330), INK, 2, 10)]
for name, w, c in WALK:
    t = min(40, 1250/w); b += [line(*G(0, 0), *G(t, w*t), c, 4), bold(G(t, w*t)[0]+8, G(t, w*t)[1]+(4 if w < 40 else -6), name, 18, c, 'start')]
    b += [f'<circle cx="{G(20, 20*w)[0]}" cy="{G(20, 20*w)[1]:.1f}" r="6" fill="#fff" stroke="{INK}" stroke-width="2.4"/>', f'<circle cx="{G(600/w, 600)[0]:.1f}" cy="{G(600/w, 600)[1]:.1f}" r="6" fill="{RED}"/>']
b += [note(G(t, 0)[0], y0+24, str(t), 16) for t in (0, 10, 20, 30, 40)] + [note(x0-10, G(0, s)[1]+6, f'{s:,}', 16, INK, 'end') for s in (200, 400, 600, 800, 1000, 1200)]
b += [note(G(20, 0)[0], y0+50, 'minutes', 17), note(26, 26, 'metres', 17, INK, 'start'), bold(792, G(0, 600)[1]+6, 'rock', 18, RED, 'end'), bold(G(20, 1300)[0], 26, 'after 20 minutes', 17, '#6b7883')]
save('2-list.svg', 800, 490, b, 'Three straight lines show how far Oliver, Alice and the professor are after some minutes. The upright line of 20 minutes meets them at 800, 600 and 400 metres. The level line of the rock is at 600 metres')

# ---- 3: the rope on the Long Bend
b = [f'<rect width="800" height="470" fill="{SKY}"/>', '<path d="M0 0 H800 V330 H0 Z" fill="#a9b6bf"/><path d="M0 60 L120 90 L250 40 L410 86 L560 34 L690 78 L800 40 V0 H0 Z" fill="#e6eef3"/><path d="M60 330 L110 150 L90 90 M330 330 L300 190 L350 110 M640 330 L668 200 L640 120" stroke="#97a5af" stroke-width="3" fill="none"/>']
b += [f'<path d="M0 318 Q200 306 420 316 T800 308 V352 Q600 366 380 356 T0 362 Z" fill="{SNOW}"/>', '<path d="M0 362 Q180 348 380 356 T800 352 V470 H0 Z" fill="#c9dbe6"/><path d="M0 418 Q220 396 430 412 T800 404 V470 H0 Z" fill="#a9c6d7"/>']
H = [(24+124*k, 226-2*(k % 2)) for k in range(7)]
b += [f'<circle cx="{x}" cy="{y}" r="4" fill="{INK}"/>' for x, y in H]
b += [path([(-20, 227), *H[:6]], RED, 4), *(line(x, y, x, y+15, INK, 5) for x, y in H[:6])]
b += [f'<path d="M644 224 Q560 292 424 274 Q330 262 262 246" fill="none" stroke="{RED}" stroke-width="3.4"/>']
b += [mule(196, 342, 1.24, 1, False, False), f'<ellipse cx="190" cy="248" rx="42" ry="14" fill="{RED}" stroke="#7d2407" stroke-width="2"/><ellipse cx="190" cy="236" rx="38" ry="12" fill="{RED}" stroke="#7d2407" stroke-width="2"/><ellipse cx="190" cy="232" rx="17" ry="5" fill="#7d2407"/>', cat(192, 228, .6)]
b += [person('alice', 368, 348, 1.12, 1, 20), person('abel', 520, 350, 1.16, 1, 24), person('oliver', 700, 346, 1.14, -1, 62)]
b += ['<g transform="translate(656 226) rotate(-24)"><path d="M0 0 V40" stroke="#8a6a48" stroke-width="6" stroke-linecap="round"/><rect x="-15" y="-9" width="30" height="15" rx="2" fill="#4b5660"/></g>', *(line(564+7*i, 216, 572+7*i, 192, INK, 4) for i in range(3))]
save('3-rope.svg', 800, 470, b, 'A narrow path on a rock wall over the bowl. A boy hammers a peg, the professor holds more pegs, a girl lets out red rope from the coil on the mule, and a cat sits on the coil')

# ---- 4: one path and two halves
k, x0, y0 = .1, 60, 220
def X(m): return x0+k*m
b = [f'<rect width="800" height="400" fill="{SNOW}"/>', line(x0, y0, X(3600), y0, ROCK, 14), line(X(3600), y0, X(6800), y0, '#8fb0c4', 14)]
b += [line(x0-8, y0+2, x0-8, y0-54, '#8b98a3', 14), note(x0-8, y0-68, 'stone two', 16)]
b += [f'<path d="M{X(6800)-30} {y0+4} V{y0-30} Q{X(6800)} {y0-66} {X(6800)+30} {y0-30} V{y0+4} Z" fill="#a07b55" stroke="{INK}" stroke-width="2"/><rect x="{X(6800)-8}" y="{y0-22}" width="16" height="26" fill="#5a4028"/>', note(X(6800), y0-68, 'there', 16)]
b += [f'<path d="M{X(2700)-34} {y0-6} L{X(2700)-26} {y0-34} H{X(2700)+22} L{X(2700)+28} {y0-6} Z" fill="#8b98a3" stroke="{INK}" stroke-width="2"/>', bold(X(2700)-3, y0-13, 'B', 19, '#fff'), line(X(3400), y0-4, X(3400), y0-66, INK, 6), f'<rect x="{X(3400)-16}" y="{y0-86}" width="32" height="28" rx="2" fill="#4b5660" stroke="{INK}"/>', bold(X(3400), y0-65, 'D', 19, '#fff')]
b += [line(X(2700), y0-112, X(3400), y0-112, RED, 3), line(X(2700), y0-120, X(2700), y0-104, RED, 3), line(X(3400), y0-120, X(3400), y0-104, RED, 3), bold(X(3050), y0-126, '700 m', 21, RED)]
b += [bold(20, y0+52, 'metres', 16, INK, 'start'), bold(20, y0+118, 'hours', 16, INK, 'start')]
for m, c in ((0, INK), (3400, INK), (6800, INK)): b += [line(X(m), y0+10, X(m), y0+26, c, 2.4)]
b += [bold(X(3400), y0+52, '3,400', 20), note(X(6800), y0+52, '6,800', 18), line(X(3400)-190, y0+46, X(3400)-40, y0+46, SOFT, 3), line(X(3400)+40, y0+46, X(6800)-40, y0+46, SOFT, 3)]
b += [line(X(m), y0+84, X(m), y0+98, INK, 2.4) for m in (0, 1800, 2700, 3600, 6800)] + [line(X(0), y0+91, X(6800), y0+91, INK, 1.6)]
b += [bold(X(2700), y0+122, '1½', 20)] + [note(X(m), y0+122, h, 18) for m, h in ((1800, '1'), (3600, '2'), (6800, '3'))]
save('4-halves.svg', 800, 400, b, 'The path as one line of 6,800 metres. Half of the metres is at 3,400, where the post with the D stands. Half of the three hours is at 2,700, at the stone with the B')

# ---- the play
b = [f'<rect width="400" height="200" fill="{SNOW}"/>', f'<path d="M40 176 L330 136 L40 96 L330 56 L40 20" fill="none" stroke="{ROCK}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/>']
b += [f'<circle cx="{x}" cy="{y}" r="10" fill="{c}" stroke="#fff" stroke-width="2"/>' for (x, y), (_, _, c) in zip(((298, 140), (233, 149), (169, 158)), WALK, strict=True)] + [f'<path d="M214 118 L252 114 L262 126 L236 138 L210 130 Z" fill="#8b98a3" stroke="{INK}" stroke-width="2"/>', bold(368, 112, '?', 40, RED)]
save('play-still.svg', 400, 200, b, 'A zigzag path with three coloured dots and a rock')
