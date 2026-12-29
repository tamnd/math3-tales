"""The pictures of N2 2.2. All places come from the lists of sums.py: the goat has 60/k and 40 or 0, the ewe halves her way."""

from kit import BLUE, GREEN, INK, PAPER, RED, SKIN, WOOD, arrow, line, person, save, text

SKY, MEADOW = '#e4ebee', '#dcebd0'


def folk(x, y, s, look, h, w, coat, arm, hair, back='', front=''):
    """A person of this chapter in a winter coat: h is the height, w the half width, arm the place of the hand."""
    top, (ax, ay) = -h + 17, arm
    g = back + '<path d="M-7 -20 V-4 H1 M7 -20 V-4 H15" fill="none" stroke="#4b3a2e" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M{-w*.75:.0f} {top+21} H{w*.75:.0f} L{w} -18 H{-w} Z" fill="{coat}" stroke="{coat}" stroke-width="8" stroke-linejoin="round"/>' + front
    g += f'<path d="M6 {top+27} L{ax} {ay}" stroke="{PAPER}" stroke-width="12" stroke-linecap="round"/><path d="M6 {top+27} L{ax} {ay}" stroke="{coat}" stroke-width="9" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="5" fill="{SKIN}"/>'
    g += f'<circle cx="0" cy="{top}" r="15" fill="{SKIN}"/><g transform="translate(0 {top})">{hair}</g><circle cx="5" cy="{top-1}" r="1.7" fill="{INK}"/><circle cx="11" cy="{top-1}" r="1.7" fill="{INK}"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def bold(x, y, s, size, c, anchor='middle'): return text(x, y, s, size, c, anchor, 'font-weight="bold"')


