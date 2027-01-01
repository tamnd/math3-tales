"""The things of S4 Chapter 3 that the lighthouse does not have: whistle, carrot, tape, paper goat, fog, newspaper, maps, letters, bag, and the lines that measure two ways.

A function that returns SVG is for s.add(...). A function whose first parameter is s draws on that Sheet. k is a scale.
"""
# ruff: noqa: E501
from math import cos, radians, sin

from lighthouse import CREAM, DARK, GOLD, INK, _window

SKIN = '#f3cfae'
FAR, NEAR = '#2a6fbb', '#c2410c'                                                   # the two ways from a step; the number beside each tells them apart too


def near(n, place):
    """n to the nearest ten, hundred and so on. The middle goes up."""
    return (n + place // 2) // place * place


def big(n):
    """A number as the books print it: a narrow space between groups of three digits from 10 000 on, and none in four digits."""
    return str(n) if n < 10000 else f'{n:,}'.replace(',', '\u202f')


def _at(x, y, k, body, turn=0, look=1, line=2.0):
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({k * look} {k})" stroke="{INK}" stroke-width="{line}" stroke-linecap="round" stroke-linejoin="round">{body}</g>'


def panes(s, at, *doors):
    """A window in each of these doors of stairs(...), as large as the windows beside them: so a door counts as a window too."""
    for n in doors:
        x, y = at(n)
        s.add(_window(x - 1.5, y - 22, 17, 28))


def mouth(x, y, k, look, high, mood):
    """Another mouth for kit.person: 'sad' or 'oh'. high: 118 for Oliver, 104 for Alice, 146 for the professor. It covers the smile, so draw it after the person."""
    hy = -high + 17
    form = f'<path d="M3.5 {hy + 10} q4 -4 7.5 0" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/>' if mood == 'sad' else f'<ellipse cx="7.5" cy="{hy + 8}" rx="2.3" ry="3" fill="{INK}"/>'
    return f'<g transform="translate({x} {y}) scale({k * look} {k})"><ellipse cx="7.5" cy="{hy + 7.5}" rx="5.4" ry="3.6" fill="{SKIN}"/>{form}</g>'


def hand(who, x, y, k, look, arm):
    """Where the front hand of kit.person(who, x, y, k, look, arm) is. For the two children."""
    high = {'oliver': 118, 'alice': 104}[who]
    return round(x + look * k * (7 + 34 * cos(radians(arm))), 1), round(y - k * (high - 42 + 34 * sin(radians(arm))), 1)


def whistle(x, y, k=1.0, look=1, blows=0):
    """A brass whistle. Its mouthpiece is at (x, y). blows: how many times it has just sounded, each time three arcs."""
    body = f'<path d="M0 -3 H14 V4 H0 Z" fill="{GOLD}"/><circle cx="19" cy="3" r="8" fill="{GOLD}"/><path d="M12 -3 h7" stroke-width="3.4"/>'
    for b in range(blows):
        u = 34 + 40 * b
        body += ''.join(f'<path d="M{u + 8 * i} {-7 - 4 * i} q{5 + 2 * i} {9 + 4 * i} 0 {18 + 8 * i}" fill="none" stroke-width="2.6"/>' for i in range(3))
    return _at(x, y, k, body, look=look)


def carrot(x, y, k=1.0, turn=0, left=1.0):
    """A carrot of 74 with its leaves at the upper end (x, y) and the tip down. left: how much of it is still there, with a bitten end."""
    full = 60
    if left >= 1:
        root = f'<path d="M-11 4 Q0 -4 11 4 L2 {full} Q0 {full + 4} -2 {full} Z" fill="#ec8a2e"/>'
    else:
        end, w = full * left, 11 - 9 * left
        root = f'<path d="M-11 4 Q0 -4 11 4 L{w:.1f} {end:.1f} q{-w / 2:.1f} -7 {-w:.1f} -1 q{-w / 2:.1f} -6 {-w:.1f} 1 Z" fill="#ec8a2e"/>'
    marks = ''.join(f'<path d="M{a} {b} h6" stroke-width="1.5"/>' for a, b in ((-8, 15), (0, 24), (-5, 35)) if b < full * left - 8)
    return _at(x, y, k, f'<path d="M0 2 Q-16 -12 -12 -24 Q-2 -18 0 2 Q-4 -20 2 -30 Q9 -18 0 2 Q12 -6 17 -19 Q3 -20 0 2 Z" fill="#5f9e57"/>{root}{marks}', turn)


def ways(s, at, here, low, high, drop=0, words=None, down=True, up=True, size=22, colours=(FAR, NEAR), lift=0):
    """The two ways from the step here: an arrow down to the step low and one up to high, over the stairs or a line.
    at(n) gives the places. lift: how high over the higher end the line of each way lies. words: what stands at them, or the number of steps."""
    a, b = words or (str(here - low), str(high - here))
    x = at(here)[0]
    for show, n, w, c, sign in ((down, low, a, colours[0], -1), (up, high, b, colours[1], 1)):
        if show:
            y = drop if drop else min(at(n)[1], at(here)[1]) - lift
            s.line(x + 3 * sign, y - 7, x + 3 * sign, y + 7, c, 3)
            s.arrow(x + 3 * sign, y, at(n)[0], y, c, 4.5, head=15)
            mid, wide = (x + at(n)[0]) / 2, (len(w) * .6 + .7) * size
            s.rect(round(mid - wide / 2, 1), round(y - size * .78, 1), round(wide, 1), round(size * 1.45, 1), '#ffffff', c, 2.4, r=7)
            s.text(round(mid, 1), round(y + size * .3, 1), w, size=size, bold=True)


def paper_goat(x, y, k=1.0, look=1, slot=False):
    """A goat cut out of paper, standing with the tip of its front hoof exactly at (x, y). It is 86 long and 70 high. slot: a paper belt with which it slides on a ruler."""
    body = ('<path d="M-70 -46 L-20 -48 L-8 -64 Q-12 -76 -24 -78 L-22 -82 Q-6 -82 -2 -66 L10 -56 L8 -48 L-2 -48 L-2 -40 L-5 -34 L-7 -46 Q-8 -34 -14 -28 L0 0 L-8 0 L-22 -24 L-52 -24 L-56 0 L-64 0 L-66 -26 Q-74 -34 -72 -44 L-82 -50 L-79 -54 Z" '
            f'fill="{CREAM}"/><circle cx="-3" cy="-57" r="2.2" fill="{INK}" stroke="none"/><path d="M-52 -47 H-32 L-34 -32 H-50 Z" fill="#c98f4e"/>')
    belt = f'<rect x="-70" y="-5" width="76" height="12" fill="{CREAM}"/>' if slot else ''
    return _at(x, y, k, belt + body, look=look)


def tape(s, x, y, per, last, each=10, numbers=10, high=40, first=0, torn=False, size=18, colour='#f6d977'):
    """A tape measure lying flat: the mark first at x, each centimetre is per wide. Marks at each centimetre if they have room, longer ones at each fifth and tenth. Returns at(n)."""
    at = lambda n: (round(x + per * (n - first), 1), y)                            # noqa: E731
    a, b = x - 14, at(last)[0] + 14
    edge = [(a, y), (b, y), (b, y + high), (a, y + high)]
    if torn:
        edge = [(a, y), (b, y), (b - 6, y + high * .25), (b + 4, y + high * .5), (b - 5, y + high * .75), (b, y + high), (a, y + high), (a + 5, y + high * .75), (a - 4, y + high * .5), (a + 6, y + high * .25)]
    s.poly(edge, fill=colour, stroke=DARK, width=2)
    for n in range(first, last + 1):
        if per >= 5 or n % 5 == 0:
            s.line(at(n)[0], y, at(n)[0], y + (high * .46 if n % 10 == 0 else high * .34 if n % 5 == 0 else high * .2), INK, 2.4 if n % 10 == 0 else 1.3)
        if n % numbers == 0:
            s.text(at(n)[0], y + high * .46 + size * .9, str(n), size=size, bold=True)
    return at


# ---- on the coast road
def fog(s, top=0, bottom=None, thick=.55, seed=3, hole=None):
    """Fog over what is drawn so far: long pale clouds. thick: how much it hides. hole: (x, y, rx, ry), where one sees a little more."""
    bottom = s.h if bottom is None else bottom
    s.rect(0, top, s.w, bottom - top, '#eef1f1', opacity=thick)
    for i, y in enumerate(range(top + 14, int(bottom), 27)):
        for j in range(4):
            u = (i * 131 + j * 223 + seed * 47) % (s.w + 160) - 80
            if hole and ((u - hole[0]) / (hole[2] + 90)) ** 2 + ((y - hole[1]) / (hole[3] + 12)) ** 2 < 1:
                continue
            s.add(f'<ellipse cx="{u}" cy="{y}" rx="{96 + (i * 17 + j * 29) % 60}" ry="{13 + (i + j) % 3 * 4}" fill="#ffffff" fill-opacity=".62"/>')


def bread(x, y, k=1.0, turn=0):
    """A loaf of 62 x 30, its middle at (x, y)."""
    return _at(x, y, k, '<path d="M-31 6 Q-33 -14 -14 -14 H14 Q33 -14 31 6 Q30 15 20 15 H-20 Q-30 15 -31 6 Z" fill="#d79a52"/><path d="M-15 -11 l5 9 M-2 -12 l5 9 M11 -11 l5 9" stroke="#8a5a2b"/>', turn)


def cheese(x, y, k=1.0, turn=0):
    """A piece of cheese of 50 x 34, its middle at (x, y)."""
    return _at(x, y, k, '<path d="M-25 15 V0 L18 -18 Q25 -12 25 0 V15 Z" fill="#f6d35b"/><path d="M-25 0 H25" /><circle cx="-10" cy="8" r="3.4" fill="#d9a63a" stroke="none"/><circle cx="8" cy="7" r="4.4" fill="#d9a63a" stroke="none"/><circle cx="12" cy="-8" r="2.6" fill="#d9a63a" stroke="none"/>', turn)


def sandwich(x, y, k=1.0, turn=0):
    return _at(x, y, k, '<path d="M-26 12 H26 V5 H-26 Z" fill="#d79a52"/><path d="M-29 5 H29 L22 -1 H-24 Z" fill="#f6d35b"/><path d="M-26 -1 V-7 Q-26 -14 -16 -14 H16 Q26 -14 26 -7 V-1 Z" fill="#d79a52"/>', turn)


# ---- sea maps
def paper_ship(x, y, k=1.0, high=30, turn=0):
    """A folded paper ship on a pin. The tip of the pin is at (x, y), and the ship floats high above it."""
    return _at(x, y, k, f'<path d="M0 0 V{-high}" stroke-width="2.6"/><g transform="translate(0 {-high})"><path d="M-24 -13 H24 L14 0 H-14 Z" fill="{CREAM}"/><path d="M-11 -13 L0 -32 L11 -13 Z" fill="#d9482f"/></g>', turn, line=1.9)


def sea_map(s, x, y, wide, high, low, top, step, size=20):
    """A piece of a sea map: blue, with a line across at each step metres, from the line low to the line top, its number under it, and the way of the ship dashed. Returns at(n), a place on that way."""
    edge, foot = len(big(top)) * size * .3 + 12, y + high - size * 1.35
    at = lambda n: (round(x + edge + (wide - 2 * edge) * (n - low) / (top - low), 2), round(y + (high - size * 1.35) * .7, 1))   # noqa: E731
    s.rect(x, y, wide, high, '#cfe6ee', DARK, 2.2, r=3)
    for n in range(low, top + 1, step):
        s.line(at(n)[0], y + 6, at(n)[0], foot, '#2b5f86', 3)
        s.text(at(n)[0], y + high - size * .4, big(n), size=size, bold=True)
    s.line(x + 6, at(low)[1], x + wide - 6, at(low)[1], '#6d98ad', 2, '8 7')
    return at


# ---- post and kitchen
def letter(x, y, k=1.0, turn=0):
    """A closed letter of 44 x 28, its middle at (x, y)."""
    return _at(x, y, k, '<path d="M-22 -14 H22 V14 H-22 Z" fill="#fffdf7"/><path d="M-22 -14 L0 4 L22 -14" fill="none"/><circle cx="0" cy="3" r="3.6" fill="#c2410c" stroke="none"/>', turn, line=1.7)


def heap(x, y, rows, k=1.0):
    """A heap of letters that stands on y, with rows letters in the lowest layer. It shows that there are many, and nobody counts them."""
    out = ''
    for r in range(rows):
        for i in range(rows - r):
            out += letter(round(x + (i - (rows - r - 1) / 2) * 38 * k, 1), round(y - 14 * k - r * 17 * k, 1), k, (i * 37 + r * 53) % 29 - 14)
    return out


def bag(x, y, k=1.0, words='', full=1.0, wide=100, high=110):
    """A post bag with a strap. It stands on y with its middle at x. words: what is written on it. full: below 1 its upper part sags."""
    sag = (1 - full) * 26
    return _at(x, y, k, f'<path d="M{-wide * .3} {-high + sag} Q0 {-high - 46} {wide * .3} {-high + sag}" fill="none" stroke="#6b4423" stroke-width="6"/>'
               f'<path d="M{-wide / 2 + 6} {-high + sag} Q0 {-high + 2.2 * sag + 6} {wide / 2 - 6} {-high + sag} Q{wide / 2 + 10} {-high * .4} {wide / 2} -6 Q{wide / 2 - 2} 0 {wide / 2 - 10} 0 H{-wide / 2 + 10} Q{-wide / 2 + 2} 0 {-wide / 2} -6 Q{-wide / 2 - 10} {-high * .4} {-wide / 2 + 6} {-high + sag} Z" fill="#c98f4e"/>'
               + (f'<rect x="{-len(words) * 8 - 7}" y="{-high * .56}" width="{len(words) * 16 + 14}" height="34" rx="4" fill="{CREAM}"/><text x="0" y="{-high * .56 + 25}" font-size="24" font-weight="600" text-anchor="middle" fill="{INK}" stroke="none">{words}</text>' if words else ''))


def tune(x, y, k=1.0, turn=0):
    """One note of a song."""
    return _at(x, y, k, f'<ellipse cx="0" cy="0" rx="7" ry="5" transform="rotate(-20)" fill="{INK}"/><path d="M6 -2 V-28 q3 9 11 12" fill="none" stroke-width="3"/>', turn)


def potato(x, y, k=1.0, turn=0, peeled=True):
    return _at(x, y, k, f'<ellipse rx="13" ry="9.5" fill="{"#f2dc94" if peeled else "#b98a55"}"/>' + ('' if peeled else '<path d="M-5 -2 h2 M4 2 h2 M2 -5 h1"/>'), turn, line=1.5)


# ---- the newspaper and the chalk
def newspaper(x, y, k=1.0, turn=0, head=(), number=''):
    """The front page, 300 wide and 330 high, its upper left corner at (x, y): two lines of headline, a door with a number in the picture, and grey lines for the rest."""
    title = ''.join(f'<text x="150" y="{46 + 34 * i}" font-size="28" font-weight="700" text-anchor="middle" fill="{INK}" stroke="none">{w}</text>' for i, w in enumerate(head))
    grey = ''.join(f'<path d="M{u} {v} h{w}" stroke="#a9a59b" stroke-width="5"/>' for u, w in ((18, 74), (208, 74)) for v in range(108, 250, 17)) + ''.join(f'<path d="M18 {v} h{264 if v < 305 else 150}" stroke="#a9a59b" stroke-width="5"/>' for v in range(262, 320, 17))
    door = f'<rect x="102" y="100" width="96" height="146" fill="#efe6cf"/><path d="M118 246 V150 Q118 116 150 116 Q182 116 182 150 V246 Z" fill="#8b8b88"/><rect x="126" y="140" width="48" height="26" rx="3" fill="#fff"/><text x="150" y="160" font-size="20" font-weight="700" text-anchor="middle" fill="{INK}" stroke="none">{number}</text>'
    return _at(x, y, k, f'<path d="M0 0 H300 V330 H0 Z" fill="#fbf8ef"/><path d="M14 90 H286" stroke-width="3"/>{title}{grey}{door}', turn)


def chalk(x, y, k=1.0, turn=0):
    """A piece of white chalk, its middle at (x, y)."""
    return _at(x, y, k, '<rect x="-13" y="-4.5" width="26" height="9" rx="2.5" fill="#ffffff"/>', turn, line=1.6)


def hoof(x, y, k=1.0, turn=0):
    """The print of a hoof in chalk, 22 long: two toes that point to the right."""
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" fill="#ffffff" stroke="#a9814f" stroke-width=".9"><path d="M-10 -2 Q-11 -9 -2 -9 Q8 -8 12 -3 Q2 -1.6 -10 -2 Z"/><path d="M-10 2 Q-11 9 -2 9 Q8 8 12 3 Q2 1.6 -10 2 Z"/></g>'
