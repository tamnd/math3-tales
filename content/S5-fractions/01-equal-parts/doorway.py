"""The things of Chapter 1 of S5 that more than one tale draws: people without a smile, customers without a name, a cake from above with any cut, the door bell, the small roll, napkins and marzipan animals.

What the whole volume shares is in figs/cakes.py.
"""
from math import cos, pi, radians, sin

import kit
from cakes import CREAM, CUT, DARK, GOLD, ICING, INK, RUST

TALL = dict(oliver=118, alice=104, abel=146, nell=136, sorrel=120, edmund=130, dealer=132, officer=128, clara=124)
# The customers have no names in the tales. Here each has a word for the writer.
CUSTOMER = dict(man=('dealer', dict(coat='#55753a', hair='#5a4632')), lady=('nell', dict(coat='#7c5aa6', hair='#6b3f22')), old=('clara', dict(coat='#3f6f9f', hair='#e3ded2')),
                post=('officer', dict(coat='#26365e', hair='#b5622d')), cook=('edmund', dict(coat='#a8492e', hair='#3a2c22')), dark=('sorrel', dict(coat='#8a3f5f', hair='#26211f')))


def who(name, x, y, k=1.0, look=1, arm=None, mouth=None):
    """A person of the kit: oliver, alice, abel, or a customer. mouth: None keeps the smile of the kit, "flat" is a doubt, "o" is a surprise, "down" is a bad temper."""
    cast = CUSTOMER.get(name, name) if isinstance(name, str) else name
    base = cast[0] if isinstance(cast, tuple) else cast
    g = kit.person(cast, x, y, k, look, arm)
    if mouth and base in ('oliver', 'alice', 'nell', 'sorrel', 'officer', 'clara'):
        skin, v = '#b98058' if base == 'sorrel' else kit.SKIN, 17 - TALL[base]
        new = dict(flat=f'<path d="M4 {v + 7.4} H11" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>', o=f'<circle cx="8" cy="{v + 8}" r="2.7" fill="{INK}"/>',
                   down=f'<path d="M4 {v + 9} q3.5 -3.6 7 0" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>')[mouth]
        g += f'<g transform="translate({x} {y}) scale({k * look} {k})"><path d="M4 {v + 6} q4 3.5 7 0" fill="none" stroke="{skin}" stroke-width="3.6" stroke-linecap="round"/>{new}</g>'
    return g


def from_above(points, kind='vanilla', dots=(), width=2.6):
    """A piece of cake from above, with any outline. dots: the places of the sugar pearls that lie on it."""
    at = ' '.join(f'{x:.2f},{y:.2f}' for x, y in points)
    g = f'<polygon points="{at}" fill="{ICING[kind]}" stroke="{CUT}" stroke-width="{width}" stroke-linejoin="round"/>'
    return g + ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.4" fill="#dba63a"/>' for x, y in dots)


def turned(points, mx, my, degrees):
    """The same points after a turn round (mx, my), in degrees with the clock."""
    c, t = cos(radians(degrees)), sin(radians(degrees))
    return [(mx + c * (x - mx) - t * (y - my), my + t * (x - mx) + c * (y - my)) for x, y in points]


def bell(x, y, k=1.0, ring=False):
    """The door bell on its bent spring; (x, y) is the place on the wall where the spring begins."""
    turn = 16 if ring else 0
    g = f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"><path d="M0 0 C26 -26 48 -12 42 12" fill="none" stroke="{INK}" stroke-width="5"/><g transform="translate(42 10) rotate({turn})">'
    g += f'<circle cy="36" r="6" fill="{INK}"/><path d="M-22 32 Q-15 24 -14 10 Q-12 0 0 0 Q12 0 14 10 Q15 24 22 32 Z" fill="{GOLD}"/><path d="M-9 9 q-2 11 -5 15" fill="none" stroke="#fff3bd" stroke-width="3"/></g>'
    if ring:
        g += f'<path d="M4 34 q-9 10 -3 22 M-9 28 q-15 16 -4 34 M74 20 q12 8 10 20 M86 10 q17 12 14 32" fill="none" stroke="{RUST}" stroke-width="3.6"/>'
    return g + '</g>'


def door(x, y, k=1.0, open_=False):
    """The door of the shop from inside, 92 x 190 times k; it stands on (x, y), the middle of its base. Open, it shows the light of the square."""
    g = f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="2.6" stroke-linejoin="round"><rect x="-52" y="-196" width="104" height="196" fill="#8a6238"/>'
    if open_:
        return g + '<rect x="-44" y="-188" width="88" height="188" fill="#dff0f4"/><rect x="-44" y="-30" width="88" height="30" fill="#dccdb2"/><path d="M-44 -188 L-66 -176 V8 L-44 0 Z" fill="#4f7f6d"/></g>'
    return g + f'<rect x="-44" y="-188" width="88" height="188" fill="#4f7f6d"/><rect x="-32" y="-174" width="64" height="74" fill="#dff0f4"/><path d="M0 -174 V-100" /><rect x="-32" y="-84" width="64" height="70" fill="none" stroke="#3b6253"/><circle cx="34" cy="-92" r="5" fill="{GOLD}"/></g>'


