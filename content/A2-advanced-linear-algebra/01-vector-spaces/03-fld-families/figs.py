"""The pictures of A2 1.3. All lines on the plate are computed from the recipes."""
from math import cos, factorial, pi, radians, sin

from kit import BLUE, GREEN, INK, PAPER, RED, SKIN, WOOD, cat, line, person, save, text

NIGHT = '#24262e'
GLOW = '#f6dd9a'
CREAM = '#f3ead6'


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


def jar(x, y, c, s=1.0, label='', dim=False):
    """A jar with a cork; (x, y) is the middle of its base."""
    g = f'<path d="M-15 0 C-19 -4 -19 -30 -11 -36 V-42 H11 V-36 C19 -30 19 -4 15 0 Z" fill="{c}" stroke="{INK}" stroke-width="1.5"/><rect x="-12" y="-49" width="24" height="8" rx="2" fill="{WOOD}" stroke="{INK}" stroke-width="1"/>'
    if label: g += f'<rect x="-14" y="-28" width="28" height="17" rx="2" fill="#fff" stroke="{INK}" stroke-width=".8"/>' + text(0, -14.5, label, 14)
    return f'<g transform="translate({x} {y}) scale({s})"{" opacity=\".45\"" if dim else ""}>{g}</g>'


def value(p, x):
    return sum(c*x**k for k, c in enumerate(p))


def curve(f, x0, y0, sx, sy, a, b, low, high, c, w=4, extra='', n=400):
    """The line y = f(x) for x from a to b, cut off at the heights low and high; (x0, y0) is the place of (0, 0)."""
    parts, cur, last = [], [], None
    for i in range(n+1):
        x = a+(b-a)*i/n; y = f(x); ok = low <= y <= high
        if ok != (last is not None and low <= last[1] <= high) and last is not None:
            edge = high if max(y, last[1]) > high else low; t = (edge-last[1])/(y-last[1]); cur.append((last[0]+t*(x-last[0]), edge))
            if not ok: parts.append(cur); cur = []
        if ok: cur.append((x, y))
        last = (x, y)
    parts.append(cur)
    return ''.join(f'<polyline points="{" ".join(f"{x0+sx*x:.1f},{y0-sy*y:.1f}" for x, y in p)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {extra}/>' for p in parts if len(p) > 1)


def plate(x, y, w, h, mid):
    """A glass plate; mid is the height of the middle line, measured from its top."""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#e6eef0" stroke="{INK}" stroke-width="2"/>' + line(x+4, y+mid, x+w-4, y+mid, '#8a94a0', 2)


def plates():
    W, H = 780, 330
    b = []
    for i, (p, s) in enumerate((([1], '1'), ([0, 1], '<tspan font-style="italic">x</tspan>'), ([0, 0, 0, 0, 1], '<tspan font-style="italic">x</tspan><tspan font-size="9" dy="-5">4</tspan>'))):
        x = 24+140*i
        b += [plate(x, 40, 120, 176, 150), curve(lambda t, p=p: value(p, t), x+60, 190, 42, 21, -1.35, 1.35, -1.1, 6.9, BLUE), jar(x+60, 300, '#b9b4a8', 1.35, s)]
    b += [plate(480, 40, 276, 176, 150), curve(lambda t: value([3, -1, 0, 0, 2], t), 618, 190, 96, 21, -1.35, 1.35, -1.1, 6.9, RED, 5)]
    b += [text(452, 136, '→', 34)]
    for k, c in enumerate(('3', '−1', '0', '0', '2')):
        b += [f'<rect x="{498+48*k}" y="244" width="44" height="50" rx="3" fill="{CREAM}" stroke="{INK}" stroke-width="1.4"/>', text(520+48*k, 278, c, 26, RED if c != '0' else '#9a958a')]
    save('3-plate.svg', W, H, b, 'Three glass plates with a flat line, a slope and a bowl, and a larger plate with the line of the recipe 3, minus 1, 0, 0, 2')


