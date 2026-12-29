"""The pictures of A2 1.4. All rods are drawn to scale."""
from math import cos, radians, sin, sqrt

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SKIN, arrow, cat, line, person, save, text

NIGHT = '#24262e'
GLOW = '#f6dd9a'
CREAM = '#f3ead6'
BRASS = '#c79a2b'


def dark(w, h, lights, ident='g'):
    """A room without windows: night everywhere, and a circle of light (x, y, radius) for each lamp."""
    g = ''.join(f'<radialGradient id="{ident}{i}" gradientUnits="userSpaceOnUse" cx="{x}" cy="{y}" r="{r}"><stop offset="0" stop-color="{GLOW}"/><stop offset=".55" stop-color="#b9a06a"/><stop offset=".82" stop-color="#5a5348"/><stop offset="1" stop-color="{NIGHT}"/></radialGradient>' for i, (x, y, r) in enumerate(lights))
    b = f'<defs>{g}</defs><rect width="{w}" height="{h}" fill="{NIGHT}"/>'
    return b + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{ident}{i})"/>' for i, (x, y, r) in enumerate(lights))


def lamp(x, y, s=1.0, lit=True):
    """The one lamp, standing on its base or held at its ring; (x, y) is the middle of the base."""
    glass = GLOW if lit else '#6b7280'
    g = f'<path d="M-12 0 H12 L9 -9 H-9 Z M-8 -36 H8 L5 -45 H-5 Z" fill="#6b4a2a" stroke="{INK}" stroke-width="1.2"/><rect x="-9" y="-36" width="18" height="27" rx="4" fill="{glass}" stroke="{INK}" stroke-width="1.4"/>'
    if lit: g += '<path d="M0 -12 C-7 -18 -2 -23 0 -31 C3 -23 7 -18 0 -12 Z" fill="#e8762c"/>'
    g += f'<path d="M-6 -45 C-9 -62 9 -62 6 -45" fill="none" stroke="{INK}" stroke-width="2"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def forsolk(x, y, s=1.0, look=1, arm=None):
    """The storekeeper: broad, a felt hat and two scarves. He stands still."""
    a = radians(-62 if arm is None else arm); ax, ay = 10+44*cos(a), -74-44*sin(a)
    g = '<path d="M-12 -18 V-3 H-5 M12 -18 V-3 H19" fill="none" stroke="#3b3a36" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
    g += '<path d="M-20 -82 H20 L29 -20 H-29 Z" fill="#7d6a4c" stroke="#7d6a4c" stroke-width="10" stroke-linejoin="round"/><path d="M6 -78 L9 -18" stroke="#fff" stroke-width="1.3" opacity=".5"/>'
    g += f'<path d="M10 -74 L{ax:.1f} {ay:.1f}" stroke="{PAPER}" stroke-width="15" stroke-linecap="round"/><path d="M10 -74 L{ax:.1f} {ay:.1f}" stroke="#7d6a4c" stroke-width="12" stroke-linecap="round"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="5.6" fill="{SKIN}"/>'
    g += f'<circle cx="0" cy="-106" r="17" fill="{SKIN}"/><path d="M7 -101 q7 -4 13 1 q-7 4 -13 -1" fill="#8d8a86"/><circle cx="5" cy="-108" r="1.8" fill="{INK}"/><circle cx="12" cy="-108" r="1.8" fill="{INK}"/><path d="M-17 -103 C-21 -112 -17 -119 -9 -119 L-9 -104 Z" fill="#8d8a86"/>'
    g += f'<path d="M-19 -90 C-8 -82 10 -82 19 -90" fill="none" stroke="{RED}" stroke-width="10" stroke-linecap="round"/><path d="M-20 -81 C-8 -73 10 -73 21 -81" fill="none" stroke="{GREEN}" stroke-width="9" stroke-linecap="round"/><path d="M-11 -78 L-15 -52" stroke="{GREEN}" stroke-width="8"/><path d="M-3 -84 L-4 -58" stroke="{RED}" stroke-width="8"/>'
    g += f'<path d="M-29 -115 C-14 -120 14 -120 29 -114" fill="none" stroke="#4a4036" stroke-width="6" stroke-linecap="round"/><path d="M-17 -117 C-18 -139 -6 -136 0 -133 C8 -138 18 -136 16 -117 Z" fill="#5a4e42" stroke="{INK}" stroke-width="1.2"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


IRON = '#8a94a0'
M = 30  # one metre on a page
NAMES = [('1', 1), ('√2', sqrt(2)), ('√3', sqrt(3)), ('√5', sqrt(5)), ('√7', sqrt(7)), ('√11', sqrt(11))]


def rod(x, y, n, c=IRON, h=9):
    return f'<rect x="{x}" y="{y-h/2}" width="{n:.1f}" height="{h}" rx="2.5" fill="{c}" stroke="{INK}" stroke-width="1.2"/>'


def page(x, y, w, h, n, hot=(), size=20):
    """A book with a list of n rods; (x, y) is its upper left corner."""
    g = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="#6b7280" stroke="{INK}" stroke-width="2"/><rect x="{x+10}" y="{y+5}" width="{w-15}" height="{h-10}" fill="#fffdf6"/>'
    for k in range(n):
        g += text(x+34, y+31+33*k, NAMES[k][0], size, RED if k in hot else INK) + rod(x+56, y+25+33*k, M*.72*NAMES[k][1], RED if k in hot else IRON)
    return g


