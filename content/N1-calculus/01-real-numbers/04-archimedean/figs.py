"""The pictures of N1 1.4. The cat goes 25 centimetres with each step, and the patch of tar is 30 centimetres long."""
from math import sin

from kit import BLUE, GOLD, GREEN, INK, RED, WOOD, arrow, cat, line, paw, person, save, text

ROPE, TWIST, EDGE, IRON = '#d9c49a', '#c0a873', '#8a7348', '#55606a'
FENOTH = ('officer', dict(coat='#2b4a8a', hair='#b9b4aa', h=126))


def rope(x, y, w, h=26):
    g = f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" fill="{ROPE}" stroke="{EDGE}" stroke-width="1.5"/>'
    u = x+6
    while u < x+w-14:
        g += line(u, y+h-2, u+13, y+2, TWIST, 1.4); u += 17
    return g


def tar(x, y, w, h=26):
    """A black patch on the rope with some drops under it."""
    g = f'<path d="M{x} {y-3} H{x+w} V{y+h+2} ' + ''.join(f'q{-w/12:.1f} {5+7*abs(sin(i*2.1)):.1f} {-w/6:.1f} 0 ' for i in range(6)) + 'Z" fill="#26221f"/>'
    return g+line(x+w*.15, y+5, x+w*.6, y+5, '#6b6560', 2.5)