def shelf():
    W, H = 780, 330
    b = [dark(W, H, [(190, 165, 215)], 'r')]
    b += [f'<rect x="0" y="196" width="{W}" height="9" fill="#5b4630"/>']
    b += [jar(100+62*k, 196, '#b9b4a8' if k < 5 else '#5c5a55', 1.02, '1' if k == 0 else '<tspan font-style="italic">x</tspan>' + (f'<tspan font-size="9" dy="-5">{k}</tspan>' if k > 1 else '')) if k < 5 else jar(100+62*k, 196, ('#5c5a55', '#4a4946', '#3b3b3b', '#313237', '#2b2c33', '#282931')[k-5], 1.02).replace(INK, '#17181d').replace(WOOD, '#4a3d30') for k in range(11)]
    b += [forsolk(48, 318, 1.12, 1, -30), lamp(116, 318, 1.15), person('alice', 218, 318, 1.12, 1, 20)]
    b += [person('oliver', 560, 318, 1.12, 1, -40)]
    b += ['<g><path d="M578 262 h42 l-7 26 h-28 Z" fill="#8a6a3a" stroke="#17181d" stroke-width="2"/><path d="M582 262 C588 236 610 236 616 262" fill="none" stroke="#8a6a3a" stroke-width="3.5"/></g>']
    b += [f'<rect x="441" y="0" width="339" height="{H}" fill="{NIGHT}" opacity=".5"/>', cat(300, 318, .95, '#121318')]
    save('3-shelf.svg', W, H, b, 'A shelf with jars runs out of the light of a lamp into the dark. Oliver walks along it with a basket, and the others look after him')


ORDERS = [([-1, 1], 'x', ''), ([-2, 0, 1], 'x', '2'), ([1, -3, 0, 1], 'x', '3'), ([4, 0, -5, 0, 1], 'x', '4')]


def zeros(p, a=-3.0, b=3.0, n=6001):
    out = []
    for i in range(n):
        s, t = a+(b-a)*i/n, a+(b-a)*(i+1)/n
        if value(p, s)*value(p, t) < 0: out.append((s+t)/2)
        elif value(p, s) == 0: out.append(s)
    return out


def crossings():
    W, H = 780, 250
    b = []
    for i, (p, s, e) in enumerate(ORDERS):
        x = 18+190*i; z = zeros(p); assert len(z) == i+1
        b += [plate(x, 14, 174, 180, 90), curve(lambda t, p=p: value(p, t), x+87, 104, 33, 17, -2.55, 2.55, -5, 5, BLUE)]
        b += [f'<circle cx="{x+87+33*t:.1f}" cy="104" r="6.5" fill="{RED}" stroke="#fff" stroke-width="1.5"/>' for t in z]
        b += [text(x+87, 230, f'<tspan font-style="italic">{s}</tspan>' + (f'<tspan font-size="17" dy="-9">{e}</tspan>' if e else ''), 27)]
    save('3-crossings.svg', W, H, b, 'Four plates. The lines cross the middle line once, twice, three times and four times')


def river():
    W, H = 780, 330
    x0, y0, sx, sy = 40, 165, 50, 52
    b = [f'<rect width="{W}" height="{H}" fill="#efe6d2"/>', curve(sin, x0, y0, sx, sy, -.7, 15, -2, 2, '#9cc0dc', 26), line(6, y0, W-6, y0, '#6b7280', 5)]
    for n, c, lx, ly, e in ((1, '#6d4aa0', 134, 40, ''), (3, GREEN, 226, 306, '3'), (9, '#b0561c', 338, 40, '9'), (17, RED, 486, 40, '17')):
        p = [0 if k % 2 == 0 else (-1)**(k//2)/factorial(k) for k in range(n+1)]
        b += [curve(lambda t, p=p: value(p, t), x0, y0, sx, sy, -.7, 15, -2.75, 2.75, c, 4, n=1500), text(lx, ly, '<tspan font-style="italic">x</tspan>' + (f'<tspan font-size="17" dy="-9">{e}</tspan>' if e else ''), 27, c)]
    b += [f'<circle cx="{x0+sx*pi*k:.1f}" cy="{y0}" r="6" fill="#fff" stroke="{INK}" stroke-width="2"/>' for k in range(1, 5)]
    save('3-river.svg', W, H, b, 'A river winds about a straight pipe. Four lines follow it from the left, each one further than the one before, and all of them leave the picture')


def still():
    W, H = 420, 250
    b = [f'<rect width="{W}" height="{H}" fill="{NIGHT}"/>', plate(20, 18, 380, 214, 107), curve(lambda t: value([1, -3, 0, 1], t), 210, 125, 72, 20, -2.55, 2.55, -5, 5, '#6b7280', 5, 'stroke-dasharray="2 12"'), curve(lambda t: t+1, 210, 125, 72, 20, -2.55, 2.55, -5, 5, RED, 6)]
    save('play-still.svg', W, H, b, 'A plate with a dotted curve and a straight line that does not fit it yet')


plates()
shelf()
crossings()
river()
still()
