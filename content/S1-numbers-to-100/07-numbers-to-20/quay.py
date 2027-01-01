"""The things of S1 Chapter 7 that figs/landing.py does not have: a crowd with hats, the board, the rowing boat, number plates, pears and bowls.

A passenger has one number. The hat from above and the same person from the side have the same colour and the same sign, so a child can find them again.
"""
# ruff: noqa: E501
import kit
from landing import CREAM, DARK, GOLD, INK, RUST, WOOD, cloud, waves

COLOURS = ('#cf4a3c', '#3f78b5', '#edc03e', '#5f8f5b', '#8161ab', '#e58a2e', '#4a5560')
COATS = ('#7c8f9b', '#a8685a', '#6f8f6a', '#b99a5b', '#8a7a9b', '#5f7f8f')
WATER, DEEP, SLATE, CHALK = '#9dcbd8', '#8cc0d0', '#3f4a4d', '#fffdf7'
STAR = 'M0 -11 L3 -4 L11 -3.5 L5 2 L7 10 L0 5.5 L-7 10 L-5 2 L-11 -3.5 L-3 -4 Z'


def flower(r=4.4):
    return ''.join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="1"/>' for a, b in ((0, -6), (5.7, -1.9), (3.5, 4.9), (-3.5, 4.9), (-5.7, -1.9))) + f'<circle r="3.6" fill="{GOLD}"/>'


def sign(number):
    """Seven colours and three signs give 21 different hats."""
    return ('', '<circle r="4.5" fill="#fff" stroke="none"/>', '<path d="M-7 0 H7 M0 -7 V7" stroke="#fff" stroke-width="3.4" stroke-linecap="round"/>')[number // 7 % 3]


def hat(x, y, k=1.0, number=0, kind=None):
    """A passenger from above. kind: 'star' or 'flower' for the two people of 7.3 who change over."""
    c = {None: COLOURS[number % 7], 'star': '#3f4f8f', 'flower': '#cf5f86'}[kind]
    top = {None: sign(number), 'star': f'<path d="{STAR}" fill="{GOLD}" stroke="{INK}" stroke-width="1"/>', 'flower': flower()}[kind]
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><circle r="16.5" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'
            f'<circle r="10.5" fill="{c}" stroke="{INK}" stroke-width="1.3"/>{top}</g>')


def seats(numbers, special=None):
    """A passenger function for landing.ferry: the seat i has the person numbers[i]. special: {seat: kind}."""
    return lambda x, y, k, seat: hat(x, y, k, numbers.get(seat, 0), (special or {}).get(seat))


