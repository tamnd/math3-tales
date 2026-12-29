"""The pictures of A1 1.4. Each rope is ten paces long, and its shadow on the wall is computed from the direction of the road."""
import re
from math import cos, hypot, radians, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SKIN, SOFT, WOOD, arrow, line, person, save, text

MUD, BANK, WALL, SHADE, SUM = '#c9ae8a', '#b9cf9f', '#f6f3ea', '#aaa79f', '#2f7d4f'
IVO = ('edmund', dict(coat='#4d7c5a', hair='#3a2a20', h=138))


def grey(s, dy):
    """The shadow of a drawing on the wall."""
    return f'<g transform="translate(0 {dy})">'+re.sub(r'(fill|stroke)="#[0-9a-fA-F]+"', rf'\1="{SHADE}"', s)+'</g>'


def lamp(x, y, c):
    return f'<rect x="{x-8}" y="{y-24}" width="16" height="22" rx="3" fill="{c}" stroke="{INK}" stroke-width="1.4"/><path d="M{x-10} {y-24} L{x} {y-34} L{x+10} {y-24} Z" fill="{INK}"/><path d="M{x-10} {y} H{x+10}" stroke="{INK}" stroke-width="4"/>'


def basket(x, y):
    g = ''.join(f'<circle cx="{x+dx}" cy="{y-19+dy}" r="5.5" fill="{RED}" stroke="{INK}" stroke-width=".8"/>' for dx, dy in ((-10, 1), (0, -2), (10, 1), (-5, -6), (5, -6)))
    return g+f'<path d="M{x-18} {y-18} H{x+18} L{x+13} {y} H{x-13} Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.3"/><path d="M{x-16} {y-11} H{x+16} M{x-14} {y-5} H{x+14}" stroke="#7c5d38" stroke-width="1.2"/>'


def cart(x, y, sunk, baskets=3):
    """The cart from the side; x is the ring at its front and y the ground. Each wheel is sunk by so much."""
    y0 = y-34+sunk
    g = person('clara', x-138, y0+8, .9, 1, 26)+f'<path d="M{x-170} {y0-34} L{x-40} {y0-62}" stroke="{WOOD}" stroke-width="6" stroke-linecap="round"/>'
    g += ''.join(lamp(x-104+i*20, y0-20, c) for i, c in enumerate((RED, GREEN, GOLD)))+''.join(basket(x-70+30*i, y0-20) for i in range(baskets))
    g += f'<path d="M{x-176} {y0-26} H{x} V{y0} H{x-168} Z" fill="#a87c4c" stroke="{INK}" stroke-width="1.6"/><path d="M{x-172} {y0-13} H{x}" stroke="#7c5d38" stroke-width="1.4"/>'
    cx, cy, r = x-92, y-34+sunk, 34
    g += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="6"/>'+''.join(line(cx-r*cos(radians(a)), cy-r*sin(radians(a)), cx+r*cos(radians(a)), cy+r*sin(radians(a)), INK, 3) for a in (10, 55, 100, 145))
    return g+f'<circle cx="{cx}" cy="{cy}" r="6" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/><circle cx="{x+5}" cy="{y0-8}" r="5" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'


def donkey(x, y, s=1.0, up=False):
    """Madam, sitting beside the road or walking."""
    c, d = '#9a948c', '#6f6a64'
    g = f'<g transform="translate({x} {y}) scale({s})">'
    if up:
        g += ''.join(f'<path d="M{a} -36 L{b} 0" stroke="{d}" stroke-width="8" stroke-linecap="round"/>' for a, b in ((-26, -34), (-18, -12), (24, 18), (30, 40)))
        g += f'<path d="M-36 -62 C-10 -70 14 -66 34 -66 L62 -100 L74 -84 L46 -36 C20 -26 -14 -28 -36 -34 Z" fill="{c}" stroke="{INK}" stroke-width="1.5"/><path d="M-37 -56 q-14 12 -10 30" fill="none" stroke="{d}" stroke-width="4"/>'
        hx, hy = 66, -96
    else:
        g += f'<path d="M-34 0 C-46 -40 -22 -62 6 -72 L22 -100 L42 -90 C36 -60 30 -30 26 0 Z" fill="{c}" stroke="{INK}" stroke-width="1.5"/><path d="M-10 0 C-14 -22 -34 -24 -36 -4 M16 -38 L20 -2" fill="none" stroke="{d}" stroke-width="7" stroke-linecap="round"/><path d="M-40 -2 q-16 0 -20 -12" fill="none" stroke="{d}" stroke-width="4"/>'
        hx, hy = 30, -98
    g += f'<path d="M{hx-10} {hy-6} L{hx-14} {hy-44} L{hx} {hy-14} Z M{hx+2} {hy-12} L{hx+8} {hy-46} L{hx+14} {hy-8} Z" fill="{c}" stroke="{INK}" stroke-width="1.4"/>'
    g += f'<path d="M{hx-14} {hy-4} C{hx-8} {hy-22} {hx+14} {hy-20} {hx+20} {hy-6} L{hx+38} {hy+18} C{hx+36} {hy+30} {hx+22} {hy+30} {hx+14} {hy+22} C{hx} {hy+18} {hx-12} {hy+12} {hx-14} {hy-4} Z" fill="{c}" stroke="{INK}" stroke-width="1.5"/>'
    return g+f'<path d="M{hx+4} {hy-3} h9" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/><circle cx="{hx+31}" cy="{hy+17}" r="1.8" fill="{INK}"/></g>'


