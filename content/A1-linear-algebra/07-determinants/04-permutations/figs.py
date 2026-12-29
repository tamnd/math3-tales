"""The pictures of A1 7.4. The supper starts with 3 1 4 2 on the chairs 1 to 4; the six products belong to the barn of 7.3."""
from itertools import combinations, permutations

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, line, person, save, text

BRASS, WALL, CLOTH = '#c9a13b', '#ecdcc0', '#f7f1e3'
GREGORY = ('edmund', dict(coat='#7c6a45', hair='#cbb58b'))
QUEENIE = ('clara', dict(coat='#a8503a', hair='#e6dfd0'))
WHO = {1: 'alice', 2: GREGORY, 3: QUEENIE, 4: 'oliver'}
WOOL = {1: '#e0a21b', 2: '#7c6a45', 3: '#c0392b', 4: '#2b7394'}


def goose(x, y, s=1.0, look=1):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look:.2f} {s:.2f})"><path d="M-3 0 v8 M5 0 v8" stroke="#d97706" stroke-width="2.4"/><path d="M-20 -14 C-14 4 14 6 18 -8 C20 -18 6 -20 -4 -17 C-10 -16 -14 -16 -20 -14 Z" fill="#fffdf7" stroke="{INK}" stroke-width="1.4"/>'
            f'<path d="M14 -9 C12 -22 13 -32 18 -36" fill="none" stroke="{INK}" stroke-width="8.4" stroke-linecap="round"/><path d="M14 -9 C12 -22 13 -32 18 -36" fill="none" stroke="#fffdf7" stroke-width="5.8" stroke-linecap="round"/><path d="M20 -39 L30 -35 L20 -33 Z" fill="#d97706"/><circle cx="19" cy="-37.4" r="1.3" fill="{INK}"/></g>')


def cross(p, q):
    """Where two threads from the upper row to the lower row meet: a height between 0 and 1."""
    (a, b), (c, d) = p, q
    return (c-a)/((b-a)-(d-c)) if (a-c)*(b-d) < 0 else None


def threads(x, y, p, dx=30, h=86, r=11, colors=None, dots=True):
    """The numbers of p above, 1 to n below, a thread from each number to its own place, a dot on each crossing."""
    n, g = len(p), []; X = lambda i: x+(i-(n-1)/2)*dx; way = [(i, v-1) for i, v in enumerate(p)]
    col = lambda v: (colors or WOOL)[v]
    for i, j in way: g.append(line(X(i), y+r, X(j), y+h-r, col(j+1), 3.2))
    for a, b in combinations(way, 2):
        t = cross(a, b)
        if dots and t is not None: g.append(f'<circle cx="{X(a[0])+t*(a[1]-a[0])*dx:.1f}" cy="{y+r+t*(h-2*r):.1f}" r="4.6" fill="{INK}"/>')
    for i, v in enumerate(p):
        g += [f'<circle cx="{X(i):.1f}" cy="{y}" r="{r}" fill="{PAPER}" stroke="{col(v)}" stroke-width="2.4"/>', text(X(i), y+5, v, 14, INK)]
        g += [f'<rect x="{X(i)-r:.1f}" y="{y+h-r}" width="{2*r}" height="{2*r}" rx="4" fill="{PAPER}" stroke="{col(i+1)}" stroke-width="2.4"/>', text(X(i), y+h+5, i+1, 14, INK)]
    return ''.join(g)


def chair(x, y, h=150):
    return f'<path d="M{x-34} {y} V{y-h} Q{x} {y-h-20} {x+34} {y-h} V{y}" fill="#c99a63" stroke="#7a4a22" stroke-width="3"/>' + ''.join(line(x+d, y-h+4, x+d, y, '#7a4a22', 2) for d in (-17, 0, 17))


# ---- 1: the supper
b = [f'<rect width="760" height="370" fill="{WALL}"/><rect y="300" width="760" height="70" fill="#b98d5a"/>']
b += ['<rect x="318" y="22" width="124" height="86" rx="5" fill="#33466b" stroke="#7a4a22" stroke-width="6"/><circle cx="412" cy="46" r="10" fill="#f6e7a8"/>', line(380, 22, 380, 108, '#7a4a22', 4), goose(352, 104, .8, 1)]
b += [f'<path d="M{x} 24 v26 q-12 4 -12 18 q0 16 14 16 q14 0 14 -16 q0 -14 -12 -18" fill="{GOLD}" stroke="#8a6a1a" stroke-width="1.4"/>' for x in (90, 134, 178, 582, 626, 670)]
xs = (130, 296, 462, 628); seat = (3, 1, 4, 2)
b += [chair(x, 290) for x in xs]
b += [person(WHO[v], x, 318 if v in (2, 3) else 296, 1.04 if v in (2, 3) else 1, 1 if x < 380 else -1, 6 if v in (1, 4) else -8) for x, v in zip(xs, seat, strict=True)]
b += [f'<path d="M40 252 H720 L744 330 H16 Z" fill="{CLOTH}" stroke="{INK}" stroke-width="1.6"/><path d="M16 330 H744 V350 H16 Z" fill="#e6dcc4" stroke="{INK}" stroke-width="1.6"/>']
for i, x in enumerate(xs):
    X = 380+(x-380)*1.02
    b += [f'<ellipse cx="{X:.0f}" cy="276" rx="40" ry="11" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/><ellipse cx="{X:.0f}" cy="274" rx="28" ry="6.5" fill="#d98b3a"/><path d="M{X-8:.0f} 262 q-6 -8 0 -15 q6 -7 0 -14 M{X+9:.0f} 262 q-6 -8 0 -15 q6 -7 0 -14" fill="none" stroke="{PAPER}" stroke-width="2.4" stroke-linecap="round" opacity=".85"/>']
    b += [f'<path d="M{X-20:.0f} 322 l5 -26 h30 l5 26 Z" fill="{PAPER}" stroke="{WOOL[i+1]}" stroke-width="3"/>', text(X, 316, i+1, 18, INK)]
