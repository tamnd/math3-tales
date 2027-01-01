"""The things of S3 Chapter 1 that more than one tale needs: the inside of the hen house, the slate, perches, corn, chicks, cups, spoons and fingers.

As in market.py, a function whose first parameter is s draws on that Sheet, and the others return SVG. (x, y) is the middle of the base for a thing that stands.
"""
# ruff: noqa: E501
import kit
from market import CREAM, DARK, GOLD, INK, STRAW, hen

CHALK, SLATE, BOARDS = '#fffdf7', '#3d4b52', '#e2bd8a'


def inside(s, ground, wall=BOARDS, floor='#d9bd7c'):
    """The inside of the hen house: a wall of boards, and straw on the floor below y = ground."""
    s.rect(0, 0, s.w, ground, wall)
    for y in range(ground - 44, 0, -44):
        s.line(0, y, s.w, y, '#bf935a', 1.8)
    s.rect(0, ground, s.w, s.h - ground, floor)
    s.line(0, ground, s.w, ground, DARK, 2.6)
    for i in range(s.w // 24):
        x, y = 12 + 24 * i, ground + 12 + (i * 37) % max(s.h - ground - 18, 1)
        s.path(f'M{x} {y} l{11 if i % 2 else -9} {5 if i % 3 else -5}', stroke='#f1dc97' if i % 2 else '#b18f3c', width=2.6, opacity=0, extra='stroke-linecap="round"')


def slate(s, x, y, k=1.0, words='', colour=CHALK):
    """Pim's small slate, 92 x 104 times k, with its middle at (x, y). It has room for one digit."""
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{DARK}" stroke-linejoin="round"><path d="M-8 -52 Q0 -74 8 -52" fill="none" stroke="#8d7434" stroke-width="4"/>'
          f'<rect x="-46" y="-52" width="92" height="104" rx="8" fill="#c98f4e" stroke-width="3"/><rect x="-35" y="-41" width="70" height="82" rx="3" fill="{SLATE}" stroke-width="2"/></g>')
    if words != '':
        s.text(round(x, 1), round(y + 23 * k, 1), words, colour, size=round(66 * k), bold=True)


def perch(s, x1, x2, y):
    """A round bar on two blocks; the hens sit on y."""
    for x in (x1, x2):
        s.rect(x - 7, y - 10, 14, 30, DARK, r=3)
    s.rect(x1 - 14, y - 3, x2 - x1 + 28, 9, '#c98f4e', DARK, 2, r=4)


def chick(x, y, k=1.0, look=1):
    """A chick, 34 x 34 times k; it stands at (x, y)."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k * look} {k})" stroke="{INK}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><path d="M-3 -7 V0 h5 M5 -7 V0 h5" fill="none" stroke="#d98a2b" stroke-width="2.6"/>'
            f'<path d="M-17 -18 Q-10 -18 -4 -21 Q-4 -34 7 -34 Q18 -33 16 -21 Q17 -6 1 -5 Q-14 -6 -17 -18 Z" fill="{GOLD}"/><path d="M16 -27 L23 -24 L16 -21 Z" fill="#e0752b" stroke-width="1.4"/><circle cx="9" cy="-26" r="1.9" fill="{INK}" stroke="none"/><path d="M-8 -14 q5 5 9 0" fill="none" stroke-width="1.7"/></g>')


def corn(x, y, k=1.0):
    """What one scoop of corn leaves on the floor: a heap, 40 x 20 times k."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><path d="M-21 0 Q-14 -11 -7 -15 Q0 -22 7 -15 Q15 -10 21 0 Q0 6 -21 0 Z" fill="#f0bf3a" stroke="#9a6a14" stroke-width="2"/>'
    return g + '<path d="M-12 -4 h.1 M-5 -10 h.1 M1 -4 h.1 M7 -9 h.1 M12 -3 h.1" stroke="#9a6a14" stroke-width="3.4" stroke-linecap="round"/></g>'


def barrel(x, y, k=1.0):
    """The barrel with the corn, 84 x 96 times k."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="2.6" stroke-linejoin="round"><path d="M-34 0 Q-50 -42 -36 -84 H36 Q50 -42 34 0 Z" fill="#c98f4e"/><path d="M-13 0 Q-18 -42 -14 -84 M13 0 Q18 -42 14 -84" fill="none" stroke-width="1.6"/>'
            '<path d="M-40 -22 Q0 -12 40 -22 M-41 -62 Q0 -52 41 -62" fill="none" stroke="#5f6463" stroke-width="5"/><ellipse cy="-84" rx="36" ry="11" fill="#8a5a2b"/><path d="M-31 -84 Q-16 -104 0 -102 Q18 -104 31 -84 Q0 -75 -31 -84 Z" fill="#f0bf3a" stroke="#9a6a14"/></g>')


def scoop(x, y, k=1.0, full=True, look=1):
    """The scoop for the corn. (x, y) is the end of its handle, where the hand is."""
    heap = '<path d="M20 -6 Q34 -22 50 -6 Z" fill="#f0bf3a" stroke="#9a6a14"/>' if full else ''
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k * look} {k})" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round">{heap}<path d="M-4 -3 H18 V4 H-4 Z" fill="#8d9aa0"/><path d="M17 -7 H56 L50 14 H24 Q17 12 17 -7 Z" fill="#c3d0d6"/></g>'


def cup(x, y, k=1.0, colour='#3f78b5'):
    """An empty cup from the kitchen, 74 x 62 times k."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{INK}" stroke-width="2.3" stroke-linejoin="round"><path d="M27 -44 C54 -48 52 -10 23 -14" fill="none" stroke-width="7"/><path d="M-30 -56 L-24 -3 Q0 5 24 -3 L30 -56 Z" fill="{colour}"/>'
            '<ellipse cx="0" cy="-56" rx="30" ry="9" fill="#dbe8f2"/><ellipse cx="0" cy="-54" rx="23" ry="5.5" fill="#9fb4c4" stroke="none"/></g>')


