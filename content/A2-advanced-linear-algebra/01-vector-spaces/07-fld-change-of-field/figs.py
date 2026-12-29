"""The pictures of A2 1.7. A front hand is blue when it points to the right and green when it points upwards; the order is red."""
from math import atan2, cos, pi, radians, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SKIN, WOOD, arrow, cat, line, person, save, text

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


def dunmirra(x, y, s=1.0, look=1, arm=None):
    """The forewoman: tall, bent a little, a leather apron with chalk in the pocket, and shut eyes."""
    g = person(('clara', dict(h=154, coat='#44566b', hair='#6a4a35', legs='#2f2c2a')), 0, 0, 1, 1, arm)
    g += '<rect x="2" y="-66" width="9" height="11" fill="none" stroke="#7a552c" stroke-width="1.3"/><rect x="5" y="-72" width="3.4" height="10" rx="1" fill="#fff" stroke="#999" stroke-width=".5"/>'
    g += f'<path d="M1 -141 H7 V-135 H1 Z M9 -141 H14 V-135 H9 Z" fill="{SKIN}"/><path d="M1.5 -138 q2.5 2.4 5 0 M9 -138 q2.4 2.4 4.6 0" fill="none" stroke="{INK}" stroke-width="1.3" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s}) rotate(5)">{g}</g>'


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


def crate(x, y, w, h, c='#a9814f'):
    """A wooden crate; (x, y) is the left end of its base."""
    n = max(2, round(h/16))
    return f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="1.5"/>' + ''.join(line(x, y-h+h*i/n, x+w, y-h+h*i/n, '#6d4f30', 1.2) for i in range(1, n)) + line(x+7, y-h, x+7, y, '#6d4f30', 1.2) + line(x+w-7, y-h, x+w-7, y, '#6d4f30', 1.2)


LIGHT = '#efe6d2'


def clerk(x, y, s=1.0, look=1, arm=-62):
    """The clerk of the upper store: thin and very upright, with glasses, a white collar and a flower."""
    a = radians(arm); ax, ay = 6+44*cos(a), -104-44*sin(a)
    g = ''.join(f'<path d="M{d} -58 V-3 H{d+7}" fill="none" stroke="#3b3a36" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>' for d in (-5, 6))
    g += '<path d="M-10 -114 H10 L12 -52 H-12 Z" fill="#7f8ea3" stroke="#7f8ea3" stroke-width="6" stroke-linejoin="round"/><path d="M-4 -118 H12 L6 -104 Z" fill="#fff"/><path d="M5 -112 L7 -84" stroke="#26365e" stroke-width="4"/>'
    g += f'<path d="M6 -104 L{ax:.1f} {ay:.1f}" stroke="{PAPER}" stroke-width="11"/><path d="M6 -104 L{ax:.1f} {ay:.1f}" stroke="#7f8ea3" stroke-width="8" stroke-linecap="round"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="5" fill="{SKIN}"/>'
    g += f'<ellipse cx="1" cy="-135" rx="13.5" ry="17" fill="{SKIN}"/><path d="M-13 -130 C-19 -150 -8 -156 2 -154 C12 -154 15 -148 13 -143 C4 -147 -4 -146 -8 -142 C-8 -136 -9 -132 -13 -130 Z" fill="#26211f"/>'
    g += f'<g fill="#fff" fill-opacity=".7" stroke="{INK}" stroke-width="1.5"><circle cx="3" cy="-136" r="4.6"/><circle cx="12" cy="-136" r="4.2"/></g><path d="M5 -125 H11" stroke="{INK}" stroke-width="1.5"/>'
    g += ''.join(f'<circle cx="{-5+4*cos(radians(72*k)):.1f}" cy="{-98+4*sin(radians(72*k)):.1f}" r="3.2" fill="#f7a8b8"/>' for k in range(5)) + f'<circle cx="-5" cy="-98" r="2.5" fill="{GOLD}"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def face(cx, cy, r, u):
    """A dial with squares of the width u."""
    g = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{CREAM}" stroke="#8a6a2a" stroke-width="7"/>'
    for k in range(-4, 5):
        if abs(k*u) < r-12:
            h = (r*r-(k*u)**2)**.5-4; c, w = ('#8d8a80', 2) if k == 0 else ('#d8cba8', 1.3)
            g += line(cx+k*u, round(cy-h, 1), cx+k*u, round(cy+h, 1), c, w) + line(round(cx-h, 1), cy+k*u, round(cx+h, 1), cy+k*u, c, w)
    return g


