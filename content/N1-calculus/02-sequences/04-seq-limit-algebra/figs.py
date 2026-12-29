"""The pictures of N1 2.4: two boats with a rope between them, two strips and their sum, and a tarpaulin with two strips."""
from kit import BLUE, GREEN, INK, PAPER, RED, SOFT, WOOD, cat, line, person, save, text

LAMP, FOG, DEEP, SAND, SNOW = '#f2b632', '#dfe6ea', '#8fb7c6', '#dcc48e', '#f4f6f5'


def mail(n):
    return 8 + 4/n*(-1)**n


def barge(n):
    return 14 - 6/n*(-1)**n


def palsev(x, y, s=1.0, look=1, arm=None):
    """The pilot: a yellow oilskin, a hat with a wide brim, and a pipe that is not lit."""
    hy = -103
    return (person(('sorrel', dict(coat='#d8a51f', hair='#b9b4aa')), x, y, s, look, arm)+f'<g transform="translate({x} {y}) scale({s*look} {s})">'
            f'<path d="M-15 {hy-6} C-17 {hy-27} 13 {hy-28} 15 {hy-7} Z" fill="#e3b32c" stroke="{INK}" stroke-width="1.3"/><path d="M-27 {hy+1} C-18 {hy-9} 12 {hy-10} 24 {hy-5}" fill="none" stroke="{INK}" stroke-width="7.4" stroke-linecap="round"/>'
            f'<path d="M-27 {hy+1} C-18 {hy-9} 12 {hy-10} 24 {hy-5}" fill="none" stroke="#e3b32c" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M10 {hy+8} L25 {hy+10}" stroke="{WOOD}" stroke-width="2.6"/><path d="M22 {hy+3} h7 v8 h-7 Z" fill="#6b4a2f"/></g>')


def lamp(x, y, s=1.0, glow=True):
    """A lamp on a rope; (x, y) is the middle of its light."""
    halo = ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*s:.1f}" fill="{LAMP}" opacity="{o}"/>' for r, o in ((26, .13), (17, .22))) if glow else ''
    return (halo+f'<rect x="{x-5*s:.1f}" y="{y-7*s:.1f}" width="{10*s:.1f}" height="{14*s:.1f}" rx="{3*s:.1f}" fill="{LAMP}" stroke="{INK}" stroke-width="{1.3*s:.1f}"/>'
            f'<path d="M{x-6*s:.1f} {y-7*s:.1f} L{x:.1f} {y-13*s:.1f} L{x+6*s:.1f} {y-7*s:.1f} Z" fill="{INK}"/>')


def sag(xa, ya, xb, yb, depth, t):
    """A point of a rope that hangs between two posts."""
    return xa+(xb-xa)*t, ya+(yb-ya)*t+4*depth*t*(1-t)


