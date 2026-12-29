"""The pictures of T1 4.7: the lock, the early years, the queue, the bell."""
from math import cos, radians, sin

from kit import BLUE, GOLD, INK, PAPER, RED, SKIN, WOOD, cat, person, save, text

HILL, HILL2, WALL, STONE = '#7f9a76', '#8fa888', '#efe6d2', '#d9d2c3'
ROPE, DARK = '#c9a66b', '#8a6a3a'
YES, NO = '#fffdf7', '#3b3a36'


def pirra(x, y, s=1.0, look=1, arm=10):
    """Pirrakarr: small and square, a brown waistcoat, a plaited grey beard, a knitted cap."""
    a = radians(arm)
    ax, ay = 14+34*cos(a), -66-34*sin(a)
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-9 -26 V-3 H-2 M9 -26 V-3 H16" fill="none" stroke="#3b3a36" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M-22 -76 H20 L24 -20 H-24 Z" fill="#6f8f8a" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"/><path d="M-20 -76 H18 L21 -30 H-23 Z" fill="#7a5638" stroke="{INK}" stroke-width="1"/>'
    g += f'<line x1="14" y1="-66" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{PAPER}" stroke-width="13" stroke-linecap="round"/><line x1="14" y1="-66" x2="{ax:.1f}" y2="{ay:.1f}" stroke="#6f8f8a" stroke-width="10" stroke-linecap="round"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="5.6" fill="{SKIN}"/>'
    g += f'<ellipse cx="1" cy="-93" rx="16" ry="17" fill="{SKIN}"/><path d="M-15 -90 C-14 -72 -4 -66 3 -66 C12 -67 18 -76 17 -88 C10 -82 -4 -82 -15 -90 Z" fill="#b9b4a8" stroke="{INK}" stroke-width=".7"/>'
    g += ''.join(f'<ellipse cx="{4+(1.6 if i % 2 else -1.6)}" cy="{-63+i*7}" rx="6" ry="4.6" transform="rotate({24 if i % 2 else -24} 4 {-63+i*7})" fill="#c8c3b8" stroke="{INK}" stroke-width=".8"/>' for i in range(4))
    g += f'<circle cx="4" cy="-34" r="3.4" fill="{RED}"/><path d="M-17 -96 C-17 -120 17 -122 18 -98 C8 -102 -6 -102 -17 -96 Z" fill="#8f4331" stroke="{INK}" stroke-width="1"/><circle cx="6" cy="-92" r="1.8" fill="{INK}"/><circle cx="13" cy="-92" r="1.8" fill="{INK}"/><path d="M2 -98 h7 M11 -98 h6" stroke="#8d897f" stroke-width="2.4"/></g>'
    return g


def quenna(x, y, s=1.0, look=1, arm=20, ear=False):
    """Quennadom: broad, a green dress, a yellow headscarf; ear: the scarf pushed back from the ear."""
    a = radians(arm)
    ax, ay = 11+38*cos(a), -84-38*sin(a)
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-7 -14 V-3 H-1 M8 -14 V-3 H14" fill="none" stroke="#5a3a28" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M-13 -94 H13 C16 -70 24 -40 27 -12 H-27 C-24 -40 -18 -70 -13 -94 Z" fill="#5c7f4a" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"/><path d="M0 -76 H14 L22 -18 H-4 Z" fill="#efe3c8" stroke="{INK}" stroke-width=".8"/>'
    g += f'<line x1="11" y1="-84" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{PAPER}" stroke-width="12" stroke-linecap="round"/><line x1="11" y1="-84" x2="{ax:.1f}" y2="{ay:.1f}" stroke="#5c7f4a" stroke-width="9" stroke-linecap="round"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="5" fill="{SKIN}"/>'
    g += f'<ellipse cx="1" cy="-111" rx="15" ry="16.5" fill="{SKIN}"/><path d="M-13 -100 C-22 -118 -10 -134 4 -131 C14 -129 17 -122 16 -116 C6 -122 -2 -120 -6 -112 C-6 -104 -2 -98 2 -95 C-4 -93 -10 -95 -13 -100 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.1"/>'
    g += (f'<path d="M-15 -128 C-28 -122 -30 -104 -20 -94" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linecap="round"/><path d="M-4 -115 q-7 -2 -6 5 q1 7 6 5" fill="#e6b68c" stroke="{INK}" stroke-width="1.1"/>' if ear else f'<path d="M0 -95 l-5 12 M2 -95 l5 11" stroke="{GOLD}" stroke-width="5" stroke-linecap="round"/>')
    g += f'<circle cx="6" cy="-112" r="1.7" fill="{INK}"/><circle cx="12" cy="-112" r="1.7" fill="{INK}"/><path d="M5 -103 q4 2.5 7 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/></g>'
    return g