def roll(x, y, length, k=1.0, cuts=()):
    """A small roll with seeds from the side; it lies on the height y, from x to x + length. cuts: where it is cut, as parts of its length."""
    h, r = 34 * k, 15 * k
    g = f'<path d="M{x:.1f} {y - r:.1f} Q{x:.1f} {y - h:.1f} {x + r * 1.4:.1f} {y - h:.1f} H{x + length - r * 1.4:.1f} Q{x + length:.1f} {y - h:.1f} {x + length:.1f} {y - r:.1f} Q{x + length:.1f} {y:.1f} {x + length - r:.1f} {y:.1f} H{x + r:.1f} Q{x:.1f} {y:.1f} {x:.1f} {y - r:.1f} Z" fill="#c98b45" stroke="{CUT}" stroke-width="2.6"/>'
    n = max(2, round(length / (17 * k)))
    g += '<path d="' + ''.join(f'M{x + r + (length - 2 * r) * (i + .5) / n:.1f} {y - h + (9 if i % 2 else 15) * k:.1f} l{5 * k:.1f} {2 * k:.1f}' for i in range(n)) + f'" stroke="{CREAM}" stroke-width="{3 * k:.1f}" stroke-linecap="round"/>'
    for c in cuts:
        g += f'<path d="M{x + length * c:.1f} {y - h:.1f} V{y:.1f}" stroke="{CREAM}" stroke-width="6"/><path d="M{x + length * c:.1f} {y - h:.1f} V{y:.1f}" stroke="{CUT}" stroke-width="2.4"/>'
    return g


def half_roll(x, y, length, k=1.0, left=True):
    """One half of the roll, length long, with the cut side at the right (left = True) or at the left."""
    h, r, s = 34 * k, 15 * k, 1
    d = f'M{length:.1f} {-h:.1f} H{r * 1.4:.1f} Q0 {-h:.1f} 0 {-r:.1f} Q0 0 {r:.1f} 0 H{length:.1f} Z'
    n = max(1, round(length / (17 * k)))
    seeds = ''.join(f'M{r + (length - 1.6 * r) * (i + .5) / n:.1f} {-h + (9 if i % 2 else 15) * k:.1f} l{5 * k:.1f} {2 * k:.1f}' for i in range(n))
    at = f'translate({x:.1f} {y:.1f})' if left else f'translate({x + length:.1f} {y:.1f}) scale(-1 1)'
    return (f'<g transform="{at}"><path d="{d}" fill="#c98b45" stroke="{CUT}" stroke-width="2.6" stroke-linejoin="round"/><path d="M{length - 5:.1f} {-h + 3:.1f} H{length:.1f} V-3 H{length - 5:.1f} Z" fill="#f6e2b6"/>'
            f'<path d="{seeds}" stroke="{CREAM}" stroke-width="{3 * k:.1f}" stroke-linecap="round"/></g>')


PINK, GREY = '#eda6a0', '#a9b4c0'


def elephant(x, y, k=1.0, look=1):
    """A marzipan elephant, 92 x 70 times k; it stands on (x, y)."""
    g = f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" fill="{GREY}"><path d="M-36 -40 q-10 8 -7 20" fill="none"/>'
    g += '<path d="M-32 0 V-34 Q-32 -62 -2 -62 Q14 -62 20 -54 Q40 -58 44 -38 Q46 -22 46 -12 Q46 -2 36 -4 L35 -12 Q34 -26 28 -30 Q22 -28 18 -26 V0 H4 V-20 Q-6 -16 -16 -20 V0 Z"/>'
    return g + f'<path d="M8 -52 Q-8 -56 -6 -36 Q-2 -26 10 -32 Z" fill="#c3ccd6"/><circle cx="28" cy="-43" r="2.6" fill="{INK}" stroke="none"/><path d="M31 -28 q6 6 12 2" fill="none" stroke="#fff" stroke-width="4"/></g>'


def mouse(x, y, k=1.0, look=1):
    """A marzipan mouse, 44 x 26 times k; it sits on (x, y)."""
    return (f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke="{INK}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><path d="M-16 -4 Q-30 -6 -26 -16 Q-22 -22 -30 -24" fill="none" stroke="#b0605c" stroke-width="3"/>'
            f'<path d="M-18 0 Q-20 -22 0 -22 Q14 -22 23 -6 Q24 0 16 0 Z" fill="{PINK}"/><circle cx="1" cy="-22" r="6.4" fill="#f7cdc8"/><circle cx="11" cy="-12" r="1.9" fill="{INK}" stroke="none"/><circle cx="23" cy="-6" r="2.2" fill="{INK}" stroke="none"/></g>')


def button(x, y, r, colour, holes=4):
    g = f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{colour}" stroke="{INK}" stroke-width="2.4"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r * .7:.1f}" fill="none" stroke="{INK}" stroke-width="1.3" opacity=".5"/>'
    return g + ''.join(f'<circle cx="{x + r * .28 * cos(pi * (2 * i + 1) / holes):.1f}" cy="{y + r * .28 * sin(pi * (2 * i + 1) / holes):.1f}" r="{max(1.6, r * .11):.1f}" fill="{INK}"/>' for i in range(holes))
