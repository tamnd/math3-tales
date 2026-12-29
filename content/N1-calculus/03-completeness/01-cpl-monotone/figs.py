"""The pictures of N1 3.1: the stair of locks, the knob with its fork, the squares on the door, and the threads on the wall."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, cat, line, person, save, text

SNOW, STONE, WATER, SKY, BRASS = '#eef1f4', '#b9b4a8', '#8fb7c9', '#dfe8ee', '#d3a637'
CHALK = '#f4efe2'
KOLUMM = ('edmund', dict(h=140, coat='#5b6b52', hair='#8c8881'))


def water(n):
    return sum(1/k**2 for k in range(1, n+1))


def ship(x, y, s=1.0):
    """The Early Bird; (x, y) is the middle of her water line."""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-64 -20 H64 L50 12 H-50 Z" fill="#7a3b2e" stroke="{INK}" stroke-width="2"/><rect x="-34" y="-44" width="44" height="24" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'
            f'<rect x="20" y="-62" width="15" height="42" fill="{INK}"/><rect x="20" y="-56" width="15" height="7" fill="{RED}"/><rect x="-26" y="-38" width="9" height="9" fill="{BRASS}"/><rect x="-8" y="-38" width="9" height="9" fill="{BRASS}"/>'
            f'<path d="M35 -72 q10 -10 22 -4 q12 -10 24 -2" fill="none" stroke="#9a9a9a" stroke-width="4" stroke-linecap="round"/></g>')


# 1: the stair of eleven locks
W, H = 640, 360
body = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', f'<path d="M0 220 C140 150 300 120 {W} 40 V{H} H0 Z" fill="{SNOW}"/>']
x0, dx, y0, dy = 142, 40, 290, 17
top = [(x0+i*dx, y0-i*dy) for i in range(12)]
body += [f'<rect x="0" y="292" width="{x0}" height="{H-292}" fill="{WATER}"/>']
for i in range(11):
    x, y = top[i]
    body += [f'<rect x="{x}" y="{y-24}" width="{dx}" height="{H-y+24}" fill="{STONE}"/>', f'<rect x="{x+5}" y="{y-13+(i % 3)*2}" width="{dx-5}" height="22" fill="{WATER}"/>',
             f'<rect x="{x}" y="{y-32}" width="5" height="44" fill="{WOOD}" stroke="{INK}" stroke-width="1"/>', text(x+dx/2+2, y+31, str(i+1), 15)]
x, y = top[11]
body += [f'<rect x="{x}" y="{y-20}" width="{W-x}" height="{H-y+20}" fill="{STONE}"/>', f'<rect x="{x+5}" y="{y-14}" width="{W-x-5}" height="24" fill="{WATER}"/>', f'<rect x="{x}" y="{y-32}" width="5" height="44" fill="{WOOD}" stroke="{INK}" stroke-width="1"/>']
hx, hy = top[10][0], top[10][1]
body += [f'<rect x="{hx-4}" y="{hy-82}" width="{dx+10}" height="36" fill="#e8d9b4" stroke="{INK}" stroke-width="1.6"/>', f'<path d="M{hx-12} {hy-82} L{hx+21} {hy-110} L{hx+54} {hy-82} Z" fill="{RED}" stroke="{INK}" stroke-width="1.6"/>', f'<rect x="{hx+10}" y="{hy-72}" width="12" height="14" fill="{BRASS}" stroke="{INK}"/>',
         line(hx-2, hy-46, hx-2, hy-24, WOOD, 4), line(hx+dx+4, hy-46, hx+dx+4, hy-24, WOOD, 4)]
for i in range(1, 8):
    s = sum(1/k for k in range(1, i+1))
    lx, ly = 158+38*i, 214-52*s+i*2
    body += [line(lx, ly, lx, ly+26, WOOD, 2.4), f'<circle cx="{lx}" cy="{ly}" r="9" fill="#f2b632" opacity=".3"/>', f'<circle cx="{lx}" cy="{ly}" r="4" fill="#f2b632" stroke="{INK}" stroke-width="1"/>']
body += [ship(70, 292, .84)]
save('1-stair.svg', W, H, body, 'A stair of eleven locks up a snowy hill, a small steam ship before the lowest lock, a house over the highest one, and a row of lamps behind')

# 2: the rod, the knob and the fork
W, H = 640, 330
body = [f'<rect width="{W}" height="{H}" fill="{SNOW}"/>', f'<rect x="0" y="0" width="236" height="{H}" fill="{STONE}"/>']
body += [line(0, 44*i+(6 if i % 2 else 0), 236, 44*i+(6 if i % 2 else 0), '#9d978a', 1.2) for i in range(1, 8)]
body += [f'<rect x="0" y="240" width="372" height="90" fill="{WATER}"/>', '<path d="M236 240 q12 -7 24 0 t24 0 t24 0 t24 0 t24 0 t16 0" fill="none" stroke="#fff" stroke-width="2.4"/>']
body += [f'<rect x="276" y="228" width="64" height="26" rx="10" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', line(308, 228, 308, 40, INK, 5), f'<circle cx="308" cy="118" r="17" fill="{BRASS}" stroke="{INK}" stroke-width="2.4"/>', '<circle cx="302" cy="112" r="4.5" fill="#fff" opacity=".8"/>']
body += [line(120, 118, 236, 118, INK, 11), line(236, 118, 262, 118, BRASS, 12), f'<path d="M330 84 H262 V152 H330" fill="none" stroke="{INK}" stroke-width="15" stroke-linejoin="round"/>', f'<path d="M330 84 H262 V152 H330" fill="none" stroke="{BRASS}" stroke-width="10" stroke-linejoin="round"/>']
body += [f'<circle cx="190" cy="118" r="11" fill="{BRASS}" stroke="{INK}" stroke-width="2"/>', line(183, 118, 197, 118, INK, 2.4)]
body += [line(346, 91, 372, 91, SOFT, 1.4), line(346, 101, 372, 101, SOFT, 1.4), line(346, 135, 372, 135, SOFT, 1.4), line(346, 145, 372, 145, SOFT, 1.4), text(380, 101, '1 cm', 14, INK, 'start'), text(380, 145, '1 cm', 14, INK, 'start')]
body += [person(KOLUMM, 510, 314, 1.35, -1, 38)]
body += [f'<g transform="translate(462 170) rotate(-24)"><path d="M22 -14 H0 V6" fill="none" stroke="{INK}" stroke-width="11"/><path d="M22 -14 H0 V6" fill="none" stroke="{BRASS}" stroke-width="7"/></g>', f'<g transform="translate(446 292) rotate(20)"><path d="M22 14 H0 V-4 M0 4 H-16" fill="none" stroke="{INK}" stroke-width="11"/><path d="M22 14 H0 V-4 M0 4 H-16" fill="none" stroke="{BRASS}" stroke-width="7"/></g>']
save('2-fork.svg', W, H, body, 'A brass knob on a rod that stands on a float, between the two prongs of a brass fork in the wall, and a thin man who holds one half of a broken fork')


# 3: the squares on the door
def rows(x, y, s, to):
    """The squares 1 to to, in rows, on a door of the size s by 2s whose foot is at y."""
    c, n, base = [], 1, 0.0
    colours = ['#c9dbe3', '#e9c46a', '#b7d3b0', '#e3b39d', '#cfc3e6', '#a9cfdd']
    k = 0
    while n <= to:
        u = 0.0
        for m in range(n, min(2*n, to+1)):
            a = 1/m
            c.append(f'<rect x="{x+u*s:.1f}" y="{y-(base+a)*s:.1f}" width="{a*s:.1f}" height="{a*s:.1f}" fill="{colours[k % 6]}" stroke="{INK}" stroke-width="{1.6 if m < 8 else .8}"/>')
            if m < 16: c.append(text(x+(u+a/2)*s, y-(base+a/2)*s+(6 if m < 4 else 4), str(m), 26 if m == 1 else 19 if m < 4 else 13 if m < 8 else 9))
            u += a
        base += 1/n; n *= 2; k += 1
    return c


W, H, S = 640, 420, 190
x, y = 330, 404
body = [f'<rect width="{W}" height="{H}" fill="{SNOW}"/>', f'<rect x="{x-34}" y="0" width="{S+68}" height="{y}" fill="#8b6a45"/>']+[line(x-34, 22*i, x+S+34, 22*i, '#73553a', 1.2) for i in range(1, 19)]
body += [f'<rect x="{x}" y="{y-2*S}" width="{S}" height="{2*S}" fill="#c9a878" stroke="{INK}" stroke-width="3"/>']+rows(x, y, S, 31)
body += [text(x+S+12, y-k*S+(12 if k == 2 else 5), str(k), 17, PAPER, 'start') for k in (1, 2)]+[line(x+S+2, y-k*S, x+S+9, y-k*S, PAPER, 2) for k in (1, 2)]
body += [f'<path d="M20 34 H250" stroke="{INK}" stroke-width="2"/>']
bx = 24
for _, a in ((1, 62), (2, 31), (3, 62/3), (4, 15.5), (5, 12.4), (6, 62/6), (7, 62/7)):
    body += [f'<path d="M{bx} 34 h{a+10:.1f} v86 h-{a+10:.1f} Z" fill="#b8693b" stroke="{INK}" stroke-width="1.2"/>', f'<rect x="{bx+5}" y="44" width="{a:.1f}" height="{a:.1f}" fill="#fff6d8" stroke="{INK}"/>']
    bx += a+10
body += [person('oliver', 74, 404, 1.5, 1, 60), person('alice', 232, 404, 1.55, 1, 48), cat(150, 404, .95)]
save('3-door.svg', W, H, body, 'A door twice as high as it is wide with squares in rows: one large square, two smaller ones, four, eight and sixteen, and a girl with chalk beside it')

# 4: the threads on the wall
W, H = 640, 400
Y = {m: 372-m*172 for m in (0, 1, 1.5, 1.6449, 2)}


def yy(m):
    return 372-m*172


wx = 220
body = [f'<rect width="{W}" height="{H}" fill="{SNOW}"/>', f'<rect x="60" y="{yy(2)}" width="{wx-60}" height="{H-yy(2)}" fill="{STONE}"/>']+[line(60, yy(m/10), wx, yy(m/10), '#a49d8f', .9) for m in range(1, 20)]
L = 1.6449
body += [f'<rect x="{wx}" y="{yy(water(22)):.1f}" width="{W-wx}" height="{H-yy(water(22)):.1f}" fill="{WATER}" opacity=".55"/>']
for m in [i/20 for i in range(2, 40)]:
    if m < L: body += [f'<circle cx="{wx}" cy="{yy(m):.1f}" r="3.6" fill="{RED}"/>', f'<path d="M{wx} {yy(m):.1f} q-10 2 -14 9" fill="none" stroke="{RED}" stroke-width="2.4"/>']
    else: body += [f'<circle cx="{wx}" cy="{yy(m):.1f}" r="3.2" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>']
body += [line(60, yy(L), W-14, yy(L), GREEN, 3, 'stroke-dasharray="9 6"')]
pts = [(wx+30+17.5*(n-1), yy(water(n))) for n in range(1, 23)]
body += [f'<rect x="{x-5:.1f}" y="{y:.1f}" width="10" height="{H-y:.1f}" fill="#4f86a0" opacity=".8"/>' for x, y in pts]+[f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.6" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>' for x, y in pts]
body += [text(46, yy(m)+6, s, 17, INK, 'end') for m, s in ((1, '1'), (2, '2'))]+[line(50, yy(m), 60, yy(m), INK, 2) for m in (0, 1, 2)]+[text(46, yy(0)+6, '0', 17, INK, 'end')]
body += [text(x, H-8, str(n), 13, PAPER) for n, (x, y) in enumerate(pts, 1) if n in (1, 2, 3, 4, 10, 16, 22)]
body += [line(wx, yy(2), W-14, yy(2), BLUE, 1.6, 'stroke-dasharray="2 5"'), f'<path d="M{wx+8} {yy(L)-6:.1f} c10 -20 36 -26 52 -20 l14 6 c6 4 2 10 -6 10 h-22 c-4 6 -20 8 -38 4 Z" fill="#f0cba8" stroke="{INK}" stroke-width="1.6"/>']
save('4-threads.svg', W, H, body, 'The wall of the lock with a scale, red threads at each mark below a green line and none above it, and the levels of the water at the first 22 bells')

# the play on paper
W, H = 620, 220
body = [f'<rect x="60" y="0" width="60" height="{H}" fill="{STONE}"/>', f'<rect x="120" y="86" width="440" height="{H-86}" fill="{WATER}" opacity=".6"/>']
body += [f'<circle cx="120" cy="{yv}" r="6" fill="{RED}"/>' for yv in (196, 150, 118, 98)]+[f'<circle cx="120" cy="{yv}" r="6" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>' for yv in (20, 48)]
body += [f'<path d="M170 72 l-34 0 m0 0 l12 -8 m-12 8 l12 8" fill="none" stroke="{INK}" stroke-width="4"/>', f'<rect x="176" y="54" width="112" height="36" rx="8" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>', text(232, 79, '?', 24)]
body += [f'<rect x="{360+k*46}" y="{h}" width="30" height="{H-h}" fill="#4f86a0"/>' for k, h in enumerate((150, 118, 104, 96))]
body += [line(120, 72, 170, 72, GOLD, 2, 'stroke-dasharray="4 4"')]
save('play-still.svg', W, H, body, 'A wall with red threads below, bare marks above, and a pointer with a question mark between them')
