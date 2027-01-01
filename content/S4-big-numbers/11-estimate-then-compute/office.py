"""The things of Eleanor's newspaper office in S4 chapter 11: paper, a front page, the calculating machine, the plan of chairs,
bundles of newspapers, written sums.

(x, y) is the upper left corner if nothing else is said. A function whose first parameter is s draws on that Sheet, and the others return SVG for s.add(...).
"""
import kit
from landing import CREAM, DARK, GOLD, INK, RUST, WOOD
from lighthouse import guest

SHADE, LINES, BLUE, YELLOW, GREEN = '#0000001c', '#b9b4a6', '#2f78b7', '#eebb2d', '#4d7c5a'


def sheet(s, x, y, w, h, fill='#fffdf7', turn=0):
    """One sheet of paper with a small shadow."""
    t = f'transform="rotate({turn} {x + w / 2:.1f} {y + h / 2:.1f})"'
    s.add(f'<g {t}><rect x="{x + 4}" y="{y + 5}" width="{w}" height="{h}" fill="{SHADE}"/>'
          f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{fill}" stroke="{INK}" stroke-width="1.8"/></g>')


def letters(s, x, y, w, n, step=9, colour=LINES, width=3):
    """n grey lines that stand for small print; the last one is short."""
    s.path(''.join(f'M{x} {y + i * step} h{w if i < n - 1 else w * .6:.0f} ' for i in range(n)), stroke=colour, width=width)


def serious(who, x, y, k=1.0, look=1, arm=None, mouth='o'):
    """Alice or Oliver without the smile. mouth: 'o' is surprise, '-' is thinking."""
    hy = 17 - dict(oliver=118, alice=104)[who]
    m = (f'<ellipse cx="8" cy="{hy + 8}" rx="2.6" ry="3.4" fill="{INK}"/>'
          if mouth == 'o' else f'<path d="M4.5 {hy + 8} h6.5" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>')
    return (kit.person(who, x, y, k, look, arm) + f'<g transform="translate({x} {y}) scale({k * look} {k})">'
          f'<ellipse cx="7.5" cy="{hy + 8}" rx="5" ry="3.6" fill="{kit.SKIN}"/>{m}</g>')


def cat(x, y, k=1.0, look=1):
    return kit.cat(x, y, k, '#26241f', look)


def desk(s, x, y, w, h=70):
    """A desk from the side; its top is at y and its feet are at y + h."""
    for a in (x + 14, x + w - 28):
        s.rect(a, y + 6, 14, h - 6, DARK)
    s.rect(x, y, w, 14, WOOD, DARK, 2, r=3)


def grid(s, x, y, rows, p=26, lead=40, size=36, colours=None, bold=True):
    """Written figures: each sign of each row in its own column. (x, y) is the middle of the first sign and the line on which the first row stands.
    colours: {(row, column): colour}."""
    for i, row in enumerate(rows):
        for j, sign in enumerate(row):
            if sign != ' ':
                s.text(x + j * p, y + i * lead, sign, (colours or {}).get((i, j), INK), size=size, bold=bold)


def chairs(s, x, y, rows, columns, a=12, colour='#8a6238'):
    """The plan of a hall: rows x columns small squares, a apart. One subpath for each row, and its dashes are the chairs."""
    b = a * .7
    d = ''.join(f'M{x + (a - b) / 2:.1f} {y + a * (i + .5):.1f}h{columns * a - (a - b) - .05:.2f}' for i in range(rows))
    s.path(d, stroke=colour, width=f'{b:.1f}', extra=f'stroke-dasharray="{b:.2f} {a - b:.2f}"')


def rug(s, x, y, rows, columns, a=12, colour=BLUE, opacity=.42, fringe=True):
    """A sheet of coloured paper as a rug over the plan, rows x columns chairs large. One sees the chairs through it."""
    w, h = columns * a, rows * a
    if fringe:
        s.path(''.join(f'M{x - 8} {y + a * (i + .5):.1f}h8M{x + w} {y + a * (i + .5):.1f}h8' for i in range(rows)), stroke=colour, width=2)
    s.rect(x, y, w, h, colour, colour, 4, opacity=opacity)


def machine(x, y, k=1.0, shows='', dead=None, size=40):
    """The calculating machine, 236 x 210 times k: a window, ten round keys and a crank. (x, y) is the middle of its base. dead: a key that stays down."""
    g = f'<path d="M-112 0 L-98 -150 Q-96 -166 -80 -166 H80 Q96 -166 98 -150 L112 0 Z" fill="#5f8f86" stroke="{INK}" stroke-width="3"/>'
    g += f'<rect x="-84" y="-152" width="168" height="52" rx="6" fill="#fffdf0" stroke="{INK}" stroke-width="3"/>'
    g += f'<text x="72" y="-112" text-anchor="end" font-size="{size}" font-weight="700" fill="{INK}">{shows}</text>'
    for n in range(10):
        row, column = divmod(n, 5)
        u, v = -76 + 38 * column, -72 + 40 * row
        down = n == dead
        if not down:
            g += f'<circle cx="{u}" cy="{v + 4}" r="16" fill="#33524c"/>'
        g += f'<circle cx="{u}" cy="{v + (4 if down else 0)}" r="15" fill="{"#d8b48a" if down else CREAM}" stroke="{INK}" stroke-width="{2}"/>'
        g += f'<text x="{u}" y="{v + (4 if down else 0) + 8}" text-anchor="middle" font-size="22" font-weight="700" fill="{INK}">{n}</text>'
    g += (f'<path d="M104 -84 h22 v-46" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
          f'<circle cx="126" cy="-138" r="11" fill="{RUST}" stroke="{INK}" stroke-width="2.4"/>')
    return f'<g transform="translate({x} {y}) scale({k})" font-family="Helvetica, Arial, sans-serif">{g}</g>'


def bundle(x, y, k=1.0, number='100'):
    """A hundred newspapers in a band, 92 x 34 times k. (x, y) is the middle of its base."""
    g = (f'<rect x="-45" y="-32" width="90" height="31" rx="3" fill="#f4efe2" stroke="{INK}" stroke-width="2"/>'
          f'<path d="M-44 -24 H44 M-44 -16 H44 M-44 -8 H44" stroke="{LINES}" stroke-width="1.6"/>')
    g += f'<rect x="-24" y="-33" width="48" height="33" fill="#fff" stroke="{RUST}" stroke-width="2.4"/>'
    if number:
        g += f'<text y="-9" text-anchor="middle" font-size="21" font-weight="700" fill="{INK}" font-family="Helvetica, Arial, sans-serif">{number}</text>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k})">{g}</g>'


def loose(x, y, n, k=1.0, step=3.2, line=INK):
    """n single newspapers on a pile, each one a line. (x, y) is the middle of the base."""
    g = (''.join(f'<rect x="{-44 + (i * 7) % 5 - 2}" y="{-(i + 1) * step:.1f}" width="88" height="{step:.1f}" fill="#fffdf7"'
          f' stroke="{line}" stroke-width=".9"/>' for i in range(n)))
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k})">{g}</g>'


