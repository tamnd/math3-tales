"""The things of the Landing in S1: boats, ferry, jetty, crates, ropes, reeds, cupboard and the guests.

A number has one picture in the whole volume (see "What the chapters share" in the plan of S1), so each tale takes the picture from here.
A function that returns SVG is for s.add(...). A function whose first parameter is s draws on that Sheet.
"""
from math import cos, pi, sin

import kit

INK, CREAM, GOLD, WOOD, DARK, RUST = '#3b3a36', '#fffaf0', '#f2c230', '#b98f5e', '#8a6238', '#c2410c'
BOATS = dict(red='#cf4a3c', blue='#3f78b5', yellow='#edc03e', white='#ffffff', purple='#8161ab', pink='#ee9dba')   # from the lighthouse to the oak
MAST = 84


# ---- the boats
def emblem(name):
    """Each sail has a sign, so that a child who mixes up two colours can still tell the boats apart."""
    c = '#7d8790' if name == 'white' else BOATS[name]
    return {
        'red': f'<path d="M0 8 C-16 -4 -8 -14 0 -6 C8 -14 16 -4 0 8 Z" fill="{c}"/>',
        'blue': f'<path d="M-11 0 C-5 -8 5 -8 9 0 C5 8 -5 8 -11 0 Z M7 0 L15 -6 V6 Z" fill="{c}"/><circle cx="-5" cy="-1.5" r="1.5" fill="#fff"/>',
        'yellow': f'<circle r="6" fill="{c}"/>' + ''.join(f'<line x1="{8.5 * cos(k * pi / 4):.1f}" y1="{8.5 * sin(k * pi / 4):.1f}" x2="{12 * cos(k * pi / 4):.1f}" y2="{12 * sin(k * pi / 4):.1f}" '
                                                          f'stroke="{c}" stroke-width="2.6" stroke-linecap="round"/>' for k in range(8)),
        'white': f'<path d="M-11 -4 Q-5 -11 0 -2 Q5 -11 11 -4 Q5 -6 0 4 Q-5 -6 -11 -4 Z" fill="{c}"/>',
        'purple': f'<path d="M3 -11 A11 11 0 1 0 9 7 A9 9 0 0 1 3 -11 Z" fill="{c}"/>',
        'pink': ''.join(f'<circle cx="{6.5 * cos(k * 2 * pi / 5 - pi / 2):.1f}" cy="{6.5 * sin(k * 2 * pi / 5 - pi / 2):.1f}" r="4.6" fill="{c}"/>' for k in range(5)) + f'<circle r="3.4" fill="{GOLD}"/>',
    }[name]


def boat(name, x, y, turn=0, k=1.0):
    """One of the six boats with its water line at y. The top of the mast is at (x, y - MAST * k)."""
    c, edge = BOATS[name], DARK if name != 'white' else '#7d8790'
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})"><path d="M0 4 V{-MAST}" stroke="{DARK}" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M4 -76 Q46 -46 36 -12 H4 Z" fill="{CREAM}" stroke="{edge}" stroke-width="1.5" stroke-linejoin="round"/>'
            f'<path d="M-4 -66 Q-24 -36 -26 -12 H-4 Z" fill="{c}" stroke="{edge}" stroke-width="1.5" stroke-linejoin="round" opacity=".85"/>'
            f'<g transform="translate(20 -33)">{emblem(name)}</g>'
            f'<path d="M-42 -4 H42 Q36 22 22 22 H-22 Q-36 22 -42 -4 Z" fill="{c}" stroke="{edge}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M-40 3 H40" stroke="#fff" stroke-width="2.5" opacity=".65"/></g>')


def foam(x, y, w=52):
    """A little water in front of a hull."""
    return f'<path d="M{x - w} {y + 20} q{w / 4} -7 {w / 2} 0 t{w / 2} 0 t{w / 2} 0 t{w / 2} 0" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".9"/>'


def waves(s, places, width=2.4):
    for x, y in places:
        s.path(f'M{x} {y} q8 -6 16 0 t16 0', stroke='#fff', width=width, opacity=0, extra='stroke-linecap="round" stroke-opacity=".7"')


