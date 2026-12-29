"""The pictures of N2 3.2. The bend, the ropes and the staircases are drawn from the rule of sums.py."""
from kit import BLUE, GOLD, INK, PAPER, RED, SKIN, SOFT, WOOD, cat, line, person, save, text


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


SNOW, SKY, ROCK = '#f7fafb', '#cfe3ee', '#b9c6cf'
def bold(x, y, s, size=18, c=INK, anchor='middle'): return text(x, y, s, size, c, anchor, 'font-weight="bold"')
def note(x, y, s, size=16, c=INK, anchor='middle'): return text(x, y, s, size, c, anchor)

def bend(t): return 3*t*t, 3*t-t**3
def path(P, c, w, extra=''): return '<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in P)+f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
T = [-1+k/60 for k in range(121)]


# ---- 1: the bowl and the path around it
def Q(e, n, down=0.0):
    """A place of the map as the eye sees it from the near end: e east, n north, down = depth under the path, in lengths."""
    far = 1/(1+.3*(n+2)); return 560+230*far*(e-2.5), 60+300*far+200*far*down
def fill(P, tail, c): return '<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in P)+f' {tail} Z" fill="{c}"/>'
b = [f'<rect width="800" height="470" fill="{SKY}"/>', '<path d="M0 170 L70 92 L150 120 L262 20 L400 88 L520 26 L640 96 L730 60 L800 84 V320 H0 Z" fill="#fff"/><path d="M262 20 L400 88 L362 98 L316 74 L296 104 L280 62 Z M520 26 L640 96 L596 98 L560 70 L540 92 Z M70 92 L150 120 L112 124 Z" fill="#c9d6de"/>']
ring = [Q(*bend(t)) for t in T]
high = [Q(e-.25, n, -.62-.1*((k*7) % 5)/4) for k, (e, n) in enumerate(map(bend, T)) if k % 6 == 0]
b += [fill(high, f'L800 {high[-1][1]:.0f} V470 H0 V{high[1][1]:.0f}', '#f1f6f9')]
for k, c in enumerate(('#e3edf3', '#cddfe9', '#b2cbdb', '#92b3c9', '#7198b4', '#527d9d')):
    P = [Q(3-(3-bend(t)[0])*(1-.12*k), bend(t)[1]*(1-.09*k), .36*k) for t in T]
    b += [fill(P, f'L800 {P[-1][1]:.1f} V470 H{P[0][0]:.1f}', c)]
for i in range(0, 120, 4): b += [path(ring[i:i+5], '#8b98a3', f'{13-7.4*i/120:.1f}')]
for i in range(9, 119, 6): b += [f'<circle cx="{ring[i][0]:.1f}" cy="{ring[i][1]-22+12*i/120:.1f}" r="{3-1.4*i/120:.1f}" fill="{INK}"/>']
x, y = ring[-1]; b += [path([(x, y), (x+60, y-6), (x+120, y-26), (800, y-40)], '#8b98a3', 5)]
x, y = ring[0]; b += [f'<path d="M{x-46:.0f} 470 L{x-24:.0f} {y+2:.0f} L{x+20:.0f} {y-9:.0f} L800 {y-20:.0f} V470 Z" fill="{SNOW}"/>']
b += ['<path d="M640 300 Q560 120 430 330" fill="none" stroke="#3b3a36" stroke-width="1.6" stroke-dasharray="3 7"/><circle cx="430" cy="330" r="6" fill="#fff" stroke="#3b3a36"/>']
b += [person('oliver', 690, 414, 1.15, -1, 74), person('alice', 748, 424, 1.1, -1, 16), cat(650, 440, .7)]
b += [note(ring[-1][0]-4, ring[-1][1]-20, 'the other end', 17)]
save('1-bowl.svg', 800, 470, b, 'A deep round bowl in the mountain with a narrow path along its wall. A boy throws a snowball towards the other end of the path, a girl draws, and a cat looks on')