save('1-supper.svg', 760, 370, b, 'Four people behind a long table with four plates of steaming soup; the cards in front of them have the numbers one to four, but Queenie sits at one, Alice at two, Oliver at three and Gregory at four; a goose looks in at the window')

# ---- 2: threads and crossings
b = [f'<rect width="760" height="214" fill="{PAPER}"/>']
for i, p in enumerate(((3, 1, 4, 2), (1, 3, 4, 2), (1, 2, 4, 3), (1, 2, 3, 4))):
    x = 100+i*187
    b += [threads(x, 34, p, 36, 104, 13), f'<rect x="{x-20}" y="172" width="40" height="30" rx="6" fill="{("#f0c9b8", "#cfe0b4")[i % 2]}"/>', text(x, 193, 3-i, 19, INK)]
    if i < 3: b.append(f'<path d="M{x+76} 86 h30 m-9 -7 l9 7 l-9 7" fill="none" stroke="{SOFT}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>')
save('2-threads.svg', 760, 214, b, 'Four pictures of threads between the numbers above and the chairs below; after each exchange the crossings are counted: three, two, one, none')

# ---- 3: the six products
barn, tint = [[2, 1, 1], [2, 3, 1], [2, 2, 4]], (BLUE, RED, GREEN)
b = [f'<rect width="760" height="330" fill="{PAPER}"/>']
order = sorted(permutations(range(3)), key=lambda p: sum(u > v for u, v in combinations(p, 2)) % 2)
for t, p in enumerate(order):
    odd = t > 2; x0, y0 = 40+(t % 3)*244, 22+(t//3)*158
    b.append(f'<rect x="{x0-16}" y="{y0-10}" width="224" height="140" rx="10" fill="{"#f7dfd4" if odd else "#e4efcf"}"/>')
    pts = [(x0+18+p[i]*36, y0+20+i*38) for i in range(3)]
    for u, v in combinations(range(3), 2):
        if p[u] > p[v]: b.append(f'<path d="M{pts[u][0]} {pts[u][1]} L{pts[v][0]} {pts[v][1]}" stroke="{INK}" stroke-width="1.8" stroke-dasharray="2 5" fill="none"/>')
    for i in range(3):
        for j in range(3):
            on = p[i] == j; X, Y = x0+18+j*36, y0+20+i*38
            if on: b.append(f'<circle cx="{X}" cy="{Y}" r="15" fill="{PAPER}" stroke="{tint[i]}" stroke-width="2.6"/>')
            b.append(text(X, Y+6, barn[i][j], 18, tint[i] if on else '#b3ab9b'))
    val = barn[0][p[0]]*barn[1][p[1]]*barn[2][p[2]]
    b.append(text(x0+162, y0+66, f'{"−" if odd else "+"} {val}', 27, INK))
save('3-six.svg', 760, 330, b, 'The table of the barn six times; each time three numbers are ringed, one in each row and one in each column; the products are plus 24, plus 2, plus 4, minus 4, minus 8 and minus 6')

# ---- 4: the cards of the trick
b = [f'<rect width="760" height="180" fill="{BRASS}" fill-opacity=".25"/>']
for i, v in enumerate((4, 5, None, 1, None)):
    x = 140+i*120
    if v: b += [f'<rect x="{x-38}" y="36" width="76" height="108" rx="9" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>', text(x, 106, v, 46, INK)]
    else: b += [f'<rect x="{x-38}" y="36" width="76" height="108" rx="9" fill="#4a6a8a" stroke="{INK}" stroke-width="1.8"/><rect x="{x-29}" y="45" width="58" height="90" rx="5" fill="none" stroke="#dfeaf2" stroke-width="2"/>', *(line(x-26, 62+k*18, x+26, 52+k*18, '#dfeaf2', 1.6) for k in range(5))]
save('4-cards.svg', 760, 180, b, 'Five cards in a row: four, five, a card face down, one, a card face down')

# ---- the still picture of the play
b = [f'<rect width="460" height="250" rx="12" fill="{WALL}"/>', threads(230, 60, (3, 1, 4, 2), 84, 130, 24)]
save('play-still.svg', 460, 250, b, 'Four guests above, four chairs below, a thread from each guest to the right chair, and a dot where two threads cross')
