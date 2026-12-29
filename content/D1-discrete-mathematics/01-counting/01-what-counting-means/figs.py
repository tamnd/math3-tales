"""The pictures of D1 1.1. The town, the walks and the pier are drawn from the same numbers as in sums.py."""
from kit import GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, cat, line, person, save, text

WATER, LAND, EDGE = '#a9cfdd', '#d9e2bf', '#8ea06c'
OIL = '#8f9a3c'


def brennisk(x, y, s=1.0, look=1, arm=None, belt=True):
    """The bridge master in oilskins, with an oilskin hat and a hammer in her belt."""
    g = person(('clara', dict(h=112, coat=OIL, hair='#7b4b2a')), x, y, s, look, arm)
    hat = f'<path d="M-19 -100 C-22 -132 15 -130 16 -101 L25 -96 C10 -99 -14 -98 -27 -91 Z" fill="{OIL}" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"/>'
    coat = f'<path d="M-2 -62 L13 -62 L16 -16 L-7 -16 Z" fill="{OIL}"/><path d="M3 -74 L4 -17" stroke="{INK}" stroke-width="1.1"/><path d="M-14 -44 H15" stroke="#5a4632" stroke-width="4"/>'
    hammer = belt*'<path d="M-10 -52 L-14 -24" stroke="#8a6a48" stroke-width="4" stroke-linecap="round"/><rect x="-18" y="-58" width="17" height="8" rx="2" fill="#6b7280"/>'
    front = person(('clara', dict(h=112, coat=OIL, hair='#7b4b2a')), 0, 0, 1, 1, arm)
    a = front[front.index('<line x1="7" y1="-70.0"'):front.index('<circle cx="0"')]  # the arm goes over the coat
    return g + f'<g transform="translate({x} {y}) scale({s*look} {s})">{coat}{hammer}{a}{hat}</g>'


def walnut(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse rx="10" ry="8.5" fill="#b8834a" stroke="#6d4a26" stroke-width="1.4"/>'
            '<path d="M0 -8.5 C3 -4 -3 0 0 8.5 M-6 -4 q3 3 0 7 M6 -4 q-3 3 0 7" fill="none" stroke="#6d4a26" stroke-width="1.2"/></g>')


# where each bridge lies on a map of 620 by 360, from end to end
SPOTS = {'mu1': (140, 72, 140, 140), 'mu2': (270, 72, 270, 140), 'ml1': (140, 220, 140, 288), 'ml2': (270, 220, 270, 288),
         'mg': (322, 180, 412, 180), 'ug': (486, 72, 486, 140), 'lg': (486, 220, 486, 288)}


def deck(x1, y1, x2, y2):
    """A wooden bridge with planks and two rails."""
    g = f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{WOOD}" stroke-width="22"/>'
    n = 8
    for i in range(n+1):
        x, y = x1+(x2-x1)*i/n, y1+(y2-y1)*i/n
        dx, dy = (11, 0) if x1 == x2 else (0, 11)
        g += line(x-dx, y-dy, x+dx, y+dy, '#8a6a48', 1.2)
    for d in (-11, 11):
        dx, dy = (d, 0) if x1 == x2 else (0, d)
        g += line(x1+dx, y1+dy, x2+dx, y2+dy, '#6d4f30', 2.6)
    return g


def house(x, y, s=1.0, wall='#fff'):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-12" y="-16" width="24" height="16" fill="{wall}" stroke="{INK}"/><path d="M-15 -16 L0 -29 L15 -16 Z" fill="{RED}" stroke="{INK}"/><rect x="-3" y="-9" width="6" height="9" fill="{WOOD}"/></g>'


