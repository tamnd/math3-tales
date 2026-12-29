"""The pictures of N1 5.1: the gauge in the house, Monday's sheet with its slit, and the bet of a finger and of half a centimetre."""
from math import sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

SKY, SNOW, STONE, WATER, WALL, BRASS = '#dce6ee', '#f6f8fa', '#b9b6ad', '#8fb3cf', '#efe6d3', '#c79a2b'
KEEPER = ('bernard', dict(coat='#4b6472', hair='#cfc8b8', h=138))


def curve(pts, c=BLUE, w=2.4, extra=''):
    return f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def drum(x, y, r, h, wire=.35):
    """An upright drum with a sheet; (x, y) is the middle of its foot."""
    e = r*.22
    g = [f'<path d="M{x-r} {y-h} V{y} A{r} {e:.1f} 0 0 0 {x+r} {y} V{y-h} Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>']
    pts = [(x-r+2*r*i/40, y-h*.55+e*(1-((i-20)/20)**2)**.5-9*((i/40)**2)+3*sin(i/4)) for i in range(41)]
    g += [curve(pts, BLUE, 2.2)]
    if wire is not None:
        wx = x+r*wire
        d = e*(1-wire*wire)**.5
        g += [line(wx, y-h+d, wx, y+d, BRASS, 2.6), f'<circle cx="{wx:.1f}" cy="{y-h*.78+d:.1f}" r="4" fill="{INK}"/>']
    g += [f'<ellipse cx="{x}" cy="{y-h}" rx="{r}" ry="{e:.1f}" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>']
    return g


def water(t):
    return 240+4*t+t*t


# 1: the house, the well and the drum
W, H = 640, 400
floor = 262
b = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', f'<rect x="30" y="34" width="580" height="{floor-34}" fill="{WALL}" stroke="{INK}" stroke-width="2"/>', f'<path d="M14 38 L320 4 L626 38 Z" fill="#8a5a4a" stroke="{INK}" stroke-width="2"/>']
b += [f'<path d="M0 {floor} H112 V{H} H0 Z M196 {floor} H{W} V{H} H196 Z" fill="{STONE}"/>', f'<rect x="112" y="{floor}" width="84" height="{H-floor}" fill="#e3e9ec"/>', f'<rect x="112" y="342" width="84" height="{H-342}" fill="{WATER}"/>']
b += [line(112, floor, 112, H, INK, 2), line(196, floor, 196, H, INK, 2), line(30, floor, 112, floor, INK, 2), line(196, floor, 610, floor, INK, 2)]
b += [f'<ellipse cx="154" cy="340" rx="24" ry="9" fill="{RED}" stroke="{INK}" stroke-width="1.4"/>', line(154, 331, 154, 72, INK, 1.6)]
b += [f'<circle cx="168" cy="72" r="14" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/>', f'<circle cx="168" cy="72" r="3" fill="{INK}"/>', line(182, 72, 182, 176, INK, 1.6)]
b += drum(262, 246, 52, 140, .38)
b += [f'<rect x="174" y="172" width="16" height="10" fill="{INK}"/>', f'<path d="M190 174 L212 180 L190 182 Z" fill="{INK}"/>']
b += [f'<rect x="222" y="{250}" width="80" height="12" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/>']
b += [arrow(132, 372, 132, 350, INK, 2), arrow(132, 372, 132, 394, INK, 2)]
b += [f'<path d="M232 96 A34 8 0 0 0 288 98" fill="none" stroke="{INK}" stroke-width="2"/>', f'<polygon points="296,92 284,94 289,103" fill="{INK}"/>']
b += [person(KEEPER, 366, floor, .96, -1, 14), person('oliver', 428, floor, .96, -1, 6), person('alice', 476, floor, .96, -1, 30)]
b += [f'<rect x="530" y="176" width="58" height="{floor-176}" rx="4" fill="#55585c" stroke="{INK}" stroke-width="1.6"/>', f'<rect x="541" y="204" width="36" height="24" fill="#e8a03a" stroke="{INK}"/>', '<rect x="552" y="38" width="14" height="138" fill="#55585c"/>', cat(508, floor, .62, INK, -1)]
save('1-gauge.svg', W, H, b, 'The inside of a small house over a well. A red float lies on the water, a cord goes from it over a wheel to a pen, and the pen writes on an upright drum with a brass wire')

# 2: Monday's sheet from eleven to one, with the slit and the lump
W, H = 640, 300


def X(m):
    return 330+m*4.3


def Y(h):
    return 262-(h-234)*2.35


