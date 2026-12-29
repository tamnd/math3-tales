"""The pictures of A1 9.5: the hand that grows, the stairs of the corrections, eight o'clock in Book Square, how far the corrections reach, the still of the play."""
from math import factorial, pi

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, arrow, cat, cos, line, person, radians, save, sin, text

ARTHUR = ('dealer', dict(coat='#80868f', hair='#5d5850', legs='#4a4a55'))
ROSAMUND = ('clara', dict(coat='#2f5fa8', hair='#f2f0ea', h=130))


def watch(x, y, r=13):
    """The watch without hands."""
    return f'<rect x="{x-3}" y="{y-r-7}" width="6" height="7" fill="{GOLD}"/><circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{GOLD}" stroke-width="4"/>' + ''.join(line(x+dx*r*.62, y+dy*r*.62, x+dx*r*.8, y+dy*r*.8, INK, 1.8) for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0)))


def case(x, y, s=1.0):
    """The brown suitcase with brass corners, (x, y) at the middle of its base."""
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-10 -38 C-10 -48 10 -48 10 -38" fill="none" stroke="#5e3920" stroke-width="4"/>'
    g += f'<rect x="-32" y="-38" width="64" height="38" rx="5" fill="#7a4a2b" stroke="{INK}" stroke-width="1.5"/>'
    g += ''.join(f'<path d="M{a} {b} h{c} l{-c} {d} Z" fill="#c79a2b"/>' for a, b, c, d in ((-31, -37, 9, 9), (31, -37, -9, 9), (-31, -1, 9, -9), (31, -1, -9, -9)))
    return g + '<rect x="-14" y="-26" width="28" height="13" fill="#fffdf7" stroke="#d8d2c2"/></g>'


def wheel(x, y, r, teeth, c=GOLD, hole=.3):
    p = []
    for i in range(teeth):
        for f, k in ((-.28, .82), (-.16, 1.08), (.16, 1.08), (.28, .82)):
            a = 2*pi*(i+f)/teeth; p.append(f'{x+r*k*cos(a):.1f} {y+r*k*sin(a):.1f}')
    return f'<path d="M{" L".join(p)} Z" fill="{c}" stroke="{INK}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="{r*hole:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'


def series(t, wheels):
    """The tip after one step of the size t with so many corrections, from the start (1, 0)."""
    return sum((1j*t)**k/factorial(k) for k in range(wheels+2))


def curve(points, c, w=4, dash=''):
    d = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in points)
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'


H5 = 2*pi/12
# ---- 1. the clock from inside
W, H, cx, cy, U = 760, 460, 300, 226, 128
b = [f'<rect width="{W}" height="{H}" fill="#cdb48f"/>', *(line(0, y, W, y, '#b99c73', 2) for y in range(46, 400, 46)), f'<rect y="404" width="{W}" height="56" fill="#9c7b52"/>']
b += [f'<circle cx="{cx}" cy="{cy}" r="{U*1.5+14}" fill="#6f5a41" stroke="{INK}" stroke-width="3"/>', f'<circle cx="{cx}" cy="{cy}" r="{U*1.5}" fill="#f3f6f2" stroke="{INK}" stroke-width="2"/>']
b += [line(cx+U*1.37*sin(radians(30*i)), cy-U*1.37*cos(radians(30*i)), cx+U*1.48*sin(radians(30*i)), cy-U*1.48*cos(radians(30*i)), INK, 7 if i % 3 == 0 else 3.5) for i in range(12)]
b += [f'<circle cx="{cx}" cy="{cy}" r="{U}" fill="none" stroke="{GREEN}" stroke-width="3" stroke-dasharray="7 7"/>']
z = 1j; at = [z]
for _ in range(4):
    z *= 1+1j*H5; at.append(z)