def tree(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-2" y="-8" width="4" height="8" fill="#7a5a3a"/><circle cy="-16" r="10" fill="{GREEN}"/></g>'


def town(houses=True):
    b = [f'<rect width="620" height="360" fill="{WATER}"/>', f'<path d="M0 0 H620 V66 C540 88 420 70 330 80 C220 90 90 70 0 84 Z" fill="{LAND}" stroke="{EDGE}" stroke-width="2"/>']
    b += [f'<path d="M0 360 H620 V292 C520 276 420 292 320 280 C210 270 100 292 0 276 Z" fill="{LAND}" stroke="{EDGE}" stroke-width="2"/>']
    b += [f'<path d="M70 180 C66 138 120 128 200 130 C290 130 334 146 336 180 C334 216 280 230 200 230 C120 232 74 222 70 180 Z" fill="{LAND}" stroke="{EDGE}" stroke-width="2"/>']
    b += [f'<path d="M398 180 C398 146 440 130 486 130 C536 130 568 150 568 180 C568 212 532 230 486 230 C438 230 398 214 398 180 Z" fill="{LAND}" stroke="{EDGE}" stroke-width="2"/>']
    b += [deck(*p) for p in SPOTS.values()]
    if houses:
        b += [house(x, y, s) for x, y, s in ((60, 50, 1), (100, 40, 1.1), (196, 48, 1.2), (236, 38, .9), (330, 46, 1), (380, 40, 1.2), (560, 48, 1), (60, 336, 1.1), (190, 330, 1), (222, 342, 1.2), (340, 334, 1), (400, 342, 1.1), (556, 336, 1), (176, 196, 1.1), (206, 184, 1.5), (238, 198, 1.1))]
        b += [tree(x, y, s) for x, y, s in ((440, 60, .8), (300, 330, .9), (430, 176, 1), (452, 200, 1.1), (520, 172, 1.2), (540, 198, .9), (506, 204, .8), (112, 184, .8))]
    b += [f'<path d="M{x} {y} q6 -5 12 0 t12 0" fill="none" stroke="#fff" stroke-width="1.8"/>' for x, y in ((20, 130), (30, 230), (352, 110), (356, 250), (584, 120), (586, 240), (194, 108), (190, 254))]
    return b


# ---- 1: the town
b = town() + [cat(296, 196, .42)]
save('1-town.svg', 620, 360, b, 'A town in the water with four parts: a large island on the left with two bridges up, two bridges down and one to the right; an island with trees on the right, with one bridge up, one down and one to the left')

# ---- 2: the two walks
WALKS = ((['mu1', 'mu2', 'ml1', 'ml2', 'mg', 'ug'], 'lg'), (['mg', 'lg', 'ml1', 'mu1', 'mu2', 'ml2'], 'ug'))
b = []
for i, (order, missed) in enumerate(WALKS):
    g = town(False)
    for n, k in enumerate(order, 1):
        x1, y1, x2, y2 = SPOTS[k]
        g += [f'<circle cx="{(x1+x2)/2}" cy="{(y1+y2)/2}" r="23" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>', text((x1+x2)/2, (y1+y2)/2+11, n, 32)]
    x1, y1, x2, y2 = SPOTS[missed]
    g += [f'<circle cx="{(x1+x2)/2}" cy="{(y1+y2)/2}" r="29" fill="{PAPER}" stroke="{RED}" stroke-width="5"/>', walnut((x1+x2)/2, (y1+y2)/2, 1.9)]
    b += [f'<g transform="translate({10+375*i} 12) scale(.58)">{"".join(g)}</g>', f'<rect x="{10+375*i}" y="12" width="359.6" height="208.8" fill="none" stroke="{INK}"/>']
save('1-walks.svg', 755, 233, b, 'Two small maps of the town. On the first one six bridges have the numbers 1 to 6, and a walnut lies on the bridge between the right island and the lower bank; on the second one it lies on the bridge between the right island and the upper bank')

# ---- 3: the pier
b = ['<rect width="760" height="330" fill="#e6f1f5"/><rect y="236" width="760" height="94" fill="#a9cfdd"/>']
b += [f'<path d="M{x} {y} q8 -6 16 0 t16 0" fill="none" stroke="#fff" stroke-width="2"/>' for x, y in ((30, 300), (180, 312), (300, 296), (590, 306), (690, 290))]
first, w = 34, 86
for i, n in enumerate(range(first, 43)):
    x = 4+i*w
    if n != 40: b += [f'<rect x="{x}" y="196" width="{w-5}" height="18" rx="2" fill="{WOOD if n > 40 else "#d9b98a"}" stroke="#6d4f30"/>', text(x+w/2-3, 211, n, 16, INK)]
b += [f'<rect x="{x}" y="214" width="14" height="86" fill="#7a5a3a"/>' for x in (60, 232, 404, 510, 616)]
b += [line(0, 217, 520, 217, '#6d4f30', 4), line(604, 217, 760, 217, '#6d4f30', 4)]
gap = 4+6*w+w/2-3
b += [f'<ellipse cx="{gap}" cy="270" rx="17" ry="8" fill="{GOLD}"/><path d="M{gap-15} 270 l-13 -8 v16 Z" fill="{GOLD}"/><circle cx="{gap+9}" cy="267" r="2" fill="{INK}"/>']
b += [brennisk(462, 196, 1.02, 1, -20, belt=False), line(504, 141, 536, 166, '#8a6a48', 5), '<rect x="527" y="158" width="26" height="13" rx="2" fill="#6b7280" transform="rotate(38 540 164)"/>']
b += [f'<path d="M112 172 L204 172 L190 138 L96 138 Z" fill="#a8743f" stroke="{INK}"/><path d="M204 172 L262 142" stroke="#6d4f30" stroke-width="5" stroke-linecap="round"/><circle cx="116" cy="182" r="14" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>']
b += [person('oliver', 290, 196, 1.02, -1, -14), person('alice', 362, 196, 1.02, 1, -40), cat(640, 196, .8, look=-1)]
save('1-pier.svg', 760, 330, b, 'A pier with planks that have numbers from 34 to 42. Between 39 and 41 there is a gap, and a fish looks up through it. A person in oilskins holds a hammer over the gap; Oliver stands at an empty barrow')

# ---- 4: the pairs
b = []
cells = [15, 16, 17, 18, None, 38, 39, 40]
for i, k in enumerate(cells):
    x = 48+i*76
    if k is None: b += [text(x, 62, '. . .', 24), text(x, 182, '. . .', 24)]; continue
    c = RED if k in (15, 40) else INK
    b += [f'<rect x="{x-32}" y="36" width="64" height="38" rx="3" fill="#d9b98a" stroke="#6d4f30"/>', text(x, 62, k, 22), line(x, 82, x, 144, c, 2.2), f'<circle cx="{x}" cy="174" r="25" fill="#fff" stroke="{c}" stroke-width="2.4"/>', text(x, 182, k-14, 22, c)]
save('1-pairs.svg', 628, 216, b, 'Two rows. Above are the planks 15, 16, 17, 18 and so on to 38, 39, 40. A line goes from each to a number below: 1, 2, 3, 4 and so on to 24, 25, 26')

# ---- 5: seven lamps, eight hooks
b = ['<rect width="760" height="330" fill="#efe3cd"/><rect y="292" width="760" height="38" fill="#b9966b"/>', *(line(0, y, 760, y, '#dfcfb2', 1.5) for y in (70, 140, 210, 280))]
b += [f'<rect x="60" y="44" width="640" height="20" rx="3" fill="{WOOD}" stroke="#6d4f30"/>']
for i in range(8):
    x = 106+i*78
    b += [f'<path d="M{x} 62 V78 C{x} 92 {x+14} 92 {x+14} 80" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>']
    if i < 7: b += [f'<path d="M{x-9} 108 C{x-9} 84 {x+23} 84 {x+23} 108" fill="none" stroke="#a88a3c" stroke-width="3"/><rect x="{x-10}" y="106" width="34" height="8" rx="2" fill="#a88a3c"/><rect x="{x-7}" y="114" width="28" height="34" fill="#ffe9a8" stroke="{INK}" stroke-width="1.3"/>'
                    f'<path d="M{x+7} 142 c-7 -7 0 -12 0 -19 c5 7 7 13 0 19 Z" fill="#e8973a"/><rect x="{x-11}" y="148" width="36" height="8" rx="2" fill="#a88a3c"/>']
b += [person('oliver', 560, 316, 1.1, 1, 52), person('alice', 180, 316, 1.1, 1, -50), brennisk(330, 316, 1.12, 1, -50), person('abel', 90, 316, 1.0, 1), cat(660, 316, .95, look=-1)]
save('1-hooks.svg', 760, 330, b, 'A beam with eight hooks. On seven of them hangs a lamp, and the last one is empty. Oliver points at the empty hook; Alice, the professor, Brennisk and the cat look at the beam')

# ---- the still picture of the play
b = []
for i in range(26):
    x, y = 14+(i % 13)*30, 24+(i//13)*62
    full = i < 25
    b += [f'<rect x="{x}" y="{y}" width="26" height="40" rx="2" fill="{"#d9b98a" if full else PAPER}" stroke="{"#6d4f30" if full else RED}" stroke-width="{1.2 if full else 2.4}"/>', text(x+13, y+26, 15+i, 14, INK if full else RED)]
b += [line(10, 158, 408, 158, SOFT, 1)]
save('play-still.svg', 418, 166, b, 'The numbers 15 to 40 in two rows. A plank lies on each number but the last one, which is red')