b = [f'<rect x="58" y="20" width="544" height="250" fill="#fff" stroke="{INK}" stroke-width="1.6"/>']
b += [line(58, Y(h), 602, Y(h), SOFT, 1) for h in (240, 250, 260, 270, 280, 290, 300, 310, 320)]
b += [text(50, Y(h)+6, str(h), 16, INK, 'end') for h in (240, 260, 280, 300, 320)]
b += [curve([(X(m), Y(water(m/60))) for m in range(-60, -3)], BLUE, 3.4), curve([(X(m), Y(water(m/60))) for m in range(4, 61)], BLUE, 3.4)]
b += [f'<rect x="{X(0)-8}" y="20" width="16" height="250" fill="{SKY}" stroke="{INK}" stroke-width="1"/>', line(X(0), 12, X(0), 278, BRASS, 3), f'<circle cx="{X(0)}" cy="{Y(318):.1f}" r="9" fill="{INK}"/>', text(X(0)+18, Y(318)+6, '318', 18, INK, 'start')]
b += [text(X(m), 291, s, 16) for m, s in ((-60, '11'), (-30, '11:30'), (0, '12'), (30, '12:30'), (60, '13'))]
b += [arrow(X(-34), 196, X(-7), Y(240)-8, RED, 2.4), arrow(X(34), 190, X(7), Y(240)-9, RED, 2.4)]
save('2-sheet.svg', W, H, b, 'A sheet from eleven to one. The blue line comes to the slit from both sides at the height 240. High above it, on the wire, is a black lump at 318')

# 3: the bet, a finger and half a centimetre
W, H = 640, 260
b = []
for x0, near, mins, s in ((166, 2, 25, '2'), (482, .5, 7, '0.5')):
    sx, sy = 3.1, 26
    b += [f'<rect x="{x0-134}" y="18" width="268" height="204" fill="#fff" stroke="{INK}" stroke-width="1.6"/>']
    b += [f'<rect x="{x0-134}" y="{120-near*sy:.1f}" width="268" height="{2*near*sy:.1f}" fill="{GREEN}" opacity=".28"/>', f'<rect x="{x0-mins*sx:.1f}" y="18" width="{2*mins*sx:.1f}" height="204" fill="{GOLD}" opacity=".25"/>']
    b += [f'<rect x="{x0-mins*sx:.1f}" y="{120-near*sy:.1f}" width="{2*mins*sx:.1f}" height="{2*near*sy:.1f}" fill="none" stroke="{RED}" stroke-width="2.6"/>']
    b += [curve([(x0+m*sx, 120-(water(m/60)-240)*sy) for m in range(a, z)], BLUE, 3) for a, z in ((-43, 0), (1, 44))]
    b += [f'<circle cx="{x0}" cy="120" r="6" fill="{PAPER}" stroke="{BLUE}" stroke-width="2.2"/>', text(x0, 244, '12', 16)]
    b += [arrow(x0+8, 208, x0+mins*sx-1, 208, INK, 1.6, 6), arrow(x0-8, 208, x0-mins*sx+1, 208, INK, 1.6, 6), text(x0, 199, '25 min', 17) if mins > 9 else text(x0+mins*sx+7, 213, '7 min', 17, INK, 'start')]
    b += [text(x0-126, 120-near*sy-6, f'{s} cm', 17, GREEN, 'start')]
save('3-bet.svg', W, H, b, 'Two sheets with the same line. On the left a wide green strip and a box of twenty-five minutes, on the right a narrow strip and a box of seven minutes. The line leaves each box only at the sides')

# the play on paper: a line, and a pencil over it
W, H = 620, 200
b = [f'<rect x="60" y="24" width="330" height="150" fill="#fff" stroke="{INK}" stroke-width="1.6" transform="rotate(-1.5 225 100)"/>']
b += [curve([(80+x, 126-x*.18+14*((x/145-1)**2)-10) for x in range(0, 291, 5)], BLUE, 3.6)]
b += [f'<g transform="rotate(4 225 100)"><rect x="217" y="6" width="17" height="162" fill="{GOLD}" stroke="{INK}" stroke-width="1.3"/><path d="M217 168 L225.500 194 L234 168 Z" fill="#f0d9b5" stroke="{INK}" stroke-width="1.3"/><path d="M223 186 L225.500 194 L228 186 Z" fill="{INK}"/></g>']
b += [text(276, 60, '?', 34, RED), person('oliver', 470, 190, 1.05, -1, 20), person('alice', 540, 190, 1.05, -1, 40), cat(590, 190, .5, INK, -1), line(24, 191, 604, 191, SOFT, 2)]
save('play-still.svg', W, H, b, 'A sheet with a blue line, and a pencil lies over the middle of it. Oliver and Alice stand beside it')
