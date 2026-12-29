"""The pictures of N1 3.4: the man of tin, the two walls, the fork over the chalk, and the play on paper."""
from kit import BLUE, GOLD, INK, PAPER, RED, SOFT, WOOD, line, person, save, text

SNOW, STONE, JOINT, BRASS, SKY, WATER, TIN = '#eef1f4', '#b9b4a8', '#9d978a', '#d3a637', '#cbd6df', '#8fb3cf', '#aeb7bd'


def toss(n):
    told = {1: 1, 2: -1, 3: -1, 4: 1, 5: -1, 6: -1, 117: 1, 118: -1, 119: 1, 142: -1, 143: 1}
    return told.get(n, 1 if (n**3 + 7*n*n + 6*n) % 17 % 2 else -1)


MARKS = [0.0]
for k in range(1, 201): MARKS.append(MARKS[-1] + toss(k)/k**2)


def asleep(n):
    return 4 - 2/2**(n.bit_length()-1)


def wall(x, y, w, h, rows=3, step=46):
    c = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{STONE}" stroke="{INK}" stroke-width="1.6"/>']
    for r in range(rows):
        yy = y+h*r/rows
        if r: c += [line(x, yy, x+w, yy, JOINT, 1.4)]
        i = step*(.5 if r % 2 else 1)
        while i < w-2:
            c += [line(x+i, yy, x+i, yy+h/rows, JOINT, 1.4)]
            i += step
    return c


def tinman(x, y, s=1.0):
    """The little man of tin. (x, y) is the point between his feet."""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-16 0 L-11 -34 H11 L16 0 Z" fill="{TIN}" stroke="{INK}" stroke-width="2"/><path d="M-13 -34 H13 L16 -76 H-16 Z" fill="{RED}" stroke="{INK}" stroke-width="2"/>'
            f'<path d="M14 -70 L38 -88" stroke="{TIN}" stroke-width="8" stroke-linecap="round"/><path d="M-14 -70 L-26 -44" stroke="{TIN}" stroke-width="8" stroke-linecap="round"/><circle cx="0" cy="-92" r="16" fill="{TIN}" stroke="{INK}" stroke-width="2"/>'
            f'<path d="M-20 -101 H20 M-13 -102 V-124 H13 V-102" fill="{BLUE}" stroke="{INK}" stroke-width="2.4"/><circle cx="-5" cy="-93" r="2" fill="{INK}"/><circle cx="6" cy="-93" r="2" fill="{INK}"/><path d="M-4 -84 H6" stroke="{INK}" stroke-width="2"/></g>')


def coin(x, y, r, squash=1.0):
    return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*squash:.1f}" fill="{BRASS}" stroke="{INK}" stroke-width="1.8"/>'


# 1: the man of tin over the lock
W, H = 640, 330
body = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', f'<rect x="0" y="286" width="{W}" height="44" fill="{SNOW}"/>']+wall(196, 150, 250, 150, 4, 62)
body += [f'<rect x="446" y="222" width="194" height="108" fill="{WATER}"/>', line(446, 222, 640, 222, BLUE, 3), f'<path d="M470 196 V262 M462 254 L470 266 L478 254" fill="none" stroke="{RED}" stroke-width="4"/>', f'<path d="M560 264 V198 M552 206 L560 194 L568 206" fill="none" stroke="{BLUE}" stroke-width="4"/>']
body += [text(515, 246, '?', 34)]
body += [tinman(292, 150, .98), f'<ellipse cx="372" cy="146" rx="34" ry="7" fill="{TIN}" stroke="{INK}" stroke-width="2"/>']
body += [coin(334, 50, 11, .3), coin(350, 28, 11, .75), coin(368, 42, 11, 1), coin(376, 78, 11, .45), f'<path d="M331 58 C338 14 372 4 377 132" fill="none" stroke="{SOFT}" stroke-width="1.8" stroke-dasharray="3 5"/>']
body += [person('oliver', 70, 316, 1.1, 1, 30), person('alice', 142, 316, 1.05, 1, 58)]
save('1-coin.svg', W, H, body, 'A little man of tin with a hat stands on a lock wall and has tossed a coin. Arrows in the water point up and down with a question mark between them')

