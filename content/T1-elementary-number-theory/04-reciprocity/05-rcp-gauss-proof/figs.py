"""The pictures of T1 4.5: the plaits, the chord and the turned chord, and the gate of the yard."""
from math import cos, pi, radians, sin

from kit import BLUE, GOLD, INK, PAPER, RED, SKIN, SOFT, WOOD, cat, person, save, text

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


def strand(d, w=11):
    """A thick rope along a path."""
    return f'<path d="{d}" fill="none" stroke="{DARK}" stroke-width="{w}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{ROPE}" stroke-width="{w-3}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{DARK}" stroke-width="{w-3}" stroke-dasharray="1.6 7"/>'


def fog(x, y, w, h, o=.8):
    return f'<g fill="#eef0ee" opacity="{o}">'+''.join(f'<ellipse cx="{x+w*((i*37) % 100)/100:.0f}" cy="{y+h*((i*61) % 100)/100:.0f}" rx="{w*.16+i % 3*14:.0f}" ry="{h*.24+i % 4*4:.0f}"/>' for i in range(12))+'</g>'


def heads(*cs):
    return '<defs>'+''.join(f'<marker id="h{c[1:]}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="{c}"/></marker>' for c in cs)+'</defs>'


BLUEW, REDW = '#4f7fb0', '#c8553d'


def way(k, p): return sin(2*pi*k/p), -cos(2*pi*k/p)


def sock(x, y, c, s=1.0):
    return f'<path transform="translate({x:.1f} {y:.1f}) scale({s})" d="M-9 -16 H5 V1 C10 4 16 6 16 11 C16 16 8 17 2 14 C-4 11 -9 8 -9 2 Z" fill="{c}" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"/>'