def herder(x, y, s=1.0, look=1, arm=(30, -74)):
    """The herder: broad, in a coat of several fleeces, with a hood and a long staff."""
    hair = '<path d="M-17 14 C-24 -10 -14 -24 2 -22 C16 -22 20 -8 15 -5 C6 -9 -4 -9 -8 -2 C-10 6 -11 10 -17 14 Z" fill="#6b4a33"/><path d="M4 7 q4 2 8 0" fill="none" stroke="#3b3a36" stroke-width="1.6" stroke-linecap="round"/>'
    wool = ''.join(f'<circle cx="{a}" cy="{b}" r="8" fill="#e9dfc8" stroke="#c4b697" stroke-width="1.2"/>' for b in range(-90, -18, 13) for a in range(-16 - (b+90)//26, 18 + (b+90)//26, 10))
    staff = f'<path d="M{arm[0]} 0 V-138 C{arm[0]} -156 {arm[0]+18} -154 {arm[0]+16} -140" fill="none" stroke="#8a6a48" stroke-width="5" stroke-linecap="round"/>'
    return folk(x, y, s, look, 132, 18, '#d8caa8', arm, hair, staff, wool)


def sheep(x, y, s=1.0, look=1, bell=False, face='#4b423b'):
    """A sheep; (x, y) is on the ground under her middle."""
    g = ''.join(f'<path d="M{a} -16 V-2" stroke="{face}" stroke-width="5" stroke-linecap="round"/>' for a in (-15, -8, 9, 16))
    g += ''.join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="#f4efe2" stroke="#b9ad93" stroke-width="1.6"/>' for a, b, r in ((-17, -24, 10), (-9, -34, 11), (4, -36, 11), (15, -30, 10), (16, -20, 9), (2, -18, 10), (-9, -18, 9)))
    g += '<ellipse cx="0" cy="-26" rx="19" ry="12" fill="#f4efe2"/>'
    g += f'<path d="M20 -42 C28 -48 38 -40 40 -30 C40 -24 34 -23 30 -26 L20 -31 Z" fill="{face}"/><path d="M22 -42 L12 -44 L20 -36 Z" fill="{face}"/><circle cx="30" cy="-37" r="1.8" fill="#fff"/>'
    if bell: g += '<path d="M21 -30 l8 4 l-2 9 h-9 z" fill="#d6a531" stroke="#3b3a36" stroke-width="1"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look} {s})">{g}</g>'


def goat(x, y, s=1.0, look=1, up=False):
    """Certainly, the lead goat: brown and white, horns, a beard and a bell. With up she stretches her neck."""
    g = ''.join(f'<path d="M{a} -28 L{a+d} -2" stroke="#7a5638" stroke-width="5.5" stroke-linecap="round"/>' for a, d in ((-20, -3), (-13, 2), (14, -2), (20, 3)))
    g += '<path d="M-26 -34 C-24 -48 14 -48 24 -44 C28 -34 22 -24 4 -24 C-14 -22 -26 -24 -26 -34 Z" fill="#fff" stroke="#7a5638" stroke-width="2"/><path d="M2 -46 C12 -48 26 -46 25 -36 C22 -26 10 -24 4 -24 Z" fill="#7a5638"/><path d="M-26 -38 L-33 -48" stroke="#7a5638" stroke-width="5" stroke-linecap="round"/>'
    hx, hy, r = (30, -76, -28) if up else (32, -62, 0)
    g += f'<path d="M14 -42 L{hx-5} {hy-2} L{hx+6} {hy+6} L26 -34 Z" fill="#7a5638"/><path d="M{hx-6} {(hy-40)//2+4} l10 5 l-3 11 h-10 z" fill="#d6a531" stroke="#3b3a36" stroke-width="1"/>'
    g += f'<g transform="translate({hx} {hy}) rotate({r})"><path d="M-6 -7 C0 -12 10 -8 20 2 C20 8 12 9 4 7 C-4 6 -8 0 -6 -7 Z" fill="#fff" stroke="#7a5638" stroke-width="1.8"/><path d="M-2 -9 C-8 -24 -18 -28 -24 -26 M3 -9 C0 -24 -8 -32 -14 -32" fill="none" stroke="#5c5248" stroke-width="4" stroke-linecap="round"/><path d="M-6 -3 L-16 1 L-6 4 Z" fill="#7a5638"/><path d="M8 7 l1 12 l5 -11 Z" fill="#fff" stroke="#7a5638" stroke-width="1.2"/><circle cx="6" cy="-2" r="1.9" fill="#3b3a36"/></g>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look} {s})">{g}</g>'


def mist(x, y, w, h, o=.75):
    """A soft band of fog."""
    return ''.join(f'<ellipse cx="{x+a*w:.0f}" cy="{y+b*h:.0f}" rx="{w*r:.0f}" ry="{h*r:.0f}" fill="#fff" opacity="{o}"/>' for a, b, r in ((.2, .5, .3), (.45, .35, .34), (.72, .5, .32), (.5, .7, .4)))


# ---- 1: the two ropes and what each of the listeners knows
S, X, Y = 6.4, 130, 360
def at(e, n): return X+S*e, Y-S*n  # noqa: E302


def knots(e, n):
    return ''.join(f'<circle cx="{at(e*k, n*k)[0]:.0f}" cy="{at(e*k, n*k)[1]:.0f}" r="4.4" fill="{WOOD}"/>' for k in range(10, 91, 10) if at(e*k, n*k)[1] > 20)


gx, gy = at(60, 40)
b = [f'<rect width="760" height="450" fill="{SKY}"/><rect width="760" height="450" fill="{MEADOW}" opacity=".75"/>', mist(180, 60, 420, 220, .5), mist(330, 180, 420, 180, .4)]
b += [line(X, Y, 745, Y, WOOD, 5), line(X, Y, X, 14, WOOD, 5), knots(1, 0), knots(0, 1)]
b += [line(gx, gy+6, gx, Y-4, BLUE, 3, 'stroke-dasharray="8 7"'), line(X+4, gy, gx-44, gy, RED, 3, 'stroke-dasharray="8 7"')]
b += [f'<path d="M{X+4} {gy+15:.0f} h15 v-15" fill="none" stroke="{INK}" stroke-width="2.4"/>', goat(gx, gy+20, .95, -1)]
b += [f'<rect x="{X-9}" y="{Y-34}" width="18" height="50" rx="4" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', text(X-16, Y+42, 'the post', 17, INK)]
b += [person('oliver', gx, Y+58, .82, -1, -60), person('alice', X-42, gy+48, .82, 1, 0)]
b += [bold(gx+58, Y+30, '60 east', 21, BLUE, 'start'), bold(X+30, gy-16, '40 north', 21, RED, 'start')]
save('2-ropes.svg', 760, 450, b, 'Two ropes with knots start at a post. A boy on the one and a girl on the other each hear the goat straight from the side')

# ---- 2: twenty sounds of the goat
S, X, Y = 10.2, 70, 470
b = [f'<rect width="760" height="530" fill="{MEADOW}"/>', line(X, Y, 745, Y, WOOD, 5), line(X, Y, X, 14, WOOD, 5), knots(1, 0), knots(0, 1)]
P = [at(60/k, 40 if k % 2 else 0) for k in range(1, 21)]
b += [f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in P[:9])}" fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="6 6" opacity=".55"/>']
b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{max(4, 10-.5*k):.1f}" fill="{RED if k % 2 == 0 else BLUE}"/>' for k, (x, y) in enumerate(P)]
b += [bold(P[k][0]+(14 if k else -2), P[k][1]+(-14 if k % 2 == 0 else 30), str(k+1), 19, RED if k % 2 == 0 else BLUE, 'start' if k else 'middle') for k in range(6)]
b += [goat(P[0][0]-10, P[0][1]+64, .9, -1)]
b += [arrow(610, 250, 330, 250, INK, 4, 16), text(470, 236, 'the east number goes to nought', 18), arrow(210, 330, 210, 210, INK, 4, 14), arrow(210, 220, 210, 345, INK, 4, 14), text(226, 332, 'the north number does not', 18, INK, 'start')]
b += [f'<rect x="{X-9}" y="{Y-34}" width="18" height="50" rx="4" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', text(X, Y+42, 'the post', 17)]
save('2-goat.svg', 760, 530, b, 'Dots in two rows. The dots of both rows move to the left, and each sound jumps from one row to the other')

# ---- 3: the old ewe and the circles
S, X, Y = 5.7, 175, 400
b = [f'<rect width="760" height="480" fill="{MEADOW}"/>']
b += [f'<circle cx="{X}" cy="{Y}" r="{r*S:.1f}" fill="{GREEN}" fill-opacity=".13" stroke="{GREEN}" stroke-width="3"/>' for r in (60, 30, 10)]
b += [line(X, Y, 745, Y, WOOD, 5), line(X, Y, X, 14, WOOD, 5)]
P = [at(80/2**k, 60/2**k) for k in range(8)]
b += [line(*P[k], *P[k+1], INK, 2, 'stroke-dasharray="6 6"') for k in range(5)]
b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{max(3, 9-1.3*k):.1f}" fill="{INK}"/>' for k, (x, y) in enumerate(P)]
b += [bold(P[k][0]+4, P[k][1]+32-4*k, str(k+1), 19, INK) for k in range(4)]
b += [sheep(P[0][0]+52, P[0][1]+34, 1.15, -1, True), herder(X-62, Y+62, .86, 1, (36, -76))]
b += [f'<path d="M{X-30} {Y-10} l16 -6 l12 8 l-6 13 l-19 -1 Z" fill="#fff" stroke="#9fb2be" stroke-width="2"/>']
b += [bold(X+60*S*.8+12, Y-60*S*.6+24, 'from sound 2', 17, GREEN, 'start'), bold(X+30*S*.86+10, Y-30*S*.5+14, 'from sound 3', 17, GREEN, 'start'), bold(X+10*S+8, Y+28, 'from sound 5', 17, GREEN, 'start')]
save('2-ewe.svg', 760, 480, b, 'Three circles around the post, and the dots of a sheep that always walks half of the way. In each circle she stays from some sound on')

# ---- the still picture of the play
b = [f'<rect width="418" height="230" fill="{PAPER}"/><rect x="128" width="290" height="230" fill="{SKY}"/>', mist(150, 40, 260, 150, .7)]
b += [text(52, 24, 'east', 15, BLUE), text(104, 24, 'north', 15, RED)]
b += [text(72, 50+26*k, str(a), 15, BLUE, 'end')+text(116, 50+26*k, str(c), 15, RED, 'end')+text(8, 50+26*k, str(k+1), 11, INK, 'start') for k, (a, c) in enumerate(((60, 40), (30, 0), (20, 40), (15, 0), (12, 40), (10, 0)))]
b += [line(232, 170, 410, 170, BLUE, 3), line(232, 170, 232, 20, RED, 3), f'<rect x="226" y="156" width="12" height="28" rx="3" fill="{WOOD}" stroke="{INK}"/>', bold(320, 105, '?', 44, INK)]
save('play-still.svg', 418, 230, b, 'A list of pairs of numbers, and a map that is hidden in fog')