def spoon(x, y, k=1.0, turn=0, colour='#b9c4c9'):
    """A spoon that lies, 84 x 22 times k, with its middle at (x, y). turn in degrees; with 0 the bowl of the spoon is at the left."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" stroke="{INK}" stroke-linecap="round"><path d="M-14 0 H39" stroke-width="9"/><path d="M-14 0 H39" stroke="{colour}" stroke-width="5"/>'
            f'<ellipse cx="-27" cy="0" rx="17" ry="11.5" fill="{colour}" stroke-width="2.2"/><ellipse cx="-27" cy="0" rx="11" ry="6.5" fill="#dfe6e9" stroke="none"/></g>')


def bowl(x, y, k=1.0, colour='#4f8a5b'):
    """A bowl from above, 130 wide times k; things can lie in it. (x, y) is its middle."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{INK}" stroke-width="2.6"><circle r="65" fill="{colour}"/><circle r="55" fill="{CREAM}" stroke-width="1.6"/><circle r="40" fill="none" stroke="#e3d6bd" stroke-width="2"/></g>')


def fingers(x, y, k=1.0, closed=0, left=False, colour=kit.SKIN):
    """An open hand from the front, 110 x 128 times k, with its wrist at (x, y). closed: so many fingers are folded on the palm, the little finger first and the thumb last.
    left: the thumb points to the left. tip(i) of this hand is hand_tip(...)."""
    side, tops = -1 if left else 1, ((-26, -98), (-9, -116), (8, -122), (25, -112))      # little finger, ring finger, middle finger, pointing finger
    up = [f'M{a} -56 V{top}' for i, (a, top) in enumerate(tops) if i >= closed]
    thumb = 'M12 -26 L50 -58'
    g = f'<g transform="translate({x} {y}) scale({k * side} {k})" stroke="{INK}" stroke-linejoin="round" stroke-linecap="round">'
    g += ''.join(f'<path d="{d}" stroke-width="18.5"/>' for d in up + [thumb] * (closed < 5))
    g += f'<path d="M-17 4 V-16 Q-34 -26 -34 -44 V-62 H33 V-44 Q34 -24 17 -14 V4 Z" fill="{colour}" stroke-width="2.4"/>'
    g += ''.join(f'<path d="{d}" stroke="{colour}" stroke-width="14"/>' for d in up + [thumb] * (closed < 5))
    for a, _ in tops[:closed]:
        g += f'<rect x="{a - 8}" y="-70" width="16" height="27" rx="8" fill="{colour}" stroke-width="2.3"/><path d="M{a - 3.5} -50 h7" stroke="#c98f70" stroke-width="3"/>'
    if closed >= 5:
        g += f'<path d="M26 -30 L-4 -36" stroke-width="18.5"/><path d="M22 -29 L-4 -36" stroke="{colour}" stroke-width="14"/>'
    return g + '</g>'


def finger_top(x, y, i, k=1.0, left=False, folded=False):
    """A place for a number above finger i (0 is the little finger, 4 the thumb) of fingers(x, y, k, ..., left)."""
    a, b = ((-26, -98), (-9, -116), (8, -122), (25, -112), (50, -58))[i]
    return x + k * (-1 if left else 1) * a, y + k * ((-70 if i < 4 else -46) if folded else b - 12)


def bubble(s, x, y, words, size=30, colour=INK, width=None):
    """A soft cloud with a whispered word; (x, y) is its middle."""
    w = width or len(str(words)) * size * .56 + 30
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="{w / 2:.1f}" ry="{size * .78:.1f}" fill="#fff" stroke="{DARK}" stroke-width="2.2"/>')
    s.text(x, round(y + size * .35, 1), words, colour, size=size, bold=True)


def straw(s, x, y, w):
    """Some loose straw on the floor, w wide."""
    for i in range(w // 11):
        s.path(f'M{x - w / 2 + 11 * i} {y + (i * 5) % 9} l{14 if i % 2 else -12} {-7 if i % 3 else 4}', stroke=STRAW if i % 2 else '#8d6f26', width=3, opacity=0, extra='stroke-linecap="round"')


def button(x, y, r, colour='#c2410c'):
    """A button with four holes; r is its radius."""
    a = r * .26
    return (f'<g transform="translate({x:.1f} {y:.1f})" stroke="{INK}"><circle r="{r}" fill="{colour}" stroke-width="2.2"/><circle r="{r * .72:.1f}" fill="none" stroke-width="1.3" opacity=".55"/>'
            + ''.join(f'<circle cx="{u:.1f}" cy="{v:.1f}" r="{max(r * .12, 1.5):.1f}" fill="{INK}" stroke="none"/>' for u in (-a, a) for v in (-a, a)) + '</g>')


def family(x, y, chicks, k=1.0, colour='brown', look=1, step=34):
    """A hen at (x, y) with so many chicks in a line behind her."""
    return ''.join(chick(x - look * k * (62 + step * i), y + (4 if i % 2 else 0), k, look) for i in range(chicks)) + hen(x, y, k, look, colour)