def diagonal():
    W, H = 780, 340
    a = 230; x, y = 40, 290
    b = [f'<rect width="{W}" height="{H}" fill="#efe6d2"/>', f'<rect x="{x}" y="{y-a}" width="{a}" height="{a}" fill="#c9d0d6" stroke="{INK}" stroke-width="3"/>']
    b += [f'<circle cx="{x+20+i*(a-40)}" cy="{y-20-j*(a-40)}" r="5" fill="#6b7280"/>' for i, j in ((1, 0), (0, 1))]
    b += [f'<path d="M{x} {y} L{x+a} {y-a}" stroke="{INK}" stroke-width="15"/><path d="M{x+2} {y-2} L{x+a-2} {y-a+2}" stroke="{RED}" stroke-width="11"/>', text(x+a/2, y+32, '1', 28), text(x+a+22, y-a/2+9, '1', 28)]
    u, v, s = 350, 200, 380/.03  # the piece of the ruler from 1.39 to 1.42
    at = lambda t: u+s*(t-1.39)  # noqa: E731
    b += [line(u, v, u+392, v, INK, 4)]
    b += [line(at(1.39+.001*k), v, at(1.39+.001*k), v+(22 if k % 10 == 0 else 11), INK, 2.4 if k % 10 == 0 else 1.4) for k in range(31)]
    b += [arrow(at(t), v-h, at(t), v-5, BLUE, 3, 11) + text(at(t)+d, v-h-10, n, 25, BLUE) for t, n, h, d in ((1.4, '1.4', 42, 0), (1.41, '1.41', 42, 0), (1.414, '1.414', 88, -40))]
    b += [line(at(sqrt(2)), v-130, at(sqrt(2)), v+46, RED, 3.5), text(at(sqrt(2))+4, v+78, '√2', 32, RED)]
    save('4-diagonal.svg', W, H, b, 'A square iron plate with a red rod from corner to corner, and a piece of a ruler on which 1.4, 1.41 and 1.414 stand to the left of the root of two')


def books():
    W, H = 780, 330
    b = [page(12+128*k, 40+0*k, 122, 215, k+1, {1: (1,), 2: (2,), 4: (1, 2, 4)}.get(k, ())) for k in range(5)]
    b += [f'<circle cx="{664+16*k}" cy="150" r="4.5" fill="{INK}"/>' for k in range(3)]
    b += [f'<rect x="712" y="28" width="58" height="236" rx="5" fill="#7a3b2e" stroke="{INK}" stroke-width="2.5"/>'] + [line(712, y, 770, y, BRASS, 4) for y in (56, 236)]
    b += [f'<path d="M201 262 C220 322 500 326 572 264" fill="none" stroke="{RED}" stroke-width="3"/>', f'<path d="M329 262 C350 300 500 304 556 262" fill="none" stroke="{RED}" stroke-width="3"/>', arrow(560, 274, 575, 260, RED, 3, 12)]
    save('4-books.svg', W, H, b, 'Five books in a row, each with one rod more than the one before. Two red rods from the second and the third book stand with a third red rod in the fifth. Behind them comes one thick book')


def table():
    W, H = 780, 340
    b = [dark(W, H, [(410, 150, 330)], 't')]
    b += ['<rect x="150" y="214" width="470" height="14" fill="#6d4f30" stroke="#17181d" stroke-width="1.5"/>'] + [f'<rect x="{x}" y="228" width="14" height="100" fill="#5b4630"/>' for x in (170, 586)]
    for k in range(6):
        x, h = 196+58*k, 46+9*k
        b += [f'<rect x="{x}" y="{214-h}" width="{13+3*k}" height="{h}" fill="#8d9299" stroke="{INK}" stroke-width="1.6"/>', line(x+2, 214-h+9, x+11+3*k, 214-h+9, CREAM, 3)]
        t = 40+h*.75
        b += [f'<path d="M{x+22+3*k} 213 L{x+35+3*k} {213-t:.0f}" stroke="{INK}" stroke-width="8"/><path d="M{x+22+3*k} 212 L{x+35+3*k} {214-t:.0f}" stroke="{(RED, GOLD, BLUE, GREEN, "#8b5cf6", "#0f766e")[k]}" stroke-width="5"/>']
    b += [lamp(584, 214, 1.25), person('oliver', 118, 328, 1.15, 1, 12), person('alice', 662, 328, 1.12, -1, 20), forsolk(728, 328, 1.12, -1, -70), cat(372, 328, 1.05, '#121318')]
    save('4-table.svg', W, H, b, 'A table in the lamplight with grey books, each larger than the one before, and beside each a rod in another colour. Oliver, Alice and Forsolk stand around it, and the cat sits below')


def still():
    W, H = 420, 250
    b = [f'<rect width="{W}" height="{H}" fill="{NIGHT}"/>']
    for x, n in ((14, 2), (146, 3)):
        b += [page(x, 44, 122, 150, n, (), 21)]
    b += [arrow(276, 119, 304, 119, GLOW, 5, 15), '<rect x="318" y="30" width="84" height="180" rx="6" fill="#7a3b2e" stroke="#17181d" stroke-width="2"/>'] + [line(318, y, 402, y, BRASS, 5) for y in (58, 182)] + [text(360, 136, '?', 50, GLOW)]
    save('play-still.svg', W, H, b, 'Two books with rods, an arrow, and a thick book with a question mark')


diagonal()
books()
table()
still()
