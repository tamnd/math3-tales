"""The pictures of T1 4.6: the quick answer, midnight, the hall of 15, and the two halls."""
from math import cos, pi, radians, sin

from kit import BLUE, GOLD, INK, PAPER, RED, SKIN, cat, person, save, text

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


def opens(a, p): return a % p in {x*x % p for x in range(1, p)}


def spot(cx, cy, r, i, n=12, ry=None):
    a = 2*pi*i/n
    return cx+r*sin(a), cy-(ry or r)*cos(a)


def heads(*cs):
    return '<defs>'+''.join(f'<marker id="h{c[1:]}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="{c}"/></marker>' for c in cs)+'</defs>'


BLUEP = '#4f7fb0'


def arch(x, y, w, h, fill, sw=2.4):
    return f'<path d="M{x-w/2} {y} V{y-h+w/2} A{w/2} {w/2} 0 0 1 {x+w/2} {y-h+w/2} V{y} Z" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'


# ---- 1: the quick answer, five doors
b = [heads(RED), f'<rect width="720" height="330" fill="{PAPER}"/>', f'<path d="M20 292 H700" stroke="{INK}" stroke-width="2"/>']
for i, (n, a) in enumerate(((893, 219), (219, 17), (17, 15), (15, 2))):
    x, w = 100+i*172, 128-i*10
    h = 246-i*16
    b += [arch(x, 292, w, h, WALL), text(x, 292-h+52, n, 28, INK, 'middle', 'font-weight="700"'), arch(x, 292, 66, 108, '#fffdf7'), text(x, 254, a, 28, BLUE, 'middle', 'font-weight="700"')]
    if i: b += [f'<path d="M{x-172+36} 236 C{x-120} 200 {x-80} {292-h+76} {x-30} {292-h+48}" fill="none" stroke="{RED}" stroke-width="3" marker-end="url(#h{RED[1:]})"/>']
save('1-quick.svg', 720, 330, b, 'Four doors, each smaller than the one before: hall 893 with gate 219, hall 219 with gate 17, hall 17 with gate 15, hall 15 with gate 2; an arrow leads from each gate to the next hall')

