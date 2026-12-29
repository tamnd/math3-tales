"""The pictures of A1 5.4. The picture of 25 points and the two games are drawn from their numbers."""
from kit import BLUE, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, line, person, save, text

BRASS, VELVET = '#d3a63c', '#a3243b'
KEEPER = ('clara', {'coat': '#3f5673', 'hair': '#6b4a35'})


def minus(s):
    return str(s).replace('-', '−')


def hut(x, y, h):
    """A hut whose door stands on (x, y), h high."""
    w = h*.8
    return (f'<rect x="{x-w/2:.1f}" y="{y-h*.7:.1f}" width="{w:.1f}" height="{h*.7:.1f}" fill="#b9825a" stroke="{INK}" stroke-width="{max(.6, h/45):.1f}"/>'
            f'<polygon points="{x-w*.62:.1f},{y-h*.68:.1f} {x:.1f},{y-h:.1f} {x+w*.62:.1f},{y-h*.68:.1f}" fill="#7c4a3a" stroke="{INK}" stroke-width="{max(.6, h/45):.1f}"/>'
            f'<rect x="{x-w*.17:.1f}" y="{y-h*.48:.1f}" width="{w*.34:.1f}" height="{h*.48:.1f}" fill="{GREEN}"/>')


# ---- 1: the railway without an end
vx, vy = 530, 150
b = ['<rect width="760" height="400" fill="#dfeaee"/>', '<path d="M0 170 C120 120 220 132 330 150 H760 V400 H0 Z" fill="#c3cda6"/>', f'<rect x="470" y="146" width="290" height="6" fill="#8fb2c4"/><path d="M{vx} {vy} L345 400 H525 Z" fill="#cfc4ae"/>']
for i in range(16):
    t = .82**i; y = vy+250*t
    b.append(line(vx-170*t, y, vx-22*t, y, '#7a5a3c', max(.8, 11*t)))
b += [f'<path d="M{vx} {vy} L{vx-156} 400 h12 Z" fill="#5d6670"/><path d="M{vx} {vy} L{vx-48} 400 h12 Z" fill="#5d6670"/>']
for i in reversed(range(11)):
    t = .62**i; b.append(hut(vx+172*t, vy+200*t, 112*t))
b += [person('alice', 62, 384, 1.1, 1, 25), f'<rect x="78" y="318" width="46" height="24" rx="4" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><path d="M80 317 L86 296 H122 L122 317 Z" fill="{VELVET}" stroke="{INK}" stroke-width="2"/>']
b += [person('edmund', 176, 386, 1.14, 1, 30), person(KEEPER, 326, 384, 1.12, 1, 60), line(300, 336, 318, 368, WOOD, 4), f'<path d="M318 330 l-26 8 l7 20 l26 -8 Z" fill="{RED}" stroke="{INK}" stroke-width="1.5"/>']
# the barrow with the bucket
b += [line(208, 340, 236, 352, WOOD, 5), f'<polygon points="226,346 292,346 282,372 238,372" fill="#8a5a2b" stroke="{INK}" stroke-width="2"/><circle cx="280" cy="380" r="10" fill="#5d6670" stroke="{INK}" stroke-width="2"/><circle cx="280" cy="380" r="3" fill="{PAPER}"/>', line(240, 372, 236, 390, WOOD, 4), f'<path d="M238 316 h42 l-5 32 h-32 Z" fill="#8d9aa3" stroke="{INK}" stroke-width="2"/>']
for i, (x, y) in enumerate(((244, 310), (256, 304), (268, 309), (276, 313), (250, 315), (263, 314))): b.append(f'<circle cx="{x}" cy="{y}" r="5" fill="none" stroke="{(BRASS, "#9a8a5a")[i%2]}" stroke-width="3"/>')
b += [f'<circle cx="372" cy="238" r="6" fill="none" stroke="{BRASS}" stroke-width="3.5"/>', line(372, 244, 372, 264, BRASS, 4), line(372, 256, 378, 256, BRASS, 3), line(372, 262, 378, 262, BRASS, 3)]
save('1-railway.svg', 760, 400, b, 'A railway runs to the edge of the picture, and beside it stand huts that become smaller and smaller; in front stand Alice with the box, Edmund with a wheelbarrow and a bucket full of keys, and the crossing keeper with a red flag and one single key')

