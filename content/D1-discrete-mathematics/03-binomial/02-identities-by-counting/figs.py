"""The pictures of D1 3.2. The teams, the layers and the numbers on the stair are computed."""
from itertools import combinations
from math import comb

from kit import GREEN, INK, RED, WOOD, cat, person, save, text

STONE, EDGE, SEA, SKY = '#ded5c2', '#8c8274', '#a9cfdd', '#e6f1f5'
ORANGE, PEEL = '#ee9a3a', '#a85a14'
SHIRT = ['#7a9a4a', '#8a5a9a', '#3b7f8f', '#c79a2b', '#5b7a6a', '#a8492e', '#1d4ed8']


def pelandrisk(x, y, s=1.0, look=1, broom=True):
    """She has the broom boat: a green dress, an apron, a straw hat and a long broom."""
    g = person(('nell', dict(h=130, coat='#5b7a6a', hair='#b9b3a8', legs='#3b3a36')), 0, 0, 1, 1, -28)
    hat = f'<ellipse cx="0" cy="-123" rx="27" ry="6" fill="#ecd07c" stroke="#8a6a2c" stroke-width="1.4"/><path d="M-14 -124 C-14 -144 14 -144 14 -124 Z" fill="#ecd07c" stroke="#8a6a2c" stroke-width="1.4"/><path d="M-14 -127 H14" stroke="{GREEN}" stroke-width="4"/>'
    stick = broom*f'<path d="M40 -128 L48 -16" stroke="{WOOD}" stroke-width="5" stroke-linecap="round"/><path d="M41 -20 H55 L64 0 H36 Z" fill="#d9b25a" stroke="#8a6a2c" stroke-width="1.6"/><path d="M45 -18 L43 -1 M50 -18 L52 -1" stroke="#8a6a2c" stroke-width="1.2"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{stick}{g}{hat}</g>'


def child(x, y, c, hair, s=.62, look=1, arm=60):
    return person(('oliver', dict(h=92, coat=c, hair=hair, legs='#4a4a55')), x, y, s, look, arm)


def stone(x, y, w, h, s='', size=20, fill=STONE, c=INK, edge=EDGE):
    """One stone of a drawn stair; (x, y) is its middle."""
    g = f'<rect x="{x-w/2+2:.1f}" y="{y-h/2+2:.1f}" width="{w-4:.1f}" height="{h-4:.1f}" rx="7" fill="{fill}" stroke="{edge}" stroke-width="1.6"/>'
    return g + (text(x, y+size*.35, s, size, c) if s != '' else '')


def at(n, k, x0, y0, w, h):
    return x0+(k-n/2)*w, y0+n*h


def spots(m):
    """The stones of the first m steps, each as (step, stone)."""
    return [(n, k) for n in range(m) for k in range(n+1)]



def orange(x, y, r=12, s=''):
    g = f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{ORANGE}" stroke="{PEEL}" stroke-width="1.4"/>'
    return g + (text(x, y+r*.32, s, r*.86, INK) if s else f'<circle cx="{x-r*.3:.1f}" cy="{y-r*.35:.1f}" r="{r*.22:.1f}" fill="#fff" opacity=".6"/>')


def pile(x, y, r, m=5):
    """The pile from the front: the front side shows m oranges in the lowest row."""
    return ''.join(orange(x+(i-(m-j-1)/2)*2*r, y-r-j*1.63*r, r) for j in range(m) for i in range(m-j))


