"""The pictures of F1 9.1: parcels in rows, the belt with the bell, the steps of the bell, the still of the play."""
from kit import BLUE, GOLD, INK, PAPER, RED, cat, line, person, save, text

RED2, GREY, PARCEL, FLOOR, WALL = '#b5483a', '#8d9196', '#d9b27c', '#c9bda6', '#e9e2d2'


def parcel(x, y, w=26, h=20): return f'<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{PARCEL}" stroke="{INK}" stroke-width="1.6"/><path d="M{x+w/2} {y} v{h} M{x} {y+h/2} h{w}" stroke="{RED2}" stroke-width="1.6"/></g>'


def bag(x, y, c, n, full=True):
    """An open bag that hangs at (x, y), with the number that goes into it."""
    d = 0 if full else 5
    return f'<path d="M{x-22+d} {y} Q{x-30+2*d} {y+34} {x-22+d} {y+56} Q{x} {y+66} {x+22-d} {y+56} Q{x+30-2*d} {y+34} {x+22-d} {y} Z" fill="{c}" stroke="{INK}" stroke-width="2"/><ellipse cx="{x}" cy="{y}" rx="{22-d}" ry="5" fill="{INK}" fill-opacity=".45" stroke="{INK}" stroke-width="1.6"/>'+(text(x, y+42, n, 22, PAPER) if n else '')