# ---- 1: the pier in the fog
b = ['<rect width="760" height="380" fill="#c3cdd2"/>', '<rect y="176" width="760" height="204" fill="#a9bcc5"/>']
b += [f'<path d="M{x} {y} q7 -5 14 0 t14 0" fill="none" stroke="#e8eef0" stroke-width="2"/>' for x, y in ((330, 236), (430, 268), (380, 316), (520, 300), (300, 352))]
b += [line(196, 214, 700, 112, EDGE, 13), line(196, 214, 700, 112, ROPE, 10)] + [line(196+504*t/42, 219-102*t/42, 202+504*t/42, 208-102*t/42, TWIST, 1.4) for t in range(1, 42)]
b += ['<path d="M210 262 C260 262 330 214 404 158" fill="none" stroke="#fffdf7" stroke-width="2"/>', cat(420, 172, .85, look=1)]
b += [f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{h}" fill="#e3e9eb" opacity="{o}"/>' for x, y, r, h, o in ((640, 120, 190, 80, .8), (700, 180, 200, 90, .85), (560, 90, 150, 46, .6), (520, 200, 160, 30, .45), (680, 290, 220, 60, .7), (380, 90, 200, 26, .4), (300, 210, 120, 16, .35))]
b += [f'<circle cx="668" cy="92" r="{r}" fill="#f8e08a" opacity="{o}"/>' for r, o in ((34, .2), (20, .35), (9, .7))]
b += [f'<path d="M{x} {y} q14 -12 28 0 t28 0 t28 0" fill="none" stroke="#b08a5b" stroke-width="2.4" opacity=".55"/>' for x, y in ((540, 84), (500, 62), (440, 92))]
b += [f'<path d="M0 262 H300 V380 H0 Z" fill="{WOOD}"/>'] + [line(0, y, 300, y, '#7a5c36', 1.6) for y in (262, 286, 312, 342)] + [f'<rect x="184" y="196" width="20" height="82" rx="4" fill="#fff" stroke="{INK}" stroke-width="2"/>']
b += ['<rect x="214" y="258" width="8" height="52" fill="#7a5c36"/>', f'<rect x="196" y="244" width="44" height="34" rx="6" fill="#fffdf7" stroke="{INK}" stroke-width="1.6"/>'] + [line(204+7*i, 246, 204+7*i, 276, '#b9b4aa', 1.4) for i in range(5)] + [f'<rect x="188" y="240" width="8" height="42" rx="3" fill="#7a5c36" stroke="{INK}"/><rect x="240" y="240" width="8" height="42" rx="3" fill="#7a5c36" stroke="{INK}"/>']
b += [person(FENOTH, 48, 330, 1, 1, 6), person('abel', 104, 326, .92, 1, -20), person('oliver', 150, 348, .98, 1, 30), person('alice', 268, 356, .96, 1, 34)]
save('1-fog.svg', 760, 380, b, 'A pier in the fog. A thick rope goes out over the water and disappears, and a black cat walks on it with a thin string at the collar. The string runs from a reel beside the children. Far away there is a small yellow light')

# ---- 2: one step back from the knife
b, X = [], lambda k: 60+88*k
y = 128
b += [rope(30, y, 690)] + [paw(X(k), y+13, .8) for k in range(0, 7)]
knife = X(6)-30
b += [f'<path d="M{knife} {y-6} v-46 c10 4 14 23 0 46 Z" fill="#dfe6ea" stroke="{INK}" stroke-width="1.3"/>', f'<rect x="{knife-3}" y="{y-82}" width="12" height="30" rx="4" fill="{WOOD}" stroke="{INK}" stroke-width="1.3"/>', line(knife, y-6, knife, y+36, INK, 2.4, 'stroke-dasharray="5 4"')]
b += [line(knife-88, y-10, knife-88, y+44, BLUE, 2.2, 'stroke-dasharray="4 4"'), arrow(knife-6, y+50, knife-84, y+50, BLUE, 2.6, 9), text(knife-44, y+72, '1', 17, BLUE)]
b += [f'<path d="M{X(5)} {y-8} Q{X(5.5)} {y-66} {X(6)-4} {y-10}" fill="none" stroke="{RED}" stroke-width="3"/>', arrow(X(6)-10, y-22, X(6)-3, y-8, RED, 3, 10), text(X(5.5)+40, y-60, '1', 17, RED), f'<circle cx="{X(5)}" cy="{y+13}" r="20" fill="none" stroke="{GOLD}" stroke-width="4"/>', f'<circle cx="{X(6)}" cy="{y+13}" r="20" fill="none" stroke="{RED}" stroke-width="4"/>']
save('2-knife.svg', 760, 220, b, 'A rope with paw prints at equal distances and a knife. A blue line stands one step before the knife. A print lies between the blue line and the knife, and a red arrow goes from it over the knife to the next print')

# ---- 3: the patch of tar on the rope
b, X = [], lambda m: 40+(m-70.4)*425
y = 120
b += [rope(20, y, 720, 34), tar(X(71.10), y, X(71.40)-X(71.10), 34)]
for k in range(282, 289):
    m = k/4
    inside = 71.1 < m < 71.4
    b += [f'<circle cx="{X(m):.1f}" cy="{y+16}" r="19" fill="#fffdf7" opacity="{.95 if inside else 0}"/>', paw(X(m), y+17, .9), text(X(m), y+72, str(k), 17, RED if inside else INK), line(X(m), y+42, X(m), y+54, RED if inside else INK, 2)]
    if k < 288: b.append(f'<path d="M{X(m)+6:.1f} {y-8} Q{X(m+.125):.1f} {y-46} {X(m+.25)-6:.1f} {y-8}" fill="none" stroke="{RED if k == 284 else BLUE}" stroke-width="2.6"/>')
b += [line(X(71.10), y+92, X(71.40), y+92, INK, 3), line(X(71.10), y+85, X(71.10), y+99, INK, 3), line(X(71.40), y+85, X(71.40), y+99, INK, 3), text(X(71.25), y+118, '30 cm', 15), text(X(70.625), y-40, '25 cm', 15, BLUE)]
b.append(cat(X(71.0)-14, y-6, .7, look=1))
save('3-tar.svg', 760, 252, b, 'A piece of the rope with a black patch that is 30 cm long. The steps of the cat are 25 cm long and have the numbers 282 to 288. Step 285 comes down in the patch')

# ---- 4: a strip that can hide and a strip that cannot
b = []
for row, (strip, ok) in enumerate(((62, True), (108, False))):
    y = 70+130*row
    b += [line(30, y, 730, y, INK, 2.4)] + [f'<circle cx="{40+86*k}" cy="{y}" r="6" fill="{BLUE}"/>' for k in range(9)]
    b += [f'<path d="M{40+86*k} {y-8} l43 -34 l43 34" fill="none" stroke="{IRON}" stroke-width="2"/>' for k in range(8)]
    x0 = 40+86*4+12 if ok else 40+86*4-11
    b += [f'<rect x="{x0}" y="{y-11}" width="{strip}" height="22" fill="{GOLD}" opacity=".75" stroke="{INK}"/>', text(x0+strip/2, y+38, '✓' if ok else '✗', 26, GREEN if ok else RED)]
    b += [f'<circle cx="{40+86*k}" cy="{y}" r="7" fill="{RED}"/>' for k in range(9) if not ok and x0 <= 40+86*k <= x0+strip]
save('4-hide.svg', 760, 250, b, 'Two lines with equal steps of a pair of compasses. On the upper line a short strip lies between two points. On the lower line a strip is longer than a step, and points lie in it')

# ---- the still picture of the play
b = [rope(16, 110, 388, 28), tar(222, 110, 74, 28)] + [paw(28+52*k, 124, .75) for k in range(0, 8) if k not in (4, 5)] + [f'<path d="M{28+52*k+5} 102 Q{28+52*k+26} 76 {28+52*(k+1)-5} 102" fill="none" stroke="{BLUE}" stroke-width="2.4"/>' for k in range(3)]
b += [cat(180, 106, .8, look=1), text(260, 82, '?', 34, RED)]
save('play-still.svg', 420, 190, b, 'A cat walks on a rope in equal steps, and in front of the cat lies a black patch of tar')