def peg(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-6 0 L-4 -26 L-1 -34 L-1 0 Z M6 0 L4 -26 L1 -34 L1 0 Z" fill="#dcb983" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"/><path d="M-6 -20 h12" stroke="{INK}" stroke-width="2.4"/></g>'


def plait(x, y, cols, h=150, w=21):
    """Three strands that hang down from y, each with a bit of coloured wool at its loose end."""
    n, out = 60, []
    def at(k, t): return x+w*sin(2*pi*(t*1.5+k/3)), y+h*t
    segs = sorted((cos(2*(2*pi*((i+.5)/n*1.5+k/3))), i, k) for i in range(n) for k in range(3))
    for _, i, k in segs:
        (a, b1), (c, d) = at(k, i/n), at(k, (i+1.12)/n)
        out += [f'<path d="M{a:.1f} {b1:.1f} L{c:.1f} {d:.1f}" stroke="{DARK}" stroke-width="15" stroke-linecap="butt"/><path d="M{a:.1f} {b1:.1f} L{c:.1f} {d:.1f}" stroke="{ROPE}" stroke-width="11" stroke-linecap="round"/>']
    ends = sorted((at(k, 1)[0], k) for k in range(3))
    for j, (ex, _) in enumerate(ends):
        c, fx = cols[j], x+(j-1)*34
        out += [f'<path d="M{ex:.1f} {y+h-2} Q{ex:.1f} {y+h+22} {fx} {y+h+44}" fill="none" stroke="{DARK}" stroke-width="13" stroke-linecap="round"/><path d="M{ex:.1f} {y+h-2} Q{ex:.1f} {y+h+22} {fx} {y+h+44}" fill="none" stroke="{ROPE}" stroke-width="9" stroke-linecap="round"/>']
        out += [f'<rect x="{fx-9}" y="{y+h+34}" width="18" height="11" rx="4" fill="{REDW if c == 1 else BLUEW}" stroke="{INK}" stroke-width="1.4"/>', text(fx, y+h+78, c, 26, REDW if c == 1 else BLUEW, 'middle', 'font-weight="700"')]
    return ''.join(out)


# ---- 1: the plaits
b = [f'<rect width="720" height="420" fill="{PAPER}"/>', f'<path d="M532 24 V396" stroke="{SOFT}" stroke-width="1.6"/>', f'<rect x="24" y="18" width="484" height="26" rx="6" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/><rect x="556" y="18" width="140" height="26" rx="6" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>']
for x, cols, e in ((104, (1, 1, 4), 1), (266, (1, 4, 1), 1), (428, (4, 1, 1), 1), (626, (1, 1, 1), 3)):
    b += [plait(x, 44, cols), f'<path d="M{x} 284 V318" stroke="{INK}" stroke-width="3" marker-end="url(#h{INK[1:]})"/>', f'<circle cx="{x}" cy="352" r="24" fill="{YES if e == 1 else "#f4dfb0"}" stroke="{INK}" stroke-width="2.4"/>', text(x, 361, e, 28, INK, 'middle', 'font-weight="700"')]
    if e == 1: b += [f'<path d="M{x-34} 380 L{x+34} 322" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>']
b = [heads(INK)]+b+[f'<path d="M104 392 V402 H428 V392" fill="none" stroke="{RED}" stroke-width="2.6"/>']
save('1-plait.svg', 720, 420, b, 'Four plaits of three strands with coloured wool at the ends; the first three have the numbers 1 1 4, 1 4 1 and 4 1 1, all come out at 1 and are crossed out together; the fourth one has 1 1 1, comes out at 3 and stays')

# ---- 2: the chord and the turned chord
b = [heads(INK, RED), f'<rect width="720" height="380" fill="{PAPER}"/>', f'<path d="M360 24 V356" stroke="{SOFT}" stroke-width="1.4"/>']
for ox, white, sy in ((180, (1, 4), 278), (540, (2, 3), 82)):
    oy, dx = 190, -20 if ox < 300 else 24
    for k in range(5):
        x, y = way(k, 5)
        b += [sock(ox+146*x, oy+8+146*y, '#d9d2c3' if k == 0 else '#fffdf7' if k in white else '#57544d'), text(round(ox+146*x-25, 1), round(oy+14+146*y, 1), k, 22, INK, 'middle', 'font-weight="700"')]
    px, py = ox, sy
    for k in range(1, 5):
        s = 1 if k in white else -1
        x, y = px+s*82*way(k, 5)[0], py+s*82*way(k, 5)[1]
        c = INK if s > 0 else RED
        b += [f'<path d="M{px:.1f} {py:.1f} L{x:.1f} {y:.1f}" stroke="{c}" stroke-width="4.4" marker-end="url(#h{c[1:]})"/>']
        px, py = x, y
    b += [f'<path d="M{ox+dx} {sy} V{py:.1f} m-7 0 h14 M{ox+dx-7} {sy} h14" fill="none" stroke="{BLUE}" stroke-width="2.4"/>', f'<circle cx="{ox}" cy="{sy}" r="7" fill="{PAPER}" stroke="{INK}" stroke-width="2.6"/>', text(ox+dx*3//2, 198, '2.236' if ox < 300 else '−2.236', 22, BLUE, 'end' if dx < 0 else 'start', 'font-weight="700"')]
save('2-turned.svg', 720, 380, b, 'Two rings with socks 0 to 4; on the left 1 and 4 are white, and the walk ends 2.236 ahead; on the right 2 and 3 are white and 1 and 4 are dark, and the walk ends 2.236 behind')

# ---- 3: the gate of the yard
b = ['<rect width="720" height="420" fill="#dfe6e2"/>', f'<path d="M0 210 Q140 130 300 196 Q430 150 720 214 V420 H0 Z" fill="{HILL2}"/>', fog(-20, 150, 420, 90, .85), f'<path d="M0 316 Q360 292 720 318 V420 H0 Z" fill="{HILL}"/>']
# the house at the right with the rope around it
b += [f'<path d="M548 318 V120 H740 V322 Z" fill="{WALL}" stroke="{INK}" stroke-width="2"/><path d="M530 124 L640 48 H740 V124 Z" fill="#a8573d" stroke="{INK}" stroke-width="2"/><rect x="628" y="196" width="58" height="60" fill="#c9d8dc" stroke="{INK}" stroke-width="3"/><path d="M657 196 V256 M628 226 H686" stroke="{INK}" stroke-width="2.4"/>']
b += [strand('M546 160 Q640 172 740 162', 9)]+[peg(566+i*30, 184, .62) for i in range(6)]+[strand('M546 284 Q640 296 740 286', 9)]+[peg(566+i*30, 308, .62) for i in range(6)]
# the wall and the open gate
for x in (-10, 226): b += [f'<path d="M{x} 330 V206 H{x+(74 if x < 0 else 120)} V330 Z" fill="{STONE}" stroke="{INK}" stroke-width="2"/>']+[f'<path d="M{x+2} {230+i*25} H{x+(72 if x < 0 else 118)}" stroke="#b3ab9b" stroke-width="1.6"/>' for i in range(4)]
b += [f'<rect x="{x}" y="184" width="22" height="148" fill="#b9b09f" stroke="{INK}" stroke-width="2"/><path d="M{x-4} 184 h30 l-15 -16 Z" fill="#b9b09f" stroke="{INK}" stroke-width="2"/>' for x in (56, 210)]
# the drum and Pirrakarr
b += [f'<ellipse cx="100" cy="330" rx="24" ry="50" fill="#8a6a3a" stroke="{INK}" stroke-width="2.4"/><path d="M100 280 H128 A24 50 0 0 1 128 380 H100" fill="{WOOD}" stroke="{INK}" stroke-width="2.4"/><ellipse cx="100" cy="330" rx="24" ry="50" fill="#cfa873" stroke="{INK}" stroke-width="2.4"/><circle cx="100" cy="330" r="6" fill="{INK}"/><path d="M100 280 V262" stroke="{INK}" stroke-width="4"/>']
b += [pirra(186, 388, 1.35, 1, 24), quenna(420, 392, 1.35, -1, 26, True), person('oliver', 520, 396, 1.0, -1, 60), person('alice', 618, 398, 1.05, -1, 20), cat(306, 398, .85, INK, 1)]
b += [f'<circle cx="{x}" cy="{y}" r="24" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>' for x, y in ((262, 166), (344, 146))]
b += [f'<path d="M250 186 L236 214 L266 188 Z M356 167 L376 196 L340 170 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/><circle cx="262" cy="166" r="22.6" fill="{PAPER}"/><circle cx="344" cy="146" r="22.6" fill="{PAPER}"/>']
b += [f'<path d="M262 180 V166" stroke="#6b4a2a" stroke-width="4"/><circle cx="262" cy="160" r="11" fill="#5c7f4a" stroke="{INK}" stroke-width="1.2"/>']+[f'<path d="M{334+i*8} {136-i*2} q9 10 0 22" fill="none" stroke="{RED}" stroke-width="3" stroke-linecap="round"/>' for i in range(3)]
save('3-gate.svg', 720, 420, b, 'In the gate of a yard stands Pirrakarr with his empty drum and argues with Quennadom, who has pushed back her scarf; his bubble shows a tree, hers shows sound; Oliver, Alice and the cat look on, and the rope hangs on pegs around the house')

# ---- the still picture of the play
b = [heads(RED), f'<rect width="640" height="300" fill="{PAPER}"/>']
for ox, white, u in ((165, (1, 4), -1), (475, (2, 3), 1)):
    b += [f'<circle cx="{ox}" cy="150" r="98" fill="{WALL}" stroke="{INK}" stroke-width="2"/>']
    for k in range(5):
        x, y = way(k, 5)
        b += [f'<circle cx="{ox+98*x:.1f}" cy="{150+98*y:.1f}" r="14" fill="{ROPE if k == 0 else YES if k in white else NO}" stroke="{INK}" stroke-width="2"/>', text(round(ox+126*x, 1), round(158+126*y, 1), k, 22, INK, 'middle', 'font-weight="700"')]
    b += [f'<path d="M{ox} {150-u*46} V{150+u*46}" stroke="{RED}" stroke-width="7" marker-end="url(#h{RED[1:]})"/>']
b += [f'<path d="M296 150 H340" stroke="{INK}" stroke-width="3"/><path d="M336 142 L350 150 L336 158 Z" fill="{INK}"/>', text(320, 134, '·3', 24, INK, 'middle', 'font-weight="700"')]
save('play-still.svg', 640, 300, b, 'Two rings with the places 0 to 4; on the left 1 and 4 are white and an arrow points up, on the right 2 and 3 are white and the arrow points down; between them stands times 3')
