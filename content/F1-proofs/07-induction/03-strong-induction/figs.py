"""The pictures of F1 7.3. The doors with a light come from sums.py."""
from kit import BLUE, GOLD, INK, PAPER, RED, WOOD, arrow, line, person, save, text
from sums import lit, ways

NIGHT, DARK, ROCK, ROCK2, LIT, MOON = '#2f3a55', '#232b40', '#6d6577', '#544d60', '#ffd36b', '#f6efcf'


def lamp(x, y, s=1.0, on=False, to=None, glow=True):
    """A lamp on a step; its foot is at (x, y). `to` is the place that the brass hand reaches, from the foot; without it the hand is folded."""
    g = f'<circle cx="0" cy="-25" r="30" fill="{LIT}" opacity=".2"/><circle cx="0" cy="-25" r="19" fill="{LIT}" opacity=".25"/>' if on and glow else ''
    g += f'<path d="M-6 0 H6 M0 0 V-14" stroke="{INK}" stroke-width="3.4" stroke-linecap="round"/><path d="M-8 -14 L-9.5 -33 H9.5 L8 -14 Z" fill="{LIT if on else "#5b5a57"}" stroke="{INK}" stroke-width="1.8"/><path d="M-12 -33 L0 -43 L12 -33 Z" fill="{INK}"/>'
    if on: g += '<path d="M0 -17 C-6 -22 -1 -25 0 -30 C2 -25 6 -22 0 -17 Z" fill="#e8762c"/>'
    g += f'<path d="M-9 -23 h-5 m0 -3 v6" stroke="{GOLD}" stroke-width="2.4" fill="none"/>'
    if to:
        a, b = to
        g += f'<path d="M9 -22 Q{a*.55:.1f} {-24:.1f} {a:.1f} {b:.1f}" stroke="{GOLD}" stroke-width="3" fill="none"/><path d="M{a-1:.1f} {b+4:.1f} L{a+5:.1f} {b-3:.1f} M{a:.1f} {b:.1f} l6 2 M{a:.1f} {b:.1f} l1 -6" stroke="{GOLD}" stroke-width="2.4" stroke-linecap="round"/>'
    else: g += f'<path d="M9 -20 q6 2 5 10" stroke="{GOLD}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})">{g}</g>'


def stars(p): return ''.join(f'<circle cx="{x}" cy="{y}" r="1.8" fill="{MOON}"/>' for x, y in p)
def cloud(x, y, s=1.0, c='#8d95a8', o=.95): return f'<path transform="translate({x} {y}) scale({s})" d="M-90 20 Q-112 -10 -74 -18 Q-66 -48 -30 -38 Q-8 -64 24 -40 Q62 -52 70 -20 Q106 -14 90 20 Z" fill="{c}" opacity="{o}"/>'