P = [(cx+U*q.real, cy-U*q.imag) for q in at]
b += [line(cx, cy, *P[0], '#8f8a7a', 7), *(line(cx, cy, *p, '#c9c4b4', 3) for p in P[1:4]), line(cx, cy, *P[4], INK, 9), f'<circle cx="{cx}" cy="{cy}" r="12" fill="{GOLD}" stroke="{INK}" stroke-width="2.4"/>']
b += [arrow(*p, *q, RED, 5, 15) for p, q in zip(P, P[1:], strict=False)] + [f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="5" fill="{RED}"/>' for p in P[:4]]
X, Y = P[4]
b += [line(X-20, Y+8, X-36, Y+13, INK, 3), line(X-17, Y+19, X-29, Y+30, INK, 3), line(X-18, Y-5, X-34, Y-9, INK, 3)]
b += [wheel(566, 92, 40, 12), f'<rect x="630" y="46" width="104" height="92" rx="5" fill="{GOLD}" stroke="{INK}" stroke-width="2.6"/>', *(text(x, y, s, 30) for x, y, s in ((656, 84, '0'), (706, 84, '−1'), (656, 122, '1'), (706, 122, '0')))]
b += [person('oliver', 566, 446, 1.3, -1, 60), person('alice', 640, 446, 1.36, -1, 22), person(ROSAMUND, 712, 446, 1.3, -1), watch(710, 352, 11), cat(70, 444, 1.1, '#22211f', 1)]
b += [f'<path d="M535 308 v26 h-24" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>']
save('1-kicks.svg', W, H, b, 'The clock face from behind, with a dashed green circle where the tip of the hand should run. Four straight red pushes lead from the top to the left, and each ends farther out than the one before. The fourth goes through the ring. On the wall are a wheel with twelve large teeth and a brass plate with the numbers 0, minus 1, 1 and 0. Oliver turns a crank, and Alice and Rosamund look on')

# ---- 2. the stairs of the corrections
W, H, x0, y0, U = 640, 440, 60, 400, 350
def at2(q): return x0+U*q.real, y0-U*q.imag


b = [line(30, y0, 520, y0, '#cfc8b6', 2), line(x0, y0+20, x0, 20, '#cfc8b6', 2), curve([at2(cos(a/60)+1j*sin(a/60)) for a in range(-3, 94)], GREEN, 5)]
stair = [1+0j]
for k in range(1, 6):
    stair.append(stair[-1]+(1j)**k/factorial(k))
b += [line(x0, y0, *at2(1), '#8f8a7a', 6), line(x0, y0, *at2(cos(1)+1j*sin(1)), INK, 6), f'<circle cx="{x0}" cy="{y0}" r="10" fill="{GOLD}" stroke="{INK}" stroke-width="2.4"/>']
b += [arrow(*at2(stair[i]), *at2(stair[i+1]), (RED, BLUE, '#a5561d', '#6b4c9a')[i], 6 if i < 2 else 5, (20, 18, 14, 8)[i]) for i in range(4)]
b += [f'<circle cx="{at2(stair[0])[0]}" cy="{y0}" r="7" fill="{INK}"/>', text(at2(1+.5j)[0]+20, at2(.5j)[1], '1', 28, RED), text(at2(.75+1j)[0], at2(1j)[1]-14, '½', 28, BLUE), text(at2(.5)[0]-24, at2(.955j)[1]+4, '⅙', 26, '#a5561d')]
qx, qy, z = 540, 230, 9
def zoom(q): return qx+(q.real-.525)*U*z*.32, qy-(q.imag-.837)*U*z*.32


b += [f'<circle cx="{at2(.52+.838j)[0]:.1f}" cy="{at2(.838j)[1]:.1f}" r="20" fill="none" stroke="{SOFT}" stroke-width="2"/>', f'<path d="M{at2(.52)[0]+17:.1f} {at2(.838j)[1]+10:.1f} L{qx-78} {qy-20}" stroke="{SOFT}" stroke-width="2" stroke-dasharray="4 5"/>']
b += [f'<circle cx="{qx}" cy="{qy}" r="82" fill="#fff" stroke="{SOFT}" stroke-width="2.4"/>', curve([zoom(cos(a)+1j*sin(a)) for a in (.965, .98, 1, 1.02, 1.04, 1.055)], GREEN, 5), arrow(*zoom(.5+.888j), *zoom(stair[3]), '#a5561d', 5, 13), arrow(*zoom(stair[3]), *zoom(stair[4]), '#6b4c9a', 5, 12), arrow(*zoom(stair[4]), *zoom(stair[5]), RED, 4, 8), text(qx-6, qy+38, '1/24', 21, '#6b4c9a')]
save('2-stairs.svg', W, H, b, 'A green quarter of a circle with a hand to the right. A long red arrow of length 1 goes straight up from its tip and leaves the circle. A blue arrow of length one half goes to the left, a brown one of one sixth down, and a tiny one of 1/24 to the right. The stairs end on the circle, and a round window shows the end larger')

# ---- 3. eight in the evening
W, H = 760, 430
b = ['<defs><linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#46587e"/><stop offset="1" stop-color="#e8b184"/></linearGradient></defs>', f'<rect width="{W}" height="{H}" fill="url(#dusk)"/>']
b += ['<path d="M0 300 V190 l46 -38 l46 38 V214 h30 v-60 l40 -32 l40 32 V230 h90 V300 Z" fill="#4c4a5a"/>', *(f'<rect x="{x}" y="{y}" width="16" height="20" fill="#ffe09a"/>' for x, y in ((22, 214), (54, 214), (142, 176), (172, 176), (158, 222)))]
b += ['<path d="M560 330 V120 l52 -78 l52 78 V330 Z" fill="#5b5566" stroke="#3a3644" stroke-width="3"/>', f'<circle cx="612" cy="160" r="36" fill="#fff6d8" stroke="{INK}" stroke-width="4"/>', *(line(612+29*sin(radians(30*i)), 160-29*cos(radians(30*i)), 612+33*sin(radians(30*i)), 160-33*cos(radians(30*i)), INK, 2) for i in range(12)), line(612, 160, 612, 132, INK, 4), line(612, 160, 612+19*sin(radians(240)), 160-19*cos(radians(240)), INK, 5.5)]
b += [f'<path d="M{612+s*(48+14*i)} {160-16-6*i} q{s*(8+2*i)} {16+6*i} 0 {32+12*i}" fill="none" stroke="#fff6d8" stroke-width="3" opacity="{.9-.22*i:.2f}"/>' for i in range(3) for s in (-1, 1)]
b += ['<rect x="586" y="222" width="52" height="44" rx="4" fill="#ffe09a" stroke="#3a3644" stroke-width="3"/>', *(f'<path d="M{x-9} 265 q0 -15 9 -15 q9 0 9 15 Z" fill="{INK}"/><circle cx="{x}" cy="{y}" r="6.5" fill="{INK}"/>' for x, y in ((601, 246), (623, 244)))]
b += [f'<rect y="300" width="{W}" height="130" fill="#b08f6e"/>', *(line(x, 300, (x-380)*2.4+380, H, '#9d7c5c', 2) for x in range(20, 760, 60)), line(0, 340, W, 340, '#9d7c5c', 2), line(0, 384, W, 384, '#9d7c5c', 2)]
b += [line(70, 250, 70, 398, '#6f5a41', 8), line(270, 250, 270, 398, '#6f5a41', 8), '<path d="M46 250 L80 206 H262 L294 250 Z" fill="#b5533a" stroke="#3b3a36" stroke-width="2.4"/>', *(f'<path d="M{x} 250 l{(170-x)*-.02+3:.1f} -44 h22 l{(x-170)*.09:.1f} 44 Z" fill="#f0e2c8" opacity=".9"/>' for x in (92, 146, 200)), '<path d="M46 250 q12 18 25 0 q12 18 25 0 q12 18 25 0 q12 18 25 0 q12 18 25 0 q12 18 25 0 q12 18 25 0 q12 18 25 0 q12 18 25 0 q12 18 23 0 Z" fill="#b5533a" stroke="#3b3a36" stroke-width="2"/>']
b += ['<rect x="130" y="352" width="96" height="46" fill="#7d5c3c" stroke="#3b3a36" stroke-width="2"/>', *(f'<rect x="{136+i*17}" y="{330+(i%2)*4}" width="13" height="{22-(i%2)*4}" fill="{c}" stroke="{INK}" stroke-width="1.2"/>' for i, c in enumerate(('#8db28f', '#7ba3d6', '#e3b56a', '#c27a6a', '#a78bd0')))]
b += [person('clara', 330, 416, 1.42, 1, 26), '<path d="M372 256 q3 18 18 18 q15 0 18 -18 Z" fill="#fff" stroke="#3b3a36" stroke-width="2"/>', person(ARTHUR, 494, 408, 1.36, 1, 8), case(534, 402, .95), f'<circle cx="462" cy="196" r="5" fill="#ffe9a0" stroke="{GOLD}" stroke-width="2"/>', *(line(462+9*cos(radians(a)), 196+9*sin(radians(a)), 462+16*cos(radians(a)), 196+16*sin(radians(a)), '#ffe9a0', 2) for a in range(0, 360, 60))]
save('3-eight.svg', W, H, b, 'Dusk in the square with the bookstalls. Behind the houses stands the clock tower. Its hands show eight, and sound rings come from it. In the lit window stand two small dark heads. Arthur walks away with his suitcase, a coin flashes in the air, and Clara stands beside the empty awning with a bowl')

# ---- 4. how far the corrections reach
W, H, cx, cy, U = 640, 520, 330, 262, 120
b = [line(20, cy, W-20, cy, '#ddd6c5', 2), line(cx, 14, cx, H-14, '#ddd6c5', 2), f'<circle cx="{cx}" cy="{cy}" r="{U}" fill="none" stroke="{GREEN}" stroke-width="9" opacity=".45"/>']
COL = [RED, '#d08a2e', '#8a6d1f', '#2f7f7a', BLUE, '#6b4c9a']
end = []
for w in range(6):
    pts = []
    for i in range(0, 630):
        q = series(i/100, w); X, Y = cx+U*q.real, cy-U*q.imag
        if not (24 < X < W-24 and 22 < Y < H-22): break
        pts.append((X, Y))
    b.append(curve(pts, COL[w], 3.6)); end.append(pts[-1])
b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="15" fill="{PAPER}" stroke="{COL[w]}" stroke-width="2.6"/>' + text(x, y+7, str(w), 20, COL[w]) for w, (x, y) in enumerate(end)]
b += [f'<circle cx="{cx+U}" cy="{cy}" r="8" fill="{INK}"/>', f'<circle cx="{cx}" cy="{cy}" r="7" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>']
save('4-reach.svg', W, H, b, 'A green circle and six curves that start together at its right-hand end. The curve with no small wheel leaves the circle at once in a straight line. The curves with one, two, three, four and five small wheels follow it for longer and longer before they fly off')

# ---- the still of the play
W, H, cx, cy, U = 640, 420, 250, 210, 118
b = [f'<rect width="{W}" height="{H}" fill="#cdb48f"/>', f'<circle cx="{cx}" cy="{cy}" r="{U*1.5+10}" fill="#6f5a41"/>', f'<circle cx="{cx}" cy="{cy}" r="{U*1.5}" fill="#f3f6f2" stroke="{INK}" stroke-width="2"/>', f'<circle cx="{cx}" cy="{cy}" r="{U}" fill="none" stroke="{GREEN}" stroke-width="3" stroke-dasharray="7 7"/>']
z, pts = 1j, [(cx, cy-U)]
for _ in range(3):
    z *= 1+1j*H5; pts.append((cx+U*z.real, cy-U*z.imag))
b += [line(cx, cy, *pts[-1], INK, 8), *(arrow(*p, *q, RED, 5, 14) for p, q in zip(pts, pts[1:], strict=False)), f'<circle cx="{cx}" cy="{cy}" r="10" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>']
b += [wheel(530, 110, 48, 12)] + [wheel(x, y, 25, 10, '#d9b95a', .62) + text(x, y+7, s, 21) for x, y, s in ((490, 220, '½'), (566, 220, '⅓'), (490, 300, '¼'), (566, 300, '⅕'))]
save('play-still.svg', W, H, b, 'The clock face from behind with three straight pushes that leave the dashed circle, and beside it a wheel with twelve teeth and four small wheels marked one half, one third, one quarter and one fifth')
