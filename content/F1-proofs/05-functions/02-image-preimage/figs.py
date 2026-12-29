"""The pictures of F1 5.2: the notice in the foyer, the hook D9 from near, and the way there and back."""
from kit import GOLD, INK, PAPER, RED, arrow, person, save, text

RAIL, WALL, FLOOR = '#8a5a33', '#e9dcc3', '#b08a5b'
COLS = ['#7a4a3a', '#5b6b4a', '#8a8d92', '#3f5f8f', '#a5562f', '#6b5b8c', '#4a4a55', '#b9975b', '#2f6b5e', '#9b2f3f']


def hook(x, y, c=INK, s=1.0): return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 v7 q0 7 6 7 q6 0 5 -6" fill="none" stroke="{c}" stroke-width="2.6" stroke-linecap="round"/><circle r="2.6" fill="{c}"/></g>'


def coat(x, y, s=1.0, c='#7a4a3a', turn=0, pin=False, ink=False, fur=False):
    """A coat; (x, y) is the loop at its collar, from which it hangs. It is about 60 wide and 100 high."""
    g = f'<path d="M-9 4 L-24 12 L-31 58 L-20 61 L-15 34 L-19 100 H19 L15 34 L20 61 L31 58 L24 12 L9 4 Q0 12 -9 4 Z" fill="{c}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/><path d="M0 10 V100 M-15 34 L-14 26 M15 34 L14 26" stroke="{INK}" stroke-width="1.2" fill="none"/>'
    g += ''.join(f'<circle cx="5" cy="{v}" r="2.3" fill="{GOLD}" stroke="{INK}" stroke-width=".8"/>' for v in (30, 46, 62, 78))
    if fur: g += f'<path d="M-13 6 Q-18 16 -9 20 Q-3 24 0 16 Q3 24 9 20 Q18 16 13 6 Q0 18 -13 6 Z" fill="#efe6d2" stroke="{INK}" stroke-width="1.4"/>'
    if pin: g += f'<path d="M-9 13 l2 5 l5 .4 l-4 3.4 l1.4 5 l-4.4 -2.8 l-4.4 2.8 l1.4 -5 l-4 -3.4 l5 -.4 Z" fill="#f4f1e8" stroke="{INK}" stroke-width="1"/>'
    if ink: g += '<path d="M22 49 q5 -4 7 1 q3 3 -1 5 q-4 4 -6 0 q-4 -3 0 -6 Z" fill="#14161c"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({s})">{g}</g>'


def rail(x, y, w, n, letter=None):
    g = f'<rect x="{x}" y="{y-7}" width="{w}" height="12" rx="3" fill="{RAIL}" stroke="{INK}" stroke-width="1.6"/>'
    if letter: g += f'<circle cx="{x-15}" cy="{y}" r="13" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>'+text(x-15, y+6, letter, 17)
    return g+''.join(hook(x+w*(i+.5)/n, y+3) for i in range(n))



def star(x, y, s, c='#f4f1e8'): return f'<path transform="translate({x} {y}) scale({s})" d="M0 -9 l2.6 6 l6.4 .6 l-4.8 4.3 l1.5 6.3 l-5.7 -3.4 l-5.7 3.4 l1.5 -6.3 l-4.8 -4.3 l6.4 -.6 Z" fill="{c}" stroke="{INK}" stroke-width="1.4"/>'


def letter(x, y, w=26): return f'<rect x="{x-w/2}" y="{y-w*.32}" width="{w}" height="{w*.64}" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/><path d="M{x-w/2} {y-w*.32} L{x} {y+w*.08} L{x+w/2} {y-w*.32}" fill="none" stroke="{INK}" stroke-width="1.5"/>'


