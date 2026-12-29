"""The pictures of D1 6.1: the queue, the foot on the last stone, the rabbits, and the barge with the red stones."""
from itertools import product

from kit import GOLD, GREEN, INK, SKIN, cat, line, person, save, text

GREY, SLATE, REDSTONE = '#c9c3b4', '#8f9ba6', '#c4553b'
WALL, LANE, GRASS, SKY = '#efe4cc', '#d9cdb4', '#b9cc9c', '#e6f1f5'
NAVY = '#26365e'


def stone(x, y, w, h, c, extra=''):
    """One stone seen from above; (x, y) is its upper left corner."""
    return f'<rect x="{x+1.5:.1f}" y="{y+1.5:.1f}" width="{w-3:.1f}" height="{h-3:.1f}" rx="5" fill="{c}" stroke="{INK}" stroke-width="1.6" {extra}/>'


def path(p, x, y, u, h, colours=None):
    """A pattern of stones from left to right. A stone of length k is k*u wide."""
    g, at = '', 0
    for i, k in enumerate(p):
        g += stone(x+at*u, y, k*u, h, colours[i] if colours else (GREY if k == 1 else SLATE))
        at += k
    return g


def paths(n):
    return [p for k in range(n+1) for p in product((1, 2), repeat=k) if sum(p) == n]


def edmund(x, y, s=1.0, look=1, arm=None):
    return person(('edmund', dict(coat='#4a5560')), x, y, s, look, arm)


def fendrisk(x, y, s=1.0, look=1, arm=-50):
    """The officer of the flags: a thin man in a long blue coat with a flat cap."""
    return person(('officer', dict(h=146, coat=NAVY, hair='#d9d4c8', legs='#3b3a36')), x, y, s, look, arm)


def lommisk(x, y, s=1.0, look=1):
    """The head of the laundry. The basket hides her face."""
    g = person(('clara', dict(h=126, coat='#5f86a8', hair='#5a4632')), 0, 0, 1, 1, 6)
    pile = ''.join(f'<path d="M{16+i%2*3} {-92-i*13} q26 {-9-i%3*2} 56 0 q5 7 0 13 q-28 5 -56 0 q-5 -7 0 -13 Z" fill="{c}" stroke="{INK}" stroke-width="1.2"/>' for i, c in enumerate(('#fff', '#dfe9f0', '#fff', '#f3e3c4', '#fff', '#d9e4ec')))
    basket = f'<path d="M10 -96 H80 L72 -52 H18 Z" fill="#c9a06a" stroke="{INK}" stroke-width="2"/><path d="M12 -84 H78 M14 -72 H76 M16 -62 H74" stroke="#8a6436" stroke-width="2"/><path d="M8 -96 H82" stroke="#8a6436" stroke-width="6" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}{pile}{basket}<circle cx="42" cy="-72" r="5" fill="{SKIN}"/></g>'


def clerk(x, y, s=1.0, look=1):
    """The clerk who signs for the mayor, with a form."""
    return person(('edmund', dict(h=128, coat='#2b2a2e', hair='#b9a27a')), x, y, s, look, -10) + f'<g transform="translate({x} {y}) scale({s*look} {s})"><rect x="0" y="-84" width="13" height="66" fill="#2b2a2e"/><path d="M-13 -86 L12 -34" stroke="{GOLD}" stroke-width="4"/><rect x="38" y="-98" width="26" height="34" rx="2" fill="#fff" stroke="{INK}" stroke-width="1.3" transform="rotate(8 50 -80)"/><path d="M43 -86 H59 M43 -79 H59" stroke="{INK}" stroke-width="1.4"/></g>'


def rabbit(x, y, s=1.0, c='#8a6a4c', look=1):
    """A sitting rabbit; (x, y) is the middle of its base."""
    g = f'<path d="M3 -33 C-2 -54 4 -60 7 -57 C11 -50 10 -40 9 -32 Z M10 -32 C10 -52 17 -58 20 -54 C22 -46 17 -36 15 -30 Z" fill="{c}" stroke="{INK}" stroke-width="1.2"/><circle cx="-19" cy="-7" r="6.5" fill="#fff" stroke="{INK}" stroke-width="1"/>'
    g += f'<path d="M-17 0 C-24 -18 -10 -30 2 -25 C10 -18 13 -8 12 0 Z" fill="{c}" stroke="{INK}" stroke-width="1.2"/><circle cx="11" cy="-26" r="10.5" fill="{c}" stroke="{INK}" stroke-width="1.2"/><path d="M4 0 h11 M-14 0 h13" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/><circle cx="14" cy="-28" r="1.8" fill="{INK}"/><circle cx="21" cy="-25" r="1.8" fill="#d98a8a"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look} {s})">{g}</g>'


