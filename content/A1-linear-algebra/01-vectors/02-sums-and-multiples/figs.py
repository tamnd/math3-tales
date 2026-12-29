"""The pictures of A1 1.2. On the plans of the platform one paving stone is 100 newtons, east is right and north is up."""
from math import cos, hypot, radians, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, line, person, save, text

STONE, DARK, FLOOR, JOINT, SUM = '#c9c5ba', '#8f8b80', '#ebe6d8', '#d6cfbd', '#2f7d4f'


def gull(x, y, s=1.0, look=1):
    """A standing gull; (x, y) is the place of its feet."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look:.2f} {s:.2f})"><path d="M-3 0 V-7 M3 0 V-7" stroke="{GOLD}" stroke-width="2"/><path d="M-22 -14 C-10 -24 4 -24 11 -20 C14 -10 0 -4 -8 -7 Z" fill="#fff" stroke="{INK}" stroke-width="1.2"/>'
            f'<path d="M-25 -15 C-12 -21 -2 -20 4 -15 C-6 -10 -14 -12 -25 -15 Z" fill="#8c979e"/><circle cx="11" cy="-25" r="7" fill="#fff" stroke="{INK}" stroke-width="1.2"/><path d="M17 -27 L27 -24 L17 -22 Z" fill="{GOLD}"/><circle cx="13" cy="-27" r="1.4" fill="{INK}"/></g>')


def surveyor(x, y, s=1.0, look=1):
    """The statue of the First Surveyor on his sledge; (x, y) is the middle of the runners."""
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})">'
    g += f'<path d="M-62 -4 C-40 2 44 2 66 -4 C72 -8 74 -14 72 -20" fill="none" stroke="{WOOD}" stroke-width="8" stroke-linecap="round"/><rect x="-56" y="-20" width="112" height="12" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/>'
    g += f'<rect x="-40" y="-38" width="80" height="18" fill="{STONE}" stroke="{DARK}" stroke-width="1.6"/>'
    g += f'<path d="M-32 -38 C-38 -96 -30 -140 -15 -154 L15 -154 C30 -140 36 -96 30 -38 Z" fill="{STONE}" stroke="{DARK}" stroke-width="2"/><path d="M-12 -150 C-20 -110 -18 -70 -16 -40 M8 -150 C12 -110 10 -70 12 -40 M-3 -128 C-5 -96 -4 -66 -2 -40" fill="none" stroke="{DARK}" stroke-width="1.6"/>'
    g += f'<path d="M12 -138 C26 -130 38 -120 44 -112" fill="none" stroke="{DARK}" stroke-width="15" stroke-linecap="round"/><path d="M12 -138 C26 -130 38 -120 44 -112" fill="none" stroke="{STONE}" stroke-width="12" stroke-linecap="round"/>'
    g += line(46, -196, 46, -39, DARK, 7)+line(46, -196, 46, -39, '#b9b4a6', 4)+''.join(line(43, -190+17*i, 49, -190+17*i, DARK, 1.4) for i in range(9))+f'<circle cx="45" cy="-112" r="7" fill="{STONE}" stroke="{DARK}"/>'
    g += f'<circle cx="0" cy="-170" r="17" fill="{STONE}" stroke="{DARK}" stroke-width="2"/><path d="M-27 -177 C-10 -184 12 -184 29 -176 L25 -172 C10 -178 -10 -178 -24 -172 Z" fill="{STONE}" stroke="{DARK}" stroke-width="1.6"/><path d="M-15 -180 C-14 -198 14 -198 15 -180 Z" fill="{STONE}" stroke="{DARK}" stroke-width="1.6"/>'
    return g+f'<path d="M3 -170 h3 M10 -170 h3 M8 -168 l4 5 l-4 1" fill="none" stroke="{DARK}" stroke-width="1.6"/></g>'


def grass(points):
    return [f'<path d="M{x} {y} q-3 -9 -7 -12 M{x} {y} q0 -10 1 -16 M{x} {y} q3 -8 8 -11" fill="none" stroke="{GREEN}" stroke-width="2"/>' for x, y in points]


def scene(w, h, floor):
    """The far bank with its poplars, the wall, the river and the platform."""
    b = [f'<rect width="{w}" height="{h}" fill="#eaf3f5"/>', f'<path d="M0 96 C{w*.2} 70 {w*.5} 88 {w*.7} 74 C{w*.85} 66 {w*.95} 74 {w} 70 V130 H0 Z" fill="#cbdab9"/>']
    for i in range(int(w/26)+1):
        x = 13+26*i
        if x // 26 != 5: b.append(f'<path d="M{x} 126 C{x-13} 106 {x-9} 62 {x} {44+5*sin(i*2.1):.0f} C{x+9} 62 {x+13} 106 {x} 126 Z" fill="{"#8fae78" if i % 2 else "#7f9f69"}"/>')
    b += [f'<rect y="112" width="{w}" height="26" fill="{STONE}"/>', line(0, 112, w, 112, DARK, 3), f'<rect y="138" width="{w}" height="{floor-138}" fill="#a9cfdd"/>']
    b += [f'<path d="M{x} {y} q7 -5 14 0 t14 0" fill="none" stroke="#fff" stroke-width="2"/>' for x, y in ((40, 160), (190, 176), (330, 156), (470, 180), (620, 160), (700, 184)) if x < w-30]
    b += [f'<rect y="{floor}" width="{w}" height="{h-floor}" fill="{FLOOR}"/>', f'<rect y="{floor-6}" width="{w}" height="8" fill="{DARK}"/>']
    for r, y in enumerate((floor+22, floor+52, floor+92)):
        if y < h: b.append(line(0, y, w, y, JOINT, 1.5+r*.4))
    b += [line(w/2+(x-w/2)*.55, floor+2, w/2+(x-w/2)*1.35, h, JOINT, 1.5) for x in range(-300, w+301, 90)]
    return b


# ---- 1: two men with their backs to each other
b = scene(760, 400, 218)
b += [surveyor(380, 352, 1.22), gull(378, 114, 1.05, -1)] + grass(((318, 356), (336, 358), (410, 358), (432, 357), (448, 353)))
b += [person('boris', 640, 356, 1.12, 1), person('magnus', 126, 356, 1.12, -1)]
b += [person('oliver', 244, 376, 1, 1, 48), person('alice', 516, 376, 1, -1, 40)]
save('1-statue.svg', 760, 400, b, 'A stone surveyor in a long cloak stands on a wooden sledge with a gull on his hat; a large man on the left and a large man on the right turn their backs on him and on each other; Oliver and Alice look up')


# ---- plans
def paving(w, h, k, ox, oy):
    b = [f'<rect width="{w}" height="{h}" fill="{FLOOR}"/>']
    b += [line(ox+i*k, 0, ox+i*k, h, JOINT, 1.2) for i in range(-60, 60) if 0 <= ox+i*k <= w]
    return b + [line(0, oy+i*k, w, oy+i*k, JOINT, 1.2) for i in range(-60, 60) if 0 <= oy+i*k <= h]


def ring(x, y, r=6):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PAPER}" stroke="{INK}" stroke-width="3"/>'


def giant(x, y, c, hair, a=0.0, s=1.0):
    """A big man from above who leans back on his rope; a is the direction in which he pulls."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) rotate({-a}) scale({s})">'
    g += f'<path d="M-14 -7 L-28 -3 M-14 7 L-28 3" stroke="{c}" stroke-width="8" stroke-linecap="round"/><circle cx="-29" cy="0" r="5.5" fill="#f0cba8"/><ellipse cx="-6" cy="0" rx="11" ry="21" fill="{c}" stroke="{INK}" stroke-width="1.4"/>'
    return g+f'<circle cx="-4" cy="0" r="10" fill="{hair}" stroke="{INK}" stroke-width="1.2"/></g>'


