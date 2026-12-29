"""The pictures of F1 5.1: the cloakroom on Monday, three little lists, the hooks by the button, and the lists on squared paper."""
from kit import GOLD, GREEN, INK, PAPER, RED, arrow, cat, line, person, save, text

RAIL, WALL, FLOOR = '#8a5a33', '#e9dcc3', '#b08a5b'
COLS = ['#7a4a3a', '#5b6b4a', '#8a8d92', '#3f5f8f', '#a5562f', '#6b5b8c', '#4a4a55', '#b9975b', '#2f6b5e', '#9b2f3f']


def hook(x, y, c=INK): return f'<path d="M{x} {y} v7 q0 7 6 7 q6 0 5 -6" fill="none" stroke="{c}" stroke-width="2.6" stroke-linecap="round"/><circle cx="{x}" cy="{y}" r="2.6" fill="{c}"/>'


def coat(x, y, s=1.0, c='#7a4a3a', fur=False, patch=False, turn=0):
    """A coat; (x, y) is the loop at its collar, from which it hangs. It is about 60 wide and 100 high."""
    g = f'<path d="M-9 4 L-24 12 L-31 58 L-20 61 L-15 34 L-19 100 H19 L15 34 L20 61 L31 58 L24 12 L9 4 Q0 12 -9 4 Z" fill="{c}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/><path d="M0 10 V100 M-15 34 L-14 26 M15 34 L14 26" stroke="{INK}" stroke-width="1.2" fill="none"/>'
    g += ''.join(f'<circle cx="5" cy="{v}" r="2.3" fill="{GOLD}" stroke="{INK}" stroke-width=".8"/>' for v in (24, 42, 60, 78))
    if fur: g += f'<path d="M-13 6 Q-18 16 -9 20 Q-3 24 0 16 Q3 24 9 20 Q18 16 13 6 Q0 18 -13 6 Z" fill="#efe6d2" stroke="{INK}" stroke-width="1.4"/>'
    if patch: g += f'<rect x="-14" y="66" width="11" height="12" fill="#e0b04a" stroke="{INK}" stroke-width="1.2"/>'
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({s})">{g}</g>'


