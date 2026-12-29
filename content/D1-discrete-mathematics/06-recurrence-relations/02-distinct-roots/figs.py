"""The pictures of D1 6.2: the last stone in two colours, the hopping counts, and the two clerks back to back."""
from itertools import product

from kit import BLUE, GOLD, INK, PAPER, RED, SKIN, cat, line, person, save, text

GREY, SLATE, REDSTONE = '#c9c3b4', '#8f9ba6', '#c4553b'
WALL, FLOOR, GRASS, WOODEN = '#efe4cc', '#d9b98a', '#b9cc9c', '#8a5a2b'


def stone(x, y, w, h, c, extra=''):
    """One stone seen from above; (x, y) is its upper left corner."""
    return f'<rect x="{x+1.5:.1f}" y="{y+1.5:.1f}" width="{w-3:.1f}" height="{h-3:.1f}" rx="5" fill="{c}" stroke="{INK}" stroke-width="1.6" {extra}/>'


def path(p, x, y, u, h):
    """A pattern: 1 is short, 2 is long and grey, 3 is long and red."""
    g, at = '', 0
    for k in p:
        w = min(k, 2)
        g += stone(x+at*u, y, w*u, h, {1: GREY, 2: SLATE, 3: REDSTONE}[k])
        at += w
    return g


def paths(n):
    return [p for k in range(n+1) for p in product((1, 2, 3), repeat=k) if sum(min(x, 2) for x in p) == n]


def sitting(kind, x, y, s=1.0, look=1):
    """The row clerk (R, broad) or the column clerk (C, tall) on a chair at a table with a long sheet."""
    c = {'R': '#6b5b4a', 'C': '#4a6a78'}[kind]
    h = {'R': 0, 'C': -12}[kind]
    w = {'R': 20, 'C': 14}[kind]
    g = f'<path d="M-24 0 V-44 H20 M20 0 V-44 M-24 -44 V-104" stroke="{WOODEN}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    g += '<path d="M4 -46 H32 V-6 H42" fill="none" stroke="#3b3a36" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M{-w*.8:.0f} {-98+h} H{w*.8:.0f} L{w} -46 H-{w} Z" fill="{c}" stroke="{c}" stroke-width="8" stroke-linejoin="round"/>'
    g += f'<path d="M4 {-90+h} L46 -74" stroke="{PAPER}" stroke-width="12" stroke-linecap="round"/><path d="M4 {-90+h} L46 -74" stroke="{c}" stroke-width="9" stroke-linecap="round"/><circle cx="48" cy="-73" r="5" fill="{SKIN}"/><path d="M48 -74 l9 -18" stroke="{INK}" stroke-width="2.4"/>'
    t = -118+h
    g += f'<circle cx="0" cy="{t}" r="15" fill="{SKIN}"/>'
    g += {'R': f'<path d="M-15 {t+4} C-20 {t-14} -8 {t-18} -3 {t-16} C-8 {t-6} -8 {t} -15 {t+4} Z" fill="#8d8a86"/><path d="M6 {t+7} q8 -4 14 2 q-8 3 -14 -2" fill="#8d8a86"/>',
          'C': f'<path d="M-15 {t+5} C-20 {t-18} 10 {t-24} 15 {t-5} C4 {t-8} -6 {t-8} -15 {t+5} Z" fill="#8d4a2a"/><circle cx="-11" cy="{t-13}" r="8" fill="#8d4a2a"/>'}[kind]
    g += f'<circle cx="5" cy="{t-1}" r="1.7" fill="{INK}"/><circle cx="11" cy="{t-1}" r="1.7" fill="{INK}"/>'
    if kind == 'C': g += f'<path d="M4 {t+6} q4 3 7 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
    g += f'<path d="M38 -66 H150" stroke="{WOODEN}" stroke-width="8" stroke-linecap="round"/><path d="M58 -62 V0 M138 -62 V0" stroke="{WOODEN}" stroke-width="6"/>'
    g += f'<path d="M58 -71 H132 L132 -8 q10 8 20 0 L152 -71" fill="#fff" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
    g += ''.join(f'<path d="M136 {-62+i*8} H148" stroke="#8a8578" stroke-width="1.6"/>' for i in range(7))
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def clerk(x, y, s=1.0, look=1):
    """The clerk who signs for the mayor, with a form."""
    return person(('edmund', dict(h=128, coat='#2b2a2e', hair='#b9a27a')), x, y, s, look, -10) + f'<g transform="translate({x} {y}) scale({s*look} {s})"><rect x="0" y="-84" width="13" height="66" fill="#2b2a2e"/><path d="M-13 -86 L12 -34" stroke="{GOLD}" stroke-width="4"/><rect x="38" y="-98" width="26" height="34" rx="2" fill="#fff" stroke="{INK}" stroke-width="1.3" transform="rotate(8 50 -80)"/><path d="M43 -86 H59 M43 -79 H59" stroke="{INK}" stroke-width="1.4"/></g>'


