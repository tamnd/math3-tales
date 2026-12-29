"""The pictures of T1 7.3: two rings and a plate, the fold, the near misses, and the door behind the clock."""
from math import cos, pi, sin, sqrt

from kit import INK, PAPER, RED, WOOD, arrow, person, save, text

BRASS, BRASS2, STEEL = '#d9b45a', '#b98a35', '#8f9aa3'
WALL, FLOOR = '#efe7d3', '#cdb78f'
BOLD = 'font-weight="700"'


def urra(x, y, s=1.0, look=1, arm=None):
    """Urradom, the gear cutter: about fifty, a red knot of hair, a green dress, a leather apron, a magnifying glass on her forehead."""
    g = person(('clara', dict(coat='#3f6b5e', hair='#b5502c', h=130)), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-14 -121 L14 -125" stroke="{INK}" stroke-width="2.6"/><circle cx="9" cy="-126" r="6.5" fill="#dcebf0" stroke="{BRASS2}" stroke-width="2.6"/></g>'


def room(w, h, fl):
    """The workshop: a wall, a floor from height fl on."""
    return f'<rect width="{w}" height="{h}" fill="{WALL}"/><rect y="{fl}" width="{w}" height="{h-fl}" fill="{FLOOR}"/><path d="M0 {fl} H{w}" stroke="{INK}" stroke-width="1.6" opacity=".6"/>'


def day(x, y, s=1.0):
    """The brass figure Day: a skirt and a sun for a head. (x, y) is the point under her feet."""
    rays = ''.join(f'<line x1="{12*cos(k*pi/5):.1f}" y1="{-50+12*sin(k*pi/5):.1f}" x2="{18*cos(k*pi/5):.1f}" y2="{-50+18*sin(k*pi/5):.1f}" stroke="#c98a12" stroke-width="3"/>' for k in range(10))
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})">{rays}<path d="M-15 0 L-5 -38 H5 L15 0 Z" fill="#f2c84b" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/><circle cx="0" cy="-50" r="11" fill="#ffd95e" stroke="{INK}" stroke-width="2"/></g>'


def night(x, y, s=1.0):
    """The brass figure Night: a long blue cloak and a crescent for a head."""
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M-13 0 L-9 -36 Q0 -44 9 -36 L13 0 Z" fill="#3d5a80" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/><path d="M4 -64 A13 13 0 1 0 12 -44 A11 11 0 0 1 4 -64 Z" fill="#dfe6ee" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/></g>'


def rings(cx, cy, a, lw=6):
    """The dial: a square plate with half side a between the ring of Day and the ring of Night."""
    return f'<circle cx="{cx}" cy="{cy}" r="{a*sqrt(2):.1f}" fill="#e4eef0" stroke="{BRASS2}" stroke-width="{lw}"/><rect x="{cx-a}" y="{cy-a}" width="{2*a}" height="{2*a}" fill="{BRASS}" stroke="{INK}" stroke-width="2.4"/><circle cx="{cx}" cy="{cy}" r="{a}" fill="{PAPER}" stroke="{BRASS2}" stroke-width="{lw}"/>'


def bell(x, y, s=1.0):
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M-11 8 C-7 4 -8 -10 0 -10 C8 -10 7 4 11 8 Z" fill="#dfe6ee" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/><circle cx="0" cy="11" r="3" fill="{INK}"/></g>'


