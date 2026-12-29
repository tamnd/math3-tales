"""The pictures of P1 1.4: the five gates, the cups, the strips, and the roof with the water."""
from kit import BLUE, GOLD, GREEN, INK, RED, WOOD, cat, line, paw, person, save, text

VIOLET, GREY, LAMP, FOG = '#7c3aed', '#8b8f98', '#f5cf5b', '#d9dbe0'


def place(k, x, y, s=1.0):
    """The small sign of a place: garden, tea house, kite loft, orchard, ferry."""
    g = {'G': f'<ellipse cx="0" cy="12" rx="22" ry="7" fill="{GREEN}"/>' + ''.join(f'<path d="M{u} 10 V{v}" stroke="{GREEN}" stroke-width="2.4"/><circle cx="{u}" cy="{v}" r="5" fill="{c}"/>'
                                                                                 for u, v, c in ((-12, -4, VIOLET), (0, -12, LAMP), (12, -3, RED))),
         'T': f'<path d="M-15 -6 H13 C13 10 8 16 -1 16 C-10 16 -15 10 -15 -6 Z" fill="#fff" stroke="{INK}" stroke-width="2"/><path d="M13 -2 C23 -3 21 9 10 8" fill="none" stroke="{INK}" stroke-width="2.4"/>'
              f'<path d="M-6 -11 q-4 -5 0 -9 M4 -11 q-4 -5 0 -9" fill="none" stroke="{GREY}" stroke-width="2"/>',
         'K': f'<path d="M4 -20 L18 -4 L4 14 L-10 -4 Z" fill="{VIOLET}" stroke="{INK}" stroke-width="1.6"/><path d="M4 -20 V14 M-10 -4 H18" stroke="#fff" stroke-width="1.4"/><path d="M4 14 q-10 2 -8 8 t-12 2" fill="none" stroke="{INK}" stroke-width="1.6"/>',
         'O': f'<path d="M0 18 V2" stroke="{WOOD}" stroke-width="6"/><circle cx="0" cy="-5" r="15" fill="{GREEN}"/>' + ''.join(f'<circle cx="{u}" cy="{v}" r="3.6" fill="{RED}"/>' for u, v in ((-7, -7), (3, -12), (7, 0), (-3, 3))),
         'F': f'<path d="M-22 4 H22 L14 15 H-14 Z" fill="{BLUE}" stroke="{INK}" stroke-width="1.4"/><rect x="-9" y="-8" width="18" height="12" fill="#fff" stroke="{INK}" stroke-width="1.4"/><path d="M-24 20 q6 -5 12 0 t12 0 t12 0 t12 0" fill="none" stroke="{GREY}" stroke-width="2"/>'}[k]
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def sign(x, y, w=74, h=50, tilt=0):
    """The sign on each gate: a paw print with a line through it, and the wavy line for "probably"."""
    return (f'<g transform="translate({x} {y}) rotate({tilt})"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="3" fill="#fff" stroke="{WOOD}" stroke-width="4"/>{paw(0, -3, 1.5, INK)}'
            f'{line(-20, 8, 20, -18, RED, 3)}<path d="M-24 17 q6 -6 12 0 t12 0 t12 0 t12 0" fill="none" stroke="{INK}" stroke-width="2"/></g>')


def cup(x, y, s=1.0, c='#dbe6ee'):
    """A cup upside down that stands on (x, y)."""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-32 0 L-23 -58 H23 L32 0 Z" fill="{c}" stroke="{INK}" stroke-width="2"/><path d="M29 -18 C48 -20 44 -48 25 -44" fill="none" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M-29 -16 H29" stroke="{BLUE}" stroke-width="4"/><path d="M-35 0 H35" stroke="{INK}" stroke-width="3"/></g>')


# ---- 1: the five gates
b = ['<rect width="720" height="380" fill="#dfe6e4"/>', '<rect y="300" width="720" height="80" fill="#cfc3a8"/>', f'<path d="M0 300 H720" stroke="{INK}" stroke-width="1.6"/>']
for i, (k, tilt) in enumerate(zip('GTKOF', (0, 0, 9, 0, -3), strict=True)):
    x = 76 + 142 * i
    b += [place(k, x, 78, 1.9)]
    b += [f'<rect x="{x-56}" y="140" width="11" height="162" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/><rect x="{x+45}" y="140" width="11" height="162" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/>']
    b += [f'<rect x="{x-45}" y="{y}" width="90" height="8" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/>' for y in (166, 276)] + [line(x + u, 174, x + u, 276, WOOD, 5) for u in (-36, -18, 0, 18, 36)]
    b += [sign(x, 214, tilt=tilt)]
b += [person('oliver', 560, 370, .92, 1, 30), person('alice', 470, 370, .92, 1), cat(395, 368, .72)]
save('4-gates.svg', 720, 380, b, 'Five gates: garden, tea house, kite loft, orchard and ferry, and on each of them hangs the same sign')

