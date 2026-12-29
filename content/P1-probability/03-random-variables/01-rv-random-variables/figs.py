"""The pictures of P1 3.1: the ferry, the rule from eight noons to four numbers, the flag, and the play."""
from kit import GOLD, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text
from sums import NOONS, X, Y

GREY, LAMP, FOG, VIOLET, LIGHT = '#8b8f98', '#f5cf5b', '#d9dbe0', '#7c3aed', '#c9b7ee'
WATER = '#b9c9cf'


def fog(x, y, w, h, o=.8):
    return ''.join(f'<ellipse cx="{x+u*w:.1f}" cy="{y+v*h:.1f}" rx="{r*w:.1f}" ry="{.32*h:.1f}" fill="{FOG}" opacity="{o}"/>'
                   for u, v, r in ((.12, .5, .2), (.36, .32, .24), (.62, .6, .28), (.88, .4, .2), (.3, .75, .3), (.75, .8, .3)))


def ferryman(x, y, s=1.0, look=1, arm=None):
    """Broad, with a brown beard and a yellow oilskin hat."""
    return person(('boris', dict(h=146, coat='#56685f', hair='#7a5230')), x, y, s, look, arm) + (
        f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-17 -136 C-18 -158 14 -160 16 -137 Z" fill="{LAMP}" stroke="{INK}" stroke-width="1.6"/>'
        f'<path d="M-27 -128 C-20 -139 14 -141 25 -134 C16 -133 -12 -133 -27 -128 Z" fill="{LAMP}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/></g>')


