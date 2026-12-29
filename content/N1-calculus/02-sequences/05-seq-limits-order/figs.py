"""The pictures of N1 2.5: the hut at the beam, two rows that close in on a third one, and three ways of a dark boat."""
from math import cos, sin

from kit import BLUE, GREEN, INK, PAPER, RED, SOFT, WOOD, line, person, save, text

LAMP, NIGHT, DEEP, SNOW = '#f2b632', '#34405c', '#22304a', '#e9edf2'
SEEN = [26, 15, 22.5, 17.5]


def left(n):
    return 20-12/n


def right(n):
    return 20+9/n


def lamp(x, y, s=1.0):
    """A lamp on a rope; (x, y) is the middle of its light."""
    return (''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*s:.1f}" fill="{LAMP}" opacity="{o}"/>' for r, o in ((26, .13), (17, .22)))
            + f'<rect x="{x-5*s:.1f}" y="{y-7*s:.1f}" width="{10*s:.1f}" height="{14*s:.1f}" rx="{3*s:.1f}" fill="{LAMP}" stroke="{INK}" stroke-width="{1.3*s:.1f}"/>'
            f'<path d="M{x-6*s:.1f} {y-7*s:.1f} L{x:.1f} {y-13*s:.1f} L{x+6*s:.1f} {y-7*s:.1f} Z" fill="{INK}"/>')


def path(pts, c, w, extra=''):
    return '<polyline points="'+' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)+f'" fill="none" stroke="{c}" stroke-width="{w}" {extra}/>'


# 1: the hut on the bank, the beam with its gap, and two small lights far away
W, H = 640, 380
body = [f'<rect width="{W}" height="{H}" fill="{NIGHT}"/>', f'<path d="M0 120 C120 96 220 112 330 104 C450 96 560 116 {W} 102 V190 H0 Z" fill="#4a5674"/>', f'<path d="M345 128 H470 L{W} 232 V{H} H120 Z" fill="{DEEP}"/>']
body += [f'<path d="M0 150 C110 140 250 140 345 128 L236 282 L120 {H} H0 Z" fill="{SNOW}"/>', f'<path d="M470 128 C530 134 590 130 {W} 134 V232 Z" fill="{SNOW}"/>']
body += [path([(400-60*k+i*18, 150+k*26+(3 if i % 2 else 0)) for i in range(4+3*k)], '#5d7193', 1.6) for k in range(3)]
body += [lamp(376, 142, .62), lamp(438, 142, .62)]
logs = [236+34*i for i in range(12)]
body += [f'<rect x="{x}" y="268" width="31" height="17" rx="6" fill="#8b6a45" stroke="{INK}" stroke-width="1.6"/><circle cx="{x+4}" cy="276" r="2" fill="{PAPER}"/>' for i, x in enumerate(logs) if i not in (2, 3)]
body += [f'<path d="M{304+i*17} 300 q8 -7 16 0" fill="none" stroke="#9fb3cf" stroke-width="2"/>' for i in range(4)]+[f'<path d="M{250+i*46} {318+(i % 3)*14} q9 -8 18 0 t18 0" fill="none" stroke="#9fb3cf" stroke-width="2"/>' for i in range(8)]
body += [f'<rect x="28" y="140" width="96" height="160" fill="#7a5c3e" stroke="{INK}" stroke-width="2"/>']+[line(28, 140+i*20, 124, 140+i*20, '#5d452e', 1.2) for i in range(1, 8)]
body += [f'<path d="M14 144 L76 88 L140 144 Z" fill="{SNOW}" stroke="{INK}" stroke-width="2"/>', f'<rect x="52" y="190" width="48" height="110" fill="#2b2a33" stroke="{INK}" stroke-width="1.6"/>']
body += [line(124, 156, 172, 156, WOOD, 5), f'<path d="M150 176 C152 160 168 160 170 176 L174 184 H146 Z" fill="#c99a3a" stroke="{INK}" stroke-width="1.6"/>', f'<circle cx="160" cy="188" r="4" fill="{INK}"/>', line(160, 190, 166, 236, INK, 1.8)]
body += [person('oliver', 142, 330, 1.0, 1, 50)]
body += [line(212, 330, 212, 268, WOOD, 7), f'<circle cx="212" cy="270" r="20" fill="none" stroke="{INK}" stroke-width="4"/>', line(212, 270, 228, 254, INK, 4), line(228, 254, 240, 254, WOOD, 6), line(228, 280, 246, 277, INK, 2.4)]
save('1-hut.svg', W, H, body, 'A boy at night before a hut with a bell and a crank, a floating beam with a gap, and two small lights far away with darkness between them')

# 2: the two rows, the grey between them, and the four marks of the dark boat
W, H, N = 640, 380, 40
X0, DX = 46, 14.4


def yy(m):
    return 20+(30-m)*13.5


