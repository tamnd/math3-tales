"""The pictures of A1 7.7. The wall is (3, 1), the old hedge (1, 2), the well (9, 8), as in sums.py."""
from kit import BLUE, GREEN, INK, PAPER, RED, SOFT, arrow, line, person, save, text

GRASS, HILL, SKY, BRASS = '#cfe0b4', '#b9cf97', '#dfeaf2', '#c9a13b'
GWEN = ('nell', dict(coat='#5b6b8c', hair='#3a2a22'))
GREGORY = ('edmund', dict(coat='#7c6a45', hair='#cbb58b'))
QUEENIE = ('clara', dict(coat='#a8503a', hair='#e6dfd0'))
A, H, W = (3, 1), (1, 2), (9, 8)


def poly(points, fill, stroke=INK, w=1.6, extra=''):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round" {extra}/>'


def grid(P, x0, x1, y0, y1, c='#8aa071', w=1):
    """The lines of the squares between the corners (x0, y0) and (x1, y1)."""
    return [line(*P(x, y0), *P(x, y1), c, w) for x in range(x0, x1+1)]+[line(*P(x0, y), *P(x1, y), c, w) for y in range(y0, y1+1)]


def plate(x, y, s, size=17, w=40):
    """A small brass plate with a number, held by two screws."""
    return f'<rect x="{x-w/2:.1f}" y="{y-13:.1f}" width="{w}" height="26" rx="4" fill="{BRASS}" stroke="{INK}"/><circle cx="{x-w/2+5:.1f}" cy="{y:.1f}" r="1.6" fill="#7a5e1c"/><circle cx="{x+w/2-5:.1f}" cy="{y:.1f}" r="1.6" fill="#7a5e1c"/>'+text(x, y+6, s, size, INK)


def goose(x, y, s=1.0, look=1):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look:.2f} {s:.2f})"><path d="M-3 0 v8 M5 0 v8" stroke="#d97706" stroke-width="2.4"/><path d="M-20 -14 C-14 4 14 6 18 -8 C20 -18 6 -20 -4 -17 C-10 -16 -14 -16 -20 -14 Z" fill="#fffdf7" stroke="{INK}" stroke-width="1.4"/>'
            f'<path d="M14 -9 C12 -22 13 -32 18 -36" fill="none" stroke="{INK}" stroke-width="8.4" stroke-linecap="round"/><path d="M14 -9 C12 -22 13 -32 18 -36" fill="none" stroke="#fffdf7" stroke-width="5.8" stroke-linecap="round"/><path d="M20 -39 L30 -35 L20 -33 Z" fill="#d97706"/><circle cx="19" cy="-37.4" r="1.3" fill="{INK}"/></g>')


