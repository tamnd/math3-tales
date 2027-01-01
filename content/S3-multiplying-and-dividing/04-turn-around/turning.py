"""The things of S3 Chapter 4 that figs/market.py does not have: the cast from above, the round table from the side, and customers.

From above a person has the same hair and the same coat as in kit.person and market.guest, so a child can find them again.
"""
# ruff: noqa: E501
import kit
from market import DARK, GOLD, INK, tray
from sheet import Sheet

SKIN = kit.SKIN
TOP = dict(mina=dict(coat='#8b3a68', hair='#b9b4ad', skin='#e6b68c'), oliver=dict(coat='#2f6f8f', hair='#8a5a2b', skin=SKIN), alice=dict(coat='#d9a41c', hair='#2f2320', skin=SKIN))


def above(who, x, y, k=1.0, turn=0):
    """One of the three from above, 76 wide times k. turn 0: the person looks down the page, 90: to the left, 180: up, -90: to the right."""
    c = TOP[who]
    g = f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">'
    for side in (-1, 1):
        g += f'<path d="M{side * 27} 2 Q{side * 34} 18 {side * 24} 34" fill="none" stroke="{INK}" stroke-width="14"/><path d="M{side * 27} 2 Q{side * 34} 18 {side * 24} 34" fill="none" stroke="{c["coat"]}" stroke-width="10"/><circle cx="{side * 23}" cy="37" r="5.5" fill="{c["skin"]}"/>'
    g += f'<ellipse rx="36" ry="16" fill="{c["coat"]}"/>'
    if who == 'oliver':
        g += '<path d="M-27 -8 V8 M27 -8 V8" stroke="#fff" stroke-width="4"/>'
    if who == 'mina':
        g += f'<path d="M-22 -11 Q0 -22 22 -11 L10 4 H-10 Z" fill="#f0e0c0" stroke="#b9a176" stroke-width="1.5"/><circle cy="-17" r="11" fill="{c["hair"]}" stroke="#7d7870"/>'
    g += f'<path d="M-4 19 L0 26 L4 19 Z" fill="{c["skin"]}"/><circle cy="4" r="18" fill="{c["skin"]}"/><path d="M-17 10 C-22 -20 22 -20 17 10 C10 4 -6 4 -17 10 Z" fill="{c["hair"]}"/>'
    if who == 'oliver':
        g += f'<path d="M-3 -14 l3 -10 l5 9 Z" fill="{c["hair"]}"/>'
    if who == 'alice':
        g += f'<path d="M12 -8 Q26 -16 22 -34" fill="none" stroke="{c["hair"]}" stroke-width="9"/><path d="M17 -28 h11" stroke="#cf4a3c" stroke-width="5"/>'
    if who == 'mina':
        g += f'<circle cx="-16" cy="12" r="2.6" fill="{GOLD}" stroke-width="1"/>'
    return g + '</g>'


def cat_above(x, y, k=1.0, turn=0, long=92, asleep=False):
    """Euclid from above, lying on his stomach. (x, y) is his middle, and without the tail he is long + 34 from end to end. turn 0: the head is at the right."""
    a, c, edge = long / 2, '#26241f', 'stroke="#6b675c" stroke-width="1.6"'
    eyes = f'M{a + 7} -11 q5 3 2 8 M{a + 7} 11 q5 -3 2 -8' if asleep else f'M{a + 9} -8 h.1 M{a + 9} 8 h.1'
    paw = lambda px, py: f'<rect x="{px:.1f}" y="{py - 6}" width="24" height="12" rx="6" fill="{c}" {edge}/>'
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke-linecap="round" stroke-linejoin="round"><path d="M{-a - 6} 12 C{-a - 14} 30 {-a + 10} 34 {-a + 38} 27" fill="none" stroke="{c}" stroke-width="8"/>'
            + paw(a - 48, -20) + paw(a - 48, 20) + paw(-a + 8, -23) +
            f'<path d="M{-a - 17} 0 C{-a - 17} -26 {-a + 30} -25 {-a + long * .45} -20 C{a - 34} -19 {a - 20} -22 {a - 4} -14 V14 C{a - 20} 22 {a - 34} 19 {-a + long * .45} 20 C{-a + 30} 25 {-a - 17} 26 {-a - 17} 0 Z" fill="{c}" {edge}/>'
            f'<path d="M{a - 12} -11 L{a - 7} -28 L{a + 8} -17 Z M{a - 12} 11 L{a - 7} 28 L{a + 8} 17 Z" fill="{c}" {edge}/><ellipse cx="{a}" rx="18" ry="19" fill="{c}" {edge}/>'
            f'<path d="M{a - 9} -12 L{a - 6} -20 L{a + 1} -16 M{a - 9} 12 L{a - 6} 20 L{a + 1} 16" fill="none" stroke="#c98a8a" stroke-width="2"/>'
            f'<path d="M{a + 18} 0 h.1" stroke="#e9a0a0" stroke-width="5"/><path d="{eyes}" fill="none" stroke="#fdf8ec" stroke-width="{2.2 if asleep else 4.5}"/></g>')