# ---- the place
def harbour(s, sun=(590, 60), ends=True):
    """Sky, hills, water and the landing; people stand on it at y = 172. ends: the lighthouse at the left end and the oak at the right end."""
    s.rect(0, 0, s.w, s.h, '#dff0f4')
    s.add(f'<circle cx="{sun[0]}" cy="{sun[1]}" r="26" fill="#fbdc86"/>')
    for x, y, k in ((250, 48, 1), (430, 76, .7)):
        s.add(cloud(x, y, k))
    s.path('M150 150 Q230 104 310 138 T470 132 T620 150 V160 H150 Z', fill='#c6d9c0')
    s.rect(0, 148, s.w, s.h - 148, '#9dcbd8')
    s.rect(0, 250, s.w, max(0, s.h - 250), '#8cc0d0')
    waves(s, [(x, y) for x, y in ((180, 208), (300, 222), (420, 206), (530, 224), (40, 236), (640, 232), (20, 380), (330, 404), (560, 410), (150, 408)) if y < s.h - 6], 2.2)
    if ends:
        s.path('M0 180 V122 Q60 104 118 160 L124 180 Z', fill='#a9c58f')
        s.path('M700 180 V116 Q630 104 580 160 L574 180 Z', fill='#a9c58f')
        s.add(lighthouse(32, 134), oak(662, 138))
    s.rect(0, 172, s.w, 14, WOOD)
    s.line(0, 172, s.w, 172, DARK, 2)
    for x in range(20, s.w, 60):
        s.line(x, 173, x, 186, DARK, 1.2)
    for x in range(50, s.w, 150):
        s.rect(x - 5, 186, 10, 20, DARK)


def meadow(s, horizon=120, sea=True):
    """The grass behind the landing. Things and people stand below the horizon."""
    s.rect(0, 0, s.w, horizon + 20, '#dff0f4')
    s.add(cloud(190, 44), cloud(500, 62, .7))
    if sea:
        s.rect(0, horizon - 14, s.w, 20, '#9dcbd8')
    s.path(f'M0 {horizon + 4} Q{s.w * .25} {horizon - 18} {s.w * .5} {horizon + 2} T{s.w} {horizon - 2} V{s.h} H0 Z', fill='#bcd6a0')
    s.path(f'M0 {horizon + 60} Q{s.w * .3} {horizon + 36} {s.w * .6} {horizon + 58} T{s.w} {horizon + 50} V{s.h} H0 Z', fill='#abc98d')


def cloud(x, y, k=1.0):
    return f'<g transform="translate({x} {y}) scale({k})" fill="#fff"><ellipse rx="44" ry="13"/><ellipse cx="-12" cy="-11" rx="20" ry="14"/><ellipse cx="14" cy="-9" rx="17" ry="11"/></g>'