def shirt(x, y, n, c, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-12 -20 L-30 -10 L-23 5 L-16 1 V24 H16 V1 L23 5 L30 -10 L12 -20 Q0 -10 -12 -20 Z" fill="{c}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>{text(0, 14, n, 24, "#fff")}</g>'


def stick(x, y, s=1.0, turn=0):
    return f'<path transform="translate({x} {y}) rotate({turn}) scale({s})" d="M0 -84 L0 0 Q2 12 24 8" fill="none" stroke="{WOOD}" stroke-width="7" stroke-linecap="round"/>'


def player(x, y, n, hair, s=.72, look=1, arm=50, stk=True):
    g = child(x, y, SHIRT[n-1], hair, s, look, arm) + text(x-1, y-28*s, n, 19, '#fff', extra='font-weight="bold"')
    return (stick(x+look*30*s, y-8, .62*s/.72, 0) if stk else '') + g


if __name__ == '__main__':
    # ---- 1: the square at the top of the stair
    b = ['<rect width="800" height="430" fill="#ded8c6"/>', f'<rect width="800" height="214" fill="#f3ead6"/><path d="M0 214 H800" stroke="{EDGE}" stroke-width="3"/>']
    b += [f'<rect x="{x}" y="40" width="62" height="86" fill="#cfe0e8" stroke="{EDGE}" stroke-width="2.4"/><path d="M{x+31} 40 V126 M{x} 82 H{x+62}" stroke="{EDGE}" stroke-width="2"/>' for x in (40, 300, 640)]
    b += [f'<rect x="{x}" y="0" width="13" height="212" fill="#9aa5a8" stroke="{EDGE}"/>' for x in (196, 452)]
    b += [f'<circle cx="{x}" cy="{y}" r="9" fill="#e2d3b4"/>' for x, y in ((226, 176), (250, 150), (280, 188), (388, 160), (420, 186), (400, 120), (236, 120), (330, 176))]
    b += [f'<rect x="500" y="34" width="112" height="60" rx="5" fill="#33413a" stroke="{WOOD}" stroke-width="5"/>', text(556, 60, '212', 24, '#fff'), text(556, 84, '40', 20, '#fff')]
    b += [player(262, 296, 7, '#a8492e', .84, 1, 12), player(344, 290, 6, '#2f2320', .82, -1, 60), player(414, 300, 5, '#c79a2b', .82, 1, 40)]
    b += [f'<rect x="22" y="308" width="156" height="11" fill="{WOOD}" stroke="{EDGE}"/><path d="M36 319 V344 M164 319 V344" stroke="{WOOD}" stroke-width="8"/>']
    b += [player(x, 344, n, h, .7, 1, -100, False) for x, n, h in ((44, 1, '#5a3a22'), (82, 2, '#2f2320'), (120, 3, '#c79a2b'), (158, 4, '#8a5a2b'))]
    b += [pile(700, 356, 15), person(('clara', dict(coat='#c2703a', hair='#26211f', h=128)), 606, 352, 1, 1, 20), person('oliver', 540, 366, 1, 1, 30), person('alice', 220, 400, 1, 1, 20)]
    b += [f'<rect x="{x}" y="{y}" width="112" height="30" rx="6" fill="{STONE}" stroke="{EDGE}" stroke-width="1.6"/>' for x, y in ((390, 366), (333, 400), (447, 400))]
    b += [person('abel', 474, 384, .74, -1, -20), text(420, 389, '1', 20, '#5a5348'), text(389, 422, '1', 20, '#5a5348'), text(503, 422, '1', 20, '#5a5348'), cat(612, 402, .7, look=-1)]
    save('2-square.svg', 800, 430, b, 'A square in front of a large wall with windows and two drainpipes. A board says 212 and 40. Three children with sticks and the shirts 5, 6 and 7 stand before the wall, and four sit on a bench. At the right is a pile of oranges, and at the front the great stair begins')

    # ---- 2: the layers, taken apart. Row j of a layer has the pairs with the larger number j+1
    b, r, x = [], 21, 34
    for m in range(1, 6):
        w = 2*r*m; mid = x+w/2-13
        for j in range(1, m+1):
            for i in range(1, j+1):
                b += [orange(mid+(i-(j+1)/2)*2*r, 214-(m-j)*1.74*r, r, f'{i} {j+1}')]
        b += [shirt(mid, 272, m+2, SHIRT[m+1], .95), text(mid, 330, m*(m+1)//2, 28)]
        if m < 5: b += [text(x+w+8, 330, '+', 26)]
        x += w+34
    assert {(i, j+1) for j in range(1, 6) for i in range(1, j+1)} == set(combinations(range(1, 7), 2))
    save('2-layers.svg', 800, 350, b, 'Five triangles of oranges with 1, 3, 6, 10 and 15 oranges. Under them are shirts with the numbers 3, 4, 5, 6 and 7. On each orange stand the numbers of the two other children of the team')

    # ---- 3: the stick on the stair
    b, a = [], (400, 34, 82, 52)
    on = [(n, 2) for n in range(2, 7)]
    for n, k in spots(9):
        f = '#f3dfa6' if (n, k) == (7, 3) else '#f4d3c4' if (n, k) in on else STONE
        b += [stone(*at(n, k, *a), 82, 48, '', 22, f)]
    p = [at(n, k, *a) for n, k in on]; (x1, y1), (x2, y2), (x3, y3) = p[0], p[-1], at(7, 3, *a)
    b += [f'<path d="M{x1+13} {y1-16} L{x2-6} {y2+8} Q{x2-14} {y2+26} {x2+8} {y3-8} L{x3+14} {y3+4}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{o}"/>' for c, w, o in ((WOOD, 34, .55), ('#fff', 3, .25))]
    b += [text(*(u+v for u, v in zip(at(n, k, *a), (0, 8), strict=True)), comb(n, k), 24 if (n, k) in on or (n, k) == (7, 3) else 20, INK if (n, k) in on or (n, k) == (7, 3) else '#7b7365') for n, k in spots(9)]
    b += [person('oliver', 716, 246, 1, -1, 40), person('alice', 92, 262, 1, 1, 20), cat(650, 250, .7)]
    save('2-stick.svg', 800, 476, b, 'The stair down to step eight with its numbers. A hockey stick lies on the 1, 3, 6, 10 and 15, which go down from the right edge to the left. Its bent blade lies on the 35')

    # ---- 4: the net
    from sums import NET
    b, w = [f'<rect width="800" height="440" fill="{SKY}"/><rect y="352" width="800" height="88" fill="{SEA}"/>'], 66
    for n in (8, 9, 10):
        b += [stone(400+(k-n/2)*w, 40+(n-8)*50, w, 46, comb(n, k), 19, STONE) for k in range(n+1)]
    X = [400+(k-5)*w for k in range(11)]
    b += ['<path d="M22 176 Q34 366 120 372 H680 Q766 366 778 176" fill="#fff" opacity=".55"/>']
    b += [f'<path d="M{22+i*33} {176 if i in (0, 23) else 190} L{60+i*29.6:.0f} 372" stroke="#8c9aa0" stroke-width="1"/>' for i in range(24)] + [f'<path d="M{26+j*5} {200+j*30} H{774-j*5}" stroke="#8c9aa0" stroke-width="1"/>' for j in range(6)]
    b += [f'<path d="M22 176 Q34 366 120 372 H680 Q766 366 778 176" fill="none" stroke="{WOOD}" stroke-width="5"/>']
    for k, m in enumerate(NET):
        for i in range(m):
            row, col = divmod(i, 3) if m > 3 else (0, i)
            inrow = min(3, m-row*3) if m > 3 else m
            b += [orange(X[k]+(col-(inrow-1)/2)*21, 360-row*20, 10.5)]
    b += [orange(300, 60, 10.5), orange(466, 110, 10.5), pelandrisk(96, 380, .95, 1, False), person('oliver', 760, 384, .95, -1, 40), person('alice', 714, 384, .95, -1, 60)]
    save('2-net.svg', 800, 440, b, 'The steps eight, nine and ten with their numbers. Below them hangs a net with many oranges. In the middle they lie in high heaps, and at the two ends there are none. Pelandrisk stands on the left, and Alice and Oliver on the right')

    # ---- the play, before it starts
    b, a = [f'<rect width="418" height="250" fill="{SKY}"/>'], (209, 26, 58, 36)
    b += [stone(*at(n, k, *a), 58, 34, '', 16, '#f3dfa6' if (n, k) == (6, 3) else '#f4d3c4' if k == 2 and 2 <= n <= 5 else STONE) for n, k in spots(7)]
    (x1, y1), (x2, y2), (x3, y3) = at(2, 2, *a), at(5, 2, *a), at(6, 3, *a)
    b += [f'<path d="M{x1+9} {y1-11} L{x2-4} {y2+5} Q{x2-10} {y2+18} {x2+6} {y3-4} L{x3+9} {y3+2}" fill="none" stroke="{WOOD}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round" opacity=".6"/>'] + [text(*(u+v for u, v in zip(at(n, k, *a), (0, 6), strict=True)), comb(n, k), 16) for n, k in spots(7) if (n, k) != (6, 3)] + [text(x3, y3+9, '?', 26, RED)]
    save('play-still.svg', 418, 250, b, 'A small stair with numbers. A hockey stick lies on 1, 3, 6 and 10, and under its blade is a question mark')
