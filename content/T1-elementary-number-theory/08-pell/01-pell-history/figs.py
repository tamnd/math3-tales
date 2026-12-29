"""The pictures of T1 8.1: the will in front of the barn, the small sums, the gaps between squares, and the misses for 61."""
from math import isqrt

from kit import BLUE, GOLD, GREEN, INK, RED, WOOD, cat, line, person, save, text

SKY, GRASS, GRASS2, BARN, LEAF = '#dcebf0', '#9dbb7d', '#86a868', '#a9764a', '#5f8f55'
BOLD = 'font-weight="700"'


def notary(x, y, s=1.0, look=1, arm=20, shade=True):
    """The notary: small, a dark blue dress, a grey knot of hair and a green umbrella."""
    g = person(('clara', dict(h=112, coat='#39475c', hair='#b9b4a8')), 0, 0, 1, 1, arm).replace('#b98a55', '#39475c')
    u = f'<path d="M-14 -66 V-150" stroke="{INK}" stroke-width="3"/><path d="M-62 -142 Q-14 -196 34 -142 Q22 -150 10 -142 Q-2 -150 -14 -142 Q-26 -150 -38 -142 Q-50 -150 -62 -142 Z" fill="{GREEN}" stroke="{INK}" stroke-width="1.6"/>' if shade else ''
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{u}{g}</g>'


def eldest(x, y, s=1.0, look=1, arm=-62):
    """The eldest cousin: a hat, a waistcoat and a moustache with wax."""
    return person(('dealer', dict(coat='#55604a', hair='#3d332b')), x, y, s, look, arm)


def middle(x, y, s=1.0, look=1, arm=-40):
    """The middle cousin: a brick red shirt and dark hair."""
    return person(('nell', dict(coat='#a4553f', hair='#3a2c26')), x, y, s, look, arm).replace('#f3ecd9', '#a4553f')


def youngest(x, y, s=1.0, look=1, arm=-62):
    """The youngest cousin: tall and thin, a light green jacket and boots that are too large."""
    g = person(('oliver', dict(h=140, coat='#7f9a4e', hair='#c08a45', legs='#5a5148')), 0, 0, 1, 1, arm).replace('stroke="#fff" stroke-width="3" opacity=".75"', 'stroke="none"')
    g += ''.join(f'<path d="M{d} -26 h13 l1 14 q12 1 13 12 h-27 Z" fill="#4a3a2c" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"/>' for d in (-14, 1))
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def hills(w, h, top):
    return [f'<rect width="{w}" height="{h}" fill="{SKY}"/><path d="M0 {top} C{w*.16} {top-62} {w*.3} {top-70} {w*.46} {top-14} C{w*.6} {top-86} {w*.82} {top-104} {w} {top-34} V{h} H0 Z" fill="{GRASS2}"/><rect y="{top}" width="{w}" height="{h-top}" fill="{GRASS}"/>']


def barn(x, y, s=1.0, door=''):
    """The barn: boards, a red roof, no window; (x, y) is the middle of its base. door is drawn on the door, 100 wide and 124 high."""
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="-120" y="-160" width="240" height="160" fill="{BARN}" stroke="{INK}" stroke-width="2"/>'
    g += ''.join(f'<path d="M{u} -160 V0" stroke="#8a5d38" stroke-width="1.6"/>' for u in range(-96, 120, 24))+f'<path d="M-140 -156 L-92 -232 H92 L140 -156 Z" fill="#b5533c" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
    return g+f'<rect x="-50" y="-124" width="100" height="124" fill="#8f6137" stroke="{INK}" stroke-width="2"/><g transform="translate(-50 -124)">{door}</g></g>'


