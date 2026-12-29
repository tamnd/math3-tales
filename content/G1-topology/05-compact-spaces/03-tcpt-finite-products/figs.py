"""The pictures of G1 5.3: the gallery full of rugs, the endless pole, the narrowest card, worlds laid across each other."""
from math import cos, pi, sin

from kit import *

STONE = '#e7e3d8'

def poly(pts, c, o=1.0, extra=''): return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{c}" opacity="{o}" {extra}/>'
def star(x, y, r, c, o=1.0): return poly([(x+(r if i % 2 else r*.5)*sin(pi*i/5), y+(r if i % 2 else r*.5)*cos(pi*i/5)) for i in range(10)], c, o)
def disc(x, y, r, c, o=1.0): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" opacity="{o}"/>'
def puddle(x, y, a, b, c, o=1.0): return f'<path d="M{x-a} {y} C{x-a} {y-b*1.3} {x-a*.2} {y-b*.6} {x+a*.3} {y-b} C{x+a*1.3} {y-b*1.2} {x+a*1.1} {y+b*.3} {x+a*.6} {y+b*.8} C{x} {y+b*1.4} {x-a} {y+b} {x-a} {y} Z" fill="{c}" opacity="{o}"/>'
def catrug(x, y, c, o=1.0):
    return (f'<g transform="translate({x} {y})" fill="{c}" opacity="{o}"><ellipse rx="46" ry="26"/><circle cx="-46" cy="-20" r="20"/><path d="M-64 -30 L-62 -52 L-48 -38 Z M-44 -39 L-32 -51 L-29 -29 Z"/>'
            f'<path d="M40 -8 C66 -14 50 -48 66 -56" stroke="{c}" stroke-width="11" fill="none" stroke-linecap="round"/></g>')
def pole(x, y1, y2, c=WOOD, w=8): return line(x, y1, x, y2, INK, w+2)+line(x, y1, x, y2, c, w)
def clack(x, y, s=1.0): return ''.join(line(x+s*9*cos(a), y+s*9*sin(a), x+s*19*cos(a), y+s*19*sin(a), RED, 2.6) for a in (-.9, -.3, .3, .9))

# 1. the gallery from above, with the pole on four rugs
L, T, S = 40, 26, 280
rugs = [disc(L+S*i/5, T+S*j/5, 40, [GOLD, SOFT, GREEN, SOFT, BLUE][(i+2*j) % 5], .3) for i in range(6) for j in range(6)]
rugs += [star(255, 90, 50, GOLD, .4), disc(300, 210, 48, BLUE, .28), puddle(205, 250, 52, 36, GREEN, .35), f'<rect x="150" y="40" width="80" height="66" fill="{RED}" opacity=".25"/>', disc(180, 170, 46, GOLD, .35),
        '<rect x="262" y="130" width="52" height="48" fill="#7c3aed" opacity=".25"/>', star(290, 278, 44, RED, .25), disc(228, 40, 38, GREEN, .3), catrug(243, 160, '#8a5a3c', .5)]
under = [disc(76, 62, 52, RED, .75), puddle(82, 138, 48, 42, GOLD, .85), star(84, 212, 62, BLUE, .7), f'<rect x="30" y="232" width="86" height="80" fill="{GREEN}" opacity=".7"/>']
b = [f'<clipPath id="fl"><rect x="{L}" y="{T}" width="{S}" height="{S}"/></clipPath>', f'<rect x="{L}" y="{T}" width="{S}" height="{S}" fill="{STONE}"/>', f'<g clip-path="url(#fl)">{"".join(rugs+under)}</g>',
     f'<rect x="{L}" y="{T}" width="{S}" height="{S}" fill="none" stroke="{INK}" stroke-width="5"/>', pole(72, T+5, T+S-5),
     line(L, T+S+18, L+S, T+S+18, RED, 4), line(L-20, T, L-20, T+S, BLUE, 4)]
for x, y in ((L, T+S+18), (L+S, T+S+18), (L-20, T), (L-20, T+S)): b.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{GOLD}" stroke="{INK}" stroke-width="1.5"/>')
b += [person('oliver', 420, 312, 1.12, -1, 40), person('alice', 510, 312, 1.12, -1, 20), person('abel', 640, 312, 1.2, -1), cat(716, 312, .8, INK, -1), arrow(92, T+S/2-4, 136, T+S/2-4, INK, 3, 11)]
save('1-gallery.svg', 760, 336, b, 'A square floor full of rugs of many shapes, seen from above; a pole lies at the left on four of them. Oliver, Alice, Professor Abel and a black cat stand beside it')

