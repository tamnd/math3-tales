"""The pictures of P1 2.2: the court, the thirty tiles with the buns, the square of all evenings, and the play."""
from kit import GOLD, INK, RED, WOOD, arrow, cat, line, paw, person, save, text

LAMP = '#f5cf5b'
YELLOW, TOWN = '#f2c230', '#5b86b8'


def corlod(x, y, s=1.0, look=1, arm=None):
    return person(('sorrel', dict(coat='#b3563c', hair='#6a4a2c')), x, y, s, look, arm) + f'<path d="M-14 -88 Q0 -78 13 -88 L14 -78 Q0 -70 -4 -72 L-8 -40 H-18 L-14 -76 Z" fill="{YELLOW}" stroke="{INK}" stroke-width="1.4" transform="translate({x} {y}) scale({s*look} {s})"/>'


def bun(x, y, s=1.0):
    """A bun with the stamp of the baker."""
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse rx="19" ry="15" fill="#d99a4e" stroke="{INK}" stroke-width="1.8"/><ellipse cx="-5" cy="-6" rx="8" ry="3.4" fill="#f0c58a"/>{paw(0, 1, .85, "#6b3f1d")}</g>'


def glasses(x, y, s=1.0, c=INK):
    return f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="{c}" stroke-width="2.2"><circle cx="-7" r="5.6"/><circle cx="7" r="5.6"/><path d="M-1.4 0 H1.4"/></g>'


def cab_card(x, y, c, w=44, h=54):
    f = YELLOW if c == 'yellow' else TOWN
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{f}" stroke="{INK}" stroke-width="1.6"/><circle cx="{x+w/2}" cy="{y+12}" r="6" fill="#fff" stroke="{INK}" stroke-width="1.4"/>'


# ---- 1: the court in the old bathroom
b = ['<rect width="720" height="370" fill="#e3edee"/>'] + [line(x, 0, x, 292, '#c4d5d8', 1.4) for x in range(24, 720, 48)] + [line(0, y, 720, y, '#c4d5d8', 1.4) for y in range(4, 292, 48)]
b += ['<rect y="292" width="720" height="78" fill="#cfc8b8"/>', line(0, 292, 720, 292, INK, 1.6)]
b += [f'<path d="M40 292 V130 M116 292 V130" stroke="{WOOD}" stroke-width="8"/>'] + [line(40, y, 116, y, WOOD, 5) for y in (160, 192, 224, 256)]
b += [f'<rect x="28" y="120" width="104" height="12" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', person(('clara', dict(coat='#3a3a48', hair='#eceae4', h=112)), 76, 122, .92, 1, -14), f'<path d="M124 92 L146 64" stroke="{WOOD}" stroke-width="4"/><rect x="132" y="48" width="30" height="20" rx="6" fill="#a9b7a0" stroke="{INK}" stroke-width="1.8" transform="rotate(38 147 58)"/>']
b += [f'<path d="M150 236 H300 Q296 292 266 292 H184 Q154 292 150 236 Z" fill="#fff" stroke="{INK}" stroke-width="2.4"/><path d="M142 236 H308" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><path d="M286 232 V204 H270 V212" fill="none" stroke="{GOLD}" stroke-width="5"/>']
b += [person(('dealer', dict(coat='#6c6480')), 352, 352, 1.16, -1, 24), glasses(345, 218, .85, INK), f'<path d="M336 246 L347 272 L364 246" fill="none" stroke="{INK}" stroke-width="1.4"/>', glasses(348, 278, .9, INK)]
b += [corlod(448, 354, 1.12, -1), person('oliver', 546, 356, 1.08, 1, 16), person('alice', 498, 358, 1.05, 1)]
b += [person(('magnus', dict(coat='#f2efe6', hair='#d9b25a', h=138)), 664, 354, 1.08, -1, 4), f'<path d="M566 252 H640 L632 266 H574 Z" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', bun(584, 242, .8), bun(622, 242, .8), bun(603, 232, .8), cat(250, 360, .62)]
save('2-court.svg', 720, 370, b, 'A room with tiles; a small judge with a soft hammer on a high chair, a witness with three pairs of spectacles, and a baker with buns')

