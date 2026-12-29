"""The pictures of T1 1.5. The guests and the pieces of bread are computed as in sums.py."""
from math import cos, pi, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

WALL, FLOOR, CRUMB = '#efe6d2', '#b9a88a', '#e8c98a'
KARR = ('boris', dict(coat='#6a5136', hair='#8a7a66'))
GRUN = ('clara', dict(coat='#3f6b6b', hair='#5a4030', h=136))


def guests(n, k=2):
    return [x for x in range(n) if (x**k-1) % n == 0]


def prime(n):
    return all(n % d for d in range(2, n))


def belt(x, y, s=1.0):
    g = line(x-23*s, y-66*s, x+23*s, y-66*s, '#d9c08a', 5*s)
    return g+''.join(f'<circle cx="{x+(i-5)*4.3*s:.1f}" cy="{y-66*s:.1f}" r="{2.7*s:.1f}" fill="#f3e3b8" stroke="{INK}" stroke-width=".8"/>' for i in range(11))


def bread(x, y, c, fill=CRUMB, edge='#9a7147'):
    return f'<rect x="{x+1.5:.1f}" y="{y+1.5:.1f}" width="{c-3}" height="{c-3}" rx="4" fill="{fill}" stroke="{edge}" stroke-width="1.8"/>'


# ---- 1: five times five without one is four times six
c, x0, y0 = 38, 54, 54
b = [text(x0+2.5*c, y0-14, 5, 24, INK, 'middle', 'font-weight="700"'), text(x0-20, y0+2.5*c+8, 5, 24, INK, 'middle', 'font-weight="700"')]
b += [bread(x0+i*c, y0+j*c, c, '#f3dfb4' if j < 4 else '#f0b58f') for j in range(5) for i in range(5) if (i, j) != (4, 4)]
b += [f'<rect x="{x0+4*c+2}" y="{y0+4*c+2}" width="{c-4}" height="{c-4}" rx="4" fill="none" stroke="{RED}" stroke-width="2.4" stroke-dasharray="5 4"/>', text(x0+4.5*c, y0+4.5*c+8, '−1', 20, RED, 'middle', 'font-weight="700"')]
b += [arrow(x0+5*c+30, y0+2.5*c, x0+5*c+92, y0+2.5*c, BLUE, 4, 16)]
x1, y1 = x0+5*c+146, y0+c/2
b += [bread(x1+i*c, y1+j*c, c, '#f3dfb4' if i < 5 else '#f0b58f') for j in range(4) for i in range(6)]
b += [text(x1+3*c, y1-14, 6, 24, GREEN, 'middle', 'font-weight="700"'), text(x1-20, y1+2*c+8, 4, 24, GREEN, 'middle', 'font-weight="700"')]
b += [f'<path d="M{x0+2*c} {y0+5*c+10} C{x0+3*c} {y0+5*c+52} {x1+6*c} {y0+5*c+56} {x1+5.5*c} {y1+4*c+14}" fill="none" stroke="#b0643a" stroke-width="2.6" stroke-dasharray="7 5"/>', f'<path d="M{x1+5.5*c-8} {y1+4*c+22} l8 -13 l8 13 Z" fill="#b0643a"/>']
save('1-bread.svg', 680, 312, b, 'Left, a square of five by five pieces of bread, of which the piece in the corner is missing; the short row of four is darker; an arrow leads to a rectangle with four rows of six, in which the four dark pieces stand at the side')

# ---- 2: how many guests at each table
b, X, base = [], lambda n: 42+(n-5)*36, 248  # noqa: E731
b += [line(24, base-8.5-27*k, 748, base-8.5-27*k, '#e2dcca', 1) for k in range(8)]
for n in range(5, 25):
    p, g = prime(n), guests(n)
    b += [f'<circle cx="{X(n)}" cy="{base+32}" r="15.5" fill="{"#f2b8a0" if p else PAPER}" stroke="{RED if p else INK}" stroke-width="{2.4 if p else 1.4}"/>', text(X(n), base+38, n, 17, RED if p else INK, 'middle', 'font-weight="700"')]
    b += [f'<rect x="{X(n)-15}" y="{base-21-27*k}" width="30" height="24" rx="6" fill="{"#f2b8a0" if p else "#cfe0ee"}" stroke="{RED if p else BLUE}" stroke-width="1.3"/>'+text(X(n), base-3.5-27*k, x, 15) for k, x in enumerate(g)]
b.append(line(20, base+6, 748, base+6, INK, 2))
save('2-tables.svg', 768, 306, b, 'A chart for the tables with 5 to 24 chairs; above each table stand its guests; the tables 5, 7, 11, 13, 17, 19 and 23 are red and have two guests, 8, 12, 15, 16, 20 and 21 have four, and 24 has eight')


