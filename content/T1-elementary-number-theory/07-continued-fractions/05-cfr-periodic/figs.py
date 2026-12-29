"""The pictures of T1 7.5."""
from math import sqrt

from kit import INK, PAPER, RED, WOOD, arrow, cat, person, save, text

BRASS, BRASS2, STEEL = '#d9b45a', '#b98a35', '#8f9aa3'
WALL, FLOOR = '#efe7d3', '#cdb78f'
BOLD = 'font-weight="700"'


def urra(x, y, s=1.0, look=1, arm=None):
    """Urradom, the gear cutter: about fifty, a red knot of hair, a green dress, a leather apron, a magnifying glass on her forehead."""
    g = person(('clara', dict(coat='#3f6b5e', hair='#b5502c', h=130)), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-14 -121 L14 -125" stroke="{INK}" stroke-width="2.6"/><circle cx="9" cy="-126" r="6.5" fill="#dcebf0" stroke="{BRASS2}" stroke-width="2.6"/></g>'


def boy(x, y, s=1.0, look=1, arm=None):
    """The apprentice: eleven, a grey shirt, brass filings in his dark hair."""
    g = person(('oliver', dict(coat='#8a7f6a', hair='#3a2f2a', h=106)), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})">'+''.join(f'<circle cx="{a}" cy="{b}" r="1.7" fill="#ffd764"/>' for a, b in ((-11, -97), (-6, -103), (1, -100), (6, -104), (-14, -91)))+'</g>'


def room(w, h, fl):
    """The workshop: a wall, a floor from height fl on."""
    return f'<rect width="{w}" height="{h}" fill="{WALL}"/><rect y="{fl}" width="{w}" height="{h-fl}" fill="{FLOOR}"/><path d="M0 {fl} H{w}" stroke="{INK}" stroke-width="1.6" opacity=".6"/>'


SLIPS = [(0, 1, 7), (7, 12, 1), (5, 3, 4), (7, 4, 3), (5, 9, 1), (4, 5, 2), (6, 5, 2), (4, 9, 1), (5, 4, 3), (7, 3, 4), (5, 12, 1), (7, 1, 14)]
FLOORS = [a for _, _, a in SLIPS[1:]]