def bag(x, y, k=1.0, full=False, colour='#a8793f'):
    """A shoulder bag for newspapers; (x, y) is the middle of its base. full: papers look out."""
    top = (f'<rect x="-15" y="-46" width="30" height="24" fill="#fffdf7" stroke="{INK}" stroke-width="1.6"/>'
          f'<path d="M-10 -40 H10 M-10 -35 H10" stroke="{LINES}" stroke-width="2"/>' if full else '')
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})">{top}'
          f'<path d="M-20 -30 H20 L16 0 H-16 Z" fill="{colour}" stroke="{INK}" stroke-width="2"/></g>')


def coin(x, y, r=7):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{GOLD}" stroke="#8a6238" stroke-width="1.4"/>'


def small_lantern(x, y, k=1.0, on=True):
    """A lantern that one can carry, 40 x 66 times k. (x, y) is the middle of its base."""
    light = '<circle cy="-25" r="40" fill="#ffe58a" opacity=".45"/>' if on else ''
    flame = '<path d="M0 -38 Q9 -24 0 -16 Q-9 -24 0 -38 Z" fill="#f08a24"/>' if on else '<path d="M0 -26 V-16" stroke="#3b3a36" stroke-width="2"/>'
    g = (f'{light}<path d="M-9 -47 Q0 -70 9 -47" fill="none" stroke="{INK}" stroke-width="2.6"/>'
          f'<rect x="-15" y="-44" width="30" height="36" fill="{"#fff3bf" if on else "#dfe9ec"}" stroke="{INK}" stroke-width="2.4"/>{flame}')
    g += (f'<path d="M-18 -44 L-9 -52 H9 L18 -44 Z" fill="{RUST}" stroke="{INK}" stroke-width="2"/>'
          f'<rect x="-18" y="-9" width="36" height="9" rx="2" fill="{RUST}" stroke="{INK}" stroke-width="2"/>')
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k})">{g}</g>'


def eleanor(x, y, k=1.0, look=1, arm=None):
    return guest('eleanor', x, y, k, look, arm)


def big(n):
    """A number with a thin space between groups of three digits, from 10 000 on."""
    return str(n) if n < 10000 else f'{n:,}'.replace(',', '\u202f')