def coil(x, y, s=1.0, n=4):
    """A coil of rope that lies flat, seen from the side."""
    g = f'<g transform="translate({x} {y}) scale({s})">'
    for i in range(n): g += f'<ellipse cx="{2 if i % 2 else -1}" cy="{-7-i*10}" rx="{40-i}" ry="12" fill="{ROPE}" stroke="{DARK}" stroke-width="1.6"/>'+''.join(f'<path d="M{-32+k*11} {-2-i*10} l6 -8" stroke="{DARK}" stroke-width="1.3"/>' for k in range(7))
    t = -7-(n-1)*10
    return g+f'<ellipse cx="0" cy="{t-1}" rx="20" ry="5.4" fill="#5a4632"/></g>'


def strand(d, w=11):
    """A thick rope along a path."""
    return f'<path d="{d}" fill="none" stroke="{DARK}" stroke-width="{w}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{ROPE}" stroke-width="{w-3}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{DARK}" stroke-width="{w-3}" stroke-dasharray="1.6 7"/>'


def fog(x, y, w, h, o=.8):
    return f'<g fill="#eef0ee" opacity="{o}">'+''.join(f'<ellipse cx="{x+w*((i*37) % 100)/100:.0f}" cy="{y+h*((i*61) % 100)/100:.0f}" rx="{w*.16+i % 3*14:.0f}" ry="{h*.24+i % 4*4:.0f}"/>' for i in range(12))+'</g>'


def wheel(x, y, up, now, down):
    """A brass wheel in a window, with one digit in the middle and its neighbours."""
    return f'<rect x="{x-17}" y="{y-34}" width="34" height="68" rx="7" fill="#d9b45b" stroke="{INK}" stroke-width="2"/><rect x="{x-17}" y="{y-15}" width="34" height="30" fill="#fffdf7" stroke="{INK}" stroke-width="1.6"/>'+text(x, y+9, now, 26, INK, 'middle', 'font-weight="700"')+text(x, y-20, up, 12, INK, 'middle')+text(x, y+28, down, 12, INK, 'middle')


def bell(x, y, s=1.0, tilt=0):
    return f'<g transform="translate({x} {y}) rotate({tilt}) scale({s})"><circle cx="0" cy="106" r="11" fill="#5a4632" stroke="{INK}" stroke-width="2"/><path d="M-58 100 C-40 84 -40 40 -30 20 C-22 4 22 4 30 20 C40 40 40 84 58 100 Z" fill="#6f9c86" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/><path d="M-47 88 C-20 94 20 94 47 88 M-33 34 C-12 40 12 40 33 34" fill="none" stroke="#4c7562" stroke-width="3"/><path d="M-8 9 V-8 H8 V9" fill="none" stroke="{INK}" stroke-width="5"/></g>'


# ---- 1: the door of the loft
b = ['<rect width="720" height="420" fill="#dbe6ea"/>', f'<path d="M0 250 Q90 196 200 240 Q260 214 330 246 V420 H0 Z" fill="{HILL2}"/>', f'<path d="M0 346 Q360 318 720 346 V420 H0 Z" fill="{HILL}"/>']
b += [f'<path d="M296 356 V96 H664 V356 Z" fill="{STONE}" stroke="{INK}" stroke-width="2.4"/><path d="M270 100 L480 14 L690 100 Z" fill="#a8573d" stroke="{INK}" stroke-width="2.4"/>']
b += [f'<path d="M{x} {y} h{w}" stroke="#b3ab9b" stroke-width="2"/>' for x, y, w in ((306, 190, 50), (314, 240, 40), (604, 176, 44), (610, 300, 40), (304, 300, 44))]
b += [f'<rect x="352" y="108" width="256" height="42" rx="4" fill="#efe6d2" stroke="{INK}" stroke-width="2"/>', text(480, 138, '1000·1000 + 1', 28, INK, 'middle', 'font-weight="700"')]
b += [f'<rect x="394" y="162" width="172" height="194" fill="{WOOD}" stroke="{INK}" stroke-width="2.6"/>']+[f'<path d="M{x} 162 V356" stroke="{INK}" stroke-width="1.2" opacity=".6"/>' for x in (428, 463, 497, 532)]
b += [f'<rect x="412" y="180" width="136" height="84" rx="8" fill="#a5823c" stroke="{INK}" stroke-width="2"/>', wheel(440, 222, 9, 0, 1), wheel(480, 222, 9, 0, 1), wheel(520, 222, 1, 2, 3)]
b += [f'<path d="M632 356 L618 212" stroke="#8a6a3a" stroke-width="6" stroke-linecap="round"/><path d="M620 352 h30 l-6 -34 h-16 Z" fill="#e0c37a" stroke="{INK}" stroke-width="1.8"/>']
b += [person('oliver', 368, 392, 1.1, 1, 42), quenna(560, 396, 1.15, -1, 24), person('alice', 262, 394, 1.05, 1, 22), pirra(96, 392, 1.15, 1, 4), coil(178, 404, .84, 5), person('abel', 676, 398, 1.05, -1, 70), cat(462, 402, .7, INK, -1)]
save('1-lock.svg', 720, 420, b, 'A stone house on a hill with a wooden door; three brass wheels show 0, 0 and 2, and above them 1000 times 1000 plus 1 is cut into the stone; Oliver turns the wheels, the others wait with the coil of rope')