def walker(x, y, k=1.0, number=0, look=1, kind=None):
    """A person from the side, 108 high with the hat; the feet stand at (x, y). Two walkers 42 k apart do not touch. kind: as for hat()."""
    c, coat, size = COLOURS[number % 7], COATS[number % 6], (1, .93, .97, .9, 1.03)[number % 5]
    band = ('', '<path d="M-9 -95 H9" stroke="#fff" stroke-width="4"/>', '<path d="M0 -104 V-93" stroke="#fff" stroke-width="5"/>')[number // 7 % 3]
    if kind:
        c, band = {'star': ('#3f4f8f', f'<path d="{STAR}" transform="translate(0 -99) scale(.8)" fill="{GOLD}" stroke-width="1"/>'),
                   'flower': ('#cf5f86', f'<g transform="translate(0 -99) scale(.75)">{flower()}</g>')}[kind]
    return (f'<g transform="translate({x} {y}) scale({k * size * look} {k * size})" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"><path d="M-6 -28 V-2 h6 M6 -28 V-2 h6" fill="none" stroke="#4a4a55" stroke-width="6.5"/>'
            f'<path d="M-9 -66 Q0 -71 9 -66 L15 -26 H-15 Z" fill="{coat}"/><path d="M-9 -60 L-14 -38 M9 -60 L14 -38" fill="none"/><circle cy="-80" r="12.5" fill="{kit.SKIN}"/>'
            f'<path d="M-11 -90 Q-10 -108 0 -108 Q10 -108 11 -90 Z" fill="{c}"/>{band}<path d="M-17 -90 H17" stroke="{INK}" stroke-width="5"/><path d="M-16 -90 H16" stroke="{c}" stroke-width="2.6"/>'
            '<path d="M3 -81 h.1 M8 -81 h.1" stroke-width="3.4"/><path d="M3 -75 q3 2.5 6 0" fill="none" stroke-width="1.3"/></g>')


def board(s, x, y, w, h, words='', size=60, legs=0):
    """Oliver's black board with its upper left corner at (x, y). Returns where the middle of the lower edge is."""
    for side in (1, -1) if legs else ():
        s.line(x + w / 2 + side * w * .3, y + h, x + w / 2 + side * w * .42, y + h + legs, DARK, 7)
    s.rect(x, y, w, h, SLATE, DARK, 7, r=6)
    if words:
        s.text(x + w / 2, y + h / 2 + size * .36, words, colour=CHALK, size=size, bold=True)
    return x + w / 2, y + h


def water(s):
    """Water from above, for the ferries."""
    s.rect(0, 0, s.w, s.h, WATER)
    waves(s, [(x, y) for y in range(14, s.h, 62) for x in range(12 + (y * 7) % 90, s.w - 40, 170)], 2.2)


def crossing(s, near=250):
    """Two sides of the water. People on the far side stand at y = 104, and the near landing begins at y = near."""
    s.rect(0, 0, s.w, s.h, '#dff0f4')
    s.add(cloud(190, 40), cloud(600, 30, .7))
    s.path(f'M0 92 Q{s.w * .3} 62 {s.w * .55} 88 T{s.w} 82 V112 H0 Z', fill='#bcd6a0')
    s.rect(0, 102, s.w, 10, WOOD)
    s.rect(0, 112, s.w, near - 112, WATER)
    waves(s, [(x, y) for y in range(138, near - 10, 32) for x in range(30 + (y * 5) % 80, s.w - 40, 150)], 2.2)
    s.rect(0, near, s.w, s.h - near, '#d9bd90')
    s.line(0, near, s.w, near, DARK, 3)
    for y in range(near + 34, s.h, 34):
        s.line(0, y, s.w, y, '#b98f5e', 1.6)


def rowing_top(x, y, k=1.0, taken=None):
    """The rowing boat from above with its one seat at (x, y)."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="2.5" stroke-linejoin="round"><path d="M-62 -26 H20 Q66 -18 78 0 Q66 18 20 26 H-62 Z" fill="{RUST}"/><path d="M-54 -18 H18 Q52 -12 62 0 Q52 12 18 18 H-54 Z" fill="#d6b384" stroke-width="1.2"/>'
            f'<path d="M-34 -42 L-20 0 M-34 42 L-20 0" stroke-width="4"/><circle r="18" fill="{CREAM}" stroke-width="1.8"/></g>' + (taken or ''))


def rowing_side(x, y, k=1.0):
    """The rowing boat from the side, 120 wide, with its water line at y."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="2.4" stroke-linejoin="round"><path d="M-60 -24 Q0 -14 64 -28 Q50 14 34 16 H-40 Q-54 10 -60 -24 Z" fill="{RUST}"/><path d="M-57 -14 Q0 -4 60 -17" fill="none" stroke="#fff" stroke-width="2.6" opacity=".7"/></g>'
            f'<path d="M{x - 66 * k} {y + 18} q{17 * k} -7 {33 * k} 0 t{33 * k} 0 t{33 * k} 0 t{33 * k} 0" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/>')


def peg(x, y, k=1.0, colour='#3f78b5', turn=0):
    """A clothes peg, 22 x 62 times k, its middle at (x, y)."""
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"><path d="M-10 -31 H-2 L-1.5 31 H-8 Z M10 -31 H2 L1.5 31 H8 Z" fill="{colour}"/><rect x="-11" y="-8" width="22" height="7" rx="3" fill="#cfd6da"/></g>')


def plate(x, y, words, k=1.0, colour=CREAM, turn=0, width=None):
    """A number plate with its middle at (x, y); two digits need 92 x 76, one digit 46 x 76."""
    w = width or 46 * len(words)
    digits = ''.join(f'<text x="{(i - (len(words) - 1) / 2) * 42:.1f}" y="23" font-size="64" font-weight="600" text-anchor="middle" fill="{INK}">{d}</text>' for i, d in enumerate(words))
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})"><rect x="{-w / 2}" y="-38" width="{w}" height="76" rx="7" fill="{colour}" stroke="{DARK}" stroke-width="3"/>{digits}</g>')


