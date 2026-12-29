"""The pictures of A1 9.3: the whole network, the flags at rest, the hose, the four flags hour by hour, the still of the play."""
from kit import BLUE, GOLD, INK, RED, arrow, cat, line, person, save, text

ROWAN = ('oliver', dict(coat='#d08a2e', hair='#8c3f22', h=128))
GOATHERD = ('nell', dict(coat='#6d7a4a', hair='#d9d2c0'))
NAMES = ('mill', 'goat', 'fort', 'post')
PIPES = (('mill', 'goat'), ('mill', 'fort'), ('mill', 'post'), ('goat', 'post'), ('fort', 'post'))
TINT = dict(mill='#c2410c', goat='#5d8f4a', fort='#8a6bb0', post='#2f6fae')


def isle(x, y, rx):
    return f'<ellipse cx="{x}" cy="{y+7}" rx="{rx}" ry="{rx*.3:.1f}" fill="#b7a27a"/><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx*.28:.1f}" fill="#9db982"/>'


def gauge(x, y, v, k=.9, scale=True):
    """A tank with water and a flag on a pole with marks. v is the height of the flag, y the ground."""
    top = y-26-80*k
    g = [line(x-15, y, x-12, y-26, INK, 3), line(x+15, y, x+12, y-26, INK, 3), f'<rect x="{x-20}" y="{top:.1f}" width="40" height="{80*k:.1f}" rx="4" fill="#f4f1e8" stroke="{INK}" stroke-width="2"/>',
         f'<rect x="{x-18}" y="{y-26-v*k:.1f}" width="36" height="{v*k-2:.1f}" fill="#7fb0cf"/>']
    if scale: g += [line(x+20, y-26-m*k, x+27, y-26-m*k, INK, 1.4) for m in range(0, 81, 10)]
    fy = y-26-v*k
    return ''.join(g) + line(x, fy, x, fy-30, INK, 2.4) + f'<path d="M{x} {fy-31:.1f} l24 8 l-24 8 Z" fill="{RED}"/>' + text(x-26, fy+5, str(v), 19, anchor='end')


def bridge(x1, y1, x2, y2, whole=True):
    """The planks and the pipe under them. A broken bridge hangs down on both sides."""
    if whole: return line(x1, y1, x2, y2, '#8a6a45', 11) + line(x1, y1+9, x2, y2+9, '#5b6b73', 5)
    a = [(x1+(x2-x1)*t, y1+(y2-y1)*t) for t in (.3, .7)]
    return ''.join(line(px, py, qx, qy, c, w) for px, py, qx, qy, c, w in ((x1, y1, *a[0], '#8a6a45', 11), (x2, y2, *a[1], '#8a6a45', 11), (*a[0], a[0][0]+4, a[0][1]+22, '#8a6a45', 9), (*a[1], a[1][0]-4, a[1][1]+22, '#8a6a45', 9)))


def sea(w, h):
    waves = ''.join(f'<path d="M{x} {y} q9 -6 18 0 q9 6 18 0" fill="none" stroke="#b9d2da" stroke-width="2.4"/>' for x, y in ((60, 60), (300, 40), (620, 90), (90, 300), (560, 330), (680, 220), (330, 250), (40, 190)) if y < h-30)
    return f'<rect width="{w}" height="{h}" fill="#8fb6c6"/>' + waves


AT = dict(mill=(380, 380), goat=(150, 262), fort=(610, 262), post=(380, 168))
END = {('mill', 'goat'): (300, 350, 212, 288), ('mill', 'fort'): (460, 350, 548, 288), ('mill', 'post'): (418, 352, 418, 182), ('goat', 'post'): (205, 240, 318, 178), ('fort', 'post'): (555, 240, 442, 178)}


def islands(v, whole):
    b = [sea(760, 440)]
    b += [bridge(*END[p], p in whole) for p in PIPES if p != ('mill', 'post')] + [bridge(*END['mill', 'post'], ('mill', 'post') in whole)]
    b += [isle(*AT['post'], 76), isle(*AT['goat'], 80), isle(*AT['fort'], 80), '<path d="M340 392 L300 440 H470 L426 392 Z" fill="#cbbfa6"/>', isle(*AT['mill'], 104)]
    return b + [gauge(AT[n][0]-(24 if n in ('mill', 'post') else 0), AT[n][1]+4, x) for n, x in zip(NAMES, v, strict=True)]


# ---- 1. the whole network on Sunday evening
b = islands((80, 20, 20, 20), PIPES)
for x1, y1, x2, y2, tx, ty in ((286, 324, 222, 276, 224, 352), (474, 324, 538, 276, 522, 352), (438, 316, 438, 236, 456, 280)):
    b += [arrow(x1, y1, x2, y2, BLUE, 5, 15), text(tx, ty, '6', 24, BLUE)]
