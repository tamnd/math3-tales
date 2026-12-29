"""The pictures of T1 4.4: the washhouse, the walk in the ring of five, and the pegs of the ring of seven."""
from math import cos, pi, radians, sin

from kit import BLUE, GOLD, INK, PAPER, RED, SKIN, SOFT, WOOD, cat, line, person, save, text

HILL, HILL2, WALL, STONE = '#7f9a76', '#8fa888', '#efe6d2', '#d9d2c3'
ROPE, DARK = '#c9a66b', '#8a6a3a'
YES, NO = '#fffdf7', '#3b3a36'


def quenna(x, y, s=1.0, look=1, arm=20, ear=False):
    """Quennadom: broad, a green dress, a yellow headscarf; ear: the scarf pushed back from the ear."""
    a = radians(arm)
    ax, ay = 11+38*cos(a), -84-38*sin(a)
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-7 -14 V-3 H-1 M8 -14 V-3 H14" fill="none" stroke="#5a3a28" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M-13 -94 H13 C16 -70 24 -40 27 -12 H-27 C-24 -40 -18 -70 -13 -94 Z" fill="#5c7f4a" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"/><path d="M0 -76 H14 L22 -18 H-4 Z" fill="#efe3c8" stroke="{INK}" stroke-width=".8"/>'
    g += f'<line x1="11" y1="-84" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{PAPER}" stroke-width="12" stroke-linecap="round"/><line x1="11" y1="-84" x2="{ax:.1f}" y2="{ay:.1f}" stroke="#5c7f4a" stroke-width="9" stroke-linecap="round"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="5" fill="{SKIN}"/>'
    g += f'<ellipse cx="1" cy="-111" rx="15" ry="16.5" fill="{SKIN}"/><path d="M-13 -100 C-22 -118 -10 -134 4 -131 C14 -129 17 -122 16 -116 C6 -122 -2 -120 -6 -112 C-6 -104 -2 -98 2 -95 C-4 -93 -10 -95 -13 -100 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.1"/>'
    g += (f'<path d="M-15 -128 C-28 -122 -30 -104 -20 -94" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linecap="round"/><path d="M-4 -115 q-7 -2 -6 5 q1 7 6 5" fill="#e6b68c" stroke="{INK}" stroke-width="1.1"/>' if ear else f'<path d="M0 -95 l-5 12 M2 -95 l5 11" stroke="{GOLD}" stroke-width="5" stroke-linecap="round"/>')
    g += f'<circle cx="6" cy="-112" r="1.7" fill="{INK}"/><circle cx="12" cy="-112" r="1.7" fill="{INK}"/><path d="M5 -103 q4 2.5 7 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/></g>'
    return g


def strand(d, w=11):
    """A thick rope along a path."""
    return f'<path d="{d}" fill="none" stroke="{DARK}" stroke-width="{w}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{ROPE}" stroke-width="{w-3}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{DARK}" stroke-width="{w-3}" stroke-dasharray="1.6 7"/>'


def opens(a, p): return a % p in {x*x % p for x in range(1, p)}


def heads(*cs):
    return '<defs>'+''.join(f'<marker id="h{c[1:]}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="{c}"/></marker>' for c in cs)+'</defs>'


BLUEP = '#4f7fb0'


def way(k, p): return sin(2*pi*k/p), -cos(2*pi*k/p)


def steps(x, y, p, u, signs):
    """The corners of the walk from (x, y): a step of length u toward (1) or away from (-1) each place."""
    pts = [(x, y)]
    for k, s in signs: pts += [(pts[-1][0]+s*u*way(k, p)[0], pts[-1][1]+s*u*way(k, p)[1])]
    return pts


def sock(x, y, c, s=1.0):
    return f'<path transform="translate({x:.1f} {y:.1f}) scale({s})" d="M-9 -16 H5 V1 C10 4 16 6 16 11 C16 16 8 17 2 14 C-4 11 -9 8 -9 2 Z" fill="{c}" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"/>'


def peg(x, y, blue, s=1.0):
    c = BLUEP if blue else '#dcb983'
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-6 0 L-4 -26 L-1 -34 L-1 0 Z M6 0 L4 -26 L1 -34 L1 0 Z" fill="{c}" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"/><path d="M-6 -20 h12" stroke="{INK}" stroke-width="2.4"/></g>'


