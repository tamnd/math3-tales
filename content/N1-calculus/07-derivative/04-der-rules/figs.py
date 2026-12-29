"""The pictures of N1 7.4: the train of wheels, the hole with its two strips, the round drum and the lemon."""
from math import cos, pi, sin

from kit import BLUE, GREEN, INK, RED, SOFT, WOOD, arrow, line, person, save, text

STONE, WATER, WALL, BRASS = '#b9b6ad', '#8fb3cf', '#efe6d3', '#c79a2b'
MILLER = ('clara', dict(coat='#efe9dc', hair='#8a7f74'))


def curve(pts, c=BLUE, w=2.4, extra=''):
    return f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def gear(x, y, n, m=5.0, turn=0.0, c='#cfa56d'):
    """A toothed wheel with n teeth; its radius is n*m/2, so two of them fit when their middles are (n+k)*m/2 apart."""
    r, t = n*m/2, m*.9
    p = [(x+q*cos(2*pi*(k+d)/n+turn), y+q*sin(2*pi*(k+d)/n+turn)) for k in range(n) for d, q in ((-.27, r-t), (-.15, r+t), (.15, r+t), (.27, r-t))]
    return [f'<path d="M{" L".join(f"{a:.1f} {b:.1f}" for a, b in p)} Z" fill="{c}" stroke="{INK}" stroke-width="1.7" stroke-linejoin="round"/>', f'<circle cx="{x}" cy="{y}" r="{r*.14:.1f}" fill="{INK}"/>']


def turned(x, y, half, r, f, c, turns, w=5):   # a drum seen from the side: f gives the radius at -1..1, turns are the places of the rope
    up = [(x+half*k/40, y-f(k/40)*r) for k in range(-40, 41)]
    b = [line(x-half-26, y, x+half+26, y, INK, 5), f'<path d="M{" L".join(f"{a:.1f} {q:.1f}" for a, q in up+[(a, 2*y-q) for a, q in reversed(up)])} Z" fill="{c}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>']
    return b+[curve([(x+half*u-5*cos(pi*k/20), y-f(u)*r*cos(pi*k/20)) for k in range(21)], RED, w) for u in turns]


