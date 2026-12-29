"""The pictures of D11 3.3. The armies, the steps and the weights are the ones of sums.py."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SKIN, arrow, line, person, save, text
from sums import ARMY, FLAG, X, far, weigh

SAND, DARK, ROPE, WOOD = '#e6cf9c', '#6b4526', '#8a5a2b', '#b98a55'


def peg(x, y, s=1.0, c=WOOD):
    """A wooden soldier."""
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><ellipse cx="0" cy="13" rx="12" ry="4" fill="#7a5a34" opacity=".45"/><path d="M-9 12 C-9 0 -5 -3 -4 -6 H4 C5 -3 9 0 9 12 Z" fill="{c}" stroke="{INK}" stroke-width="1.7"/><circle cy="-10" r="6.6" fill="{c}" stroke="{INK}" stroke-width="1.7"/></g>'


def flag(x, y, s=1.0):
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M-6 14 V-26" stroke="{DARK}" stroke-width="3.4" stroke-linecap="round"/><path d="M-5 -26 C4 -31 10 -21 20 -25 V-9 C10 -5 4 -15 -5 -10 Z" fill="{RED}" stroke="{INK}" stroke-width="1.4"/></g>'


def rope(x1, y, x2):
    return f'<path d="M{x1} {y} H{x2}" stroke="{DARK}" stroke-width="8" stroke-linecap="round"/><path d="M{x1} {y} H{x2}" stroke="#d9b27a" stroke-width="4.6" stroke-dasharray="9 5"/>'


def general(x, y, s=1.0, look=1):
    """The general: seven years old, on her knees, with a hat of newspaper."""
    g = '<path d="M-22 -4 C-22 -16 8 -20 14 -6 L20 0 H-20 Z" fill="#4a4a55"/>'
    g += f'<path d="M-15 -52 C-20 -30 -20 -18 -17 -10 H14 C16 -22 14 -40 9 -52 Z" fill="#c26a3a" stroke="{INK}" stroke-width="1.6"/><path d="M4 -44 L30 -28" stroke="{PAPER}" stroke-width="11" stroke-linecap="round"/><path d="M4 -44 L30 -28" stroke="#c26a3a" stroke-width="8" stroke-linecap="round"/><circle cx="31" cy="-27" r="4.8" fill="{SKIN}"/>'
    g += f'<path d="M-18 -66 C-26 -56 -22 -46 -16 -48 M12 -66 C16 -56 16 -50 12 -47" stroke="#8a5a2b" stroke-width="6" fill="none" stroke-linecap="round"/><circle cx="-2" cy="-67" r="17" fill="{SKIN}" stroke="{INK}" stroke-width="1.3"/><circle cx="4" cy="-67" r="2" fill="{INK}"/><circle cx="11" cy="-67" r="2" fill="{INK}"/><path d="M3 -58 h7" stroke="{INK}" stroke-width="1.6"/>'
    g += f'<path d="M-26 -73 L-2 -104 L22 -73 C8 -80 -12 -80 -26 -73 Z" fill="#f4f1e8" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/><path d="M-14 -81 h20 M-10 -87 h14 M-6 -93 h7" stroke="#8c8a93" stroke-width="1.6"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def board(x0, y0, u, cols, rows, army=(), top=None, wall=True):
    """Squares in the sand. The square (c, r) has its middle at (x0+u*c, y0-u*r). The rope lies between row 0 and row 1."""
    g = ''.join(f'<rect x="{x0+u*(c-.5):.1f}" y="{y0-u*(r+.5):.1f}" width="{u}" height="{u}" fill="{"#efdcb0" if r > 0 else "#dcc087"}" stroke="#b8975a" stroke-width="1.4"/>' for c in cols for r in rows)
    if wall: g += rope(round(x0+u*(min(cols)-.5)-6, 1), round(y0-u*.5, 1), round(x0+u*(max(cols)+.5)+6, 1))
    if top: g += flag(x0+u*top[0], y0-u*top[1]+u*.08, u/44)
    return g+''.join(peg(x0+u*c, y0-u*r, u/40) for c, r in sorted(army, key=lambda p: -p[1]))


def stem(x, y, n, u, c, s=''):
    """A piece of the stem that weighs as much as one soldier at place n; the whole stem is u long."""
    w = u*X**n
    return f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="26" rx="4" fill="{c}" stroke="{INK}" stroke-width="1.5"/>'+(text(x+w/2, y+20, s, 20, INK) if w > 26 and s != '' else '')


if __name__ == '__main__':
    # ---- 1: under the pier
    b = ['<rect width="800" height="470" fill="#22304d"/><path d="M0 214 C200 204 600 224 800 210 V250 H0 Z" fill="#35506e"/><path d="M0 240 C240 226 560 252 800 236 V470 H0 Z" fill="#cdb27a"/>']
    b += [f'<path d="M0 0 H800 V40 H0 Z" fill="#7c5a3a" stroke="{INK}" stroke-width="2"/>', *(line(x, 0, x, 40, '#5a3f28', 2) for x in range(40, 800, 80)), *(f'<rect x="{x}" y="40" width="26" height="{h}" fill="#6b4c30" stroke="{INK}" stroke-width="1.8"/>' for x, h in ((40, 330), (250, 200), (560, 196), (752, 300)))]
    b += ['<ellipse cx="400" cy="372" rx="300" ry="92" fill="#f0dca6"/>', '<path d="M108 40 L22 250" stroke="#6b4c30" stroke-width="7"/><path d="M168 40 L82 250" stroke="#6b4c30" stroke-width="7"/>', *(line(104-13.5*k, 50+33*k, 164-13.5*k, 50+33*k, '#8a6a48', 7) for k in range(6))]
    for r in range(-3, 6):       # the board lies flat: rows get smaller towards the flag
        y = 428-17*(r+3)
        for c in range(-6, 7):
            if r <= 0 and (c, r) not in ((-6, 0), (6, -2)): b += [peg(400+(32-1.5*(r+3))*c, y-6, .62-.02*(r+3), '#a9793f')]
            elif r > 0: b += [f'<rect x="{400+(32-1.5*(r+3))*(c-.4):.1f}" y="{y-9}" width="{(32-1.5*(r+3))*.8:.1f}" height="11" fill="none" stroke="#b8975a" stroke-width="1.3"/>']
    b += [rope(222, 372, 578), flag(400, 288, .95)]
    b += [f'<path d="M640 350 v-22 h22 v22 Z" fill="#ffe08a" stroke="{INK}" stroke-width="2.4"/><path d="M637 328 h28 l-6 -9 h-16 Z M637 350 h28 v6 h-28 Z" fill="{DARK}"/><path d="M643 319 C643 306 659 306 659 319" fill="none" stroke="{INK}" stroke-width="2.4"/>']
    b += [general(690, 430, 1.2, -1), person('oliver', 176, 440, 1.3, 1, 20), person('alice', 112, 452, 1.3, 1, 30)]
    save('3-sand.svg', 800, 470, b, 'Night under the pier. On the sand stand rows of small wooden pegs on this side of a rope. Behind the rope are five rows of empty squares, and in the fifth stands a red flag. A child with a paper hat kneels beside a lantern. Alice and Oliver look at the army')

    # ---- 2: the four smallest armies
    b = [f'<rect width="790" height="372" fill="{SAND}"/>']
    for x0, k, u, cols in ((58, 1, 30, range(-1, 2)), (192, 2, 30, range(-2, 2)), (362, 3, 30, range(-2, 3)), (622, 4, 30, range(-4, 5))):
        b += [board(x0, 214, u, cols, range(-3, k+1), ARMY[k], (0, k)), text(x0+u*(cols[0]+cols[-1])/2, 356, len(ARMY[k]), 32, INK)]
    save('3-rows.svg', 790, 372, b, 'Four small armies below a rope, each with a flag above it. Two soldiers for a flag in the first row, four for the second, eight for the third and twenty for the fourth')

    # ---- 3: the steps, the weights and the three kinds of jump
    u, x0, y0 = 58, 280, 356
    b = [f'<rect width="780" height="496" fill="{SAND}"/>', board(x0, y0, u, range(-4, 5), range(-2, 6), (), FLAG)]
    b += [text(x0+u*c+(17 if (c, r) == FLAG else 0), y0-u*r+(22 if (c, r) == FLAG else 8), far((c, r)), 18 if (c, r) == FLAG else 23, INK) for c in range(-4, 5) for r in range(-2, 6)]
    for a, m, z, col in (((2, 1), (2, 2), (2, 3), GREEN), ((-1, 0), (0, 0), (1, 0), GOLD), ((-3, 2), (-3, 1), (-3, 0), RED)):
        (p, q), (s, t), (v, w) = ((x0+u*i, y0-u*j) for i, j in (a, m, z)); side = 21 if a[0] == z[0] else 0
        b += [f'<circle cx="{i}" cy="{j}" r="19" fill="none" stroke="{col}" stroke-width="4.4"/>' for i, j in ((p, q), (s, t))]
        b += [f'<path d="M{p+side} {q-(0 if side else 21)} Q{s+(46 if side else 0)} {t-(0 if side else 54)} {v+side+(4 if side else -6)} {w-(0 if side else 24)}" fill="none" stroke="{col}" stroke-width="4.4"/>', arrow(v+side+12, w+(16 if t > w else -16), v+side-2, w-(3 if t > w else -3), col, 4.4, 15) if side else arrow(v-17, w-40, v-3, w-20, col, 4.4, 15)]
    b += [text(652, 56+44*k, f'{k}', 24, INK, 'end')+text(676, 56+44*k, f'{X**k:.3f}'.replace('1.000', '1'), 24, BLUE, 'start') for k in range(10)]
    save('3-weights.svg', 780, 496, b, 'Squares in the sand with their number of steps to the flag: 0 at the flag, 5 right behind the rope below it. A green jump goes from 4 steps over 3 to 2, a yellow one from 6 over 5 to 6, a red one from 6 over 7 to 8. At the right is the weight for each number of steps: 1, 0.618, 0.382, 0.236, 0.146, 0.090, 0.056, 0.034, 0.021, 0.013')

    # ---- 4: the stem of grass and the beach
    U, C = 700, ('#cfe0b4', '#f0d48a', '#e8b79a', '#bcd3e2', '#d9c3dd')
    b = ['<rect width="760" height="470" fill="#f7f0df"/>', stem(30, 26, 0, U, '#dfe9cf', '0')]
    b += [stem(30, 72, 2, U, C[0], '2'), stem(30+U*X**2, 72, 1, U, '#dfe9cf', '1')]
    x = 30.0
    for k in range(2, 5): b += [stem(x, 118, k, U, C[k-2], k)]; x += U*X**k
    b += [stem(x, 118, 3, U, '#dfe9cf', '3')]; x = 30.0
    for k in range(2, 16): b += [stem(x, 164, k, U, C[(k-2) % 5], k)]; x += U*X**k
    u, x0, y0 = 40, 380, 268
    for c in range(-9, 10):
        for r in range(0, -4, -1): b += [f'<rect x="{x0+u*(c-.5):.1f}" y="{y0-u*(r+.5):.1f}" width="{u}" height="{u}" fill="{C[1] if c == 0 else C[0]}" stroke="#b8975a" stroke-width="1.2"/>', text(x0+u*c, y0-u*r+7, far((c, r)), 19, INK)]
    b += [rope(6, y0-u*.5, 754), stem(30, 424, 2, U, C[0], '2'), stem(30+U*X**2, 424, 3, U, C[1], '3'), stem(30+U*(X**2+X**3), 424, 2, U, C[0], '2')]
    save('3-bars.svg', 760, 470, b, 'A stem that is broken into place 2 and place 1, then into 2, 3, 4 and a rest of 3, and then into 2, 3, 4, 5 and so on without end. Below it the beach with the steps to the flag: the middle column begins with 5. At the bottom the whole stem again, made of 2 for the left side, 3 for the middle and 2 for the right side')

    # ---- the still picture of the play
    u, x0, y0 = 42, 209, 244
    b = [f'<rect x="4" y="4" width="410" height="446" rx="8" fill="{SAND}" stroke="{DARK}" stroke-width="3"/>', board(x0, y0+44, u, range(-4, 5), range(-3, 6), ARMY[2], FLAG), text(22, 42, f'{weigh(ARMY[2]):.3f}', 25, BLUE, 'start')]
    save('play-still.svg', 418, 454, b, 'The board in the sand with the flag in the fifth row and a small army of four soldiers behind the rope')