def road(w, h, top, ground, bank):
    b = [f'<rect width="{w}" height="{h}" fill="#f7dfb4"/>', f'<rect y="{top}" width="{w}" height="{ground-top}" fill="{WALL}"/>', line(0, top, w, top, SOFT, 7)]
    b += [f'<rect y="{ground}" width="{w}" height="{bank-ground}" fill="{MUD}"/>', f'<path d="M0 {bank-22} H{w} M0 {bank-44} H{w}" stroke="#a88c67" stroke-width="7"/>']
    edge = ' '.join(f'Q{x+20} {bank-9+4*(x//40 % 2)} {x+40} {bank}' for x in range(0, w, 40))
    b += [f'<path d="M0 {bank} {edge} V{h} H0 Z" fill="{BANK}"/>']
    return b+[f'<path d="M{x} {y} q-3 -8 -6 -11 M{x} {y} q0 -9 1 -14 M{x} {y} q3 -7 7 -10" fill="none" stroke="{GREEN}" stroke-width="1.8"/>' for x, y in ((30, bank+40), (225, bank+90), (430, bank+34), (645, bank+70), (700, bank+30), (470, bank+112)) if x < w and y < h]


# ---- 1: the cart in the rut, and the wall behind it
RX, G, FOOT, REACH = 330, 262, 176, 250          # the ring, the ground of the road, the foot of the wall, ten paces
b = road(760, 440, 22, FOOT, 292)
c = cart(RX, G, 16)
ox, ax = RX+REACH, RX+REACH*.8
al, iv, ol = person('alice', ax, 352, .92, -1, 30), person(IVO, RX, 414, .92, 1, 84), person('oliver', ox, G+10, .92, -1, 20)
b += [grey(c, FOOT-G-12), grey(ol, FOOT-G-12), grey(person('alice', ax, 246, .92, -1, 30), FOOT-G-6), grey(person(IVO, RX-34, 238, .92, 1, 4), FOOT-G)]
b += [line(RX+5, FOOT-38, ox-34, FOOT-72, '#8d8a82', 5), line(RX+5, FOOT-38, ax-30, FOOT-98, '#8d8a82', 5), f'<circle cx="{RX+12}" cy="{FOOT-115}" r="7" fill="#7d7a72"/>']
b += [ol, c, line(RX+5, G-26, ox-32, G-56, INK, 3), line(RX+5, G-26, ax-30, 286, INK, 3), al, iv, line(RX+5, G-26, RX+10, 306, INK, 3.4), f'<circle cx="{RX+9}" cy="306" r="5" fill="{SKIN}"/>', donkey(110, 412, .95)]
save('1-rut.svg', 760, 440, b, 'A cart stands in the mud between a white wall and a grassy bank. Oliver pulls in front, Alice from the bank, and Ivo stands square beside the cart. On the wall the ropes of Oliver and Alice have long shadows, and the rope of Ivo is only a knot. The donkey sits')


# ---- 2 and 3: the page of Alice
def page(w, h, k, x0, y0):
    b = [f'<rect width="{w}" height="{h}" fill="#fffef9"/>']
    b += [line(x0+i*k, 0, x0+i*k, h, '#dfe5ea', 1) for i in range(-40, 41) if 0 <= x0+i*k <= w]
    return b+[line(0, y0+i*k, w, y0+i*k, '#dfe5ea', 1) for i in range(-40, 41) if 0 <= y0+i*k <= h]


K, X0, Y0 = 26, 252, 330


def at(x, y):
    return X0+K*x, Y0-K*y


def foot(x, y):
    t = (3*x+4*y)/25
    return 3*t, 4*t


def square(p, d, c=INK):
    """A small sign for the right angle at the foot p on the road; d is +1 or -1, the side of the rope."""
    u, v = (.6*.45, .8*.45), (-.8*.45*d, .6*.45*d)
    q = [at(p[0]-u[0], p[1]-u[1]), at(p[0]-u[0]+v[0], p[1]-u[1]+v[1]), at(p[0]+v[0], p[1]+v[1])]
    return f'<path d="M{q[0][0]:.1f} {q[0][1]:.1f} L{q[1][0]:.1f} {q[1][1]:.1f} L{q[2][0]:.1f} {q[2][1]:.1f}" fill="none" stroke="{c}" stroke-width="1.4"/>'


