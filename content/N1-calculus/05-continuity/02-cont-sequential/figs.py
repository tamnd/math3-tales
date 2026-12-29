"""The pictures of N1 5.2: the brothers at the wheel, the sheet of the quarrel with the postman, and the three walkers on it."""
from math import cos, log2, pi, radians, sin

from kit import BLUE, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, line, person, save, text

SKY, SNOW, STONE, WATER, BRASS, TIN = '#dce6ee', '#f6f8fa', '#b9b6ad', '#8fb3cf', '#c79a2b', '#8d959c'


def curve(pts, c=BLUE, w=2.4, extra=''):
    return f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def quarrel(m):
    return 240+10*sin(2*pi*log2(abs(m)/60))


def tin(kind, x, y, s=1.0):
    """A tin figure of a thumb's length on a small base; (x, y) is the middle of the base."""
    coat, hat = ('#2f5f9e', '#26365e') if kind == 'postman' else (RED, INK)
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s})" stroke="{INK}" stroke-width="1.2"><rect x="-13" y="-5" width="26" height="5" rx="2" fill="{TIN}"/>'
    g += f'<rect x="-6" y="-19" width="5" height="14" fill="{TIN}"/><rect x="1" y="-19" width="5" height="14" fill="{TIN}"/><rect x="-8" y="-39" width="16" height="21" rx="3" fill="{coat}"/><circle cx="0" cy="-46" r="6.5" fill="#f0cba8"/>'
    if kind == 'postman':
        g += f'<path d="M-8 -48 H8 V-53 H-6 Z" fill="{hat}"/><rect x="3" y="-32" width="13" height="11" fill="{WOOD}"/><path d="M-7 -38 L6 -31" stroke-width="2"/>'
    else:
        g += f'<path d="M-6 -48 H6 V-62 H-6 Z" fill="{hat}"/><path d="M-7 -38 L7 -20 M7 -38 L-7 -20" stroke="{PAPER}" stroke-width="2"/>'
    return g+'</g>'


def thimble(x, y, s=1.0):
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s})" stroke="{INK}" stroke-width="1.2"><path d="M-10 0 L-7 -18 C-6 -26 6 -26 7 -18 L10 0 Z" fill="#c9ced3"/><path d="M-10 0 H10" stroke-width="3"/>'
    return g+''.join(f'<circle cx="{a}" cy="{b}" r="1" fill="{INK}" stroke="none"/>' for a, b in ((-3, -18), (3, -18), (0, -13), (-5, -12), (5, -12)))+'</g>'


# 1: the pond, the gate with the wheel and the two brothers
W, H = 640, 330
b = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', f'<path d="M0 120 Q160 70 320 104 T640 86 V330 H0 Z" fill="{SNOW}"/>']
b += [f'<path d="M0 176 H290 V330 H0 Z" fill="{WATER}"/>', f'<path d="M0 176 H290" stroke="{INK}" stroke-width="1.6"/>', f'<path d="M350 300 H640 V330 H350 Z" fill="{WATER}"/>']
b += [f'<rect x="290" y="152" width="60" height="112" fill="{STONE}" stroke="{INK}" stroke-width="1.6"/>', f'<rect x="306" y="110" width="28" height="162" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>']
b += [f'<rect x="290" y="286" width="60" height="33" fill="{WATER}"/>', f'<rect x="290" y="318" width="60" height="12" fill="{STONE}"/>']
b += [f'<path d="M350 262 H640 V300 H350 Z" fill="{STONE}"/>', f'<path d="M350 262 H640" stroke="{INK}" stroke-width="1.6"/>', f'<path d="M214 152 H350 M226 152 V176 M262 152 V176" stroke="{INK}" stroke-width="4"/>']
b += [f'<circle cx="320" cy="98" r="33" fill="none" stroke="{INK}" stroke-width="6"/>', f'<circle cx="320" cy="98" r="6" fill="{INK}"/>']
b += [line(320, 98, 320+33*cos(radians(a)), 98+33*sin(radians(a)), INK, 3.4) for a in range(20, 380, 60)]
b += [person(('edmund', dict(coat='#9b3b2f', hair='#4a3527')), 246, 152, .98, 1, 22), f'<path d="M350 152 H404 V262" fill="none" stroke="{INK}" stroke-width="4"/>', person(('edmund', dict(coat='#3f5f7a', hair='#b98a3a')), 392, 152, .98, -1, 22)]
b += [f'<path d="M282 60 A56 56 0 0 1 312 42" fill="none" stroke="{RED}" stroke-width="3.4"/>', arrow(286, 55, 278, 68, RED, 3.4, 12), f'<path d="M328 42 A56 56 0 0 1 358 60" fill="none" stroke="{BLUE}" stroke-width="3.4"/>', arrow(354, 55, 362, 68, BLUE, 3.4, 12)]
b += [f'<rect x="500" y="176" width="92" height="86" fill="#efe6d3" stroke="{INK}" stroke-width="1.6"/>', f'<path d="M490 178 L546 138 L602 178 Z" fill="#8a5a4a" stroke="{INK}" stroke-width="1.6"/>', f'<rect x="556" y="212" width="22" height="50" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/>']
b += [f'<circle cx="490" cy="268" r="37" fill="none" stroke="{WOOD}" stroke-width="7"/>']+[line(490, 268, 490+37*cos(radians(a)), 268+37*sin(radians(a)), WOOD, 4) for a in range(15, 375, 45)]
save('1-wheel.svg', W, H, b, 'A pond with a wooden gate and a wheel above it. Two brothers turn the wheel against each other, and a mill stands beyond')