# ---- 1: the washhouse, cut open at door nought
b = ['<rect width="720" height="420" fill="#dfe6e2"/>', f'<path d="M0 420 V128 Q360 40 720 128 V420 Z" fill="{WALL}" stroke="{INK}" stroke-width="2"/>', f'<path d="M0 340 Q360 270 720 340 V420 H0 Z" fill="{STONE}" stroke="{INK}" stroke-width="1.4"/>']
for y in (128, 176, 224, 272):
    b += [f'<path d="M0 {y+30} Q360 {y-46} 720 {y+30}" fill="none" stroke="#d5c8ab" stroke-width="1.6"/>']
# the open doors 1 and 4: outside the rope with its pegs
for x0, x1, a in ((36, 128, 1), (592, 684, 4)):
    yl, yr = (333, 320) if a == 1 else (320, 333)
    b += [f'<path d="M{x0} {yl} V196 Q{(x0+x1)/2} 140 {x1} 196 V{yr} Z" fill="#c9d8dc" stroke="{INK}" stroke-width="4"/><path d="M{x0+2} 288 Q{(x0+x1)/2} 270 {x1-2} 288 V{yr-2} L{x0+2} {yl-2} Z" fill="{HILL}"/>']
    b += [strand(f'M{x0+3} 214 Q{(x0+x1)/2} 232 {x1-3} 214', 9)]+[peg(x0+16+i*20, 236+(3 if i in (1, 2) else 0), False, .7) for i in range(4)]
# the walled doors 2 and 3
for x0, x1 in ((228, 312), (408, 492)):
    b += [f'<path d="M{x0} 304 V170 Q{(x0+x1)/2} 118 {x1} 170 V304 Z" fill="#b9a98c" stroke="{INK}" stroke-width="4"/>']
    b += [f'<rect x="{x0+3+(i % 2)*0+j*26}" y="{172+i*22}" width="25" height="21" fill="{"#c7a98a" if (i+j) % 3 else "#b08f72"}" stroke="#8a7458" stroke-width="1.2"/>' for i in range(6) for j in range(3)]
for x, y, n in ((82, 138, 1), (270, 112, 2), (450, 112, 3), (638, 138, 4)): b += [f'<circle cx="{x}" cy="{y-9}" r="19" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>', text(x, y, n, 26, INK, 'middle', 'font-weight="700"')]
b += [f'<circle cx="360" cy="399" r="17" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>', text(360, 408, 0, 25, INK, 'middle', 'font-weight="700"')]
b += [quenna(360, 366, 1.35, 1, 40, True)]+[f'<path d="M{400+i*15} {196-i*11} q12 14 2 32" fill="none" stroke="{RED}" stroke-width="3.4" stroke-linecap="round"/>' for i in range(3)]
b += [person('oliver', 182, 388, 1.12, 1, 60), person('alice', 508, 392, 1.12, -1, 12)]
b += [f'<path d="M560 340 H678 L668 402 H570 Z" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><path d="M564 358 H674 M567 384 H671" stroke="#8d949b" stroke-width="5"/>', cat(620, 340, .85, INK, -1)]
save('1-wash.svg', 720, 420, b, 'Inside a round stone washhouse with doors 1 and 4 open and doors 2 and 3 walled up, door 0 in front; Quennadom stands in the middle and sings with her scarf pushed back; Oliver counts the doors, Alice listens, the cat sits on the edge of a wash tub; outside a rope with clothes pegs')

# ---- 2: two walks
b = [heads(INK, RED, DARK), f'<rect width="720" height="380" fill="{PAPER}"/>', line(360, 24, 360, 356, SOFT, 1.4)]
u = 84
for ox, oy, sg in ((180, 190, [(k, 1) for k in range(5)]), (540, 190, [(1, 1), (2, -1), (3, -1), (4, 1)])):
    for k in range(5):
        x, y = way(k, 5)
        c = '#fffdf7' if sg[0][0] == 0 or k in (1, 4) else '#57544d'
        b += [sock(ox+146*x, oy+8+146*y, '#d9d2c3' if k == 0 and sg[0][0] else c, 1.0), text(round(ox+146*x-25, 1), round(oy+14+146*y, 1), k, 22, INK, 'middle', 'font-weight="700"')]
    pts = steps(ox-42 if sg[0][0] == 0 else ox-12, oy+36 if sg[0][0] == 0 else oy+98, 5, u, sg)
    for i, (_, s) in enumerate(sg):
        (x0, y0), (x1, y1) = pts[i], pts[i+1]
        c = INK if s > 0 else RED
        b += [f'<path d="M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}" stroke="{c}" stroke-width="4.4" marker-end="url(#h{c[1:]})"/>']
    b += [f'<circle cx="{pts[0][0]:.1f}" cy="{pts[0][1]:.1f}" r="7" fill="{PAPER}" stroke="{INK}" stroke-width="2.6"/>']
    if sg[0][0]:
        b += [f'<path d="M{pts[0][0]-16:.1f} {pts[0][1]:.1f} V{pts[-1][1]:.1f} m-7 0 h14 M{pts[0][0]-23:.1f} {pts[0][1]:.1f} h14" fill="none" stroke="{BLUE}" stroke-width="2.4"/>', text(round(pts[0][0]-26, 1), oy+10, '2.236', 23, BLUE, 'end', 'font-weight="700"')]