def well(x, y, s=1.0):
    """A small stone well with a roof; (x, y) is the middle of its foot."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s})" stroke="{INK}" stroke-width="1.6"><path d="M-10 -12 V-36 M10 -12 V-36" fill="none" stroke-width="3"/><path d="M-17 -34 L0 -50 L17 -34 Z" fill="#a8503a"/>'
            '<path d="M-14 0 V-14 H14 V0 Z" fill="#cfc8ba"/><path d="M-14 -7 H14 M-5 -14 V-7 M6 -7 V0" fill="none" stroke-width="1"/></g>')


def add(*v):
    return (sum(x for x, _ in v), sum(y for _, y in v))


def times(k, v):
    return (k*v[0], k*v[1])


# ---- 1: the deed with two holes
b = [f'<rect width="760" height="360" fill="{SKY}"/>', f'<path d="M0 150 Q200 92 420 130 T760 118 V360 H0 Z" fill="{HILL}"/>', f'<path d="M0 250 Q300 214 760 246 V360 H0 Z" fill="{GRASS}"/>', well(676, 146, .9)]
b += ['<path d="M300 336 L330 262 M330 336 L300 262 M520 336 L550 262 M550 336 L520 262" stroke="#7a5a36" stroke-width="6"/>', '<rect x="276" y="252" width="300" height="12" rx="3" fill="#a87c4c" stroke="#5e4426" stroke-width="1.6"/>']
b += [f'<path fill-rule="evenodd" d="M330 60 H530 V236 H330 Z M366 116 q8 -12 22 -8 q16 -2 16 12 q8 14 -8 18 q-16 8 -26 -2 q-12 -8 -4 -20 Z M446 160 q10 -10 22 -5 q14 0 13 13 q6 13 -9 16 q-14 7 -24 -3 q-10 -9 -2 -21 Z" fill="{PAPER}" stroke="#8d8063" stroke-width="2"/>']
b += [line(350, y, x, y, SOFT, 2.4) for y, x in ((82, 510), (98, 486), (206, 470))] + [line(x1, y, x2, y, SOFT, 2.4) for x1, x2, y in ((416, 510, 122), (350, 432, 168), (492, 512, 168), (350, 400, 148), (424, 506, 142), (350, 440, 188))]
b += [f'<circle cx="{x}" cy="214" r="12" fill="{c}" opacity=".8"/>' for x, c in ((486, RED), (512, BLUE))]
b += [person(GWEN, 252, 344, 1.12, 1, 60), person(QUEENIE, 160, 342, 1.05, 1, 8), person(GREGORY, 74, 344, 1.05, 1, 8), person('alice', 602, 346, .95, -1, 50), person('oliver', 688, 348, .95, -1, 10), goose(424, 344, 1.25, 1)]
save('1-deed.svg', 760, 360, b, 'A deed with two holes stands on a folding table on the hill, the sky shows through the holes; around it stand five people, and under the table a goose looks away; on the hill behind stands a well')

# ---- 3: the three fields
b = [f'<rect width="760" height="330" fill="{PAPER}"/>']
for x0, k, p, q, n, fill in ((26, 25, A, H, 5, GRASS), (196, 25, W, H, 10, '#bfe0c4'), (478, 21, A, W, 15, '#f4dc9c')):
    P = lambda x, y, x0=x0, k=k: (x0+x*k, 296-y*k)
    s = add(p, q)
    b += [*grid(P, 0, 5 if n == 5 else 10 if n == 10 else 12, 0, 4 if n == 5 else 10, '#d8d2c0'), poly([P(0, 0), P(*p), P(*s), P(*q)], fill, '#6f8a4e', 1.6)]
    for v in (p, q):
        c = {A: BLUE, H: RED, W: GREEN}[v]
        b.append(arrow(*P(0, 0), *P(*v), c, 4, 11))
    if W in (p, q):
        b.append(well(*P(*W), .8))
    c = P(s[0]/2, s[1]/2)
    b += [plate(c[0], c[1], n, 18, 40), f'<circle cx="{P(0, 0)[0]}" cy="{P(0, 0)[1]}" r="5" fill="{INK}"/>']
save('3-fields.svg', 760, 330, b, 'Three fields that begin at the corner stone: wall and hedge with the number five, well and hedge with ten, wall and well with fifteen')

# ---- 2: the well slides back along the hedge
b = [f'<rect width="760" height="370" fill="{PAPER}"/>']
for x0, t in ((14, 0), (270, 1), (522, 3)):
    P = lambda x, y, x0=x0: (x0+x*22.4, 330-y*30)
    e = add(W, times(-t, H))
    b += [*grid(P, 0, 10, 0, 10, '#e0dac8'), line(*P(0, 0), *P(10, 10/3), '#9db4e6', 2, 'stroke-dasharray="6 5"')]
    if t == 3:
        b += [poly([P(0, 0), P(*A), P(*add(A, H)), P(*H)], GRASS, '#6f8a4e'), poly([P(*A), P(*times(2, A)), P(*add(A, A, H)), P(*add(A, H))], '#bfe0c4', '#6f8a4e'), arrow(*P(0, 0), *P(*A), BLUE, 4, 11), arrow(*P(*A), *P(*times(2, A)), BLUE, 4, 11)]
        b += [plate(*P(2, 1.5), 5, 17, 30), plate(*P(5, 2.5), 5, 17, 30)]
    else:
        b += [poly([P(0, 0), P(*e), P(*add(e, H)), P(*H)], '#bfe0c4', '#6f8a4e'), arrow(*P(0, 0), *P(*e), GREEN, 4, 11), plate(*P(5, 5-t*.9), 10, 17, 36)]
    b += [arrow(*P(0, 0), *P(*H), RED, 4, 11)]
    b += [arrow(*P(*add(e, times(j+1, H))), *P(*add(e, times(j, H))), '#d98a7c', 3, 9) for j in range(t)]
    b.append(well(*P(*W), .75))
save('2-slide.svg', 760, 370, b, 'The field of well and hedge, with its far end pushed back along the hedge by one step and by three steps; at the end it lies on the line of the wall and is made of two copies of the field with the number five')

# ---- 4: wall and hedge in one line
b = [f'<rect width="760" height="250" fill="{PAPER}"/>']
for x0, w in ((40, (5, 4)), (410, (6, 3))):
    P = lambda x, y, x0=x0: (x0+x*42, 220-y*42)
    b += [*grid(P, 0, 7, 0, 5, '#d8d2c0'), line(*P(0, 0), *P(7, 3.5), SOFT, 2, 'stroke-dasharray="6 5"'), arrow(*P(0, 0), *P(4, 2), RED, 7, 15), arrow(*P(0, 0), *P(2, 1), BLUE, 3.4, 10), well(*P(*w), .95)]
    if w == (5, 4):
        b.append(text(*P(5.62, 4.1), '?', 26, RED))
    else:
        b += [arrow(P(4, 2)[0]-4, P(4, 2)[1]-12, P(6, 3)[0]-14, P(6, 3)[1]-8, BLUE, 3, 9)]
b.append(plate(690, 24, 0, 18, 40))
save('4-line.svg', 760, 250, b, 'Two drawings in which the wall and the hedge lie on one line; in the first the well stands beside the line with a question mark, in the second it stands on the line and can be reached')

# ---- 5: the hidden button
b = ['<rect width="760" height="330" fill="#efe3cb"/>', '<rect x="150" y="14" width="330" height="302" fill="#fffdf7" stroke="#b9ae97" stroke-width="2"/>']
P = lambda x, y: (174+x*28, 296-y*28)
b += [*grid(P, 0, 10, 0, 10, '#cfe0ea'), arrow(*P(0, 0), *P(2, 1), BLUE, 4, 11), arrow(*P(0, 0), *P(1, 3), RED, 4, 11), f'<circle cx="{P(0, 0)[0]}" cy="{P(0, 0)[1]}" r="5" fill="{INK}"/>']
c = P(8, 9)
b += [f'<circle cx="{c[0]}" cy="{c[1]}" r="13" fill="#d9843b" stroke="{INK}" stroke-width="2"/>', *(f'<circle cx="{c[0]+dx}" cy="{c[1]+dy}" r="2.2" fill="{INK}"/>' for dx in (-4, 4) for dy in (-4, 4))]
b += [person('oliver', 90, 300, 1.35, 1, 40), person('alice', 590, 302, 1.35, -1, 40), text(642, 130, '?', 40, SOFT), text(700, 168, '?', 28, SOFT)]
save('5-button.svg', 760, 330, b, 'Squared paper with two arrows from one corner and an orange button far away from it, Oliver on the left and Alice on the right with question marks')

# ---- the still picture of the play
b = [f'<rect width="460" height="300" rx="12" fill="{HILL}"/>']
P = lambda x, y: (60+x*30, 286-y*26)
b += [*grid(P, 0, 12, 0, 10, '#a3ba82'), line(*P(0, 0), *P(12, 4), '#7f98d6', 2, 'stroke-dasharray="6 5"'), poly([P(0, 0), P(8, 6), P(9, 8), P(1, 2)], '#bfe0c4', INK, 1.6), arrow(*P(0, 0), *P(*A), BLUE, 4, 11), arrow(*P(0, 0), *P(8, 6), GREEN, 4, 11), arrow(*P(0, 0), *P(*H), RED, 4, 11), well(*P(*W), .9), plate(*P(4.7, 4.2), 10, 18, 40)]
save('play-still.svg', 460, 300, b, 'A hill with a wall, a hedge and a well, and the long field between the well and the hedge with the number ten')
