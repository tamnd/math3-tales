"""The things of the order counter in S3 chapter 11. Each figs.py loads this file with runpy.

    calm, doubt    a person or a guest with a straight mouth, or with the corners down: for a shock or a doubt
    customer       four customers who come back in several pictures, and a cook in an apron
    sheet          a letter on a sheet of paper, with lines of words; envelope is a shut letter with an egg on its stamp
    scissors       open scissors. (x, y) is the point where they cut, and they come from below
    drop           a wet spot with its drops
    parcel         a parcel with up to three strings that lie on each other; the last string is on top
    cake           a round cake from the side, whole or cut in the middle
    sign_basket    a large basket with a label that carries a sign
"""
from math import cos, radians, sin

import kit
from market import CREAM, DARK, GOLD, INK, guest

RED, BLUE = '#d2453a', '#3f78b5'
PAPER, NOTE = '#fffdf4', '#f7dc8f'
WET = '#a9cbdd'


def calm(svg):
    return svg.replace('q4 3.5 7 0', 'h6.5')


def doubt(svg):
    return svg.replace('q4 3.5 7 0', 'q3.5 -3.6 7 0')


PEOPLE = {1: ('dealer', dict(coat='#8a7a55', hair='#5a4632')), 2: ('clara', dict(coat='#8161ab', hair='#7b4b2a')),
          3: ('bernard', dict(coat='#55753a', hair='#dcdcdc')), 4: ('nell', dict(coat='#3f6f8f', hair='#26211f')),
          'cook': ('edmund', dict(coat='#8f4a3a', hair='#8d8a86'))}


def customer(n, x, y, k=1.0, look=1, arm=-62):
    return kit.person(PEOPLE[n], x, y, k, look, arm)


def sheet(s, x, y, w, h, lines=(), size=20, gap=None, colour=PAPER, turn=0, bold=()):
    """A sheet of paper with its upper left corner at (x, y). lines: the words, from the top; bold: the numbers of the lines that are thick."""
    gap = gap or round(size * 1.5)
    s.add(f'<g transform="rotate({turn} {x + w / 2} {y + h / 2})">')
    s.rect(x + 4, y + 5, w, h, '#000', r=4, opacity=.14)
    s.rect(x, y, w, h, colour, DARK, 2.2, r=4)
    for i, words in enumerate(lines):
        s.text(x + 18, y + 14 + size + i * gap, words, at='start', size=size, bold=i in bold)
    s.add('</g>')


def envelope(x, y, k=1.0, turn=0, colour=PAPER):
    """A shut letter, 84 x 54 times k, with its middle at (x, y)."""
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="{DARK}" stroke-width="2.2" stroke-linejoin="round"><rect x="-42"'
            f' y="-27" width="84" height="54" rx="3" fill="{colour}"/>'
            f'<path d="M-42 -25 L0 6 L42 -25" fill="none"/><rect x="19" y="5" width="17" height="17" fill="{RED}" stroke="#fff"'
            f' stroke-width="1.6"/><ellipse cx="27.500" cy="13.500" rx="4.200" ry="5.600" fill="#fdf0da" stroke="none"/></g>')


def scissors(x, y, k=1.0, turn=0):
    """Open scissors that cut upwards at (x, y); about 46 wide and 92 high times k."""
    g = f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="{INK}" stroke-linejoin="round" stroke-linecap="round">'
    for side in (-1, 1):
        g += (f'<path d="M{side * 12} -16 L{side * 3} 34 L{-side * 6} 52 L{-side * 11} 49 L{-side * 3} 26 Z" fill="#d5dade"'
              f' stroke-width="1.8"/><ellipse cx="{side * 13}" cy="66" rx="10" ry="14" fill="none" stroke="{INK}" stroke-width="8.500"/><ellipse'
              f' cx="{side * 13}" cy="66" rx="10" ry="14" fill="none" stroke="{RED}" stroke-width="5"/>')
    return g + f'<circle cy="38" r="3.200" fill="{GOLD}" stroke-width="1.600"/></g>'


def drop(x, y, w, h, k=1.0):
    """A wet spot, w x h, whose middle is (x, y)."""
    a, b = w / 2, h / 2
    return (f'<path d="M{x - a} {y} C{x - a} {y - b * 1.3:.1f} {x - a * .3:.1f} {y - b:.1f} {x} {y - b * .9:.1f} C{x + a * .5:.1f} {y - b * 1.2:.1f}'
            f' {x + a} {y - b * .7:.1f} {x + a} {y} '
            f'C{x + a * 1.05:.1f} {y + b:.1f} {x + a * .3:.1f} {y + b * .9:.1f} {x} {y + b} C{x - a * .6:.1f} {y + b * 1.1:.1f} {x - a}'
            f' {y + b * .7:.1f} {x - a} {y} Z" fill="{WET}" stroke="#6f9fb8" stroke-width="2"/>'
            f'<path d="M{x - a * .6:.1f} {y - b * .1:.1f} q{a * .2:.1f} {-b * .45:.1f} {a * .6:.1f} {-b * .4:.1f}" fill="none" stroke="#fff"'
            f' stroke-width="3" stroke-linecap="round"/>')


