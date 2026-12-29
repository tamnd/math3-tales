"""The pictures of N1 2.6: the pool with two gates, a debt in days and pairs of days, and the four rows of the book."""
from math import cos, pi, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, line, save, text

LAMP, NIGHT, DEEP, STONE, SNOW = '#f2b632', '#34405c', '#2b3b58', '#b9b6ad', '#e9edf2'


def lamp(x, y, s=1.0):
    """A lamp on a rope; (x, y) is the middle of its light."""
    return (''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*s:.1f}" fill="{LAMP}" opacity="{o}"/>' for r, o in ((26, .13), (17, .22)))
            + f'<rect x="{x-5*s:.1f}" y="{y-7*s:.1f}" width="{10*s:.1f}" height="{14*s:.1f}" rx="{3*s:.1f}" fill="{LAMP}" stroke="{INK}" stroke-width="{1.3*s:.1f}"/>'
            f'<path d="M{x-6*s:.1f} {y-7*s:.1f} L{x:.1f} {y-13*s:.1f} L{x+6*s:.1f} {y-7*s:.1f} Z" fill="{INK}"/>')


# 1: the pool from above, the boat below, the two gates at the top
W, H = 640, 470


def mark(m):
    return 180+m*170


body = [f'<rect width="{W}" height="{H}" fill="{DEEP}"/>', f'<path d="M0 0 H84 C96 120 60 260 96 {H} H0 Z" fill="{SNOW}"/>', f'<path d="M560 0 H{W} V{H} H590 C560 330 600 200 560 0 Z" fill="{SNOW}"/>']
body += [f'<rect x="84" y="0" width="60" height="46" fill="{STONE}" stroke="{INK}" stroke-width="1.6"/>', f'<rect x="222" y="0" width="86" height="120" fill="{STONE}" stroke="{INK}" stroke-width="1.6"/>', f'<rect x="392" y="0" width="170" height="60" fill="{STONE}" stroke="{INK}" stroke-width="1.6"/>']
body += [f'<path d="M150 {8+k*11} q9 -8 18 0 t18 0 t18 0 t14 0" fill="none" stroke="#dfe8f5" stroke-width="2.6"/>' for k in range(4)]
body += [f'<path d="M308 14 L350 34 L392 14" fill="none" stroke="{WOOD}" stroke-width="8"/>']
body += [f'<path d="M{x} {y} l{14*s} {-24*s} l{12*s} {9*s} l{12*s} {-14*s} l{16*s} {30*s} Z" fill="#23232b" stroke="{INK}"/>' for x, y, s in ((486, 222, 1), (520, 262, 1.2), (500, 172, .8), (536, 200, .8))]
rows = [n**(1/n) for n in range(1, 8)]
ys = [392-46*i for i in range(7)]
body += [line(96, y, 580, y, '#7f8fae', 1.4)+''.join(line(mark(m), y-4, mark(m), y+4, '#c9d3e6', 1.6) for m in (0, 1, 2)) for y in ys]
body += [line(mark(1), 440, mark(1), 60, '#c9d3e6', 1.4, 'stroke-dasharray="5 7"')]
body += [lamp(mark(m), y, 1.05) for m, y in zip(rows, ys, strict=True)]
body += [text(mark(m), 414, str(m), 17, '#e9edf2') for m in (0, 1, 2)]
body += [f'<path d="M{mark(1)-15} 462 V436 Q{mark(1)} 408 {mark(1)+15} 436 V462 Z" fill="{RED}" stroke="{PAPER}" stroke-width="1.6"/>']
save('1-pool.svg', W, H, body, 'A pool from above with a weir on the left and a lock on the right, and seven lamps that go away from the lock and turn back to it')

# 2: the debt after three days as blocks, and ten days with a line for each pair
W, H = 640, 300
u, x, h = 150, 26, .42                                                       # drawn for a daily part of 0.42
body = [f'<rect x="{x}" y="{228-u}" width="{u*.62:.1f}" height="{u}" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/>', text(x+u*.31, 160, '1', 24)]
x += u*.62+14
for _ in range(3):
    body += [f'<rect x="{x:.1f}" y="{228-u*h:.1f}" width="{u*.3:.1f}" height="{u*h:.1f}" fill="{BLUE}" opacity=".75" stroke="{INK}" stroke-width="1.2"/>', text(x+u*.15, 202, 'h', 19, PAPER)]
    x += u*.3+5
x += 9
for _ in range(3):
    body += [f'<rect x="{x:.1f}" y="{228-u*h*h:.1f}" width="{u*.2:.1f}" height="{u*h*h:.1f}" fill="{GREEN}" stroke="{INK}" stroke-width="1.2"/>', text(x+u*.1, 219, 'h²', 13, PAPER)]
    x += u*.2+5