def slip(x, y, m, d, a, s=1.0):
    """A slip of paper on a peg: what is added, what one divides by, and the floor. (x, y) is the peg."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><rect x="-42" y="0" width="84" height="122" fill="{PAPER}" stroke="{INK}" stroke-width="2"/><path d="M-26 46 H26" stroke="{INK}" stroke-width="2.6"/>'
    return g+text(0, 38, f'+{m}', 34, INK, 'middle')+text(0, 76, d, 34, INK, 'middle')+text(0, 114, a, 36, RED, 'middle', BOLD)+f'<rect x="-5" y="-14" width="10" height="26" rx="2" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/></g>'


def drum(x, y, w, h, floors, step, r=4.6):
    """A chime drum seen from the front, with one column of pins for each floor."""
    g = f'<rect x="{x-24}" y="{y+h/2-7:.1f}" width="{w+48}" height="14" fill="{STEEL}" stroke="{INK}" stroke-width="2"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{BRASS}" stroke="{INK}" stroke-width="2.4"/>'
    for k, a in enumerate(floors):
        for j in range(a): g += f'<circle cx="{x+step*(k+.5):.1f}" cy="{y+h-14-j*(h-28)/13:.1f}" r="{r}" fill="{INK}"/>'
    return g


if __name__ == '__main__':
    # ---- 1: sixty-one fields and one
    b = ['<rect width="760" height="350" fill="#cfe0b4"/>']
    P, S = 40, 35
    for k in range(61):
        x, y = 22+P*(k % 8), 16+P*(k//8)
        b += [f'<rect x="{x}" y="{y}" width="{S}" height="{S}" fill="#a9c97f" stroke="{WOOD}" stroke-width="3"/>', f'<path d="M{x+11} {y+S} H{x+24}" stroke="{PAPER}" stroke-width="5"/>']
    big = S*sqrt(61)
    b += [f'<rect x="450" y="{(350-big)/2:.1f}" width="{big:.1f}" height="{big:.1f}" fill="#a9c97f" stroke="{WOOD}" stroke-width="5"/>', f'<path d="M570 {(350+big)/2:.1f} H606" stroke="{PAPER}" stroke-width="8"/>']
    b += [arrow(360, 175, 432, 175, INK)]
    b += [f'<path d="M660 170 V112" stroke="{WOOD}" stroke-width="10"/><circle cx="660" cy="92" r="32" fill="#5f8f4a" stroke="{INK}" stroke-width="2"/>', *(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="7" fill="#f2c84b" stroke="{INK}" stroke-width="1.2"/>' for x, y in ((646, 88), (662, 76), (674, 98), (655, 106)))]
    save('1-farm.svg', 760, 350, b, 'On the left sixty-one equal small square fields, each with a fence and a gate; on the right one large square field with one gate and a pear tree, exactly as large as all the small ones together')

    # ---- 2: the slips on the string
    b = [room(760, 440, 400)]
    for row in (0, 1):
        y = 44+184*row
        b += [f'<path d="M0 {y-10} Q380 {y+22} 760 {y-10}" fill="none" stroke="{INK}" stroke-width="2"/>']
        for k in range(6):
            x = 70+124*k; t = x/760; b += [slip(x, y-10+64*t*(1-t), *SLIPS[6*row+k], 1.12)]
    save('2-slips.svg', 760, 440, b, 'Twelve slips of paper hang with pegs on a string in two rows; on each stand what is added, what one divides by, and in red the floor: 7, 1, 4, 3, 1, 2, 2, 1, 3, 4, 1, 14')

    # ---- 3: the barrel, unrolled
    b = ['<rect width="760" height="330" fill="#efe7d3"/>', f'<rect x="20" y="16" width="720" height="236" fill="{BRASS}" stroke="{INK}" stroke-width="2.6"/>', f'<path d="M340 16 V252" stroke="{RED}" stroke-width="3" stroke-dasharray="8 6"/>', f'<rect x="672" y="16" width="68" height="236" fill="{BRASS2}" stroke="{INK}" stroke-width="2.6"/>']
    for k, a in enumerate(FLOORS):
        x = 30+62*k+31 if k < 10 else 706
        b += [f'<circle cx="{x}" cy="{236-j*16}" r="6.4" fill="{INK}"/>' for j in range(a)]+[text(x, 296, a, 38, RED, 'middle', BOLD)]
    save('3-barrel.svg', 760, 330, b, 'The brass sheet of the barrel, unrolled, with groups of 1, 4, 3, 1, 2, 2, 1, 3, 4, 1 and 14 pins; a dashed red line stands in the middle of the first ten groups')

    # ---- 4: the evening
    b = ['<rect width="760" height="450" fill="#3a3a48"/><rect y="392" width="760" height="58" fill="#6b5a42"/>', '<circle cx="452" cy="84" r="250" fill="#ffe27a" opacity=".16"/><circle cx="452" cy="84" r="140" fill="#ffe27a" opacity=".2"/>']
    b += [f'<path d="M452 0 V54" stroke="{INK}" stroke-width="3"/><path d="M418 84 L436 54 H468 L486 84 Z" fill="{BRASS}" stroke="{INK}" stroke-width="2.4"/><circle cx="452" cy="88" r="11" fill="#fff6c2"/>']
    b += [f'<rect x="24" y="22" width="214" height="170" fill="#22304a" stroke="{WOOD}" stroke-width="8"/>', *(f'<path d="M{x} 40 a16 20 0 0 1 32 0 L{x+38} 74 H{x-6} Z" transform="translate(0 {y})" fill="{BRASS}" stroke="{INK}" stroke-width="2"/><circle cx="{x+16}" cy="{80+y}" r="4.6" fill="{INK}"/>' for x, y in ((48, 6), (112, 6), (176, 6))), drum(56, 118, 150, 58, FLOORS, 13.6, 2)]
    b += [f'<rect x="250" y="322" width="150" height="14" fill="{WOOD}" stroke="{INK}" stroke-width="2.4"/><path d="M266 336 V410 M384 336 V410" stroke="{WOOD}" stroke-width="12"/>', cat(326, 322, 1.0)]
    b += [person('abel', 478, 430, 1.5, 1, 62), f'<g transform="translate(-18 -4) rotate(5 566 262)"><rect x="534" y="212" width="66" height="92" fill="{PAPER}" stroke="{INK}" stroke-width="2"/><path d="M546 226 H586 M546 240 H580 M546 254 H588 M546 268 H574 M546 282 H584" stroke="{INK}" stroke-width="2.2"/><circle cx="590" cy="294" r="9" fill="#8a7a3a" opacity=".7"/></g>']
    b += [person('alice', 640, 430, 1.35, -1), person('oliver', 712, 430, 1.4, -1), urra(150, 430, 1.45, 1), boy(222, 430, 1.35, 1)]
    save('4-sketch.svg', 760, 450, b, 'Evening in the workshop: through the window one sees three bells and a drum with pins; Professor Abel holds a sheet of paper with a stain of oil under the lamp, and Alice, Oliver, Urradom, the apprentice and the cat are with him')

    # ---- the still picture of the play
    b = ['<rect width="360" height="200" fill="#efe7d3"/>', drum(46, 24, 268, 152, FLOORS, 24.2, 4)]
    save('play-still.svg', 360, 200, b, 'A brass drum with groups of pins')