def stool(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-12 0 L-8 -24 M12 0 L8 -24 M-10 -9 H10" stroke="{INK}" stroke-width="3" stroke-linecap="round"/><rect x="-15" y="-29" width="30" height="6" rx="2" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/></g>'


def sack(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-17 0 C-24 -14 -16 -28 -7 -31 L-10 -38 H10 L7 -31 C16 -28 24 -14 17 0 Z" fill="#cdb88c" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/><path d="M-7 -31 H7" stroke="{RED}" stroke-width="2.4"/></g>'


def guest(p, x, y, s=1.0):
    """The three guests as small signs: a basket, a tuning fork and a goose."""
    d = dict(W=f'<path d="M-11 -4 H11 L8 9 H-8 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/><path d="M-9 -4 C-8 -16 8 -16 9 -4 Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/>',
             T=f'<path d="M-5 -13 V-3 Q-5 2 0 2 Q5 2 5 -3 V-13 M0 2 V12" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>',
             G=f'<path d="M-12 -1 C-12 9 8 10 10 0 C10 -3 7 -3 6 -5 L7 -12 C7 -16 0 -16 1 -11 L1 -4 C-3 -3 -8 -5 -12 -1 Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/><path d="M7 -13 l6 2 l-6 1 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1"/><path d="M-3 8 v5 M2 8 v5" stroke="{GOLD}" stroke-width="2"/>')
    return f'<g transform="translate({x} {y}) scale({s})">{d[p]}</g>'


def noon(x, y, n, w=104, h=38, fill=PAPER, c=INK):
    """One line of the list: an empty slip, or a slip with the signs of the guests."""
    r = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{fill}" stroke="{c}" stroke-width="1.8"/>'
    if not n:
        return r + line(x + w / 2 - 12, y + h / 2, x + w / 2 + 12, y + h / 2, GREY, 2.4)
    return r + ''.join(guest(p, x + w * (i + 1) / (len(n) + 1), y + h / 2, .92) for i, p in enumerate(n))


if __name__ == '__main__':
    # ---- 1: the ferry
    b = ['<rect width="720" height="400" fill="#e4e7e8"/>', f'<rect y="300" width="720" height="100" fill="{WATER}"/>']
    b += [fog(300, 20, 460, 150, .9), f'<path d="M26 226 V132 L92 96 L158 132 V226 Z" fill="#b9a383" stroke="{INK}" stroke-width="2"/><path d="M14 138 L92 92 L170 138" fill="none" stroke="{GREY}" stroke-width="9" stroke-linejoin="round"/><rect x="50" y="154" width="34" height="72" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/><rect x="104" y="156" width="34" height="28" fill="{LAMP}" stroke="{INK}" stroke-width="1.6"/>']
    b += [f'<rect x="0" y="226" width="330" height="20" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', *(line(x, 227, x, 245, INK, 1.2) for x in range(24, 330, 26)), *(f'<rect x="{x}" y="246" width="14" height="96" fill="#8d6d45" stroke="{INK}" stroke-width="1.6"/>' for x in (30, 150, 290))]
    b += [person('oliver', 206, 228, .98, 1, 34), person('alice', 256, 228, .98, 1, -20), cat(306, 227, .62)]
    b += [f'<path d="M372 296 H700 L676 352 H396 Z" fill="#6f7f74" stroke="{INK}" stroke-width="2.6"/><path d="M372 296 H700" stroke="{INK}" stroke-width="5"/>', *(line(x, 296, x, 128, INK, 5) for x in (392, 680)), f'<path d="M372 130 Q536 84 700 130 Z" fill="{SOFT}" stroke="{INK}" stroke-width="2.4"/>']
    b += [line(536, 107, 536, 124, INK, 1.6), f'<path d="M526 124 h20 l4 22 h-28 Z" fill="{LAMP}" stroke="{INK}" stroke-width="1.8"/>', stool(424, 294), stool(466, 294), ferryman(548, 295, 1.0, -1, -8), sack(620, 294), sack(656, 294)]
    b += [f'<path d="M330 236 Q356 262 384 292" fill="none" stroke="{GOLD}" stroke-width="3.4"/>', *(f'<path d="M{x} {y} q9 -6 18 0 t18 0" fill="none" stroke="#fff" stroke-width="2"/>' for x, y in ((60, 366), (210, 330), (330, 378), (560, 380), (650, 372)))]
    b += [fog(-60, 330, 420, 90, .55)]
    save('1-ferry.svg', 720, 400, b, 'A ferry with a roof lies at the landing stage; a broad man in a yellow hat has put out two stools and two sacks, and two children and a black cat stand before him')

    # ---- 2: the rule
    b = ['<rect width="720" height="412" fill="#faf8f3"/>']
    spots = {k: 66 + 92 * k for k in range(4)}
    for i, n in enumerate(NOONS):
        y = 20 + 47 * i
        b += [noon(60, y, n, 132, 39, LIGHT if X(n) == 2 else PAPER), arrow(200, y + 19.5, 482, spots[X(n)] + (i - 3.5) * 2.2, VIOLET if X(n) == 2 else GREY, 2.6 if X(n) == 2 else 1.8, 10)]
    b += [line(514, 40, 514, 370, INK, 2.4)]
    for k, y in spots.items():
        b += [f'<circle cx="514" cy="{y}" r="21" fill="{LIGHT if k == 2 else PAPER}" stroke="{VIOLET if k == 2 else INK}" stroke-width="{3 if k == 2 else 2}"/>', text(514, y + 8, k, 24), text(560, y + 7, f'{[1, 3, 3, 1][k]}/8', 21, VIOLET if k == 2 else INK, 'start')]
    b += [text(340, 24, 'X', 26, INK, 'middle', 'font-style="italic"')]
    save('1-rule.svg', 720, 412, b, 'Eight slips for the eight noons, and an arrow from each slip to one of the numbers nought to three; three arrows end at two')

    # ---- 3: the flag
    b = ['<rect width="720" height="350" fill="#faf8f3"/>']
    for x, odd, c in ((26, 1, '#2f2f33'), (380, 0, '#fff')):
        b += [f'<rect x="{x}" y="96" width="314" height="236" rx="14" fill="{"#dcd9e2" if odd else "#fff"}" stroke="{INK}" stroke-width="2.6"/>', line(x + 142, 14, x + 142, 92, INK, 4), f'<path d="M{x+144} 18 H{x+206} L{x+194} 36 L{x+206} 54 H{x+144} Z" fill="{c}" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>']
        for i, n in enumerate(m for m in NOONS if X(m) % 2 == odd):
            b += [noon(x + 18, 110 + 54 * i, n, 150, 44), text(x + 232, 141 + 54 * i, X(n), 26, RED if odd else INK)]
    b += [f'<path d="M282 128 q22 0 22 27 v81 q0 27 -22 27" fill="none" stroke="{RED}" stroke-width="2.4"/>', line(284, 294, 306, 294, RED, 2.4), text(320, 222, '?', 30, RED)]
    save('1-flag.svg', 720, 350, b, 'Left the black flag with four noons, three with the number one and one with the number three; right the white flag with the noons nought, two, two and two')

    # ---- the still picture of the play
    b = ['<rect width="640" height="270" fill="#faf8f3"/>']
    for i, n in enumerate(NOONS):
        on = Y(n) > 6
        b += [noon(22 + 152 * (i % 4), 84 + 88 * (i // 4), n, 140, 70, LIGHT if on else PAPER, VIOLET if on else INK)]
    b += [text(320, 54, '&gt; 6', 30, VIOLET), sack(268, 62, .9)]
    save('play-still.svg', 640, 270, b, 'Eight slips with the guests of the noon ferry; the two that are heavier than six sacks are violet')
