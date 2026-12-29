"""The pictures of F1 8.2. The rods and the stones come from sums.py."""
from kit import GOLD, INK, PAPER, RED, SOFT, WOOD, cat, line, person, save, text
from sums import HIDDEN, ROD, ROW, SEEN, pairs

NIGHT, ROCK, ROCK2, LIT, MOON = '#2f3a55', '#8b8793', '#6d6577', '#ffd36b', '#f6efcf'
GRASS, SKY, STONE, STONES, EARTH, EARTH2 = '#b9c49a', '#e6ebee', '#c3bfb4', ['#c9c5ba', '#bdb8ab', '#d2cec3', '#b4afa4'], '#a3835e', '#8a6c4a'
MASON = ('clara', dict(coat='#8a8f96', hair='#c9c6bd', h=128))
JEXVER = ('oliver', dict(h=142, coat='#b7a98a', hair='#d8c48a'))


def vernaxa(x, y, s=1.0, look=1, arm=None):
    g = person(('officer', dict(h=108, coat='#2f6b3e', hair='#8a4a2b')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M3 -74 Q9 -60 12 -52" fill="none" stroke="{PAPER}" stroke-width="1.4"/><rect x="9" y="-54" width="9" height="6" rx="2" fill="{GOLD}" stroke="{INK}" stroke-width=".7"/></g>'


def stone(x, y, w, h, c=STONE, sw=1.4): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2.5" fill="{c}" stroke="{INK}" stroke-width="{sw}"/>'


def wall(x, y, w, h, u, v, ragged=0):
    """A piece of wall with courses; ragged=1 breaks it off on the right, -1 on the left."""
    out = []
    for r in range(int(h/v)):
        a, b = x, x+w
        if ragged == 1: b -= r*u*.45
        if ragged == -1: a += r*u*.45
        k = a-(u/2 if r % 2 else 0)
        while k < b-2:
            m, n = max(a, k), min(b, k+u)
            if n-m > 3: out.append(stone(m, y-(r+1)*v, n-m, v, STONES[(r*3+int(k/u)) % 4], 1.1))
            k += u
    return ''.join(out)


def post(x, y, n, h=24, w=34): return ''.join(stone(x, y-h*(k+1), w, h, STONES[k % 4]) for k in range(n))


# 1. what goes into 60 and into 61: arcs between the two rods of a pair
W, H = 760, 330
b = [f'<rect width="{W}" height="{H}" fill="{PAPER}"/>']
ARC = ['#c2410c', '#1d4ed8', '#c79a2b', '#4d7c5a', '#7a4a72', '#6d6577']
for n, x0, w in ((60, 30, 440), (61, 540, 180)):
    y, ps = 236, pairs(n)
    line_ = [d for p in ps for d in p]; line_.sort()
    at = {d: x0+w*k/(len(line_)-1) for k, d in enumerate(line_)}
    for k, (p, q) in enumerate(ps):
        r = (at[q]-at[p])/2; ry = max(r*.86, 34)
        b.append(f'<path d="M{at[p]:.1f} {y} A{r:.1f} {ry:.1f} 0 0 1 {at[q]:.1f} {y}" fill="none" stroke="{ARC[k]}" stroke-width="3"/>')
    b.append(''.join(f'<circle cx="{at[d]:.1f}" cy="{y}" r="15" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'+text(at[d], y+5.5, str(d), 15) for d in line_))
    b.append(text(x0+w/2, 296, str(n), 30))
save('1-arcs.svg', W, H, b, 'The twelve rods that go into 60, joined in six pairs by arcs, 1 with 60, 2 with 30, 3 with 20, 4 with 15, 5 with 12, 6 with 10; beside them the stone 61 has one arc only, from 1 to 61')

# 2. the foot row
W, H, G = 760, 350, 250
u = 2.2; x0 = 88; x1 = x0+ROW*u
b = [f'<rect width="{W}" height="{H}" fill="{SKY}"/><path d="M0 {G-46} Q200 {G-74} 420 {G-50} T760 {G-60} V{H} H0 Z" fill="#cdd6b6"/><rect y="{G}" width="{W}" height="{H-G}" fill="{GRASS}"/>']
b.append(wall(8, G, 80, 112, 32, 16, 0)+post(x1, G, 9)+stone(x1-4, G-228, 42, 12, '#a9a498'))
x = x0
for k, s in enumerate([*SEEN, HIDDEN]):
    b.append(stone(x, G-30, s*u, 30, STONES[k % 4], 1.6) if k < 4 else f'<rect x="{x}" y="{G-30}" width="{s*u}" height="30" fill="none" stroke="{INK}" stroke-width="1.4" stroke-dasharray="4 4"/>'); x += s*u
xh = x0+sum(SEEN)*u
b.append(f'<path d="M{xh-16} {G+14} C{xh-4} {G-30} {xh+16} {G-52} {xh+46} {G-50} C{xh+74} {G-50} {x1-6} {G-46} {x1} {G-40} V{G+14} Z" fill="{EARTH}" stroke="{INK}" stroke-width="1.6"/>'+''.join(f'<path d="M{xh+a} {G-c} q4 -5 9 0" stroke="{EARTH2}" stroke-width="2" fill="none"/>' for a, c in ((10, 8), (30, 28), (52, 12), (66, 34), (76, 8))))
people = person(JEXVER, xh-54, G+70, 1.0, 1, 8)+f'<path d="M{xh-14} {G-30} L{xh+4} {G+66}" stroke="{WOOD}" stroke-width="5" stroke-linecap="round"/><path d="M{xh-38} {G-18} Q{xh-14} {G-44} {xh+14} {G-32}" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
people += person('oliver', 122, G-32, .9, 1, 26)+person('alice', 330, G-32, .86, 1)+person(MASON, 44, G+74, 1.0, 1)
# the rod steps along the row
y = G+30
b.append(''.join(line(x0+k*ROD*u, y-5 if k % 7 else y-9, x0+k*ROD*u, y+5 if k % 7 else y+9, RED, 1.5) for k in range(ROW//ROD+1))+line(x0, y, x1, y, RED, 2))
b.append(f'<rect x="{x0}" y="{y-4}" width="{ROD*u}" height="8" fill="{GOLD}" stroke="{INK}" stroke-width="1.2"/>')
save('2-row.svg', W, H, [*b, people], 'The foot row between the old wall and the gatepost: four stones can be seen, and a bank of earth covers the fifth one; a red line below shows the rod laid down 42 times from the wall to the gatepost; Oliver walks on the row, Alice stands on it, and Jexver leans on a pick before the earth')

# 3. the hole
W, H, G = 760, 330, 250
b = [f'<rect width="{W}" height="{H}" fill="{NIGHT}"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="1.7" fill="{MOON}"/>' for x, y in ((60, 36), (150, 70), (260, 28), (470, 60), (610, 32), (700, 78)))]
b.append(f'<rect y="{G}" width="{W}" height="{H-G}" fill="#46523f"/>'+f'<path d="M150 {G+4} C190 {G-96} 300 {G-118} 420 {G-108} L520 {G-96} V{G+40} H120 Z" fill="#6f573d" stroke="{INK}" stroke-width="1.6"/>')
b.append(''.join(stone(520, G-34*(k+1), 60, 34, ['#8d8a8c', '#9a9698', '#a29ea0'][k % 3]) for k in range(7)))
b.append(f'<circle cx="452" cy="{G-24}" r="104" fill="{LIT}" opacity=".16"/><path d="M394 {G+8} C386 {G-52} 420 {G-76} 462 {G-72} C500 {G-70} 518 {G-56} 520 {G-40} V{G+8} Z" fill="#4d3a27" stroke="{INK}" stroke-width="1.6"/>')
b.append(stone(420, G-56, 100, 58, '#c9c5ba', 1.8)+text(470, G-16, str(HIDDEN), 34, INK))
b.append(''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#8a6c4a" stroke="{INK}" stroke-width="1"/>' for x, y, r in ((372, G+14, 7), (356, G+18, 5), (386, G+22, 6), (366, G+4, 4), (400, G+24, 4)))+cat(326, G+22, 1.05, '#1f1e1c', -1))
b.append(person(JEXVER, 640, G+44, 1.05, -1, 12)+f'<rect x="581" y="{G-62}" width="15" height="22" rx="3" fill="{LIT}" stroke="{INK}" stroke-width="1.6"/><circle cx="588" cy="{G-52}" r="40" fill="{LIT}" opacity=".22"/>')
b.append(person('alice', 262, G+50, 1.05, 1)+person('oliver', 204, G+52, 1.05, 1)+vernaxa(702, G+48, 1.05, -1))
save('3-hole.svg', W, H, b, 'Night; at the gatepost a hole in the bank of earth shows the end of the fifth stone with the number 42; Jexver holds a lantern, Oliver, Alice and Vernaxa look on, and Euclid sits beside the hole and looks away')

# the still of the play
W, H = 420, 260
b = [f'<rect width="{W}" height="{H}" fill="{SKY}"/><rect y="150" width="{W}" height="110" fill="{GRASS}"/>']
x = 30
for k, w in enumerate((110, 90)): b.append(stone(x, 106, w, 44, STONES[k], 1.6)+text(x+w/2, 135, '✓', 22, '#4d7c5a')); x += w
b.append(f'<path d="M{x-8} 164 C{x} 108 {x+30} 84 {x+70} 84 C{x+130} 84 {x+160} 110 {x+164} 164 Z" fill="{EARTH}" stroke="{INK}" stroke-width="1.6"/>'+text(x+78, 138, '?', 32, PAPER))
b.append(line(30, 196, x+160, 196, RED, 2.4)+''.join(line(t, 189, t, 203, RED, 2.4) for t in (30, x+160))+text(30+(x+130)/2, 232, '✓', 26, '#4d7c5a')+f'<rect x="30" y="192" width="24" height="8" fill="{GOLD}" stroke="{INK}" stroke-width="1.2"/>')
save('play-still.svg', W, H, b, 'A row of two stones with ticks and a heap of earth with a question mark; the whole row has a tick too')
assert SOFT
