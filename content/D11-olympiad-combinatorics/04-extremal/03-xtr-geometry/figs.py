"""The pictures of D11 4.3. The people, the throws and the nails are the ones of sums.py."""
from itertools import combinations
from math import dist

from kit import GOLD, GREEN, INK, RED, SKIN, line, save, text
from sums import FIELD, NAILS, SEVEN, aims, closest, strings

FOLK = dict(F=(20, '#5f8f6b'), E=(16, '#b0543a'), S=(13, '#c2410c'), C=(16, '#8b9096'), M=(16, '#35506e'), P=(15, '#8c5a78'), H=(15, '#c79a2b'), O=(15, '#6b6aa0'), T=(16, '#7a5230'), L=(14, '#3f7a4c'))


def face(x, y, who, s=1.0, cross=False, body=34):
    """One of the ten, head and shoulders; (x, y) is the middle of the head, body is the length of the coat below it."""
    r, c = FOLK[who]
    g = f'<path d="M{-r-7} {r+body} V{r+14} C{-r-7} {r-1} {r+7} {r-1} {r+7} {r+14} V{r+body} Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'
    if who == 'P': g += ''.join(f'<path d="M{d*12} -6 C{d*22} 2 {d*17} 14 {d*20} 26" fill="none" stroke="#7a5230" stroke-width="6" stroke-linecap="round"/><circle cx="{d*20}" cy="24" r="3.4" fill="{RED}"/>' for d in (-1, 1))
    if who == 'O': g += '<circle cy="-17" r="7" fill="#b9b4a6" stroke="#8f8a7c"/>'
    if who == 'T': g += f'<path d="M0 {r+3} L-7 {r+body} H7 Z" fill="#f6efe0"/><ellipse cx="-15" cy="1" rx="5" ry="7" fill="#e9e6de"/><ellipse cx="15" cy="1" rx="5" ry="7" fill="#e9e6de"/>'
    g += f'<circle r="{r}" fill="{SKIN}" stroke="{INK}" stroke-width="1.4"/>'
    if who == 'F': g += '<path d="M0 8 C-5 4 -11 7 -14 12 C-8 14 -3 13 0 10 C3 13 8 14 14 12 C11 7 5 4 0 8 Z" fill="#5a4632"/><path d="M-20 -4 C-18 -9 -16 -12 -14 -14 M20 -4 C18 -9 16 -12 14 -14" stroke="#5a4632" stroke-width="4"/>'
    if who == 'E': g += '<path d="M-16 -2 C-18 -22 14 -24 16 -3 C8 -8 0 -9 -5 -10 C-8 -6 -12 -3 -16 -2 Z" fill="#8a4a2b"/>'
    if who == 'S': g += f'<path d="M-13 -4 A13 13 0 0 1 13 -4 H21" fill="{RED}" stroke="{INK}" stroke-width="1.6"/>'
    if who == 'C': g += f'<path d="M-17 -6 C-16 -20 14 -20 17 -6 Z" fill="#5a5f66" stroke="{INK}" stroke-width="1.4"/><path d="M-19 -5 H21" stroke="{INK}" stroke-width="3.4" stroke-linecap="round"/><path d="M10 {r+11} L13 {r+27} H25 L28 {r+11} Z" fill="#fffdf4" stroke="{INK}" stroke-width="1.4"/><path d="M14 {r+11} V{r+4} M19 {r+11} V{r+2} M24 {r+11} V{r+5}" stroke="{GOLD}" stroke-width="3.4"/>'
    if who == 'M': g += f'<path d="M-15 -7 H15 L17 -15 C8 -20 -8 -20 -17 -15 Z" fill="#fff" stroke="{INK}" stroke-width="1.4"/><path d="M-15 -7 H15" stroke="#35506e" stroke-width="4"/><path d="M-13 5 C-10 17 10 17 13 5 C6 9 -6 9 -13 5 Z" fill="#a9873a"/>'
    if who == 'P': g += '<path d="M-15 0 C-16 -20 16 -20 15 0 C10 -7 4 -10 0 -12 C-4 -10 -10 -7 -15 0 Z" fill="#7a5230"/>'
    if who == 'O': g += '<path d="M-15 -1 C-16 -19 16 -19 15 -1 C8 -9 -8 -9 -15 -1 Z" fill="#b9b4a6"/><g fill="none" stroke="#3b3a36" stroke-width="1.2"><circle cx="-5" cy="1" r="4.4"/><circle cx="5" cy="1" r="4.4"/></g>'
    if who == 'H': g += f'<path d="M-9 -9 C-9 -19 9 -19 9 -9 Z" fill="#7a2f52" stroke="{INK}" stroke-width="1.4"/><path d="M-22 -8 H22" stroke="#7a2f52" stroke-width="5" stroke-linecap="round"/><path d="M8 -12 C14 -34 34 -34 36 -22 C28 -26 18 -18 8 -12 Z" fill="#4f9bb0" stroke="{INK}" stroke-width="1.1"/>'
    if who == 'L': g += f'<path d="M-15 8 C-20 -20 20 -20 15 8 C12 -6 -12 -6 -15 8 Z" fill="{c}" stroke="{INK}" stroke-width="1.4"/><path d="M12 {r+5} C20 {r-3} 27 {r+3} 24 {r+10} C22 {r+18} 28 {r+20} 26 {r+26}" fill="none" stroke="#a8202e" stroke-width="5" stroke-linecap="round"/><circle cx="15" cy="{r+2}" r="1.3" fill="#fff"/>'
    if cross: g += f'<path d="M-9 -5 L-2 -1 M9 -5 L2 -1" stroke="{INK}" stroke-width="2" stroke-linecap="round"/><path d="M-6 {r*.55+2:.1f} q3 -5 6 0 q3 5 6 0" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/><circle cx="-5" cy="1" r="1.6" fill="{INK}"/><circle cx="5" cy="1" r="1.6" fill="{INK}"/>'
    else: g += f'<circle cx="-5" cy="1" r="1.8" fill="{INK}"/><circle cx="5" cy="1" r="1.8" fill="{INK}"/>'+('' if who in 'FM' else f'<path d="M-4 {r*.5:.1f} q4 3 8 0" fill="none" stroke="{INK}" stroke-width="1.5" stroke-linecap="round"/>')
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})">{g}</g>'