def bell(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -8 V4" stroke="{INK}" stroke-width="3"/><path d="M-9 4 Q0 -4 9 4 L14 30 Q18 36 20 40 H-20 Q-18 36 -14 30 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/><circle cy="43" r="4.5" fill="{INK}"/></g>'


def pear(x, y, s=1.0):
    """The pear tree with the eighth bell; (x, y) is the foot of the trunk."""
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-9 0 C-6 -50 -8 -80 -30 -110 M9 0 C6 -50 10 -84 36 -116 M0 -70 V-130" fill="none" stroke="{WOOD}" stroke-width="13" stroke-linecap="round"/>'
    g += ''.join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="{LEAF}"/>' for a, b, r in ((-52, -140, 38), (0, -186, 48), (52, -146, 40), (-24, -160, 38), (28, -168, 36)))
    return g+f'<path d="M0 -150 V-112" stroke="{INK}" stroke-width="2"/>'+bell(0, -108, 1.0)+'</g>'


def clock(x, y, s=1.0):
    """The alarm clock, set to twelve; (x, y) is the middle of its base."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-8 -2 l-5 3 M8 -2 l5 3" stroke="{INK}" stroke-width="3"/><circle cx="-8" cy="-31" r="6" fill="{GOLD}" stroke="{INK}"/><circle cx="8" cy="-31" r="6" fill="{GOLD}" stroke="{INK}"/><circle cy="-15" r="14" fill="#fff" stroke="{INK}" stroke-width="2.4"/><path d="M0 -15 V-26 M0 -15 L5 -9" stroke="{RED}" stroke-width="2.2" stroke-linecap="round"/></g>'


def grid(a, b, u, c, x=0, y=0, w=1.3):
    """a by b tiles of side u; (x, y) is the upper left corner."""
    return ''.join(f'<rect x="{x+i*u:.1f}" y="{y+j*u:.1f}" width="{u}" height="{u}" fill="{c}" stroke="{INK}" stroke-width="{w}"/>' for i in range(a) for j in range(b))


if __name__ == '__main__':
    # ---- 1: the will
    b = [*hills(760, 420, 178), pear(652, 236, 1.1), barn(476, 250, .86)]
    b += [f'<path d="M0 {y} H340" stroke="#7f9f62" stroke-width="2.4"/>' for y in (196, 222, 256)]+[f'<path d="M{x} 186 L{x-60} 276" stroke="#7f9f62" stroke-width="2.4"/>' for x in (70, 170, 270, 360)]
    b += [eldest(66, 236, .6, 1, -8), f'<path d="M96 192 Q136 214 176 206" fill="none" stroke="{INK}" stroke-width="2.4" stroke-dasharray="5 3"/>', middle(236, 232, .6, 1, -46), f'<circle cx="266" cy="221" r="12" fill="none" stroke="{INK}" stroke-width="2.6"/><path d="M254 192 L266 221" stroke="{INK}" stroke-width="2.4"/>', youngest(334, 262, .62, -1, 30)]
    b += [f'<rect x="506" y="336" width="104" height="44" fill="#c9a36c" stroke="{INK}" stroke-width="2"/><path d="M506 351 H610 M506 366 H610" stroke="{INK}" stroke-width="1.4"/>', notary(540, 336, 1.0, -1, 14), clock(592, 336, 1.0)]
    b += [f'<path d="M480 232 h42 v46 h-42 Z" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'+''.join(f'<path d="M486 {y} h30" stroke="{INK}" stroke-width="1.4"/>' for y in range(241, 274, 8))]
    b += [person('alice', 330, 396, 1.08, 1, -20), person('oliver', 254, 400, 1.08, 1, -62), person('abel', 168, 402, 1.02, 1, -55), cat(414, 400, .8)]
    save('1-will.svg', 760, 420, b, 'A small woman with a green umbrella stands on a crate and reads from a sheet of paper, with an alarm clock beside her; behind her a barn without windows and a pear tree with a bell in it; far away a man with a chain, a woman with a measuring wheel and a man in large boots; in front Alice, Oliver, the professor and the cat')

    # ---- 2: two small sums
    A, B, C = '#d98a5b', '#7fa8c4', '#9dbb7d'
    u = 40
    b = [grid(2, 2, u, A, 16, 90), grid(2, 2, u, B, 108, 90), grid(1, 1, u, GOLD, 200, 130, 2.6), text(166, 40, '2 · 4 + 1 = 9', 28, INK, 'middle', BOLD)]
    x, y = 298, 70
    b += [text(269, 142, '=', 34)] + [grid(2, 2, u, A, x, y), grid(1, 1, u, B, x+80, y), grid(1, 1, u, B, x+80, y+40), grid(1, 1, u, B, x, y+80), grid(1, 1, u, B, x+40, y+80), grid(1, 1, u, GOLD, x+80, y+80, 2.6)]
    b += [line(442, 24, 442, 216, '#d8d2c2', 2)]
    b += [grid(1, 1, u, A, 462, 110), grid(1, 1, u, B, 510, 110), grid(1, 1, u, C, 558, 110), grid(1, 1, u, GOLD, 606, 110, 2.6), text(667, 142, '=', 34), text(600, 40, '3 · 1 + 1 = 4', 28, INK, 'middle', BOLD)]
    b += [grid(1, 1, u, A, 688, 90), grid(1, 1, u, B, 728, 90), grid(1, 1, u, C, 688, 130), grid(1, 1, u, GOLD, 728, 130, 2.6)]
    save('2-small.svg', 780, 230, b, 'Left two squares of four tiles and one gold tile make a square of nine tiles; right three single tiles and one gold tile make a square of four tiles')

    # ---- 3: four stones, and the gaps
    u, COL = 46, ['#f3ecd9', '#d98a5b', '#7fa8c4', '#9dbb7d', '#e8d9a8']
    b = [grid(1, 1, 92, '#c9c4b6', 40+98*i, 60+98*j, 2) for i in (0, 1) for j in (0, 1)]
    b += [f'<rect x="34" y="54" width="202" height="202" fill="none" stroke="{RED}" stroke-width="4"/>', text(135, 36, '4 = 2 · 2', 28, INK, 'middle', BOLD)]
    x0, y0 = 330, 26
    for k in range(1, 6):
        b += [grid(1, 1, u, COL[k-1], x0+i*u, y0+j*u) for i in range(k) for j in range(k) if max(i, j) == k-1]
    b += [f'<rect x="{x0}" y="{y0}" width="{k*u}" height="{k*u}" fill="none" stroke="{INK}" stroke-width="3"/>' for k in range(1, 6)]
    b += [text(x0+(k-.5)*u, y0+(k-.5)*u+9, k*k, 25, INK, 'middle', BOLD) for k in range(1, 6)]
    b += [text(604, y0+k*u+31, f'{k*k} + {2*k+1} = {(k+1)**2}', 27, INK, 'start', BOLD) for k in range(1, 5)]
    save('3-gaps.svg', 780, 282, b, 'Left four stones that touch each other make one square; right a square that grows by edges of 3, 5, 7 and 9 tiles, with 1, 4, 9, 16 and 25 in the corners')

    # ---- 4: the misses for 61
    X, Y0, S = lambda y: 62+17*y, 160, 10.4
    b = [line(62, Y0, 752, Y0, INK, 2)]+[line(62, Y0-S*k, 752, Y0-S*k, '#e6e0d0', 1.4) for k in (-10, -5, 5, 10)]
    b += [text(50, Y0-S*k+8, f'+{k}' if k > 0 else str(k).replace('-', '−'), 24, INK, 'end') for k in (-10, -5, 5, 10)]+[text(50, Y0+8, 0, 24, INK, 'end')]
    b += [f'<path d="M62 {Y0-S:.1f} H752" stroke="{RED}" stroke-width="3" stroke-dasharray="8 6"/><path d="M752 {Y0-S:.1f} V{Y0-S-44:.1f} l-30 11 l30 11" fill="{RED}" stroke="{RED}" stroke-width="2.6" stroke-linejoin="round"/>']
    for y in range(1, 41):
        r = isqrt(61*y*y); m = min((r*r-61*y*y, (r+1)**2-61*y*y), key=abs)
        if abs(m) <= 10: b += [line(X(y), Y0, X(y), Y0-S*m, BLUE, 3), f'<circle cx="{X(y)}" cy="{Y0-S*m:.1f}" r="6.5" fill="{BLUE}"/>']
        if y in (1, 5, 21): b += [text(X(y)+13, Y0-S*m+(16 if m < 0 else -4), f'{m:+d}'.replace('-', '−'), 26, INK, 'start', BOLD)]
    b += [text(X(y), 322, y, 24) for y in (1, 5, 10, 21, 30, 40)]
    save('4-misses.svg', 780, 336, b, 'Small sides from 1 to 40 along a line, and for each good one the distance to the nearest square: 3 too many at 1, 4 too few at 5, 5 too few at 21; a dashed red line with a flag shows one too many, and no dot lies on it')

    # ---- the still picture of the play
    b = [grid(2, 2, 26, '#d98a5b', 26+62*i, 70) for i in range(2)]+[line(170, 140, 346, 140, INK, 3)]
    b += [line(170+22*k, 133, 170+22*k, 147, INK, 2) for k in range(9)]+[f'<path d="M280 140 V74 l-34 13 l34 13" fill="{RED}" stroke="{RED}" stroke-width="3" stroke-linejoin="round"/><circle cx="324" cy="140" r="11" fill="{BLUE}"/>', text(280, 176, '+1', 26, RED, 'middle', BOLD), text(180, 40, '61 · 1 + 3 = 64', 26, INK, 'middle', BOLD)]
    save('play-still.svg', 360, 196, b, 'Some square fields, a line with a mark on it, and a flag at plus one')
