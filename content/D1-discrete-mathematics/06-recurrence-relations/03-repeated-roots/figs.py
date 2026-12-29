"""The pictures of D1 6.3: the two children of a path, the quarters on a line, and the sample board."""
from kit import BLUE, GOLD, INK, RED, WOOD, cat, line, person, save, text

GRASS = '#b9cc9c'
LENGTH = {1: '#d8d0bd', 2: '#8f9ba6', 3: '#c4553b', 4: '#e0b13a', 5: '#6f9a58', 6: '#5a7fb0'}


def paths(n):
    """All paths of n steps with stones of any whole length."""
    return [()] if n == 0 else [(k, *p) for k in range(1, n+1) for p in paths(n-k)]


def path(p, x, y, u, h, edge=1.6):
    g, at = '', 0
    for k in p:
        g += f'<rect x="{x+at*u+1.2:.1f}" y="{y+1.2:.1f}" width="{k*u-2.4:.1f}" height="{h-2.4:.1f}" rx="{min(5, h/4):.1f}" fill="{LENGTH[k]}" stroke="{INK}" stroke-width="{edge}"/>'
        at += k
    return g


if __name__ == '__main__':
    # ---- 1: the two children of each path
    U, H, b = 40, 34, []
    b += [f'<rect x="{x}" y="12" width="{w}" height="366" rx="12" fill="{GRASS}" opacity=".45"/>' for x, w in ((14, 158), (232, 190), (498, 288))]
    left, mid = [((1,), 178)], [((1, 1), 86), ((2,), 270)]
    right = [((1, 1, 1), 40), ((1, 2), 132), ((2, 1), 224), ((3,), 316)]
    kids = lambda p: ((*p, 1), (*p[:-1], p[-1]+1))
    for (col, x0, u), (nxt, x1, _) in (((left, 73, U), (mid, 287, U)), ((mid, 287, U), (right, 582, U))):
        for p, y in col:
            for i, q in enumerate(kids(p)):
                y1 = dict(nxt)[q]
                b += [line(x0+sum(p)*u+8, y+H/2, x1-10, y1+H/2, RED if i else BLUE, 3, 'stroke-dasharray="7 5"' if i else '')]
    for col, x0 in ((left, 73), (mid, 287), (right, 582)):
        b += [path(p, x0, y, U, H) for p, y in col]
    b += [text(93, 360, '1', 28), text(327, 360, '3', 28), text(748, 206, '8', 28)]
    save('3-children.svg', 800, 390, b, 'One path of one step has two children of two steps, and these have four children of three steps. A full line leads to the child with one more short stone, a broken line to the child with a longer last stone. The boards have 1, 3 and 8 stones')

    # ---- 2: the quarters
    X, Y = lambda n: 90+n*98, lambda q: 330-q*37
    b = ['<rect width="800" height="400" fill="#fffdf7"/>', line(70, 330, 770, 330, INK, 2), line(X(0), 350, X(0), 24, INK, 2)]
    b += [line(X(0), Y(q), 770, Y(q), '#e4dcc8', 1.2) for q in range(1, 9)]
    b += [text(58, Y(q)+7, s, 22, '#6b665b') for q, s in ((2, '½'), (4, '1'), (6, '1½'), (8, '2'))]
    b += [line(X(0), Y(1), X(6.6), Y(7.6), GOLD, 4)]
    for n in range(1, 7):
        b += [line(X(n), Y(n), X(n), Y(n+1), RED, 4), line(X(n-1), Y(n), X(n), Y(n), RED, 2, 'stroke-dasharray="5 5"')] if n > 1 else []
        b += [f'<circle cx="{X(n)}" cy="{Y(n+1)}" r="9" fill="{BLUE}" stroke="{INK}" stroke-width="2"/>', text(X(n), 358, n, 22, '#6b665b')]
        b += [text(X(n)-8, Y(n+1)-18, ('½', '¾', '1', '1¼', '1½', '1¾')[n-1], 26, anchor='end')]
    b += [text(420, 388, 'n', 20, '#6b665b', extra='font-style="italic"')]
    save('3-quarters.svg', 800, 400, b, 'Six points at a half, three quarters, one, one and a quarter, one and a half and one and three quarters lie on a straight line. Each step goes up by the same piece')

    # ---- 3: the sample board
    board = sorted(paths(6), key=lambda p: (len(p), p))
    assert len(board) == 32 and sum(map(len, board)) == 112
    b = ['<rect width="800" height="470" fill="#efe4cc"/><rect y="404" width="800" height="66" fill="#d9b98a"/>']
    b += [f'<rect x="196" y="14" width="410" height="402" rx="5" fill="#6d4f30" stroke="{INK}" stroke-width="2.5"/><rect x="208" y="26" width="386" height="378" fill="#fbf6ea"/>']
    b += [path(p, 219+(i//16)*190, 34+(i % 16)*23, 29, 19, 1.1) for i, p in enumerate(board)]
    b += [f'<rect x="20" y="330" width="92" height="12" rx="4" fill="{WOOD}"/><path d="M30 342 V446 M102 342 V446" stroke="{WOOD}" stroke-width="7"/><path d="M40 296 H92 L86 330 H46 Z" fill="#8a8f96" stroke="{INK}" stroke-width="2"/><path d="M40 297 Q66 268 92 297" fill="none" stroke="{INK}" stroke-width="3"/><path d="M66 300 L84 262" stroke="#8a6436" stroke-width="5" stroke-linecap="round"/>']
    b += [person(('edmund', dict(coat='#4a5560')), 156, 446, 1.2, 1, -46)]
    b += [person('oliver', 656, 446, 1.2, -1, 8), person('alice', 744, 446, 1.2, -1, -40), cat(560, 456, .8)]
    b += [f'<path d="M604 384 h46 l-6 28 h-34 Z" fill="#c9a06a" stroke="{INK}" stroke-width="1.8"/><path d="M606 393 h42 M608 402 h38" stroke="#8a6436" stroke-width="1.6"/>']
    save('3-board.svg', 800, 470, b, 'A board as high as a door with 32 rows of little stones in six colours. Edmund stands on the left beside the glue pot, and Oliver with an empty basket, Alice and the cat on the right')

    # ---- the play, before it starts
    b = ['<rect width="420" height="150" fill="#fffdf7"/>', line(24, 96, 396, 96, INK, 3), f'<path d="M60 88 V104 M330 88 V104" stroke="{INK}" stroke-width="3"/>', text(60, 132, '2', 28), text(330, 132, '3', 28)]
    b += [f'<circle cx="60" cy="96" r="13" fill="{BLUE}" stroke="{INK}" stroke-width="2"/><circle cx="222" cy="96" r="13" fill="{RED}" stroke="{INK}" stroke-width="2"/>', line(204, 60, 120, 60, RED, 4), f'<path d="M132 50 L116 60 L132 70" fill="none" stroke="{RED}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>']
    save('play-still.svg', 420, 150, b, 'A line from 2 to 3. A blue point stands on 2, and a red point moves towards it')