# 2. the runner that gets narrower for ever
C, G = 200, 316; half = lambda y: min(150, 3000/(G-y+1e-9)) if y < G else 150
ys = [12+2*i for i in range(153)]
b = [f'<rect x="50" y="0" width="300" height="{G}" fill="{STONE}"/>', poly([(C-half(y), y) for y in ys]+[(C-150, G), (C+150, G)]+[(C+half(y), y) for y in reversed(ys)], RED, .5), line(50, 0, 50, G, INK, 5), line(350, 0, 350, G, INK, 5), line(48, G, 352, G, INK, 5)]
out = G-3000/20
b += [pole(C, 12, G-6), line(C+20, 12, C+20, G-6, INK, 3, 'stroke-dasharray="7 5"'), f'<circle cx="{C+20}" cy="{out}" r="5.5" fill="{RED}" stroke="{INK}" stroke-width="1.5"/>', clack(C+24, out, 1.1), arrow(C+3, G-30, C+22, G-30, INK, 2.6, 9)]
b += [person('oliver', 470, 306, 1.12, -1, 30), person('alice', 400, 306, 1.12, -1, -10), person('abel', 648, 306, 1.2, -1)]
b += [f'<g transform="translate(560 306)"><ellipse cx="0" cy="-15" rx="21" ry="15" fill="{BLUE}"/><path d="M19 -18 C32 -20 28 -32 38 -34" stroke="{BLUE}" stroke-width="6" fill="none"/><path d="M-19 -22 C-36 -26 -34 -4 -17 -8" stroke="{BLUE}" stroke-width="4" fill="none"/><path d="M-9 -29 h18 M0 -31 v-5" stroke="{INK}" stroke-width="3"/>'
      f'<path d="M-4 -44 c-6 -8 6 -10 0 -20 M8 -44 c-6 -8 6 -10 0 -20" stroke="{SOFT}" stroke-width="2.4" fill="none"/></g>']
save('2-unfinished.svg', 760, 330, b, 'A gallery without a north wall: a red runner gets narrower and narrower round an endless pole, and the pushed pole, drawn with dashes, leaves the runner in the distance. Alice, Oliver and Professor Abel wait with a teapot')

# 3. cards on the pole; the narrowest one decides, and on the endless pole there is none
def card(x, l, r, y, h, hot=False): return f'<rect x="{x-l}" y="{y}" width="{l+r}" height="{h}" fill="#fffdf7" fill-opacity=".72" stroke="{RED if hot else INK}" stroke-width="{3 if hot else 1.7}"/>'
P = 190; b = [f'<rect x="60" y="16" width="260" height="260" fill="{STONE}"/>', disc(180, 60, 66, RED, .5), puddle(196, 124, 84, 62, GOLD, .7), star(196, 190, 78, BLUE, .5), f'<rect x="128" y="206" width="112" height="70" fill="{GREEN}" opacity=".55"/>',
              f'<rect x="{P-17}" y="16" width="34" height="260" fill="{RED}" opacity=".2"/>']
cards = [(34, 34, 18, 70), (38, 46, 82, 52), (17, 17, 120, 62), (30, 34, 168, 56), (52, 42, 212, 62)]
b += [card(P, l, r, y, h, l == 17) for l, r, y, h in cards]
b += [line(P-17, 16, P-17, 300, RED, 1.8, 'stroke-dasharray="4 4"'), line(P+17, 16, P+17, 300, RED, 1.8, 'stroke-dasharray="4 4"'), pole(P, 14, 278, WOOD, 6), line(60, 300, 320, 300, INK, 4), line(P-17, 300, P+17, 300, RED, 9)]
b += [f'<circle cx="{x}" cy="300" r="6" fill="{GOLD}" stroke="{INK}" stroke-width="1.5"/>' for x in (60, 320)]
Q, H = 560, 300; h2 = lambda y: min(140, 2600/(H-y+1e-9))
ys = [2*i for i in range(145)]
b += [f'<rect x="420" y="0" width="280" height="{H}" fill="{STONE}"/>', poly([(Q-h2(y), y) for y in ys]+[(Q-140, H), (Q+140, H)]+[(Q+h2(y), y) for y in reversed(ys)], RED, .45)]
y = 296.0
for i in range(9):
    h = 24+5*i; top = y-h
    if top < 2: break
    w = h2(top)*.96; b.append(card(Q, w, w, top, h+5)); y = top
b += [pole(Q, 2, H-4, WOOD, 6), line(420, H, 700, H, INK, 5)]
save('3-cards.svg', 760, 316, b, 'Left: five cards on a pole of finite length, each inside a rug, and a red strip as wide as the narrowest card. Right: on an endless pole the cards get narrower at each step')

# 4. worlds laid across each other
def tie(s, x, y): return text(x, y, s, 26, INK, 'middle')
def string(x, y, up=False, n=60):
    a, c = ((x, y-n/2), (x, y+n/2)) if up else ((x-n/2, y), (x+n/2, y))
    return line(*a, *c, BLUE if up else RED, 4)+''.join(f'<circle cx="{p}" cy="{q}" r="5" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/>' for p, q in (a, c))