save('1-before.svg', 760, 440, b, 'Four islands with a water tank on each. The front island has 80 marks and the others have 20. Five whole bridges with pipes join them, and an arrow with the number 6 leaves the front island along each of its three pipes')

# ---- 2. the flags at rest: all four on one ground, so that the heights can be compared
b = ['<rect width="760" height="400" fill="#dfe9ea"/>', '<rect y="330" width="760" height="70" fill="#8fb6c6"/>']
X = dict(fort=90, mill=290, goat=490, post=680)
for p, q, whole in (('fort', 'mill', True), ('mill', 'goat', False), ('goat', 'post', None)):
    x1, x2 = X[p]+50, X[q]-50
    if whole is None:
        b += [f'<path d="M{x1} 322 H{x2}" stroke="#8a6a45" stroke-width="11" stroke-dasharray="14 9" opacity=".55"/>', text((x1+x2)/2, 300, '?', 46, RED)]
    else: b.append(bridge(x1, 322, x2, 322, whole))
for n, v in (('fort', 50), ('mill', 50), ('goat', 20), ('post', 20)):
    b += [isle(X[n], 334, 66), gauge(X[n], 336, v, 2.2)]
b += [f'<path d="M390 304 q-9 -14 -20 -11 q10 3 16 14 q-10 8 2 11 q14 3 20 -7 l9 -2 l-8 -4 q-3 -5 -9 -3 q6 -12 18 -14 q-14 -5 -22 8 Z" fill="#fdfdfb" stroke="{INK}" stroke-width="1.8" transform="translate(0 -40)"/>']
b = ['<g transform="translate(0 -80)">', *b, '</g>']
save('2-rest.svg', 760, 320, b, 'Fort Island and Mill Island with flags at 50 and a whole bridge between them. Mill Island and Goat Island with a broken bridge and a gull above the gap. Goat Island and Post Island with flags at 20 and a question mark on the bridge between them')


# ---- 3. the hose
def goat(x, y, s=1, c='#f3efe4', look=1):
    legs = ''.join(line(d, -16, d, 0, INK, 3.4) for d in (-13, -7, 8, 14))
    return (f'<g transform="translate({x} {y}) scale({s*look} {s})">{legs}<rect x="-19" y="-32" width="38" height="19" rx="9" fill="{c}" stroke="{INK}" stroke-width="1.8"/><path d="M-19 -28 l-6 -7" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M14 -30 L22 -46 L36 -40 L34 -34 L24 -30 L20 -22 Z" fill="{c}" stroke="{INK}" stroke-width="1.8"/><path d="M22 -46 q-3 -11 -10 -11 M26 -45 q0 -12 -6 -14" fill="none" stroke="{INK}" stroke-width="2.4"/><path d="M31 -34 l0 9" stroke="{INK}" stroke-width="2"/><circle cx="27" cy="-40" r="1.6" fill="{INK}"/></g>')


b = ['<rect width="760" height="430" fill="#dfe6e4"/>', '<rect y="270" width="760" height="160" fill="#8fb6c6"/>'] + [f'<path d="M{x} {y} q9 -6 18 0 q9 6 18 0" fill="none" stroke="#b9d2da" stroke-width="2.4"/>' for x, y in ((380, 300), (440, 340), (360, 390), (470, 400), (410, 365))]
b += ['<path d="M0 330 H322 Q344 334 340 360 L330 430 H0 Z" fill="#cbbfa6"/>', '<path d="M508 330 Q530 306 760 304 V430 H520 Q500 380 508 330 Z" fill="#9db982"/>', line(318, 330, 350, 334, '#8a6a45', 11), line(350, 334, 356, 372, '#8a6a45', 9), line(524, 318, 496, 330, '#8a6a45', 11), line(496, 330, 492, 366, '#8a6a45', 9)]
b += [goat(652, 320, .7, '#d8c6a4', -1), goat(590, 324, .75, '#cfc9bd')]
b += [gauge(62, 330, 50, 1.6, False), gauge(704, 318, 20, 1.6, False)]
b += ['<path d="M80 298 C130 330 200 250 262 196 C360 120 470 160 560 300 C590 334 650 322 686 288" fill="none" stroke="#3f5e4a" stroke-width="8" stroke-linecap="round"/>']
b += [person('boris', 232, 400, 1.32, 1, 60), person(ROWAN, 118, 404, 1.12, 1, 30), person('alice', 316, 402, 1.02, 1, 34)]
b += [line(112, 316, 112, 352, INK, 1.6), '<path d="M107 352 h10 l-5 13 Z" fill="#c79a2b" stroke="#3b3a36" stroke-width="1.4"/>']
b += [person(GOATHERD, 612, 402, 1.05, -1, 40), goat(536, 408, 1.15, '#f3efe4', -1), goat(690, 414, 1.25, '#bfb6a4', -1), cat(60, 412, 1, '#22211f', 1)]
save('3-hose.svg', 760, 430, b, 'Boris stands on the quay and has thrown a long green hose over the gap of the broken bridge to an island full of goats. The hose joins the tank on the left, whose flag is high, to the tank on the right, whose flag is low. Rowan with a plumb line, Alice and the cat are watching, and the goatherd holds the other end')

