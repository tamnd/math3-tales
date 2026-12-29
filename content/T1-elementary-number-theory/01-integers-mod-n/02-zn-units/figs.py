"""The pictures of T1 1.2. The places of the coats are computed as in sums.py."""
from math import cos, pi, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, cat, line, person, save, text

HILL, HILL2, WALL = '#7f9a76', '#8fa888', '#efe6d2'
KARR = ('boris', dict(coat='#6a5136', hair='#8a7a66'))
WOOL = ['#8b94a3', '#b08d57', '#7c9a86', '#a9736a', '#8f86ad', '#c0a24f', '#6f9bb0', '#b57f9a', '#94a05f', '#a5887a', '#7b88b8', '#c08c5a']


def belt(x, y, s=1.0):
    g = line(x-23*s, y-66*s, x+23*s, y-66*s, '#d9c08a', 5*s)
    return g+''.join(f'<circle cx="{x+(i-5)*4.3*s:.1f}" cy="{y-66*s:.1f}" r="{2.7*s:.1f}" fill="#f3e3b8" stroke="{INK}" stroke-width=".8"/>' for i in range(11))


def bun(x, y, w, h, c=HILL):
    return f'<path d="M{x-w} {y} C{x-w*.8} {y-h*1.3} {x+w*.8} {y-h*1.3} {x+w} {y} Z" fill="{c}" stroke="#5d7657" stroke-width="1.6"/>'


def tower(x, y, s=1.0):
    g = f'<path d="M{x-20*s} {y} L{x-17*s} {y-78*s} H{x+17*s} L{x+20*s} {y} Z" fill="#c9c0b0" stroke="{INK}" stroke-width="1.6"/><path d="M{x-25*s} {y-76*s} L{x} {y-112*s} L{x+25*s} {y-76*s} Z" fill="#8f4331" stroke="{INK}" stroke-width="1.6"/>'
    g += f'<path d="M{x-7*s} {y} v{-20*s} a{7*s} {7*s} 0 0 1 {14*s} 0 v{20*s} Z" fill="{GOLD}" stroke="{INK}"/><path d="M{x-9*s} {y-50*s} v{-10*s} a{9*s} {9*s} 0 0 1 {18*s} 0 v{10*s} Z" fill="#33333d"/>'
    return g+f'<path d="M{x-7*s} {y-50*s} c{2*s} {-3*s} {1*s} {-12*s} {7*s} {-12*s} s{5*s} {9*s} {7*s} {12*s} Z" fill="{GOLD}" stroke="{INK}" transform="rotate(18 {x} {y-62*s})"/>'


def runner(x, y, s, look, c):
    """A runner far away in a wet coat with a hood, and a lantern."""
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})"><circle cx="24" cy="-24" r="17" fill="{GOLD}" opacity=".3"/><path d="M-5 -10 L-7 0 h5 M6 -10 L9 0 h5" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    g += f'<path d="M-14 -8 C-13 -36 -9 -50 0 -54 C9 -50 13 -36 14 -8 Z" fill="{c}" stroke="{INK}" stroke-width="1.5"/><circle cx="4" cy="-43" r="6" fill="#e2b48c"/>'
    return g+f'<path d="M8 -30 L22 -33" stroke="{c}" stroke-width="6" stroke-linecap="round"/><rect x="19" y="-31" width="10" height="14" rx="2" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/></g>'


# ---- 1: the bell rings, and the runners come in the rain
b = ['<rect width="760" height="400" fill="#a9b9c4"/>', bun(90, 330, 200, 130, HILL2), bun(690, 330, 210, 150, HILL2), bun(390, 372, 330, 232)]
b += ['<rect y="328" width="760" height="72" fill="#748c6b"/>', tower(390, 150, 1.15)]
b += [f'<path d="M{390+d*(34+i*13)} {58-i*7} q{d*(9+i*2)} {18+i*6} 0 {36+i*12}" fill="none" stroke="{RED}" stroke-width="2.6" stroke-linecap="round" opacity="{1-i*.24:.2f}"/>' for d in (-1, 1) for i in range(3)]
b += ['<path d="M407 90 C430 160 476 204 507 250 L520 300" fill="none" stroke="#6a4a2c" stroke-width="3"/>', line(516, 292, 524, 312, RED, 7)]
b += [runner(x, y, s, look, WOOL[i]) for i, (x, y, s, look) in enumerate(((40, 268, .6, 1), (120, 240, .62, 1), (196, 262, .75, 1), (280, 222, .72, 1), (86, 352, .95, 1), (190, 366, 1.05, 1), (322, 292, .9, 1), (724, 250, .62, -1), (652, 232, .65, -1), (712, 350, .98, -1), (630, 366, 1.05, -1)))]
b += [person(KARR, 544, 392, .98, -1, 42), belt(544, 392, .98), person('alice', 448, 392, 1, 1, 30), cat(382, 390, .7, look=-1)]
b += [line(x, y, x-7, y+22, '#e3edf3', 1.3) for x, y in (((i*97) % 770, (i*61) % 380) for i in range(110))]
save('1-runners.svg', 760, 400, b, 'Evening and rain on a green hill; the bell in the tower rings; Alice stands with Karrdom at the end of the rope; eleven runners with lanterns come up from both sides; the cat walks away')


