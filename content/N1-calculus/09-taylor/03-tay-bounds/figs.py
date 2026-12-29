"""The pictures of N1 9.3: the water that climbs as fast as it is high, two bands over the digits, and forty loaves."""
from math import exp, log

from kit import BLUE, INK, RED, SOFT, WOOD, cat, line, person, save, text

PAPER, BAND = '#fffdf6', '#f3dcae'


def curve(pts, c=BLUE, w=2.4, extra=''):
    return f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def baker(x, y, s=1.0, look=1, arm=None):       # a big man with white eyebrows and a white cap
    b = person(('magnus', dict(coat='#dfe5e8', hair='#ffffff', legs='#6b6a63')), x, y, s, look, arm)
    return b+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-17 -156 C-30 -176 -14 -186 -4 -180 C4 -190 22 -184 18 -172 C22 -164 16 -158 15 -154 Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/><path d="M0 -151 l7 -2 M9 -153 l7 2" stroke="#fff" stroke-width="3.4" stroke-linecap="round"/></g>'


def loaf(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-22 0 C-28 -20 -10 -24 0 -24 C10 -24 28 -20 22 0 Z" fill="#c98a45" stroke="{INK}" stroke-width="1.6"/><path d="M-10 -19 l5 9 M0 -20 l5 9 M10 -19 l4 8" stroke="#f0d3a4" stroke-width="2.4" stroke-linecap="round"/></g>'


def candle(x, y, h, s=1.0, burning=True):
    f = f'<path d="M0 {-h-22} C9 {-h-10} 7 {-h-3} 0 {-h-3} C-7 {-h-3} -9 {-h-10} 0 {-h-22} Z" fill="#f0a63a" stroke="{INK}" stroke-width="1.2"/>' if burning else ''
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-26 -5 H26 L18 3 H-18 Z" fill="#8fb0c4" stroke="{INK}" stroke-width="1.6"/><rect x="-8" y="{-h}" width="16" height="{h-4}" fill="#fbf3dc" stroke="{INK}" stroke-width="1.5"/>{f}</g>'


if __name__ == '__main__':
    # 1: as fast as it is high
    W, H = 640, 340
    X, Y = (lambda x: 96+430*x), (lambda y: 296-92*y)
    b = [line(X(-.1), Y(0), X(1.12), Y(0), SOFT, 1.8), curve([(X(x/100), Y(exp(x/100))) for x in range(0, 107)], BLUE, 5)]
    for x, s in ((0, '1'), (log(2), '2'), (1, '?')):
        h, d = exp(x), .135 if x else .16
        b += [line(X(x), Y(0), X(x), Y(h), BLUE, 7, 'opacity="0.45"'), text(X(x)-16, Y(h/2)+8, s, 26, BLUE, 'end')]
        b += [line(X(x-(d if x else 0)), Y(h-(d*h if x else 0)), X(x+d), Y(h+d*h), RED, 3.6), f'<circle cx="{X(x)}" cy="{Y(h):.1f}" r="6.5" fill="{INK}" stroke="#fff" stroke-width="1.5"/>']
    b += [text(X(.16)+12, Y(1.16)+22, '1', 26, RED, 'start'), text(X(log(2)+.135)+12, Y(2.27)+22, '2', 26, RED, 'start'), text(X(1.05)+20, Y(2.72)+30, '?', 26, RED, 'start')]
    b += [text(X(0), Y(0)+30, '0', 20), text(X(1), Y(0)+30, '1', 20)]
    save('1-water.svg', W, H, b, 'A blue curve rises over one hour. At the start it is 1 high, and a red ruler on it has the slope 1. Later it is 2 high, and the ruler there has the slope 2. At the end of the hour both numbers are a question mark')

    # 2: where can the number be? fields for the tenth digit
    W, H = 640, 330
    X, w = (lambda e: 20+25*(e-74)), 25
    b = [text(20, 34, '2.71828182..', 20, INK, 'start')]
    for e in range(74, 98):
        b += [f'<rect x="{X(e)}" y="50" width="{w}" height="46" fill="{"#dbe7f0" if e == 84 else "#fff"}" stroke="{INK}" stroke-width="1"/>']
        b += [text(X(e)+w/2, 116, str(e), 15, INK)] if e % 2 == 0 else []
    b += [f'<rect x="{X(75)}" y="60" width="{X(97.35)-X(75)}" height="26" fill="{BAND}" stroke="#8a6510" stroke-width="1.6" opacity="0.85"/>', line(X(86), 54, X(86), 92, RED, 4)]
    Z = lambda t: 32+576*t
    b += [line(X(84), 120, Z(0), 206, SOFT, 1.8), line(X(85), 120, Z(1), 206, SOFT, 1.8), f'<rect x="{Z(0)}" y="206" width="576" height="62" fill="#dbe7f0" stroke="{INK}" stroke-width="1.4"/>']
    b += [f'<rect x="{Z(.457):.1f}" y="218" width="{576*.367:.1f}" height="38" fill="{BAND}" stroke="#8a6510" stroke-width="1.6"/>', line(Z(.468), 211, Z(.468), 263, RED, 4)]
    b += [text(Z(0), 296, '84000', 18, INK), text(Z(1)-4, 296, '85000', 18, INK), text(Z(.457)-6, 296, '84457', 18, '#8a6510'), text(Z(.824)+6, 296, '84824', 18, '#8a6510')]
    save('2-fields.svg', W, H, b, 'A row of fields for the ninth and tenth digit, from 74 to 97. A wide yellow band covers all of them but one. Below, the field 84 is enlarged, and a narrow band lies completely inside it, from 84457 to 84824')

    # 3: forty loaves
    W, H = 640, 360
    b = [f'<rect width="{W}" height="{H}" fill="#4d4652"/>', '<path d="M430 150 L430 262 L640 350 H60 L150 232 Z" fill="#e58a45" opacity="0.55"/>']
    b += [f'<path d="M424 346 V84 Q530 20 640 84 V346 Z" fill="#a8674a" stroke="{INK}" stroke-width="2"/>']+[line(430, y, 636, y, '#8d533b', 1.6) for y in (110, 296, 322)]
    b += [f'<path d="M460 262 V168 Q532 112 606 168 V262 Z" fill="#ffc766" stroke="{INK}" stroke-width="3"/>', '<path d="M476 262 q8 -44 22 -18 q8 -50 24 -8 q14 -52 28 0 q12 -36 24 -4 q10 -18 16 30 Z" fill="#e2572b"/>']
    b += [loaf(x, 262, .72) for x in (494, 532, 572)]
    b += [f'<rect x="84" y="250" width="216" height="11" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>']+[line(x, 261, x, 344, INK, 5) for x in (100, 284)]
    b += [f'<path d="M140 249 L156 178 H238 L254 249 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>']+[line(166-1.6*k, 190+9*k, 228+1.6*k, 190+9*k, INK, 1.8, 'stroke-dasharray="5 4"') for k in range(5)]+[line(156, 236, 240, 236, RED, 2.6)]
    b += [person('oliver', 56, 344, 1.12, 1, 22), person('alice', 322, 344, 1.08, -1, 26), baker(410, 344, .98, -1, 34), loaf(362, 204, .9), cat(200, 344, .8, INK, 1), candle(112, 247, 9, .8, False)]
    b += [line(10, 346, 630, 346, INK, 2)]
    save('3-oven.svg', W, H, b, 'A dark bakery. The door of the oven is open, and red light falls on a table where Oliver and Alice add up a long column. The baker stands beside the oven and looks at one single loaf for a long time. The candle is burnt down')

    # the play on paper
    W, H = 620, 220
    b = [f'<rect x="172" y="172" width="284" height="10" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>']+[line(x, 182, x, 206, INK, 5) for x in (190, 438)]
    b += [f'<rect x="214" y="18" width="150" height="152" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>']
    b += [text(230, 44+21*k, s, 17, INK, 'start', 'font-family="monospace"') for k, s in enumerate(('1.0000', '1.0000', '0.5000', '0.1667', '0.0417', '0.0083'))]+[line(228, 157, 300, 157, RED, 2.6), text(338, 150, '?', 30, RED)]
    b += [candle(408, 170, 52, 1.1), person('oliver', 118, 206, 1.1, 1, 24), person('alice', 514, 206, 1.1, -1, 30), cat(578, 206, .8, INK, -1), line(14, 207, 606, 207, SOFT, 2)]
    save('play-still.svg', W, H, b, 'Oliver and Alice at a table with a burning candle. On the sheet stand six numbers with four digits each, one below the other, and a question mark')