# ---- 2: midnight
b = ['<rect width="720" height="420" fill="#4a4d55"/><rect y="336" width="720" height="84" fill="#6b655c"/>', '<circle cx="372" cy="250" r="230" fill="#f1d58a" opacity=".10"/><circle cx="372" cy="250" r="150" fill="#f1d58a" opacity=".12"/>']
# the other stairs at the left
b += [f'<path d="M0 {336-i*30} H{190-i*38} V{366-i*30} H0 Z" fill="#8d877b" stroke="{INK}" stroke-width="1.6"/>' for i in range(5)]
b += [cat(152, 334, .62, 1)]
# the door
b += [arch(590, 350, 170, 270, STONE, 3), arch(590, 350, 126, 214, '#23242a', 2), text(590, 118, 893, 30, INK, 'middle', 'font-weight="700"')]
# strokes on the wall: 44 tens
for i in range(44):
    g, r = divmod(i, 5)
    x, y = 236+(g % 5)*50, 72+(g//5)*42
    b += [f'<path d="M{x+r*8} {y} v26" stroke="#efe6d2" stroke-width="2.6" stroke-linecap="round"/>' if r < 4 else f'<path d="M{x-5} {y+21} L{x+31} {y+5}" stroke="#efe6d2" stroke-width="2.6" stroke-linecap="round"/>']
# the lantern on the floor and the rope
b += [f'<rect x="361" y="318" width="26" height="34" rx="4" fill="#f6dc94" stroke="{INK}" stroke-width="2.4"/><path d="M364 318 Q374 296 384 318" fill="none" stroke="{INK}" stroke-width="2.4"/>', coil(500, 394, .8, 3)]
b += [person('alice', 440, 366, .9, -1, -20), person('oliver', 306, 370, .9, 1, -30), pirra(228, 380, .95, 1, -40), quenna(666, 384, .95, -1, -30)]
save('2-midnight.svg', 720, 420, b, 'Midnight at the open door of 893, with many strokes in bundles of five on the wall; Alice, Oliver, Pirrakarr and Quennadom stand around a lantern, and the cat lies on the other stairs')

# ---- 3: the hall of fifteen
b = [heads(RED), f'<rect width="720" height="420" fill="{PAPER}"/>', f'<circle cx="220" cy="212" r="140" fill="{WALL}" stroke="{INK}" stroke-width="2"/>', text(220, 226, 15, 40, INK, 'middle', 'font-weight="700"')]
sq = {x*x % 15 for x in range(1, 15)}
for i in range(15):
    x, y = spot(220, 212, 140, i, 15)
    lx, ly = spot(220, 212, 174, i, 15)
    b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="21" fill="none" stroke="{RED}" stroke-width="3.4"/>' if i in (2, 8) else '', f'<circle cx="{x:.1f}" cy="{y:.1f}" r="14" fill="{ROPE if i == 0 else YES if i in sq else NO}" stroke="{INK}" stroke-width="2"/>', text(round(lx, 1), round(ly+8, 1), i, 22, RED if i in (2, 8) else INK, 'middle', 'font-weight="700"')]
for cy, p, r in ((116, 3, 48), (306, 5, 60)):
    b += [f'<circle cx="570" cy="{cy}" r="{r}" fill="{WALL}" stroke="{INK}" stroke-width="2"/>', text(570, cy+9, p, 28, INK, 'middle', 'font-weight="700"')]
    for i in range(p):
        x, y = spot(570, cy, r, i, p)
        lx, ly = spot(570, cy, r+28, i, p)
        hit = i in (2 % p, 8 % p)
        b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="19" fill="none" stroke="{RED}" stroke-width="3.2"/>' if hit else '', f'<circle cx="{x:.1f}" cy="{y:.1f}" r="12" fill="{ROPE if i == 0 else YES if opens(i, p) else NO}" stroke="{INK}" stroke-width="2"/>', text(round(lx+(6 if x > 571 else -6 if x < 569 else 0), 1), round(ly+7, 1), i, 20, RED if hit else INK, 'middle', 'font-weight="700"')]
save('3-two-noes.svg', 720, 420, b, 'The ring of 15 with the open gates 1, 4, 6, 9 and 10 in white; the dark gates 2 and 8 have a red ring; beside it the small rings of 3 and of 5, where the places of 2 and of 8 are dark as well')

# ---- 4: two halls
b = [f'<rect width="720" height="370" fill="{PAPER}"/>', f'<path d="M20 330 H700" stroke="{INK}" stroke-width="2"/>']
for x, n, small in ((186, 893, ((19, 10), (47, 31))), (534, 1537, ((29, 16), (53, 7)))):
    b += [arch(x, 330, 290, 300, WALL), text(x, 92, n, 36, INK, 'middle', 'font-weight="700"')]
    for j, (p, a) in enumerate(small):
        cx, y = x-66+132*j, opens(219, p)
        ink = INK if y else '#fffdf7'
        b += [arch(cx, 330, 104, 180, YES if y else NO), text(cx, 208, p, 26, ink, 'middle', 'font-weight="700"'), text(cx, 282, a, 38, BLUE if y else '#e79a86', 'middle', 'font-weight="700"')]
save('4-two-halls.svg', 720, 370, b, 'Two large halls; in 893 the small halls 19 and 47 are dark, with the gates 10 and 31; in 1537 the small halls 29 and 53 are light, with the gates 16 and 7')

# ---- the still of the play
b = [f'<rect width="640" height="340" fill="{PAPER}"/>', arch(320, 320, 440, 296, WALL), text(320, 84, 15, 40, INK, 'middle', 'font-weight="700"')]
for cx, p, a in ((226, 3, 2), (414, 5, 2)):
    b += [arch(cx, 320, 140, 190, NO), text(cx, 192, p, 28, '#fffdf7', 'middle', 'font-weight="700"'), text(cx, 270, a, 44, '#fffdf7', 'middle', 'font-weight="700"')]
save('play-still.svg', 640, 340, b, 'The hall of 15 with the two small halls of 3 and 5 inside, both dark, both with gate 2')