# ---- 2: the wall with times 4 and with times 5
def coat(x, y, k, s=1.0):
    g = f'<path d="M{x-5*s:.1f} {y} L{x+5*s:.1f} {y} L{x+16*s:.1f} {y+8*s:.1f} L{x+18*s:.1f} {y+40*s:.1f} L{x+11*s:.1f} {y+40*s:.1f} L{x+12*s:.1f} {y+58*s:.1f} L{x-12*s:.1f} {y+58*s:.1f} L{x-11*s:.1f} {y+40*s:.1f} L{x-18*s:.1f} {y+40*s:.1f} L{x-16*s:.1f} {y+8*s:.1f} Z" fill="{WOOL[k]}" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"/>'
    return g+text(x, y+33*s, k, 18*s, PAPER, 'middle', 'font-weight="700"')


b = [f'<rect width="720" height="350" fill="{WALL}"/>']
for y0, k in ((44, 4), (268, 5)):
    b += [f'<rect x="20" y="{y0-10}" width="680" height="20" rx="4" fill="{WOOD}" stroke="{INK}"/>']
    for h in range(12):
        x, hang = 52+h*56, [c for c in range(12) if k*c % 12 == h]
        b += [f'<path d="M{x} {y0-3} v12 q0 7 -7 7" fill="none" stroke="{GOLD}" stroke-width="4" stroke-linecap="round"/>', text(x, y0-15, h, 16, INK if hang else RED)]
        b += [coat(x+(4 if i % 2 else -4 if len(hang) > 1 else 0), y0+13+i*34, c) for i, c in enumerate(hang)]
b += [text(52+h*56, 70+44, '?', 24, SOFT) for h in range(12) if h % 4]
save('2-wall.svg', 720, 350, b, 'A row of twelve hooks, twice; above, the hooks 0, 4 and 8 carry four coats each and nine hooks are empty; below, each hook carries one coat')

# ---- 3: the arrows on the ring of twelve
b = ['<defs>'+''.join(f'<marker id="h{i}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="{c}"/></marker>' for i, c in enumerate((RED, BLUE)))+'</defs>']
for i0, (cx, k, col) in enumerate(((165, 4, RED), (505, 5, BLUE))):
    cy, r = 166, 118
    P = [(cx+r*sin(2*pi*i/12), cy-r*cos(2*pi*i/12)) for i in range(12)]
    for i in range(12):
        j = k*i % 12
        if j == i:
            (x, y), a = P[i], 2*pi*i/12
            ux, uy = sin(a), -cos(a)
            b.append(f'<path d="M{x+ux*14-uy*7:.1f} {y+uy*14+ux*7:.1f} C{x+ux*40-uy*20:.1f} {y+uy*40+ux*20:.1f} {x+ux*40+uy*20:.1f} {y+uy*40-ux*20:.1f} {x+ux*17+uy*7:.1f} {y+uy*17-ux*7:.1f}" fill="none" stroke="{GREEN}" stroke-width="2.4"/>')
            continue
        if k == 5 and j < i: continue
        (x1, y1), (x2, y2) = P[i], P[j]
        d = ((x2-x1)**2+(y2-y1)**2)**.5
        ux, uy = (x2-x1)/d, (y2-y1)/d
        b.append(f'<path d="M{x1+ux*18:.1f} {y1+uy*18:.1f} L{x2-ux*19:.1f} {y2-uy*19:.1f}" stroke="{col}" stroke-width="2.4" fill="none" marker-end="url(#h{i0})"{" marker-start=" + chr(34) + "url(#h1)" + chr(34) if k == 5 else ""}/>')
    for i, (x, y) in enumerate(P):
        hit = k == 5 or i % 4 == 0
        b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="15" fill="{"#ead7b6" if hit else "#fff"}" stroke="{INK if hit else SOFT}" stroke-width="1.8"/>', text(round(x, 1), round(y+6, 1), i, 16, INK, 'middle', 'font-weight="700"')]
    b.append(text(cx, 350, f'× {k}', 26, col, 'middle', 'font-weight="700"'))
save('3-back.svg', 670, 364, b, 'Two rings with the numbers 0 to 11; on the left all arrows run into 0, 4 and 8; on the right the arrows have two heads, 1 with 5, 2 with 10, 4 with 8 and 7 with 11, and 0, 3, 6 and 9 stay where they are')

# ---- the still picture of the play
b = [f'<rect x="8" y="58" width="344" height="12" rx="3" fill="{WOOD}" stroke="{INK}"/>']
for h in range(12):
    x = 24+h*28.4
    b += [text(round(x, 1), 52, h, 14, INK if h in (0, 3, 6, 9) else RED)]
    b += [coat(round(x, 1), 72+i*25, c, .62) for i, c in enumerate([c for c in range(12) if 3*c % 12 == h])]
b += [text(180, 26, '× 3', 22, BLUE, 'middle', 'font-weight="700"')]
save('play-still.svg', 360, 176, b, 'A row of twelve hooks; the number of the sentence is 3, and the hooks 0, 3, 6 and 9 carry three coats each')
