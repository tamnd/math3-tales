"""The pictures of G1 5.4: the dealer's stall, the cricket on the string, the road past all the numbers, a few rugs on it."""
from kit import *

LEATHER, BAMBOO, TIN = '#8a4b2a', '#d8b25a', '#aeb8bd'
SKY, FIELD, DUST = '#eef3ee', '#dfe6cf', '#e9dcc0'

def case(x, y, w, h, c, kind=''):
    """A closed suitcase from the front; (x, y) is the middle of its base."""
    lid = h*.36
    g = f'<path d="M{x-w*.14} {y-h} C{x-w*.14} {y-h-15} {x+w*.14} {y-h-15} {x+w*.14} {y-h}" fill="none" stroke="{INK}" stroke-width="4.5"/>'
    g += f'<rect x="{x-w/2}" y="{y-h}" width="{w}" height="{h}" rx="6" fill="{c}" stroke="{INK}" stroke-width="2"/>'
    if kind == 'bamboo': g += ''.join(line(x-w/2+d, y-h+3, x-w/2+d, y-3, '#9a7426', 1.3) for d in range(9, int(w)-3, 9))+line(x-w/2, y-h*.2, x+w/2, y-h*.2, '#9a7426', 3)+line(x-w/2, y-h*.84, x+w/2, y-h*.84, '#9a7426', 3)
    if kind == 'tin': g += ''.join(f'<circle cx="{x+sx*(w/2-7)}" cy="{y-h/2+sy*(h/2-7)}" r="2.2" fill="{INK}"/>' for sx in (-1, 1) for sy in (-1, 1))+line(x-w*.3, y-h*.9, x-w*.42, y-h*.62, '#fff', 3)
    g += line(x-w/2, y-h+lid, x+w/2, y-h+lid, INK, 2)
    if kind == 'bamboo': return g+line(x-9, y-h+lid+6, x+9, y-h+lid+6, WOOD, 6)           # the peg
    return g+''.join(f'<rect x="{x+k*w*.28-6}" y="{y-h+lid-5}" width="12" height="11" rx="2" fill="{GOLD}" stroke="{INK}"/>' for k in (-1, 1))