def lighthouse(x, y, k=1.0):
    """(x, y) is the middle of its foot; it is 128 high. In S1 it stands in the distance."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="2"><path d="M-18 0 L-12 -90 H12 L18 0 Z" fill="#fff"/><path d="M-14.5 -52 H14.5 L16 -30 H-16 Z" fill="#cf4a3c" stroke="none"/>'
            '<rect x="-12" y="-110" width="24" height="20" fill="#fbdc86"/><path d="M-18 -110 L0 -128 L18 -110 Z" fill="#cf4a3c"/></g>')


def oak(x, y, k=1.0):
    """(x, y) is the foot of the trunk; it is about 130 high."""
    g = f'<g transform="translate({x} {y}) scale({k})"><path d="M-10 0 Q-4 -38 -12 -60 H6 Q0 -38 10 0 Z" fill="{DARK}"/>'
    g += ''.join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="#5f8f5b"/>' for a, b, r in ((-30, -76, 22), (22, -76, 24), (-4, -100, 28), (-4, -72, 22)))
    return g + ''.join(f'<circle cx="{a}" cy="{b}" r="6" fill="#7aa86f"/>' for a, b in ((-22, -88), (10, -96), (-2, -74), (22, -72))) + '</g>'


# ---- the ferry: a strip of ten
FERRY = (330, 170)


def seat(x, y, number, k=1.0):
    """The middle of a seat on a ferry(x, y, k). Seats 1 to 5 are the front bench from the left, 6 to 10 the bench behind it."""
    assert 1 <= number <= 10
    row, column = divmod(number - 1, 5)
    return x + k * (45 + 54 * column), y + k * (112 - 56 * row)


def ferry(s, x, y, k=1.0, taken=(), passenger=None, free='#fffaf0'):
    """The ferry from above, 330 x 170 times k, with its upper left corner at (x, y). Nearer to the reader is the front bench.
    taken: the numbers of the seats with a passenger. passenger(x, y, k, number) returns the SVG of one; without it a head with a hat is drawn."""
    taken = list(taken)
    assert len(taken) == len(set(taken))
    s.add(f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="2.5" stroke-linejoin="round"><path d="M14 20 Q14 8 26 8 H276 Q326 22 326 85 Q326 148 276 162 H26 Q14 162 14 150 Z" fill="{WOOD}"/>'
          f'<path d="M22 24 Q22 16 30 16 H274 Q316 28 316 85 Q316 142 274 154 H30 Q22 154 22 146 Z" fill="#d6b384" stroke-width="1.2"/></g>')
    for row in (0, 1):
        s.add(f'<rect x="{x + k * 17}" y="{y + k * (88 - 56 * row)}" width="{k * 272}" height="{k * 48}" rx="{k * 9}" fill="#c9a06c" stroke="{DARK}" stroke-width="{1.6 * k}"/>')
    for number in range(1, 11):
        px, py = seat(x, y, number, k)
        s.add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{18 * k:.1f}" fill="{free}" stroke="{DARK}" stroke-width="{1.8 * k:.1f}"/>')
        if number in taken:
            s.add((passenger or head)(px, py, k, number))


def head(x, y, k=1.0, number=0, colour=None):
    """A passenger from above: a hat with a brim. Two hats side by side differ in colour."""
    c = colour or ('#cf4a3c', '#3f78b5', '#5f8f5b', '#8161ab', '#edc03e', '#4a5560', '#c98f4e')[number % 7]
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><circle r="16.5" fill="{c}" stroke="{INK}" stroke-width="1.6"/><circle r="9.5" fill="{c}" stroke="{INK}" stroke-width="1.4"/><path d="M-4 -4 Q0 -8 5 -4" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" opacity=".7"/></g>'


def ferry_side(x, y, k=1.0, heads=0):
    """The ferry from the side with its water line at y, 260 wide. heads: how many passengers one sees over the edge, at most five."""
    assert 0 <= heads <= 5
    g = f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="2.4" stroke-linejoin="round">'
    for i in range(heads):
        c = ('#cf4a3c', '#3f78b5', '#5f8f5b', '#8161ab', '#edc03e')[i]
        g += f'<g transform="translate({-84 + 42 * i} -46)"><circle r="12" fill="{kit.SKIN}" stroke-width="1.4"/><path d="M-13 -3 Q0 -22 13 -3 Z" fill="{c}" stroke-width="1.4"/></g>'
    return g + f'<path d="M-130 -32 H130 L118 16 H-112 Z" fill="{WOOD}"/><path d="M-127 -18 H126" stroke-width="1.4"/><path d="M-122 -2 H122" stroke-width="1.4"/></g>' + foam(x, y, 130 * k)


# ---- the jetty: the number line from 0
def jetty(s, x0, y, step, last, labels=True, first_label=0, size=22, shore=True):
    """The long walk over the water, seen from the side: posts 0 to last, post 0 at the shore on the left. Returns where the post n stands.
    The boards are at y. labels False leaves the numbers away, or a set of numbers shows only these."""
    at = lambda n: x0 + step * n                                                  # noqa: E731
    end, post = at(last) + step * .45, min(10, step * .32)
    if shore:
        s.path(f'M0 {y - 8} H{x0 + 12} Q{x0 + 24} {y + 30} {x0 - 6} {y + 86} H0 Z', fill='#d8c48f')
        s.path(f'M0 {y - 8} H{x0 + 12} L{x0 + 8} {y + 6} H0 Z', fill='#a9c58f')
    for n in range(last + 1):
        s.rect(round(at(n) - post / 2, 1), y - 14, post, 78, DARK, r=2)
        s.add(f'<ellipse cx="{at(n):.1f}" cy="{y - 14}" rx="{post * .65:.1f}" ry="3.4" fill="{WOOD}" stroke="{DARK}"/>')
    s.rect(x0 - 12, y, end - x0 + 12, 11, WOOD, DARK, 1.6)
    shown = range(first_label, last + 1) if labels is True else sorted(labels or ())
    for n in shown:
        s.add(f'<rect x="{at(n) - size * .72:.1f}" y="{y + 18}" width="{size * 1.44:.1f}" height="{size * 1.3:.1f}" rx="5" fill="{CREAM}" stroke="{DARK}" stroke-width="1.6"/>')
        s.text(at(n), y + 18 + size * 1.0, str(n), size=size, bold=True)
    return at


def jump(s, x1, x2, y, height=40, colour=RUST, words=''):
    """One jump from x1 to x2 over the boards at y, with a round start and an arrow head."""
    mid, side = (x1 + x2) / 2, 1 if x2 > x1 else -1
    s.path(f'M{x1} {y} Q{mid} {y - 2 * height} {x2 - 3 * side} {y - 6}', stroke=colour, width=3.6, opacity=0, extra='stroke-linecap="round" stroke-dasharray="1 7.5"')
    s.poly([(x2, y), (x2 - 14 * side, y - 9), (x2 - 3 * side, y - 17)], fill=colour, stroke=CREAM, width=1.5)
    if words:
        s.text(mid, y - height - 8, words, colour=colour, size=18, bold=True)


# ---- crates, rope, chalk
CRATE = 46


def crate(x, y, k=1.0, colour=None):
    """One wooden box, 46 x 46 times k, with its lower left corner at (x, y)."""
    a = CRATE
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="3" stroke-linejoin="round"><rect x="1.5" y="{-a + 1.5}" width="{a - 3}" height="{a - 3}" rx="3" fill="{colour or "#dcbb8c"}"/>'
            f'<path d="M9 -9 L{a - 9} {-a + 9} M9 {-a + 9} L{a - 9} -9" fill="none" stroke-width="2" opacity=".45"/></g>')


def stack(x, y, n, k=1.0, top=None):
    """A stack of n crates on the ground at y. top: another colour for the highest one. Its height is n * CRATE * k."""
    return ''.join(crate(x, y - i * CRATE * k, k, top if i == n - 1 else None) for i in range(n))


def rope(s, d, k=1.0):
    """The rope of the landing along the SVG path d."""
    s.path(d, stroke='#7a5a2c', width=9 * k, opacity=0, extra='stroke-linecap="round"')
    s.path(d, stroke='#e9cf97', width=5.5 * k, opacity=0, extra=f'stroke-dasharray="{9 * k:.1f} {4 * k:.1f}"')


def rope_ring(s, x, y, rx, ry, k=1.0):
    """A ring of rope round some things: "all these". (x, y) is its middle."""
    rope(s, f'M{x - rx} {y} A{rx} {ry} 0 1 1 {x + rx} {y} A{rx} {ry} 0 1 1 {x - rx} {y} Z', k)


PARTS = dict(whole=(350, 110), left=(200, 300), right=(500, 300))


def whole_and_parts(s, dx=0, dy=0, k=1.0):
    """Three rings of rope: the whole above and its two parts below, joined by two ends of rope. Returns the three middles.
    With k = 1 it needs 700 x 400: the upper ring is 150 x 84 wide from its middle, and each lower one is 125 x 78."""
    at = {name: (dx + k * x, dy + k * y) for name, (x, y) in PARTS.items()}
    for name, side in (('left', -1), ('right', 1)):
        (x1, y1), (x2, y2) = at['whole'], at[name]
        rope(s, f'M{x1 + side * 80 * k} {y1 + 71 * k} L{x2 - side * 45 * k} {y2 - 73 * k}', .7 * k)
    rope_ring(s, *at['whole'], 150 * k, 84 * k, k)
    rope_ring(s, *at['left'], 125 * k, 78 * k, k)
    rope_ring(s, *at['right'], 125 * k, 78 * k, k)
    return at


def tally(x, y, n, k=1.0, colour='#fffdf7'):
    """Chalk strokes, and the fifth one goes across the four before it. (x, y) is the upper left corner; five of them are 62 k wide."""
    g = f'<g transform="translate({x} {y}) scale({k})" stroke="{colour}" stroke-width="5" stroke-linecap="round">'
    for i in range(n):
        five, one = divmod(i, 5)
        g += f'<path d="M{five * 82 - 6} 40 L{five * 82 + 56} 8"/>' if one == 4 else f'<path d="M{five * 82 + 4 + one * 14} 2 l{-1 if one % 2 else 2} 44"/>'
    return g + '</g>'


# ---- the reeds: bundles of ten with a red band
def reed(x, y, k=1.0, turn=0):
    """One loose reed, 120 k long, that stands on (x, y)."""
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})"><path d="M0 0 V-118" stroke="#8d7434" stroke-width="7" stroke-linecap="round"/><path d="M0 -1 V-117" stroke="#dcc177" stroke-width="4.4" stroke-linecap="round"/>'
            '<path d="M0 -40 h.1 M0 -78 h.1" stroke="#8d7434" stroke-width="5"/></g>')


def bundle(x, y, k=1.0):
    """Ten reeds with a red band, standing on (x, y), 62 k wide. One can count the ten tips at the top: a row of four, of three, of two, and one."""
    tips = [(-24 + 16 * i, -118) for i in range(4)] + [(-16 + 16 * i, -129) for i in range(3)] + [(-8 + 16 * i, -140) for i in range(2)] + [(0, -151)]
    assert len(tips) == 10
    g = f'<g transform="translate({x} {y}) scale({k})"><path d="M-30 0 L-31 -118 H31 L30 0 Z" fill="#dcc177" stroke="#8d7434" stroke-width="2" stroke-linejoin="round"/>'
    g += ''.join(f'<path d="M{a} -2 V-116" stroke="#8d7434" stroke-width="1.6"/>' for a in (-16, 0, 16))
    g += ''.join(f'<circle cx="{a}" cy="{b}" r="7.4" fill="#eedca0" stroke="#8d7434" stroke-width="1.8"/>' for a, b in reversed(tips))
    return g + '<rect x="-33" y="-72" width="66" height="17" rx="4" fill="#cf4a3c" stroke="#8f2d22" stroke-width="1.8"/><path d="M26 -64 q16 -12 18 2 q-8 8 -18 -2 q14 4 15 16" fill="none" stroke="#8f2d22" stroke-width="3" stroke-linecap="round"/></g>'


def shed(s, x, y, left='', right='', k=1.0, open_left=False, open_right=False):
    """The reed shed with two doors and a slate on each, 400 x 300 times k, its lower left corner at (x, y): bundles behind the left door, loose reeds behind the right one."""
    s.add(f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="2.5" stroke-linejoin="round"><path d="M-16 -208 L40 -300 H360 L416 -208 Z" fill="#dcc177"/>'
          + ''.join(f'<path d="M{a} -296 L{a - 24 + (a - 200) * .12} -212" stroke="#8d7434" stroke-width="1.6"/>' for a in range(60, 361, 30))
          + f'<rect x="0" y="-208" width="400" height="208" fill="{WOOD}"/></g>')
    for i, (digit, is_open) in enumerate(((left, open_left), (right, open_right))):
        a = 24 + 188 * i
        s.add(f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="2.5"><rect x="{a}" y="-184" width="164" height="184" fill="{"#5b4327" if is_open else "#cba06b"}"/></g>')
        if not is_open:
            s.add(f'<g transform="translate({x} {y}) scale({k})"><path d="M{a + 41} -184 V0 M{a + 82} -184 V0 M{a + 123} -184 V0" stroke="{DARK}" stroke-width="1.3"/><circle cx="{a + (150 if i == 0 else 14)}" cy="-84" r="5" fill="{INK}"/>'
                  f'<rect x="{a + 42}" y="-166" width="80" height="74" rx="5" fill="#3f4a4d" stroke="{DARK}" stroke-width="5"/></g>')
            s.text(x + k * (a + 82), y - k * 108, str(digit), colour='#fffdf7', size=round(56 * k), bold=True)


# ---- the cupboard: the hundred chart
def cupboard(s, x, y, size, mark=None, show=True, text=None):
    """The wall of a hundred little boxes, ten rows of ten, its upper left corner at (x, y). Returns the middle of the box n.
    mark: {number: colour}. show: True for all numbers, or a set of numbers that are written."""
    def at(n):
        assert 1 <= n <= 100
        row, column = divmod(n - 1, 10)
        return x + size * (column + .5), y + size * (row + .5)
    s.rect(x - 7, y - 7, 10 * size + 14, 10 * size + 14, WOOD, DARK, 2.5, r=5)
    for n in range(1, 101):
        px, py = at(n)
        s.rect(round(px - size / 2 + 1.5, 1), round(py - size / 2 + 1.5, 1), size - 3, size - 3, (mark or {}).get(n, CREAM), DARK, 1, r=3)
        if show is True or n in (show or ()):
            s.text(round(px, 1), round(py + size * .15, 1), str(n), size=text or round(size * .42))
    return at


# ---- the ticket hut and its clock
def clock(x, y, r, hour, minute=0, numbers=True):
    """Carla's clock: a thick short hand for the hours and a thin long one for the minutes. At half past two the short hand is between 2 and 3."""
    assert 1 <= hour <= 12 and 0 <= minute < 60
    point = lambda turn, far: (x + r * far * sin(2 * pi * turn), y - r * far * cos(2 * pi * turn))       # noqa: E731
    g = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{CREAM}" stroke="{DARK}" stroke-width="{r * .09:.1f}"/>'
    for n in range(1, 13):
        (a, b), (c, d), (u, v) = point(n / 12, .93), point(n / 12, .86), point(n / 12, .7)
        g += f'<path d="M{a:.1f} {b:.1f} L{c:.1f} {d:.1f}" stroke="{INK}" stroke-width="{r * .03:.1f}"/>'
        if numbers:
            g += f'<text x="{u:.1f}" y="{v + r * .085:.1f}" font-size="{r * .24:.0f}" font-weight="600" text-anchor="middle" fill="{INK}">{n}</text>'
    for turn, far, width, colour in (((hour % 12 + minute / 60) / 12, .38, .09, RUST), (minute / 60, .56, .05, INK)):
        a, b = point(turn, far)
        g += f'<path d="M{x} {y} L{a:.1f} {b:.1f}" stroke="{colour}" stroke-width="{r * width:.1f}" stroke-linecap="round"/>'
    return g + f'<circle cx="{x}" cy="{y}" r="{r * .07:.1f}" fill="{INK}"/>'