def table(s, y=None):
    """The kitchen table of the pages "Now you"."""
    m = y or s.h / 2
    s.rect(0, 0, s.w, s.h, '#fbf3e2')
    s.add(f'<ellipse cx="{s.w / 2}" cy="{m + 10}" rx="{s.w / 2 - 12}" ry="{s.h / 2 - 20}" fill="#dcb98a"/><ellipse cx="{s.w / 2}" cy="{m}" rx="{s.w / 2 - 12}" ry="{s.h / 2 - 20}" fill="#ecd2a8"/>')


def pear(x, y, k=1.0, turn=0, colour='#b9c94f'):
    """A pear, 44 x 66 times k with its stalk. (x, y) is the middle of its base."""
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><path d="M0 -54 Q1 -62 6 -66" fill="none" stroke="{DARK}" stroke-width="4"/>'
            f'<path d="M0 -55 C10 -55 9 -40 14 -32 C24 -18 20 0 0 0 C-20 0 -24 -18 -14 -32 C-9 -40 -10 -55 0 -55 Z" fill="{colour}"/><path d="M-11 -24 Q-15 -14 -9 -8" fill="none" stroke="#fff" stroke-width="3" opacity=".7"/></g>')


def bow(x, y, k=1.0, colour='#cf4a3c', turn=0):
    """A large bow with its knot at (x, y), 110 wide."""
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" fill="{colour}" stroke="#8f2d22" stroke-width="2.4" stroke-linejoin="round"><path d="M-4 4 L-26 46 L-12 42 L-6 50 L6 6 Z M4 4 L26 46 L12 42 L6 50 L-6 6 Z"/>'
            '<path d="M0 0 C-22 -34 -56 -32 -55 -4 C-54 20 -22 18 0 0 Z M0 0 C22 -34 56 -32 55 -4 C54 20 22 18 0 0 Z"/><path d="M-10 -3 C-24 -12 -36 -14 -44 -8 M10 -3 C24 -12 36 -14 44 -8" fill="none"/><rect x="-9" y="-10" width="18" height="19" rx="6"/></g>')


def bowl(x, y, k=1.0, full=True, colour='#3f78b5'):
    """A bowl, 56 wide, its base at (x, y). full: there is soup in it."""
    steam = '<path d="M-8 -36 q-6 -8 0 -15 M8 -36 q-6 -8 0 -15" fill="none" stroke="#8a8a8a" stroke-width="2.4" stroke-linecap="round"/>' if full else ''
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="2"><path d="M-28 -26 Q-26 0 -10 0 H10 Q26 0 28 -26 Z" fill="{colour}"/><ellipse cy="-26" rx="28" ry="8" fill="{"#e5a23c" if full else CREAM}"/>{steam}</g>')