body = [line(X0, yy(m), X0+DX*N+8, yy(m), SOFT, 1)+text(X0-8, yy(m)+5, str(m), 13, INK, 'end') for m in range(8, 31, 4)]
lo, hi = [(X0+DX*n, yy(left(n))) for n in range(1, N+1)], [(X0+DX*n, yy(right(n))) for n in range(1, N+1)]
body.append('<polygon points="'+' '.join(f'{x:.1f},{y:.1f}' for x, y in lo+hi[::-1])+f'" fill="{INK}" opacity=".16"/>')
body += [f'<rect x="{X0}" y="{yy(20.5):.1f}" width="{DX*N+8}" height="{yy(19.5)-yy(20.5):.1f}" fill="{GREEN}" opacity=".32"/>', path(lo, RED, 1, 'opacity=".6"'), path(hi, BLUE, 1, 'opacity=".6"')]
body += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.6" fill="{c}"/>' for c, pts in ((RED, lo), (BLUE, hi)) for x, y in pts]
sp = [(X0+DX*n, yy(m)) for n, m in enumerate(SEEN, 1)]
body += [path(sp, '#a87a10', 1.4)]+[f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{LAMP}" stroke="{INK}" stroke-width="1.6"/>' for x, y in sp]
x, y = sp[-1]
body += [line(x, y, x+14, y-14, '#a87a10', 1.4, 'stroke-dasharray="3 3"'), text(x+30, y-22, '?', 24)]
x = X0+DX*24.5
body += [line(x, yy(28), x, yy(9), INK, 2)]+[text(X0+DX*n, 350, str(n), 13) for n in (1, 4, 10, 15, 20, 25, 30, 35, 40)]
save('2-squeeze.svg', W, H, body, 'A lower row and an upper row that close in on 20, with grey between them, and four marks of a third row before a question mark')

# 3: three ways through the same grey
W, H = 640, 384
ways = [lambda n: abs(sin(2.1*n)), lambda n: .5+.46*cos(n/4), lambda n: .06 if n % 2 else .94]
body = []
for k, w in enumerate(ways):
    def y3(m, k=k):
        return 62+124*k-(m-20)*5.2
    lo, hi = [(20+13.4*n, y3(left(n))) for n in range(1, 43)], [(20+13.4*n, y3(right(n))) for n in range(1, 43)]
    pts = [(20+13.4*n, y3(SEEN[n-1] if n < 5 else left(n)+(right(n)-left(n))*w(n))) for n in range(1, 43)]
    body += ['<polygon points="'+' '.join(f'{x:.1f},{y:.1f}' for x, y in lo+hi[::-1])+f'" fill="{INK}" opacity=".14"/>', path(lo, RED, 1.6), path(hi, BLUE, 1.6), path(pts, INK, 2.2)]
    body += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.6" fill="{LAMP}" stroke="{INK}" stroke-width="1.3"/>' for x, y in pts[:4]]
    body += [f'<rect x="596" y="{y3(20)+a:.1f}" width="14" height="{b}" rx="3" fill="#8b6a45" stroke="{INK}" stroke-width="1.4"/>' for a, b in ((-46, 34), (12, 34))]+[f'<path d="M588 {y3(20)-6:.1f} l10 6 l-10 6" fill="none" stroke="{GREEN}" stroke-width="3"/>']
save('3-ways.svg', W, H, body, 'Three pictures with the same two sides, and three different black lines between them that all reach the same gap')

# the play on paper
W, H = 620, 200
body = [line(40, 140, 580, 140, INK, 2)]+[line(40+27*i, 140, 40+27*i, 154 if i % 2 == 0 else 148, INK, 1.2) for i in range(21)]
xa, xb, xm = 40+27*6, 40+27*13, 40+27*11
body += [f'<rect x="{xa}" y="60" width="{xb-xa}" height="80" fill="{INK}" opacity=".12"/>', f'<circle cx="{xm}" cy="112" r="15" fill="#5b5b66" stroke="{INK}" stroke-width="2"/>'+''.join(f'<circle cx="{xm+a}" cy="{112+b}" r="1.9" fill="{PAPER}"/>' for a in (-4, 4) for b in (-4, 4))]
body += [f'<circle cx="{x}" cy="112" r="20" fill="{c}" stroke="{INK}" stroke-width="1.6"/>' for x, c in ((xa, RED), (xb, BLUE))]
body += [line(xa, 40, xa+66, 40, RED, 3), f'<path d="M{xa+66} 33 l12 7 l-12 7 Z" fill="{RED}"/>', line(xb, 40, xb-56, 40, BLUE, 3), f'<path d="M{xb-56} 33 l-12 7 l12 7 Z" fill="{BLUE}"/>']
save('play-still.svg', W, H, body, 'Two coins on a ruler that move towards each other, and a button between them')