def two():
    W, H, u, y = 780, 420, 40, 180
    b = [f'<rect width="{W}" height="{H}" fill="{LIGHT}"/>']
    for x in (195, 585): b += [face(x, y, 165, u)]
    x = 195; R = u*13**.5; t = atan2(2, 3); q = t*.86
    b += [f'<path d="M{x+R} {y} A{R:.1f} {R:.1f} 0 0 0 {x+R*cos(q):.1f} {y-R*sin(q):.1f}" fill="none" stroke="{GOLD}" stroke-width="5" stroke-dasharray="4 9" stroke-linecap="round"/>']
    b += [line(x+u, y, x+R, y, GOLD, 5, 'stroke-dasharray="4 9"'), arrow(x, y, x+3*u, y-2*u, RED, 7, 22), arrow(x, y, x+u, y, BLUE, 9, 20)]
    x = 585
    b += [arrow(x, y, x+3*u, y-2*u, RED, 7, 22)]
    b += [arrow(x+k*u, y, x+(k+1)*u, y, BLUE, 8, 19) for k in range(3)] + [arrow(x+3*u, y-k*u, x+3*u, y-(k+1)*u, GREEN, 8, 19) for k in range(2)]
    for x in (195, 585): b += [f'<circle cx="{x}" cy="{y}" r="7" fill="{INK}"/>']
    b += [text(204, 398, '(3 + 2i) ×', 32), arrow(290, 388, 332, 388, BLUE, 9, 20)]
    b += [text(484, 398, '3 ×', 32), arrow(516, 388, 558, 388, BLUE, 9, 20), text(604, 398, '+  2 ×', 32), arrow(666, 408, 666, 366, GREEN, 9, 20)]
    save('7-dial.svg', W, H, b, 'Two dials with the same hand, 3 to the right and 2 up. On the left one front hand is stretched and turned to it. On the right 3 blue hands and 2 green hands lead to it')


def board(x, y, k, up=False, w=226):
    """A board with three dials; the hand of dial k is one long, and the others stand at nought."""
    g = f'<rect x="{x}" y="{y}" width="{w}" height="84" rx="7" fill="#7a4a2b" stroke="{INK}" stroke-width="2"/>'
    for i in range(3):
        cx, cy = x+w/2+(i-1)*72, y+42
        g += f'<circle cx="{cx}" cy="{cy}" r="32" fill="{CREAM if i == k else "#cfc5ad"}" stroke="{BRASS}" stroke-width="4"/>'
        if i == k: g += arrow(cx, cy+12, cx, cy-22, GREEN, 7, 17) if up else arrow(cx-12, cy, cx+22, cy, BLUE, 7, 17)
        g += f'<circle cx="{cx-12 if i == k and not up else cx}" cy="{cy+12 if i == k and up else cy}" r="5" fill="{INK}"/>'
    return g


def double():
    W, H = 780, 404
    b = [f'<rect width="{W}" height="{H}" fill="{LIGHT}"/>']
    b += [text(36, 70, 3, 46), text(36, 298, 6, 46), line(16, 126, 764, 126, '#b9ab8a', 3)]
    for k in range(3): b += [board(72+236*k, 14, k), board(72+236*k, 188, k), board(72+236*k, 292, k, True), arrow(185+236*k, 134, 185+236*k, 178, '#8a6a2a', 4, 15)]
    save('7-double.svg', W, H, b, 'Above the line three boards with three dials, and one hand on each. Below the line the same three boards, and under each a second one with its hand upwards')


def crates():
    W, H = 780, 380
    b = [dark(W, H, [(330, 230, 470)], 'c')]
    for k, n in enumerate((4, 2, 6, 5)):
        x = 196+112*k
        b += [crate(x, 356, 102, 108, '#c79a63' if n == 5 else '#a9814f'), text(x+51, 340, n, 56, '#fffdf6'), f'<rect x="{x+20}" y="256" width="62" height="26" rx="3" fill="#fffdf6" stroke="{INK}" stroke-width="1"/>', arrow(x+51, 279, x+51, 260, '#26365e', 4, 11)]
    b += [clerk(122, 356, 1.45, 1, 38), f'<path d="M196 54 H318 V126 H196 V104 L158 112 L196 84 Z" fill="#fffdf6" stroke="{INK}" stroke-width="2"/>', text(257, 106, '2½ ?', 42)]
    b += [person('oliver', 676, 356, 1.4, -1, 24), person('alice', 372, 247, 1.0, 1, -30), lamp(452, 247, 1.25), cat(284, 247, .9, '#121318')]
    save('7-crates.svg', W, H, b, 'Four crates with the numbers 4, 2, 6 and 5 and the same label. The clerk with a flower in his buttonhole says: two and a half? Oliver stands beside the crate with the 5')


def gear(x, y, r, c):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="1.2"/>' + ''.join(line(x+r*cos(t), y+r*sin(t), x+(r+5)*cos(t), y+(r+5)*sin(t), c, 5) for t in (k*pi/4 for k in range(8))) + f'<circle cx="{x}" cy="{y}" r="{r*.3:.1f}" fill="{NIGHT}"/>'


