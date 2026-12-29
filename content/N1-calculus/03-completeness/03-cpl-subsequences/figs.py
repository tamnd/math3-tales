"""The pictures of N1 3.3: the wall with the landings, the two halves, the seven cuts, and the play on paper."""
from kit import BLUE, GOLD, INK, PAPER, RED, SOFT, WOOD, cat, line, person, save, text

SNOW, STONE, JOINT, BRASS, SKY = '#eef1f4', '#b9b4a8', '#9d978a', '#d3a637', '#cbd6df'
KEPT = [(0, 32), (16, 32), (16, 24), (20, 24), (20, 22), (21, 22), (21, 21.5)]


def gull(n):
    r, k = n % 6, n//6+1
    way = (-1)**k
    if n <= 118 and r in (1, 3, 4, 5): return 36+n*377 % 610/610*14+n/10000
    if r == 0: return 64/3+way*10/k
    if r == 2: return 16/3+way*5/k
    return 16/3+way*4.6/(k+.4)**.5 if r == 4 else 64/3-way*9/(k+r/7)**.5


def bird(x, y, s=1.0, look=1):
    return (f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-8 0 V-20 M6 0 V-20" stroke="{RED}" stroke-width="3.4"/><path d="M-46 -34 C-30 -62 14 -66 26 -50 C30 -72 56 -72 58 -54 C58 -34 34 -18 0 -18 C-18 -18 -34 -24 -46 -34 Z" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            f'<path d="M-50 -34 C-34 -56 -4 -58 12 -46 C0 -32 -26 -28 -50 -34 Z" fill="#9aa5ad" stroke="{INK}" stroke-width="1.6"/><path d="M57 -58 L76 -52 L56 -48 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/><circle cx="46" cy="-58" r="2.6" fill="{INK}"/></g>')


def flying(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-6 0 C-30 -34 -60 -30 -78 -12 C-52 -18 -30 -8 -10 10 Z M6 0 C28 -34 58 -32 78 -16 C52 -20 30 -8 12 10 Z" fill="#9aa5ad" stroke="{INK}" stroke-width="1.8"/>'
            f'<path d="M-30 10 C-14 -6 16 -8 30 0 C36 8 14 18 -8 16 Z" fill="#fff" stroke="{INK}" stroke-width="2"/><path d="M29 -1 L44 4 L29 7 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.2"/></g>')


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


# 1: the wall and the landings
W, H = 640, 350
X, U = 24, 9.25
body = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', f'<rect x="0" y="270" width="{W}" height="80" fill="{SNOW}"/>']+wall(X, 190, 64*U, 84)
body += [line(X+(n*39.554*U) % (64*U), 186, X+(n*39.554*U) % (64*U), 172-(n*7 % 5)*3, BLUE, 1.5) for n in range(1, 118) if n % 7]
body += [line(X+m*U, 274, X+m*U, 284, INK, 2)+text(X+m*U, 302, str(m), 17) for m in (0, 16, 32, 48, 64)]
body += [f'<rect x="546" y="72" width="8" height="118" fill="{INK}"/>', f'<rect x="536" y="56" width="28" height="18" rx="4" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>', bird(548, 57, .7, -1)]
body += [person(('edmund', dict(h=140, coat='#5b6b52', hair='#8c8881')), 240, 340, .98, -1, 40), person('alice', 288, 340, .96, -1, 34)]
save('1-wall.svg', W, H, body, 'A long stone wall with a scale from 0 to 64 metres, many thin strokes above it, and a gull on a lamp post')

# 2: two halves with a last landing each, and the gull that is still flying
W, H = 640, 270
body = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', f'<rect x="0" y="226" width="{W}" height="44" fill="{SNOW}"/>']+wall(X, 160, 64*U, 70)
mid = X+32*U
body += [f'<rect x="{mid-7}" y="84" width="14" height="150" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', text(mid, 256, '32', 17)]
for n in range(6, 34):
    x = X+gull(n)*U
    body += [line(x, 156, x, 138, '#8b9299', 1.6)]
for x in (X+13.4*U, X+46.2*U):
    body += [line(x, 156, x, 126, RED, 3.4), f'<circle cx="{x:.1f}" cy="118" r="9" fill="{PAPER}" stroke="{RED}" stroke-width="3.4"/>']
body += [flying(430, 52, 1.05), f'<path d="M470 74 C500 96 520 104 532 142" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="3 6"/>', text(534, 156, '?', 24)]
body += [person('oliver', 268, 246, .98, 1, 40)]
save('2-halves.svg', W, H, body, 'A wall with a plank in the middle, a red mark for a last landing in each half, and a gull that is still flying')

# 3: the seven cuts
W, H = 640, 356
body = [f'<rect width="{W}" height="{H}" fill="{PAPER}"/>']
rows = [(0, 64)]+KEPT
for r, (a, b) in enumerate(rows):
    y = 22+r*38
    body += [f'<rect x="{X}" y="{y}" width="{64*U}" height="24" fill="#f0ece2" stroke="{SOFT}" stroke-width="1"/>', f'<rect x="{X+a*U:.1f}" y="{y}" width="{(b-a)*U:.1f}" height="24" fill="{STONE}" stroke="{INK}" stroke-width="1.4"/>']
    if r: body += [f'<rect x="{X+v*U-(2.5 if b-a > 1 else 1.4):.1f}" y="{y-5}" width="{5 if b-a > 1 else 2.8}" height="34" fill="{WOOD}" stroke="{INK}" stroke-width=".8"/>' for v in (a, b)]
    if r: body += [text(X+(b+1)*U+4 if b < 60 else 0, y+17, f'{b-a:g} m', 16, INK, 'start')]
body += [line(X+64/3*U, 8, X+64/3*U, 318, RED, 1.6, 'stroke-dasharray="4 4"')]+[text(X+m*U, 342, str(m), 17) for m in (0, 16, 32, 48, 64)]
save('3-planks.svg', W, H, body, 'Eight strips one below the other. In each the kept piece is half as long as in the one before, down to half a metre near 21.3')

# 4: the crack and the cat
W, H = 640, 280
body = [f'<rect width="{W}" height="{H}" fill="#7f8d9a"/>']+wall(0, 24, W, 206, 4, 130)+[f'<rect x="0" y="228" width="{W}" height="52" fill="{SNOW}"/>']
body += [f'<path d="M326 60 L334 84 L327 106 L338 130 L330 152 L342 180 L338 212 L354 182 L358 152 L350 130 L358 104 L346 84 Z" fill="#2c2a27" stroke="{INK}" stroke-width="2"/>', f'<g transform="translate(344 158) rotate(-76)"><path d="M-24 0 H18" stroke="{BRASS}" stroke-width="5"/><path d="M30 -8 A10 10 0 1 0 30 8" fill="none" stroke="{BRASS}" stroke-width="5"/></g>']
body += [f'<ellipse cx="438" cy="252" rx="62" ry="15" fill="{STONE}" stroke="{JOINT}" stroke-width="2"/>', cat(438, 252, 1.25)]
body += [person('oliver', 196, 262, 1.25, 1, 26), person('alice', 112, 262, 1.2, 1, 60)]
body += [f'<rect x="138" y="122" width="8" height="26" fill="{PAPER}" stroke="{INK}"/>', f'<path d="M142 120 C135 110 141 104 142 96 C145 104 150 110 142 120 Z" fill="{GOLD}" stroke="{RED}" stroke-width="1.4"/>']
save('4-crack.svg', W, H, body, 'A crack in a stone wall with something of brass in it, two children with a candle, and a cat who sits in a bare patch of the snow')

# the play on paper
W, H = 620, 170
U = 9.0
body = wall(22, 84, 64*U, 44)
body += [line(22+gull(n)*U, 80, 22+gull(n)*U, 60, BLUE, 1.6) for n in range(1, 260)]
body += [f'<rect x="{22+m*U-4}" y="48" width="8" height="88" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/>' for m in (0, 32, 64)]
body += [text(22+16*U, 38, '?', 28), text(22+48*U, 38, '?', 28)]+[text(22+m*U, 156, str(m), 16) for m in (0, 16, 32, 48, 64)]
save('play-still.svg', W, H, body, 'A wall with a plank in the middle, strokes for landings on both sides, and a question mark over each half')