def hut(x, y, hour, minute=0, k=1.0):
    """The ticket hut with the clock over its window, 120 x 215 times k. (x, y) is the middle of its base."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="2.4" stroke-linejoin="round"><rect x="-56" y="-150" width="112" height="150" fill="#3f78b5"/><path d="M-28 -150 V0 M0 -150 V0 M28 -150 V0" stroke-width="1" opacity=".5"/>'
            '<path d="M-66 -148 L0 -214 L66 -148 Z" fill="#cf4a3c"/><rect x="-34" y="-84" width="68" height="44" fill="#fbdc86"/><rect x="-42" y="-40" width="84" height="8" fill="#b98f5e"/></g>'
            f'<g transform="translate({x} {y}) scale({k})">{clock(0, -124, 32, hour, minute, numbers=False)}</g>')


# ---- small things
def crown(x, y, k=1.0, turn=0):
    """The paper crown of 1.2; (x, y) is the middle of its lower edge."""
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})"><path d="M-19 0 L-23 -24 L-11 -12 L0 -30 L11 -12 L23 -24 L19 0 Z" fill="{GOLD}" stroke="{DARK}" stroke-width="2.4" stroke-linejoin="round"/>'
            f'<path d="M-17 -5 H17" stroke="{DARK}" stroke-width="1.6" stroke-dasharray="4 3"/></g>')


def bucket(x, y, k=1.0):
    """The professor's grey bucket, always without a fish. (x, y) is the middle of its base."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="2.5"><path d="M-30 -58 L-22 0 H22 L30 -58 Z" fill="#8fa3ad"/><ellipse cy="-58" rx="30" ry="10" fill="#dfe7ea"/>'
            '<path d="M-30 -60 C-28 -112 28 -112 30 -60" fill="none"/></g>')