def round_table(s, x, y, r, rows=0, columns=0, k=1.0, turn=0, eggs=True, flat=.46, high=74):
    """The turning table from the side, with a tray on it. (x, y) is the middle of its top, and its feet stand at y + high. The tray lies as in market.tray, seen from a low place."""
    s.add(f'<path d="M{x - r * .2} {y} L{x - r * .16} {y + high} H{x + r * .16} L{x + r * .2} {y} Z" fill="{DARK}"/><path d="M{x - r * .46} {y + high} Q{x} {y + high - 26} {x + r * .46} {y + high}" fill="none" stroke="{DARK}" stroke-width="13" stroke-linecap="round"/>')
    s.add(f'<ellipse cx="{x}" cy="{y + 11}" rx="{r}" ry="{r * flat:.1f}" fill="#6b4a2b" stroke="{INK}" stroke-width="2.4"/><ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * flat:.1f}" fill="#7f5a36" stroke="{INK}" stroke-width="2.4"/>'
          f'<ellipse cx="{x}" cy="{y}" rx="{r - 11}" ry="{(r - 11) * flat:.1f}" fill="#b9895a" stroke="{DARK}" stroke-width="1.8"/>')
    if rows:
        lying = Sheet(700, 700)
        tray(lying, 0, 0, rows, columns, k, eggs, turn)
        s.add(f'<g transform="translate({x} {y}) scale(1 {flat})">{"".join(lying.body)}</g>')


HATS = ('cap', 'straw', 'scarf', 'bun', 'tall', 'none', 'wool', 'curls')
LOOKS = [dict(coat='#7c8f9b', hair='#5a4632', h=132), dict(coat='#a8685a', hair='#d9b25a', h=122), dict(coat='#6f8f6a', hair='#8d8a86', h=116), dict(coat='#b99a5b', hair='#2f2320', h=128),
         dict(coat='#8a7a9b', hair='#3b3a36', h=136), dict(coat='#c98a57', hair='#a8492e', h=124), dict(coat='#5f7f8f', hair='#e9e6de', h=118), dict(coat='#b5626f', hair='#26211f', h=130)]


def mouth(x, y, k, look, high, mood):
    """Another mouth for kit.person: 'sad' or 'oh'. high is how high this person is (118 for Oliver). It covers the smile, so draw it after the person."""
    hy = -high + 17
    form = f'<path d="M3.5 {hy + 10} q4 -4 7.5 0" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/>' if mood == 'sad' else f'<ellipse cx="7.5" cy="{hy + 8}" rx="2.3" ry="3" fill="{INK}"/>'
    return f'<g transform="translate({x} {y}) scale({k * look} {k})"><ellipse cx="7.5" cy="{hy + 7.5}" rx="5.4" ry="3.6" fill="{SKIN}"/>{form}</g>'


def customer(x, y, number, k=1.0, look=1, arm=-62, mood=None):
    """A customer of the market: 1 to 8. Each has a coat and a hat of their own, and nobody has a name. Without the hat they are 116 to 136 high. mood: see mouth."""
    c, hat = LOOKS[number - 1], HATS[number - 1]
    hy = -c['h'] + 17
    g = kit.person(('clara', dict(c)), x, y, k, look, arm) + (mouth(x, y, k, look, c['h'], mood) if mood else '')
    on = {'cap': f'<path d="M-17 {hy - 6} C-19 {hy - 24} 13 {hy - 26} 15 {hy - 7} Z" fill="#3f4a4d"/><path d="M4 {hy - 7} H24" stroke-width="5"/>',
          'straw': f'<path d="M-12 {hy - 9} Q-10 {hy - 26} 0 {hy - 26} Q10 {hy - 26} 12 {hy - 9} Z" fill="#edcf7a"/><ellipse cy="{hy - 9}" rx="26" ry="5" fill="#edcf7a"/>',
          'scarf': f'<path d="M-16 {hy + 12} C-24 {hy - 22} 16 {hy - 28} 14 {hy - 6} C4 {hy - 8} -4 {hy - 4} -6 {hy + 14} Z" fill="#cf4a3c"/><path d="M-12 {hy - 4} h.1 M-4 {hy - 13} h.1 M5 {hy - 13} h.1" stroke="#fff" stroke-width="5"/>',
          'bun': '', 'tall': f'<path d="M-13 {hy - 8} L-12 {hy - 38} H11 L13 {hy - 8} Z" fill="#3b3a36"/><path d="M-22 {hy - 8} H22" stroke-width="5"/>',
          'none': '', 'wool': f'<path d="M-17 {hy - 4} C-18 {hy - 28} 14 {hy - 28} 15 {hy - 5} Z" fill="#4f8a5b"/><path d="M-16 {hy - 6} H15" stroke="#f3ecd9" stroke-width="6"/><circle cy="{hy - 27}" r="6" fill="#f3ecd9"/>',
          'curls': ''.join(f'<circle cx="{a}" cy="{hy + b}" r="7.5" fill="#26211f" stroke="none"/>' for a, b in ((-14, 3), (-15, -7), (-9, -16), (1, -18), (10, -12)))}[hat]
    return g + (f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round">{on}</g>' if on else '')


def beans(s, places, k=1.0, colour='#a5522c'):
    """Large beans at the places, each 30 x 20 times k."""
    for i, (x, y) in enumerate(places):
        s.add(f'<g transform="translate({x:.1f} {y:.1f}) rotate({(i * 47) % 60 - 30}) scale({k})"><path d="M-15 1 C-16 -9 -6 -11 0 -8 C6 -11 16 -9 15 1 C14 10 5 10 0 8 C-6 11 -14 9 -15 1 Z" fill="{colour}" stroke="{INK}" stroke-width="1.8"/><path d="M-8 -3 q3 -3 6 -2" fill="none" stroke="#fff" stroke-width="2" opacity=".7"/></g>')


def baking_tray(s, x, y, w, h):
    """A metal baking tray from above with a cloth on it."""
    s.rect(x - w / 2, y - h / 2, w, h, '#8d979c', INK, 2.6, r=16)
    s.rect(x - w / 2 + 12, y - h / 2 + 12, w - 24, h - 24, '#fbf6ea', '#5f6463', 1.6, r=8)

