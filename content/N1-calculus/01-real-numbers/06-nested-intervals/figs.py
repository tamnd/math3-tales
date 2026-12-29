"""The pictures of N1 1.6. The boxes are those of the bisection for the square root of two, and the open ones of Oliver."""
from math import sin, sqrt

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text

ROPE, TWIST, EDGE, DARK, PALE = '#d9c49a', '#c0a873', '#8a7348', '#7a5c36', '#ecd3a4'
HUSBAND = ('bernard', dict(coat='#7b8a92', hair='#cfc9bd', legs='#4a4238', h=150))
R2, TONES = sqrt(2), ('#ecd3a4', '#f3dfb8', '#e3c48d', '#f0d9ab', '#dcb97c', '#f3dfb8', '#e3c48d', '#f0d9ab')


def rope(x, y, w, h=26):
    g = f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" fill="{ROPE}" stroke="{EDGE}" stroke-width="1.5"/>'
    u = x+6
    while u < x+w-14:
        g += line(u, y+h-2, u+13, y+2, TWIST, 1.4); u += 17
    return g


def halves(n):
    """The first n boxes for the square root of two."""
    a, b, out = 1.0, 2.0, []
    for _ in range(n):
        out.append((a, b)); m = (a+b)/2
        a, b = (m, b) if m*m < 2 else (a, m)
    return out


def frac(x, y, t, c=INK, s=14):
    """A fraction as a/b, or a whole number."""
    if '/' not in t: return text(x, y+5, t, s+2, c)
    p, q = t.split('/')
    w = 4.5*max(len(p), len(q))+3
    return text(x, y-3, p, s, c)+line(x-w, y+1, x+w, y+1, c, 1.3)+text(x, y+s, q, s, c)


# ---- 1: eight boxes on the table and the line that goes through them
b, X = [], lambda v: 70+560*(v-1)
names = ('1', '2'), ('1', '3/2'), ('5/4', '3/2'), ('11/8', '3/2'), ('11/8', '23/16'), ('45/32', '23/16')
for i, (lo, hi) in enumerate(halves(8)):
    y, h = 22+45*i, 30
    b += [f'<rect x="{X(lo):.1f}" y="{y}" width="{X(hi)-X(lo):.1f}" height="{h}" rx="{min(3, (X(hi)-X(lo))/4):.1f}" fill="{TONES[i]}" stroke="{INK}" stroke-width="1.6"/>']
    if i < 6: b += [line(X(lo)+5, y+7, X(hi)-5, y+7, DARK, 1), frac(X(lo)-22, y+13, names[i][0], RED), frac(X(hi)+22, y+13, names[i][1], BLUE)]
b += [line(X(R2), 8, X(R2), 388, INK, 2, 'stroke-dasharray="7 5"'), cat(610, 360, 1.1, look=-1), line(560, 366, 690, 366, DARK, 3)]
save('1-boxes.svg', 700, 396, b, 'Eight boxes, one below the other, from 1 to 2 and each half as long as the one before. The ends have numbers such as 5/4 and 3/2. A dashed line goes through all the boxes. A black cat sits beside the smallest')