def ring(x, y, r=26, ry=None, c=RED): return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{ry or r}" fill="none" stroke="{c}" stroke-width="4.5"/>'
b = []
def row(x, y, first, second, third): b.extend([first(x+46, y), tie('×', x+100, y+9), second(x+144, y), tie('=', x+194, y+9), third(x+276, y)])
sheet = lambda x, y: f'<rect x="{x-42}" y="{y-42}" width="84" height="84" fill="{GOLD}" fill-opacity=".45" stroke="{INK}" stroke-width="2.4"/>'+''.join(line(x-42+14*i, y-42, x-42+14*i, y+42, BLUE, 1, 'opacity=".5"')+line(x-42, y-42+14*i, x+42, y-42+14*i, RED, 1, 'opacity=".5"') for i in range(1, 6))
def tube(x, y):
    g = f'<path d="M{x-40} {y-34} V{y+34} A40 13 0 0 0 {x+40} {y+34} V{y-34} Z" fill="{GOLD}" fill-opacity=".5" stroke="{INK}" stroke-width="2.4"/><ellipse cx="{x}" cy="{y-34}" rx="40" ry="13" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'
    return g+f'<path d="M{x-40} {y} A40 13 0 0 0 {x+40} {y}" fill="none" stroke="{RED}" stroke-width="2.6"/>'+line(x-12, y-22, x-12, y+46, BLUE, 2.6)
def torus(x, y):
    return (f'<ellipse cx="{x}" cy="{y}" rx="62" ry="40" fill="{GOLD}" fill-opacity=".5" stroke="{INK}" stroke-width="2.4"/><path d="M{x-27} {y-3} Q{x} {y+17} {x+27} {y-3}" fill="none" stroke="{INK}" stroke-width="2.4"/><path d="M{x-20} {y+2} Q{x} {y-13} {x+20} {y+2}" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'
            f'<ellipse cx="{x}" cy="{y+2}" rx="45" ry="25" fill="none" stroke="{RED}" stroke-width="2.6"/><path d="M{x} {y+7} C{x-13} {y+14} {x-13} {y+34} {x} {y+40}" fill="none" stroke="{BLUE}" stroke-width="2.6"/>')
def block(x, y):
    f = f'stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"'; a, d = 58, 22
    return (f'<rect x="{x-40}" y="{y-20}" width="{a}" height="{a}" fill="{GOLD}" fill-opacity=".5" {f}/><path d="M{x-40} {y-20} l{d} -{d} h{a} l-{d} {d} Z" fill="{GOLD}" fill-opacity=".3" {f}/><path d="M{x+18} {y-20} l{d} -{d} v{a} l-{d} {d} Z" fill="{GOLD}" fill-opacity=".7" {f}/>')
small = lambda x, y: f'<rect x="{x-28}" y="{y-28}" width="56" height="56" fill="{GOLD}" fill-opacity=".45" stroke="{INK}" stroke-width="2.4"/>'
row(10, 66, string, lambda x, y: string(x, y, True), sheet)
row(390, 66, ring, lambda x, y: string(x, y, True), tube)
row(10, 190, ring, lambda x, y: ring(x, y, 22, None, BLUE), torus)
row(390, 190, small, lambda x, y: string(x, y, True), block)
save('4-across.svg', 760, 250, b, 'Four sums in pictures: string times string is a sheet, ring times string is a tube, ring times ring is a torus, sheet times string is a block')

# the still picture of the play: two strips are done, with two rugs and three rugs
X0, Y0, A = 250, 18, 250; w2, w3 = .1658, .2494
b = [f'<clipPath id="pl"><rect x="{X0}" y="{Y0}" width="{A}" height="{A}"/></clipPath>', f'<rect x="{X0}" y="{Y0}" width="{A}" height="{A}" fill="{STONE}"/>']
g = []
for x, n, c in ((.16, 2, GREEN), (.56, 3, BLUE)): g += [disc(X0+A*x, Y0+A*(i+.5)/n, 75, c, .33) for i in range(n)]
b += [f'<g clip-path="url(#pl)">{"".join(g)}</g>']
for x, w, c in ((.16, w2, GREEN), (.56, w3, BLUE)): b += [f'<rect x="{X0+A*(x-w):.1f}" y="{Y0}" width="{2*w*A:.1f}" height="{A}" fill="none" stroke="{c}" stroke-width="2" stroke-dasharray="6 4"/>', pole(X0+A*x, Y0+2, Y0+A-2, WOOD, 5)]
b.append(f'<rect x="{X0}" y="{Y0}" width="{A}" height="{A}" fill="none" stroke="{INK}" stroke-width="4"/>')
save('play-still.svg', 760, 286, b, 'A square floor with two poles; the left one lies on two round rugs and the right one on three, and dashed lines show the strips')