def sorter(x, y, s=1.0, look=1, arm=None):
    g = person(('clara', dict(h=118, coat='#7d8a93', hair='#6b5a4a')), x, y, s*1.05, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-9 -78 H13 L18 -22 H-14 Z" fill="#c8c6bf" stroke="{INK}" stroke-width="1.4"/><path d="M2 -78 Q14 -62 8 -48" fill="none" stroke="{INK}" stroke-width="1"/><path d="M7 -50 l3 10" stroke="{GOLD}" stroke-width="3"/></g>'


def bell(x, y, s=1.0, on=False):
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-15 12 Q-11 6 -10 -6 Q-8 -18 0 -18 Q8 -18 10 -6 Q11 6 15 12 Z" fill="{GOLD}" stroke="{INK}" stroke-width="2"/><circle cy="15" r="4.4" fill="{INK}"/>'
    if on: g += f'<path d="M-24 -10 q-7 10 0 20 M24 -10 q7 10 0 20 M-33 -16 q-10 16 0 32 M33 -16 q10 16 0 32" fill="none" stroke="{RED}" stroke-width="2.4" stroke-linecap="round"/>'
    return g+'</g>'


if __name__ == '__main__':
    # ---- 1: parcels in rows
    b = [f'<rect width="760" height="430" fill="{WALL}"/><rect y="196" width="760" height="234" fill="{FLOOR}"/>']
    b += [parcel(40+i*30, 216) for i in range(6)]+[parcel(290+i % 3*30, 216+i//3*24) for i in range(6)]+[parcel(450+i % 2*30, 216+i//2*24) for i in range(6)]
    for x, w, h in ((36, 184, 28), (286, 94, 52), (446, 64, 76)): b.append(f'<rect x="{x}" y="212" width="{w}" height="{h}" fill="none" stroke="{BLUE}" stroke-width="2" stroke-dasharray="6 5" rx="4"/>')
    b += [text(128, 268, '1 · 6', 24, BLUE), text(333, 292, '2 · 3', 24, BLUE), text(478, 316, '3 · 2', 24, BLUE)]
    b += [parcel(32+i*30, 378) for i in range(23)]+[f'<rect x="28" y="374" width="694" height="28" fill="none" stroke="{RED}" stroke-width="2.4" stroke-dasharray="6 5" rx="4"/>', text(375, 362, '1 · 23', 24, RED)]
    b += [line(0, 40, 760, 40, INK, 3)]+[line(x, 40, x, 58, INK, 2) for x in (70, 130, 190)]+[bag(x, 58, RED2, '6') for x in (70, 130, 190)]
    b += [line(300, 40, 300, 54, INK, 2), f'<path d="M286 54 Q278 90 288 118 Q298 140 288 164 Q284 184 300 186 Q316 184 312 164 Q322 140 312 118 Q302 90 314 54 Z" fill="{GREY}" stroke="{INK}" stroke-width="2"/>', text(303, 146, '23', 17, PAPER)]
    b += [sorter(400, 204, 1.12, -1, 60), person('alice', 624, 340, 1.15, -1), person('oliver', 706, 346, 1.15, -1, -40), cat(570, 344, .95, 1)]
    save('1-rows.svg', 760, 430, b, 'Six parcels lie in one row of six, in two rows of three and in three rows of two. Below them 23 parcels lie in one long row across the whole picture. Red bags for 6 and a long grey bag for 23 hang on the wall')

    # ---- 2: the belt and the bell
    b = [f'<rect width="760" height="430" fill="{WALL}"/><rect y="372" width="760" height="58" fill="{FLOOR}"/>', line(0, 26, 760, 26, INK, 4)]
    X = [20+i*35 for i in range(20)]
    b += [f'<rect x="8" y="196" width="716" height="14" rx="7" fill="#6d6a63" stroke="{INK}" stroke-width="2"/>']+[f'<circle cx="{x}" cy="218" r="8" fill="#a8a49a" stroke="{INK}" stroke-width="1.8"/>' for x in range(24, 730, 86)]
    n = 0
    for i in range(20):
        if i in (9, 19): b.append(f'<rect x="{X[i]+4}" y="164" width="20" height="32" rx="2" fill="{RED}" stroke="{INK}" stroke-width="1.8"/>'); continue
        n += 1; b.append(parcel(X[i], 176, 28, 20))
    b += [text(X[4]+14, 158, '9', 26, BLUE), text(X[14]+14, 158, '9', 26, BLUE)]
    b += [f'<path d="M{X[a]} 168 v-5 h{X[c]-X[a]+28} v5" fill="none" stroke="{BLUE}" stroke-width="2"/>' for a, c in ((0, 8), (10, 18))]
    ends = [(0, 5), (6, 12), (13, 18)]
    for a, c in ends:
        m = (X[a]+X[c]+28)/2; b += [f'<path d="M{X[a]} 236 v7 h{X[c]-X[a]+28} v-7" fill="none" stroke="{RED2}" stroke-width="2"/>', line(m, 243, m, 262, INK, 1.8), bag(m, 262, RED2, '6')]
    b += [line(X[9]+14, 26, X[9]+14, 54, INK, 2), bell(X[9]+14, 76, 1.0), line(X[19]+14, 26, X[19]+14, 54, INK, 2), bell(X[19]+14, 76, 1.0, True)]
    b += [person('oliver', 250, 414, 1.0, 1, 50), person('alice', 440, 414, 1.0, 1), cat(500, 412, .9, 1)]
    save('2-bell.svg', 760, 430, b, 'A belt with parcels. Nine parcels, a red card, nine parcels, a red card. Below, brackets of six show the bags. The first card stands in the middle of the second bag, and the bell above it is still. At the second card the third bag is just full, and the bell rings')

    # ---- 3: the steps
    b = [f'<rect width="760" height="330" fill="{PAPER}"/>']
    P = lambda k: 40+k*27
    for y, c, st in ((120, BLUE, 1), (250, RED2, 23)):
        b.append(line(P(0)-14, y, P(25)+14, y, INK, 2.4))
        b += [line(P(k), y-6, P(k), y+6, INK, 1.8) for k in range(26)]
        for k in range(0, 26-st+1 if st == 1 else 23, st):
            a, z = P(k), P(k+st); hh = 26 if st == 1 else 100
            if k+st <= 25: b.append(f'<path d="M{a} {y-8} Q{(a+z)/2} {y-8-hh} {z} {y-8}" fill="none" stroke="{c}" stroke-width="2.6"/>')
        b += [text(P(k), y+30, str(k), 22, INK) for k in (0, 23, 25)]
    b += [bell(P(23), 72, .72, False), bell(P(25), 72, .72, False), bell(P(23), 202, .72, False)]
    b += [f'<path d="M{P(25)-9} 206 l18 18 M{P(25)+9} 206 l-18 18" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>', text(60, 60, '1', 30, BLUE), text(60, 190, '23', 30, RED2)]
    save('3-steps.svg', 760, 330, b, 'Two lines with the numbers 0 to 25. On the upper one, steps of one lead to 23 and to 25, and a bell stands above both. On the lower one, a single step of 23 leads to 23, where a bell stands. At 25 there is a cross')

    # ---- the still of the play: bag 6, nine houses, four streets
    b = [f'<rect width="420" height="236" fill="{WALL}"/>']
    for s in range(4):
        y = 40+s*46; b.append(line(20, y+20, 330, y+20, INK, 2))
        for h in range(9):
            k = s*9+h; b.append(f'<rect x="{24+h*32}" y="{y}" width="26" height="18" rx="2" fill="{(PARCEL, "#a9c8e8")[k//6 % 2]}" stroke="{INK}" stroke-width="1.4"/>')
        b += [f'<rect x="318" y="{y-4}" width="9" height="24" fill="{RED}" stroke="{INK}" stroke-width="1"/>', bell(366, y+8, .7, s % 2 == 1)]
    save('play-still.svg', 420, 236, b, 'Four streets with nine parcels each. The parcels are coloured in sixes, by turns. After the second and the fourth street a bag is just full, and the bell rings')