save('2-walk.svg', 720, 380, b, 'Two rings of five socks numbered 0 to 4; on the left five steps toward all socks make a closed figure with five corners; on the right two steps toward 1 and 4 and two red steps away from 2 and 3 lead 2.236 steps straight ahead')

# ---- 3: the seven baskets
b = [f'<rect width="740" height="300" fill="{PAPER}"/>']
for m in range(7):
    x = 62+m*103
    ps = [opens(a, 7) == opens(m-a, 7) for a in range(1, 7) if (m-a) % 7]
    ps.sort(reverse=True)
    b += [f'<path d="M{x-44} 78 H{x+44} L{x+36} 204 H{x-36} Z" fill="#ead9b4" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>']+[f'<path d="M{x-42+j*1.6:.1f} {104+j*25} H{x+42-j*1.6:.1f}" stroke="#cfb780" stroke-width="1.6"/>' for j in range(4)]
    b += [peg(x-22+(i % 3)*22, 136+(i//3)*52, not v, 1.12) for i, v in enumerate(ps)]
    b += [text(x, 60, m, 27, INK, 'middle', 'font-weight="700"')]
    n = sum(1 if v else -1 for v in ps)
    b += [text(x, 252, f'{n:+d}'.replace('-', '−'), 29, BLUEP if n < 0 else '#8a6a3a', 'middle', 'font-weight="700"')]
save('3-pegs.svg', 740, 276, b, 'Seven baskets with the numbers 0 to 6; in basket 0 six blue pegs, below it minus 6; in each of the baskets 1 to 6 three plain pegs and two blue ones, below it plus 1')

# ---- the still picture of the play
b = [heads(INK, RED), f'<rect width="640" height="300" fill="{PAPER}"/>', f'<circle cx="170" cy="150" r="98" fill="{WALL}" stroke="{INK}" stroke-width="2"/>']
for k in range(7):
    x, y = way(k, 7)
    b += [f'<circle cx="{170+98*x:.1f}" cy="{150+98*y:.1f}" r="13" fill="{ROPE if k == 0 else YES if opens(k, 7) else NO}" stroke="{INK}" stroke-width="2"/>', text(round(170+126*x, 1), round(158+126*y, 1), k, 22, INK, 'middle', 'font-weight="700"')]
pts = steps(372, 206, 7, 90, [(k, 1 if opens(k, 7) else -1) for k in range(1, 7)])
for i in range(6): b += [f'<path d="M{pts[i][0]:.1f} {pts[i][1]:.1f} L{pts[i+1][0]:.1f} {pts[i+1][1]:.1f}" stroke="{ROPE if opens(i+1, 7) else INK}" stroke-width="5" stroke-linecap="round"/>']
b += [f'<path d="M{pts[0][0]:.1f} {pts[0][1]:.1f} L{pts[-1][0]:.1f} {pts[-1][1]:.1f}" stroke="{RED}" stroke-width="4" stroke-dasharray="9 7"/>', f'<circle cx="{pts[0][0]:.1f}" cy="{pts[0][1]:.1f}" r="8" fill="{PAPER}" stroke="{INK}" stroke-width="2.6"/><circle cx="{pts[-1][0]:.1f}" cy="{pts[-1][1]:.1f}" r="9" fill="{RED}" stroke="{INK}" stroke-width="2"/>']
save('play-still.svg', 640, 300, b, 'A ring with the places 0 to 6, of which 1, 2 and 4 are white and 3, 5 and 6 black; beside it a walk of six steps that ends exactly at the right side of its start')
