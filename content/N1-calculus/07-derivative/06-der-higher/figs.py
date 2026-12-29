"""The pictures of N1 7.6: the corners in the speed of the round drum, the three floors, and Oliver on the sledge."""
from math import cos, pi, sin

from kit import BLUE, GREEN, INK, RED, SOFT, WOOD, cat, line, person, save, text

SKY, SNOW, STONE, WATER, WALL, TEA = '#dce6ee', '#f6f8fa', '#b9b6ad', '#8fb3cf', '#efe6d3', '#a5662a'
MILLER = ('clara', dict(coat='#efe9dc', hair='#8a7f74'))


def curve(pts, c=BLUE, w=2.4, extra=''):
    return f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def cup(x, y, s=1.0, lean=0.0, spill=0):       # x its middle, y the foot; lean moves the tea, spill = +1 or -1 throws it over a side
    b = [f'<path d="M{x+27*s} {y-34*s} q{20*s} {-2*s} {17*s} {14*s} q{-4*s} {12*s} {-23*s} {9*s}" fill="none" stroke="{INK}" stroke-width="{4*s}"/>']
    b += [f'<path d="M{x-28*s} {y-42*s} L{x-19*s} {y} H{x+19*s} L{x+28*s} {y-42*s} Z" fill="#fff" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>']
    b += [f'<path d="M{x-28*s} {y-(42-lean)*s} L{x+28*s} {y-(42+lean)*s} L{x+25*s} {y-30*s} H{x-25*s} Z" fill="{TEA}" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"/>']
    if spill:
        b += [f'<path d="M{x+spill*22*s} {y-44*s} C{x+spill*26*s} {y-66*s} {x+spill*44*s} {y-62*s} {x+spill*46*s} {y-40*s}" fill="none" stroke="{TEA}" stroke-width="{7*s}" stroke-linecap="round"/>']
        b += [f'<circle cx="{x+spill*a*s}" cy="{y-c*s}" r="{q*s}" fill="{TEA}"/>' for a, c, q in ((48, 24, 4.5), (40, 70, 4), (54, 56, 3.4))]
    return b


def pony(x, y, s=1.0, c='#8d6a48', look=1, run=False):    # a small pony, x is its middle and y the ground
    b = f'<g transform="translate({x} {y}) scale({s*look} {s})">'
    if run:
        b += ''.join(f'<path d="M{p}" fill="none" stroke="{k}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>' for p, k in (('-26 -42 L-46 -28 L-62 -12', '#6f5236'), ('28 -42 L50 -34 L62 -18', '#6f5236'), ('-30 -42 L-40 -20 L-56 -3', c), ('32 -42 L58 -44 L74 -32', c)))
        b += '<path d="M-42 -66 C-60 -78 -76 -74 -90 -62" fill="none" stroke="#4a3626" stroke-width="8" stroke-linecap="round"/>'
    else:
        b += ''.join(f'<path d="M{a} -40 L{a+d} -20 L{a+d} -3 L{a+d+5} -3" fill="none" stroke="{k}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>' for a, d, k in ((-24, -5, '#6f5236'), (24, 6, '#6f5236'), (-30, 2, c), (30, -3, c)))
        b += '<path d="M-42 -66 C-58 -62 -56 -36 -50 -22" fill="none" stroke="#4a3626" stroke-width="8" stroke-linecap="round"/>'
    b += f'<path d="M-42 -62 C-40 -78 20 -76 30 -72 L48 -100 C52 -108 62 -106 66 -100 L82 -84 C86 -78 80 -70 72 -72 L60 -76 L46 -48 C40 -32 -30 -28 -40 -42 C-44 -48 -44 -56 -42 -62 Z" fill="{c}"/>'
    b += '<path d="M24 -76 C30 -92 40 -104 54 -110 L62 -102 L52 -98 C46 -90 40 -80 36 -72 Z" fill="#4a3626"/>'+f'<path d="M50 -103 L51 -116 L59 -106 Z" fill="{c}"/><circle cx="64" cy="-94" r="2.3" fill="{INK}"/><path d="M75 -75 q-5 1 -7 -2" fill="none" stroke="{INK}" stroke-width="1.4"/>'
    return b+'<path d="M30 -73 C26 -60 30 -46 40 -40" fill="none" stroke="#9b2f3f" stroke-width="5"/></g>'


def sledge(x, y, s=1.0):                       # x is the back, y the ground
    b = [f'<path d="M{x} {y} H{x+92*s} Q{x+112*s} {y} {x+110*s} {y-20*s}" fill="none" stroke="{INK}" stroke-width="{4.5*s}" stroke-linecap="round"/>']+[line(x+d*s, y, x+d*s, y-20*s, INK, 3.4*s) for d in (16, 80)]
    return b+[f'<rect x="{x+2*s}" y="{y-26*s}" width="{96*s}" height="{8*s}" rx="2" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>']