def way(lo, hi):
    (a, c), (d, e) = at(.6*lo, .8*lo), at(.6*hi, .8*hi)
    return [line(a, c, d, e, '#ead9bd', 26), line(a, c, d, e, '#c9ae8a', 2, 'stroke-dasharray="2 7"')]


b = page(520, 400, K, X0, Y0)+way(-2, 11.6)
x1, y1 = at(0, 0)
x2, y2 = at(*foot(0, 10))
b += [line(x1, y1, x2, y2, SHADE, 9)]
for i in range(1, 11):
    x, y = at(.6*i, .8*i); b.append(line(x-6.4, y-4.8, x+6.4, y+4.8, INK, 1.6))
    if i in (5, 8, 10): b.append(text(x+18, y+17, i, 16))
b += [arrow(x1, y1, *at(6, 8), BLUE, 4.5, 14), arrow(x1, y1, *at(0, 10), GOLD, 4.5, 14), arrow(x1, y1, *at(-8, 6), GREEN, 4.5, 14)]
b += [line(*at(0, 10), x2, y2, INK, 1.8, 'stroke-dasharray="5 5"'), square(foot(0, 10), 1), square((0, 0), 1), f'<circle cx="{x1}" cy="{y1}" r="7" fill="{PAPER}" stroke="{INK}" stroke-width="3"/>']
b += [text(*at(6.3, 8.9), '(6, 8)', 17, BLUE), text(*at(-.4, 10.4), '(0, 10)', 17, '#94701a', 'end'), text(*at(-8, 6.5), '(−8, 6)', 17, '#3d6448'), text(x1+20, y1+24, '(0, 0)', 15, INK, 'start')]
save('2-page.svg', 520, 400, b, 'On squared paper a road goes three squares to the right for every four up. Three ropes of ten squares start at one point. The first lies on the road, from the second a line goes straight across to the mark 8, and the third stands at a right angle to the road')

K, X0, Y0 = 26, 270, 236
b = page(420, 380, K, X0, Y0)+way(-6.4, 7.6)
o, p = at(0, 0), at(-2.88, -3.84)
b += [line(*o, *p, '#e0a78a', 9), arrow(o[0]+15, o[1]+6, p[0]+15, p[1]+6, RED, 2.6, 11), arrow(p[0]+31, p[1]+8, o[0]+31, o[1]+8, SUM, 2.6, 11)]
b += [arrow(*o, *at(-8, 0), RED, 4.5, 14), arrow(*at(-8, 0), *at(-8, 6), SUM, 4.5, 14), arrow(*o, *at(-8, 6), GREEN, 3, 12)]
b += [line(*at(-8, 0), *p, RED, 1.6, 'stroke-dasharray="5 5"'), line(*at(-8, 6), *o, GREEN, 1.6), square((-2.88, -3.84), 1)]
b += [text(*at(-4, .4), '8', 18, RED), text(*at(-8.6, 2.8), '6', 18, SUM), text(p[0]+74, p[1]-22, '4.8', 18, SUM, 'start'), text(p[0]-38, p[1]-2, '4.8', 18, RED, 'end')]
b += [f'<circle cx="{o[0]}" cy="{o[1]}" r="7" fill="{PAPER}" stroke="{INK}" stroke-width="3"/>', text(*at(-8, 6.5), '(−8, 6)', 17, '#3d6448')]
save('3-detour.svg', 420, 380, b, 'The rope to minus 8, 6 as two pieces. The shadow of the piece of 8 squares to the left runs 4.8 squares back down the road, and the shadow of the piece of 6 squares up runs 4.8 squares forward to the start')

# ---- 4: out of the rut
b = road(760, 440, 22, FOOT, 292)
CX = 372
c = cart(CX, G, 0, 2)
ox, ax, ix = CX+228, CX+178, CX+246
sit = lambda who, x, y, look, arm: f'<g transform="rotate({16*-look} {x} {y})">{person(who, x, y, .92, look, arm)}</g>'  # noqa: E731
ol, al, iv = sit('oliver', ox, G+14, -1, 6), sit('alice', ax, 362, -1, 10), sit(IVO, ix, 420, -1, 6)
b += [grey(c, FOOT-G-12), grey(sit('oliver', ox, G+4, -1, 6), FOOT-G-6), grey(sit('alice', ax, 246, -1, 10), FOOT-G-6), grey(sit(IVO, ix, 238, -1, 6), FOOT-G)]
b += [line(CX+5, FOOT-54, ox-30, FOOT-68, '#8d8a82', 5), line(CX+5, FOOT-54, ix-60, FOOT-104, '#8d8a82', 5)]
b += [ol, c, line(CX+5, G-42, ox-40, G-50, INK, 3), line(CX+5, G-42, ax-40, 300, INK, 3), line(CX+5, G-42, ix-52, 342, INK, 3), al, iv]
b += [f'<g transform="translate(120 252) rotate(-58)">{basket(0, 10)}</g>']
for x, y, r in ((84, 258, 7), (58, 214, 7), (30, 262, 7), (96, 200, 6), (14, 222, 6), (140, 276, 7), (52, 280, 7)):
    b += [f'<circle cx="{x}" cy="{y}" r="{r}" fill="{RED}" stroke="{INK}" stroke-width="1"/>', f'<path d="M{x+10} {y-10} q12 -14 24 -12" fill="none" stroke="{INK}" stroke-width="1" opacity=".5"/>' if y < 230 else '']