if __name__ == '__main__':
    # ---- 1: all paths of four steps by the last stone
    U, H, b = 48, 40, []
    groups = [[p for p in paths(4) if p[-1] == k] for k in (1, 2, 3)]
    assert [len(g) for g in groups] == [5, 3, 3]
    for i, g in enumerate(groups):
        x = 16+i*260
        b += [f'<rect x="{x}" y="14" width="246" height="342" rx="12" fill="{GRASS}" opacity=".45"/>']
        b += [path(p, x+27, 34+r*56, U, H) for r, p in enumerate(g)]
        b += [text(x+123, 340, len(g), 32)]
    save('2-last.svg', 800, 370, b, 'Eleven paths of four steps in three groups. Five end in a short stone, three end in a long grey stone, and three end in a long red stone')

    # ---- 2: the counts hop over and under the smooth line
    X, Y = lambda n: 80+n*142, lambda v: 366-v*28.5
    a = [1, 1, 3, 5, 11]
    b = ['<rect width="800" height="430" fill="#fffdf7"/>', line(56, 366, 760, 366, INK, 2)]
    b += [line(56, Y(v), 760, Y(v), '#e4dcc8', 1.2)+text(38, Y(v)+7, v, 19, '#6b665b') for v in (2, 4, 6, 8, 10)]
    pts = ' '.join(f'{X(i/20):.1f},{Y(2**(i/20+1)/3):.1f}' for i in range(0, 85))
    b += [f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="4"/>']
    for n, v in enumerate(a):
        up = v > 2**(n+1)/3
        b += [line(X(n), Y(2**(n+1)/3), X(n), Y(v), RED, 5), f'<circle cx="{X(n)}" cy="{Y(v):.1f}" r="10" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>']
        b += [text(X(n)-26 if up else X(n)+30, Y(v)-10 if up else Y(v)+20, v, 28), text(X(n), 396, n, 22, '#6b665b')]
    b += [text(420, 422, 'n', 20, '#6b665b', extra='font-style="italic"')]
    save('2-hop.svg', 800, 430, b, 'A smooth blue line that doubles with each step. The counts 1, 1, 3, 5 and 11 lie in turn a little over the line and a little under it')

    # ---- 3: the two clerks
    b = [f'<rect width="800" height="400" fill="{WALL}"/><rect y="318" width="800" height="82" fill="{FLOOR}"/>']
    b += [f'<circle cx="400" cy="66" r="38" fill="#fff" stroke="{INK}" stroke-width="4"/>', line(400, 66, 392, 46, INK, 5), line(400, 66, 400, 94, INK, 3), ''.join(f'<path d="M400 34 v7" stroke="{INK}" stroke-width="3" transform="rotate({30*i} 400 66)"/>' for i in range(12))]
    b += [f'<rect x="40" y="40" width="150" height="120" fill="#cfe3ec" stroke="{INK}" stroke-width="2.5"/>', line(115, 40, 115, 160, INK, 2), f'<rect x="610" y="40" width="150" height="120" fill="#cfe3ec" stroke="{INK}" stroke-width="2.5"/>', line(685, 40, 685, 160, INK, 2)]
    b += [sitting('R', 330, 340, 1.28, -1), sitting('C', 470, 340, 1.28, 1)]
    b += [clerk(724, 372, 1.22, -1), cat(400, 392, .9), person('edmund', 76, 376, 1.2, 1, 40)]
    save('2-clerks.svg', 800, 400, b, 'Two clerks sit back to back at two tables, each with a pen and a long sheet that hangs down. Edmund stands on the left, the clerk of the town hall on the right, and the cat sleeps between the chairs')

    # ---- the play, before it starts
    b = ['<rect width="420" height="170" fill="#fffdf7"/>']
    for i, (row, c) in enumerate((((1, 2, 4, 8, 16), BLUE), ((1, -1, 1, -1, 1), RED), ((1, 1, 3, 5, 11), INK))):
        b += [text(108+j*68, 46+i*50, str(v).replace('-', '−'), 28, c) for j, v in enumerate(row)]
    b += [text(40, 46, '? ×', 28, BLUE), text(40, 96, '? ×', 28, RED), text(40, 146, '3 ×', 28), line(20, 112, 400, 112, INK, 2)]
    save('play-still.svg', 420, 170, b, 'Two rows of numbers, 1, 2, 4, 8, 16 and 1, minus 1, 1, minus 1, 1, and under a line the row 1, 1, 3, 5, 11')