def ring(x, y, r=12):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="none" stroke="{RED}" stroke-width="3.4"/>'


WAY = {'round': lambda t: 0 if t < 0 else t*t/10 if t < 10 else 10+2*(t-10), 'lemon': lambda t: 0 if t < 0 else .02*t**3-.001*t**4 if t < 10 else 10+2*(t-10)}
SPEED = {'round': lambda t: 0 if t < 0 else t/5 if t < 10 else 2, 'lemon': lambda t: 0 if t < 0 else .06*t*t-.004*t**3 if t < 10 else 2}


if __name__ == '__main__':
    # 1: the speed of the round drum, and three cups
    W, H = 640, 330
    X, Y = (lambda t: 112+36*t), (lambda v: 270-54*v)
    b = [f'<rect width="{W}" height="{H}" fill="{WALL}"/>', line(X(-2.2), Y(0), X(13), Y(0), SOFT, 2)]
    b += [curve([(X(t), Y(SPEED['round'](t))) for t in (-2, 0, 10, 12.6)], '#fff', 11), curve([(X(t), Y(SPEED['round'](t))) for t in (-2, 0, 10, 12.6)], BLUE, 6)]
    b += [f'<circle cx="{X(t):.1f}" cy="{Y(SPEED["round"](t)):.1f}" r="4" fill="{INK}" stroke="#fff" stroke-width="1.2"/>' for t in range(-2, 13)]
    b += [ring(X(0), Y(0), 15), ring(X(10), Y(2), 15)]+[text(X(t), 306, str(t), 21, RED if t in (0, 10) else INK) for t in (0, 5, 10)]
    b += [text(X(12.6)+8, Y(2)+7, '200', 21, INK, 'start')]
    b += cup(X(0)-8, 214, 1.15, 5, -1)+cup(X(5)-44, 164, 1.15, 5)+cup(X(10)-8, 128, 1.15, -5, 1)
    save('1-round.svg', W, H, b, 'A blue line lies flat up to 0, goes up straight to 200 at 10, and is flat again. Red rings mark the two corners. At each of them a cup of tea slops over, and the cup in the middle only leans')

    # 2: the three floors
    W, H = 640, 494
    b = []
    for k, d in enumerate(('round', 'lemon')):
        x0 = 82+300*k
        X = lambda t, x0=x0: x0+17*t+16         # noqa: E731
        b += [f'<rect x="{x0-26}" y="{54+138*j}" width="270" height="126" fill="#fff" stroke="{INK}" stroke-width="1.4"/>' for j in range(3)]
        b += [line(X(-2), y, X(12), y, SOFT, 1.6) for y in (160, 298, 436)]
        T = [j/10 for j in range(-20, 121)]
        b += [curve([(X(t), 160-6.6*WAY[d](t)) for t in T], BLUE, 5), curve([(X(t), 298-40*SPEED[d](t)) for t in T], GREEN, 5)]
        if d == 'round':
            b += [curve([(X(-2), 436), (X(0), 436)], '#8a6510', 5), curve([(X(0), 382), (X(10), 382)], '#8a6510', 5), curve([(X(10), 436), (X(12), 436)], '#8a6510', 5)]
            b += [line(X(t), 428, X(t), 390, RED, 3, 'stroke-dasharray="3 6"') for t in (0, 10)]+[ring(X(0), 298), ring(X(10), 218)]
            b += [f'<rect x="{X(5)-52}" y="16" width="104" height="26" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>', line(X(5)-68, 29, X(5)-52, 29, INK, 5), line(X(5)+52, 29, X(5)+68, 29, INK, 5)]
        else:
            b += [curve([(X(t), 436-270*(0 if t < 0 or t > 10 else .12*t-.012*t*t)) for t in T], '#8a6510', 5), ring(X(0), 436), ring(X(10), 436)]
            b += [line(X(5)-68, 29, X(5)+68, 29, INK, 5), f'<path d="M{X(5)-54} 29 Q{X(5)} -8 {X(5)+54} 29 Q{X(5)} 66 {X(5)-54} 29 Z" fill="#dcb96a" stroke="{INK}" stroke-width="1.6"/>']
    b += [text(28, 124+138*j, s, 26, c, extra='font-style="italic"') for j, (s, c) in enumerate((('f', BLUE), ('f′', GREEN), ('f″', '#8a6510')))]
    b += [text(82+300*k+17*t+16, 484, str(t), 18, INK) for k in (0, 1) for t in (0, 10)]
    save('2-floors.svg', W, H, b, 'Two columns with three pictures each. On the left, below a round drum, the middle line has two corners and the lowest line jumps twice. On the right, below a lemon, the two upper lines are smooth and only the lowest one has two corners')

    # 3: the yard
    W, H = 640, 340
    b = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', '<path d="M330 150 L452 34 L520 92 L572 52 L640 118 V170 H330 Z" fill="#b9c9d6"/>', '<path d="M452 34 L424 62 L446 70 L462 60 L478 58 Z M572 52 L554 66 L574 74 L596 74 Z" fill="#fff"/>', f'<path d="M0 176 Q170 140 340 158 T640 136 V340 H0 Z" fill="{SNOW}"/>']
    b += [f'<rect x="0" y="58" width="112" height="150" fill="{STONE}" stroke="{INK}" stroke-width="1.8"/>', f'<path d="M-6 60 L52 14 L122 60 Z" fill="#8a4b3a" stroke="{INK}" stroke-width="1.8"/>', f'<rect x="26" y="92" width="38" height="42" fill="#f6dc8c" stroke="{INK}" stroke-width="1.8"/>', line(45, 92, 45, 134, INK, 1.8)]
    cx, cy, R = 150, 150, 52
    b += [line(cx, cy, cx+R*cos(k*pi/6), cy+R*sin(k*pi/6), '#8a6a45', 4) for k in range(12)]
    b += [f'<rect x="{cx-9}" y="{cy+R-4}" width="18" height="20" fill="#cfa56d" stroke="{INK}" stroke-width="1.5" transform="rotate({30*k} {cx} {cy})"/>' for k in range(12)]
    b += [f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK}" stroke-width="11"/>', f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{WOOD}" stroke-width="7"/>', f'<circle cx="{cx}" cy="{cy}" r="8" fill="{INK}"/>', f'<path d="M84 214 H226 L236 226 H84 Z" fill="{WATER}" stroke="{INK}" stroke-width="1.4"/>']
    b += ['<path d="M200 318 Q330 262 640 262" fill="none" stroke="#cfd8df" stroke-width="5"/>']
    b += [f'<g transform="rotate(-3 440 268)">{"".join(sledge(358, 268, .95))}{person("oliver", 402, 254, .8, 1, -40)}{line(420, 208, 512, 214, RED, 2.6)}{pony(548, 262, .86, "#8d6a48", 1, True)}</g>']
    b += [f'<path d="M{x} {y} q-14 -9 -24 3 q12 5 24 -3" fill="#fff" stroke="#cfd8df" stroke-width="1.4"/>' for x, y in ((352, 272), (336, 258), (496, 262))]
    b += [f'<rect x="291" y="236" width="12" height="74" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>', f'<rect x="258" y="222" width="78" height="34" rx="3" fill="#cfa56d" stroke="{INK}" stroke-width="1.8"/>', text(297, 247, '1024', 24, INK), '<path d="M270 312 q26 -14 54 0 Z" fill="#fff" stroke="#cfd8df" stroke-width="1.6"/>']
    b += [person('alice', 216, 324, 1.05, 1, 58), person('abel', 150, 326, 1.05, 1, 40), person(MILLER, 82, 326, 1.05, 1, 10), cat(28, 326, .8, INK, 1)]
    save('3-yard.svg', W, H, b, 'Oliver on a sledge behind a running pony. Alice stands beside a stake with the number 1024 and waves. Behind her stand the professor, the miller and the cat, and the mill wheel turns')

    # the play on paper: a tray with a full cup
    W, H = 620, 220
    b = [f'<rect x="236" y="104" width="148" height="12" fill="{WOOD}" stroke="{INK}" stroke-width="1.8"/>']+[line(x, 116, x, 204, INK, 6) for x in (250, 370)]+cup(310, 104, 1.0)
    b += [person('oliver', 128, 206, 1.12, 1, 0), f'<rect x="156" y="120" width="66" height="7" rx="3" fill="#8a6510" stroke="{INK}" stroke-width="1.4"/>']+cup(192, 120, .8, 5, 1)
    b += [person('alice', 496, 206, 1.12, -1, 0), f'<rect x="400" y="120" width="66" height="7" rx="3" fill="#8a6510" stroke="{INK}" stroke-width="1.4"/>']+cup(430, 120, .8)
    b += [cat(572, 206, .8, INK, -1), line(14, 207, 606, 207, SOFT, 2)]
    save('play-still.svg', W, H, b, 'Oliver and Alice carry full cups on trays round a table. From his cup the tea slops over, and hers keeps still')
