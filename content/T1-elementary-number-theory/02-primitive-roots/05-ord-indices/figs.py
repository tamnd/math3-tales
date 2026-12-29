"""The pictures of T1 2.5: the roll of the organ, two ways in a row, and double steps on ninety-six stones."""
from math import cos, pi, sin

from kit import BLUE, GOLD, INK, PAPER, RED, SOFT, line, person, save, text

HILL, HILL2, WALL, STONE = '#7f9a76', '#8fa888', '#efe6d2', '#d9d2c3'
COAT = ['#8a7a55', '#c2410c', '#4d7c5a', '#8f86ad', '#2f6f8f', '#b57f9a', '#7a4a2b', '#6f9bb0', '#94a05f', '#7c3aed', '#b08d57', '#a9736a']


def dancer(x, y, k, s=1.0, up=False, c=None):
    """A dancer from behind, on tiptoe, with a number on the back; (x, y) is the point between the feet."""
    c = c or COAT[(k-1) % 12]
    arm = 'M-9 -44 L-22 -62 M9 -44 L22 -62' if up else 'M-10 -44 L-15 -22 M10 -44 L15 -22'
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M-5 -18 L-4 0 M5 -18 L4 0" stroke="#4a4a55" stroke-width="5" stroke-linecap="round"/><path d="{arm}" stroke="{c}" stroke-width="6" stroke-linecap="round"/>'
    g += f'<path d="M-11 -48 L11 -48 L14 -16 L-14 -16 Z" fill="{c}" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"/><circle cx="0" cy="-59" r="10.5" fill="{["#5a4632", "#2f2320", "#a9742a", "#8a5a2b"][k % 4]}" stroke="{INK}" stroke-width=".8"/>'
    return g+text(0, -24, k, 22, PAPER, 'middle', 'font-weight="700"')+'</g>'


def spot(cx, cy, r, i, n=12, ry=None):
    a = 2*pi*i/n
    return cx+r*sin(a), cy-(ry or r)*cos(a)


def floor(cx, cy, r, ry, n=12, rs=17, size=17):
    """The dial in the yard, seen from the side: stones 1 to n in an ellipse; n stands at the top."""
    g = f'<ellipse cx="{cx}" cy="{cy}" rx="{r+rs*1.9:.1f}" ry="{ry+rs*1.25:.1f}" fill="#e3d6b8" stroke="{INK}" stroke-width="1.4"/><ellipse cx="{cx}" cy="{cy}" rx="{r-rs*1.8:.1f}" ry="{ry-rs*1.1:.1f}" fill="none" stroke="#c9b98f" stroke-width="1.2"/>'
    for i in range(1, n+1):
        x, y = spot(cx, cy, r, i, n, ry)
        g += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rs*1.25:.1f}" ry="{rs*.72:.1f}" fill="{STONE}" stroke="{INK}" stroke-width="1.3"/>'+text(x, y+size*.33, i, size, INK, 'middle', 'font-weight="700"')
    return g


def heads(*cs):
    return '<defs>'+''.join(f'<marker id="h{c[1:]}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="{c}"/></marker>' for c in cs)+'</defs>'


def ring(cx, cy, r, n, hit=(), rs=14, size=15, first=1):
    """A flat dial with the numbers first to n."""
    g = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{SOFT}" stroke-width="1.5"/>'
    for i in range(first, n+1):
        x, y = spot(cx, cy, r, i, n)
        g += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rs}" fill="{GOLD if i == 1 and 1 in hit else "#ead7b6" if i in hit else "#fff"}" stroke="{INK if i in hit else SOFT}" stroke-width="1.7"/>'+text(x, y+size*.35, i, size, INK if i in hit else '#9a9484', 'middle', 'font-weight="700"')
    return g


def go(cx, cy, r, n, i, j, c=BLUE, rs=14, w=2.6):
    """An arrow from place i to place j."""
    (x1, y1), (x2, y2) = spot(cx, cy, r, i, n), spot(cx, cy, r, j, n)
    d = ((x2-x1)**2+(y2-y1)**2)**.5
    ux, uy = (x2-x1)/d, (y2-y1)/d
    return f'<path d="M{x1+ux*(rs+1):.1f} {y1+uy*(rs+1):.1f} L{x2-ux*(rs+3):.1f} {y2-uy*(rs+3):.1f}" stroke="{c}" stroke-width="{w}" fill="none" marker-end="url(#h{c[1:]})"/>'