# ---- 2: thirty evenings on the tiles
b = ['<rect width="720" height="286" fill="#e3edee"/>'] + [line(x, 0, x, 286, '#c4d5d8', 1.4) for x in range(34, 720, 65)] + [line(0, y, 720, y, '#c4d5d8', 1.4) for y in range(14, 286, 86)]
for i in range(30):
    x, y = 44 + 65 * (i % 10), 30 + 86 * (i // 10)
    b += [cab_card(x, y, 'yellow' if i < 5 else 'blue')]
    if i < 4 or i in (6, 11, 18, 23, 27): b += [bun(x + 22, y + 34, 1)]
save('2-tiles.svg', 720, 286, b, 'Five yellow and twenty-five blue cards on white tiles; on four yellow and on five blue ones lies a bun')

# ---- 3: the square of all evenings
X, Y, S = 90, 24, 270
b = ['<rect width="720" height="350" fill="#faf8f3"/>', f'<rect x="{X}" y="{Y}" width="{S/6}" height="{S}" fill="#fae9ac"/><rect x="{X+S/6}" y="{Y}" width="{S*5/6}" height="{S}" fill="#cfdeec"/>']
b += [f'<rect x="{X}" y="{Y+S/5}" width="{S/6}" height="{S*4/5}" fill="{YELLOW}"/><rect x="{X+S/6}" y="{Y+S*4/5}" width="{S*5/6}" height="{S/5}" fill="{TOWN}"/>']
b += [line(X + S / 6, Y, X + S / 6, Y + S, INK, 2), line(X, Y + S / 5, X + S / 6, Y + S / 5, INK, 2), line(X + S / 6, Y + S * 4 / 5, X + S, Y + S * 4 / 5, INK, 2), f'<rect x="{X}" y="{Y}" width="{S}" height="{S}" fill="none" stroke="{INK}" stroke-width="2.4"/>']
b += [text(X + S / 12, Y + S + 24, '1/6', 17), text(X + S * 7 / 12, Y + S + 24, '5/6', 17), text(X - 12, Y + S * .6 + 6, '4/5', 17, INK, 'end'), text(X + S + 12, Y + S * .9 + 6, '1/5', 17, INK, 'start')]
b += [text(X + S / 12, Y + S * .6 + 6, '4/30', 16), text(X + S * 7 / 12, Y + S * .9 + 6, '5/30', 16, '#fff'), arrow(414, 160, 462, 160, INK)]
b += [f'<rect x="486" y="132" width="{198*4/9:.1f}" height="56" fill="{YELLOW}"/><rect x="{486+88}" y="132" width="110" height="56" fill="{TOWN}"/><rect x="486" y="132" width="198" height="56" fill="none" stroke="{INK}" stroke-width="2.4"/>', line(574, 132, 574, 188, INK, 2)]
b += [text(530, 167, '4/9', 20), text(629, 167, '5/9', 20, '#fff'), f'<path d="M585 116 V204" stroke="{RED}" stroke-width="2.4" stroke-dasharray="6 5"/>', text(585, 106, '1/2', 16, RED), glasses(585, 240, 2.4)]
save('2-square.svg', 720, 350, b, 'A square with a narrow yellow and a wide blue part; the dark pieces are laid side by side, and yellow stays just under the half')

# ---- the still picture of the play
b = ['<rect width="640" height="290" fill="#faf8f3"/>']
for i in range(30):
    for j in range(10):
        yes = j >= 2 if i < 5 else j >= 8
        f = (YELLOW if yes else '#fae9ac') if i < 5 else (TOWN if yes else '#dbe6f0')
        b += [f'<rect x="{20+20*i}" y="{16+18*j}" width="19" height="17" fill="{f}"/>']
b += [line(120, 12, 120, 200, INK, 2), f'<rect x="120" y="222" width="{400*4/9:.1f}" height="30" fill="{YELLOW}"/><rect x="{120+400*4/9:.1f}" y="222" width="{400*5/9:.1f}" height="30" fill="{TOWN}"/><rect x="120" y="222" width="400" height="30" fill="none" stroke="{INK}" stroke-width="2"/>']
b += [f'<path d="M320 212 V262" stroke="{RED}" stroke-width="2.4" stroke-dasharray="6 5"/>', text(320, 280, '1/2', 15, RED), glasses(66, 238, 2)]
save('play-still.svg', 640, 290, b, 'Thirty columns of ten evenings; the dark squares show when the witness says yellow, and the strip below stays under the half')
