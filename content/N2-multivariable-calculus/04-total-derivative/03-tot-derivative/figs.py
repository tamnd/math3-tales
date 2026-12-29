"""The pictures of N2 4.3. The snow is the shoulder of sums.py."""
from math import cos, pi, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SKIN, SOFT, WOOD, arrow, cat, line, person, save, text

FROST = '#c3c8cc'


def folk(x, y, s, look, h, w, coat, arm, hair, back='', front=''):
    """A person of this chapter in a winter coat: h is the height, w the half width, arm the place of the hand."""
    top, (ax, ay) = -h + 17, arm
    g = back + '<path d="M-7 -20 V-4 H1 M7 -20 V-4 H15" fill="none" stroke="#4b3a2e" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M{-w*.75:.0f} {top+21} H{w*.75:.0f} L{w} -18 H{-w} Z" fill="{coat}" stroke="{coat}" stroke-width="8" stroke-linejoin="round"/>' + front
    g += f'<path d="M6 {top+27} L{ax} {ay}" stroke="{PAPER}" stroke-width="12" stroke-linecap="round"/><path d="M6 {top+27} L{ax} {ay}" stroke="{coat}" stroke-width="9" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="5" fill="{SKIN}"/>'
    g += f'<circle cx="0" cy="{top}" r="15" fill="{SKIN}"/><g transform="translate(0 {top})">{hair}</g><circle cx="5" cy="{top-1}" r="1.7" fill="{INK}"/><circle cx="11" cy="{top-1}" r="1.7" fill="{INK}"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def sevlumma(x, y, s=1.0, look=1, arm=(30, -52)):
    """The mapmaker: small, frost in her hair, and a roll of paper on her back like a quiver."""
    back = f'<g transform="translate(-13 -48) rotate(-24)"><rect x="-7" y="-52" width="14" height="74" rx="3" fill="#fff" stroke="{INK}" stroke-width="1.3"/><ellipse cx="0" cy="-52" rx="7" ry="3" fill="{SOFT}" stroke="{INK}"/></g>'
    hair = f'<path d="M-14 7 C-22 -8 -12 -20 0 -18 C10 -20 16 -12 14 -6 C6 -8 -4 -9 -9 -6 C-9 2 -10 6 -14 7 Z" fill="{FROST}"/><circle cx="-13" cy="-12" r="8" fill="{FROST}"/>'
    hair += ''.join(f'<circle cx="{a}" cy="{b}" r="1.5" fill="#fff"/>' for a, b in ((-15, -15), (-10, -9), (-3, -14), (4, -14), (9, -11), (-12, 1))) + f'<path d="M4 6 q4 3 8 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
    front = f'<path d="M-12 -70 H11" stroke="{RED}" stroke-width="7" stroke-linecap="round"/><path d="M-10 -68 L-14 -46" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>'
    return folk(x, y, s, look, 106, 13, '#2f6b63', arm, hair, back, front)


SNOW, SKY, ROCK, IRON, DOOR = '#f7fafb', '#cfe3ee', '#b9c6cf', '#6d7780', '#b98a56'
def bold(x, y, s, size=18, c=INK, anchor='middle'): return text(x, y, s, size, c, anchor, 'font-weight="bold"')
def note(x, y, s, size=16, c=INK, anchor='middle'): return text(x, y, s, size, c, anchor)
def stake(x, y, h, w=12): return f'<rect x="{x-w/2:.1f}" y="{y-h:.1f}" width="{w}" height="{h+14:.1f}" rx="3" fill="{RED}" stroke="{INK}" stroke-width="1.4"/>'
def poly(pts, fill, c='none', w=1.0, extra=''): return '<path d="M'+' L'.join(f'{x+1e-6:.1f} {y+1e-6:.1f}' for x, y in pts)+f' Z" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" {extra}/>'