if __name__ == '__main__':
    # 1: the train
    W, H = 640, 330
    b = [f'<rect width="{W}" height="{H}" fill="{WALL}"/>']
    b += gear(108, 176, 12, 6.4)+gear(108+36*3.2, 176, 24, 6.4, pi/24+pi/12*0)
    b += [line(108, 176, 66, 134, INK, 8), line(66, 134, 48, 150, INK, 8), f'<circle cx="48" cy="150" r="9" fill="{BRASS}" stroke="{INK}" stroke-width="1.6"/>']
    b += [f'<circle cx="223" cy="176" r="42" fill="{WOOD}" stroke="{INK}" stroke-width="1.8"/>', f'<circle cx="223" cy="176" r="37" fill="none" stroke="{RED}" stroke-width="4.4"/>', f'<circle cx="223" cy="176" r="8" fill="{INK}"/>']
    b += [line(223, 139, 384, 60, RED, 4), line(396, 64, 396, 218, RED, 3), line(420, 64, 420, 218, RED, 3), line(444, 64, 444, 218, RED, 3), line(456, 62, 546, 62, RED, 4), line(560, 72, 560, 156, RED, 4)]
    b += [f'<rect x="376" y="44" width="88" height="34" rx="8" fill="{WOOD}" stroke="{INK}" stroke-width="1.8"/>', f'<rect x="382" y="206" width="76" height="30" rx="8" fill="{WOOD}" stroke="{INK}" stroke-width="1.8"/>']+[f'<circle cx="{x}" cy="{y}" r="10" fill="{BRASS}" stroke="{INK}" stroke-width="1.5"/>' for x, y in ((396, 61), (420, 61), (444, 61), (408, 221), (432, 221), (558, 64))]
    b += [f'<rect x="494" y="150" width="12" height="150" fill="{STONE}" stroke="{INK}" stroke-width="1.6"/>', f'<rect x="614" y="150" width="12" height="150" fill="{STONE}" stroke="{INK}" stroke-width="1.6"/>', f'<rect x="508" y="156" width="104" height="104" fill="#cfa56d" stroke="{INK}" stroke-width="2"/>', line(508, 190, 612, 190, INK, 1.4), line(508, 224, 612, 224, INK, 1.4), f'<rect x="508" y="262" width="104" height="38" fill="{WATER}"/>', line(480, 301, 640, 301, INK, 2), arrow(560, 250, 560, 204, GREEN, 5, 14)]
    b += [text(108, 246, '12', 24, INK), text(223, 292, '24', 24, INK), text(300, 82, '40 cm', 20, RED, 'end'), text(420, 268, '20 : 1', 21, INK), text(560, 322, '1 cm', 20, GREEN)]
    save('1-train.svg', W, H, b, 'A crank with a wheel of 12 teeth, which drives a wheel of 24 with a drum. A red rope runs from the drum through a block to a gate, and the gate rises')

    # 2: the hole
    W, H = 640, 260
    x, y, s = 60, 208, 11.2
    w, h, e = 40*s, 5*s*2.0, 22
    b = [f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{WATER}" stroke="{INK}" stroke-width="2"/>', f'<rect x="{x}" y="{y-h-e-5}" width="{w}" height="{e}" fill="{GREEN}" fill-opacity=".55" stroke="{INK}" stroke-width="1.6"/>', f'<rect x="{x+w+5}" y="{y-h}" width="{e}" height="{h}" fill="{BRASS}" fill-opacity=".7" stroke="{INK}" stroke-width="1.6"/>', f'<rect x="{x+w+5}" y="{y-h-e-5}" width="{e}" height="{e}" fill="{RED}" stroke="{INK}" stroke-width="1.6"/>']
    b += [text(x+w/2, y-h/2+8, '40 × 5', 26, INK), text(x+w/2, y-h-e-16, '40 · 1', 24, GREEN), text(x+w+e+20, y-h/2+8, '5 · 1', 24, '#8a6510', 'start'), text(x+w+e+18, y-h-e+8, '1 · 1', 20, RED, 'start'), text(x+w/2, y+32, '40', 20, INK), text(x-14, y-h/2+7, '5', 20, INK, 'end')]
    b += [arrow(x+36, y-h-e-12, x+36, y-h-e-44, GREEN, 4, 12), arrow(x+w+e+12, y-14, x+w+e+50, y-14, '#8a6510', 4, 12)]
    save('2-strips.svg', W, H, b, 'A rectangle marked 40 by 5. On top lies a long green strip, at the right side a short yellow one, and in the corner between them a small red square')

    # 3: the two drums
    W, H = 640, 308
    places = [-.8+.4*k for k in range(5)]
    b = [f'<rect width="{W}" height="{H}" fill="{WALL}"/>']
    b += turned(160, 116, 104, 50, lambda u: 1, WOOD, places)+turned(480, 116, 110, 78, lambda u: 1-u*u, '#dcb96a', places)
    for x0, f in ((160, lambda u: 40), (480, lambda u: 60*(1-u*u))):
        b += [line(x0-112, 286, x0+112, 286, INK, 1.6)]+[f'<rect x="{x0+104*u-11:.1f}" y="{286-f(u):.1f}" width="22" height="{f(u):.1f}" fill="{RED}" fill-opacity=".75" stroke="{INK}" stroke-width="1.3"/>' for u in places]
    b += [text(52, 240, '40', 20, RED, 'end'), text(480, 219, '60', 20, RED)]
    save('3-drums.svg', W, H, b, 'On the left a round drum, on the right a drum like a lemon, each with five red turns of rope. The bars below show how much rope each turn takes: always the same on the left, little, more, most, more, little on the right')

    # the play on paper: two gears and a strip of paper
    W, H = 620, 220
    b = gear(196, 116, 12, 4.6)+gear(196+36*2.3, 116, 24, 4.6, pi/24)+[f'<rect x="380" y="96" width="110" height="56" fill="{WATER}" stroke="{INK}" stroke-width="1.8"/>', f'<rect x="380" y="78" width="110" height="14" fill="{GREEN}" fill-opacity=".6" stroke="{INK}" stroke-width="1.4"/>', f'<rect x="494" y="96" width="14" height="56" fill="{BRASS}" fill-opacity=".7" stroke="{INK}" stroke-width="1.4"/>', f'<rect x="494" y="78" width="14" height="14" fill="{RED}" stroke="{INK}" stroke-width="1.4"/>']
    b += [text(196, 180, '12', 20, INK), text(279, 204, '24', 20, INK), person(MILLER, 104, 206, 1.12, 1, 10), person('alice', 566, 206, 1.05, -1, 30), line(14, 207, 606, 207, SOFT, 2)]
    save('play-still.svg', W, H, b, 'Two toothed wheels with 12 and 24 teeth, and a paper rectangle with two strips and a crumb in the corner')