# ---- 4. the flags hour by hour
u = [50.0, 20.0, 50.0, 20.0]
rows = [tuple(u)]
for _ in range(70):
    d = [0.0]*4
    for i, j in ((0, 2), (1, 3), (0, 1)):
        f = (u[i]-u[j])/10; d[i] -= f; d[j] += f
    u = [a+c for a, c in zip(u, d, strict=True)]; rows.append(tuple(u))
x0, y0, sx, sy = 70, 380, 9.1, 10.2
b = [line(x0, 30, x0, y0, INK, 2.4), line(x0, y0, 726, y0, INK, 2.4)]
for v in (20, 30, 40, 50): b += [line(x0-6, y0-(v-15)*sy, x0, y0-(v-15)*sy, INK, 2), text(x0-12, y0-(v-15)*sy+6, str(v), 18, anchor='end')]
b.append(f'<path d="M{x0} {y0-20*sy} H720" stroke="{GOLD}" stroke-width="3" stroke-dasharray="8 7"/>' + text(728, y0-20*sy-10, '35', 20, '#a5781a', anchor='end'))
for h in range(0, 71, 10): b += [line(x0+h*sx, y0, x0+h*sx, y0+6, INK, 2), text(x0+h*sx, y0+26, str(h), 17)]
for i, n in enumerate(NAMES):
    b.append('<path d="M' + ' L'.join(f'{x0+h*sx:.1f} {y0-(r[i]-15)*sy:.1f}' for h, r in enumerate(rows)) + f'" fill="none" stroke="{TINT[n]}" stroke-width="4.5" stroke-linejoin="round"/>')
    at = dict(mill=9, fort=12, goat=9, post=9)[n]
    x, y = x0+at*sx, y0-(rows[at][i]-15)*sy
    b.append(f'<path d="M{x:.1f} {y:.1f} v-34 l24 8 l-24 8" fill="{TINT[n]}" stroke="{TINT[n]}" stroke-width="2.6" stroke-linejoin="round"/>')
    b.append(dict(mill=f'<g transform="translate({x0+28} {y0-23*sy:.0f})"><circle r="4" fill="{INK}"/>' + ''.join(f'<path d="M0 0 L-5 -17 L5 -17 Z" fill="#c9b696" stroke="{INK}" stroke-width="1.3" transform="rotate({a})"/>' for a in (15, 105, 195, 285)) + '</g>',
                 goat=goat(x0+30, y0-15.3*sy, .8), fort=f'<path d="M{x+36:.0f} {y-6:.0f} v-28 h7 v7 h7 v-7 h7 v7 h7 v-7 h7 v28 Z" fill="#c9b696" stroke="{INK}" stroke-width="1.6"/>',
                 post=f'<rect x="{x+38:.0f}" y="{y+2:.0f}" width="38" height="25" rx="2" fill="#fffdf7" stroke="{INK}" stroke-width="1.8"/><path d="M{x+38:.0f} {y+2:.0f} l19 14 l19 -14" fill="none" stroke="{INK}" stroke-width="1.8"/>')[n])
save('4-hours.svg', 760, 420, b, 'Four curves over seventy hours. Two begin at 50 and two at 20. The curve of the mill falls at once and the curve of the goats rises at once, the other two start later, and all four meet at 35')

# ---- the still of the play
b = [sea(640, 400)]
P = dict(mill=(320, 350), goat=(130, 236), fort=(510, 236), post=(320, 130))
FOG = dict(mill='#e8c44c', fort='#e8c44c', goat='#7fb77a', post='#7fb77a')
b += [f'<ellipse cx="{(P[p][0]+P[q][0])/2}" cy="{(P[p][1]+P[q][1])/2}" rx="86" ry="42" fill="#eef1f0" opacity=".85"/>' for p, q in PIPES]
b += [f'<ellipse cx="{x}" cy="{y}" rx="68" ry="20" fill="{FOG[n]}" stroke="{INK}" stroke-width="2"/>' for n, (x, y) in P.items()]
b += [gauge(P[n][0], P[n][1]+4, v, .8) for n, v in (('post', 45), ('goat', 45), ('fort', 30), ('mill', 30))]
save('play-still.svg', 640, 400, b, 'Four islands with tanks. Fog lies over all the bridges between them. Two islands are yellow with flags at 30, and two are green with flags at 45')