# ---- 1: the drawer
M, x0, y0 = 170, 370, 250   # pixels for one metre, and the foot of the stake
def ground(x): return y0+.4*(x-x0)
b = [f'<rect width="800" height="470" fill="{SKY}"/>']
b += [person('abel', x0+M*1.78, ground(x0+M*1.78)+4, 1.25, -1, 6), person('oliver', x0+M*1.27, ground(x0+M*1.27)+4, 1.3, -1, 10)]
b += [f'<path d="M0 {ground(0):.0f} L800 {ground(800):.0f} V470 H0 Z" fill="{SNOW}" stroke="{ROCK}" stroke-width="3"/>']
b += [f'<path d="M{x0} {y0} L{x0+M} {y0} V{ground(x0+M):.0f} Z" fill="#dbe9f1"/>', f'<path d="M{x0-M-6} {y0-14} H{x0} V{y0+3} H{x0-M-6} Z" fill="#dbe9f1" stroke="{ROCK}" stroke-width="1.5"/>']
b += [stake(x0, y0, 136), f'<rect x="{x0-M}" y="{y0-10}" width="{2*M}" height="10" rx="2" fill="{DOOR}" stroke="{INK}" stroke-width="1.5"/>', f'<rect x="{x0-6}" y="{y0-30}" width="12" height="20" fill="{RED}"/>']
b += [line(x0+M, y0+3, x0+M, ground(x0+M)-2, RED, 4), bold(x0+M-9, y0+30, '40 cm', 20, RED, 'end'), line(x0-M, y0-14, x0-M, ground(x0-M)+2, BLUE, 4), bold(x0-M-12, y0-36, '40 cm', 20, BLUE, 'end')]
b += [arrow(x0+4, y0+100, x0+M, y0+100, INK, 2.2, 11), bold(x0+M/2, y0+124, '1 m', 19), bold(740, 40, 'east', 21), arrow(700, 56, 780, 56, INK, 2.6, 12)]
b += [cat(x0+84, y0-10, .95, look=-1), sevlumma(66, ground(66)+4, 1.2, 1, (32, -44)), f'<g transform="translate(104 {ground(66)-48:.0f}) rotate(30)"><rect x="0" y="-2.5" width="46" height="5" rx="2" fill="{IRON}"/><path d="M44 -8 H66 Q64 9 55 9 Q46 9 44 -8 Z" fill="{IRON}" stroke="{INK}"/></g>']
save('1-drawer.svg', 800, 470, b, 'A door is pushed level into a slope of snow at a red stake. One half lies under the snow, and under the other half there is air. A boy and a professor hold it, and a cat sits on it')

# ---- 2: through the glass
b = []
def pane(cx, cy, d, tilt, lab, c):
    R, w = 110, 1.0*d
    g, q = R/w, [w*(i/30-1) for i in range(61)]
    snow = [(cx+g*a, cy-g*(-.4*a-a*a/4000)) for a in q]; t = [(cx-R, cy+g*tilt*w), (cx+R, cy-g*tilt*w)]
    k = f'c{cx}{cy}'
    o = f'<clipPath id="{k}"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath><g clip-path="url(#{k})"><rect x="{cx-R}" y="{cy-R}" width="{2*R}" height="{2*R}" fill="{SKY}"/>'
    o += poly(snow+t[::-1], '#e9b9a4')+poly([*snow, (cx+R, cy+R), (cx-R, cy+R)], SNOW)
    o += '<path d="M'+' L'.join(f'{x+1e-6:.1f} {y+1e-6:.1f}' for x, y in snow)+f'" fill="none" stroke="{IRON}" stroke-width="1.6"/>'
    o += line(*t[0], *t[1], WOOD, 2.4)+f'<circle cx="{cx}" cy="{cy}" r="7" fill="{RED}" stroke="{INK}"/></g><circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK}" stroke-width="3"/>'
    return o+bold(cx, cy+R+27, lab, 20, c)
for i, (d, s1, s2) in enumerate(((200, '0.45', '0.05'), (20, '0.405', '0.005'), (2, '0.4005', '0.0005'))):
    cx = 200+240*i
    b += [bold(cx, 34, f'{d} m', 21), pane(cx, 160, d, 0, s1, RED), pane(cx, 432, d, -.4, s2, GREEN)]
b += [f'<g transform="translate(46 160)"><rect x="-34" y="-5" width="68" height="10" rx="2" fill="{DOOR}" stroke="{INK}"/></g>', f'<g transform="translate(46 432) rotate(21.8)"><rect x="-34" y="-5" width="68" height="10" rx="2" fill="{DOOR}" stroke="{INK}"/></g>']
save('2-glass.svg', 800, 582, b, 'Two rows of three round pictures, each ten times nearer to the stake than the one before. In the first row a level board and the snow always make the same wedge. In the second row a tilted board and the snow become one line')

