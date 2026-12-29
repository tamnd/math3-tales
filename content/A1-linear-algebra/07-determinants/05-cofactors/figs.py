"""The pictures of A1 7.5. The floor of the hall is the table of the barn with its lease, the long sheet is the table of the hill, both as in sums.py."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, line, person, save, text

BRASS, STONE, LIGHT, DARK = '#c9a13b', '#cfc8ba', '#fbf3df', '#8b7a63'
GWEN = ('nell', dict(coat='#5b6b8c', hair='#3a2a22'))
CLERK = ('abel', dict(coat='#4a4458', hair='#d8d2c4'))
LEASE = [[0, 2, 1, 1], [0, 2, 3, 1], [0, 2, 2, 4], [5, 3, 1, 2]]


def poly(points, fill, stroke=INK, w=1.6, extra=''):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round" {extra}/>'


def candle(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-34" rx="26" ry="26" fill="#ffe9a8" opacity=".55"/><rect x="-4" y="-22" width="8" height="22" fill="{PAPER}" stroke="{INK}"/><path d="M0 -40 C7 -32 5 -24 0 -23 C-5 -24 -7 -32 0 -40 Z" fill="{GOLD}"/><path d="M-12 0 h24 l-3 5 h-18 Z" fill="{BRASS}" stroke="{INK}"/></g>'


def floor(x, y, m, s=34, pick=None, size=None):
    """A chequered floor from above with a number on each tile; the picked tile is ringed, and its row and column are struck out."""
    n, g = len(m), []
    for i, r in enumerate(m):
        for j, v in enumerate(r):
            gone = pick and (i == pick[0]) != (j == pick[1]); dark = (i+j) % 2
            g.append(f'<rect x="{x+j*s}" y="{y+i*s}" width="{s}" height="{s}" fill="{DARK if dark else LIGHT}" stroke="{INK}" stroke-width="1"/>')
            g.append(text(x+(j+.5)*s, y+(i+.5)*s+6, v, size or s*.52, PAPER if dark else INK, 'middle', 'opacity=".35"' if gone else ''))
    if pick:
        i, j = pick; cx, cy = x+(j+.5)*s, y+(i+.5)*s
        g += [line(x+3, cy, cx-s/2, cy, RED, 3) if j else '', line(cx+s/2, cy, x+n*s-3, cy, RED, 3) if j < n-1 else '', line(cx, y+3, cx, cy-s/2, RED, 3) if i else '', line(cx, cy+s/2, cx, y+n*s-3, RED, 3) if i < n-1 else '']
        g.append(f'<rect x="{x+j*s+2}" y="{y+i*s+2}" width="{s-4}" height="{s-4}" rx="5" fill="none" stroke="{GOLD}" stroke-width="4"/>')
    return ''.join(g)


# ---- 1: the hall
b = [f'<rect width="760" height="410" fill="{STONE}"/>', *(line(0, y, 760, y, '#b9b1a1', 1.4) for y in (30, 60, 90, 120)), *(line(x+(k % 2)*40, 30*k, x+(k % 2)*40, 30*k+30, '#b9b1a1', 1.4) for k in range(5) for x in range(0, 760, 80))]
b += [f'<path d="M{x} 150 V74 a24 24 0 0 1 48 0 V150 Z" fill="#33466b" stroke="#6b665c" stroke-width="5"/>' for x in (120, 356, 592)]
b.append('<rect y="150" width="760" height="260" fill="#a99f8d"/>')


def tile(i, j):
    """A point of the floor; i goes to the front, j to the right."""
    t = i/4; w = 1/(1-.42*t); y = 166+(w-1)*300; half = 172*w
    return 380+(j/4-.5)*2*half, y


for i in range(4):
    for j in range(4):
        q = [tile(i, j), tile(i, j+1), tile(i+1, j+1), tile(i+1, j)]; dark = (i+j) % 2
        cx, cy = sum(p[0] for p in q)/4, sum(p[1] for p in q)/4
        if (i, j) == (3, 0):
            b += [poly(q, '#2b2a28', INK, 2), *(poly([(q[3][0]+(q[0][0]-q[3][0])*(k*.16)+8, q[3][1]-k*12-4), (q[2][0]+(q[1][0]-q[2][0])*(k*.16)-8, q[2][1]-k*12-4), (q[2][0]+(q[1][0]-q[2][0])*(k*.16)-8, q[2][1]-k*12-11), (q[3][0]+(q[0][0]-q[3][0])*(k*.16)+8, q[3][1]-k*12-11)], c) for k, c in enumerate(('#e9c877', '#c9a45a', '#947840', '#5f5030')))]
            continue
        b += [poly(q, DARK if dark else LIGHT, INK, 1.4), text(cx, cy+7, LEASE[i][j], 19+4*i, PAPER if dark else INK)]
a0, a1 = tile(3, 0), tile(4, 0); lid = [a0, a1, (a1[0]-62, a1[1]-86), (a0[0]-52, a0[1]-74)]
b += [poly(lid, DARK, INK, 2), text(sum(p[0] for p in lid)/4, sum(p[1] for p in lid)/4+9, 5, 28, PAPER)]
b += [person(CLERK, 690, 330, 1.02, -1, 20), candle(645, 262, .9), f'<circle cx="702" cy="262" r="13" fill="none" stroke="{BRASS}" stroke-width="3"/>', *(line(702+d, 274, 702+2*d, 296, BRASS, 4) for d in (-5, 0, 5))]
b += [person(GWEN, 616, 190, .72, -1, 6), person('alice', 268, 398, .95, -1, 34), person('oliver', 478, 262, .84, -1, 40)]
save('1-hall.svg', 760, 410, b, 'A stone hall with a chequered floor of sixteen tiles, each with a number; the tile with the five in the front left corner stands open like a trapdoor and steps lead down; Alice points at it, Oliver stands on the floor, the clerk holds a candle')

# ---- 2: down the stairs
b = [f'<rect width="760" height="220" fill="{PAPER}"/>']
m2, m3 = [r[1:] for r in LEASE[:3]], [[3, 1], [2, 4]]
b += [floor(24, 30, LEASE, 40, (3, 0)), floor(270, 50, m2, 40, (0, 0)), floor(476, 70, m3, 40, (0, 0)), floor(640, 90, [[4]], 40, (0, 0))]
b += [f'<path d="M{x} 110 h44 m-10 -8 l10 8 l-10 8" fill="none" stroke="{SOFT}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>' for x in (206, 412, 578)]
save('2-stairs.svg', 760, 220, b, 'Four floors, each smaller than the one before: four by four, three by three, two by two, one tile; on each a tile is ringed, and its row and column are struck out')

# ---- 3: the cupboards
b = [f'<rect width="760" height="230" fill="{PAPER}"/>']; X = lambda k: 32+k*30.2; tint = (BLUE, RED, GREEN, '#8a6a1a')
for a in range(4):
    xa = sum(X(a*6+t) for t in range(6))/6
    b.append(line(380, 30, xa, 82, tint[a], 3))
    for c in range(3):
        xc = sum(X(a*6+c*2+t) for t in range(2))/2
        b.append(line(xa, 82, xc, 136, tint[a], 2.4))
        for e in range(2):
            x = X(a*6+c*2+e)
            b += [line(xc, 136, x, 186, tint[a], 2), f'<rect x="{x-10:.1f}" y="180" width="20" height="28" rx="2" fill="#c99a63" stroke="#7a4a22" stroke-width="1.6"/><circle cx="{x+5:.1f}" cy="194" r="1.8" fill="{INK}"/>']
        b.append(f'<circle cx="{xc:.1f}" cy="136" r="7" fill="{PAPER}" stroke="{tint[a]}" stroke-width="2.4"/>')
    b.append(f'<circle cx="{xa:.1f}" cy="82" r="10" fill="{PAPER}" stroke="{tint[a]}" stroke-width="3"/>')
b.append(f'<circle cx="380" cy="28" r="14" fill="{BRASS}" stroke="{INK}" stroke-width="2"/>')
save('3-cupboards.svg', 760, 230, b, 'A tree upside down: from the hall four stairs go down, from each of them three, from each of those two, and at the bottom stand twenty-four cupboards')

# ---- 4: Friday night
hill = [[-5, -4, 1, -2, -1, 2, -4, 1, -1, -1], [4, 5, 2, -2, -1, -3, 3, -2, 4, -2], [5, 5, 3, -3, -1, -4, 3, -2, 5, -3], [-4, -6, -2, 4, 3, 4, 1, -1, -5, 4], [3, 2, 1, -2, -1, -3, -2, 1, 1, -3],
        [-2, -6, -2, 2, 2, 2, -4, 3, -4, 1], [2, -2, 1, 3, 3, -1, 3, -3, -2, -1], [-2, 1, 1, -1, -1, 2, 3, -1, 4, 2], [1, -2, -2, 1, 3, 1, 2, -1, -2, 4], [-5, -4, -3, 4, 2, 5, 2, '-1½', -5, 6]]
b = ['<rect width="760" height="360" fill="#3b3a52"/><rect y="300" width="760" height="60" fill="#2c2b40"/>']
b += [f'<rect x="{486+i*46}" y="{20+k*46}" width="40" height="40" rx="2" fill="{("#8a6a48", "#7d5f40")[(i+k) % 2]}" stroke="#2b2a28" stroke-width="1.4"/><circle cx="{518+i*46}" cy="{41+k*46}" r="2.4" fill="{BRASS}"/>' for i in range(6) for k in range(6)]
b += [f'<path d="M34 24 H372 V286 q-60 22 -120 6 t-120 4 t-98 -4 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>']
b += [text(62+j*31.5, 50+i*25, str(v).replace('-', '−'), 15.5, INK) for i, r in enumerate(hill) for j, v in enumerate(r)]
b += [candle(404, 300, 1.15), person('oliver', 434, 348, .95, -1, 30), person('alice', 566, 350, .95, 1, 50)]
save('4-night.svg', 760, 360, b, 'At night: a sheet with ten rows of ten numbers hangs on the wall, Oliver writes by candlelight, and Alice stands in front of a wall of small cupboards that goes on beyond the picture')

# ---- 5: two strips of paper
b = [f'<rect width="760" height="220" fill="{PAPER}"/>']; small = [[2, 0, 1], [3, 4, 0], [1, 2, 5]]
for k, (i, j) in enumerate(((0, 0), (0, 2), (1, 1))):
    x, y = 70+k*240, 35
    b += [f'<rect x="{x-8}" y="{y-8}" width="166" height="166" fill="#fffdf7" stroke="{INK}"/>', *(text(x+25+c*50, y+34+r*50, small[r][c], 26, INK) for r in range(3) for c in range(3))]
    b += [f'<rect x="{x-24}" y="{y+i*50+3}" width="198" height="44" fill="#e9b872" fill-opacity=".93" stroke="#8a5a2c"/><rect x="{x+j*50+3}" y="{y-24}" width="44" height="198" fill="#e9b872" fill-opacity=".93" stroke="#8a5a2c"/>']
    b += [f'<circle cx="{x+25+j*50}" cy="{y+25+i*50}" r="17" fill="{PAPER}" stroke="#8a5a2c"/>', text(x+25+j*50, y+34+i*50, small[i][j], 26, INK)]
save('5-strips.svg', 760, 220, b, 'A table with three rows, three times; two paper strips lie across it, one on a row and one on a column; the number under the crossing shows through a hole, and four numbers are left uncovered')

# ---- the still picture of the play
b = [f'<rect width="460" height="270" rx="12" fill="{STONE}"/>', floor(120, 25, LEASE, 55, (3, 0))]
save('play-still.svg', 460, 270, b, 'A chequered floor with sixteen numbers; the five in the lower left corner is ringed, and its row and column are struck out')