def stool(x, y, k=1.0):
    """The professor's stool, 30 high."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="2"><path d="M-12 -28 L-17 0 M12 -28 L17 0 M0 -28 V0" stroke-width="5" stroke-linecap="round"/><rect x="-20" y="-33" width="40" height="8" rx="4" fill="#cf4a3c"/></g>')


def sitting(x, y, k=1.0, look=1, arm=14, rod=True):
    """Professor Abel on his stool with the rod out over the water."""
    line = (f'<path d="M{40 * look} -104 L{104 * look} -140" stroke="{DARK}" stroke-width="4" stroke-linecap="round"/><path d="M{104 * look} -140 V34" stroke="{INK}" stroke-width="1.3"/><circle cx="{104 * look}" cy="36" r="6" fill="#cf4a3c"/>' if rod else '')
    return stool(x, y, k) + kit.person('abel', x, y - 8 * k, k, look, arm) + f'<g transform="translate({x} {y}) scale({k})">{line}</g>'


def fish(x, y, k=1.0, look=1, colour='#e58a2e'):
    return (f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"><path d="M-14 0 L-28 -10 V10 Z" fill="{colour}"/><path d="M-18 0 C-8 -14 12 -14 20 0 C12 14 -8 14 -18 0 Z" fill="{colour}"/><circle cx="11" cy="-3" r="1.8" fill="{INK}" stroke="none"/></g>')


def sea_side(s, line):
    """Sky and water for the jetty; the water begins at the height line."""
    s.rect(0, 0, s.w, s.h, '#dff0f4')
    s.add(cloud(150, 46, .9), cloud(540, 34, .7))
    s.rect(0, line, s.w, s.h - line, WATER)
    s.rect(0, line + 70, s.w, max(0, s.h - line - 70), DEEP)
    waves(s, [(x, line + 26 + 34 * (i % 3)) for i, x in enumerate(range(70, s.w - 40, 92))], 2.2)


def cat_top(x, y, k=1.0):
    """Euclid from above, curled up on a seat."""
    return (f'<g transform="translate({x} {y}) scale({k})" fill="#26241f"><ellipse cy="4" rx="17" ry="14"/><path d="M13 10 C30 14 26 -8 20 -12" fill="none" stroke="#26241f" stroke-width="5" stroke-linecap="round"/><circle cx="-7" cy="-5" r="9.5"/>'
            '<path d="M-16 -8 L-17 -20 L-8 -14 Z M-6 -14 L2 -20 L2 -8 Z"/><circle cx="-10" cy="-5" r="1.5" fill="#fffdf7"/><circle cx="-4" cy="-5" r="1.5" fill="#fffdf7"/></g>')


def bowl_top(x, y, k=1.0):
    """A bowl of soup from above, 40 wide."""
    return f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="1.8"><circle r="20" fill="#3f78b5"/><circle r="14.5" fill="#e5a23c"/><path d="M-5 -2 h.1 M4 4 h.1 M5 -5 h.1" stroke="#fff3cf" stroke-width="4" stroke-linecap="round"/></g>'


def frame(s, x, y, size, filled, draw):
    """A paper ferry: ten squares in two rows of five, filled like the ferry (the near row first). draw(x, y, i) gives one thing."""
    assert filled <= 10
    s.rect(x, y, 5 * size, 2 * size, CREAM, INK, 2.4, r=5)
    for i in range(10):
        row, column = divmod(i, 5)
        a, b = x + size * column, y + size * (1 - row)
        s.rect(a, b, size, size, 'none', INK, 1.3)
        if i < filled:
            s.add(draw(a + size / 2, b + size / 2, i))


def dish(x, y, k=1.0, thing=''):
    """A white plate for one passenger, 92 wide, its middle at (x, y)."""
    return f'<g transform="translate({x} {y}) scale({k})"><ellipse cy="4" rx="46" ry="17" fill="#c9cfd2"/><ellipse rx="46" ry="17" fill="#fff" stroke="{INK}" stroke-width="2"/><ellipse rx="28" ry="9" fill="none" stroke="#aab4b8" stroke-width="1.6"/></g>{thing}'


def closed_box(x, y, w, h, ribbon='#cf4a3c', words='10'):
    """A box from the front with its lower left corner at (x, y), a ribbon round it and a card with the number of things in it."""
    return (f'<g stroke="{DARK}" stroke-width="2.6" stroke-linejoin="round"><rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="#e6c99a"/><rect x="{x - 8}" y="{y - h - 20}" width="{w + 16}" height="30" rx="3" fill="#d3ae74"/></g>'
            f'<rect x="{x + w / 2 - 11}" y="{y - h - 19}" width="22" height="{h + 18}" fill="{ribbon}" stroke="#8f2d22" stroke-width="1.6"/>'
            + plate(x + w * .22, y - h * .44, words, h / 190))


def open_box(s, x, y, things, draw, w=62, h=84):
    """The box from above: two rows of five places. things: the numbers of the places that are still taken, 0 to 9, the near row first."""
    s.rect(x - 12, y - 12, 5 * w + 24, 2 * h + 24, '#d3ae74', DARK, 2.6, r=4)
    for i in range(10):
        row, column = divmod(i, 5)
        a, b = x + w * column, y + h * (1 - row)
        s.rect(a, b, w, h, '#fdf3dc', DARK, 1.6)
        if i in things:
            s.add(draw(a + w / 2, b + h / 2, i))


def lemon(x, y, k=1.0, turn=-14):
    """A lemon, 60 wide, its middle at (x, y)."""
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M-31 0 Q-25 -3 -21 -11 C-10 -25 12 -25 21 -11 Q25 -4 31 0 Q25 4 21 11 C12 25 -10 25 -21 11 Q-25 3 -31 0 Z" fill="#f2cf3a"/><path d="M-12 -10 Q-3 -16 7 -13" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" opacity=".8"/></g>'


def paper_person(x, y, k=1.0, number=0):
    """A strip of paper, folded in the middle, that stands like a little roof and has a person on it, 50 x 76. (x, y) is the middle of its foot."""
    c = COLOURS[number % 7]
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"><path d="M-18 -76 H26 L34 -7 H24 Z" fill="#d9d2c0"/><path d="M-22 -70 H22 L26 0 H-26 Z" fill="#fff"/>'
            f'<path d="M-11 -12 Q0 -38 11 -12 Z" fill="{c}"/><circle cy="-38" r="10" fill="{kit.SKIN}"/><path d="M-9 -45 Q0 -60 9 -45 Z" fill="{c}"/><path d="M-13 -45 H13" stroke-width="3"/><path d="M-3.5 -38 h.1 M3.5 -38 h.1" stroke-width="3" stroke-linecap="round"/><path d="M-3 -33.5 q3 2.4 6 0" fill="none" stroke-width="1.2"/></g>')


def carla_top(x, y, k=1.0):
    """Carla from above at the round end of a ferry, with a white cap and her long oar. She has no seat, and the white cap is on no passenger."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{INK}" stroke-width="1.6"><path d="M8 -50 L26 74" stroke="{DARK}" stroke-width="5" stroke-linecap="round"/><path d="M21 62 L33 60 L39 96 L27 98 Z" fill="{WOOD}"/>'
            f'<ellipse rx="13" ry="25" fill="#1f6f8f"/><path d="M4 -20 L13 -12 M4 20 L17 12" stroke="#1f6f8f" stroke-width="8" stroke-linecap="round"/><circle cx="13" cy="-12" r="4.4" fill="#b98058"/><circle cx="17" cy="12" r="4.4" fill="#b98058"/>'
            f'<path d="M-3 -13 Q-18 -11 -17 0 Q-18 11 -3 13" fill="{INK}"/><circle r="14.5" fill="#fff"/><path d="M-9 -12 Q-20 0 -9 12 Q-14 0 -9 -12 Z" fill="{INK}"/><circle cx="-6" r="3" fill="{GOLD}" stroke-width="1"/></g>')