def cricket(x, y, s=1.0, look=1, c=TIN):
    """The cricket of tin with a key in its back; (x, y) is under its feet."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look} {s})" stroke="{INK}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'
    g += f'<path d="M-5 -8 L-17 -23 L-23 0 M3 -6 L6 0 M9 -7 L13 0" fill="none" stroke-width="2.4"/><path d="M-20 -7 C-10 -19 6 -19 15 -13 C15 -6 4 -3 -20 -7 Z" fill="{c}"/><circle cx="17" cy="-13" r="6" fill="{c}"/>'
    g += '<path d="M20 -18 C26 -28 31 -28 35 -25 M17 -19 C20 -31 25 -34 30 -34" fill="none" stroke-width="1.3"/><circle cx="19" cy="-14" r="1.2" fill="#3b3a36"/>'
    return g+f'<path d="M-2 -16 L-2 -23" stroke-width="2.4"/><path d="M-2 -23 C-12 -23 -12 -32 -2 -25 C8 -32 8 -23 -2 -23 Z" fill="{GOLD}"/></g>'

def house(x, y, c, s=1.0, w=1.5):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.3f})"><rect x="-13" y="-20" width="26" height="20" fill="#fff" stroke="{INK}" stroke-width="{w}"/>'
            f'<path d="M-17 -19 L0 -35 L17 -19 Z" fill="{c}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/><rect x="-4" y="-12" width="8" height="12" fill="{WOOD}"/></g>')
def hop(x1, x2, y, h, c=INK, w=1.8, extra=''): return f'<path d="M{x1:.1f} {y:.1f} Q{(x1+x2)/2:.1f} {y-2*h:.1f} {x2:.1f} {y:.1f}" fill="none" stroke="{c}" stroke-width="{w}" {extra}/>'
def knob(x, y, gone=False): return f'<circle cx="{x}" cy="{y}" r="8" '+(f'fill="none" stroke="{RED}" stroke-width="2.4" stroke-dasharray="4 3.4"/>' if gone else f'fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/>')

# the road: block m holds the houses m*omega+1, m*omega+2, ...; the first block is wide, the next ones get narrower
P, Q = .47, .8
def spot(m, n): return 1-P**m+P**m*(1-P)*(1-Q**n)
def road(x0, wide, y, near=1.0, blocks=6):
    """The houses in the order of drawing: the blacksmith and the others of his kind are larger and have an open door."""
    g = []
    for m in range(blocks):
        for n in range(1 if m == 0 else 0, 60):
            here = P**m*(1-P)*Q**n*(1-Q)*wide; s = here/26 if n else P**m*1.35
            if s < .02 and n: break
            g.append((x0+wide*spot(m, n), y, m, n, min(s, .95)*near))
    return g

# 1. the stall at the foot of the steps
b = [f'<rect width="760" height="270" fill="{SKY}"/>', f'<rect y="270" width="760" height="66" fill="{DUST}"/>']
b += [f'<rect x="{x}" y="0" width="30" height="190" fill="#f7f2e6" stroke="{INK}" stroke-width="1.4"/>' for x in (18, 108)]+[f'<rect x="60" y="66" width="38" height="124" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/>']
b += [f'<rect x="0" y="{190+20*i}" width="{170+26*i}" height="20" fill="#ece5d3" stroke="{INK}" stroke-width="1.4"/>' for i in range(4)]
b += [f'<g transform="translate(148 190)">{person("abel", 0, 0, .92)}<path d="M20 -78 h14 l-2 12 h-10 Z" fill="#fff" stroke="{INK}" stroke-width="1.4"/><path d="M27 -83 c-4 -5 4 -7 0 -13" stroke="#b8b2a2" stroke-width="1.8" fill="none"/></g>']
b += [f'<rect x="356" y="218" width="268" height="13" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>', line(624, 224, 664, 214, WOOD, 7)]
for x in (404, 576): b += [f'<circle cx="{x}" cy="272" r="33" fill="none" stroke="{INK}" stroke-width="7"/>']+[line(x-31*cos(radians(a)), 272-31*sin(radians(a)), x+31*cos(radians(a)), 272+31*sin(radians(a)), INK, 2.6) for a in (0, 45, 90, 135)]+[f'<circle cx="{x}" cy="272" r="5" fill="{GOLD}"/>']
b += [case(396, 218, 74, 50, LEATHER), case(488, 218, 88, 58, BAMBOO, 'bamboo'), case(580, 218, 74, 50, TIN, 'tin'), cricket(520, 159, .95, -1)]
b += [line(432, 218, 432, 44, WOOD, 6), '<g transform="rotate(-3 432 44)">', f'<rect x="386" y="18" width="92" height="68" rx="4" fill="#fffdf7" stroke="{INK}" stroke-width="2.4"/>', f'<circle cx="432" cy="52" r="19" fill="none" stroke="{GREEN}" stroke-width="8"/><circle cx="432" cy="52" r="8" fill="{GREEN}"/>', line(398, 80, 466, 24, RED, 5.5), '</g>']
b += [person('oliver', 300, 312, 1.08, 1, 25), person('alice', 238, 316, 1.08, 1, -20), person('dealer', 690, 312, 1.14, -1, 35), cat(490, 314, .86, INK, 1)]
save('1-stall.svg', 760, 336, b, 'A cart with suitcases of leather, bamboo and tin at the foot of a flight of steps, under a sign with a crossed-out rug. A cricket of tin sits on the bamboo suitcase; a man in a hat, two children, a professor with a cup of tea and a black cat look at it')

# 2. the cricket on the string: halves above, the missing knob below
X = lambda t: 70+620*t; Y = 132
b = [line(X(0), Y, X(1), Y, RED, 4)]
wild = [((n*.6180339887)**1 % 1) for n in range(1, 60)]
b += [hop(X(p), X(q), Y, 14+62*abs(p-q), '#8d8a80', 1.3, 'opacity=".55"') for p, q in zip(wild[:15], wild[1:16], strict=True)]
b += [line(X(t), Y-5, X(t), Y+5, INK, 2) for t in wild]
lo, hi, y = 0.0, 1.0, Y+22
for side in 'RLRRL':                            # the half that he keeps
    mid = (lo+hi)/2; keep = (mid, hi) if side == 'R' else (lo, mid); drop = (lo, mid) if side == 'R' else (mid, hi)
    b += [f'<rect x="{X(drop[0]):.1f}" y="{y}" width="{X(drop[1])-X(drop[0]):.1f}" height="11" fill="{SOFT}" opacity=".6"/>', f'<rect x="{X(keep[0]):.1f}" y="{y}" width="{X(keep[1])-X(keep[0]):.1f}" height="11" fill="{BLUE}" opacity=".75"/>']
    lo, hi = keep; y += 16
b += [arrow(X((lo+hi)/2), y+18, X((lo+hi)/2), y+2, BLUE, 2.6, 9), knob(X(0), Y), knob(X(1), Y), cricket(X(wild[15]), Y-3, .9, -1), text(X(0)-22, Y+6, '0', 19), text(X(1)+22, Y+6, '1', 19)]
Y2 = 330; stops = [1/n for n in range(2, 40)]
b += [line(X(0)+10, Y2, X(1)-10, Y2, RED, 4), knob(X(0), Y2, True), knob(X(1), Y2, True)]
b += [hop(X(p), X(q), Y2, 5+95*(p-q), INK, 1.8) for p, q in zip(stops[:12], stops[1:13], strict=True)]+[line(X(t), Y2-5, X(t), Y2+5, INK, 2) for t in stops if t > .03]
b += [text(X(1/n), Y2+27, f'1/{n}', 17) for n in (2, 3, 4, 5)]+[arrow(X(.15), Y2+42, X(.02), Y2+42, RED, 2.6, 10), cricket(X(.5)+4, Y2-3, .9, -1)]
b = [f'<g transform="translate(0 -46)">{"".join(b)}</g>']
save('2-cricket.svg', 760, 346, b, 'Above: a string with two knobs and hops without order; under it five bars, each one half of the bar before. Below: a string without its two knobs, with hops at 1/2, 1/3, 1/4 and so on towards the missing knob')

# 3. the first stretch of the road
def draw_road(y, near, blocks=6, x0=16, wide=728):
    b, H = [], road(x0, wide, y, near, blocks); C = ['#c2410c', '#1d4ed8', '#4d7c5a', '#c79a2b']
    for x, _, m, n, s in reversed(H):
        if n or m == 0: b.append(house(x, y, C[(n+m) % 4], s))
    return b, H
def smithy(x, y, s=1.0): return house(x, y, INK, s)+f'<g transform="translate({x:.1f} {y:.1f}) scale({s*.8})"><path transform="translate(6 21)" d="M-46 0 h18 l-5 -7 v-6 h11 l-2 -7 h-20 l-10 3 l9 4 v6 Z" fill="{INK}"/><path d="M8 -40 c-9 -8 8 -12 0 -24 c-6 -10 6 -13 2 -22" fill="none" stroke="#b8b2a2" stroke-width="4" stroke-linecap="round"/></g>'
def mill(x, y, s=1.0):
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M-11 0 L-7 -36 L7 -36 L11 0 Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/><path d="M-9 -35 L0 -47 L9 -35 Z" fill="{RED}" stroke="{INK}" stroke-width="1.4"/><rect x="-3.5" y="-11" width="7" height="11" fill="{WOOD}"/>'
    return g+''.join(f'<path d="M0 -36 L{24*cos(radians(a)):.1f} {-36-24*sin(radians(a)):.1f} L{24*cos(radians(a+17)):.1f} {-36-24*sin(radians(a+17)):.1f} Z" fill="{SOFT}" stroke="{INK}" stroke-width="1.2"/>' for a in (20, 110, 200, 290))+'</g>'
X0, WW, y = 16, 728, 170; at = lambda m, n=0: X0+WW*spot(m, n)
b = [f'<rect width="760" height="{y-2}" fill="{SKY}"/>', f'<rect y="{y-2}" width="760" height="78" fill="{FIELD}"/>', f'<rect y="{y}" width="760" height="20" fill="{DUST}"/>', line(0, y, 760, y, INK, 1.6), line(0, y+20, 760, y+20, INK, 1.6)]
g = at(0, 5)+8                                  # the smith's garden begins after number 5
b += [f'<path d="M{g:.1f} {y} C{g+20:.1f} {y-92} {at(1)-90:.1f} {y-104} {at(1)+4:.1f} {y-104} C{at(1)+26:.1f} {y-100} {at(1)+26:.1f} {y-40} {at(1)+25:.1f} {y} Z" fill="{GREEN}" opacity=".24" stroke="{GREEN}" stroke-width="2.4" stroke-dasharray="7 5"/>']
h, _ = draw_road(y, 1.12); b += h
b += [smithy(at(1), y, 1.35), mill(at(2), y, .98), mill(at(3), y, .46)]
b += [house(at(4), y, INK, .3, 2.4), house(at(5), y, INK, .15, 3)]
b += [text(at(0, n), y+44, str(n), z) for n, z in ((1, 21), (2, 19), (3, 17), (4, 15), (5, 13))]+[f'<circle cx="{at(0, 7)+9*i:.1f}" cy="{y+39}" r="1.9" fill="{INK}"/>' for i in range(3)]
b += [text(at(1), y+45, 'ω', 24), text(at(2), y+44, 'ω·2', 18), text(at(3), y+43, 'ω·3', 14)]
b += [person('dealer', at(0, 1)-54, y+19, .62, 1, 20)]
save('3-road.svg', 760, 246, b, 'A road with the houses 1, 2, 3 and so on, closer and closer; after all of them a smithy with an anvil, then more houses, then a mill. A green garden round the smithy reaches back over nearly all the numbered houses')

# 4. a few rugs, and the house of the longest one
y = 104; b = [f'<rect width="760" height="{y-2}" fill="{SKY}"/>', f'<rect y="{y-2}" width="760" height="136" fill="{FIELD}"/>', line(0, y, 760, y, INK, 1.8)]
h, _ = draw_road(y, 1.0); b += h+[smithy(at(1), y, 1.2), mill(at(2), y, .9), mill(at(3), y, .42), house(at(4), y, INK, .3, 2.4)]
top = at(1, 3); ends = [(at(0, 3), GOLD), (at(0, 6), GREEN), (at(1), BLUE), (at(1, 1), '#7c3aed'), (top, RED)]
for i, (e, c) in enumerate(ends): b.append(f'<rect x="0" y="{y+10+16*i}" width="{e-7:.1f}" height="12" fill="{c}" opacity=".78"/>'+''.join(line(e-7+d, y+12+16*i+j*4, e-3+d, y+12+16*i+j*4, c, 1.4) for d in (0,) for j in range(3)))
b += [f'<circle cx="{top:.1f}" cy="{y-11}" r="19" fill="none" stroke="{RED}" stroke-width="3.4"/>', arrow(top+16, y+80, 740, y+80, INK, 2.6, 11), line(top, y+12, top, y+96, RED, 1.8, 'stroke-dasharray="4 4"')]
save('4-rugs.svg', 760, 214, b, 'The same road with five rugs, each of which reaches from the beginning to just before a house. The house of the longest rug has a red ring and no rug, and the road goes on behind it')

# the still picture of the play
X = lambda t: 36+468*t
b = [line(X(0), 80, X(1), 80, RED, 4), knob(X(0), 80), knob(X(1), 80)]
b += [hop(X(p), X(q), 80, 9+44*abs(p-q), '#8d8a80', 1.3, 'opacity=".6"') for p, q in zip(wild[:11], wild[1:12], strict=True)]+[line(X(t), 75, X(t), 85, INK, 2) for t in wild]
b += [f'<rect x="{X(.5):.1f}" y="92" width="{X(1)-X(.5):.1f}" height="10" fill="{BLUE}" opacity=".75"/>', f'<rect x="{X(.5):.1f}" y="106" width="{X(.75)-X(.5):.1f}" height="10" fill="{BLUE}" opacity=".75"/>', cricket(X(wild[11]), 77, .9, 1)]
for m in range(7):
    for n in range(40):
        t = 1-.6**m+.6**m*.4*(1-.72**n); tall = (46 if n == 0 else 26)*(.6**m*.72**n)**.35
        b.append(line(X(t), 200, X(t), 200-tall, INK if n else RED, max(.7, (3.4 if n == 0 else 2.2)*(.6**m*.72**n)**.4)))
b.append(line(X(0), 200, X(1), 200, INK, 2))
save('play-still.svg', 540, 220, b, 'Above, a string with hops and two halves in blue. Below, a road as a row of sticks, closer and closer, with a tall stick after each endless row')
