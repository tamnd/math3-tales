"""The pictures of P1 3.2: the rehearsal with sacks, two lists with one table, the soup in three ways, and the play."""
from kit import GOLD, INK, PAPER, RED, SOFT, WOOD, cat, line, person, save, text
from sums import CAT, NOONS, ONE, TWO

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


def ticket(x, y, n, c=GREY, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-22 -14 H22 V-5 A5 5 0 0 0 22 5 V14 H-22 V5 A5 5 0 0 0 -22 -5 Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/>{text(0, 8, n, 22, "#fff")}</g>'


def bowl(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cy="-10" rx="16" ry="4.5" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/><path d="M-16 -10 C-15 5 15 5 16 -10 C10 -5 -10 -5 -16 -10 Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/></g>'


if __name__ == '__main__':
    # ---- 1: the rehearsal
    b = ['<rect width="720" height="380" fill="#e4e7e8"/>', f'<rect y="290" width="720" height="90" fill="{WATER}"/>', fog(60, 40, 620, 190, .85)]
    b += [f'<path d="M150 284 H700 L670 346 H182 Z" fill="#6f7f74" stroke="{INK}" stroke-width="2.6"/><path d="M150 284 H700" stroke="{INK}" stroke-width="5"/>', *(line(x, 284, x, 92, INK, 5) for x in (172, 678)), f'<path d="M150 94 Q425 34 700 94 Z" fill="{SOFT}" stroke="{INK}" stroke-width="2.4"/>']
    b += [stool(520, 282, 1.25), stool(604, 282, 1.25), sack(520, 246, 1.35), sack(604, 246, 1.35)]
    b += [f'<g transform="translate(604 194) rotate(-7)"><path d="M-15 2 V-13 Q0 -20 15 -13 V2 Z" fill="#54463a" stroke="{INK}" stroke-width="1.6"/><path d="M-25 2 H25" stroke="{INK}" stroke-width="5" stroke-linecap="round"/></g>']
    b += [ferryman(390, 283, 1.12, 1, -20), f'<circle cx="322" cy="262" r="20" fill="{GREY}" stroke="{INK}" stroke-width="2"/><circle cx="322" cy="262" r="6" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>', ticket(462, 150, 2, GREY, 1.25)]
    b += [f'<rect x="0" y="262" width="128" height="18" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><rect x="92" y="280" width="13" height="76" fill="#8d6d45" stroke="{INK}" stroke-width="1.6"/>', person('oliver', 40, 262, .92, 1, 10), person('alice', 90, 262, .92, 1, 24), cat(238, 283, .7)]
    b += [*(f'<path d="M{x} {y} q9 -6 18 0 t18 0" fill="none" stroke="#fff" stroke-width="2"/>' for x, y in ((130, 366), (300, 364), (560, 368))), fog(-80, 300, 380, 80, .5)]
    save('2-sacks.svg', 720, 380, b, 'On the ferry two sacks of sand sit on two stools, one of them wears a hat; the ferryman in the yellow hat holds up a grey ticket with the number two')

    # ---- 2: two lists, one table
    b = ['<rect width="720" height="372" fill="#faf8f3"/>']
    for k in range(4):
        y, slips = 50 + 88 * k, [n for n in NOONS if len(n) == k]
        for i, n in enumerate(slips):
            x = 296 - 86 * len(slips) + 86 * i
            b += [f'<rect x="{x}" y="{y-23}" width="78" height="46" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>']
            b += [line(x + 28, y, x + 50, y, GREY, 2.4)] if not n else [guest(p, x + 78 * (j + 1) / (len(n) + 1), y, .86) for j, p in enumerate(n)]
            b += [f'<rect x="{424+58*i}" y="{y-29}" width="44" height="58" rx="5" fill="#ece5f8" stroke="{VIOLET}" stroke-width="2"/>', text(446 + 58 * i, y + 9, k, 26, VIOLET)]
        b += [line(302, y, 326, y, GREY, 2.4), line(394, y, 418, y, VIOLET, 2.4), f'<circle cx="360" cy="{y}" r="32" fill="{SOFT}" stroke="{INK}" stroke-width="2.4"/>', text(360, y + 7, f'{[1, 3, 3, 1][k]}/8', 21)]
    b += [text(640, 58, '6.00', 20, VIOLET), text(100, 58, '12.00', 20)]
    save('2-table.svg', 720, 372, b, 'Left the eight noons in four rows, right the eight cards of the baker in four rows; in the middle both rows have the weights one, three, three and one eighth')

    # ---- 3: the soup in three ways
    b = ['<rect width="720" height="360" fill="#faf8f3"/>']
    for m, law in enumerate((ONE, TWO, CAT)):
        x0, base = 22 + 236 * m, 316
        b += [f'<rect x="{x0-10}" y="12" width="222" height="336" rx="10" fill="#fff" stroke="{INK}" stroke-width="1.6"/>']
        b += [ticket(x0 + 101, 42, 'x 2', GREY, 1.1)] if m == 0 else [ticket(x0 + 72, 42, 'x', GREY, 1.1), ticket(x0 + 130, 42, 'y', VIOLET, 1.1)] if m == 1 else [ticket(x0 + 64, 42, 'x', GREY, 1.1), cat(x0 + 136, 62, .56)]
        for k in range(7):
            p = float(law.get(k, 0)) * 64
            x = x0 + 4 + 28 * k
            if p:
                b += [f'<rect x="{x}" y="{base-3*p:.1f}" width="22" height="{3*p:.1f}" fill="{"#e9a27f" if k > 3 else LIGHT}" stroke="{RED if k > 3 else VIOLET}" stroke-width="1.8"/>', text(x + 11, base - 3 * p - 6, round(p), 16, RED if k > 3 else VIOLET)]
            b += [text(x + 11, base + 20, k, 17)]
        b += [line(x0, base, x0 + 202, base, INK, 2.2), f'<path d="M{x0+113} {base+4} V80" stroke="{INK}" stroke-width="2" stroke-dasharray="6 5"/>']
    save('2-soup.svg', 720, 360, b, 'Three pictures with bars over the numbers nought to six; with one ticket only even numbers, with two tickets a hill, with the cat a single bar over three')

    # ---- the still picture of the play
    b = ['<rect width="640" height="280" fill="#faf8f3"/>', f'<path d="M44 246 C38 150 56 74 118 66 C178 72 200 150 196 246 Q170 232 148 246 Q120 232 96 246 Q70 232 44 246 Z" fill="{LIGHT}" stroke="{VIOLET}" stroke-width="2.6"/><path d="M92 92 C84 140 86 190 90 236 M146 90 C156 140 156 190 150 236" fill="none" stroke="{VIOLET}" stroke-width="1.8"/>', text(119, 174, '?', 54, VIOLET)]
    for k, n in enumerate((0, 1, 2, 4, 2, 1, 0)):
        b += [text(278 + 52 * k, 262, k, 22), *(bowl(278 + 52 * k, 232 - 36 * i, 1.1) for i in range(n))]
    b += [line(250, 238, 618, 238, INK, 2.4)]
    save('play-still.svg', 640, 280, b, 'Something is covered with a violet cloth and a question mark; beside it bowls stand in heaps over the numbers one to five')