# ---- 0: the workshop of the husband
b = ['<rect width="760" height="380" fill="#efe6d2"/>', '<rect y="300" width="760" height="80" fill="#cbb68e"/>'] + [line(0, y, 760, y, '#b59f75', 1.2) for y in (322, 350)]
b += [line(x, 0, x, 300, '#e0d3b6', 1.4) for x in range(40, 760, 72)]
b += [f'<rect x="{x}" y="138" width="40" height="70" fill="#8d9aa0" stroke="{DARK}" stroke-width="5"/>' for x in (0, 720)] + [rope(-6, 160, 772)]
b += [f'<path d="M{x} 300 L{x+22} 188 L{x+44} 300" fill="none" stroke="{DARK}" stroke-width="8"/>' for x in (120, 590)]
b += [f'<rect x="{x}" y="142" width="11" height="62" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>' for x in (352, 421)] + [f'<path d="M358 146 H426 V160 H358 Z" fill="{PALE}" stroke="{INK}" stroke-width="1.4"/>', '<rect x="386" y="140" width="12" height="7" rx="3" fill="#7a5c36"/>']
b += [f'<rect x="{x}" y="{y}" width="104" height="9" fill="{WOOD}" stroke="{INK}" stroke-width="1"/>' for x, y in ((640, 291), (644, 281), (638, 271), (642, 261), (640, 251))]
b += [f'<rect x="560" y="34" width="78" height="82" fill="#fffdf7" stroke="{INK}" stroke-width="1.2" transform="rotate(2 600 70)"/>'] + [line(572, y, 626, y+1, '#a9a291', 2) for y in (52, 64, 76, 88)] + ['<circle cx="600" cy="38" r="4" fill="#c2410c"/>']
b += [f'<path d="M92 44 h150 l14 20 h-24 l-6 -8 h-134 Z" fill="#c9d2d6" stroke="{INK}" stroke-width="1.5"/>', '<path d="M94 56 '+'l5 7 l5 -7 '*13+'" fill="none" stroke="#55606a" stroke-width="1.6"/>']
b += [f'<circle cx="{210+(i*37) % 260}" cy="{308+(i*23) % 62}" r="{1.4+(i % 3)*.7:.1f}" fill="#e9d3a5"/>' for i in range(46)]
b += [person(HUSBAND, 474, 354, 1.05, -1, 12), line(476, 212, 498, 203, GOLD, 4), person('alice', 306, 362, 1.05, 1, 40), person('oliver', 232, 366, 1.05, 1, -10), line(256, 288, 248, 366, DARK, 5), f'<path d="M240 356 h18 l6 16 h-30 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.2"/>', cat(560, 356, .9, look=-1)]
save('2-workshop.svg', 760, 380, b, 'A tidy workshop. A thick rope comes in through one hatch and goes out through another. On it sit two wooden end boards with a small lid between them. A long man with a pencil behind the ear stands on one side, Alice and Oliver with a broom on the other')

# ---- 2: without boards and with boards
b = []
for row, closed in enumerate((False, True)):
    x0, y0, W = 70, 30+190*row, 600
    for n in range(1, 8):
        y, w = y0+19*(n-1), W/n
        b.append(f'<rect x="{x0}" y="{y}" width="{w:.1f}" height="15" fill="{PALE}"/>'+line(x0, y, x0+w, y, DARK, 1.2)+line(x0, y+15, x0+w, y+15, DARK, 1.2))
        if closed: b += [f'<rect x="{x0-4}" y="{y-2}" width="8" height="19" fill="{GREEN}" stroke="{INK}"/>', f'<rect x="{x0+w-4:.1f}" y="{y-2}" width="8" height="19" fill="{WOOD}" stroke="{INK}"/>']
        else: b += [line(x0, y, x0, y+15, INK, 1.5, 'stroke-dasharray="2 3"'), line(x0+w, y, x0+w, y+15, INK, 1.5, 'stroke-dasharray="2 3"')]
        if not closed and n in (1, 2, 3, 4): b.append(frac(x0+w+(16 if n > 1 else 18), y+5, ('1', '1/2', '1/3', '1/4')[n-1], s=11))
    if closed: b += [f'<circle cx="{x0}" cy="{y0-15}" r="7" fill="{GREEN}"/>', line(x0, y0-8, x0, y0+140, GREEN, 2.4), text(x0-26, y0+66, '0', 20, GREEN), text(560, y0+112, '✓', 34, GREEN)]
    else:
        px = x0+W*.31
        b += [line(px, y0-12, px, y0+52, BLUE, 2.4), line(px, y0+58, px, y0+140, RED, 2.4, 'stroke-dasharray="5 4"'), f'<circle cx="{px}" cy="{y0-15}" r="7" fill="{BLUE}"/>', text(px, y0+158, '✗', 24, RED), text(x0-26, y0+66, '0', 20), text(560, y0+112, '?', 34, RED)]
save('3-boards.svg', 760, 372, b, 'Above are seven boxes without end boards. They all begin just behind 0 and end at 1, 1/2, 1/3 and so on. A blue place is in the first three and then outside. Below are the same boxes with end boards, and the green board at 0 belongs to all of them')

