"""The pictures of A2 1.6. A brass plate has two rows and three columns."""
from math import cos, radians, sin

from kit import GREEN, INK, PAPER, RED, SKIN, WOOD, line, person, save, text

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


def dial(x, y, r, a=0.0, dim=False):
    """A dial of Number Eight; its hand stands at the angle a, measured from the top."""
    face, rim, ink = ('#4a4844', '#4f463a', '#6a675f') if dim else (CREAM, '#8a6a2a', INK)
    t = radians(a-90)
    g = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{face}" stroke="{rim}" stroke-width="{r*.13:.1f}"/>'
    g += ''.join(line(x+r*.7*cos(radians(k)), y+r*.7*sin(radians(k)), x+r*.82*cos(radians(k)), y+r*.82*sin(radians(k)), ink, 1.3) for k in range(0, 360, 30))
    return g + line(x-r*.18*cos(t), y-r*.18*sin(t), x+r*.62*cos(t), y+r*.62*sin(t), ink if dim else '#9a6b10', r*.08) + f'<circle cx="{x}" cy="{y}" r="{r*.09:.1f}" fill="{ink}"/>'


METAL = '#d9b45a'


def num(v):
    return f'−{-v}' if v < 0 else str(v)


def plate(x, y, w, m, hot=(), rim=INK, faint=False):
    """A brass plate with its upper left corner at (x, y); m has six numbers, and the places in hot are light."""
    h, u, v = w*.62, w*.3, w*.27
    g = f'<rect x="{x}" y="{y}" width="{w}" height="{h:.1f}" rx="{w*.05:.1f}" fill="{METAL}" stroke="{rim}" stroke-width="{max(1.5, w*.018):.1f}"/>'
    for k, a in enumerate(m):
        cx, cy = x+w/2+(k % 3-1)*u, y+h/2+(k//3-.5)*v
        if k in hot: g += f'<rect x="{cx-u*.44:.1f}" y="{cy-v*.44:.1f}" width="{u*.88:.1f}" height="{v*.88:.1f}" rx="3" fill="#fffdf6"/>'
        g += text(round(cx, 1), round(cy+w*.055, 1), num(a), round(w*.165), INK if a or not faint else '#9c7d35')
    return g


def lever(x, y, on=False, s=1.0):
    """A lever on its base; (x, y) is the middle of the base."""
    t = radians(-50 if on else -100); a, b = x+58*s*cos(t), y-8*s+58*s*sin(t)
    return line(x, y-8*s, a, b, '#a7adb3', 7*s) + f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{9*s:.1f}" fill="{RED if on else WOOD}" stroke="{INK}" stroke-width="1.5"/><rect x="{x-15*s:.1f}" y="{y-12*s:.1f}" width="{30*s:.1f}" height="{14*s:.1f}" rx="3" fill="#5c6169" stroke="{INK}" stroke-width="1.5"/>'


def stand():
    W, H = 780, 460
    b = [dark(W, H, [(390, 230, 330)], 's')]
    b += [f'<rect x="272" y="14" width="236" height="406" rx="8" fill="#5c6169" stroke="{INK}" stroke-width="3"/><rect x="286" y="28" width="208" height="180" rx="5" fill="#7b828b"/><rect x="286" y="312" width="208" height="96" rx="5" fill="#7b828b"/>']
    for y, a, v in ((73, 60, 2), (163, -30, -1)):
        b += [dial(344, y, 38, a), text(438, y+14, num(v), 42, '#fffdf6')]
    b += [f'<rect x="282" y="214" width="216" height="92" fill="{NIGHT}"/>', plate(318, 216, 143, (1, 2, 0, 0, -1, 3), (1, 4))]
    b += [lever(328+60*k, 398, k == 1, .85) for k in range(3)]
    b += [person('oliver', 210, 440, 1.35, 1, 16), person('alice', 572, 440, 1.35, -1, 40), lamp(520, 440, 1.2), forsolk(690, 440, 1.25, -1)]
    b += [plate(16, 330, 116, (0, 1, 1, 2, 1, -1)), plate(28, 366, 116, (1, 0, 0, 4, 0, 5))]
    save('6-stand.svg', W, H, b, 'An iron frame with three levers below, a brass plate in the middle and two dials above. The second lever is pushed, and the dials show 2 and minus 1')


R1, R2 = (1, 1, 1, 0, 0, 0), (0, 0, 0, 1, 1, 1)
COL = [tuple(int(k % 3 == j) for k in range(6)) for j in range(3)]
ALL = (1,)*6
hot = lambda m: [k for k, a in enumerate(m) if a]  # noqa: E731


def five():
    W, H = 780, 350
    b = [f'<rect width="{W}" height="{H}" fill="#efe6d2"/>']
    for k, (m, s) in enumerate(((R1, '+'), (R2, '='), (ALL, ''))):
        b += [plate(20+160*k, 24, 122, m, hot(m), faint=True), text(161+160*k, 72, s, 34)]
    for k, (m, s) in enumerate(((COL[0], '+'), (COL[1], '+'), (COL[2], '='), (ALL, ''))):
        b += [plate(20+160*k, 134, 122, m, hot(m), faint=True), text(161+160*k, 182, s, 34)]
    b += [line(20, 232, 760, 232, '#b9ab8a', 2), plate(20, 252, 122, (1, 0, 0, 0, 0, 0), [0], faint=True)]
    b += [line(14, 246, 148, 334, RED, 7), line(148, 246, 14, 334, RED, 7)]
    b += [forsolk(690, 336, .98, -1, 10), *[plate(214+90*k, 272, 76, m, hot(m), faint=True) for k, m in enumerate((R1, R2, *COL))]]
    save('6-five.svg', W, H, b, 'The upper row and the lower row make the full plate. The three columns make the full plate too. The plate with a single 1 in the corner is crossed out')


def six():
    W, H = 780, 420
    b = [f'<rect width="{W}" height="{H}" fill="#efe6d2"/>']
    b += [lever(213+228*j, 78, False, .95) for j in range(3)]
    for k, c in enumerate((1, 2, 0, 0, -1, 3)):
        x, y = 122+228*(k % 3), 100+160*(k//3)
        b += [plate(x, y, 182, [int(i == k) for i in range(6)], [k], RED if c else INK, True), text(x+91, y+144, f'{num(c)} ×', 28, RED if c else '#7d745f')]
    b += [dial(56, 156, 40, 60), dial(56, 316, 40, -30)]
    save('6-six.svg', W, H, b, 'Six plates in two rows and three columns. Each has a single 1. The levers stand above the columns and the dials beside the rows. Below the plates: 1, 2, 0, 0, minus 1 and 3 times')


def box():
    W, H = 780, 330
    b = [f'<rect width="{W}" height="{H}" fill="#efe6d2"/>']
    for k, (v, a, c) in enumerate(((2, 1, 0), (5, 0, 1), (6, 1, 1))):
        x = 20+255*k; cx, cy = x+115, 138
        b += [f'<rect x="{x}" y="14" width="230" height="296" rx="8" fill="#5f5a4e" stroke="{INK}" stroke-width="3"/>', *[f'<circle cx="{x+p}" cy="{q}" r="5" fill="#b9bec4" stroke="{INK}"/>' for p in (13, 217) for q in (27, 297)]]
        b += [f'<path d="M{x+18} 154 V{cy} A97 97 0 0 1 {x+212} {cy} V154 Z" fill="{CREAM}" stroke="{INK}" stroke-width="2"/>']
        for n in range(9):
            t = radians(180-22.5*n); b += [text(round(cx+80*cos(t), 1), round(cy-80*sin(t)+7, 1), n, 20)]
        t = radians(180-22.5*v); b += [line(cx, cy, cx+60*cos(t), cy-60*sin(t), RED, 6), f'<circle cx="{cx}" cy="{cy}" r="8" fill="{INK}"/>']
        if k == 2:
            t = radians(180-22.5*6.45); b += [f'<circle cx="{cx+52*cos(t):.1f}" cy="{cy-52*sin(t):.1f}" r="7.5" fill="#4b5563" stroke="{INK}" stroke-width="2"/>']
        b += [text(cx, 206, v, 42, '#fffdf6'), lever(x+76, 296, a), lever(x+150, 296, c)]
    save('6-box.svg', W, H, b, 'The closed box three times. The first lever gives 2, the second lever gives 5, and both levers give 6, where the hand runs into a nail')


def still():
    W, H = 420, 250
    b = [f'<rect width="{W}" height="{H}" fill="{NIGHT}"/>', plate(112, 16, 196, (1, 2, 1, 0, 1, 0))]
    b += [plate(12+80*k, 172, 76, m, hot(m), faint=True) for k, m in enumerate((R1, R2, *COL))]
    save('play-still.svg', W, H, b, 'A brass plate, and below it Forsolk\'s five plates: two full rows and three full columns')


stand()
five()
six()
box()
still()
