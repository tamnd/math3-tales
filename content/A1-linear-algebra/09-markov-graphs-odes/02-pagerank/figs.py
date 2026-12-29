"""The pictures of A1 9.2: the eleven slips, the strips on the floor, the end with the coin, the view from the tower, the still of the play."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, arrow, cat, hypot, line, person, save, text

ELEANOR = ('nell', dict(coat='#2b3350', hair='#3a2a22', h=132))
ROSAMUND = ('clara', dict(coat='#2f5fa8', hair='#f2f0ea', h=130))
FACE = dict(mayor=('abel', dict(coat='#7b2f2f', hair='#c9c4b8')), baker=('edmund', dict(coat='#f4f1ea', hair='#8a6a4a')), rosamund=ROSAMUND, magnus='magnus', boris='boris',
            edmund='edmund', nell='nell', sorrel='sorrel', clara='clara', bookseller=('bernard', dict(coat='#4d6b4a', hair='#8a5a3a')), thomas=('officer', dict(coat='#2f4f7f', hair='#a9764a')))
TINT = dict(mayor='#c27a6a', baker='#e3b56a', rosamund='#7ba3d6', magnus='#dd8a55', boris='#6a7fc0', bookseller='#93b08a', thomas='#8fa3bd')


def watch(x, y, r=13):
    """The watch without hands."""
    return f'<rect x="{x-3}" y="{y-r-7}" width="6" height="7" fill="{GOLD}"/><circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{GOLD}" stroke-width="4"/>' + ''.join(line(x+dx*r*.62, y+dy*r*.62, x+dx*r*.8, y+dy*r*.8, INK, 1.8) for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0)))


def thing(who, x, y):
    """The small sign of a person: a chain, a loaf, a watch, a letter, a book."""
    if who == 'mayor':
        return f'<path d="M{x-10} {y-9} q10 24 20 0" fill="none" stroke="{GOLD}" stroke-width="4" stroke-dasharray="4 1.5"/><circle cx="{x}" cy="{y+6}" r="5" fill="{GOLD}" stroke="{INK}"/>'
    if who == 'baker':
        return f'<rect x="{x-14}" y="{y-7}" width="28" height="15" rx="7" fill="#c98a45" stroke="{INK}" stroke-width="1.4"/>' + ''.join(line(x+d, y-3, x+d+3, y+4, '#f3dcb0', 2) for d in (-7, -1, 5))
    if who == 'rosamund': return watch(x, y, 10)
    if who == 'thomas': return f'<rect x="{x-13}" y="{y-8}" width="26" height="17" fill="#fff" stroke="{INK}" stroke-width="1.4"/><path d="M{x-13} {y-8} L{x} {y+2} L{x+13} {y-8}" fill="none" stroke="{INK}" stroke-width="1.4"/>'
    if who == 'bookseller': return f'<rect x="{x-9}" y="{y-11}" width="19" height="23" rx="2" fill="#8a3b2e" stroke="{INK}" stroke-width="1.4"/><rect x="{x-9}" y="{y-11}" width="4" height="23" fill="#6b2c22"/>'
    return ''


def portrait(who, x, y, a=60, sign=True):
    """A photograph of a person, (x, y) in the middle."""
    top = -172 if who in ('magnus', 'boris') else -146
    g = f'<svg x="{x-a/2:.1f}" y="{y-a/2:.1f}" width="{a}" height="{a}" viewBox="-32 {top} 64 64"><rect x="-32" y="{top}" width="64" height="64" fill="#e3ebec"/>{person(FACE[who], 0, 0, 1, 1, -86)}</svg>'
    return g + f'<rect x="{x-a/2:.1f}" y="{y-a/2:.1f}" width="{a}" height="{a}" fill="none" stroke="{INK}" stroke-width="2"/>' + (thing(who, x+a/2-1, y+a/2-3) if sign else '')


VOTES = dict(edmund=['mayor'], nell=['mayor'], sorrel=['mayor'], clara=['mayor'], bookseller=['mayor'], thomas=['baker'], mayor=['rosamund'],
             baker=['rosamund'], rosamund=['baker', 'magnus'], magnus=['boris'], boris=['magnus'])
AT = dict(edmund=(76, 60), nell=(76, 160), sorrel=(76, 260), clara=(76, 360), bookseller=(196, 420), mayor=(246, 220), rosamund=(420, 220), baker=(420, 70), thomas=(250, 60), magnus=(580, 300), boris=(690, 130))


def vote(p, q, a, b, c, w, bend=0.0):
    """An arrow between two frames of half widths a and b, moved to its right side by bend."""
    (x1, y1), (x2, y2) = AT[p], AT[q]
    d = hypot(x2-x1, y2-y1); ux, uy = (x2-x1)/d, (y2-y1)/d
    k1, k2 = (r/max(abs(ux), abs(uy))+8 for r in (a, b))
    return arrow(x1+ux*k1-uy*bend, y1+uy*k1+ux*bend, x2-ux*k2-uy*bend, y2-uy*k2+ux*bend, c, w, 13)


BOTH = {('baker', 'rosamund'), ('rosamund', 'baker'), ('magnus', 'boris'), ('boris', 'magnus')}


def web(half, w=3.4):
    return [vote(p, q, half, half, RED if {p, q} == {'magnus', 'boris'} else '#7d7a72', w, 11 if (p, q) in BOTH else 0) for p, named in VOTES.items() for q in named]


# ---- 1. the eleven slips
W, H = 760, 480
b = [f'<rect width="{W}" height="{H}" fill="#f4ead2"/>'] + web(31) + [portrait(p, *AT[p], 62) for p in AT]
save('1-votes.svg', W, H, b, 'Eleven small photographs with twelve arrows between them. Five arrows go to the mayor with the golden chain, one arrow goes from him to Rosamund with the watch. Rosamund and the baker point to each other. One arrow goes from Rosamund to Magnus, and Magnus and Boris point to each other in red')


# ---- 2. the strips
def strips(x, y, n):
    return ''.join(f'<rect x="{x-48+(i*7) % 13}" y="{y-9*i-9}" width="96" height="8" fill="#fffdf7" stroke="#a9a08c" transform="rotate({(i*5) % 7-3} {x} {y-9*i})"/>' for i in range(n))


W, H = 760, 420
b = [f'<rect width="{W}" height="{H}" fill="#e9dfca"/>', f'<rect y="250" width="{W}" height="170" fill="#b99b72"/>'] + [line(0, y, W, y, '#a4865e', 1.6) for y in (292, 340, 394)]
# the slips on the wall
b += [f'<rect x="{34+i % 4*54}" y="{40+i//4*50}" width="42" height="34" fill="#fffdf7" stroke="#b8ae98" transform="rotate({(i*7) % 9-4} {55+i % 4*54} {57+i//4*50})"/><circle cx="{55+i % 4*54}" cy="{44+i//4*50}" r="3" fill="{RED}"/>'
      + ''.join(line(41+i % 4*54, 56+i//4*50+8*k, 68+i % 4*54-9*k, 56+i//4*50+8*k, '#8c8674', 1.6) for k in range(2)) for i in range(11)]
# the press
b += ['<rect x="560" y="110" width="150" height="150" rx="6" fill="#4b5058"/>', '<rect x="575" y="60" width="20" height="60" fill="#3a3e45"/>', '<rect x="675" y="60" width="20" height="60" fill="#3a3e45"/>', '<rect x="560" y="50" width="150" height="20" rx="4" fill="#3a3e45"/>',
      f'<circle cx="635" cy="160" r="34" fill="none" stroke="{GOLD}" stroke-width="7"/>', *(line(635, 160, 635+dx, 160+dy, GOLD, 5) for dx, dy in ((0, -32), (28, 16), (-28, 16))), '<rect x="545" y="212" width="180" height="16" fill="#fffdf7" stroke="#8c8674"/>']
# Eleanor at the desk
b += [person(ELEANOR, 424, 262, 1.05, -1, 0), '<rect x="300" y="176" width="112" height="9" fill="#7a5a3a"/>', '<rect x="310" y="185" width="8" height="78" fill="#7a5a3a"/>', '<rect x="394" y="185" width="8" height="78" fill="#7a5a3a"/>', '<path d="M322 176 L386 176 L380 169 L330 169 Z" fill="#fffdf7" stroke="#8c8674"/>', line(367, 146, 356, 168, RED, 4)]
b += [person('alice', 92, 398, 1.05, 1, -20), person('oliver', 690, 404, 1.05, -1, -10), cat(384, 392, 1.0, '#22211f', 1)]
b += [strips(248, 394, 3), strips(520, 394, 8), portrait('magnus', 248, 322, 58), portrait('boris', 520, 278, 58)]
b += [f'<path d="M296 344 Q384 262 466 336" fill="none" stroke="{RED}" stroke-width="4" stroke-dasharray="9 6"/>', arrow(458, 329, 469, 340, RED, 4, 14), arrow(446, 410, 310, 410, RED, 4, 14)]
save('2-strips.svg', W, H, b, 'A printing room with slips of paper on the wall and a printing press. On the floor lie two heaps of paper strips, a heap of three below the photograph of Magnus and a heap of eight below the photograph of Boris. Red arrows go to and fro between them, and a black cat sits in the middle. Eleanor corrects a sheet at her desk')

# ---- 3. the end with the coin
END = dict(rosamund=2, mayor=1.75, magnus=5/3, boris=4/3, baker=1.25, edmund=.5, nell=.5, sorrel=.5, clara=.5, bookseller=.5, thomas=.5)
SAY = dict(rosamund='2', mayor='1¾', magnus='1⅔', boris='1⅓', baker='1¼')
W, H = 760, 420
b = []; y0, k = 330, 135
order = list(END)
for i, p in enumerate(order):
    x = 50+i*66; y = y0-.5*k
    b.append(f'<rect x="{x-23}" y="{y}" width="46" height="{.5*k}" fill="#e9d9a6" stroke="{PAPER}" stroke-width="2"/>')
    for q in order:
        if p not in VOTES[q]: continue
        h = .5*END[q]/len(VOTES[q])*k; y -= h
        b.append(f'<rect x="{x-23}" y="{y:.1f}" width="46" height="{h:.1f}" fill="{TINT.get(q, "#b9b2a2")}" stroke="{PAPER}" stroke-width="2"/>')
        if h > 36: b.append(portrait(q, x, y+h/2, 30, False))
    b += [text(x, y-9, SAY.get(p, '½'), 20), portrait(p, x, 366, 52)]
b += [line(20, y0, W-20, y0, INK, 2)]
# the hat, whose paper is the lowest part of each column
b += ['<path d="M640 176 h88 M654 174 l5 -44 c12 -8 38 -8 50 0 l5 44 Z" fill="#5d5850" stroke="#5d5850" stroke-width="7" stroke-linejoin="round" stroke-linecap="round" transform="rotate(180 684 152)"/>', *(f'<rect x="{x}" y="{y}" width="9" height="26" fill="#e9d9a6" stroke="{INK}" stroke-width="1.2" transform="rotate({a} {x} {y})"/>' for x, y, a in ((664, 100, -14), (682, 96, 4), (698, 100, 18)))]
b += [arrow(684, 186, 684, 238, '#a88a35', 4, 14)]
save('3-ranks.svg', W, H, b, 'Eleven columns with a photograph below each. The lowest half strip of each column has the colour of the paper from the hat. Rosamund is the highest with two, then come the mayor, Magnus, Boris and the baker, and six people have only the half strip from the hat')


# ---- 4. the view from the tower
def tank(x, y, s, up):
    """A water tank on legs, with a float that carries a flag on a pole. up is the height of the flag."""
    g = f'<g transform="translate({x} {y}) scale({s})">' + line(-14, 0, -11, -20, INK, 3) + line(14, 0, 11, -20, INK, 3)
    g += line(0, -46, 0, -52-up, INK, 2.4) + f'<path d="M0 {-52-up} L22 {-45-up} L0 {-38-up} Z" fill="{RED}"/>'
    return g + f'<rect x="-19" y="-48" width="38" height="30" rx="4" fill="#9aa7ac" stroke="{INK}" stroke-width="1.6"/></g>'


def isle(x, y, rx):
    return f'<ellipse cx="{x}" cy="{y+5}" rx="{rx}" ry="{rx*.27:.1f}" fill="#b7a27a"/><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx*.25:.1f}" fill="#9db982"/>'


def house(x, y, s, c='#e7d3b1', r='#b4533a'):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-15" y="-22" width="30" height="22" fill="{c}"/><path d="M-19 -21 L0 -38 L19 -21 Z" fill="{r}"/><rect x="-4" y="-13" width="8" height="8" fill="#8fa9b5"/></g>'


W, H = 760, 460
ISLE = dict(mill=(330, 176), goat=(200, 128), fort=(480, 132), post=(352, 88))
b = [f'<rect width="{W}" height="{H}" fill="#f3d9b8"/>', '<rect y="60" width="760" height="190" fill="#8fb6c6"/>'] + [f'<path d="M{x} {y} h{w}" stroke="#b9d2da" stroke-width="2"/>' for x, y, w in ((60, 90, 60), (560, 80, 80), (100, 190, 50), (560, 180, 60), (420, 70, 40), (250, 160, 30), (420, 200, 50))]
for p, q in (('mill', 'goat'), ('mill', 'fort'), ('mill', 'post'), ('goat', 'post'), ('fort', 'post')):
    b.append(line(*ISLE[p], *ISLE[q], '#8a6a45', 4))
b += [isle(*ISLE['post'], 40), isle(*ISLE['goat'], 46), isle(*ISLE['fort'], 50), isle(*ISLE['mill'], 62), '<path d="M322 188 L300 236 L340 236 L346 188 Z" fill="#cbbfa6"/>']
b += [tank(352, 88, .62, 12), tank(200, 128, .7, 12), tank(480, 132, .76, 44), tank(322, 178, .9, 44), house(376, 88, .5), house(364, 180, .62)]
# the town
b += ['<path d="M0 232 C160 214 420 226 760 214 V460 H0 Z" fill="#d8cdb8"/>']
b += [f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#efe6d3" stroke="#c5b89f" stroke-width="2"/>' for x, y, rx, ry in ((520, 316, 74, 26), (176, 320, 78, 27), (356, 404, 92, 28))]
for x, y, s in ((60, 262, .9), (108, 256, 1), (160, 262, .9), (214, 258, 1), (268, 262, .95), (330, 268, 1), (386, 262, 1), (440, 264, .95), (496, 260, 1), (556, 262, .95), (612, 270, 1), (606, 330, 1.2), (70, 330, 1.2), (274, 330, 1.2), (330, 336, 1.15), (386, 330, 1.2), (436, 334, 1.1), (80, 400, 1.4), (150, 404, 1.4), (222, 408, 1.4), (520, 402, 1.4)):
    b.append(house(x, y, s, ('#e7d3b1', '#dcc3a0', '#efe0c4')[int(x) % 3]))
# the fountain, the books and Arthur, the clock tower's own square
b += [f'<ellipse cx="520" cy="318" rx="24" ry="8" fill="#9cc6da" stroke="{INK}" stroke-width="1.4"/>', *(f'<path d="M520 316 q{d} -30 {d*1.7} 0" fill="none" stroke="#5f97bb" stroke-width="2.4"/>' for d in (-9, 9))]
b += [f'<path d="M{x} 316 v-16 h26 v16 Z" fill="{c}" stroke="{INK}" stroke-width="1.2"/><path d="M{x-3} 300 h32 l-5 -8 h-22 Z" fill="#fffdf7" stroke="{INK}" stroke-width="1.2"/>' for x, c in ((122, '#8a3b2e'), (208, '#3f6b7f'))]
b += [f'<path d="M174 326 l3 -18 h8 l3 18 Z" fill="#80868f"/><circle cx="181" cy="304" r="4" fill="#efc9a4"/><path d="M174 302 h14" stroke="#5d5850" stroke-width="3"/><rect x="191" y="319" width="10" height="7" fill="#7a4a2b" stroke="{INK}" stroke-width=".8"/>']
# the frame of the window and the people
b += [f'<rect x="9" y="9" width="{W-18}" height="{H-18}" fill="none" stroke="#6f5a41" stroke-width="18"/>', line(640, 14, 640, H-14, '#6f5a41', 10), '<rect x="645" y="18" width="97" height="424" fill="#c9b696"/>', *(line(645, y, 742, y, '#b5a07d', 2) for y in range(60, 440, 42))]
b += [f'<circle cx="742" cy="120" r="62" fill="none" stroke="{GOLD}" stroke-width="13" stroke-dasharray="11 6"/><circle cx="742" cy="120" r="54" fill="none" stroke="{GOLD}" stroke-width="5"/>', '<rect x="730" y="18" width="12" height="424" fill="#c9b696"/>', f'<rect x="9" y="9" width="{W-18}" height="{H-18}" fill="none" stroke="#6f5a41" stroke-width="18"/>']
b += [person(ROSAMUND, 690, 436, 1.28, -1, 14), watch(688, 344, 11), person('alice', 590, 440, 1.2, -1, 34), person('oliver', 430, 440, 1.12, -1, 52), cat(300, 438, 1.05, '#22211f', 1)]
save('4-tower.svg', W, H, b, 'The view from a high window. Below lies the town with a square with a fountain and a square with bookstalls, where a man in grey sits beside a suitcase. Behind it, on the water, are four islands joined by five bridges. Each island has a tank with a red flag. Two flags are high and two are low. Rosamund stands at the window with Alice, Oliver and the cat')

# ---- the still of the play
W, H = 640, 400
AT = {p: (x*.82+8, y*.82+8) for p, (x, y) in AT.items()}
b = web(24, 3)
for p, (x, y) in AT.items():
    r = 9+13*END[p]
    b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r+16:.1f}" fill="{BLUE if p == "rosamund" else GREEN}" opacity=".25"/>', portrait(p, x, y, 46)]
save('play-still.svg', W, H, b, 'Eleven photographs with arrows between them. Behind each photograph is a disc, and the disc of Rosamund is the largest')
