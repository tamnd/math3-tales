"""The pictures of D11 4.2. The ropes, the friends and the net are the ones of sums.py."""
from itertools import pairwise
from math import cos, radians, sin

from kit import GOLD, GREEN, INK, RED, SKIN, line, person, save
from sums import CORDS, FRIENDS, PEOPLE, ROPE, farthest

CORAL = '#a8202e'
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


def room(h, floor):
    return [f'<rect width="800" height="{h}" fill="#efdcb8"/><path d="M0 {floor} H800 V{h} H0 Z" fill="#9a7450"/>', *(line(0, y, 800, y, '#7d5c3e', 1.8) for y in range(floor+24, h, 32))]


def knot(p, c='#b98a45', w=7):
    """A rope through the points p, thick, with a lighter thread in the middle."""
    d = f'M{p[0][0]:.1f} {p[0][1]:.1f}'
    for (x1, y1), (x2, y2) in pairwise(p): d += f' Q{(x1+x2)/2:.1f} {(y1+y2)/2+12:.1f} {x2:.1f} {y2:.1f}'
    return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+2}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#e8d3a0" stroke-width="{w/3:.1f}" stroke-dasharray="5 6"/>'


def lizard(x, y, s=1.0, turn=0):
    """The lizard, seen from above, red with a long tail."""
    legs = ''.join(f'<path d="M{a} {b} q{c} {d} {e} {f}" fill="none" stroke="{CORAL}" stroke-width="4" stroke-linecap="round"/>' for a, b, c, d, e, f in ((10, 5, 4, 8, 12, 10), (10, -5, 4, -8, 12, -10), (-12, 5, -4, 8, -12, 9), (-12, -5, -4, -8, -12, -9)))
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({s})">{legs}<path d="M-14 0 C-34 -10 -40 12 -62 2" fill="none" stroke="{CORAL}" stroke-width="6" stroke-linecap="round"/><ellipse rx="20" ry="8" fill="{CORAL}" stroke="{INK}" stroke-width="1.4"/><path d="M16 -6 Q34 -8 38 0 Q34 8 16 6 Z" fill="{CORAL}" stroke="{INK}" stroke-width="1.4"/><circle cx="29" cy="-4" r="1.8" fill="{INK}"/><circle cx="29" cy="4" r="1.8" fill="{INK}"/><path d="M-10 0 h22" stroke="#e8c98a" stroke-width="2" stroke-dasharray="2 4"/></g>'