def way(a, n):
    w = [1]
    while (x := w[-1]*a % n) not in w: w.append(x)
    return w+[x]


def organ(x, y, s=1.0):
    g = f'<g transform="translate({x} {y}) scale({s})"><circle cx="-26" cy="-9" r="9" fill="none" stroke="{INK}" stroke-width="3"/><circle cx="26" cy="-9" r="9" fill="none" stroke="{INK}" stroke-width="3"/><rect x="-40" y="-66" width="80" height="50" rx="4" fill="#8f4331" stroke="{INK}" stroke-width="1.6"/>'
    g += ''.join(f'<rect x="{-33+i*6}" y="{-60-abs(5.5-i)*1.5:.1f}" width="4" height="{34+abs(5.5-i)*1.5:.1f}" rx="1.5" fill="{GOLD}" stroke="{INK}" stroke-width=".7"/>' for i in range(12))
    return g+f'<path d="M40 -42 h10 v12 h8" fill="none" stroke="{INK}" stroke-width="3.2" stroke-linecap="round"/></g>'
OLD = ('edmund', dict(coat='#8a7a55', hair='#cfcac0'))


WAY = way(2, 13)[:12]
BEAT = {a: k for k, a in enumerate(WAY)}


def hen(x, y, s=1.0, look=1):
    return f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-22 -10 C-34 -30 -26 -32 -18 -22 C-8 -20 4 -22 8 -36 C10 -46 22 -46 22 -36 C22 -22 22 0 0 2 C-12 2 -20 -2 -22 -10 Z" fill="#b5713a" stroke="{INK}" stroke-width="1.4"/><path d="M10 -43 q1 -8 5 -3 q3 -7 6 1 Z" fill="{RED}" stroke="{INK}" stroke-width=".8"/><path d="M22 -36 l9 3 l-9 3 Z" fill="{GOLD}" stroke="{INK}" stroke-width=".8"/><circle cx="17" cy="-37" r="1.8" fill="{INK}"/><path d="M-12 -12 q8 9 16 -2" fill="none" stroke="{INK}" stroke-width="1.4"/></g>'


def paper(x, y, w, h, rows, mark=(), head=True, beats=True):
    """A strip of the roll: a row for each beat, a column for each pipe; rows is a list of (beat, stone)."""
    n = len(rows)
    dx, dy = w/12, h/n
    g = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>'
    g += ''.join(line(x, round(y+dy*i, 1), x+w, round(y+dy*i, 1), '#e2dac8', 1) for i in range(1, n))+''.join(line(round(x+dx*i, 1), y, round(x+dx*i, 1), y+h, '#eee7d8', 1) for i in range(1, 12))
    if head: g += ''.join(text(round(x+dx*(i-.5), 1), y-8, i, 14, INK, 'middle', 'font-weight="700"') for i in range(1, 13))
    for i, (b, a) in enumerate(rows):
        cy = y+dy*(i+.5)
        if beats: g += text(x-9, round(cy+5, 1), b, 14, '#8c8779', 'end')
        g += f'<rect x="{x+dx*(a-1)+dx*.2:.1f}" y="{cy-dy*.3:.1f}" width="{dx*.6:.1f}" height="{dy*.6:.1f}" rx="2.5" fill="{"#c2410c" if a in mark else INK}"/>'
    return g