def duck(x, y, k=1.0, look=1, colour='#f6e7b0'):
    """A duck that stands or swims; (x, y) is the middle of its base."""
    return (f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"><path d="M-30 -20 Q-36 -30 -38 -34 Q-24 -32 -14 -30 Q4 -34 8 -40 Q0 -62 16 -64 Q32 -62 28 -44 Q34 -22 18 -8 Q-16 2 -30 -20 Z" fill="{colour}"/>'
            f'<path d="M28 -54 L42 -49 L28 -45 Z" fill="#e58a2e"/><circle cx="20" cy="-54" r="2.2" fill="{INK}" stroke="none"/><path d="M-16 -22 Q-2 -12 10 -24" fill="none"/></g>')


def goose(x, y, k=1.0, look=1, colour='#ffffff'):
    """A goose with a long neck; (x, y) is where its feet stand."""
    return (f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke="{INK}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><path d="M-6 -16 V0 h8 M8 -16 V0 h8" fill="none" stroke="#e58a2e" stroke-width="4"/>'
            f'<path d="M-36 -46 Q-16 -48 0 -50 Q14 -56 14 -88 Q14 -104 28 -102 Q40 -98 34 -84 Q30 -74 30 -48 Q28 -16 -2 -14 Q-26 -16 -36 -46 Z" fill="{colour}"/><path d="M36 -96 L50 -90 L36 -86 Z" fill="#e58a2e"/><circle cx="28" cy="-93" r="2.2" fill="{INK}" stroke="none"/><path d="M-20 -38 Q0 -24 16 -40" fill="none"/></g>')