def pair(x, y, small):
    s, c = (.56, '#e6d3b5') if small else (.92, '#8a6a4c')
    return rabbit(x+13*s, y-3, s, c, -1) + rabbit(x-13*s, y, s, c)


def shoe(x, y, s=1.0):
    """A shoe from above, on a stone; (x, y) is its middle."""
    return f'<g transform="translate({x} {y}) scale({s}) rotate(90)"><path d="M-9 26 C-13 8 -13 -14 -5 -26 C4 -32 13 -22 12 -8 C11 4 9 12 9 26 C6 32 -6 32 -9 26 Z" fill="#7a4a2b" stroke="{INK}" stroke-width="1.8"/><path d="M-6 6 C-2 2 5 2 8 6 L8 25 C5 29 -5 29 -7 25 Z" fill="#d9a41c" stroke="{INK}" stroke-width="1.2"/></g>'


if __name__ == '__main__':
    # ---- 1: the queue
    b = [f'<rect width="800" height="430" fill="{SKY}"/><rect y="336" width="800" height="94" fill="{LANE}"/>']
    b += [f'<rect x="16" y="70" width="300" height="276" fill="{WALL}" stroke="{INK}" stroke-width="2"/><path d="M0 74 L166 6 L332 74 Z" fill="#c2643c" stroke="{INK}" stroke-width="2"/><rect x="34" y="92" width="264" height="44" rx="4" fill="#5a4632" stroke="{INK}" stroke-width="2"/>', path((1, 2, 1, 2, 1, 1), 54, 100, 28, 28)]
    b += [f'<rect x="42" y="160" width="86" height="186" fill="#7a5830" stroke="{INK}" stroke-width="2"/><circle cx="116" cy="258" r="5" fill="{GOLD}"/>']
    b += [f'<rect x="196" y="164" width="96" height="74" fill="#cfe3ec" stroke="{INK}" stroke-width="2"/>', line(244, 164, 244, 238, INK, 1.5), cat(270, 237, .6)]
    b += [path((1, 2, 1, 2, 1, 2, 1), 20, 368, 38, 38), line(0, 346, 800, 346, '#b8a988', 1.5)]
    b += [edmund(176, 392, 1.25, 1, 66)]
    b += [f'<g stroke="{SKIN}" stroke-width="3.4" stroke-linecap="round">' + ''.join(f'<path d="M206 256 l{dx} {dy}"/>' for dx, dy in ((-11, -8), (-6, -14), (0, -16), (6, -14), (12, -7))) + '</g>']
    b += [lommisk(404, 398, 1.25, -1), person('oliver', 252, 414, 1.12, 1, -40), clerk(476, 402, 1.2, -1)]
    looks = [('#7a4a72', '#a9a39a', 118, 'clara'), ('#8a5a3c', '#5a4632', 134, 'edmund'), ('#4d7c5a', '#2f2320', 108, 'clara'), ('#6f6a88', '#b5702f', 128, 'edmund'), ('#c79a2b', '#3a2c20', 116, 'clara'), ('#5b6f8f', '#8d8a86', 130, 'edmund')]
    b += [person((w, dict(h=h, coat=c, hair=hair)), 540+i*49, 392-i*7, 1.12-i*.05, -1, -75) for i, (c, hair, h, w) in reversed(list(enumerate(looks)))]
    save('1-queue.svg', 800, 430, b, 'In front of a shop with stones on its sign, Edmund holds up one hand with five fingers. A woman comes to him behind a laundry basket that is higher than her head. Behind her are a clerk with a form and a long queue')

    # ---- 2: the foot on the last stone
    U, H, b = 58, 46, []
    left, right = [p for p in paths(5) if p[-1] == 1], [p for p in paths(5) if p[-1] == 2]
    assert (len(left), len(right)) == (5, 3)
    b += [f'<rect x="20" y="16" width="362" height="368" rx="12" fill="{GRASS}" opacity=".45"/><rect x="418" y="16" width="362" height="368" rx="12" fill="{GRASS}" opacity=".45"/>']
    for col, x0 in ((left, 56), (right, 454)):
        for r, p in enumerate(col):
            y = 44+r*66
            b += [path(p, x0, y, U, H, [GREY if k == 1 else SLATE for k in p[:-1]]+['#f0c75e'])]
    b += [shoe(56+4.5*U, 44+H/2, .8), shoe(454+4*U, 44+H/2, .8)]
    b += [text(602, 300, '5 + 3 = 8', 40), cat(602, 372, .9)]
    save('1-foot.svg', 800, 400, b, 'Eight paths of five steps. On the left five of them end in a short yellow stone, on the right three end in a long yellow stone. A shoe stands on the first yellow stone of each side')

    # ---- 3: the rabbits
    rows = [[(0, True, None)]]
    for _ in range(5):
        new = []
        for i, (_, small, _) in enumerate(rows[-1]):
            new.append((0, False, i))
            if not small: new.append((0, True, i))
        rows.append(new)
    assert [len(r) for r in rows] == [1, 1, 2, 3, 5, 8]
    X = lambda r, i: 60+(i+.5)*(660/len(rows[r]))
    b = [f'<rect width="800" height="500" fill="{GRASS}" opacity=".4"/><rect x="726" y="10" width="64" height="480" rx="6" fill="#9a7142" stroke="{INK}" stroke-width="2"/>']
    for r in range(1, 6):
        b += [line(X(r-1, src), 68+(r-1)*80, X(r, i), 30+r*80, '#6f8a4d' if not small else GOLD, 2.2, '' if not small else 'stroke-dasharray="5 5"') for i, (_, small, src) in enumerate(rows[r])]
    for r, row in enumerate(rows):
        b += [pair(X(r, i), 68+r*80, small) for i, (_, small, _) in enumerate(row)] + [text(758, 62+r*80, len(row), 34, '#fff')]
    save('1-rabbits.svg', 800, 500, b, 'Six rows of rabbit pairs with 1, 1, 2, 3, 5 and 8 pairs. Large dark pairs stay, and each of them has one small light pair more in the next row')

    # ---- 4: the barge
    b = ['<rect width="800" height="420" fill="#f3d9b8"/><circle cx="640" cy="178" r="46" fill="#f0a24a"/><rect y="190" width="800" height="230" fill="#8fb4c2"/>', '<path d="M0 190 C40 168 120 168 170 190 Z" fill="#9db08a"/>']
    b += [f'<path d="M{x} {y} h{w}" stroke="#f3d9b8" stroke-width="3" stroke-linecap="round"/>' for x, y, w in ((600, 212, 80), (616, 226, 52), (626, 240, 30), (380, 214, 40), (720, 262, 36))]
    b += [f'<path d="M250 262 H760 C752 320 726 344 700 350 H306 C278 340 258 306 250 262 Z" fill="#6d4f30" stroke="{INK}" stroke-width="2.5"/><path d="M250 262 H762" stroke="#c79a2b" stroke-width="7"/>']
    for r, n in enumerate((4, 4, 3)):
        for i in range(n): b += [stone(318+i*88+r*20, 226-r*34, 86, 34, REDSTONE if (i+r) % 2 else SLATE)]
    b += [person(('magnus', dict(h=140, coat='#8a7a55', hair='#5a4632')), 712, 264, .98, -1, 20)]
    b += [f'<path d="M0 330 H250 V420 H0 Z" fill="#a89a80" stroke="{INK}" stroke-width="2"/><path d="M0 352 H250 M60 330 V352 M150 330 V352 M210 330 V352" stroke="{INK}" stroke-width="1"/>']
    b += [fendrisk(48, 330, 1.12, 1, 24), edmund(120, 332, 1.08, 1, -30), person('oliver', 176, 334, 1.08, 1, 74), line(184, 211, 206, 203, GOLD, 4), person('alice', 226, 334, 1.05, 1, -10)]
    save('1-barge.svg', 800, 420, b, 'Evening. A barge with a pile of long stones comes to the mole. Half of the stones are grey, and half are red. Fendrisk, Edmund, Oliver and Alice look at them')

    # ---- the play, before it starts
    b = ['<rect width="420" height="170" fill="#fffdf7"/>', line(210, 14, 210, 156, '#a89878', 1.5)]
    for x0, col in ((24, ((1, 1, 1), (2, 1))), (246, ((1, 2),))):
        for r, p in enumerate(col): b += [path(p, x0, 26+r*50, 50, 38, [GREY if k == 1 else SLATE for k in p[:-1]]+['#f0c75e'])]
    b += [text(321, 122, '?', 40, GREEN)]
    save('play-still.svg', 420, 170, b, 'Three paths of three steps. Two of them end in a short yellow stone, and one ends in a long one')
