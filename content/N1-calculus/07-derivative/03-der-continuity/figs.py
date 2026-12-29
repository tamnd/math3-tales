"""The pictures of N1 7.3: the trial of the paddle, the pony and the sledge, the broken lath, and four places without a speed."""
from math import cos, pi, radians, sin

from kit import BLUE, INK, RED, SOFT, WOOD, cat, line, person, save, text

SKY, SNOW, STONE, WATER, WALL, BRASS = '#dce6ee', '#f6f8fa', '#b9b6ad', '#8fb3cf', '#efe6d3', '#c79a2b'
MILLER, WRIGHT = ('clara', dict(coat='#efe9dc', hair='#8a7f74')), ('bernard', dict(coat='#7a6a52', hair='#e8e4da'))


def curve(pts, c=BLUE, w=2.4, extra=''):
    return f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def glass(x, y, r, a=60):
    ux, uy = cos(radians(a)), sin(radians(a))
    return [line(x+r*ux, y+r*uy, x+2.1*r*ux, y+2.1*r*uy, WOOD, r*.24), f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" fill-opacity=".55" stroke="{BRASS}" stroke-width="{r*.16:.1f}"/>']


def pony(x, y, s=1.0, c='#8d6a48', look=1):    # a small pony, x is its middle and y the ground
    b = f'<g transform="translate({x} {y}) scale({s*look} {s})">'
    b += ''.join(f'<path d="M{a} -40 L{a+d} -20 L{a+d} -3 L{a+d+5} -3" fill="none" stroke="{k}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>' for a, d, k in ((-24, -5, '#6f5236'), (24, 6, '#6f5236'), (-30, 2, c), (30, -3, c)))
    b += '<path d="M-42 -66 C-58 -62 -56 -36 -50 -22" fill="none" stroke="#4a3626" stroke-width="8" stroke-linecap="round"/>'
    b += f'<path d="M-42 -62 C-40 -78 20 -76 30 -72 L48 -100 C52 -108 62 -106 66 -100 L82 -84 C86 -78 80 -70 72 -72 L60 -76 L46 -48 C40 -32 -30 -28 -40 -42 C-44 -48 -44 -56 -42 -62 Z" fill="{c}"/>'
    b += '<path d="M24 -76 C30 -92 40 -104 54 -110 L62 -102 L52 -98 C46 -90 40 -80 36 -72 Z" fill="#4a3626"/>'+f'<path d="M50 -103 L51 -116 L59 -106 Z" fill="{c}"/><circle cx="64" cy="-94" r="2.3" fill="{INK}"/><path d="M75 -75 q-5 1 -7 -2" fill="none" stroke="{INK}" stroke-width="1.4"/>'
    return b+'<path d="M30 -73 C26 -60 30 -46 40 -40" fill="none" stroke="#9b2f3f" stroke-width="5"/></g>'


def sledge(x, y, s=1.0):                       # x is the back, y the ground
    b = [f'<path d="M{x} {y} H{x+92*s} Q{x+112*s} {y} {x+110*s} {y-20*s}" fill="none" stroke="{INK}" stroke-width="{4.5*s}" stroke-linecap="round"/>']+[line(x+d*s, y, x+d*s, y-20*s, INK, 3.4*s) for d in (16, 80)]
    return b+[f'<rect x="{x+2*s}" y="{y-26*s}" width="{96*s}" height="{8*s}" rx="2" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>']


def paddle(x, y, w, h, label=True, c='#cfa56d'):
    b = [f'<rect x="{x-w/2}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="1.8"/>']
    return b+([f'<circle cx="{x}" cy="{y+h-13}" r="9" fill="#fff" stroke="{INK}" stroke-width="1.4"/>', text(x, y+h-8, '2', 14, INK)] if label else [])


if __name__ == '__main__':
    # 1: the trial
    W, H = 640, 360
    b = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', f'<path d="M0 150 Q150 106 320 138 T640 122 V360 H0 Z" fill="{SNOW}"/>']
    b += [f'<rect x="590" y="70" width="50" height="180" fill="{STONE}" stroke="{INK}" stroke-width="1.6"/>', cat(612, 70, .62, INK, -1)]
    b += [f'<path d="M24 208 H392 Q410 210 416 236 H24 Z" fill="{WATER}"/>', '<path d="M392 208 Q410 210 416 236" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/>', f'<rect x="16" y="236" width="576" height="16" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>']
    b += [f'<rect x="16" y="92" width="11" height="90" fill="{STONE}" stroke="{INK}" stroke-width="1.6"/>']
    cx, cy, R = 494, 126, 74
    b += [line(cx+R*cos(k*pi/6), cy+R*sin(k*pi/6), cx+(R+11)*cos(k*pi/6), cy+(R+11)*sin(k*pi/6), INK, 5) for k in range(12) if k != 3]
    b += [line(cx, cy, cx+R*cos(k*pi/3+pi/6), cy+R*sin(k*pi/3+pi/6), '#8a6a45', 6) for k in range(6)]+[f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK}" stroke-width="13"/>', f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{WOOD}" stroke-width="9"/>', f'<circle cx="{cx}" cy="{cy}" r="10" fill="{INK}"/>']
    b += paddle(cx, cy+R-6, 25, 42)
    b += [f'<path d="M20 268 Q300 300 566 268" fill="none" stroke="{RED}" stroke-width="3.4"/>', line(20, 238, 20, 270, INK, 4), '<path d="M572 340 C574 300 566 290 566 262 M567 290 L548 254 M567 282 L596 250 M566 268 L572 236" fill="none" stroke="#6a5138" stroke-width="7" stroke-linecap="round"/>']
    b += [person(MILLER, 62, 350, 1.0, 1, 50), person('alice', 138, 350, .98, 1, -62), person('oliver', 208, 350, .98, 1, -50), person('abel', 284, 350, .98, 1, -62), person(WRIGHT, 364, 350, .98, 1, 6)]
    save('1-trial.svg', W, H, b, 'An old water wheel with a single paddle, which points down into the channel. The first water is coming. Five people stand behind a red rope, and a cat sits on a wall')

    # 2: the rope gets tight
    W, H = 640, 300
    b = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', f'<path d="M0 130 Q170 84 330 118 T640 100 V300 H0 Z" fill="{SNOW}"/>', '<path d="M40 262 H640" stroke="#cfd8df" stroke-width="5"/>']
    b += [person('oliver', 112, 304, 1.2, 1, 48), f'<path d="M60 260 Q86 246 116 256 Q150 248 196 262 V300 H60 Z" fill="{SNOW}"/>', '<path d="M104 250 L142 247 L162 252 M112 256 L150 256 L170 259" fill="none" stroke="#4a4a55" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>']
    b += sledge(236, 262, 1.05)+['<g transform="rotate(-5 290 226)">', f'<rect x="246" y="214" width="78" height="20" fill="#cfa56d" stroke="{INK}" stroke-width="1.8"/>', f'<circle cx="262" cy="224" r="8" fill="#fff" stroke="{INK}" stroke-width="1.3"/>', text(262, 229, '2', 13, INK), '</g>']
    b += [line(352, 240, 424, 222, RED, 3.4), pony(462, 262, .98), line(538, 176, 578, 184, INK, 2.4), person('alice', 600, 262, 1.12, -1, 0)]
    save('2-pony.svg', W, H, b, 'A pony pulls a sledge by a tight red rope. On the sledge lies half a paddle. Oliver sits in the snow behind it, and Alice leads the pony and looks back')

    # 3: the door with the broken lath, and two glasses
    W, H = 640, 330
    b = [f'<rect width="{W}" height="{H}" fill="{WALL}"/>', f'<rect x="16" y="14" width="300" height="302" fill="#cfae83" stroke="{INK}" stroke-width="2"/>']+[line(16+60*k, 14, 16+60*k, 316, '#a98759', 1.4) for k in range(1, 5)]
    X = lambda t: 40+48*(t-7)                  # noqa: E731
    Y = lambda m: 262-48*m                     # noqa: E731
    lath = lambda p: [curve(p, '#fff', 12), curve(p, BLUE, 7)]                       # noqa: E731
    b += lath([(X(6.7), Y(0)-7), (X(9.92), Y(0)-7)])+lath([(X(10.12)-6, Y(0)-26), (X(12.1)-8, Y(4.2)-4)])
    b += [f'<path d="M{X(9.92)} {Y(0)-13} l7 3 l-5 3 l8 4 l-10 3" fill="none" stroke="{INK}" stroke-width="1.8"/>']
    b += [f'<circle cx="{X(t)}" cy="{Y(max(0, 2*(t-10)))}" r="{6 if t == 10 else 4}" fill="{RED if t == 10 else INK}" stroke="#fff" stroke-width="1.2"/>' for t in range(7, 13)]
    b += [text(X(t), 298, str(t), 19, RED if t == 10 else INK) for t in (8, 9, 10, 11, 12)]
    for k, n in enumerate(('0.1 s', '0.01 s')):
        x = 340+152*k
        b += [f'<rect x="{x}" y="60" width="134" height="190" fill="#fff" stroke="{INK}" stroke-width="1.6"/>', curve([(x, 220), (x+67, 220), (x+134, 86)], BLUE, 7), f'<circle cx="{x+67}" cy="220" r="6" fill="{RED}"/>', text(x+67, 282, n, 20, INK)]+glass(x+30, 94, 13+5*k)
    save('3-corner.svg', W, H, b, 'On a door a lath lies flat along the nails up to ten, and there it is broken. The other piece goes up steeply. Beside it are two sheets, and both show the same corner')

    # 4: four places
    W, H = 640, 200
    b = []
    for k in range(4):
        x, m = 86+156*k, 96
        b += [f'<rect x="{x-68}" y="18" width="136" height="156" fill="#fff" stroke="{INK}" stroke-width="1.5"/>']
        if k == 0:
            b += [curve([(x-60, 140), (x, 128)], BLUE, 5), curve([(x, 70), (x+60, 50)], BLUE, 5), line(x, 76, x, 118, RED, 2, 'stroke-dasharray="4 5"'), f'<circle cx="{x}" cy="128" r="6" fill="#fff" stroke="{RED}" stroke-width="2.6"/>', f'<circle cx="{x}" cy="70" r="6" fill="{RED}"/>']
            continue
        f = {1: lambda u: 0 if u < 0 else -2*u, 2: lambda u: -62*(abs(u)/60)**(1/3)*(1 if u > 0 else -1), 3: lambda u: 0 if u == 0 else -u*sin(150/u)}[k]
        top = 32 if k == 1 else 60
        b += [curve([(x+u, m+(24 if k == 1 else 0)+f(u)) for u in ([j/8-60 for j in range(int(8*(60+top))+1)] if k != 3 else [j/16-60 for j in range(1921)])], BLUE, 5 if k < 3 else 2.6), f'<circle cx="{x}" cy="{m+(24 if k == 1 else 0)}" r="6" fill="{RED}"/>']
    save('4-places.svg', W, H, b, 'Four small pictures with a red dot in the middle: a line that jumps, a line with a corner, a line that stands upright, and a line that trembles')

    # the play on paper: a line, a red place, a glass
    W, H = 620, 220
    b = [f'<rect x="120" y="14" width="380" height="180" fill="#fff" stroke="{INK}" stroke-width="1.6"/>', curve([(134, 150), (300, 150), (384, 40)], BLUE, 6)]
    b += [line(300+38*cos(radians(40)), 142+38*sin(radians(40)), 300+80*cos(radians(40)), 142+80*sin(radians(40)), WOOD, 8), f'<circle cx="300" cy="142" r="38" fill="none" stroke="{BRASS}" stroke-width="6"/>', f'<circle cx="300" cy="150" r="7" fill="{RED}"/>']
    b += [text(196, 134, '0', 26, INK), text(400, 90, '2', 26, INK), text(302, 88, '?', 32, RED), person('oliver', 60, 206, 1.05, 1, 34), person('alice', 560, 206, 1.08, -1, 40), line(14, 207, 606, 207, SOFT, 2)]
    save('play-still.svg', W, H, b, 'A line goes flat and then steeply up. Over the corner lies a magnifying glass. On the left stands 0, on the right 2, and above the corner a question mark')