def dial(x, y, share, r=17):
    """A rope dial; share is the part of 2,000 newtons that its hand shows."""
    a = radians(225-270*share)
    g = f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r*.76:.1f}" fill="{PAPER}"/>'
    for i in range(5):
        t = radians(225-67.5*i); g += line(x+r*.58*cos(t), y-r*.58*sin(t), x+r*.7*cos(t), y-r*.7*sin(t), INK, 1.4)
    return g+line(x, y, x+r*.6*cos(a), y-r*.6*sin(a), RED, 2.4)+f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.2" fill="{INK}"/>'


def sledge(x, y, a=45):
    """The statue on its sledge from above."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) rotate({-a})"><path d="M-34 -17 H36 M-34 17 H36" stroke="{WOOD}" stroke-width="7" stroke-linecap="round"/><rect x="-28" y="-20" width="56" height="40" fill="#caa676" stroke="{INK}" stroke-width="1.2"/>'
    return g+f'<ellipse cx="0" cy="0" rx="17" ry="24" fill="{STONE}" stroke="{DARK}" stroke-width="2"/><ellipse cx="0" cy="0" rx="15" ry="15" fill="{STONE}" stroke="{DARK}" stroke-width="1.6"/><circle r="8.5" fill="{STONE}" stroke="{DARK}" stroke-width="1.6"/></g>'


k, ox, oy = 24, 156, 320
b = paving(520, 440, k, ox, oy)
b += [line(ox-60, oy+60, ox, oy, INK, 4), line(ox, oy, ox+10*k, oy, INK, 4), line(ox, oy, ox, oy-10*k, INK, 4)]
b += [sledge(ox-76, oy+76), ring(ox, oy, 8), dial(ox+5*k, oy, .5, 22), dial(ox, oy-5*k, .5, 22), dial(ox-26, oy+26, .707, 22)]
b += [giant(ox+10*k+30, oy, '#2d4f9e', '#26211f', 0, 1.15), giant(ox, oy-10*k-30, '#b8501e', '#d9b25a', 90, 1.15)]
b += [text(ox+5*k, oy-32, '1,000', 17, BLUE), text(ox+32, oy-5*k+6, '1,000', 17, RED, 'start'), text(ox+4, oy+52, '1,414', 17, SUM, 'start')]
b += [arrow(ox+34, oy-34, ox+130, oy-130, SUM, 2.5, 13), f'<rect x="{ox+186}" y="{oy-222}" width="46" height="46" fill="{STONE}" stroke="{DARK}" stroke-width="2"/>', f'<rect x="{ox+193}" y="{oy-215}" width="32" height="32" fill="none" stroke="{DARK}" stroke-width="1.4"/>']
save('2-dials.svg', 520, 440, b, 'The platform from above: one giant pulls to the east and one to the north, each with a dial that shows 1,000; both ropes meet in a ring, and the dial between the ring and the sledge shows 1,414')

k, ox, oy = 26, 74, 324
b = paving(430, 390, k, ox, oy)
E, N = ox+10*k, oy-10*k
b += [arrow(ox, oy, ox, N, '#e0a78a', 4, 14), arrow(ox, N, E, N, '#93b4f5', 4, 14), arrow(ox, oy, E, oy, BLUE, 5, 16), arrow(E, oy, E, N, RED, 5, 16), arrow(ox, oy, E, N, SUM, 5, 16)]
for i in range(1, 11): b += [text(ox+(i-.5)*k, oy+19, i, 13, BLUE), text(E+15, oy-(i-.5)*k+5, i, 13, RED)]
for i in range(1, 15):
    t = i/hypot(10, 10); x, y = ox+10*k*t, oy-10*k*t
    b.append(line(x-5, y-5, x+5, y+5, SUM, 2.4))
    if i in (5, 10, 14): b.append(text(x-14, y-8, i, 14, SUM))
b += [ring(ox, oy, 7), text(ox+4, oy+46, '(0, 0)', 14), text(E+6, N-14, '(10, 10)', 15, SUM)]
save('3-stones.svg', 430, 390, b, 'On the paving: ten stones east and then ten north end on the same stone as ten north and then ten east; the straight way between start and end is a little longer than fourteen stones')

k, ox, oy = 17, 60, 212
b = [f'<rect width="470" height="276" fill="{PAPER}"/>']
E = ox+10*k
b += [f'<circle cx="{E}" cy="{oy}" r="{10*k}" fill="none" stroke="{SOFT}" stroke-width="2" stroke-dasharray="3 6"/>', arrow(ox, oy, E, oy, BLUE, 5, 15)]
for turn, n, dx, dy, where in ((0, '2,000', 10, 6, 'start'), (60, '1,732', 8, -8, 'start'), (90, '1,414', 0, -12, 'middle'), (120, '1,000', -8, -10, 'end')):
    x, y = E+10*k*cos(radians(turn)), oy-10*k*sin(radians(turn))
    b += [line(ox, oy, x, y, SUM, 1.8, 'stroke-dasharray="6 5"') if turn else '', arrow(E, oy, x, y, RED if turn in (0, 90) else '#e0a78a', 4, 13), f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{SUM}"/>', text(x+dx, y+dy, n, 16, SUM, where)]
b += [arrow(E, oy+13, ox+9, oy+13, '#e0a78a', 4, 13), ring(ox, oy, 7), text(ox-2, oy+36, '0', 16, SUM)]
save('4-swing.svg', 470, 276, b, 'From the end of the first arrow a second one of the same length swings on a circle; the distance of its end from the start is 2,000 straight ahead, 1,732 at 60 degrees, 1,414 at a right angle, 1,000 at 120 degrees and 0 when it points back')

# ---- 5: shoulder to shoulder
b = scene(760, 400, 218)
b += [f'<rect x="312" y="338" width="44" height="30" fill="{STONE}" stroke="{DARK}" stroke-width="2"/>', surveyor(216, 354, 1.22), gull(214, 116, 1.05)]
b += [line(302, 328, 462, 318, INK, 4), person('magnus', 566, 350, 1.12, 1, 220), person('boris', 622, 362, 1.12, 1, 214)]
b += [line(462, 318, 538, 246, INK, 3.5), line(462, 318, 592, 262, INK, 3.5), f'<circle cx="462" cy="318" r="6" fill="{PAPER}" stroke="{INK}" stroke-width="3"/>', dial(424, 320, .99, 21)]
b += [person('oliver', 378, 394, .92, 1, 38), person('alice', 700, 392, .92, -1, 24), person('sorrel', 64, 384, .95, 1, 30)]
save('5-together.svg', 760, 400, b, 'The two giants stand shoulder to shoulder and pull at one ring; the stone surveyor has moved on his sledge to the base in the middle, and the gull still sits on his hat; Oliver reads the dial')

# ---- 6: the bag on the rope
b = []
for x0, half, w in ((20, 60, 1.0), (330, 80, 2.88)):
    cx, y = x0+135, 60 if half == 60 else 60
    L = 118; dx, dy = L*sin(radians(half)), L*cos(radians(half)); u = 34
    b += [line(cx, y+dy, cx-dx, y, INK, 3.5), line(cx, y+dy, cx+dx, y, INK, 3.5)]
    b += [f'<circle cx="{cx+s*dx:.1f}" cy="{y}" r="8" fill="#f0cba8" stroke="{INK}" stroke-width="1.2"/>'+line(cx+s*(dx+8), y, cx+s*(dx+26), y+8, BLUE if s > 0 else RED, 13) for s in (-1, 1)]
    by = y+dy
    b += [line(cx, by, cx, by+18, INK, 2.5), f'<path d="M{cx-24} {by+18:.1f} H{cx+24} L{cx+30} {by+66:.1f} H{cx-30} Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/>', f'<path d="M{cx-12} {by+18:.1f} C{cx-10} {by+4:.1f} {cx+10} {by+4:.1f} {cx+12} {by+18:.1f}" fill="none" stroke="{INK}" stroke-width="2"/>']
    # the two pulls and their sum, drawn below: the sum has the same length in both halves
    px, py = cx, 268; a = u*w
    ex, ey = a*sin(radians(half)), a*cos(radians(half))
    b += [arrow(px, py, px-ex, py-ey, RED, 3.5, 12), arrow(px, py, px+ex, py-ey, BLUE, 3.5, 12), line(px-ex, py-ey, px, py-2*ey, '#93b4f5', 1.6, 'stroke-dasharray="4 4"'), line(px+ex, py-ey, px, py-2*ey, '#e0a78a', 1.6, 'stroke-dasharray="4 4"'), arrow(px, py, px, py-2*ey, SUM, 3.5, 11)]
save('6-bag.svg', 620, 290, b, 'A bag hangs from the middle of a rope between two hands: with a bent rope the two pulls are as long as their sum, and with a flat rope they are much longer although the sum is the same')

k, ox, oy = 13, 96, 196
b = paving(420, 250, k, ox, oy)
b += [f'<rect x="{ox+9*k}" y="{oy-13*k}" width="{4*k}" height="{4*k}" fill="{STONE}" stroke="{DARK}" stroke-width="2"/>', sledge(ox-22, oy+22), arrow(ox, oy, ox+10*k, oy, BLUE, 4, 13), arrow(ox, oy, ox, oy-10*k, RED, 4, 13), arrow(ox, oy, ox+10*k, oy-10*k, SUM, 3.5, 12)]
b += [ring(ox, oy, 6), giant(ox+10*k+26, oy, '#2d4f9e', '#26211f', 0, .9), giant(ox, oy-10*k-26, '#b8501e', '#d9b25a', 90, .9), dial(350, 60, .707, 34), text(350, 114, '1,414', 18, SUM)]
save('play-still.svg', 420, 250, b, 'The two giants pull at a right angle; the dial shows 1,414')