if __name__ == '__main__':
    # ---- 1: the rope goes round the mast from hand to hand
    b = [*room(500, 330), '<path d="M0 0 H800 V54 H0 Z" fill="#bcd6de"/>', *(line(x, 0, x, 54, '#7f9aa3', 3) for x in range(40, 800, 80)), line(0, 54, 800, 54, '#7f9aa3', 5)]
    b += ['<ellipse cx="420" cy="352" rx="118" ry="28" fill="#7d5c3e"/><path d="M400 0 H440 L444 352 H396 Z" fill="#a97c4b" stroke="#6b4526" stroke-width="2.4"/>', '<path d="M404 98 L448 88 L452 120 L408 130 Z" fill="#fffdf4" stroke="#6b4526" stroke-width="2"/>', f'<circle cx="427" cy="96" r="3.4" fill="{INK}"/>']
    P = dict(E=(196, 252), M=(262, 356), S=(170, 390), C=(300, 440), O=(520, 440), F=(334, 246), T=(530, 250), H=(610, 350), P=(690, 264), L=(716, 420))
    hand = lambda w: (P[w][0], P[w][1]+FOLK[w][0]+34)
    b += [face(*P[w], w, 1.25, False, 52) for w in sorted(P, key=lambda w: P[w][1]) if P[w][1] < 300]
    b += [knot([hand(w) for w in ROPE])]
    b += [face(*P[w], w, 1.25, False, 52) for w in sorted(P, key=lambda w: P[w][1]) if P[w][1] >= 300]
    b += [f'<circle cx="{hand(w)[0]}" cy="{hand(w)[1]}" r="7" fill="{SKIN}" stroke="{INK}" stroke-width="1.6"/>' for w in ROPE]
    b += [person('oliver', 88, 490, 1.2, 1, 40), person('alice', 32, 492, 1.2, 1, 60)]
    save('2-walk.svg', 800, 500, b, 'Eight people stand round the mast and hold one rope, which goes criss-cross from hand to hand. It ends at the woman with the feather hat. Two others stand on the right without a rope: the woman with two plaits and the lizard keeper')

    # ---- 2: the rope laid out straight, and the five friends of the end
    b, x, y = ['<rect width="800" height="330" fill="#fbf4e4"/>'], {w: 62+96*i for i, w in enumerate(ROPE)}, 236
    b += [f'<path d="M{x["M"]-34} {y+66} V{y-190} H{x["H"]+44} V{y+66} Z" fill="#dfe8d2" stroke="{GREEN}" stroke-width="2" stroke-dasharray="7 6"/>']
    for f in FRIENDS['H']:
        if f == 'T': continue
        far, d = f == farthest(ROPE), x['H']-x[f]
        b += [f'<path d="M{x["H"]} {y-34} C{x["H"]-d*.12:.0f} {y-52-d*.27:.0f} {x[f]+d*.12:.0f} {y-52-d*.27:.0f} {x[f]} {y-26}" fill="none" stroke="{RED if far else GREEN}" stroke-width="{6 if far else 3}" stroke-linecap="round" {"" if far else "stroke-dasharray=\'2 8\'"}/>']
    b += [knot([(x[w], y+34) for w in ROPE])]
    b += [face(x[w], y, w, 1.15, False, 40) for w in ROPE]
    b += [f'<circle cx="{x[w]}" cy="{y+37}" r="6.5" fill="{SKIN}" stroke="{INK}" stroke-width="1.6"/>' for w in ROPE]
    save('2-stuck.svg', 800, 330, b, 'Eight people in a row hold a rope: the elder son, the sailor, the small son, the man with the chips, the old lady, the fat man, the cup turner and the woman with the feather hat. Dotted lines go from the last one back to her friends. The thick red line goes to the farthest of them, the sailor, and closes a ring of seven')

    # ---- 3: Edmund's net
    K = [(82, 92), (214, 150), (366, 178), (524, 132), (668, 70), (170, 286), (76, 356), (416, 306), (330, 392), (508, 392), (606, 236), (714, 330)]
    b = ['<rect width="800" height="440" fill="#9a7450"/>', *(line(0, v, 800, v, '#7d5c3e', 1.8) for v in range(40, 440, 40))]
    b += [knot([K[i], K[j]]) for i, j in CORDS]
    b += [f'<circle cx="{u}" cy="{v}" r="13" fill="#b98a45" stroke="{INK}" stroke-width="2"/><path d="M{u-7} {v-3} q7 9 14 0" fill="none" stroke="#e8d3a0" stroke-width="3"/>' for u, v in K]
    b += [lizard(708, 40, 1.15, -35)]
    save('2-net.svg', 800, 440, b, 'A net of twelve knots and eleven cords lies on the floor. It branches, and nowhere do the cords make a ring. At one of its ends sits a red lizard')

    # ---- the still picture of the play
    b, Q = ['<rect x="4" y="4" width="410" height="372" rx="8" fill="#efe3c6" stroke="#8a5a2b" stroke-width="3"/>'], {w: (209+152*sin(radians(36*i)), 178-128*cos(radians(36*i))) for i, w in enumerate(PEOPLE)}
    b += [f'<circle cx="209" cy="190" r="12" fill="#a97c4b" stroke="{INK}" stroke-width="2"/>', knot([(u, v+14) for u, v in (Q[w] for w in 'EMSC')])]
    b += [f'<circle cx="{Q[w][0]:.1f}" cy="{Q[w][1]+8:.1f}" r="35" fill="none" stroke="{GREEN}" stroke-width="4"/>' for w in FRIENDS['C'] if w not in 'EMSC']
    b += [face(*Q[w], w, .95, False, 24) for w in PEOPLE]
    save('play-still.svg', 418, 380, b, 'Ten people round a mast. A rope goes from the elder son to the sailor, the small son and the man with the chips. Round three of the others are green rings: they may get the rope next')