def goods(k, x, y, j):
    """What lies on shelf k, on one board; (x, y) is the middle of the board."""
    if k == 0: return ''.join(jar(x+d, y, c, .62) for d, c in ((-26, BLUE), (0, RED), (26, GREEN)))
    if k == 1: return ''.join(f'<rect x="{x-38}" y="{y-7-8*i}" width="{(74, 52, 66, 38)[(i+j) % 4]}" height="6" fill="#a7adb3" stroke="{INK}" stroke-width="1"/>' for i in range(4))
    if k == 2: return gear(x-17, y-17, 12, '#c9b06a') + gear(x+20, y-15, 9, '#a7adb3')
    if k == 3: return ''.join(f'<rect x="{x-36}" y="{y-14-15*i}" width="72" height="13" rx="2" fill="#c9d0d6" stroke="{INK}"/>' + ''.join(f'<circle cx="{x+d*20}" cy="{y-7.5-15*i}" r="4" fill="{"#f2b632" if (d+i+j) % 2 else "#3d4049"}"/>' for d in (-1, 0, 1)) for i in (0, 1))
    if k == 4: return ''.join(f'<rect x="{x-38+13*i}" y="{y-32}" width="34" height="32" rx="2" fill="#d9b45a" stroke="{INK}"/>' for i in range(4)) + ''.join(f'<circle cx="{x+9+8*p}" cy="{y-21+11*q}" r="2" fill="{INK}"/>' for p in range(3) for q in (0, 1))
    if k == 5: return f'<rect x="{x-39}" y="{y-30}" width="78" height="30" rx="3" fill="#7a4a2b" stroke="{INK}"/>' + ''.join(f'<circle cx="{x+25*d}" cy="{y-15}" r="10.5" fill="{CREAM}" stroke="{BRASS}" stroke-width="2"/>' + line(x+25*d, y-15, x+25*d+7*cos(d+j), y-15-7*sin(d+j), INK, 2) for d in (-1, 0, 1))
    return ''


def store():
    W, H = 780, 470
    b = [f'<rect width="{W}" height="{H}" fill="#7d6a4c"/><rect y="352" width="{W}" height="118" fill="#a08d69"/>']
    b += [f'<defs><radialGradient id="l"><stop offset="0" stop-color="{GLOW}" stop-opacity=".95"/><stop offset="1" stop-color="{GLOW}" stop-opacity="0"/></radialGradient></defs>']
    for k, n in enumerate(('∞', '∞', 1, 3, 6, 6, 8)):
        x = 66+108*k; left = x-46 if k else -10
        b += [f'<circle cx="{x}" cy="62" r="92" fill="url(#l)"/>', f'<rect x="{left}" y="140" width="{x+46-left}" height="226" fill="#4d3b28" stroke="{INK}" stroke-width="2"/>']
        for j in range(3): b += [f'<rect x="{left}" y="{196+62*j}" width="{x+46-left}" height="7" fill="{WOOD}" stroke="{INK}" stroke-width="1"/>', goods(k, x, 196+62*j, j)]
        b += [f'<rect x="{x-32}" y="104" width="64" height="44" rx="5" fill="#fffdf6" stroke="{RED if k == 6 else INK}" stroke-width="{4 if k == 6 else 2}"/>', text(x, 138 if k > 1 else 141, n, 36 if k > 1 else 46, RED if k == 6 else INK)]
        b += [line(x, 0, x, 28, INK, 2), lamp(x, 88, 1.05)]
    b += ['<ellipse cx="336" cy="446" rx="17" ry="7" fill="#d9c9a4"/><ellipse cx="376" cy="446" rx="17" ry="7" fill="#d9c9a4"/>']
    b += [forsolk(446, 450, 1.1, 1), person('alice', 236, 450, 1.12, 1, 20), person('oliver', 610, 450, 1.12, 1, 58), dunmirra(110, 452, 1.1, 1, -20), cat(536, 454, 1.0, '#121318')]
    save('7-store.svg', W, H, b, 'Seven lit shelves with jars, rods, gears, panels, plates and boards, and numbers on their ends: endless, endless, 1, 3, 6, 6. The last shelf has an 8 and is empty. Forsolk has made one step')


def still():
    W, H, u, x, y = 420, 250, 40, 150, 160
    b = [f'<rect width="{W}" height="{H}" fill="{NIGHT}"/>', f'<rect x="10" y="10" width="{W-20}" height="230" rx="8" fill="{CREAM}"/>']
    b += [line(30+u*k, 12, 30+u*k, 238, '#d8cba8') for k in range(10)] + [line(12, 40+u*k, 408, 40+u*k, '#d8cba8') for k in range(5)]
    b += [arrow(x, y, x+3*u, y-2*u, RED, 7, 20), arrow(x, y, x+u, y, BLUE, 8, 18), arrow(x, y, x, y-u, GREEN, 8, 18), f'<circle cx="{x+3*u}" cy="{y-2*u}" r="15" fill="none" stroke="{INK}" stroke-width="4"/><circle cx="{x}" cy="{y}" r="6" fill="{INK}"/>']
    save('play-still.svg', W, H, b, 'A square grid with a red hand 3 to the right and 2 up, a ring at its tip, a blue hand to the right and a green hand upwards')


two()
double()
crates()
store()
still()