# ---- 3: the door on the snow
K, ox, oy = 165, 400, 330
def S(a, c): return -.4*a+.3*c-(a*a+2*c*c)/4000
def P(a, c, up=0.0): return ox+K*(a+.42*c)+1e-6, oy-K*(.45*c+.95*(S(a, c)+up))+1e-6
b = [f'<rect width="800" height="560" fill="{SKY}"/>', poly([P(-4, -3.4), P(4, -3.4), P(3, 1.5), P(-4, 1.5)], SNOW, ROCK, 2)]
b += [person('alice', *(round(v) for v in P(-1.45, .95)), 1.1, 1, -6), sevlumma(*(round(v) for v in P(1.02, 1.35)), 1.15, -1, (28, -40))]
D = [(-.9, -1), (.9, -1), (.9, 1), (-.9, 1)]
b += [poly([(x+6, y+9) for x, y in (P(*q) for q in D)], '#cfdbe2'), poly([P(*q) for q in D], DOOR, INK, 1.8)]
b += [line(*P(x, -1), *P(x, 1), '#8f6536', 1.6) for x in (-.54, -.18, .18, .54)]
for d, lab, c, r in ((0, '−0.40', RED, .8), (90, '+0.30', GREEN, .86), (135, '+0.49', GREEN, .95), (180, '+0.40', GREEN, .8), (225, '+0.07', GREEN, .95), (270, '−0.30', RED, .86)):
    u, v = cos(d*pi/180), sin(d*pi/180); x, y = P(r*u, r*v)
    b += [arrow(*P(.12*u, .12*v), x, y, PAPER, 3.4, 13)]
    (tx, ty), an = P({135: 1.3, 225: 1.36}.get(d, 1.12)*u, {135: 1.22, 225: 1.24}.get(d, 1.2)*v), {0: 'start', 180: 'end', 135: 'end', 225: 'end'}.get(d, 'middle')
    b += [bold(tx, ty+8, lab, 20, c, an)]
b += [f'<ellipse cx="{ox}" cy="{oy}" rx="17" ry="11" fill="{SNOW}" stroke="{INK}" stroke-width="1.5"/>', stake(ox, oy-1, 118, 14).replace('height="133.0"', 'height="121"')]
x, y = P(.5, -.58); b += [cat(round(x), round(y)+4, .95, look=-1), arrow(716, 520, 746, 466, INK, 2.6, 12), bold(756, 460, 'N', 18)]
save('3-door.svg', 800, 560, b, 'A wooden door lies flat on a slope of snow, and a red stake comes up through its round hole. Six white arrows on the door show the slope in six directions')

# ---- 4: ten to nine
b = [f'<rect width="800" height="440" fill="{SKY}"/>', '<path d="M0 210 Q200 196 330 232 Q560 180 800 232 V440 H0 Z" fill="#b4cfde"/>', '<path d="M300 300 Q540 236 800 286 V440 H300 Z" fill="#94b7cc"/>']
b += [f'<path d="M0 148 Q260 208 470 302 Q640 376 800 404 V440 H0 Z" fill="{SNOW}" stroke="{ROCK}" stroke-width="2"/>']
b += [stake(196, 200, 80, 13), sevlumma(54, 166, 1.15, 1, (28, -40)), person('abel', 106, 180, 1.12, 1, 24), person('oliver', 254, 218, 1.12, 1, 30), person('alice', 320, 242, 1.1, 1, -4), cat(396, 274, .85, look=1)]
b += [f'<g transform="translate(610 356) rotate(24)"><path d="M-46 -6 L-30 -25 H48 L38 -6 Z" fill="{DOOR}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/><path d="M-34 -6 L-18 -25 M-12 -6 L2 -25 M12 -6 L24 -25" stroke="#8f6536" stroke-width="1.5"/><ellipse cx="3" cy="-15" rx="8" ry="4" fill="{SNOW}" stroke="{INK}"/></g>']
b += [line(550-i*8, 312-i*4-j*9+4, 500-i*8-j*6, 288-i*4-j*9+4, ROCK, 3) for i, j in ((0, 0), (0, 1), (0, 2))]
b += ['<circle cx="776" cy="393" r="6" fill="#c0392b" stroke="#3b3a36"/><path d="M776 387 q2 -5 5 -5" fill="none" stroke="#3b3a36" stroke-width="1.6"/>']
save('4-gone.svg', 800, 440, b, 'A door slides away down a long white slope. A small woman, a professor, a boy, a girl and a cat look after it, and far below lies an apple')

# ---- the play
b = [f'<rect width="418" height="230" fill="{SKY}"/>', f'<path d="M0 60 Q210 116 418 212 V230 H0 Z" fill="{SNOW}" stroke="{ROCK}" stroke-width="3"/>', stake(190, 114, 74, 11)]
b += [f'<g transform="translate(190 112) rotate(8)"><rect x="-120" y="-5" width="240" height="10" rx="2" fill="{DOOR}" stroke="{INK}" stroke-width="1.6"/></g>', f'<circle cx="262" cy="132" r="44" fill="none" stroke="{GOLD}" stroke-width="7"/>', line(294, 164, 334, 204, GOLD, 11), bold(352, 60, '?', 34)]
save('play-still.svg', 418, 230, b, 'A door lies crooked on a slope of snow at a red stake, and a glass is held over the gap')