# ---- 3: the chest
def spoon(x, y, n, s=1.0, a=0):
    g = f'<g transform="rotate({a} {x} {y})"><rect x="{x-6*s}" y="{y}" width="{12*s}" height="{58*s}" rx="{5*s}" fill="#d9b98a" stroke="{INK}" stroke-width="1.3"/><ellipse cx="{x}" cy="{y-13*s}" rx="{13*s}" ry="{18*s}" fill="#d9b98a" stroke="{INK}" stroke-width="1.3"/>'
    return g+text(x, y-7*s, n, 18*s, '#5a3a20', 'middle', 'font-weight="700"')+'</g>'


b = [f'<rect width="760" height="430" fill="{WALL}"/>', f'<rect y="370" width="760" height="60" fill="{FLOOR}"/>', line(0, 370, 760, 370, '#8d7f66', 2)]
b += [f'<rect x="34" y="40" width="130" height="118" rx="4" fill="#33405c" stroke="{WOOD}" stroke-width="8"/>', line(99, 40, 99, 158, WOOD, 5), '<circle cx="68" cy="74" r="13" fill="#f3e6b8"/>', '<circle cx="128" cy="120" r="2" fill="#fff"/>', '<circle cx="140" cy="66" r="2" fill="#fff"/>']
b += [person(GRUN, 664, 396, 1.16, -1, 20)]
b += [line(630, 330, 630, 402, WOOD, 14), line(590, 404, 670, 404, WOOD, 9), f'<ellipse cx="630" cy="318" rx="108" ry="20" fill="#f7efe0" stroke="{WOOD}" stroke-width="6"/>']
b += [f'<ellipse cx="{x}" cy="{y}" rx="23" ry="7" fill="#fff" stroke="#9aa7b0" stroke-width="2"/>' for x, y in ((572, 315), (630, 308), (688, 316), (630, 326))]
b += [person(KARR, 300, 392, 1.5, 1, None), belt(300, 392, 1.5)]
b += [f'<rect x="160" y="312" width="280" height="96" rx="6" fill="#7a5636" stroke="{INK}" stroke-width="2.6"/>', f'<rect x="152" y="300" width="296" height="22" rx="6" fill="#8f6642" stroke="{INK}" stroke-width="2.4"/>']
b += [f'<path d="M{x} {y} h{30*d} v11 h{-19*d} v20 h{-11*d} Z" fill="#6d6a62" stroke="{INK}" stroke-width="1.2"/>' for x, y, d in ((162, 324, 1), (438, 324, -1))]
b += [f'<path d="M{300+d*88-17} 300 h34 l2 88 h{16*d if d > 0 else 0} v18 H{300+d*88-19-(0 if d > 0 else 16)} v-18 h{0 if d > 0 else 16} Z" fill="#4a3a2a" stroke="{INK}" stroke-width="1.8"/>' for d in (-1, 1)]
b += [f'<rect x="237" y="342" width="126" height="54" rx="6" fill="#6d6a62" stroke="{INK}" stroke-width="1.8"/>']
for i, n in enumerate((0, 0, 0, 3)):
    x = 242+i*29.5
    b += [f'<rect x="{x}" y="348" width="26" height="42" rx="5" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/>', line(x+2, 357, x+24, 357, '#8a6a20', 1), line(x+2, 382, x+24, 382, '#8a6a20', 1), text(x+13, 377, n, 22, RED if i == 3 else INK, 'middle', 'font-weight="700"')]
b += ['<path d="M250 333 q6 -5 11 0 t11 0 t11 0 t11 0 t11 0 t11 0 t11 0 t11 0 t11 0" fill="none" stroke="#2d2013" stroke-width="1.8"/>']
b += [person('oliver', 482, 418, 1.12, -1, -14), cat(100, 412, .95), spoon(196, 262, 0, .72, 12)]
save('3-chest.svg', 760, 430, b, 'The dining room at night; Karrdom sits on a low chest with iron corners; between his boots are four brass wheels that show 0, 0, 0 and 3; Oliver reaches for the last wheel; Mistress Domgrun stands at the table with four plates')


# ---- the still picture of the play
def ring(cx, cy, r, n, w, on):
    b = [f'<circle cx="{cx}" cy="{cy}" r="{r*.62:.0f}" fill="#f7efe0" stroke="{WOOD}" stroke-width="6"/>']
    for i in range(n):
        a = 2*pi*i/n
        x, y = cx+r*sin(a), cy-r*cos(a)
        b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{w}" fill="{"#d5e6d3" if i in on else "#d9b98a"}" stroke="{"#2f6b3a" if i in on else INK}" stroke-width="{3 if i in on else 1.6}"/>', text(x, y+6, i, 18, INK, 'middle', 'font-weight="700"')]
    return b


b = ring(180, 132, 104, 8, 19, [1, 5])
b += [f'<circle cx="{x}" cy="132" r="17" fill="#fff" stroke="#9aa7b0" stroke-width="2.4"/><circle cx="{x}" cy="132" r="10" fill="none" stroke="{SOFT}"/>' for x in (156, 204)]
save('play-still.svg', 360, 264, b, 'A round table with two plates and eight chairs, 0 to 7; the chairs 1 and 5 are green')