FLOOR = ['<rect width="800" height="440" fill="#ecdcb8"/>', *(line(0, v, 800, v, '#dcc797', 1.6) for v in range(44, 440, 44))]


def pie(x, y, s=1.0):
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><ellipse cy="4" rx="13" ry="5" fill="#c98f4e" stroke="{INK}" stroke-width="1.4"/><path d="M-11 2 C-12 -8 -4 -6 -3 -11 C2 -15 6 -9 5 -6 C12 -7 13 0 11 2 Z" fill="#fffdf4" stroke="{INK}" stroke-width="1.2"/></g>'


def white(x, y, s=1.0, ring=False):
    """The champion from the front: a white suit and no pie on it."""
    g = f'<circle cy="8" r="42" fill="none" stroke="{GREEN}" stroke-width="5"/>' if ring else ''
    g += f'<path d="M-23 40 V28 C-23 14 23 14 23 28 V40 Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/><path d="M-5 17 L0 28 L5 17" fill="none" stroke="#8c8a93" stroke-width="1.6"/><circle r="15" fill="{SKIN}" stroke="{INK}" stroke-width="1.4"/><path d="M-15 -1 C-16 -20 16 -20 15 -1 C8 -10 -8 -10 -15 -1 Z" fill="#4a4038"/><circle cx="-5" cy="1" r="1.8" fill="{INK}"/><circle cx="5" cy="1" r="1.8" fill="{INK}"/><path d="M-4 7 h8" stroke="{INK}" stroke-width="1.5"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})">{g}</g>'


def cream(x, y, s=1.0):
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M-15 -3 C-19 -13 -7 -10 -5 -16 C2 -19 5 -12 9 -12 C18 -11 14 -3 17 2 C14 9 9 5 7 14 C2 19 -2 9 -6 10 C-15 11 -12 3 -15 -3 Z" fill="#fffdf4" stroke="#b9ab86" stroke-width="1.6"/><circle cx="-5" cy="0" r="2" fill="{INK}"/><circle cx="5" cy="0" r="2" fill="{INK}"/></g>'


def throw(p, q, scale=1.05, c=RED, w=3.4, side=0):
    """An arrow from p to q which stops before head and coat; side shifts it, so that two arrows can lie next to each other."""
    d = dist(p, q); u, v = (q[0]-p[0])/d, (q[1]-p[1])/d; r0, r1 = scale*(30+20*max(0, v)), scale*(30+20*max(0, -v))
    a, b, e, f = p[0]+u*r0-v*side, p[1]+v*r0+u*side, q[0]-u*r1-v*side, q[1]-v*r1+u*side
    return f'<path d="M{a:.1f} {b:.1f} L{e-u*7:.1f} {f-v*7:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/><path d="M{e:.1f} {f:.1f} L{e-u*13-v*7:.1f} {f-v*13+u*7:.1f} L{e-u*13+v*7:.1f} {f-v*13-u*7:.1f} Z" fill="{c}"/>'


def people(cover):
    return [white(*FIELD[w], 1.05, cover) if w == 'K' else face(*FIELD[w], w, 1.05, False, 24)+(cream(FIELD[w][0], FIELD[w][1]+1, FOLK[w][0]/15) if cover else '') for w in sorted(FIELD, key=lambda w: FIELD[w][1])]


BX = lambda p: (150+36*float(p[0]), 372-36*float(p[1]))


def cord(p, q, c, w, out=30):
    """A string through two points of the picture, which goes on a little beyond them."""
    d = dist(p, q); u, v = (q[0]-p[0])/d*out, (q[1]-p[1])/d*out
    return line(p[0]-u, p[1]-v, q[0]+u, q[1]+v, c, w)


def nail(p, c='#6b7480', r=8):
    return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="2"/><circle cx="{p[0]-r*.3:.1f}" cy="{p[1]-r*.3:.1f}" r="{r*.28:.1f}" fill="#fff"/>'