if __name__ == '__main__':
    # ---- 1: the two rings and the plate between them
    b = [room(760, 440, 392)]
    cx, cy, a = 300, 220, 138
    R = a*sqrt(2)
    b += [rings(cx, cy, a), f'<path d="M{cx} 12 V{cy-a+8}" stroke="{RED}" stroke-width="3.4" stroke-dasharray="7 5"/>', bell(cx, cy-a-28, 1.1)]
    b += [arrow(cx, cy+52, cx+a-4, cy+52, INK, 4, 15), arrow(cx, cy+52, cx-a+4, cy+52, INK, 4, 15), arrow(cx, cy, cx+a-3, cy-a+3, RED, 4, 15), arrow(cx, cy, cx-a+3, cy+a-3, RED, 4, 15)]
    b += [day(cx+a*cos(-2.6), cy+a*sin(-2.6)+8, 1.0), night(cx+R*cos(-.15), cy+R*sin(-.15)+16, 1.1)]
    b += [f'<path d="M560 420 L596 40 M620 420 L640 40" stroke="{WOOD}" stroke-width="9"/>', *(f'<path d="M{596-(y-40)*36/380:.1f} {y} L{640-(y-40)*20/380:.1f} {y}" stroke="{WOOD}" stroke-width="7"/>' for y in range(80, 420, 52))]
    b += [urra(696, 428, 1.2, -1, 48), person('oliver', 602, 306, 1.1, -1, 46)]
    save('1-rings.svg', 760, 440, b, 'The dial from near: a small ring lies inside a square brass plate and touches its sides, a large ring goes round the plate and touches its corners; a black arrow shows the side of the plate, a red one the line from corner to corner; Oliver stands on a ladder and Urradom holds it')

    # ---- 2: the fold
    s, r = 230, sqrt(2)-1
    b = ['<rect width="760" height="330" fill="#cfae7d"/>']
    x, y = 26, 46
    b += [f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/><path d="M{x} {y} L{x+s} {y+s}" stroke="{INK}" stroke-width="2.4"/><path d="M{x} {y} L{x+s} {y+s*r:.1f}" stroke="{RED}" stroke-width="3" stroke-dasharray="8 6"/><path d="M{x} {y} H{x+s}" stroke="#2f6f9f" stroke-width="7"/>']
    b += [arrow(270, 160, 306, 160, INK, 4, 16)]
    x = 318; e = s/sqrt(2)
    b += [f'<path d="M{x} {y} L{x+s} {y+s*r:.1f} V{y+s} H{x} Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/><path d="M{x+e:.1f} {y+e:.1f} L{x+s} {y+s*r:.1f} V{y+s} Z" fill="{RED}" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/><path d="M{x} {y} L{x+s} {y+s*r:.1f} L{x+e:.1f} {y+e:.1f} Z" fill="#dce8ee" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/><path d="M{x} {y} L{x+e:.1f} {y+e:.1f}" stroke="#2f6f9f" stroke-width="7"/>']
    b += [arrow(562, 160, 598, 160, INK, 4, 16)]
    x, y, t = 606, 84, 140; q = t*r; h = t/sqrt(2)
    b += [f'<path d="M{x} {y} H{x+t} V{y+t}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-dasharray="7 6"/><path d="M{x} {y} L{x+t} {y+q:.1f} L{x+h:.1f} {y+h:.1f} Z" fill="{RED}" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/><path d="M{x+h:.1f} {y+h:.1f} L{x+t} {y+q:.1f} V{y+t} Z" fill="#ffd95e" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>']
    save('2-fold.svg', 760, 330, b, 'Left a square napkin with the line from corner to corner and a dashed fold; in the middle its blue upper side is folded onto that line, and a red corner stays uncovered; right the red corner is larger and turned and is folded in the same way, and a small yellow corner of the same shape is left')

    # ---- 3: near misses
    b = ['<rect width="760" height="430" fill="#2f3f5c"/>']
    x0, m = 470, 3.9
    b += [f'<path d="M{x0} 20 V414" stroke="{RED}" stroke-width="4"/>', bell(x0, 26, 1.3)]
    for k, (n, g) in enumerate(((3, 69), (7, -28), (17, 12), (41, -5), (99, 2))):
        yy = 112+k*74
        b += [f'<path d="M150 {yy} H734" stroke="{BRASS}" stroke-width="5"/>', text(66, yy-8, n, 44, '#fff4cf', 'middle', BOLD), day(x0-g*m, yy-2, .92)]
        if g < 0: b += [text(x0-g*m+30, yy-18, -g, 34, '#fff', 'start', BOLD)]
        else: b += [text(x0-g*m-30, yy-18, g, 34, '#fff', 'end', BOLD)]
    save('3-misses.svg', 760, 430, b, 'Five lines for the days 3, 7, 17, 41 and 99 with a red noon line; the figure Day stands 69 centimetres before the line, 28 behind it, 12 before it, 5 behind it and 2 before it')

    # ---- 4: the door behind the clock
    b = ['<rect width="760" height="450" fill="#54493d"/>', '<path d="M760 60 L250 20 V430 L760 390 Z" fill="#ffd95e" opacity=".22"/>']
    b += [f'<rect x="236" y="18" width="296" height="414" rx="8" fill="{BRASS}" stroke="{INK}" stroke-width="3"/>', *(f'<rect x="222" y="{y}" width="22" height="46" rx="5" fill="{STEEL}" stroke="{INK}" stroke-width="2"/>' for y in (58, 340)), f'<circle cx="506" cy="226" r="11" fill="{STEEL}" stroke="{INK}" stroke-width="2"/>']
    for k, n in enumerate((3, 7, 17, 41, 99, 239, 577, 1393, 3363, 8119, 19601)):
        yy = 58+k*31
        b += [text(384, yy, n, 29, '#5d3f0e', 'middle', BOLD), f'<path d="M{384+(76 if k % 2 else -76)} {yy-20} v22" stroke="#5d3f0e" stroke-width="4"/>']
    b += [f'<path d="M318 {y} H{e}" stroke="#5d3f0e" stroke-width="2.4" opacity=".7"/>' for y, e in ((392, 452), (404, 438), (416, 420))]
    b += [urra(118, 434, 1.5, 1, 42), person('alice', 594, 440, 1.2, -1), person('oliver', 676, 442, 1.2, -1, 34)]
    save('4-door.svg', 760, 450, b, 'The inside of a small brass door with the scratched numbers 3, 7, 17, 41, 99, 239, 577, 1393, 3363, 8119 and 19601, each with a little line in turn on the left and on the right; Urradom, Alice and Oliver look at it in the evening light')

    # ---- the still picture of the play
    b = ['<rect width="360" height="220" fill="#efe7d3"/>', rings(180, 128, 56, 4)]
    b += [f'<path d="M180 6 V74" stroke="{RED}" stroke-width="3"/>', night(180, 50, .66), day(180+56*cos(-1.05), 128+56*sin(-1.05)+2, .6)]
    save('play-still.svg', 360, 220, b, 'The dial with the two rings; Night stands on the noon line, and Day has already gone past it')