# ---- 2: the rope with 2, 4 and 8 pieces
b = [f'<rect width="800" height="420" fill="{SNOW}"/>']
for i, (n, long, away) in enumerate(((2, 721, 73), (4, 780, 19), (8, 795, 5))):
    def R(p, x0=52+262*i): return x0+62*p[0], 188-76*p[1]
    pegs = [R(bend(-1+2*k/n)) for k in range(n+1)]
    b += [path([R(bend(t)) for t in T], ROCK, 11), path(pegs, RED, 3)] + [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="{INK}"/>' for x, y in pegs]
    b += [bold(150+262*i, 382, f'{long} m', 24, RED), note(150+262*i, 406, f'{away} m from the path', 16)]
save('2-pegs.svg', 800, 420, b, 'The bend three times, with a rope of two, four and eight straight pieces. Their lengths are 721, 780 and 795 metres')

# ---- 3: the staircases of Edmund
b = [f'<rect width="800" height="420" fill="{SNOW}"/>']
def stairs(n):
    P, out = [bend(-1+2*k/n) for k in range(n+1)], []
    for p, q in zip(P, P[1:], strict=False): out += [p, (q[0], p[1]) if q[0] < p[0] else (p[0], q[1])]
    return [*out, P[-1]]
for i, (n, name, c) in enumerate(((8, '1,000 m', GOLD), (32, '1,000 m', GOLD), (0, '800 m', BLUE))):
    def R(p, x0=52+262*i): return x0+62*p[0], 188-76*p[1]
    for k in range(4): b += [line(*R((k, -2)), *R((k, 2)), SOFT, 1.2)]
    for k in range(-2, 3): b += [line(*R((0, k)), *R((3, k)), SOFT, 1.2)]
    b += [path([R(bend(t)) for t in T], ROCK if n else c, 9 if n else 5)]
    if n: b += [path([R(p) for p in stairs(n)], c, 3.4)]
    b += [bold(150+262*i, 386, name, 24, INK)]
save('3-stairs.svg', 800, 420, b, 'The bend on squared paper with a coarse staircase, with a fine staircase, and alone. Both staircases are 1,000 metres long, the bend has 800')

# ---- 4: the sledge of Edmund
def coil(x, y, s=1.0):
    g = ''.join(f'<ellipse cx="0" cy="{-9-13*k}" rx="{58-(k % 2)*3}" ry="15" fill="#cda46a" stroke="#7a5a3a" stroke-width="2"/>' for k in range(7))
    return f'<g transform="translate({x} {y}) scale({s})">{g}<ellipse cx="0" cy="-88" rx="28" ry="7" fill="#5a4028"/></g>'
b = [f'<rect width="800" height="440" fill="{SKY}"/>', '<path d="M0 150 L140 66 L260 130 L420 40 L560 118 L690 58 L800 110 V340 H0 Z" fill="#fff"/>', f'<path d="M0 312 Q240 290 480 304 T800 300 V440 H0 Z" fill="{SNOW}"/>']
b += [f'<path d="M250 352 H560 M262 352 Q222 352 226 322" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>', *(line(x, 352, x, 326, INK, 5) for x in (290, 410, 530)), f'<rect x="248" y="306" width="318" height="20" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>']
b += [line(270, 306, 270, 136, INK, 5), line(546, 306, 546, 136, INK, 5), f'<rect x="248" y="96" width="320" height="64" rx="4" fill="{PAPER}" stroke="{GOLD}" stroke-width="4"/>', bold(408, 122, 'Edmund &amp; Sons, Cliff Branch', 19), note(408, 147, 'Rope, Pegs, Courage', 18)]
b += [line(425, 141, 484, 141, RED, 2.6), coil(346, 306, 1.08), coil(486, 306, .8)]
b += [person('edmund', 214, 398, 1.2, 1, 20), person('oliver', 616, 408, 1.15, -1, 40), person('alice', 726, 416, 1.12, -1, 22), cat(486, 236, .6), barsev(88, 404, 1.15, 1)]
b += [f'<g transform="translate(577 318)"><circle r="13" fill="#fff" stroke="{INK}" stroke-width="3"/><path d="M0 -7 V0 L5 3" stroke="{INK}" stroke-width="2" fill="none"/><path d="M0 13 V34 M0 -13 V-30" stroke="{RED}" stroke-width="5"/></g>']
save('4-sledge.svg', 800, 440, b, 'A sledge with two coils of rope and a shop sign on which the word courage is crossed out. The owner stands on the left with the mule driver, and a boy holds a watch with a red strap')

# ---- the play
b = [f'<rect width="400" height="200" fill="{SNOW}"/>']
def R(p): return 120+62*p[0], 100-40*p[1]
b += [path([R(bend(t)) for t in T], ROCK, 9), path([R(bend(-1+k/2)) for k in range(5)], RED, 3)] + ['<circle cx="{:.1f}" cy="{:.1f}" r="5.5" fill="{}"/>'.format(*R(bend(-1+k/2)), INK) for k in range(5)] + [bold(230, 108, '? m', 26, RED)]
save('play-still.svg', 400, 200, b, 'A bend with a rope of four straight pieces and the question how long it is')
