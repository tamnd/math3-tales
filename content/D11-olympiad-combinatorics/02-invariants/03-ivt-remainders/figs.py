"""The pictures of D11 2.3. All numbers of lizards are the ones of sums.py."""
from math import cos, pi, sin
from random import Random

from kit import GOLD, GREEN, INK, RED, SKIN, SOFT, arrow, cat, line, person, save, text
from sums import LAID, OVER, RING, WALL

COAT = ('#9aa0a6', '#8a5a2b', '#b3122f')
BRICK = '#a8744a'


def lizard(x, y, k, s=1.0, turn=0, coat=None, edge=INK):
    """A lizard from above, the head on the right. Grey ones are plain, brown ones have a stripe, crimson ones have dots."""
    c = coat or COAT[k]
    g = f'<g fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M-12 0 C-24 3 -24 -9 -34 -5 M-7 -4 l-3 -8 l-6 1 M-7 4 l-3 8 l-6 -1 M6 -4 l3 -8 l6 1 M6 4 l3 8 l6 -1" stroke="{edge}" stroke-width="5.4"/><path d="M-12 0 C-24 3 -24 -9 -34 -5 M-7 -4 l-3 -8 l-6 1 M-7 4 l-3 8 l-6 -1 M6 -4 l3 -8 l6 1 M6 4 l3 8 l6 -1" stroke="{c}" stroke-width="3"/></g>'
    g += f'<path d="M-15 0 C-10 -8 6 -8 11 -4 C15 -8 25 -5 26 0 C25 5 15 8 11 4 C6 8 -10 8 -15 0 Z" fill="{c}" stroke="{edge}" stroke-width="1.4"/>'
    if not coat: g += ('', '<path d="M-10 0 H9" stroke="#f0d9a8" stroke-width="2.6" stroke-linecap="round"/>', ''.join(f'<circle cx="{i}" r="1.8" fill="#ffd9d0"/>' for i in (-9, -3, 3, 9)))[k]
    g += ''.join(f'<circle cx="18" cy="{e}" r="3.2" fill="#fff" stroke="{INK}" stroke-width=".8"/><circle cx="18.8" cy="{e}" r="1.5" fill="{INK}"/>' for e in (-5, 5))
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({s})">{g}</g>'


