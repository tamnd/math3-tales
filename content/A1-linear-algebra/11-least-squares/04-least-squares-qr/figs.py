"""The pictures of A1 11.4: the machine with eight wheels, the finger in the register, the arrow that leaned."""
import runpy
from pathlib import Path

from kit import *

S = runpy.run_path(str(Path(__file__).with_name('sums.py')))
NIGHTS, LIGHT = S['NIGHTS'], [float(v) for v in S['LIGHT']]


def windows(x, y, digits, w=44, h=56, dim=8):
    """Eight little windows with a figure in each; figures from place dim on are red noughts."""
    out = []
    for i, d in enumerate(str(digits)):
        out += [f'<rect x="{x+i*(w+5):.1f}" y="{y}" width="{w}" height="{h}" rx="4" fill="#fff" stroke="{INK}" stroke-width="2"/>',
                line(x+i*(w+5), y+9, x+i*(w+5)+w, y+9, SOFT, 1), line(x+i*(w+5), y+h-9, x+i*(w+5)+w, y+h-9, SOFT, 1),
                text(x+i*(w+5)+w/2, y+h*.68, d, h*.62, RED if i >= dim else INK)]
    return out


# ---- 1. nine figures, eight wheels
b = [f'<rect x="24" y="330" width="712" height="16" rx="3" fill="{WOOD}"/>']
b += [f'<path d="M150 330 L150 170 Q150 140 180 140 L560 140 Q590 140 590 170 L590 330 Z" fill="{GOLD}" stroke="{INK}" stroke-width="3"/>']
b += ['<rect x="166" y="180" width="408" height="76" rx="8" fill="#a87a16"/>', *windows(174, 190, S['eight'](NIGHTS[0]**2)//10)]
b += [f'<circle cx="{190+k*51.4:.1f}" cy="292" r="16" fill="#e6c367" stroke="{INK}" stroke-width="2"/><path d="M{190+k*51.4:.1f} 292 l{10*cos(k*1.3):.1f} {10*sin(k*1.3):.1f}" stroke="{INK}" stroke-width="3"/>' for k in range(8)]
b += [line(590, 240, 640, 240, INK, 8), line(640, 240, 640, 186, INK, 8), f'<circle cx="640" cy="180" r="11" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>']  # the crank
b += [line(500, 140, 500, 98, INK, 3), f'<path d="M500 98 L540 109 L500 121 Z" fill="{RED}"/>']                                                                   # the flag
b += [*[text(196+49*k, 76, d, 44, RED if k == 8 else INK) for k, d in enumerate(str(NIGHTS[0]**2))], f'<rect x="570" y="36" width="36" height="52" rx="4" fill="none" stroke="{RED}" stroke-width="3"/>']
b += [f'<g transform="translate(700 306) rotate(24)"><rect x="-17" y="-24" width="34" height="48" rx="4" fill="#fff" stroke="{RED}" stroke-width="3"/>{text(0, 15, 9, 38, RED)}</g>', f'<path d="M612 60 C680 60 706 130 702 268" fill="none" stroke="{RED}" stroke-width="2.5" stroke-dasharray="5 7"/>']
b += [person('edmund', 82, 330, 1.25, 1, 20)]
save('1-machine.svg', 760, 360, b, 'A brass machine with eight windows shows 12005584. Above it stands the number 120055849 with nine figures, and its last 9 has fallen on the table. A red flag is up. Edmund stands beside it')

# ---- 2. the register and the finger
b = [f'<path d="M30 372 L30 44 Q200 20 380 48 Q560 20 730 44 L730 372 Q560 348 380 376 Q200 348 30 372 Z" fill="{WOOD}"/>', f'<path d="M44 360 L44 36 Q210 14 380 42 L380 366 Q210 338 44 360 Z" fill="#fff" stroke="{SOFT}"/>', f'<path d="M716 360 L716 36 Q550 14 380 42 L380 366 Q550 338 716 360 Z" fill="#fff" stroke="{SOFT}"/>']
rows = [78+27*k for k in range(10)]
b += [line(64, y, 362, y, '#e4ddca', 1.5)+line(398, y, 700, y, '#e4ddca', 1.5) for y in rows]
b += [f'<circle cx="{x}" cy="{y-8}" r="4" fill="{GOLD}" stroke="{INK}" stroke-width="1"/>' for x in (342, 684) for y in rows]
b += [line(324, 56, 324, 336, SOFT, 1.5), line(666, 56, 666, 336, SOFT, 1.5)]
b += [f'<path d="M{78+30*k} {y-8} l{12+(k*7+j*5) % 9} 0" stroke="#b9b2a2" stroke-width="3" stroke-linecap="round"/>' for j, y in enumerate(rows) for k in range(7) if (k*3+j) % 5]
for k, (n, v) in enumerate(zip(NIGHTS, LIGHT, strict=False)):
    y = rows[2*k]+20
    b += [text(460, y, n, 18, '#8d8a86', 'end'), text(500, y, f'{n-NIGHTS[2]:+d}'.replace('-', '−') if k != 2 else '0', 24, GREEN if k == 2 else BLUE), text(574, y, f'{v:g}', 22, INK, 'end')]
y = rows[4]+11
b += [f'<rect x="402" y="{y-15}" width="184" height="30" rx="8" fill="{GREEN}" opacity=".16"/>']
b += [f'<g transform="translate(590 {y-2}) rotate(-24)"><path d="M4 0 C10 -9 22 -8 28 -2 L96 60 L70 92 L10 12 C5 8 2 4 4 0 Z" fill="#e8b98f" stroke="{INK}" stroke-width="1.6"/><path d="M8 0 C12 -5 18 -5 21 -1 L14 7 Z" fill="#fbe6d4" stroke="{INK}" stroke-width=".8"/><path d="M92 52 L160 118 L120 160 L62 86 Z" fill="#2f6f8f" stroke="#2f6f8f" stroke-width="6" stroke-linejoin="round"/>{line(82, 76, 138, 140, "#fff", 4)}</g>']
save('2-register.svg', 760, 390, b, 'An open register. Five nights, 10957 to 10961, are counted from the middle one as −2, −1, 0, 1 and 2, with the places 1.5, 4.5, 5, 5.5 and 8.5. A finger rests on the middle line. A narrow second column has a dot in every line')

# ---- 3. two arrows that lean, two arrows that stand square
b = [f'<rect x="24" y="18" width="346" height="330" rx="10" fill="#fff" stroke="{SOFT}"/>', f'<rect x="390" y="18" width="346" height="330" rx="10" fill="#fff" stroke="{SOFT}"/>']
b += [arrow(64, 310, 330, 128, GOLD, 3, 12), arrow(64, 310, 178, 232, BLUE, 6, 16), text(190, 262, '1, 1, 1, 1, 1', 18, BLUE, 'start')]
b += [text(196, 92, '10957, 10958, 10959,', 17, '#a87a16'), text(196, 114, '10960, 10961', 17, '#a87a16')]
O = (470, 272); u = (114, -78); n = (-78/138*150, -114/138*150)
b += [f'<path d="M{O[0]+.16*u[0]:.1f} {O[1]+.16*u[1]:.1f} l{.146*n[0]:.1f} {.146*n[1]:.1f} l{-.16*u[0]:.1f} {-.16*u[1]:.1f}" fill="none" stroke="{INK}" stroke-width="2"/>']
b += [arrow(*O, O[0]+1.25*u[0], O[1]+1.25*u[1], BLUE, 6, 16), arrow(*O, O[0]+n[0]*.8, O[1]+n[1]*.8, GREEN, 6, 16), text(560, 262, '1, 1, 1, 1, 1', 18, BLUE, 'start'), text(408, 134, '−2, −1, 0, 1, 2', 18, GREEN, 'start')]
b += [f'<circle cx="{O[0]}" cy="{O[1]}" r="5" fill="{INK}"/>', person('oliver', 696, 340, .95, -1, 36)]
b += [f'<circle cx="64" cy="310" r="5" fill="{INK}"/>']
save('3-square.svg', 760, 366, b, 'On the left the arrow of five ones and the long arrow of the night numbers lie on each other. On the right the arrow −2, −1, 0, 1, 2 stands square on the arrow of ones')

# ---- the still picture of the play: the finger on the first night of the dome, and no answer
b = [text(46, 46, '0', 26, GREEN), line(40, 78, 600, 78, INK, 3), *[line(40+56*k, 70, 40+56*k, 86, INK, 1.5) for k in range(11)], f'<circle cx="46" cy="78" r="13" fill="{GREEN}" stroke="#fff" stroke-width="3"/>', f'<path d="M589 66 h10 v24 h-10 Z" fill="{GOLD}" stroke="{INK}"/>']
b += [*windows(128, 118, 60049840, 40, 48, 7), *windows(128, 184, 60049840, 40, 48, 7), text(100, 218, '−', 34), line(90, 246, 520, 246, INK, 2), *windows(128, 258, '00000000', 40, 48, 0)]
save('play-still.svg', 640, 330, b, 'The finger is on the first night of the dome. The two numbers on the machine are the same, and eight noughts are left')