# ---- 2: the early years
b = [f'<rect width="720" height="330" fill="{PAPER}"/>', f'<path d="M20 180 H700" stroke="{INK}" stroke-width="2"/>']
t = 13
for x, n, ps in ((58, 2, (5,)), (160, 4, (17,)), (290, 6, (37,)), (442, 8, (5, 13)), (622, 10, (101,))):
    w = n*t
    left = x-w/2
    b += [f'<rect x="{left+i*t:.1f}" y="{180-(j+1)*t}" width="{t}" height="{t}" fill="{"#cfdde4" if (i+j) % 2 else "#e6eef1"}" stroke="{INK}" stroke-width=".9"/>' for i in range(n) for j in range(n)]
    b += [f'<rect x="{left+w}" y="{180-t}" width="{t}" height="{t}" fill="{RED}" stroke="{INK}" stroke-width="1.2"/>', text(x, 208, n, 22, BLUE, 'middle', 'font-weight="700"'), text(x, 240, n*n+1, 24, INK, 'middle', 'font-weight="700"')]
    for k, p in enumerate(ps):
        cx = x+(k-(len(ps)-1)/2)*50
        b += [f'<circle cx="{cx}" cy="286" r="23" fill="#f6dc94" stroke="{INK}" stroke-width="2"/>', text(cx, 293, p, 21, INK, 'middle', 'font-weight="700"')]
save('2-years.svg', 720, 330, b, 'Five squares of tiles with the sides 2, 4, 6, 8 and 10, each with one red tile more; below them 5, 17, 37, 65 and 101, and in circles the primes 5, 17, 37, 5 and 13, and 101')

# ---- 3: the queue
b = ['<rect width="720" height="330" fill="#dbe6ea"/>', f'<rect y="118" width="720" height="212" fill="{HILL2}"/>', f'<path d="M0 214 H590 V300 H0 Z" fill="{WALL}"/>']
dark, light = (3, 7, 11, 19, 23, 31, 43, 47, 59, 67, 71, 79, 83), (101, 97, 89, 73, 61, 53, 41, 37, 29, 17, 13, 5, 2)
for i, p in enumerate(dark):
    x, y = 32+i*44, 92+(i % 2)*20
    b += [f'<circle cx="{x}" cy="{y}" r="20" fill="{NO}" stroke="{INK}" stroke-width="2"/>', text(x, y+6, p, 18, '#fffdf7', 'middle', 'font-weight="700"')]
b += [f'<path d="M0 {y} H596" stroke="{WOOD}" stroke-width="6"/>' for y in (156, 178)]+[f'<path d="M{16+i*48} 200 V146 l6 -9 l6 9 V200 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/>' for i in range(13)]
b += [f'<path d="M600 306 V84 H702 V306 Z" fill="{STONE}" stroke="{INK}" stroke-width="2.4"/><path d="M588 88 L651 32 L714 88 Z" fill="#a8573d" stroke="{INK}" stroke-width="2.4"/><rect x="619" y="172" width="64" height="134" fill="{WOOD}" stroke="{INK}" stroke-width="2.4"/>']
b += [f'<rect x="{627+i*17}" y="208" width="15" height="24" rx="3" fill="#fffdf7" stroke="{INK}" stroke-width="1.4"/>'+text(634.5+i*17, 226, c, 16, INK, 'middle', 'font-weight="700"') for i, c in enumerate('101')]
for i, p in enumerate(light):
    x = 560-i*44
    b += [f'<circle cx="{x}" cy="262" r="20" fill="{"#f6dc94" if p == 101 else YES}" stroke="{RED if p == 101 else INK}" stroke-width="{3.4 if p == 101 else 2}"/>', text(x, 268, p, 18, INK, 'middle', 'font-weight="700"')]