# ---- 1: the yard with the organ and the paper
b = [f'<rect width="740" height="420" fill="#c9dbe4"/><path d="M0 120 C160 74 380 92 740 132 V260 H0 Z" fill="{HILL}"/><rect y="170" width="740" height="90" fill="{WALL}" stroke="{INK}" stroke-width="1.4"/><rect y="250" width="740" height="170" fill="{STONE}"/>']
b += [floor(222, 338, 172, 52), dancer(270, 366, 2, 1.0, False, '#c2410c'), '<path d="M292 350 L318 392" stroke="#a9742a" stroke-width="4" stroke-linecap="round"/><path d="M312 388 l14 -6 l8 18 l-16 6 Z" fill="#d9b25a" stroke="#3b3a36" stroke-width="1.2"/>']
b += [paper(478, 34, 250, 262, list(enumerate(WAY)), (7,), True, False), organ(603, 390, 1.5), person(OLD, 498, 402, 1.08, 1, 32), person(('clara', dict(coat='#5d6b4a', hair='#d9d5cc')), 704, 410, 1.02, -1, 16), hen(674, 368, .9, -1), person('alice', 60, 262, .92, 1, 24), person('oliver', 390, 250, .92, 1, 46)]
save('1-roll.svg', 740, 420, b, 'The yard with the twelve stones; the smallest dancer with a broom on stone 5; on the right the organ man at the barrel organ with a long strip of paper above it, twelve rows and twelve columns, one hole in each row; the hole of stone 7 is in the last row and red; beside it the old woman with the hen')

# ---- 2: two ways, one after the other
b = [heads(BLUE, '#c2410c')]
for k, a in enumerate(WAY):
    x, y = spot(200, 200, 138, k)
    hot = a in (1, 3, 4, 12)
    b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="21" fill="{GOLD if a == 12 else "#ead7b6" if hot else "#fff"}" stroke="{INK}" stroke-width="1.7"/>', text(x, y+7, a, 21, INK, 'middle', 'font-weight="700"')]
    x, y = spot(200, 200, 176, k)
    b.append(text(x, y+5, k, 15, '#8c8779', 'middle'))
for k in range(6): b.append(go(200, 200, 138, 12, k, k+1, BLUE if k < 4 else '#c2410c', 21, 3.4))
b += [text(200, 192, '4 + 2', 27, INK, 'middle', 'font-weight="700"'), text(200, 224, '= 6', 27, INK, 'middle', 'font-weight="700"')]
for y, c, t, k in ((96, BLUE, '× 3', 4), (166, '#c2410c', '× 4', 2)):
    b += [text(428, y+8, t, 25, c, 'start', 'font-weight="700"')]+[line(500+36*i, y, 532+36*i, y, c, 9) for i in range(k)]
b += [line(428, 206, 720, 206, INK, 1.8), text(428, 254, '× 12', 25, INK, 'start', 'font-weight="700"')]+[line(500+36*i, 246, 532+36*i, 246, BLUE if i < 4 else '#c2410c', 9) for i in range(6)]
save('2-ways.svg', 740, 396, b, 'The stones in the order of the Two, with the beats 0 to 11 outside; a blue way of four beats leads from 1 to 3, a red way of two beats goes on to 12; beside it four blue strokes and two red strokes together make six')

# ---- 3: the old roll and the new one
old, new = list(enumerate(WAY)), [(k, WAY[(k+11) % 12]) for k in range(12)]
b = [heads('#c2410c'), paper(48, 44, 252, 312, old, (7,)), paper(432, 44, 252, 312, new, (7,))]
b += ['<rect x="44" y="330" width="260" height="26" fill="none" stroke="#c2410c" stroke-width="2.4"/><rect x="428" y="44" width="260" height="26" fill="none" stroke="#c2410c" stroke-width="2.4"/><path d="M308 343 C366 343 340 57 398 57" fill="none" stroke="#c2410c" stroke-width="3.4" marker-end="url(#hc2410c)"/>', text(364, 210, '+ 11', 25, '#c2410c', 'start', 'font-weight="700"'), text(174, 392, '1', 23, INK, 'middle', 'font-weight="700"'), text(558, 392, '× 7', 23, '#c2410c', 'middle', 'font-weight="700"')]
save('3-two-rolls.svg', 720, 406, b, 'Two strips of paper with twelve rows and twelve columns; on the left the holes stand at 1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7; the last row, the hole of 7, is the first row of the right strip, and after it come the rows of the left strip in the same order')


# ---- 4: the paper ring on the organ
def wheel(cx, cy, r, k):
    g = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{PAPER}" stroke="{INK}" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="{r*.56:.1f}" fill="#cfd8d3" stroke="{INK}" stroke-width="1.6"/>'
    for i in range(12):
        x, y = spot(cx, cy, r*.79, i)
        a = WAY[(i+k) % 12]
        g += (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*.15:.1f}" fill="#f0c9b4"/>' if a == 7 else '')+text(x, y+r*.065, a, round(r*.19), '#c2410c', 'middle', 'font-weight="700"')
    return g