def director(x, y, s=1.0, look=1, arm=None):
    """The director of the opera: large, in black, with a red scarf."""
    g = person(('bernard', dict(h=140, coat='#33343c', hair='#5a4632')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-13 -108 Q0 -98 13 -107 L14 -99 Q0 -90 -13 -100 Z M-10 -101 L-17 -62 L-8 -61 L-3 -98 Z" fill="{RED}" stroke="{INK}" stroke-width="1"/></g>'


def singer(x, y, s=1.0, look=1, arm=None):
    return person(('nell', dict(h=134, coat='#8a6a4a', hair='#c98a2b')), x, y, s, look, arm)


def rail(x, y, w, n, letter=None):
    g = f'<rect x="{x}" y="{y-7}" width="{w}" height="12" rx="3" fill="{RAIL}" stroke="{INK}" stroke-width="1.6"/>'
    if letter: g += f'<circle cx="{x-15}" cy="{y}" r="13" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>'+text(x-15, y+6, letter, 17)
    return g+''.join(hook(x+w*(i+.5)/n, y+3) for i in range(n))


if __name__ == '__main__':
    # ---- 1: Monday morning
    b = [f'<rect width="760" height="430" fill="{WALL}"/><rect y="318" width="760" height="112" fill="{FLOOR}"/>']
    b += [f'<path d="M0 {y} H760" stroke="#96713f" stroke-width="1.4"/>' for y in (350, 388)]
    b += [f'<rect x="330" y="40" width="100" height="278" fill="{RAIL}" stroke="{INK}" stroke-width="2.4"/><rect x="342" y="54" width="76" height="252" fill="none" stroke="#5f4526" stroke-width="2"/><rect x="352" y="96" width="56" height="42" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/><path d="M359 108 H400 M359 117 H396 M359 126 H384" stroke="#8b8476" stroke-width="2.4"/><circle cx="380" cy="96" r="3" fill="{RED}"/>']
    for x, w, n, L, on in ((46, 268, 8, 'A', 6), (474, 268, 8, 'M', 4), (46, 268, 8, 'B', 0), (474, 268, 8, 'L', 0)):
        y = 44 if L in 'AM' else 186
        b.append(rail(x, y, w, n, L))
        for i in range(on):
            k = i if L == 'A' else n-1-i
            if L == 'M' or i != 9: b.append(coat(x+w*(k+.5)/n+4, y+13, .98 if L == 'A' else .98, COLS[(i*3+(0 if L == 'A' else 2)) % 10], fur=(L == 'A' and i == 4), turn=(-2 if i % 2 else 2)))
    b += [coat(300, 372, .95, COLS[4], turn=70), coat(462, 366, .95, COLS[8], turn=-72), coat(330, 330, 1.0, COLS[5], turn=48), coat(430, 326, 1.0, COLS[0], turn=-50), coat(380, 300, 1.05, COLS[7], turn=8), coat(350, 338, .9, COLS[9], patch=True, turn=28), coat(412, 336, .95, COLS[2], turn=-20)]
    b += [person('oliver', 176, 396, 1.12, -1, 66), coat(140, 268, .72, COLS[1]), person('alice', 590, 398, 1.12, 1, 38), coat(652, 262, .72, COLS[6]), cat(382, 330, .86)]
    b += [f'<g transform="rotate(-6 236 372)"><rect x="216" y="344" width="44" height="58" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>'+''.join(f'<path d="M222 {v} H{252-(v % 3)*4}" stroke="#8b8476" stroke-width="2"/>' for v in (354, 363, 372, 381, 390))+'</g>', f'<g transform="rotate(6 530 374)"><rect x="508" y="346" width="44" height="58" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>'+''.join(f'<path d="M514 {v} H{544-(v % 3)*4}" stroke="#8b8476" stroke-width="2"/>' for v in (356, 365, 374, 383, 392))+'</g>']
    save('1-cloakroom.svg', 760, 430, b, 'A cloakroom with rails of hooks. In the middle lies a hill of coats with the cat on top. On the left Oliver hangs coats on rail A, on the right Alice hangs coats on rail M, and each of them has a list. A small note is pinned to the door')

    # ---- 2: three little lists
    LISTS = [{(1, 2), (2, 1), (2, 3), (3, 4), (4, 3)}, {(1, 2), (2, 1), (4, 3)}, {(1, 2), (2, 2), (3, 4), (4, 1)}]
    C4 = [COLS[3], COLS[9], COLS[8], COLS[7]]
    b = [f'<rect width="760" height="330" fill="{WALL}"/>']
    for k, L in enumerate(LISTS):
        x = 14+k*248; b.append(f'<rect x="{x}" y="14" width="236" height="302" rx="6" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>')
        px = lambda i: x+34+(i-1)*56
        b += [coat(px(i), 34, .8, C4[i-1]) for i in range(1, 5)]
        b.append(f'<rect x="{x+12}" y="262" width="212" height="10" rx="3" fill="{RAIL}" stroke="{INK}" stroke-width="1.4"/>')
        b += [hook(px(i)-2, 272)+text(px(i), 308, 'ABCD'[i-1], 17) for i in range(1, 5)]
        b += [arrow(px(i), 124, px(j)+(0 if sum(q == j for _, q in L) < 2 else (i-1.5)*9), 256, INK, 2.8, 12) for i, j in sorted(L)]
    save('2-three.svg', 760, 330, b, 'Three sheets of paper, each with four coats at the top and four hooks A to D below. On the first sheet two arrows go out from the second coat. On the second sheet no arrow goes out from the third coat. On the third sheet two arrows come in at hook B and none at hook C')

    # ---- 3: by the button
    b = [f'<rect width="760" height="430" fill="{WALL}"/><rect y="336" width="760" height="94" fill="{FLOOR}"/>', rail(52, 62, 690, 8, 'C')]
    at = lambda i: 52+690*(i+.5)/8+4
    for i, c, n in ((0, COLS[2], 1), (1, COLS[4], 2), (3, COLS[1], 3), (4, '#2f3036', 14), (6, COLS[3], 1)):
        for j in range(n): b.append(coat(at(i)+(j-(n-1)/2)*(5.2 if n > 5 else 7), 76+(j % 3)*3, 1.25, c if n < 14 else ['#2f3036', '#46474f', '#3a3b43'][j % 3], fur=(i == 6), turn=(j-(n-1)/2)*(1.5 if n > 5 else 3)))
    b += [f'<rect x="0" y="318" width="250" height="20" fill="{RAIL}" stroke="{INK}" stroke-width="1.8"/><rect x="0" y="338" width="250" height="92" fill="#a06c3f" stroke="{INK}" stroke-width="1.8"/>']
    b += [f'<circle cx="{26+k*25}" cy="{309}" r="8" fill="{["#2f2f33", GOLD, "#cfe3ea", "#a0703c", "#f3efe2", "#9b2f3f", "#3f5f8f", "#7c8a5a"][k]}" stroke="{INK}" stroke-width="1.4"/><circle cx="{24+k*25}" cy="308" r="1.2" fill="{INK}"/><circle cx="{28+k*25}" cy="310" r="1.2" fill="{INK}"/>' for k in range(8)]
    b += [person('oliver', 330, 412, 1.12, 1, 48), person('alice', 640, 414, 1.12, -1, 50), cat(560, 410, .95, look=-1)]
    save('3-buttons.svg', 760, 430, b, 'A rail with eight hooks. On one hook hang fourteen dark coats on top of each other, on others one, two or three, and three hooks are empty. On the counter lies a row of buttons, one of each kind. Oliver and Alice look up at the coats')

    # ---- 4: the lists on squared paper
    b = [f'<rect width="760" height="318" fill="{WALL}"/>']
    for k, L in enumerate(LISTS):
        x, y, u = 52+k*248, 24, 46; bad = [i for i in range(1, 5) if sum(a == i for a, _ in L) != 1]
        b.append(f'<rect x="{x-38}" y="12" width="236" height="296" rx="6" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>')
        b += [f'<rect x="{x+(i-1)*u}" y="{y}" width="{u}" height="{4*u}" fill="#f6cdbb"/>' for i in bad]
        b += [line(x+i*u, y, x+i*u, y+4*u, '#a9a08c', 1.4)+line(x, y+i*u, x+4*u, y+i*u, '#a9a08c', 1.4) for i in range(5)]
        b += [text(x-18, y+(4-j)*u+u/2+6, 'ABCD'[j-1], 17) for j in range(1, 5)]+[coat(x+(i-.5)*u, y+4*u+8, .56, C4[i-1]) for i in range(1, 5)]
        for i, j in L: cx, cy = x+(i-.5)*u, y+(4-j+.5)*u; b.append(line(cx-10, cy-10, cx+10, cy+10, INK, 4)+line(cx+10, cy-10, cx-10, cy+10, INK, 4))
        b.append(f'<path d="M{x+80} 288 l8 9 l16 -20" fill="none" stroke="{GREEN}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>' if not bad else line(x+82, 279, x+100, 297, RED, 5)+line(x+100, 279, x+82, 297, RED, 5))
    save('4-graph.svg', 760, 318, b, 'Three tables with four columns for the coats and four rows for the hooks. In the first table the second column has two crosses, in the second table the third column has none. These columns are coloured. In the third table each column has exactly one cross, and below it is a tick')

    # ---- the play, standing still
    b = [f'<rect width="420" height="236" fill="{WALL}"/><rect x="40" y="170" width="340" height="10" rx="3" fill="{RAIL}" stroke="{INK}" stroke-width="1.4"/>']
    b += [coat(50+80*i, 16, .72, COLS[(3, 9, 8, 7, 5)[i]]) for i in range(5)]+[hook(88+80*j, 180)+text(90+80*j, 222, 'ABCD'[j], 18) for j in range(4)]
    b += [arrow(50+80*i, 98, 90+80*j+d, 164, INK, 2.8, 11) for i, j, d in ((0, 0, -4), (1, 2, -8), (2, 0, 8), (4, 2, 10))]
    save('play-still.svg', 420, 236, b, 'Five coats at the top and four hooks A to D below. Arrows go from four of the coats to hooks, two of them to the same hook. From one coat no arrow goes out')
