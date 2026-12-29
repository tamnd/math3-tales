"""The pictures of D11 2.1. The numbers of the game are the ones of sums.py."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SKIN, SOFT, cat, line, person, save, text
from sums import SUMS, THIRD

CORAL = '#a8202e'
CUPS = ('#4f7f9b', '#d9a41c', '#8c5a78', '#5f8f6b', '#c26a3a', '#6b6aa0', '#b04a5a')


def talbrisk(x, y, s=1.0, look=1, arm=(40, -128)):
    """The host: long and thin, a red coat with brass buttons, and a hat that is too large."""
    (ax, ay), g = arm, ''
    g += '<path d="M-6 -40 V-3 H1 M7 -40 V-3 H14" fill="none" stroke="#3b3a36" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M-9 -128 H9 L14 -42 H-14 Z" fill="{CORAL}" stroke="{CORAL}" stroke-width="6" stroke-linejoin="round"/>' + ''.join(f'<circle cx="{5+i*.8}" cy="{-120+15*i}" r="2.3" fill="{GOLD}"/>' for i in range(5))
    g += f'<path d="M6 -122 L{ax} {ay}" stroke="{PAPER}" stroke-width="11" stroke-linecap="round"/><path d="M6 -122 L{ax} {ay}" stroke="{CORAL}" stroke-width="8" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="4.6" fill="{SKIN}"/>'
    g += f'<ellipse cx="0" cy="-148" rx="12" ry="16" fill="{SKIN}"/><path d="M11 -150 l8 5 l-8 2 Z" fill="{SKIN}"/><circle cx="3" cy="-149" r="1.7" fill="{INK}"/><circle cx="9" cy="-149" r="1.7" fill="{INK}"/><ellipse cx="7" cy="-138" rx="3" ry="2.4" fill="#7a2a2a"/>'
    g += f'<path d="M-22 -156 L-25 -198 C-10 -205 14 -205 28 -198 L24 -156 Z" fill="#2b2a2e" stroke="{INK}"/><path d="M-22 -162 H24" stroke="{CORAL}" stroke-width="6"/><path d="M-36 -154 H38" stroke="#2b2a2e" stroke-width="6" stroke-linecap="round"/>'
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


def cup(x, y, up, c, s=1.0):
    """A cup on the table, upright or upside down; (x, y) is the middle of its foot on the table."""
    if up: g = f'<path d="M26 -56 C52 -58 50 -20 20 -22" fill="none" stroke="{INK}" stroke-width="9"/><path d="M26 -56 C52 -58 50 -20 20 -22" fill="none" stroke="{c}" stroke-width="6"/><path d="M-32 -68 L-19 -3 H19 L32 -68 Z" fill="{c}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/><ellipse cy="-68" rx="32" ry="7" fill="#f6efe0" stroke="{INK}" stroke-width="2"/>'
    else: g = f'<path d="M26 -16 C52 -14 50 -52 20 -50" fill="none" stroke="{INK}" stroke-width="9"/><path d="M26 -16 C52 -14 50 -52 20 -50" fill="none" stroke="{c}" stroke-width="6"/><path d="M-32 -3 L-19 -66 H19 L32 -3 Z" fill="{c}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/><path d="M-13 -66 V-72 H13 V-66" fill="{c}" stroke="{INK}" stroke-width="2"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})">{g}</g>'


def shelf(x, y, w, n):
    """A shelf with n small cups, no two of them side by side alike."""
    step = w/n
    return f'<rect x="{x}" y="{y}" width="{w}" height="7" fill="#8a5a2b"/>' + ''.join(cup(x+step*(i+.5), y, i % 3 != 1, CUPS[(3*i+int(y)) % 7], .34+.05*(i % 3)) for i in range(n))


def prize(x, y, c=GREEN, s=1.0):
    """A lamp of Edmund & Sons on a chain, with a shade and a brown label; (x, y) is the hook."""
    g = f'<path d="M0 0 V22" stroke="{INK}" stroke-width="2.4"/><circle cy="50" r="9" fill="#ffe79a" stroke="{GOLD}"/><path d="M-10 22 H10 L26 50 H-26 Z" fill="{c}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/><path d="M20 50 L27 64" stroke="{INK}"/><rect x="18" y="62" width="25" height="13" fill="#c08a4e" stroke="{INK}" transform="rotate(12 28 66)"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def lump(x, y, c='#fff', s=1.0):
    return f'<rect x="{x-9*s:.1f}" y="{y-9*s:.1f}" width="{18*s:.1f}" height="{18*s:.1f}" rx="{2.5*s:.1f}" fill="{c}" stroke="{INK}" stroke-width="{1.6*s:.1f}"/>'


if __name__ == '__main__':
    # ---- 1: the hall
    b = ['<rect width="800" height="460" fill="#efdcb8"/><path d="M0 330 H800 V460 H0 Z" fill="#9a7450"/>', *(line(0, y, 800, y, '#7d5c3e', 1.8) for y in (352, 382, 418))]
    b += [shelf(170, 58, 400, 11), shelf(170, 112, 400, 11), shelf(170, 166, 400, 11)]
    b += ['<path d="M640 40 H770 V210 H640 Z" fill="#22304d" stroke="#8a5a2b" stroke-width="8"/><path d="M640 150 H770 V210 H640 Z" fill="#2f4f6e"/><path d="M705 40 V210 M640 125 H770" stroke="#8a5a2b" stroke-width="5"/><circle cx="742" cy="78" r="11" fill="#f7e9b8"/>']
    # the stove with the urn, the slate and the lamp
    b += [f'<path d="M34 0 V150" stroke="#3b3a36" stroke-width="15"/><rect x="8" y="186" width="66" height="146" rx="6" fill="#4b4a4c" stroke="{INK}" stroke-width="2"/><rect x="20" y="262" width="42" height="36" rx="3" fill="#f0a43c" stroke="{INK}" stroke-width="2"/><path d="M18 186 C10 140 72 140 64 186 Z" fill="#c9862f" stroke="{INK}" stroke-width="2"/><path d="M62 172 h12 v9" fill="none" stroke="{INK}" stroke-width="4"/>']
    b += [prize(122, 58, s=.95), '<rect x="88" y="146" width="70" height="98" fill="#33403c" stroke="#8a5a2b" stroke-width="6"/>', *(text(103+20*(i % 3)+(20 if i == 9 else 0), 170+20*(i//3), i+1, 14, '#fff') for i in range(10))]
    b += ['<rect x="170" y="296" width="490" height="16" fill="#b98a55" stroke="#6b4526" stroke-width="2"/><path d="M196 312 V398 M634 312 V398" stroke="#6b4526" stroke-width="12"/>', *(cup(216+67*i, 296, False, CUPS[i], 1.02) for i in range(7))]
    b += ['<path d="M150 350 V424 M400 350 V424 M680 350 V424" stroke="#c79a2b" stroke-width="6" stroke-linecap="round"/><path d="M150 358 C220 396 330 396 400 358 C470 396 610 396 680 358" fill="none" stroke="#a8202e" stroke-width="5"/>']
    b += [champion(730, 418, 1.2, -1, (30, -72)), talbrisk(104, 432, .96, 1, (44, -140)), person('oliver', 268, 444, 1.16, 1, -50), person('alice', 330, 446, 1.13, 1, 40), person('abel', 208, 442, 1.06, 1, -56), cat(470, 446, 1.0)]
    save('1-hall.svg', 800, 460, b, 'A room with shelves full of small cups. On a long table behind a rope stand seven cups as large as buckets, all of them upside down. On the left the host, a stove with an urn, and a slate with the numbers 1 to 10 under a lamp with a green shade. On the right, by the window, a person in white with a stick turns away. The children stand in front of the rope')

    # ---- 2: the third game on the slate
    rows = [list(range(1, 11)), [8, 1, 3, 4, 5, 6, 7, 8, 9], [8, 1, 3, 1, 1, 1], [8, 2, 1, 1, 1], [8, 1], [7]]
    assert [sorted(r) for r in rows] == [THIRD[i] for i in (0, 1, 4, 5, 8, 9)]
    b = ['<rect x="14" y="12" width="692" height="436" fill="#33403c" stroke="#8a5a2b" stroke-width="14"/>']
    for i, row in enumerate(rows):
        y = 68+68*i
        for j, n in enumerate(row):
            x = 84+61*j
            first = i and j == 0 and n == 8
            if first: b += [f'<circle cx="{x}" cy="{y-9}" r="25" fill="none" stroke="{GOLD}" stroke-width="3.5"/>']
            if i == 0 and n in (2, 10): b += [line(x-18, y+7, x+18, y-25, '#ff9d7a', 4)]
            if i == 4 and n == 1: b += [f'<rect x="{x-22}" y="{y-34}" width="44" height="48" fill="none" stroke="#ff9d7a" stroke-width="3.5" stroke-dasharray="7 6"/>']
            b += [text(x, y, n, 31, '#fff')]
    b += ['<path d="M640 306 C654 330 650 356 640 372" fill="none" stroke="#e8e2d0" stroke-width="2.4"/><rect x="600" y="372" width="74" height="42" rx="9" fill="#e9c46a" stroke="#8a5a2b" stroke-width="2"/><circle cx="620" cy="388" r="4" fill="#b98a2c"/><circle cx="646" cy="398" r="5" fill="#b98a2c"/><circle cx="656" cy="384" r="3" fill="#b98a2c"/>']
    save('1-game.svg', 720, 460, b, 'A slate with six rows of numbers. The first one goes from 1 to 10, and the 2 and the 10 are crossed out. In the next rows an 8 in a ring stands in front. In the fifth row there are only the 8 and a 1. In the last row is a 7')

    # ---- 3: seven lumps and four lumps
    b = ['<rect width="760" height="360" fill="#efe3cd"/>']
    b += [f'<ellipse cx="{x}" cy="196" rx="112" ry="126" fill="#fff" stroke="{BLUE}" stroke-width="4"/><ellipse cx="{x}" cy="196" rx="86" ry="100" fill="none" stroke="{SOFT}" stroke-width="2"/>' for x in (138, 384)]
    for i in range(4):
        y = 126+44*i
        b += [f'<path d="M112 {y} H384" stroke="{RED}" stroke-width="3" stroke-dasharray="8 6"/>', lump(112, y, s=1.35), lump(384, y, s=1.35)]
    b += [lump(174, y, '#ffe79a', 1.35) for y in (148, 196, 244)]
    b += [text(138, 48, 7, 34), text(384, 48, 4, 34), f'<path d="M522 196 h40" stroke="{INK}" stroke-width="4"/><path d="M576 196 l-18 -10 v20 Z" fill="{INK}"/>']
    b += [f'<ellipse cx="664" cy="112" rx="74" ry="66" fill="#fff" stroke="{BLUE}" stroke-width="4"/>', *(lump(x, 112, '#ffe79a', 1.35) for x in (628, 664, 700)), text(664, 34, 3, 34)]
    b += [*(lump(620+30*(i % 4), 262+28*(i//4), s=1.2) for i in range(8)), f'<path d="M592 268 C596 356 736 356 740 268" fill="#8fb4c8" fill-opacity=".55" stroke="{INK}" stroke-width="3"/>']
    save('1-sugar.svg', 760, 360, b, 'Two saucers with 7 and 4 lumps of sugar. Four broken lines join one lump on the left with one on the right. Three yellow lumps on the left have no partner. On the right side the three yellow lumps lie on one saucer, and the eight others are in a bowl')

    # ---- 4: the sums in pairs
    b = []
    for i, n in enumerate(SUMS):
        y = 34+32*i
        b += [text(46, y+7, n, 22, INK)]
        for k in range(n//2):
            x = 86+23.5*k
            b += [f'<rect x="{x-9}" y="{y-12}" width="18" height="24" rx="6" fill="#dfe7ee" stroke="#8aa0b4" stroke-width="1.2"/><circle cx="{x}" cy="{y-5.5}" r="4.4" fill="{BLUE}"/><circle cx="{x}" cy="{y+5.5}" r="4.4" fill="{BLUE}"/>']
        x = 86+23.5*(n//2)
        b += [f'<path d="M{x} {y-9} l8 9 l-8 9 l-8 -9 Z" fill="{RED}"/>']
    save('1-sums.svg', 760, 356, b, 'Ten rows of dots with the sums 55, 51, 43, 31, 15, 13, 11, 9, 9 and 7. The dots lie in pairs, and at the end of each row is one red diamond without a partner')

    # ---- the still picture of the play
    b = ['<rect x="7" y="7" width="404" height="278" fill="#33403c" stroke="#8a5a2b" stroke-width="10"/>', f'<circle cx="354" cy="56" r="28" fill="none" stroke="{GOLD}" stroke-width="3.5"/>', text(354, 68, 4, 34, '#fff')]
    for i, n in enumerate(range(1, 7)):
        x, y = 82+84*(i % 3), 140+84*(i//3)
        b += [f'<rect x="{x-32}" y="{y-34}" width="64" height="64" rx="10" fill="{"#5b6d66" if n in (2, 6) else "#3f4f4a"}" stroke="{"#ff9d7a" if n in (2, 6) else "#8fa39c"}" stroke-width="{4 if n in (2, 6) else 2}"/>', text(x, y+10, n, 32, '#fff')]
    save('play-still.svg', 418, 292, b, 'A slate with the numbers 1 to 6. The 2 and the 6 are chosen. In a ring stands the number that one wants, 4')