# ---- the guests. The feet stand at (x, y), as for kit.person
GUESTS = dict(
    carla=('sorrel', dict(h=138, coat='#1f6f8f')),                      # the ferry: a blue jacket with gold buttons and a white cap
    enzo=('bernard', dict(h=132, coat='#6f7f3a', hair='#b9b2a6')),     # the geese: a green waistcoat, a grey beard and a straw hat
    ebba=('clara', dict(h=128, coat='#2f7f7a', hair='#c9742e')),       # the nets: red hair, a net over her shoulder
    farlo=('dealer', dict(h=140, coat='#a8452e', hair='#4a3326')),     # the fiddle under his arm
    benno=('edmund', dict(h=126, coat='#8d7434', hair='#5b3c22')),     # the reeds: a straw hat and an apron
    flora=('nell', dict(h=130, coat='#7c4d86', hair='#2f2320')),       # the lost things: a bunch of keys
    alma=('clara', dict(h=138, coat='#b5506a', hair='#3a2a22')),       # the sails: a tape measure round her neck
)


def guest(name, x, y, k=1.0, look=1, arm=None):
    """Carla, Enzo, Ebba, Farlo, Benno, Flora or Alma, each with the thing that belongs to them. A guest looks the same in each chapter."""
    who, other = GUESTS[name]
    top, shoulder = -other['h'] + 17, -other['h'] + 36
    straw = f'<path d="M-26 {top - 8} Q0 {top - 14} 27 {top - 7} Q0 {top - 2} -26 {top - 8} Z M-14 {top - 9} Q-12 {top - 28} 1 {top - 28} Q13 {top - 27} 15 {top - 9} Z" fill="#e6c774" stroke="{INK}" stroke-width="1.4"/><path d="M-14 {top - 11} H15" stroke="{RUST}" stroke-width="3"/>'
    extra = {
        'carla': '',
        'enzo': straw,
        'ebba': f'<path d="M-15 {shoulder + 2} Q-4 {shoulder + 30} 12 {shoulder + 44} M-9 {shoulder - 2} Q2 {shoulder + 24} 16 {shoulder + 36} M-13 {shoulder + 14} L-2 {shoulder + 8} M-7 {shoulder + 26} L6 {shoulder + 18} M2 {shoulder + 36} L13 {shoulder + 28}" fill="none" stroke="#f3e6c4" stroke-width="2.2"/>',
        'farlo': f'<g transform="translate(-16 {shoulder + 26}) rotate(24)"><path d="M0 -10 V-34" stroke="{INK}" stroke-width="4"/><path d="M-9 8 Q-13 0 -7 -3 Q-9 -12 0 -12 Q9 -12 7 -3 Q13 0 9 8 Q8 18 0 18 Q-8 18 -9 8 Z" fill="#b5622d" stroke="{INK}" stroke-width="1.5"/><path d="M0 -8 V14" stroke="#f3e6c4" stroke-width="1.4"/></g>',
        'benno': straw,
        'flora': f'<g transform="translate(13 {-other["h"] * .36:.1f})" fill="none" stroke="{GOLD}" stroke-width="2.4"><circle r="7"/><path d="M-3 6 L-7 20 h5 M2 7 L3 22 h5"/></g>',
        'alma': f'<path d="M-9 {shoulder - 2} Q-12 {shoulder + 20} -7 {shoulder + 40} M8 {shoulder - 2} Q13 {shoulder + 18} 9 {shoulder + 34}" fill="none" stroke="{GOLD}" stroke-width="4.5" stroke-linecap="round"/>',
    }[name]
    return kit.person((who, other), x, y, k, look, arm) + f'<g transform="translate({x} {y}) scale({k * look} {k})">{extra}</g>'