# 1: the two boats from behind, the rope with the lanterns, the sandbank
W, H = 640, 350
body = [f'<rect width="{W}" height="{H}" fill="{FOG}"/>', line(0, 26, W, 22, WOOD, 2.5), lamp(140, 42, 1.1), lamp(505, 40, 1.1)]
people = [palsev(98, 232, .78, 1, 20), person('alice', 160, 232, .86, 1, 66), person('oliver', 556, 232, .86, -1, 62), person(('sorrel', dict(coat='#2f4a7a')), 492, 232, .95, 1, -30), person(('sorrel', dict(coat='#5f7f3f')), 604, 232, .72, -1, -30)]
body += [line(520, 112, 470, 326, WOOD, 5), line(585, 140, 632, 326, WOOD, 5)]+people
body += [f'<path d="M36 226 H214 L190 296 H60 Z" fill="{RED}" stroke="{INK}" stroke-width="2"/>', f'<path d="M440 226 H630 L620 290 H450 Z" fill="#8a7a66" stroke="{INK}" stroke-width="2"/>']
body += [line(210, 226, 210, 166, WOOD, 6), line(444, 226, 444, 166, WOOD, 6)]
pts = [sag(210, 168, 444, 168, 46, i/20) for i in range(21)]
body.append('<polyline points="'+' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)+f'" fill="none" stroke="{INK}" stroke-width="2.4"/>')
for i in range(1, 6):
    x, y = sag(210, 168, 444, 168, 46, i/6)
    body.append(lamp(x, y+15, 1.0))
body += [cat(62, 226, .6, INK, 1), f'<path d="M0 262 H{W} V{H} H0 Z" fill="{DEEP}" opacity=".72"/>', f'<path d="M0 {H} V332 C60 340 190 336 236 300 C280 268 372 268 416 300 C460 336 590 340 {W} 332 V{H} Z" fill="{SAND}" stroke="{INK}" stroke-width="1.4"/>']
save('1-rope.svg', W, H, body, 'Two boats seen from behind, a rope with five lanterns between them, and a sandbank under the rope')

# 2: the two boats above, the piece between them below
W, H = 640, 430
X0, DX = 52, 24


def panel(top, lo, hi, k, step):
    def yy(m):
        return top+(hi-m)*k
    b = [line(X0, yy(m), X0+DX*24+12, yy(m), SOFT, 1)+text(X0-8, yy(m)+5, str(m), 13, INK, 'end') for m in range(lo, hi+1, step)]
    return b, yy


def row(f, yy, c, place, near):
    pts = [(X0+DX*n, yy(f(n)), abs(f(n)-place) < near) for n in range(1, 25)]
    return ([f'<rect x="{X0}" y="{yy(place+near):.1f}" width="{DX*24+12}" height="{yy(place-near)-yy(place+near):.1f}" fill="{c}" opacity=".2"/>', line(X0, yy(place), X0+DX*24+12, yy(place), c, 1.6, 'stroke-dasharray="7 5"'),
             '<polyline points="'+' '.join(f'{x:.1f},{y:.1f}' for x, y, _ in pts)+f'" fill="none" stroke="{c}" stroke-width="1" opacity=".5"/>']
            + [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{LAMP if ok else PAPER}" stroke="{c}" stroke-width="2"/>' for x, y, ok in pts])


top, y1 = panel(16, 4, 20, 13, 2)
low, y2 = panel(254, 0, 16, 9, 4)
body = top+row(mail, y1, BLUE, 8, .5)+row(barge, y1, RED, 14, .5)+low+row(lambda n: barge(n)-mail(n), y2, GREEN, 6, 1)
x = X0+DX*12.5
body += [line(x, 10, x, 402, INK, 2.4)]+[text(X0+DX*n, 420, str(n), 13) for n in (1, 5, 9, 13, 17, 21)]
save('2-halves.svg', W, H, body, 'The rows of the two boats with strips of half a metre, and the row of the gap with a strip of one metre')

# 3: the tarpaulin, 6 by 4 and 6.3 by 4.2 (the strips are drawn wider than they are)
W, H = 620, 330
x, y, w, h, p, q = 70, 60, 420, 220, 62, 44
body = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#c9b98f" stroke="{INK}" stroke-width="2"/>', f'<rect x="{x}" y="{y-q}" width="{w+p}" height="{q}" fill="{BLUE}" opacity=".45"/>', f'<rect x="{x+w}" y="{y}" width="{p}" height="{h}" fill="{RED}" opacity=".45"/>']
body += [f'<rect x="{x}" y="{y-q}" width="{w+p}" height="{h+q}" fill="none" stroke="{INK}" stroke-width="2"/>', line(x+w, y-q, x+w, y, INK, 1.6, 'stroke-dasharray="5 4"'), line(x, y, x+w+p, y, INK, 1.6)]
body += [text(x+w/2, y+h/2+8, '6 × 4', 24), text(x+w/2, y-q/2+7, '6.3 × 0.2', 18), f'<g transform="rotate(-90 {x+w+p/2+6} {y+h/2})">'+text(x+w+p/2+6, y+h/2, '4 × 0.3', 18)+'</g>']
body += [line(x, y+h+14, x+w, y+h+14, INK, 1.5), text(x+w/2, y+h+34, '6', 16), line(x-14, y, x-14, y+h, INK, 1.5), text(x-28, y+h/2+5, '4', 16)]
body += [line(x+w, y+h+14, x+w+p, y+h+14, RED, 2.6), text(x+w+p/2, y+h+34, '0.3', 16, RED), line(x-14, y-q, x-14, y, BLUE, 2.6), text(x-34, y-q/2+5, '0.2', 16, BLUE)]
body += [f'<circle cx="{a}" cy="{b}" r="4" fill="{SNOW}" stroke="{INK}"/>' for i in range(9) for a, b in ((x+i*(w+p)/8, y-q), (x+i*(w+p)/8, y+h))]
save('3-cloth.svg', W, H, body, 'A rectangle 6 by 4 with a long strip above and a strip at the side')

# the play on paper
W, H = 620, 190
body = [line(40, 130, 580, 130, INK, 2)]+[line(40+27*i, 130, 40+27*i, 144 if i % 2 == 0 else 138, INK, 1.2) for i in range(21)]
xa, xb = 40+27*6, 40+27*14
body += [f'<rect x="{m-w}" y="116" width="{2*w}" height="14" fill="{c}" opacity=".35"/>' for m, w, c in ((xa, 40, BLUE), (xb, 60, RED))]
body += [f'<circle cx="{a}" cy="92" r="15" fill="{c}" stroke="{INK}"/>' for a, c in ((xa, BLUE), (xb, RED))]
pts = [sag(xa, 78, xb, 78, 28, i/16) for i in range(17)]
body.append('<polyline points="'+' '.join(f'{a:.1f},{b:.1f}' for a, b in pts)+f'" fill="none" stroke="{INK}" stroke-width="2"/>')
for i in range(1, 6):
    a, b = sag(xa, 78, xb, 78, 28, i/6)
    body.append(lamp(a, b+11, .75, False))
body += [f'<rect x="{xa}" y="26" width="86" height="16" fill="{BLUE}" opacity=".6"/>', f'<rect x="{xa+86}" y="26" width="130" height="16" fill="{RED}" opacity=".6"/>', f'<rect x="{xa}" y="26" width="216" height="16" fill="none" stroke="{INK}"/>']
save('play-still.svg', W, H, body, 'Two coins on a ruler with a string between them, and a bar that is shared between blue and red')