save('3-queue.svg', 720, 330, b, 'Behind a fence stand the dark primes 3, 7, 11, 19, 23, 31, 43, 47, 59, 67, 71, 79 and 83; on the path before the door the light ones wait, from 2, 5 and 13 to 97, and 101 is the first at the door')

# ---- 4: six o'clock
b = ['<rect width="720" height="460" fill="#f3d9b4"/>', '<circle cx="96" cy="150" r="30" fill="#e79a5a"/>', f'<path d="M0 214 Q80 150 176 206 Q250 176 330 216 V460 H0 Z" fill="{HILL2}"/>', fog(-30, 230, 300, 60, .9), f'<path d="M0 424 H720 V460 H0 Z" fill="{HILL}"/>']
# the second hill with its bell, far away
b += [f'<path d="M58 176 V140 H90 V170 Z" fill="{STONE}" stroke="{INK}" stroke-width="1.4"/><path d="M52 142 L74 122 L96 142 Z" fill="#a8573d" stroke="{INK}" stroke-width="1.4"/>', bell(74, 146, .14)]
b += [f'<path d="M{104+i*11} {146-i*3} q7 9 0 {20+i*4}" fill="none" stroke="{RED}" stroke-width="2.4" stroke-linecap="round"/>' for i in range(3)]
# the tower, cut open
b += [f'<path d="M262 430 V96 H668 V430 Z" fill="{WALL}" stroke="{INK}" stroke-width="3"/><path d="M236 100 L465 10 L694 100 Z" fill="#a8573d" stroke="{INK}" stroke-width="2.6"/><path d="M262 430 V96 H280 V430 Z M650 430 V96 H668 V430 Z" fill="{STONE}" stroke="{INK}" stroke-width="2"/>']
b += [f'<rect x="280" y="112" width="370" height="13" fill="{WOOD}" stroke="{INK}" stroke-width="1.8"/>', bell(465, 134, .98, 9)]
b += [f'<path d="M{465+u*(84+i*15)} {176-i*6} q{u*13} {22+i*6} 0 {46+i*12}" fill="none" stroke="{RED}" stroke-width="3.4" stroke-linecap="round"/>' for u in (-1, 1) for i in range(3)]
b += [f'<path d="M280 262 H438 V276 H280 Z M492 262 H650 V276 H492 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.8"/>']
b += [strand('M450 238 C470 262 462 300 465 336 V418', 9)]
b += [pirra(412, 426, 1.2, 1, 46), quenna(520, 426, 1.15, -1, 14)]
b += [person('oliver', 318, 262, .78, 1, -30), person('alice', 610, 262, .78, -1, 60), person('abel', 616, 426, .95, -1, 20), cat(330, 424, .8, INK, 1)]
# the pigeon
b += [f'<g transform="translate(196 92)"><path d="M-24 0 C-10 -10 14 -8 24 -2 L32 0 L24 4 C12 14 -10 12 -24 0 L-40 6 L-36 -4 Z" fill="#9aa3ad" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/><path d="M4 -4 C-4 -26 -18 -34 -30 -34 C-24 -20 -18 -8 -8 0 Z" fill="#c2c9d0" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/><circle cx="19" cy="-1" r="1.8" fill="{INK}"/></g>']
save('4-bell.svg', 720, 460, b, 'The bell tower cut open; the green bell swings under the beam, and below the floor Pirrakarr and Quennadom hold the same rope; Alice and Oliver stand beside the bell, a pigeon flies off, and far away a small bell rings on another hill')

# ---- the still of the play
b = [f'<rect width="640" height="300" fill="{PAPER}"/>', f'<rect x="20" y="18" width="600" height="80" rx="10" fill="#cfa873" stroke="{INK}" stroke-width="2.4"/>', text(48, 70, 'n·n + 1', 36, INK, 'start', 'font-weight="700"'), f'<circle cx="566" cy="58" r="32" fill="#fffdf7" stroke="{INK}" stroke-width="2.4"/>', text(566, 70, 13, 34, BLUE, 'middle', 'font-weight="700"')]
for i in range(13):
    x, y, hit = 28+i % 7*85, 122+i//7*82, (i+1) in (5, 8)
    b += [f'<rect x="{x}" y="{y}" width="74" height="68" rx="8" fill="{"#f6dc94" if hit else STONE}" stroke="{RED if hit else INK}" stroke-width="{5 if hit else 1.6}"/>', text(x+37, y+45, i+1, 30, INK, 'middle', 'font-weight="700"')]
save('play-still.svg', 640, 300, b, 'A sign with n times n plus 1, the prime 13, and the years 1 to 13 as stones; the years 5 and 8 are light')