def fifi(x, y, k=1.0, look=1, step=False):
    """Fifi the goat with a green ribbon and a bell. She stands at (x, y) and is about 70 k high. step: she walks."""
    legs = 'M-20 -20 L-26 0 M-11 -18 L-8 0 M12 -18 L8 0 M19 -20 L26 -1' if step else 'M-19 -20 V0 M-11 -18 V0 M12 -18 V0 M19 -20 V0'
    return (f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"><path d="{legs}" fill="none" stroke="#6b5a48" stroke-width="5"/>'
            '<path d="M-22 -36 Q0 -45 19 -36 L32 -54 Q45 -57 50 -44 L38 -38 Q34 -20 21 -16 L-19 -16 Q-28 -25 -22 -36 Z" fill="#f4ede0"/><path d="M-20 -33 Q-8 -40 2 -38 Q0 -24 -12 -22 Q-20 -24 -20 -33 Z" fill="#c9a06c" stroke="none"/>'
            f'<path d="M35 -55 Q30 -69 19 -69 M40 -56 Q37 -72 26 -75 M44 -40 q1 9 -3 12 M-22 -34 q-9 -4 -7 -11" fill="none" stroke-width="2.6"/><path d="M31 -51 q-10 2 -12 8 q9 2 15 -2 Z" fill="#e6dac4"/><circle cx="41" cy="-48" r="1.9" fill="{INK}" stroke="none"/>'
            f'<path d="M26 -45 L36 -36" stroke="#3f8f5b" stroke-width="5"/><circle cx="33" cy="-31" r="4" fill="{GOLD}"/></g>')