def sheet(W, H, L, R, T, B, tops, walkers, comb=1.1):
    """The sheet from eleven to noon. walkers: (kind, start, height, colour, shape)."""
    def X(m): return R-(R-L)*m/63
    def Y(h): return (T+B)/2-(h-240)*tops
    b = [f'<rect x="{L}" y="{T}" width="{R-L+16}" height="{B-T}" fill="#fff" stroke="{INK}" stroke-width="1.6"/>']
    b += [line(L, Y(h), R, Y(h), SOFT, 1.4) for h in (230, 240, 250)]+[text(L-9, Y(h)+6, str(h), 17, INK, 'end') for h in (230, 240, 250)]
    pts, m = [], 63
    while m > comb:
        pts.append((X(m), Y(quarrel(m)))); m *= .985
    b += [f'<rect x="{X(1.6):.1f}" y="{Y(250):.1f}" width="{X(.4)-X(1.6):.1f}" height="{Y(230)-Y(250):.1f}" fill="{BLUE}" opacity=".75"/>', curve(pts, BLUE, 2.6)]
    b += [f'<rect x="{R}" y="{T}" width="8" height="{B-T}" fill="{SKY}" stroke="{INK}" stroke-width=".8"/>', line(R+4, T-9, R+4, B+7, BRASS, 3)]
    for _kind, start, h, c, shape in walkers:
        stops = [start/2**k for k in range(6) if start/2**k > 1.8]
        for s in stops:
            if shape == 'o': b += [f'<circle cx="{X(s):.1f}" cy="{Y(h):.1f}" r="6" fill="{PAPER}" stroke="{c}" stroke-width="3"/>']
            else: b += [f'<rect x="{X(s)-5:.1f}" y="{Y(h)-5:.1f}" width="10" height="10" fill="{c}" stroke="{PAPER}" stroke-width="1"/>']
    return b, X, Y


# 2: the postman alone
W, H = 640, 330
b, X, Y = sheet(W, H, 66, 600, 24, 214, 7.4, [('postman', 60, 240, GREEN, 'o')])
stops = [60/2**k for k in range(6)]
b += [line(X(s), Y(240)+8, X(s), 214, GREEN, 1.4, 'stroke-dasharray="3 4"') for s in stops[:4]]
b += [f'<path d="M{X(p):.1f} 238 Q{(X(p)+X(q))/2:.1f} {238+(X(q)-X(p))*.16:.1f} {X(q):.1f} 238" fill="none" stroke="{GREEN}" stroke-width="2.4"/>' for p, q in zip(stops, stops[1:], strict=False)]
b += [text(X(m), 232, s, 17) for m, s in ((60, '60'), (30, '30'), (15, '15'), (7.5, '7.5'))]+[text(X(0)+4, 240, '12', 17)]
b += [tin('postman', X(60), 312, 1.1), tin('postman', X(30), 324, .8)]
save('2-postman.svg', W, H, b, 'The line of the quarrel swings faster and faster towards noon. The stops at 60, 30, 15 and 7.5 minutes all lie at the height 240')

# 3: the postman, the soldier and the thimble
W, H = 640, 300
b, X, Y = sheet(W, H, 66, 600, 20, 224, 7.8, [('postman', 60, 240, GREEN, 'o'), ('soldier', 50, 230, RED, 'x')])
b += [f'<path d="M{X(36/2**k):.1f} {Y(250)-7:.1f} l7 12 h-14 Z" fill="{TIN}" stroke="{INK}" stroke-width="1"/>' for k in range(5)]
b += [tin('postman', X(60), 292, 1.05), tin('soldier', X(50), 292, 1.05), thimble(X(36), 292, 1.2)]
b += [arrow(X(27), 280, X(4), 280, INK, 2.2), text(X(0)+4, 250, '12', 17), text(X(60)+34, 256, '60', 17), text(X(50)+31, 262, '50', 17), text(X(36)+29, 262, '36', 17)]
save('3-soldier.svg', W, H, b, 'The same sheet with three walkers. Round marks lie at 240, square marks at 230 and three-sided marks at 250, and all of them go to noon')

# the play on paper
W, H = 620, 210
b = [f'<rect x="40" y="18" width="540" height="130" fill="#fff" stroke="{INK}" stroke-width="1.6"/>']
half = [(310-250*(m/60)**.8, 82-3.6*(quarrel(m)-240)) for m in [60*.98**i for i in range(200)] if m > 1.4]
b += [curve(half, BLUE, 2.8), curve([(620-x, y) for x, y in half], BLUE, 2.8), f'<rect x="298" y="46" width="24" height="72" fill="{BLUE}" opacity=".75"/>', line(310, 10, 310, 156, BRASS, 4)]
b += [tin('postman', 100, 202, 1.1), arrow(130, 184, 200, 184, INK, 2.4), tin('soldier', 520, 202, 1.1), arrow(490, 184, 420, 184, INK, 2.4), text(310, 194, '?', 34, RED)]
save('play-still.svg', W, H, b, 'A wild line on a sheet with a wire in the middle. A tin postman comes from the left and a tin soldier from the right')