b += [donkey(150, 420, .95)]
save('4-out.svg', 760, 440, b, 'The cart stands on top of the mud. Ivo now stands far in front, behind Alice, and his rope has a long shadow on the wall. All three lean back, and apples roll down the hill out of a basket that has fallen')


# ---- 5: a car beside a ruler
def car(x, y):
    g = f'<rect x="{x-46}" y="{y-23}" width="92" height="46" rx="13" fill="{RED}" stroke="{INK}" stroke-width="1.8"/><rect x="{x-20}" y="{y-17}" width="36" height="34" rx="6" fill="#dbe7ec" stroke="{INK}" stroke-width="1.4"/>'
    return ''.join(f'<rect x="{x+dx-10}" y="{y+dy-4}" width="20" height="8" rx="3" fill="{INK}"/>' for dx in (-28, 28) for dy in (-24, 24))+g


b = [f'<rect width="620" height="280" fill="{PAPER}"/>', f'<rect x="30" y="118" width="560" height="38" fill="#e6c98f" stroke="{INK}" stroke-width="1.6"/>']
b += [line(40+18*i, 118, 40+18*i, 118+(16 if i % 5 == 0 else 9), INK, 1.3) for i in range(31)]
b += [car(200, 88), f'<circle cx="246" cy="88" r="4" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>']
for a, c, w in ((0, SUM, 4), (-45, GOLD, 4), (-90, INK, 4)):
    b.append(arrow(246, 88, 246+168*cos(radians(a)), 88-168*sin(radians(a)), c, w, 14))
b += [f'<path d="M{246+150*cos(radians(80)):.1f} {88+150*sin(radians(80)):.1f} A150 150 0 0 0 {246+150*cos(radians(10)):.1f} {88+150*sin(radians(10)):.1f}" fill="none" stroke="{SOFT}" stroke-width="3" stroke-dasharray="5 6"/>']
b += [arrow(200, 50, 200, 32, INK, 0, 0), text(246+186, 94, '1', 19, SUM), text(246+134, 88+140, '0.7', 19, '#94701a'), text(246, 88+188, '0', 19)]
save('5-ruler.svg', 620, 280, b, 'A toy car from above beside a ruler, with threads in three directions: along the ruler, at 45 degrees and straight across; beside them stand the shares 1, 0.7 and 0')

# ---- the still of the play: the plan from above, with the road level
b = [f'<rect width="460" height="300" fill="{MUD}"/>', f'<rect width="460" height="70" fill="{WALL}"/>', f'<rect y="126" width="460" height="174" fill="{BANK}"/>', line(0, 70, 460, 70, SOFT, 4)]
x, y, r, a = 230, 98, 160, radians(62)
ex, ey = x+r*cos(a), y+r*sin(a)
b += [f'<path d="M{x-r} {y} A{r} {r} 0 0 0 {x+r} {y}" fill="none" stroke="{PAPER}" stroke-width="3" stroke-dasharray="4 7"/>', f'<rect x="{x-60}" y="{y-20}" width="60" height="40" fill="#a87c4c" stroke="{INK}" stroke-width="1.6"/>']
b += [line(x, 48, ex, 48, '#7d7a72', 10), line(ex, 56, ex, ey, INK, 1.6, 'stroke-dasharray="4 6"'), line(x, y, ex, ey, INK, 3.4), f'<circle cx="{x}" cy="{y}" r="5" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>']
b += [f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="15" fill="{GREEN}" stroke="{INK}" stroke-width="1.6"/><circle cx="{ex:.1f}" cy="{ey:.1f}" r="8" fill="#3a2a20"/>', arrow(380, 98, 436, 98, INK, 2.6, 12)]
save('play-still.svg', 460, 300, b, 'The road from above between the white wall and the bank. Ivo stands on a half circle around the front of the cart, and on the wall lies the shadow of his rope')
assert hypot(*foot(0, 10)) == 8