# ---- 2: line, field, rack
b = [line(14, 150, 176, 150, '#5d6670', 4), *(line(20+16*i, 144, 20+16*i, 156, '#7a5a3c', 4) for i in range(10)), *(hut(30+42*i, 138, 30) for i in range(4))]
b.append(arrow(30, 172, 72, 172, RED, 5, 13))
gx, gy, g = 250, 60, 34
b.append(f'<rect x="{gx-22}" y="{gy-22}" width="{4*g+44}" height="{4*g+44}" rx="10" fill="#cfd8b0" stroke="#6f8f55" stroke-width="7"/>')
b += [f'<rect x="{gx+g*i-7}" y="{gy+g*j-7}" width="14" height="14" rx="3" fill="#b8b2a4" stroke="{INK}" stroke-width="1.2"/>' for i in range(5) for j in range(5)]
b += [arrow(gx, gy+4*g, gx+g, gy+4*g, RED, 5, 13), arrow(gx, gy+4*g, gx, gy+3*g, BLUE, 5, 13)]
rx, ry, r = 466, 206, 34
P = [[[(rx+r*i+20*k, ry-r*j-15*k) for k in range(4)] for j in range(4)] for i in range(4)]
b.append(f'<path d="M{rx} {ry} V{ry-3*r} l60 -45 h{3*r} v{3*r} l-60 45 Z" fill="#ead9bd"/>')
for i in range(4):
    for k in range(4):
        for a, c in ((P[i][0][k], P[i][3][k]), (P[0][i][k], P[3][i][k])): b.append(line(*a, *c, '#a8875f' if k else WOOD, 1.2 if k else 3))
    for j in range(4): b.append(line(*P[i][j][0], *P[i][j][3], '#a8875f', 1.2))
b += [arrow(*P[0][0][0], *P[1][0][0], RED, 6, 14), arrow(*P[0][0][0], *P[0][1][0], BLUE, 6, 14), arrow(*P[0][0][0], *P[0][0][2], GREEN, 6, 14)]
b += [text(x, 262, n, 30) for x, n in ((95, 1), (318, 2), (532, 3))]
save('2-places.svg', 640, 276, b, 'A piece of railway with one arrow and the number 1, a field with a hedge and two arrows and the number 2, and a rack with 27 doors and three arrows and the number 3')

# ---- 3: a picture is a point
S = ((0, 6, 9, 6, 0), (0, 9, 0, 9, 0), (0, 6, 9, 6, 0), (0, 0, 9, 0, 0), (0, 0, 9, 7, 0))   # a small key
b, q = [], 30


def grey(v):
    c = round(248-21*v); return f'#{c:02x}{c:02x}{max(0, c-6):02x}'


for j, row in enumerate(S):
    for i, v in enumerate(row): b += [f'<rect x="{16+q*i}" y="{18+q*j}" width="{q}" height="{q}" fill="{grey(v)}" stroke="#b7ae98" stroke-width="1"/>', text(31+q*i, 39+q*j, v, 15, PAPER if v > 4 else INK)]
b.append(arrow(178, 93, 214, 93, INK, 4, 12))
for n, v in enumerate(v for row in S for v in row):
    b += [f'<rect x="{226+22*(n%13)}" y="{62+36*(n//13)}" width="20" height="26" rx="2" fill="{grey(v)}" stroke="#b7ae98"/>', text(236+22*(n%13), 80+36*(n//13), v, 14, PAPER if v > 4 else INK)]
b += [arrow(524, 93, 556, 93, INK, 4, 12), f'<rect x="568" y="50" width="64" height="86" rx="10" fill="{SOFT}"/><circle cx="600" cy="93" r="7" fill="{RED}" stroke="{INK}" stroke-width="2"/>']
save('3-picture.svg', 640, 186, b, 'A small picture of five by five grey points that shows a key; an arrow leads to a list of 25 numbers, and another arrow leads to one single red point')

# ---- 4: two games
b, q = [], 54
for x, t, free in ((50, ((2, 3, -5), (-1, 4, -3), (-1, -7, 8)), (0, 1, 3, 4)), (366, ((4, -6, 2), (1, 5, -6), (-5, 1, 4)), (0, 4, 7, 8))):
    for f in range(9):
        i, j, on = f % 3, f//3, f in free
        b += [f'<rect x="{x+q*i}" y="{20+q*j}" width="{q}" height="{q}" fill="{"#fff0b8" if on else "#cfcabd"}" stroke="{INK}" stroke-width="2"/>', text(x+q*i+q/2, 20+q*j+36, minus(t[j][i]), 25, INK if on else '#5c584e')]
    for k in range(3): b += [text(x+3*q+22, 20+q*k+35, 0, 19, RED), text(x+q*k+q/2, 20+3*q+26, 0, 19, RED)]
save('4-game.svg', 640, 218, b, 'Two squares with nine fields and numbers in them; each row and each column makes nought; in each square four fields are bright and five are grey')

# ---- the play, standing still
b = ['<rect width="420" height="250" fill="#e6e0cd"/>', f'<rect x="16" y="24" width="250" height="150" rx="10" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><rect x="28" y="36" width="226" height="126" rx="6" fill="{VELVET}"/>']
for i, t in enumerate(('(1, 0)', '(1, 1)')): b += [f'<rect x="44" y="{48+36*i}" width="96" height="28" rx="5" fill="#fff3cf" stroke="{BRASS}" stroke-width="2"/>', text(92, 68+36*i, t, 16)]
b += [f'<rect x="{x}" y="{y}" width="96" height="28" rx="5" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>'+text(x+48, y+20, t, 16) for x, y, t in ((290, 36, '(2, −1)'), (306, 78, '(3, 1)'), (290, 120, '(0, 1)'))]
b.append(text(141, 226, 2, 40))
save('play-still.svg', 420, 250, b, 'A red velvet box with the slips (1, 0) and (1, 1) in it; three other slips lie beside it, and under the box stands the number 2')