def tube(x, y, s=1.0):
    """The speaking tube in the rock, with a whistle on a chain."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-46 0 H-14" stroke="{GOLD}" stroke-width="9"/><path d="M-16 -6 L6 -17 V17 L-16 6 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/><ellipse cx="6" cy="0" rx="5" ry="17" fill="#8a6a1c" stroke="{INK}" stroke-width="1.6"/><path d="M0 17 q4 14 10 16" stroke="{INK}" stroke-width="1.4" fill="none"/><rect x="7" y="31" width="13" height="7" rx="2" fill="#dfe3e4" stroke="{INK}"/></g>'


def herring(x, y, s=1.0):
    """The blue stamp of four with a herring."""
    return stamp(x, y, s, BLUE, '4', '<path d="M-13 -5 Q-2 -14 9 -5 L15 -11 V1 L9 -5 Q-2 4 -13 -5 Z" fill="#fff"/><circle cx="-7" cy="-6" r="1.3" fill="#1d3f72"/>')


def goose(x, y, s=1.0):
    """The red stamp of five with a goose."""
    return stamp(x, y, s, RED, '5', '<path d="M-10 -4 Q-3 -9 2 -7 Q4 -10 3 -17 Q4 -21 8 -20 L13 -17 L8 -16 Q9 -8 7 -4 Q2 3 -7 0 Z" fill="#fff"/><circle cx="7" cy="-18" r="1" fill="#5a1a10"/>')


def stamp(x, y, s, c, n, d):
    teeth = ''.join(f'<circle cx="{a}" cy="{b}" r="1.7" fill="#fffdf7"/>' for a in range(-18, 19, 6) for b in (-24, 24))+''.join(f'<circle cx="{a}" cy="{b}" r="1.7" fill="#fffdf7"/>' for b in range(-18, 19, 6) for a in (-19, 19))
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><rect x="-19" y="-24" width="38" height="48" fill="{PAPER}" stroke="{INK}" stroke-width="1"/>{teeth}<rect x="-15" y="-20" width="30" height="40" fill="{c}"/>{d}<text x="0" y="15.5" font-size="15" font-weight="700" text-anchor="middle" fill="#fff" font-family="inherit">{n}</text></g>'


def letter(x, y, n, s=1.0):
    """An envelope with the stamps for door n."""
    a, b = ways(n)[0]
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="0" y="0" width="{(a+b)*42+10}" height="62" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>'+''.join((herring if k < a else goose)(26+k*42, 31) for k in range(a+b))+'</g>'


def street(x, y, n, w, h, on, depth):
    """n steps with a door and a lamp on each of them; on is the set of the doors with a light."""
    b = [f'<path d="M{x} {y}'+''.join(f' V{y-(k+1)*h:.1f} H{x+(k+1)*w:.1f}' for k in range(n))+f' V{y+depth} H{x} Z" fill="{ROCK}" stroke="{INK}" stroke-width="1.4"/>']
    wall = ['#7a5546', '#5e6b7c', '#7b7355']
    for k in range(n):
        X, Y, o = x+k*w, y-(k+1)*h, k+1 in on
        b.append(f'<path d="M{X+1} {Y} V{Y-40} L{X+w/2} {Y-54} L{X+w-1} {Y-40} V{Y} Z" fill="{wall[k % 3]}" stroke="{INK}" stroke-width="1.2"/><path d="M{X-1} {Y-39} L{X+w/2} {Y-56} L{X+w+1} {Y-39}" stroke="#eef1f6" stroke-width="4" fill="none"/><rect x="{X+4}" y="{Y-24}" width="{w*.42:.1f}" height="24" fill="{'#f2c665' if o else '#2b2a30'}" stroke="{INK}" stroke-width="1"/>')
    for k in range(n):
        X, Y, o = x+k*w, y-(k+1)*h, k+1 in on
        b.append(hand_off(lamp(X+w*.78, Y, .5, o)))
    return ''.join(b)


def hand_off(g): return g.replace(f'<path d="M9 -20 q6 2 5 10" stroke="{GOLD}" stroke-width="3" fill="none" stroke-linecap="round"/>', '')


def post(x, y, s=1.0, needles=True):
    """The postmistress behind her counter: a blue cap with a horn, grey plaits, a green cardigan and her knitting."""
    g = '<path d="M-24 0 C-26 -40 -14 -50 0 -50 C14 -50 26 -40 24 0 Z" fill="#4f7a5b"/><circle cx="0" cy="-66" r="16" fill="#f0cba8"/><path d="M-16 -68 q-8 14 -4 30 M16 -68 q8 14 4 30" stroke="#b9b5ad" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M-17 -70 C-17 -92 17 -92 17 -70 Z" fill="#2f5597"/><path d="M-19 -70 H19" stroke="#1d3557" stroke-width="4" stroke-linecap="round"/>'
    g += f'<circle cx="0" cy="-79" r="3" fill="{GOLD}"/><circle cx="-6" cy="-63" r="1.8" fill="{INK}"/><circle cx="6" cy="-63" r="1.8" fill="{INK}"/><path d="M-5 -56 q5 3 10 0" stroke="{INK}" stroke-width="1.5" fill="none"/>'
    if needles: g += '<path d="M-20 -34 L-4 -16 M20 -34 L4 -16" stroke="#4f7a5b" stroke-width="10" stroke-linecap="round"/><path d="M-12 -14 h24 v16 h-24 Z" fill="#d98b3a"/><path d="M-16 -26 L10 -10 M16 -26 L-10 -10" stroke="#8d8a86" stroke-width="2.4" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def hut(x, y, w, h):
    """The post office, open at the front."""
    return f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="#f0d9a0" stroke="{INK}" stroke-width="2"/><path d="M{x-14} {y-h+4} L{x+w/2} {y-h-46} L{x+w+14} {y-h+4} Z" fill="#f4f6fa" stroke="{INK}" stroke-width="2"/>'


# ---- 1: Tuesday evening, the comb
W, H, n = 760, 470, 25
done = set(range(1, 12)) | set(lit([12], n))
b = [f'<rect width="{W}" height="{H}" fill="{NIGHT}"/>', stars([(40, 40), (130, 90), (220, 36), (330, 70), (420, 30), (90, 160), (270, 130)]), cloud(724, 30, .9)]
b += [street(130, 414, n, 25, 11.5, done, 56), f'<rect x="0" y="414" width="130" height="56" fill="#dfe6ee" stroke="{INK}" stroke-width="1.4"/>']
b += [text(130+25*(k-1)+12, 414-11.5*k+32, str(k), 15, '#fff') for k in lit([12], n)]
b += [person('abel', 26, 446, .78, 1, -20), person('alice', 62, 452, .8, 1, -30), person('oliver', 98, 458, .8, 1, -30)]
save('1-comb.svg', W, H, b, 'Evening on the staircase: one house on each step, with a lamp beside the door; the lamps of the doors from one to eleven burn, and above them only those of the doors twelve, sixteen, twenty and twenty-four')

# ---- 2: four matches and a hand of four
W, H, n0, n1, w = 760, 372, 12, 23, 60
C = ['#c2410c', '#1d6b4f', '#7a3e9d', '#1d4ed8']
b = [f'<rect width="{W}" height="{H}" fill="#fffdf7"/>', line(14, 176, 746, 176, INK, 2)]
for k in range(n0, n1+1):
    x, c = 50+(k-n0)*w, C[k % 4]
    if k+4 <= n1: b += [f'<path d="M{x} 118 C{x+30} {40-(k % 4)*8} {x+4*w-30} {40-(k % 4)*8} {x+4*w-2} 116" stroke="{c}" stroke-width="3" fill="none"/><path d="M{x+4*w-11} 109 L{x+4*w-1} 119 L{x+4*w+4} 106" stroke="{c}" stroke-width="3" fill="none"/>']
    b += [hand_off(lamp(x, 174, 1.05, True, glow=k < 16)), text(x, 203, str(k), 22, c)]
for i, k in enumerate(range(12, 16)):
    b += [letter(24+i*184, 284, k, 1.0), text(24+i*184+68, 270, str(k), 22, C[k % 4]), text(24+i*184+68, 366, '+'.join('4'*ways(k)[0][0]+'5'*ways(k)[0][1]).replace('+', ' + '), 19)]
b += [line(14, 236, 746, 236, '#d8d2c2', 2)]
save('2-four.svg', W, H, b, 'Doors twelve to twenty-three in a row; from each door an arc goes to the fourth door after it, in four colours; below there are four envelopes with three stamps each, for the doors twelve, thirteen, fourteen and fifteen')

# ---- 3: one break
W, H, q = 760, 300, 44
def bar(x, y, c, r): return ''.join(f'<rect x="{x+i*q}" y="{y+j*q}" width="{q}" height="{q}" fill="#6b4226" stroke="#3f2413" stroke-width="2"/><rect x="{x+i*q+8}" y="{y+j*q+8}" width="{q-16}" height="{q-16}" rx="3" fill="#80512f"/>' for i in range(c) for j in range(r))
b = [f'<rect width="{W}" height="{H}" fill="#fffdf7"/>', bar(30, 36, 6, 4), line(30+2*q, 22, 30+2*q, 226, RED, 4, 'stroke-dasharray="9 6"'), arrow(318, 124, 366, 124, INK, 3)]
b += [bar(400, 36, 2, 4), bar(400+2*q+66, 36, 4, 4), text(30+3*q, 262, '24', 26), text(400+q, 246, '8', 26), text(400+4*q+66, 246, '16', 26), text(400+q, 282, '7', 26, RED), text(400+4*q+66, 282, '15', 26, RED), text(400+2*q+33, 282, '1', 26, RED), text(400+q+38, 282, '+', 26, RED), text(400+2*q+66+26, 282, '+', 26, RED)]
save('3-chocolate.svg', W, H, b, 'A bar of chocolate with six by four squares is broken once and gives a piece with eight squares and a piece with sixteen; below there is seven plus one plus fifteen')

# ---- 4: Wednesday evening, everybody reads
W, H, n = 760, 470, 18
b = [f'<rect width="{W}" height="{H}" fill="{DARK}"/>', stars([(300, 40), (130, 50), (220, 26), (360, 90), (450, 40), (60, 90), (290, 130)])]
b += [street(292, 420, n, 26, 16, set(range(1, n+1)), 50), cloud(716, 40, 1.0), f'<rect x="0" y="420" width="292" height="50" fill="#dfe6ee" stroke="{INK}" stroke-width="1.4"/>', hut(22, 420, 250, 176)]
b += [f'<g transform="translate(76 292)"><rect x="-32" y="-26" width="64" height="38" fill="{PAPER}" stroke="{INK}"/>'+''.join(line(-25, -17+i*7, 12+(i*7) % 14, -17+i*7, '#8b8a82', 2) for i in range(4))+'</g>', post(82, 398, .98), tube(240, 290, .8)]
b += [person('alice', 212, 418, .9, 1, -10)]
b += [f'<rect x="28" y="372" width="146" height="48" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><rect x="22" y="364" width="158" height="10" fill="#a87446" stroke="{INK}" stroke-width="1.6"/>', herring(48, 396, .6), goose(76, 396, .6)]
b += [f'<path d="M112 362 Q126 346 146 352 L172 362 Z" fill="#2b7a9b"/><circle cx="140" cy="350" r="14" fill="#f0cba8"/><path d="M126 354 C122 330 152 328 154 344 C146 340 134 342 126 354 Z" fill="#9a5b2c"/><path d="M137 351 q3 2.4 6 0 M147 351 q3 2.4 6 0" stroke="{INK}" stroke-width="1.5" fill="none"/>'+text(172, 326, 'z', 18)+text(184, 308, 'z', 22)]
save('4-row.svg', W, H, b, 'Night: in the open post office the postmistress knits behind her counter, Oliver sleeps with his head on it, Alice listens at the speaking tube, and on the staircase beside it the lamp at each house burns up to the clouds')

# ---- the play, standing still
b = ['<rect width="420" height="260" fill="#fffdf7"/>', '<g transform="translate(62 34) rotate(-4)">'+letter(0, 0, 13, 1.9)+'</g>']
b += [hand_off(lamp(40+k*48, 240, 1.1, k in (0, 4))) for k in range(8)]+[f'<path d="M44 186 Q136 140 228 182" stroke="{BLUE}" stroke-width="3" fill="none" stroke-dasharray="7 5"/>']
save('play-still.svg', 420, 260, b, 'An envelope with two herrings and a goose above a row of lamps; the first and the fifth burn, and an arc goes from one to the other')