if __name__ == '__main__':
    # ---- 1: the foyer
    b = [f'<rect width="760" height="430" fill="#efe0c8"/><rect y="330" width="760" height="100" fill="#a4564a"/><path d="M0 330 H760" stroke="{INK}" stroke-width="2"/>']
    b += [f'<rect x="{x}" y="0" width="34" height="330" fill="#d9c49c" stroke="{INK}" stroke-width="1.8"/><rect x="{x-7}" y="316" width="48" height="16" fill="#c9b184" stroke="{INK}" stroke-width="1.8"/>' for x in (24, 702)]
    b.append(f'<rect x="286" y="22" width="188" height="150" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
    b += [f'<path d="M304 {v} H{e}" stroke="{RED}" stroke-width="3.4"/>' for v, e in ((52, 452), (68, 440), (84, 456), (152, 430))]
    b += [text(372, 135, 'D9', 46, RED)]+[f'<path d="M{x} 104 V124" stroke="{RED}" stroke-width="6" stroke-linecap="round"/><circle cx="{x}" cy="135" r="3.6" fill="{RED}"/>' for x in (424, 438, 452)]
    pins = [(294+34.5*i, 29) for i in range(6)]+[(294+43*i, 165) for i in range(5)]
    assert len(pins) == 11
    b += [f'<circle cx="{x:.0f}" cy="{y}" r="3.6" fill="{GOLD}" stroke="{INK}"/>' for x, y in pins]
    folk = [('nell', 112, 1, -8, '#6b5b8c', '#5a4632'), ('dealer', 218, -1, None, '#5b6b4a', '#5a4632'), ('clara', 330, 1, 4, '#3f5f8f', '#a9a39a'), ('edmund', 436, -1, -30, '#7a4a3a', '#7b4b2a'), ('bernard', 544, 1, None, '#4a5560', '#dcdcdc'), ('nell', 648, -1, 10, '#2f6b5e', '#c98a2b')]
    for who, x, look, arm, c, hair in folk:
        b += [person((who, dict(coat=c, hair=hair)), x, 404, 1.24, look, arm), star(x-7*look, 404-(78 if who != 'clara' else 70)*1.24, .75)]
    save('1-notice.svg', 760, 430, b, 'The foyer of the opera. A notice with eleven pins hangs on the wall, and on it in red is D9 with three exclamation marks. Below it stand six Friends of the Opera with a star in the lapel, and each of them looks askance at the sleeve of a neighbour')

    # ---- 2: the hook from near
    b = [f'<rect width="760" height="430" fill="{WALL}"/><rect y="30" width="760" height="34" fill="{RAIL}" stroke="{INK}" stroke-width="2"/>']
    b += [coat(76, 70, 3.5, COLS[6], turn=3), coat(700, 70, 3.5, COLS[2], turn=-3), hook(76, 58, s=2), hook(700, 58, s=2)]
    b += [person('oliver', 560, 520, 1.9, -1, 34), coat(700, 70, 3.5, COLS[2], turn=-3), hook(700, 58, s=2)]
    b += [coat(410, 84, 3.1, COLS[0], turn=-5, ink=True), coat(330, 84, 3.1, COLS[8], turn=17, pin=True), hook(368, 58, s=2.4)]
    b += [f'<rect x="336" y="6" width="60" height="32" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>', text(366, 30, 'D9', 23)]
    save('2-hook.svg', 760, 430, b, 'The hook D9. A green coat with a star in its lapel is pushed to one side. Behind it hangs a brown coat without a star, and on its cuff is a blot of ink. Oliver looks out from between the coats')

    # ---- 3: there and back
    b = [f'<rect width="760" height="420" fill="{WALL}"/>', f'<rect x="16" y="14" width="352" height="392" rx="8" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/><rect x="392" y="14" width="352" height="392" rx="8" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>']
    F = [(0, 3, True, 0), (1, 5, True, 0), (2, 8, True, 1)]
    G = [(0, 3, True, 0), (1, 5, True, 0), (2, 0, False, 0), (3, 8, True, 1), (4, 9, False, 1)]
    for x, items, step, back in ((16, F, 92, False), (392, G, 66, True)):
        X = lambda i: x+176+(i-(len(items)-1)/2)*step
        H = lambda j: x+106+j*140
        b.append(f'<rect x="{x+40}" y="{292}" width="272" height="12" rx="3" fill="{RAIL}" stroke="{INK}" stroke-width="1.5"/>')
        b += [hook(H(j)-2, 306, s=1.4)+text(H(j)+3, 356, 'AB'[j], 20) for j in range(2)]
        for i, c, p, j in items:
            b.append(coat(X(i), 34, 1.02, COLS[c], pin=p))
            e = H(j)+(X(i)-H(j))*.16
            b.append(arrow(e, 284, X(i), 146, INK, 3, 13) if back else arrow(X(i), 146, e, 284, INK, 3, 13))
        b.append(text(x+176, 390, str(len(items)), 24))
    save('3-back.svg', 760, 420, b, 'On the left three coats with a star, and arrows go from them to two hooks A and B. On the right the arrows go back from the same two hooks to five coats. Two of these have no star')

    # ---- the play, standing still
    H = [[1, 1], [1, 0], [0, 0], [1, 0, 0], [], [0]]
    b = [f'<rect width="420" height="236" fill="{WALL}"/><rect x="8" y="50" width="404" height="9" rx="3" fill="{RAIL}" stroke="{INK}" stroke-width="1.4"/>']; n = 0
    for j, L in enumerate(H):
        x = 42+67*j; b += [text(x-22, 44, 'ABCDEF'[j], 16), hook(x-2, 57, s=.9)]
        if j in (0, 3): b.append(letter(x+8, 34, 28))
        for i, w in enumerate(L): b.append(coat(x-3+i*7, 66+i*34, .86, COLS[(3, 5, 8, 0, 4, 2, 9, 1, 6, 7)[n]])); b += [star(x-3+i*7, 66+i*34+(24 if i+1 < len(L) else 56), 1.15)]*w; n += 1
    save('play-still.svg', 420, 236, b, 'Six hooks A to F with ten coats. Four of the coats have a star. On the hooks A and D lies a letter')