if __name__ == '__main__':
    # ---- 1 and 2: the hall from above, before the bell and after it
    b = [*FLOOR, *people(False), *(pie(FIELD[w][0]+(-30 if w in 'SPL' else 32), FIELD[w][1]+22, .9) for w in FIELD)]
    save('3-field.svg', 800, 440, b, 'Eleven people stand in a hall, each with a pie. The two brothers at the top right stand closest of all. The champion in the white suit stands alone at the bottom left')
    goal = aims(FIELD)
    b = [*FLOOR, *people(True), *(throw(FIELD[a], FIELD[q], side=7 if goal[q] == a else 0) for a, q in goal.items())]
    save('3-throws.svg', 800, 440, b, 'The same hall with an arrow from each to the nearest one. Five pairs throw at each other. The champion throws at the fat man, and nobody throws at the champion, who is the only one without cream in the face')

    # ---- 3: the professor's board
    b, P = ['<rect width="800" height="440" fill="#fbf4e4"/>', '<rect x="70" y="24" width="660" height="392" rx="6" fill="#c9a273" stroke="#6b4526" stroke-width="4"/>', *(line(72, v, 728, v, '#b48c5c', 1.6) for v in (102, 180, 258, 336))], {k: BX(p) for k, p in NAILS.items()}
    gone = closest(NAILS)
    for s in strings(NAILS):
        ends = max(combinations(s, 2), key=lambda q: dist(P[q[0]], P[q[1]]))
        c, w = (RED, 5) if s == gone[2] else ('#4d6f86', 3.4) if len(s) == 2 else ('#fffdf4', 3.4)
        b += [cord(P[ends[0]], P[ends[1]], c, w, 26)]
    b += [nail(P[k], RED if k == gone[1] else '#6b7480', 11 if k == gone[1] else 9) for k in P]
    b += [line(590, 58, 626, 58, '#fffdf4', 5), *(nail((640+22*i, 58), r=6) for i in range(3)), line(590, 88, 626, 88, '#4d6f86', 5), *(nail((640+22*i, 88), r=6) for i in range(2))]
    save('3-nails.svg', 800, 440, b, 'A wooden board with seven nails: the corners of a triangle, the middles of its sides and the centre. Six white strings lie over three nails each. Three dark strings lie over two nails, and one of them is red. It is the one closest to the red nail in the centre')

    # ---- 4: why there cannot be three
    X, Q, N, F, W = (250, 78), (250, 330), (372, 330), (640, 330), (120, 330)
    b = ['<rect width="800" height="400" fill="#3f5a50"/>', line(40, 330, 760, 330, '#f2efe4', 4), line(*X, *Q, GOLD, 4), cord(X, F, '#f2efe4', 3.4, 70)]
    d = dist(X, F); u, v = (F[0]-X[0])/d, (F[1]-X[1])/d; k = (N[0]-X[0])*u+(N[1]-X[1])*v; foot = (X[0]+u*k, X[1]+v*k)
    b += [line(*N, *foot, '#f09a8f', 5), f'<path d="M250 312 h18 v18" fill="none" stroke="{GOLD}" stroke-width="2.4"/>', f'<path d="M{foot[0]-u*14:.1f} {foot[1]-v*14:.1f} l{-v*14:.1f} {u*14:.1f} l{u*14:.1f} {v*14:.1f}" fill="none" stroke="#f09a8f" stroke-width="2.4"/>']
    b += [f'<path d="M241 321 l18 18 M259 321 l-18 18" stroke="{GOLD}" stroke-width="4" stroke-linecap="round"/>', nail(X, RED, 12), nail(N, r=10), nail(F, r=10), nail(W, r=10)]
    assert dist(N, foot) < dist(X, Q)
    b += [text(278, 72, 'P', 22, '#f2efe4'), text(250, 372, 'Q', 22, '#f2efe4'), text(372, 372, 'B', 22, '#f2efe4'), text(640, 372, 'A', 22, '#f2efe4')]
    save('3-kelly.svg', 800, 400, b, 'A line with three nails. The red nail P stands above it, and a yellow line goes straight down to the cross Q. Two nails, B and A, are to the right of the cross. A slanting line goes from P to A, the far one. The short pink line from B to it is much shorter than the yellow one')

    # ---- the still picture of the play
    P = dict(enumerate(SEVEN)); goal = aims(P); hit = set(goal.values())
    b = ['<rect x="4" y="4" width="410" height="292" rx="8" fill="#ecdcb8" stroke="#8a5a2b" stroke-width="3"/>', *(f'<circle cx="{P[i][0]}" cy="{P[i][1]+6}" r="33" fill="none" stroke="{GREEN}" stroke-width="4"/>' for i in P if i not in hit)]
    b += [throw(P[a], P[q], .8, side=6 if goal[q] == a else 0) for a, q in goal.items()]+[face(*P[i], w, .8, False, 22) for i, w in enumerate('FESCMPH')]
    save('play-still.svg', 418, 300, b, 'Seven people on a floor, with an arrow from each to the nearest one. Round two of them is a green ring: nobody throws at them')