def parcel(x, y, k=1.0, strings=('red', 'blue'), colour='#d9b382'):
    """A parcel from above, 220 x 150 times k, with its middle at (x, y).

    Each string runs round it both ways and has its bow; a later string lies over the earlier ones."""
    g = f'<g transform="translate({x} {y}) scale({k})" stroke-linecap="round" stroke-linejoin="round">'
    g += '<rect x="-106" y="-69" width="220" height="150" rx="5" fill="#000" opacity=".14"/>'
    g += f'<rect x="-110" y="-75" width="220" height="150" rx="5" fill="{colour}" stroke="{DARK}" stroke-width="2.600"/>'
    g += f'<path d="M-110 -46 L-84 -75 M110 46 L84 75" stroke="{DARK}" stroke-width="1.600" opacity=".6"/>'
    shade = dict(red=RED, blue=BLUE, yellow='#e0ac24', green='#4f8a5b')
    for i, name in enumerate(strings):
        c, a, b = shade[name], (-44, 30, 68)[i], (-24, 20, 46)[i]
        for width, tone in ((8.5, INK), (5.5, c)):
            g += f'<path d="M{a} -75 V75 M-110 {b} H110" stroke="{tone}" stroke-width="{width}" fill="none"/>'
        g += (f'<path d="M{a} {b} C{a - 30} {b - 30} {a - 40} {b + 2} {a} {b} C{a + 40} {b + 2} {a + 30} {b - 30} {a} {b}" fill="none"'
              f' stroke="{INK}" stroke-width="8"/><path d="M{a} {b} C{a - 30} {b - 30} {a - 40} {b + 2} {a} {b} C{a + 40} {b + 2} {a + 30} {b - 30}'
              f' {a} {b}" fill="none" stroke="{c}" stroke-width="5"/>')
        g += (f'<path d="M{a} {b} l-13 17 M{a} {b} l13 17" stroke="{c}" stroke-width="5"/><circle cx="{a}" cy="{b}" r="6.500" fill="{c}"'
              f' stroke="{INK}" stroke-width="1.800"/>')
    return g + '</g>'


def cake(x, y, k=1.0, half=False, colour='#f3c9b0'):
    """A cake on its plate, 130 wide and about 74 high times k; (x, y) is the middle of the plate's base.

    half: only its left half is there, and a dashed line shows where the other half was."""
    g = f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="2.200" stroke-linejoin="round">'
    g += '<ellipse cy="-5" rx="65" ry="8" fill="#eef3f4"/>'
    if half:
        g += (f'<path d="M0 -3 Q28 -3 50 -10 V-52 A50 12 0 0 0 0 -64" fill="none" stroke-width="1.800" stroke-dasharray="4 5"/>'
              f'<path d="M-50 -52 V-10 Q-28 -3 0 -3 V-52 Z" fill="#c98d55"/><path d="M-50 -52 V-38 q8 9 14 0 q7 11 15 2 q7 10 15 1 L0 -36 V-52 Z"'
              f' fill="{colour}"/><path d="M0 -64 A50 12 0 0 0 0 -40 Z" fill="{colour}"/>')
        g += ''.join(f'<circle cx="{a}" cy="{-56 + b}" r="5" fill="{RED}" stroke-width="1.600"/>' for a, b in ((-30, 3), (-10, -2)))
    else:
        g += (f'<path d="M-50 -52 V-10 Q-28 -3 0 -3 Q28 -3 50 -10 V-52 Z" fill="#c98d55"/><path d="M-50 -52 V-38 q8 9 14 0 q7 11 15 2 q7 10 15 1 q7'
              f' 10 15 0 q8 10 15 -1 q8 8 14 -2 q6 6 12 0 V-52 Z" fill="{colour}"/><ellipse cy="-52" rx="50" ry="12" fill="{colour}"/>')
        g += ''.join(f'<circle cx="{a}" cy="{-56 + b}" r="5" fill="{RED}" stroke-width="1.600"/>' for a, b in ((-30, 3), (-10, -2), (11, -2), (31, 3)))
    return g + '</g>'


def sign_basket(s, x, y, sign, k=1.0, colour=CREAM):
    """A post basket from the front, 130 wide and 84 high times k; (x, y) is the middle of its base. Its label carries the sign."""
    s.add(f'<g transform="translate({x} {y}) scale({k})" stroke="#70451d" stroke-width="2.400" stroke-linejoin="round">'
          '<path d="M-65 -84 L-52 0 H52 L65 -84 Z" fill="#cf9a58"/>'
          + ''.join(f'<path d="M{a} -66 v10 M{a * .92:.1f} -44 v10 M{a * .86:.1f} -22 v10" stroke-width="2"/>' for a in range(-54, 55, 12))
          + '<rect x="-70" y="-92" width="140" height="15" rx="6" fill="#e0b273"/></g>')
    s.rect(round(x - 29 * k, 1), round(y - 69 * k, 1), round(58 * k, 1), round(54 * k, 1), colour, INK, 2.2, r=5)
    s.text(x, round(y - 27 * k, 1), sign, size=round(44 * k), bold=True)


def rufus(x, y, k=1.0, look=1, arm=-62):
    return guest('rufus', x, y, k, look, arm)


def point(x, y, length, angle):
    """Where a line of this length ends that starts at (x, y)."""
    return x + length * cos(radians(angle)), y - length * sin(radians(angle))