def steers(s, x, y, k=1.0):
    """Carla on the ferry(s, x, y, k): she stands at the round end, where there is no seat."""
    s.add(carla_top(x + 305 * k, y + 85 * k, .72 * k))


def two_plates(x, y, number, k=1.0, turn=0):
    """The number plate of a post from 11 to 20. On 11 to 19 a small yellow plate lies over the 0 of the 10; on the 20 a small 2 lies over the 1."""
    assert 11 <= number <= 20
    small, side = (str(number)[1], 1) if number < 20 else ('2', -1)
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})">' + plate(0, 0, str(number), 1)
            + f'<rect x="{-2 if side == 1 else -47}" y="-41" width="49" height="82" rx="7" fill="{GOLD}" stroke="{DARK}" stroke-width="3"/>'
            + f'<text x="{21 * side + side * 2}" y="23" font-size="64" font-weight="600" text-anchor="middle" fill="{INK}">{small}</text></g>')


def posts(s, at, y, numbers, size):
    """These plates below the boards of landing.jetty, which has the boards at y. The digits are as high as the numbers that the jetty writes itself."""
    for n in numbers:
        s.add(two_plates(at(n), y + 18 + size * .65, n, size / 64))


def asleep(x, y, k=1.0, number=0, kind=None):
    """A passenger with a full stomach, flat on the grass, 108 k long. (x, y) is the middle; the face looks up to the sky."""
    belly = f'<ellipse cx="9" cy="-46" rx="11" ry="19" fill="{COATS[number % 6]}" stroke="{INK}" stroke-width="1.6"/>'
    return f'<g transform="translate({x + 54 * k} {y}) rotate(-90) scale({k})"><g>{belly}</g></g>' + f'<g transform="translate({x + 54 * k} {y}) rotate(-90)">{walker(0, 0, k, number, 1, kind)}</g>'


def box_side(x, y, w, h, things, draw, gap):
    """An open box from the side with its lower left corner at (x, y): the things stand in it and look over the rim. draw(x, y, i) gives one thing on its base."""
    first = x + w / 2 - gap * (len(things) - 1) / 2
    return ''.join(draw(first + gap * j, y - h + 14, i) for j, i in enumerate(things)) + f'<path d="M{x} {y - h} H{x + w} V{y} H{x} Z" fill="#e6c99a" stroke="{DARK}" stroke-width="2.6" stroke-linejoin="round"/><path d="M{x} {y - h + 12} H{x + w}" stroke="{DARK}" stroke-width="1.4"/>'