# 2: the sleeping lock and the trembling lock
W, H = 640, 300
body = [f'<rect width="{W}" height="{H}" fill="{PAPER}"/>']
for x0, five in ((44, 1), (364, 0)):
    lo, hi = (3.86, 4.01) if five else (.6, .715)
    px, py = (lambda n, x0=x0: x0+n*250/130), (lambda v, lo=lo, hi=hi: 236-(v-lo)/(hi-lo)*190)
    body += [f'<rect x="{x0}" y="34" width="250" height="202" fill="#fff" stroke="{SOFT}"/>', text(x0+125, 24, '5' if five else '8', 21)]
    pts = [(n, asleep(n) if five else MARKS[n]) for n in range(16 if five else 4, 129)]
    d = f'M{px(pts[0][0]):.1f} {py(pts[0][1]):.1f}'
    for n, v in pts[1:]: d += f' H{px(n):.1f} V{py(v):.1f}'
    body += [f'<path d="{d}" fill="none" stroke="{BLUE}" stroke-width="2.4"/>']+[line(px(n), 236, px(n), 243, INK, 1.6)+text(px(n), 262, str(n), 16) for n in ((16, 32, 64, 128) if five else (4, 32, 64, 128))]
    if five: body += [f'<circle cx="{px(128):.1f}" cy="{py(asleep(128)):.1f}" r="6" fill="{RED}"/>', text(px(48), py(asleep(40))-10, 'z z', 17), text(px(96), py(asleep(100))-10, 'z z z z', 17)]
body += [f'<path d="M22 146 V60 M15 70 L22 56 L29 70" fill="none" stroke="{INK}" stroke-width="2"/>', f'<path d="M342 146 V60 M335 70 L342 56 L349 70" fill="none" stroke="{INK}" stroke-width="2"/>']
save('2-sleep.svg', W, H, body, 'Two graphs. In lock 5 the water stands still for longer and longer times and then jumps. In lock 8 it goes up and down by less and less')

# 3: the fork over the chalk
W, H = 640, 340
Y = lambda v: 170-(v-.6486)*2600
body = wall(0, 0, W, H, 5, 150)+[f'<rect x="150" y="0" width="250" height="{H}" fill="#cfcabd"/>']
for n in range(4, 143):
    v = Y(MARKS[n])
    body += [line(196+(n*29) % 30, v, 340+(n*17) % 40, v, '#fff', 3 if n < 15 else 2)]
for n in (4, 5, 6, 7, 8): body += [text(176, Y(MARKS[n])+{6: 1, 8: 12}.get(n, 6), str(n), 17)]
t, b = 170-.0103*2600, 170+.0103*2600
body += [f'<path d="M352 {t:.1f} H470 V{b:.1f} H352" fill="none" stroke="{INK}" stroke-width="17" stroke-linejoin="round"/><path d="M352 {t:.1f} H470 V{b:.1f} H352 M470 170 H546" fill="none" stroke="{BRASS}" stroke-width="13" stroke-linejoin="round"/>']
body += [f'<path d="M466 162 l9 6 l-8 5 l9 7" fill="none" stroke="{INK}" stroke-width="2.4"/>', person('alice', 594, 332, 1.5, -1, 58)]
save('3-fork.svg', W, H, body, 'A stone wall with chalk marks. The first ones lie apart, and the late ones lie close together between the two prongs of a brass fork')

# the play on paper
W, H = 620, 250
Y = lambda v: 130-(v-.645)*1100
X = lambda n: 40+n*14
body = [f'<rect width="{W}" height="{H}" fill="{PAPER}"/>']+[line(40, 30+i*20, 600, 30+i*20, '#e4dfd2', 1) for i in range(10)]
body += [f'<rect x="{X(16)-7}" y="{Y(MARKS[16])-22:.1f}" width="{607-X(16)}" height="44" fill="{GOLD}" fill-opacity=".25"/>']
body += [line(X(16)-7, Y(MARKS[16])+d, 600, Y(MARKS[16])+d, WOOD, 6) for d in (-22, 22)]
body += [f'<circle cx="{X(n)}" cy="{Y(MARKS[n]):.1f}" r="4" fill="{BLUE}"/>' for n in range(4, 41)]+[text(X(n), 238, str(n), 16) for n in (4, 10, 16, 20, 30, 40)]
save('play-still.svg', W, H, body, 'Points that jump up and down by less and less, and two strips of paper between which all the late points lie')