b = [f'<rect width="720" height="410" fill="#e8dfca"/><rect y="312" width="720" height="98" fill="{STONE}"/><path d="M0 312 H720" stroke="{INK}" stroke-width="1.4"/>']
b += [organ(318, 384, 2.0), wheel(318, 142, 122, 11), f'<path d="M318 22 L306 2 H330 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/>', f'<path d="M294 158 a34 34 0 1 1 34 16" fill="none" stroke="{BLUE}" stroke-width="5"/><path d="M336 164 l-14 9 l14 11 Z" fill="{BLUE}"/>']
b += [person(OLD, 176, 392, 1.16, 1, 32), person(('clara', dict(coat='#5d6b4a', hair='#d9d5cc')), 486, 396, 1.16, -1, 40), hen(536, 392, 1.1, -1), person('oliver', 604, 398, 1.1, -1, 52), person('alice', 666, 398, 1.05, -1, 30), person('abel', 70, 394, 1.1, 1, 14)]
save('4-ring.svg', 720, 410, b, 'The roll is glued to a ring and sits on the barrel organ; on it in red 7, 1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, and the 7 is at the top under the pointer; the organ man plays, the old woman of stone 7 listens, and beside her stands the hen')

# ---- 5: ninety-six stones, double steps
TEN = way(10, 97)[:96]
b = [heads('#c2410c')]
for k in range(96):
    x, y = spot(220, 222, 178, k, 96)
    b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{5.6 if k % 2 == 0 else 4.4}" fill="{GOLD if k % 2 == 0 else "#fff"}" stroke="{INK}" stroke-width="1.1"/>')
b += [f'<circle cx="220" cy="44" r="9" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>', text(220, 24, 1, 20, INK, 'middle', 'font-weight="700"'), text(220, 210, '96', 44, INK, 'middle', 'font-weight="700"'), text(220, 258, '96 : 2 = 48', 27, '#a9791a', 'middle', 'font-weight="700"')]
for i in range(6):
    x, hot = 440+i*52, i % 2 == 0
    b += [f'<circle cx="{x}" cy="222" r="22" fill="{GOLD if hot else "#fff"}" stroke="{INK}" stroke-width="1.8"/>', text(x, 229, TEN[i], 20, INK, 'middle', 'font-weight="700"')]
    if i < 5: b.append(text(x+26, 268, '× 10', 14, BLUE, 'middle', 'font-weight="700"')+f'<path d="M{x+4} 247 q22 12 44 0" fill="none" stroke="{BLUE}" stroke-width="2"/>')
    if hot and i < 4: b.append(f'<path d="M{x+4} 196 C{x+22} 150 {x+82} 150 {x+98} 192" fill="none" stroke="#c2410c" stroke-width="3" marker-end="url(#hc2410c)"/>'+text(x+52, 150, '× 3', 20, '#c2410c', 'middle', 'font-weight="700"'))
save('5-double.svg', 740, 430, b, 'A ring of ninety-six small stones, every second one gold, which makes forty-eight; beside it the first stones 1, 10, 3, 30, 9, 90; each step is times 10, and two steps together are times 3')

# ---- the still picture of the play
b = [ring(180, 128, 92, 0, (), 14, 14)]
for k in range(12):
    x, y = spot(180, 128, 92, k)
    a = WAY[(k+11) % 12]
    b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="17" fill="{GOLD if a == 7 else "#fff"}" stroke="{INK}" stroke-width="1.6"/>', text(x, y+6, a, 18, INK, 'middle', 'font-weight="700"')]
    x, y = spot(180, 128, 118, k)
    b.append(text(x, y+5, k, 14, '#8c8779', 'middle'))
b.append(text(180, 138, '+ 11', 30, '#c2410c', 'middle', 'font-weight="700"'))
save('play-still.svg', 360, 262, b, 'The paper ring has been pushed on by eleven, and the 7 stands at beat 0')