def bricks(x, y, w, h, bw=66, bh=26):
    """A wall of bricks."""
    b = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{BRICK}" stroke="#6b4526" stroke-width="2"/>']
    for r in range(int(h//bh)):
        yy = y+bh*r
        if r: b += [line(x, yy, x+w, yy, '#8a5a38', 1.6)]
        xx = x+(bw/2 if r % 2 else bw)
        while xx < x+w: b += [line(xx, yy, xx, min(yy+bh, y+h), '#8a5a38', 1.6)]; xx += bw
    return ''.join(b)


def prize(x, y, c=GREEN, s=1.0):
    """A lamp of Edmund & Sons on a chain, with a shade and a brown label; (x, y) is the hook."""
    g = f'<path d="M0 0 V22" stroke="{INK}" stroke-width="2.4"/><circle cy="50" r="9" fill="#ffe79a" stroke="{GOLD}"/><path d="M-10 22 H10 L26 50 H-26 Z" fill="{c}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/><path d="M20 50 L27 64" stroke="{INK}"/><rect x="18" y="62" width="25" height="13" fill="#c08a4e" stroke="{INK}" transform="rotate(12 28 66)"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def keeper(x, y, s=1.0, look=1, arm=(34, -72)):
    """The lizard keeper: a small woman in a green shawl."""
    ax, ay = arm
    g = '<path d="M-7 -20 V-3 H1 M7 -20 V-3 H15" fill="none" stroke="#3b3a36" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><path d="M-13 -70 H13 L22 -14 H-22 Z" fill="#5a4a6b" stroke="#5a4a6b" stroke-width="3" stroke-linejoin="round"/>'
    g += f'<path d="M6 -74 L{ax} {ay}" stroke="#4c7a4a" stroke-width="10" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="4.8" fill="{SKIN}"/>'
    g += '<path d="M-9 -86 C-24 -80 -26 -56 -22 -44 L2 -30 L20 -48 C24 -66 20 -80 9 -86 Z" fill="#5f9a5c" stroke="#3f6b3d" stroke-width="2" stroke-linejoin="round"/><path d="M-20 -44 l-2 8 M-13 -40 l-1 8 M-6 -36 l0 8 M4 -31 l2 8 M11 -38 l3 7 M18 -46 l4 7" stroke="#3f6b3d" stroke-width="2" stroke-linecap="round"/>'
    g += f'<circle cx="-13" cy="-114" r="8" fill="#b9b4a8"/><circle cy="-101" r="15" fill="{SKIN}"/><path d="M-15 -99 C-19 -118 6 -124 13 -109 C4 -113 -6 -110 -10 -97 Z" fill="#b9b4a8"/><circle cx="4" cy="-101" r="1.7" fill="{INK}"/><circle cx="11" cy="-101" r="1.7" fill="{INK}"/><path d="M3 -94 q5 4 9 0" fill="none" stroke="{INK}" stroke-width="1.5" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def champion(x, y, s=1.0, look=1, arm=(32, -70), stick=True):
    """The champion, seen from behind: slim, a white suit, gloves and a stick."""
    (ax, ay), g = arm, ''
    g += '<path d="M-6 -46 V-3 H0 M6 -46 V-3 H12" fill="none" stroke="#e4e3e8" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><path d="M-10 -2 H1 M3 -2 H14" stroke="#8c8a93" stroke-width="5" stroke-linecap="round"/>'
    if stick: g += f'<path d="M-24 -62 V-2" stroke="{INK}" stroke-width="3.4" stroke-linecap="round"/><path d="M-9 -104 L-23 -66" stroke="#c9c7d0" stroke-width="10" stroke-linecap="round"/><path d="M-9 -104 L-23 -66" stroke="#fff" stroke-width="7.6" stroke-linecap="round"/><circle cx="-24" cy="-64" r="4.6" fill="#fff" stroke="#8c8a93" stroke-width="1.6"/>'
    g += '<path d="M-11 -108 H11 L13 -44 H-13 Z" fill="#fff" stroke="#c9c7d0" stroke-width="2.4" stroke-linejoin="round"/><path d="M0 -70 V-46" stroke="#c9c7d0" stroke-width="1.6"/>'
    g += f'<path d="M9 -103 L{ax} {ay}" stroke="#c9c7d0" stroke-width="10" stroke-linecap="round"/><path d="M9 -103 L{ax} {ay}" stroke="#fff" stroke-width="7.6" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="4.6" fill="#fff" stroke="#8c8a93" stroke-width="1.6"/>'
    g += f'<path d="M-4 -116 V-106 H4 V-116 Z" fill="{SKIN}"/><circle cx="0" cy="-124" r="13" fill="#4a4038"/><path d="M-13 -119 a3 4 0 0 0 0 7 M13 -119 a3 4 0 0 1 0 7" fill="{SKIN}" stroke="{SKIN}" stroke-width="2"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def places(n, x, y, w, h, rows, seed):
    """n places on a wall, in crooked rows."""
    r, per = Random(seed), -(-n//rows)
    out = [(x+w*(i % per+.5)/per+r.uniform(-7, 7)+(12 if i//per % 2 else -6), y+h*(i//per+.5)/rows+r.uniform(-6, 6), r.choice((-50, -25, 0, 20, 45, 160, 200, 180))) for i in range(n)]
    r.shuffle(out)
    return out


if __name__ == '__main__':
    # ---- 1: the wall behind the stove
    b = ['<rect width="800" height="450" fill="#efdcb8"/><path d="M0 340 H800 V450 H0 Z" fill="#9a7450"/>', *(line(0, y, 800, y, '#7d5c3e', 1.8) for y in (362, 392, 426)), bricks(190, 24, 594, 260)]
    b += [f'<path d="M66 0 V170" stroke="#3b3a36" stroke-width="22"/><rect x="14" y="196" width="112" height="158" rx="8" fill="#4b4a4c" stroke="{INK}" stroke-width="2"/><rect x="34" y="286" width="72" height="48" rx="4" fill="#f0a43c" stroke="{INK}" stroke-width="2"/><path d="M30 196 C18 140 122 140 110 196 Z" fill="#c9862f" stroke="{INK}" stroke-width="2"/><path d="M106 180 h16 v11" fill="none" stroke="{INK}" stroke-width="5"/>', prize(156, 0, RED, 1.15)]
    kinds = [k for k in range(3) for _ in range(WALL[k])]
    b += [lizard(x, y, k, .84, a) for k, (x, y, a) in zip(kinds[1:], places(45, 206, 34, 562, 240, 5, 4)[1:], strict=True)]
    b += [keeper(256, 424, 1.42, 1, (30, -104)), lizard(236, 298, 0, .7, -20), person('oliver', 420, 436, 1.3, -1, -46), person('alice', 512, 438, 1.3, -1, 36), person('abel', 690, 432, 1.16, -1, -58), cat(600, 438, 1.05, look=-1)]
    save('3-wall.svg', 800, 450, b, 'A warm wall of bricks beside a black stove. On the bricks sit many lizards, plain grey ones, brown ones with a stripe and crimson ones with dots. In front of it stand a small woman in a green shawl with a lizard on her shoulder, and Oliver, Alice, the professor and the cat. A lamp with a red shade and a brown label hangs from the ceiling')

    # ---- 2: the ring of three
    b, at = ['<rect width="780" height="452" fill="#fbf4e4"/>'], ((262, 14), (520, 242), (4, 242))
    for (g, br, c), (x, y) in zip(RING[:3], at, strict=True):
        b += [f'<rect x="{x}" y="{y}" width="256" height="196" rx="10" fill="#e3c9a4" stroke="#6b4526" stroke-width="2.5"/>']
        few = [0]*g+[1]*br
        b += [lizard(x+128+(i-(len(few)-1)/2)*70+4, y+34, k, 1.05) for i, k in enumerate(few)]
        b += [lizard(x+20+27*(i % 9)+3, y+78+25*(i//9), 2, .36) for i in range(c)]
    b += [arrow(540, 130, 640, 230, RED, 5, 15), arrow(506, 356, 276, 356, RED, 5, 15), arrow(140, 230, 240, 130, RED, 5, 15)]
    save('3-ring.svg', 780, 452, b, 'Three boxes in a ring with arrows from one to the next. In the first box is one grey lizard among 44 small crimson ones, in the second two brown ones among 43, in the third two grey ones and a brown one among 42')

    # ---- 3: three to a brick
    b = ['<rect width="800" height="420" fill="#fbf4e4"/>', arrow(400, 196, 400, 226, INK, 4, 13)]
    for half, s in enumerate(LAID[:2]):
        for k, n in enumerate(s):
            y = 38+62*k+218*half
            for i in range(-(-n//3)):
                x, full = 12+101*i, 3*i+3 <= n
                b += [f'<rect x="{x}" y="{y-24}" width="96" height="48" rx="4" fill="{"#dcb890" if full else "#fff"}" stroke="{"#8a5a38" if full else RED}" stroke-width="{1.8 if full else 3.4}"/>']
                b += [lizard(x+20+30*j, y, k, .5) for j in range(min(3, n-3*i))]
            b += [f'<circle cx="766" cy="{y}" r="21" fill="#fff" stroke="{RED if n % 3 else SOFT}" stroke-width="3"/>', text(766, y+9, OVER[half][k], 26)]
    save('3-threes.svg', 800, 420, b, 'Lizards in rows, three to a brick. Above: 13 grey, 15 brown and 17 crimson ones, with 1, 0 and 2 on a brick that is not full. Below, after one grey and one brown lizard have met: 12, 14 and 19, with 0, 2 and 1')

    # ---- 4: the tray
    b = ['<rect width="780" height="470" fill="#fbf4e4"/><path d="M20 236 H760" stroke="#d8d2c2" stroke-width="3" stroke-dasharray="4 8"/>']
    for r, start in enumerate(((1, 0, 2), (2, 0, 2))):
        for i in range(3):
            cx, cy, now = 140+250*i, 122+232*r, [(a-i) % 3 for a in start]
            pos = [(cx+cos(2*pi*a/3-pi/2)*64, cy+sin(2*pi*a/3-pi/2)*64) for a in range(3)]
            b += [f'<circle cx="{cx}" cy="{cy}" r="104" fill="#d9dde0" stroke="#7c8790" stroke-width="4"/><circle cx="{cx}" cy="{cy}" r="96" fill="none" stroke="#fff" stroke-width="2"/>']
            for a in range(3):
                here = [k for k in range(3) if now[k] == a]
                x, y = pos[a]
                b += [text(cx+(x-cx)*.3, cy+(y-cy)*.3+8, a, 22, '#56616a')]
                if len(here) == 2: b += [f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="35" ry="30" fill="#fff" stroke="{RED}" stroke-width="3.4"/>']
                b += [lizard(x+2, y+(13*(2*j-1) if len(here) == 2 else 0), k, .82) for j, k in enumerate(here)]
            if i < 2: b += [arrow(cx+110, cy, cx+140, cy, INK, 4, 12)]
    save('3-tray.svg', 780, 470, b, 'Two rows of round trays with the places 0, 1 and 2. In the upper row a grey, a brown and a crimson lizard sit on three different places, and after each turn they are still apart. In the lower row the grey and the crimson one sit together, and after each turn they are still together')

    # ---- 5: nothing but eyes
    b = ['<rect width="800" height="430" fill="#efdcb8"/><path d="M0 340 H800 V430 H0 Z" fill="#9a7450"/>', *(line(0, y, 800, y, '#7d5c3e', 1.8) for y in (362, 396)), bricks(24, 20, 752, 286)]
    b += [lizard(x, y, 1, .9, a, BRICK, '#99683f') for x, y, a in places(44, 40, 32, 560, 262, 5, 9)]
    b += [champion(712, 420, 1.62, -1, (74, -112), False), lizard(608, 226, 1, .78, 8), lizard(652, 228, 1, .56, 172), person('oliver', 344, 420, 1.3, 1, 32), person('alice', 430, 422, 1.3, 1, 44), keeper(196, 414, 1.4, 1, (36, -98))]
    save('3-eyes.svg', 800, 430, b, 'A brown wall from which many pairs of small white eyes look out. One can hardly see the brown lizards on the brown bricks. In front of it stand the keeper, Oliver and Alice. On the right the champion, seen from behind, holds out a white sleeve, and there sit two brown lizards which one can see well')

    # ---- the still picture of the play
    b = ['<rect x="4" y="4" width="410" height="284" rx="8" fill="#c99a6c" stroke="#6b4526" stroke-width="3"/>']
    for k, n in enumerate((1, 2, 4)):
        y = 52+94*k
        b += [f'<rect x="14" y="{y-40}" width="390" height="82" rx="8" fill="#fbf4e4" stroke="{RED if k else "#8a5a38"}" stroke-width="{4 if k else 2}"/>', *(lizard(58+56*i, y, k, .95) for i in range(n)), text(376, y+11, n, 30)]
    save('play-still.svg', 418, 292, b, 'Three shelves with one grey, two brown and four crimson lizards. The brown and the crimson shelf are chosen')