x += 6
body += [f'<rect x="{x:.1f}" y="{228-u*h**3:.1f}" width="14" height="{u*h**3:.1f}" fill="{RED}" stroke="{INK}" stroke-width="1.2"/>', text(x+8, 208, 'h³', 13, RED), line(20, 228, x+22, 228, INK, 2)]
body += [text(26+u*.31, 256, '1', 17), text(26+u*.62+14+74, 256, '3 h', 17, BLUE), text(26+u*.62+14+165+45, 256, '3 h²', 17, GREEN), text(x+8, 256, 'h³', 17, RED)]
cx, cy, r = 530, 148, 88
dots = [(cx+r*cos(2*pi*i/10-pi/2), cy+r*sin(2*pi*i/10-pi/2)) for i in range(10)]
body += [line(*(round(v, 1) for v in (*dots[i], *dots[j])), GREEN, 1.1) for i in range(10) for j in range(i)]+[f'<circle cx="{a:.1f}" cy="{b:.1f}" r="8" fill="{BLUE}" stroke="{INK}" stroke-width="1.4"/>' for a, b in dots]
body += [text(cx, 284, '45', 20, GREEN)]
save('2-pairs.svg', W, H, body, 'A large block for one crown, three blocks h, three small blocks h squared and a tiny one h cubed; ten points with a line for each pair')

# 3: the four rows
W, H = 640, 400
X0, DX, N = 44, 29, 20


def yy(m):
    return 360-m*105


f = [(lambda n: .5**n, BLUE, 1), (lambda n: 100**(1/n), RED, 2), (lambda n: n**(1/n), INK, 3), (lambda n: n*n/2**n, GREEN, 4)]
body = [f'<rect x="{X0}" y="{yy(1.1):.1f}" width="{DX*N+8}" height="{yy(.9)-yy(1.1):.1f}" fill="{LAMP}" opacity=".35"/>', f'<rect x="{X0}" y="{yy(.1):.1f}" width="{DX*N+8}" height="{yy(-.1)-yy(.1):.1f}" fill="{BLUE}" opacity=".2"/>']
body += [line(X0, yy(m), X0+DX*N+8, yy(m), SOFT, 1.2)+text(X0-10, yy(m)+5, str(m), 14, INK, 'end') for m in (0, 1, 2, 3)]
for g, c, k in f:
    pts = [(X0+DX*n, yy(g(n))) for n in range(1, N+1) if g(n) < 3.3]
    body += ['<polyline points="'+' '.join(f'{a:.1f},{b:.1f}' for a, b in pts)+f'" fill="none" stroke="{c}" stroke-width="1.6"/>']+[f'<circle cx="{a:.1f}" cy="{b:.1f}" r="4.6" fill="{c}"/>' for a, b in pts]
    if k == 2:
        body += [line(pts[0][0], pts[0][1], pts[0][0]-13, 4, c, 1.6, 'stroke-dasharray="4 4"')]
body += [f'<circle cx="{a}" cy="{b:.1f}" r="12" fill="{PAPER}" stroke="{c}" stroke-width="1.8"/>'+text(a, b+5.5, s, 15, c) for a, b, s, c in ((X0+DX*2-2, yy(.25)+24, '1', BLUE), (X0+DX*5+24, yy(2.6), '2', RED), (X0+DX*7, yy(1.32)-24, '3', INK), (X0+DX*7+20, yy(.38)-20, '4', GREEN))]
body += [text(X0+DX*n, 390, str(n), 13) for n in (1, 3, 5, 10, 15, 20)]
save('3-four.svg', W, H, body, 'Four rows of points: two of them end in a strip at 1 and two of them in a strip at 0')

# the play on paper
W, H = 620, 210
body, x = [], 30
for w, c in ((52, GOLD), (52, BLUE), (23, GREEN), (8, RED)):
    body.append(f'<rect x="{x}" y="40" width="{w*2.9:.0f}" height="46" fill="{c}" stroke="{INK}" stroke-width="1.6"/>')
    x += w*2.9
body += [line(548, 26, 548, 102, INK, 2.4, 'stroke-dasharray="6 5"')]
body += [line(40, 160, 580, 160, INK, 2)]+[line(40+54*i, 153, 40+54*i, 167, INK, 1.4) for i in range(11)]+[f'<circle cx="{40+54*i}" cy="160" r="9" fill="{BLUE}" stroke="{INK}"/>' for i in range(10)]
body += [f'<path d="M{40+54*i} 150 Q{40+54*(i+j)/2} {150-14*(j-i)} {40+54*j} 150" fill="none" stroke="{GREEN}" stroke-width="1.6"/>' for i, j in ((0, 1), (0, 2), (1, 2))]
save('play-still.svg', W, H, body, 'A bar in four colours that has to reach a line, and ten days with bows between them')
