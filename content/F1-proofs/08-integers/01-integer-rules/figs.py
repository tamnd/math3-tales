"""The pictures of F1 8.1. The lengths come from sums.py."""
import math

from kit import GOLD, INK, PAPER, RED, SOFT, cat, line, person, save, text
from sums import COUNT, LONG, TOP, A, orders

NIGHT, ROCK, ROCK2, LIT, MOON = '#2f3a55', '#8b8793', '#6d6577', '#ffd36b', '#f6efcf'
GRASS, SKY, STONE, STONES = '#b9c49a', '#e6ebee', '#c3bfb4', ['#c9c5ba', '#bdb8ab', '#d2cec3', '#b4afa4']
MASON = ('clara', dict(coat='#8a8f96', hair='#c9c6bd', h=128))
JEXVER = ('oliver', dict(h=142, coat='#b7a98a', hair='#d8c48a'))


def vernaxa(x, y, s=1.0, look=1, arm=None):
    g = person(('officer', dict(h=108, coat='#2f6b3e', hair='#8a4a2b')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M3 -74 Q9 -60 12 -52" fill="none" stroke="{PAPER}" stroke-width="1.4"/><rect x="9" y="-54" width="9" height="6" rx="2" fill="{GOLD}" stroke="{INK}" stroke-width=".7"/></g>'


def stone(x, y, w, h, c=STONE, sw=1.4): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2.5" fill="{c}" stroke="{INK}" stroke-width="{sw}"/>'


def heap(x, y, w, h, rows, n):
    """A heap of equal stones: rows of n, n-1, ... stones, seen from the side; its foot is at (x, y)."""
    return ''.join(stone(x+r*w/2+k*w, y-(r+1)*h, w-1, h-1, STONES[(3*r+k) % 4]) for r in range(rows) for k in range(n-r))


def wall(x, y, w, h, u, v, ragged=0):
    """A piece of wall with courses; ragged=1 breaks it off on the right, -1 on the left."""
    out = []
    for r in range(int(h/v)):
        a, b = x, x+w
        if ragged == 1: b -= r*u*.45
        if ragged == -1: a += r*u*.45
        k = a-(u/2 if r % 2 else 0)
        while k < b-2:
            l, m = max(a, k), min(b, k+u)
            if m-l > 3: out.append(stone(l, y-(r+1)*v, m-l, v, STONES[(r*3+int(k/u)) % 4], 1.1))
            k += u
    return ''.join(out)


def crown(x, y, s=1.0): return f'<path transform="translate({x:.1f} {y:.1f}) scale({s})" d="M-15 0 L-17 -16 L-7 -7 L0 -19 L7 -7 L17 -16 L15 0 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/>'


# 1. the gate in the field
W, H, G = 760, 330, 262
b = [f'<rect width="{W}" height="{H}" fill="{SKY}"/><path d="M0 {G-40} Q180 {G-66} 380 {G-44} T760 {G-52} V{H} H0 Z" fill="#cdd6b6"/><rect y="{G-14}" width="{W}" height="{H-G+14}" fill="{GRASS}"/>']
b += [heap(70+k*62, G-34, 13, 9, 4, 4) for k in range(3)]
b.append(wall(0, G-6, 92, 88, 30, 15, 1))
b.append(f'<path d="M668 {G-6} L676 {G-74} L700 {G-122} L732 {G-104} L760 {G-130} V{G-6} Z" fill="{ROCK}" stroke="{INK}" stroke-width="1.6"/>'+line(706, G-104, 716, G-40, ROCK2, 3)+line(738, G-92, 734, G-30, ROCK2, 3))
b.append(f'<path d="M352 {G-8} L300 {H} H470 L418 {G-8} Z" fill="#a99a80"/>'+''.join(line(352-52*t+4, G-8+(H-G+8)*t, 418+52*t-4, G-8+(H-G+8)*t, '#7a6a52', 3+4*t) for t in (.08, .25, .48, .76))+line(364, G-8, 326, H, INK, 3.4)+line(406, G-8, 444, H, INK, 3.4))
b.append(''.join(stone(x, G-6-24*(k+1), 34, 24, STONES[k % 4]) for x in (302, 434) for k in range(7))+''.join(stone(x-4, G-186, 42, 12, '#a9a498') for x in (302, 434)))
b.append(f'<rect x="336" y="{G-184}" width="98" height="178" fill="#5c6470" stroke="{INK}" stroke-width="2"/>'+line(385, G-184, 385, G-6, INK, 2)+''.join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{INK}"/>' for x in (344, 377, 393, 426) for y in (G-172, G-86, G-18)))
b.append(f'<rect x="372" y="{G-100}" width="26" height="30" rx="4" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/><circle cx="385" cy="{G-88}" r="4" fill="{INK}"/><path d="M385 {G-88} l-3 12 h6 Z" fill="{INK}"/>')
b.append(f'<path d="M298 {G-186} H478 V{G-196} H298 Z" fill="#a9a498" stroke="{INK}" stroke-width="1.6"/>'+cat(388, G-196, .8))
b.append(person('oliver', 530, G-4, .86, -1, 58)+''.join(f'<ellipse cx="{x}" cy="{y}" rx="4" ry="2" fill="#8f9a70"/>' for x, y in ((258, 306), (274, 290), (284, 274), (492, 262), (505, 254))))
b.append(vernaxa(214, 312, 1.1, 1, 18)+person('alice', 160, 314, 1.1, 1)+person('abel', 98, 316, 1.1, 1))
save('1-gate.svg', W, H, b, 'A great iron gate with a lock stands alone in a field, with a cat on top; rails run through it; Oliver has walked round it and waves from the other side; far on the left a piece of old wall ends in steps, and on the right there is a rock')

# 2. the heaps
W, H, G = 760, 340, 300
b = [f'<rect width="{W}" height="{H}" fill="{SKY}"/><rect y="{G-40}" width="{W}" height="{H-G+40}" fill="#d9d3c1"/>']
b += [heap(20, G-40, 24, 13, 6, 8), heap(560, G-40, 26, 13, 5, 7)]
b.append(heap(196, G, 62, 26, 5, 6))
b.append(''.join(stone(588+17*(k % 3)-8*(k//3), G-22*(k//3), 60, 22, STONES[k % 4]) for k in (0, 3, 6)))
b.append(person(JEXVER, 404, G-130, .92, 1, 4))
b.append(stone(446, G-222, 62, 24, STONES[2])+f'<rect x="446" y="{G-232}" width="62" height="7" fill="{GOLD}" stroke="{INK}" stroke-width="1"/>'+''.join(line(446+k*2, G-232, 446+k*2, G-228 if k % 5 else G-226, INK, .7) for k in range(1, 31)))
b.append(f'<g transform="translate(338 {G-150}) rotate(-4)"><rect x="-66" y="-26" width="104" height="44" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>'+line(-14, -26, -14, 18, SOFT, 1.5)+text(-40, 1, f'{COUNT}', 14)+text(13, 1, '0', 17, RED)+'</g>')
b.append(person('oliver', 84, G+26, 1.1, 1)+person('alice', 148, G+22, 1.1, 1, 30))
save('2-heaps.svg', W, H, b, 'Heaps of equal stones; on top of one a long pale apprentice holds a ruler with 31 marks against a stone; his notebook has two columns, 11306 and 0; Oliver and Alice look up to him')

# 3. the shortest, ordered that many times
W, H = 760, 300
a = float(A); u, X, Y = 400, 40, 232
b = [f'<rect width="{W}" height="{H}" fill="{PAPER}"/>', line(X, Y, X+u, Y, INK, 2.4)]
b += [line(X+t*u, Y-7, X+t*u, Y+7, INK, 2.4)+text(X+t*u, Y+28, str(t), 18) for t in (0, 1)]
for k, (v, name) in enumerate(((1, '1'), (a, 'a'), (a*a, 'a · a'))):
    y = 66+k*54
    b.append(stone(X, y, v*u, 32, STONES[k])+text(X+v*u/2, y+22, name, 18, INK))
    if k: b.append(line(X+v*u, y+32, X+v*u, Y, RED if k == 2 else INK, 1.6, 'stroke-dasharray="4 4"')+text(X+v*u, Y+28, name.replace(' ', ''), 18, RED if k == 2 else INK))
b.append(crown(X+a*u-24, 119, .95)+f'<path d="M{X+a*u+6:.0f} 112 q36 34 {(a*a-a)*u+4:.0f} 78" fill="none" stroke="{RED}" stroke-width="2" stroke-dasharray="5 4"/>')
S, X2, Y2 = 190, 520, 50
b.append(f'<rect x="{X2}" y="{Y2}" width="{S}" height="{S}" fill="#fff" stroke="{SOFT}" stroke-width="2"/><rect x="{X2}" y="{Y2}" width="{a*S}" height="{S}" fill="{STONES[1]}" stroke="{INK}" stroke-width="1.6"/><rect x="{X2}" y="{Y2+S-a*S}" width="{a*S}" height="{a*S}" fill="#e9a98c" stroke="{RED}" stroke-width="2.4"/>')
b.append(text(X2+a*S/2, Y2+S-a*S/2+6, 'a · a', 18)+text(X2+a*S/2, Y2+S+24, 'a', 18)+text(X2+S+14, Y2+S/2, '1', 18)+text(X2-16, Y2+S-a*S/2+6, 'a', 18))
save('3-shorter.svg', W, H, b, 'Three stones on a ruler from 0 to 1: the stone 1, under it the stone a with a crown, and under that the stone a times a, which is shorter than a and longer than nothing; beside it a square with side a lies inside a strip that is a wide and 1 high')

# 4. behind heap sixty
W, H, G = 760, 330, 284
b = [f'<rect width="{W}" height="{H}" fill="{NIGHT}"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="1.7" fill="{MOON}"/>' for x, y in ((40, 40), (120, 74), (230, 30), (330, 66), (470, 34), (560, 80), (640, 26), (720, 60)))]
b.append(f'<circle cx="668" cy="84" r="24" fill="{MOON}"/><rect y="{G-6}" width="{W}" height="{H-G+6}" fill="#4d5868"/>')
u = 7.2; x0 = 120
b += [stone(x0+d, G-6-28*(r+1), TOP*u, 27, c) for r, d, c in ((0, 0, '#8d8a8c'), (1, 0, '#9a9698'), (2, 0, '#8d8a8c'), (3, 0, '#a29ea0'))]
b.append(stone(x0, G-6-28*5-4, LONG*u, 31, '#d8c9a4', 2))
b.append(line(x0+TOP*u, G-190, x0+TOP*u, G+8, LIT, 1.8, 'stroke-dasharray="5 4"')+line(x0+LONG*u, G-190, x0+LONG*u, G-140, LIT, 1.8, 'stroke-dasharray="5 4"')+text(x0+TOP*u-14, G-196, str(TOP), 17, LIT)+text(x0+LONG*u+15, G-196, str(LONG), 17, LIT))
b.append(cat(x0+130, G-6-28*5-4, 1.0, '#1f1e1c'))
b.append(f'<circle cx="654" cy="{G-30}" r="66" fill="{LIT}" opacity=".16"/>'+person(JEXVER, 616, G+26, 1.0, -1, 18)+person('oliver', 678, G+30, 1.05, -1)+f'<rect x="642" y="{G-34}" width="13" height="19" rx="3" fill="{LIT}" stroke="{INK}" stroke-width="1.6"/>')
save('4-toolong.svg', W, H, b, 'Night in the yard; a heap of stones of length 60, and on it one stone of length 61 that sticks out a little beyond the others; a cat lies on it; Jexver points at the end that sticks out, and Oliver looks')

# the still of the play
W, H = 420, 260
s = [float(v) for v in orders(A, 3)]
b = [f'<rect width="{W}" height="{H}" fill="{PAPER}"/>', line(30, 224, 390, 224, INK, 2)+line(30, 217, 30, 231, INK, 2)+line(390, 217, 390, 231, INK, 2)+text(30, 250, '0', 16)+text(390, 250, '1', 16)]
for k, v in enumerate(s): b.append(stone(30, 34+k*46, v*360, 28, STONES[k])+line(30+v*360, 62+k*46, 30+v*360, 224, SOFT, 1.2, 'stroke-dasharray="3 4"'))
b.append(crown(30+s[-1]*360+26, 34+3*46+22, .9))
save('play-still.svg', W, H, b, 'Four stones between 0 and 1, each one shorter than the one above it; the last one has the crown')
assert math.isclose(s[1], .49)
