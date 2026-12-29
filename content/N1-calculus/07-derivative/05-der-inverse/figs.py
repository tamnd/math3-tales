"""The pictures of N1 7.5: the sheet from the front and from behind, the rulers on its back, and the loaf on Edmund's sledge."""
from math import cos, pi, sin

from kit import BLUE, INK, RED, SOFT, WOOD, cat, line, person, save, text

SKY, SNOW, BRASS, WALL, SACK = '#dce6ee', '#f6f8fa', '#c79a2b', '#efe6d3', '#e6d7b4'
MILLER = ('clara', dict(coat='#efe9dc', hair='#8a7f74'))


def curve(pts, c=BLUE, w=2.4, extra=''):
    return f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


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


def clock(x, y, r, at=None):                   # a small clock face; at = place of the hand in minutes, of ten
    u = 2*pi*(1/8 if at is None else at/10)
    return [f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="{max(1.6, r/9):.1f}"/>', line(x, y, x+.72*r*sin(u), y-.72*r*cos(u), RED if at is not None else INK, max(1.8, r/8))]+([line(x, y, x, y-.62*r, INK, 1.8)] if at is None else [line(x+.84*r*sin(2*pi*k/10), y-.84*r*cos(2*pi*k/10), x+.95*r*sin(2*pi*k/10), y-.95*r*cos(2*pi*k/10), INK, 1.8) for k in range(10)])


def sack(x, y, s=1.0):                         # x its middle, y the ground
    return [f'<path d="M{x-17*s} {y} C{x-24*s} {y-18*s} {x-16*s} {y-34*s} {x-7*s} {y-38*s} L{x-11*s} {y-48*s} H{x+11*s} L{x+7*s} {y-38*s} C{x+16*s} {y-34*s} {x+24*s} {y-18*s} {x+17*s} {y} Z" fill="{SACK}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>', line(x-7*s, y-38*s, x+7*s, y-38*s, RED, 2.6)]


def sheet(x, y, a, c, back, dots=True):        # the sheet with its lower left corner at (x, y): a px for an hour, c px for a sack
    p = (lambda t, n: (x+n*c, y-t*a)) if back else (lambda t, n: (x+t*a, y-n*c))
    w, h = (16*c, 4*a) if back else (4*a, 16*c)
    b = [f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="#fff" stroke="{INK}" stroke-width="1.6"/>']
    b += [line(*p(t, 0), *p(t, 16), SOFT, 1.2) for t in (1, 2, 3)]+[line(*p(0, n), *p(4, n), SOFT, 1.2) for n in (4, 8, 12)]
    b += [curve([p(t/20, t*t/400) for t in range(81)], BLUE, 5)]
    return p, b+([f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="4.6" fill="{INK}"/>' for q in (p(t, t*t) for t in range(5))] if dots else [])


def ruler(p, t, d, w=9):                       # along the line at t, d hours to each side
    (x0, y0), (x1, y1) = p(t-d, t*t-2*t*d), p(t+d, t*t+2*t*d)
    return [line(x0, y0, x1, y1, INK, w+3), line(x0, y0, x1, y1, '#e0b865', w)]


if __name__ == '__main__':
    # 1: the sheet, front and back
    W, H = 640, 356
    b = [f'<rect width="{W}" height="{H}" fill="{WALL}"/>']
    for x, y, back in ((62, 306, False), (326, 256, True)):
        p, s = sheet(x, y, 41, 16, back, False)
        b += s+ruler(p, 2, .86)
        q, r, m = p(2, 4), p(3, 4) if not back else p(2, 8), p(3, 8)
        b += [line(*q, *r, RED, 3), line(*r, *m, RED, 3), f'<circle cx="{q[0]}" cy="{q[1]}" r="6.5" fill="{RED}" stroke="#fff" stroke-width="1.4"/>']
        if back:
            b += [text((q[0]+r[0])/2+6, q[1]+22, '4', 22, RED), text(r[0]+14, (r[1]+m[1])/2+8, '1', 22, RED)]
        else:
            b += [text((q[0]+r[0])/2+3, q[1]+22, '1', 22, RED), text(r[0]+14, (r[1]+m[1])/2+8, '4', 22, RED)]
        for t in (2, 4):
            u = p(t, 0)
            b += [text(u[0]-12, u[1]+7, str(t), 19, INK, 'end') if back else text(u[0], u[1]+24, str(t), 19, INK)]
        for n in (4, 16):
            u = p(0, n)
            b += [text(u[0], u[1]+24, str(n), 19, INK) if back else text(u[0]-10, u[1]+7, str(n), 19, INK, 'end')]
        b += clock(*((x-22, y-4*41-26) if back else (x+4*41+30, y+2)), 13)+sack(*((x+16*16+30, y+38) if back else (x+22, y-16*16-5)), .5)
    save('1-sheet.svg', W, H, b, 'Two sheets with the same line. On the left sheet hours go along and sacks go up, and a ruler at the red dot rises by 4 for 1. The right sheet lies on its side, sacks go along and hours go up, and the ruler rises by 1 for 4')

    # 2: the rulers on the back
    W, H = 640, 330
    p, s = sheet(68, 280, 60, 32, True, False)
    b = s
    b += ruler(p, 2, .5)+ruler(p, 3, .42)+[line(*p(0, 0), *p(1.5, 0), INK, 12), line(*p(0, 0), *p(1.5, 0), '#e0b865', 9)]
    b += [f'<circle cx="{p(t, t*t)[0]}" cy="{p(t, t*t)[1]}" r="6.5" fill="{RED}" stroke="#fff" stroke-width="1.4"/>' for t in (0, 2, 3)]
    b += [text(p(0, 4)[0]+24, p(2, 0)[1]+42, '15 min', 22, RED, 'start'), text(p(0, 9)[0]+20, p(3, 0)[1]+42, '10 min', 22, RED, 'start'), text(p(0, 0)[0]+22, p(1.32, 0)[1]+6, '?', 30, RED)]
    b += [text(p(0, n)[0], 306, str(n), 20, INK) for n in (4, 9, 16)]+[text(56, p(t, 0)[1]+7, str(t), 20, INK, 'end') for t in (2, 3, 4)]
    b += clock(18, 48, 13)+sack(622, 304, .56)
    save('2-back.svg', W, H, b, 'The line on the back of the sheet, with sacks along the bottom and hours up the side. A ruler at 4 sacks, marked 15 minutes, a flatter one at 9 sacks, marked 10 minutes, and one at the start that stands upright, with a question mark')

    # 3: the loaf
    W, H = 640, 330
    b = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', f'<path d="M0 150 Q170 96 340 136 T640 116 V330 H0 Z" fill="{SNOW}"/>', '<path d="M150 292 H640" stroke="#cfd8df" stroke-width="5"/>']
    b += sledge(196, 290, 1.7)
    b += [line(352, 250, 352, 88, INK, 6)]+clock(352, 74, 38, 0)
    b += sack(222, 246, 1.0)+sack(262, 246, 1.0)+[f'<g transform="translate(0 -44)">{"".join(sack(242, 246, .98))}</g>']
    b += [person('edmund', 316, 268, .92, -1, 20), f'<rect x="292" y="232" width="50" height="14" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>']
    b += [pony(552, 282, 1.0, '#8f9499'), pony(500, 292, 1.12, '#a9adb1'), line(376, 262, 462, 250, RED, 3.4)]
    b += [f'<ellipse cx="192" cy="182" rx="24" ry="13" fill="#c98f4e" stroke="{INK}" stroke-width="1.8"/>']+[line(182+10*k, 174, 186+10*k, 182, '#8a5a2b', 2) for k in range(3)]
    b += [person(MILLER, 116, 300, 1.2, 1, 10), person('alice', 44, 300, 1.05, 1, -40)]
    save('3-loaf.svg', W, H, b, 'A sledge with three sacks and two grey horses. On a pole hangs a clock with its hand at the top. The miller holds out a loaf, and Edmund on the seat looks at it')

    # the play on paper: the sheet at the window
    W, H = 620, 220
    b = [f'<rect x="196" y="8" width="228" height="190" fill="{SKY}" stroke="{WOOD}" stroke-width="9"/>', line(310, 12, 310, 194, WOOD, 5), line(200, 103, 420, 103, WOOD, 5)]
    p, s = sheet(228, 160, 29, 10.4, True, False)
    b += s+ruler(p, 2, .7, 7)+[f'<circle cx="{p(2, 4)[0]}" cy="{p(2, 4)[1]}" r="5.5" fill="{RED}" stroke="#fff" stroke-width="1.2"/>', text(p(0, 4)[0], 182, '4', 19, INK), text(p(0, 4)[0]+44, 134, '?', 26, RED)]
    b += [person(MILLER, 140, 206, 1.12, 1, -28), person('oliver', 482, 206, 1.05, -1, -24), cat(556, 206, .8, INK, -1), line(14, 207, 606, 207, SOFT, 2)]
    save('play-still.svg', W, H, b, 'The miller and Oliver hold a sheet with a curved line against a window. A ruler lies on the line above 4, with a question mark')