# ---- 2: the cups
b = ['<rect width="720" height="360" fill="#e9e3d3"/>', '<rect y="306" width="720" height="54" fill="#c6b999"/>', f'<path d="M0 306 H720" stroke="{INK}" stroke-width="1.6"/>']
b += [f'<path d="M150 20 H610 L640 66 H120 Z" fill="{VIOLET}" opacity=".75" stroke="{INK}" stroke-width="2"/>'] + [f'<path d="M{150+92*i} 20 H{196+92*i} L{172+104*i} 66 H{120+104*i} Z" fill="#fff" opacity=".75"/>' for i in range(5)]
b += [line(136, 66, 136, 306, WOOD, 8), line(624, 66, 624, 306, WOOD, 8)]
b += [person(('clara', dict(coat='#4f7a5a', hair='#8d8a86')), 305, 268, 1.32, 1, 30)]
b += [f'<rect x="120" y="226" width="520" height="16" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><rect x="132" y="242" width="496" height="66" fill="#b79a73" stroke="{INK}" stroke-width="2"/>']
b += [cup(x, 226, .92) for x in (176, 262, 348, 434, 576)] + [cat(506, 226, .72)]
b += [person('oliver', 44, 346, 1.1, 1, 30), person('alice', 104, 352, 1.06, 1)]
b += [f'<path d="M662 300 L668 344 H704 L710 300 Z" fill="{GREY}" stroke="{INK}" stroke-width="2"/><path d="M662 300 C664 268 708 268 710 300" fill="none" stroke="{INK}" stroke-width="2"/>', line(690, 312, 706, 262, WOOD, 6)]
save('4-cups.svg', 720, 360, b, 'A market stall with five cups upside down in a row; the cat sits beside one of them')

# ---- 3: the strips
b, X, W = ['<rect width="720" height="372" fill="#faf8f3"/>'], 110, 550
for i, k in enumerate('GTKOF'):
    y = 24 + 46 * i
    b += [place(k, 60, y + 15, .82), f'<rect x="{X}" y="{y}" width="{W}" height="30" fill="{FOG}" stroke="{INK}" stroke-width="1.6"/><rect x="{X}" y="{y}" width="{W/5}" height="30" fill="{VIOLET}" stroke="{INK}" stroke-width="1.6"/>']
    b += [text(X + W / 10, y + 21, '1/5', 16, '#fff'), text(X + W * .6, y + 21, '4/5', 16, INK)]
b += [f'<path d="M{X+W/2} 14 V250" stroke="{RED}" stroke-width="2.4" stroke-dasharray="7 6"/>', text(X + W / 2, 270, '1/2', 16, RED)]
for i, k in enumerate('GTKOF'):
    b += [f'<rect x="{X+i*W/5}" y="292" width="{W/5}" height="34" fill="{VIOLET}" stroke="#fff" stroke-width="2"/>', place(k, X + (i + .5) * W / 5, 309, .62)]
b += [f'<rect x="{X}" y="292" width="{W}" height="34" fill="none" stroke="{INK}" stroke-width="2"/>', f'<path d="M{X} 336 v8 H{X+W} v-8" fill="none" stroke="{INK}" stroke-width="1.8"/>', text(X + W / 2, 364, '1', 18, INK)]
save('4-strips.svg', 720, 372, b, 'Five strips, each with one fifth in violet; the five violet pieces laid end to end fill one whole strip')

# ---- 4: a roof, and water
b = ['<rect width="720" height="300" fill="#eef0ea"/>']
b += [f'<path d="M66 108 L246 30 L426 108 Z" fill="#a4553f" stroke="{INK}" stroke-width="2.4"/>', text(246, 90, '3/5', 24, '#fff')]
b += [f'<path d="M306 212 q15 -14 30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 V272 H306 Z" fill="#8db7d6" stroke="{INK}" stroke-width="2.4"/>', text(426, 252, '2/5', 24, '#fff')]
for i, k in enumerate('TKFGO'):
    x = 66 + 120 * i
    b += [f'<rect x="{x}" y="112" width="120" height="86" fill="{"#e7dcfb" if k == "F" else "#fff"}" stroke="{INK}" stroke-width="{3 if k == "F" else 1.6}"/>', place(k, x + 60, 156, 1.35)]
b += [cat(606, 268, .6)]
save('4-roof.svg', 720, 300, b, 'Five places in a row: a roof covers tea house, loft and ferry, water lies below ferry and garden, and the orchard has neither')

# ---- the still picture of the play
b, V = ['<rect width="640" height="290" fill="#faf8f3"/>'], (3, 5, 9, 2, 1)
for i, (k, v) in enumerate(zip('GTKOF', V, strict=True)):
    x = 70 + 125 * i
    b += [f'<rect x="{x-18}" y="{170-9*(j+1)}" width="36" height="8" rx="2" fill="{VIOLET}"/>' for j in range(v)]
    b += [line(x - 46, 170, x + 46, 170, INK, 2.4), place(k, x, 200, .9), f'<rect x="{x-46}" y="232" width="92" height="42" rx="3" fill="#fff" stroke="{GOLD}" stroke-width="3"/>', paw(x, 253, 1.4, INK), line(x - 22, 266, x + 22, 240, RED, 3)]
b += [f'<path d="M24 80 H616" stroke="{RED}" stroke-width="2" stroke-dasharray="7 6"/>', text(604, 70, '10', 16, RED, 'end')]
save('play-still.svg', 640, 290, b, 'Five gates with small weights above them, twenty in all, and no pile reaches the red line at ten')
