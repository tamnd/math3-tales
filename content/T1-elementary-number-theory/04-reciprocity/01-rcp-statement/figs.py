"""The pictures of T1 4.1: a house full of rope, the two books in one table, and a question that is turned around."""
from math import cos, radians, sin

from kit import GOLD, INK, PAPER, RED, SKIN, SOFT, WOOD, cat, line, person, save, text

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


def pebble(x, y, yes, r=11):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{YES if yes else NO}" stroke="{INK}" stroke-width="2"/>'


def fog(x, y, w, h, o=.8):
    return f'<g fill="#eef0ee" opacity="{o}">'+''.join(f'<ellipse cx="{x+w*((i*37) % 100)/100:.0f}" cy="{y+h*((i*61) % 100)/100:.0f}" rx="{w*.16+i % 3*14:.0f}" ry="{h*.24+i % 4*4:.0f}"/>' for i in range(12))+'</g>'


def opens(a, p): return a % p in {x*x % p for x in range(1, p)}


def heads(*cs):
    return '<defs>'+''.join(f'<marker id="h{c[1:]}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="{c}"/></marker>' for c in cs)+'</defs>'


P, Q = [3, 5, 11, 13, 73], [7, 17, 19, 23, 383]


# ---- 1: the kitchen full of rope
def coat(x, y, c, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="0" r="3" fill="{INK}"/><path d="M0 2 C-12 8 -15 16 -17 62 H17 C15 16 12 8 0 2 Z" fill="{c}" stroke="{INK}" stroke-width="1.3"/><path d="M0 6 V62 M-13 14 L-19 48 M13 14 L19 48" stroke="{INK}" stroke-width="1"/></g>'


b = [f'<rect width="720" height="420" fill="{WALL}"/><rect y="344" width="720" height="76" fill="#cdb38a"/>', line(0, 344, 720, 344, INK, 1.5)]
b += [line(0, 372, 720, 372, '#b99c70', 1.4), line(0, 400, 720, 400, '#b99c70', 1.4)]
# shelves with coils
b += [f'<rect x="24" y="{y}" width="230" height="9" fill="{WOOD}" stroke="{INK}" stroke-width="1"/>' for y in (104, 184)]
b += [coil(x, 104, .8, 3) for x in (66, 139, 212)]+[coil(x, 184, .8, 4) for x in (66, 139, 212)]
# the window with the fog
b += [f'<rect x="300" y="44" width="130" height="112" fill="#cfdde0" stroke="{INK}" stroke-width="5"/><path d="M302 110 C340 84 380 92 428 74 V154 H302 Z" fill="{HILL2}"/>', '<g fill="#f3f4f2"><ellipse cx="330" cy="142" rx="27" ry="11"/><ellipse cx="372" cy="136" rx="34" ry="12"/><ellipse cx="406" cy="144" rx="20" ry="9"/></g>', line(365, 44, 365, 156, INK, 3)]
# three coats, far apart
b += [coat(478, 62, '#4d6b7a'), coat(562, 62, '#7a5638'), coat(646, 62, '#6b7a4d')]
# the stairs with the rope on them
b += [f'<path d="M560 344 V306 H600 V268 H640 V230 H680 V192 H720 V344 Z" fill="#b08a5b" stroke="{INK}" stroke-width="1.6"/>']
b += [strand('M720 178 H672 V216 H632 V254 H592 V292 H550 V350 C520 366 470 366 420 350', 12)]
# the chair with the keeper
b += [f'<path d="M352 392 V318 H408 V392 M352 318 V236" fill="none" stroke="{WOOD}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>', pirra(386, 390, 1.35, 1, -24), strand('M436 322 C440 338 430 346 420 350', 12)]
b += [coil(494, 408, 1.0, 3), person('oliver', 108, 398, 1.15, 1, 20), person('alice', 178, 402, 1.15, 1, 8), person('abel', 268, 396, 1.12, 1, -50), cat(560, 408, .9, INK, -1)]
save('1-house.svg', 720, 420, b, 'A kitchen full of rope: coils on the shelves, rope down the stairs; the keeper with a plaited beard sits on a chair and plaits; three coats hang far apart; Oliver, Alice, the professor and the cat; in the window fog in a valley')

# ---- 2: the two books
b = [f'<rect width="640" height="430" fill="{PAPER}"/>']
X, Y, W, H = 110, 84, 98, 64
for j, q in enumerate(Q): b += [text(X+j*W+W/2, Y-16, q, 26, '#5c7f4a', 'middle', 'font-weight="700"')]
for i, p in enumerate(P):
    b += [text(X-20, Y+i*H+H/2+9, p, 26, '#7a5638', 'end', 'font-weight="700"')]
    for j, q in enumerate(Q):
        a, c = opens(q, p), opens(p, q)
        red = q != 383 and a != c
        b += [f'<rect x="{X+j*W}" y="{Y+i*H}" width="{W}" height="{H}" fill="{"#f6d9cc" if red else "#f4efe0" if q != 383 else "#fffdf7"}" stroke="{SOFT}" stroke-width="1.4"/>', pebble(X+j*W+30, Y+i*H+H/2, a, 13)]
        b += [pebble(X+j*W+68, Y+i*H+H/2, c, 13) if q != 383 else f'<circle cx="{X+j*W+68}" cy="{Y+i*H+H/2}" r="13" fill="none" stroke="#a39c8a" stroke-width="2" stroke-dasharray="4 4"/>']
b += [f'<rect x="{X+j*W+3}" y="{Y+i*H+3}" width="{W-6}" height="{H-6}" rx="7" fill="none" stroke="{RED}" stroke-width="3.4"/>' for i, p in enumerate(P) for j, q in enumerate(Q) if q != 383 and opens(p, q) != opens(q, p)]
b += [line(X+4*W, Y-44, X+4*W, Y+5*H+8, INK, 2.2)]
save('2-table.svg', 640, 430, b, 'A table with the rows 3, 5, 11, 13, 73 and the columns 7, 17, 19, 23, 383, with two pebbles in each field, white for yes and black for no; the six fields in the rows 3 and 11 and the columns 7, 19, 23 have a red frame; in the last column the second pebble is missing')


# ---- 3: turning the question around
def ask(x, y, a, p, c, yes=None, w=150):
    """A gate with the number a in a hall counted by p."""
    g = f'<rect x="{x}" y="{y}" width="{w}" height="62" rx="12" fill="#fff" stroke="{c}" stroke-width="2.4"/>'+text(x+38, y+41, a, 27, INK, 'middle', 'font-weight="700"')+f'<path d="M{x+72} {y+16} v30 M{x+66} {y+22} v18" stroke="{c}" stroke-width="2.6"/>'+text(x+w-36, y+41, p, 27, c, 'middle', 'font-weight="700"')
    return g+(pebble(x+w+26, y+31, yes, 14) if yes is not None else '')


G, B = '#5c7f4a', '#7a5638'
b = [heads(INK, RED), f'<rect width="720" height="286" fill="{PAPER}"/>', text(66, 172, 219, 40, INK, 'middle', 'font-weight="700"')]
b += [f'<path d="M100 146 C124 130 128 104 140 98" fill="none" stroke="{INK}" stroke-width="2.4" marker-end="url(#h{INK[1:]})"/>', f'<path d="M100 172 C124 190 128 220 140 226" fill="none" stroke="{INK}" stroke-width="2.4" marker-end="url(#h{INK[1:]})"/>']
for y, a, rest, red in ((66, 3, 2, True), (196, 73, 18, False)):
    b += [ask(146, y, a, 383, G, opens(a, 383)), ask(400, y, rest, a, B, opens(rest, a)), f'<path d="M352 {y+31} H392" fill="none" stroke="{RED if red else INK}" stroke-width="3" marker-end="url(#h{(RED if red else INK)[1:]})"/>']
    b += [text(475, y-12, f'383 − {(383-rest)//a}·{a} = {rest}', 21, '#6b655a')]
    b += [f'<path d="M612 {y+20} H660 M612 {y+42} H660" stroke="{RED if red else INK}" stroke-width="4"/>'+(f'<path d="M650 {y+8} L622 {y+54}" stroke="{RED}" stroke-width="4"/>' if red else '')]
save('3-turn.svg', 720, 286, b, 'The number 219 is split into 3 and 73; gate 3 in the hall of 383 becomes gate 2 in the hall of 3 with the opposite answer, gate 73 in the hall of 383 becomes gate 18 in the hall of 73 with the same answer; both answers on the left are yes')

# ---- the still picture of the play
b = [f'<rect width="640" height="300" fill="{PAPER}"/><path d="M0 230 C60 120 200 90 290 230 V300 H0 Z" fill="{HILL}"/><path d="M350 230 C440 90 590 110 640 220 V300 H350 Z" fill="{HILL2}"/><rect y="228" width="640" height="72" fill="#e9ebe8"/>', fog(210, 196, 220, 60, .95)]
b += [pirra(110, 262, 1.1, 1, 24), quenna(530, 262, 1.1, -1, 20)]
for x, a, p, c, yes in ((214, 7, 11, B, False), (426, 11, 7, G, None)):
    b += [f'<path d="M{x-58} 208 V104 a58 58 0 0 1 116 0 V208 Z" fill="#d9d2c3" stroke="{INK}" stroke-width="2.4"/><path d="M{x-34} 208 V122 a34 34 0 0 1 68 0 V208 Z" fill="#6f675a" stroke="{INK}" stroke-width="2"/>', text(x, 172, a, 36, PAPER, 'middle', 'font-weight="700"'), text(x, 80, p, 28, c, 'middle', 'font-weight="700"')]
    b += [pebble(x, 236, yes, 14) if yes is not None else f'<circle cx="{x}" cy="236" r="16" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'+text(x, 243, '?', 21, RED, 'middle', 'font-weight="700"')]
save('play-still.svg', 640, 300, b, 'Two hills with fog between them; on the left Pirrakarr beside gate 7 in the hall of 11 with a black pebble, on the right Quennadom beside gate 11 in the hall of 7 with a question mark')