# ---- 3: red on the left, blue on the right
b, X = [], lambda v: 40+(v-1)*680
b.append(rope(20, 120, 720, 32))
L, R = sorted({a for a, _ in halves(7)}), sorted({c for _, c in halves(7)})
for v, c in [(v, RED) for v in L]+[(v, BLUE) for v in R]:
    b += [f'<rect x="{X(v)-4:.1f}" y="104" width="8" height="64" rx="2" fill="{WOOD}" stroke="{INK}"/>', line(X(v), 104, X(v), 82, c, 3), f'<circle cx="{X(v):.1f}" cy="78" r="5" fill="{c}"/>']
b += [arrow(X(1.04), 52, X(1.36), 52, RED, 3, 10), arrow(X(1.96), 52, X(1.47), 52, BLUE, 3, 10), line(X(R2), 60, X(R2), 200, INK, 2.2, 'stroke-dasharray="6 4"')]
b += [f'<path d="M{X(R2):.1f} 200 v38 h13 c1 -16 -5 -30 -13 -38 Z M{X(R2)+1:.1f} 238 h11 v24 q0 5 -5.5 5 q-5.5 0 -5.5 -5 Z" fill="none" stroke="{INK}" stroke-width="1.7" stroke-dasharray="4 3"/>', text(X(1), 196, '1', 18, RED), text(X(2), 196, '2', 18, BLUE), frac(X(1.5), 188, '3/2', BLUE, 15), frac(X(1.25), 188, '5/4', RED, 15)]
save('4-threads.svg', 760, 276, b, 'A rope with end boards. The left boards have red threads and go to the right, the right boards have blue threads and go to the left. Between them is a dashed line, and under it the outline of a knife')

# ---- 4: the strip of paper
b, X = [], lambda v: 40+22*v
dot, a, c = 10.7, 0.0, 29.7
for i in range(6):
    y, m = 24+48*i, (a+c)/2
    left = dot < m
    b += [f'<rect x="{X(a):.1f}" y="{y}" width="{X(c)-X(a):.1f}" height="30" fill="#fffdf7" stroke="{INK}" stroke-width="1.6"/>']
    if i < 5:
        u, v = (m, c) if left else (a, m)
        b += [f'<rect x="{X(u):.1f}" y="{y}" width="{X(v)-X(u):.1f}" height="30" fill="#c9c4b8" opacity=".75"/>', line(X(m), y, X(m), y+30, BLUE, 2, 'stroke-dasharray="4 3"')]
    b.append(f'<circle cx="{X(dot):.1f}" cy="{y+15}" r="{5 if i < 5 else 4}" fill="{RED}"/>')
    a, c = (a, m) if left else (m, c)
save('5-strip.svg', 740, 306, b, 'A strip of paper with a red dot. It is folded in the middle, and the grey half without the dot is torn away. This is done five times, and the dot is still on the small piece that is left')

# ---- the still of the play
b = [f'<rect width="640" height="286" fill="{PAPER}"/>', rope(20, 34, 600, 24)]
for i, (lo, hi) in enumerate(halves(5)):
    x, w, y = 60+500*(lo-1), 500*(hi-lo), 76+25*i
    b += [f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="19" fill="{TONES[i]}" stroke="{INK}" stroke-width="1.4"/>']
b += [line(60+500*(R2-1), 24, 60+500*(R2-1), 204, RED, 2.4, 'stroke-dasharray="6 4"'), text(60+500*(R2-1), 18, '?', 18, RED)]
b += [f'<rect x="{x}" y="222" width="120" height="44" rx="10" fill="#fff" stroke="{INK}" stroke-width="1.6"/>' for x in (180, 330)] + [arrow(270, 244, 212, 244, RED, 3.4, 11), arrow(360, 244, 418, 244, BLUE, 3.4, 11)]
b += [f'<path d="M{70+14*i} {248+5*sin(i):.1f} v-14" stroke="{GREEN}" stroke-width="3"/>' for i in range(5)]
save('play-still.svg', 640, 286, b, 'A rope and under it five boxes, each inside the one before. Below are two buttons, one for the left half and one for the right half')
