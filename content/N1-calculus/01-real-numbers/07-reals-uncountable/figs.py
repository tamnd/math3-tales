"""The pictures of N1 1.7. The four steps with thirds are those of the example in the handbook."""
from fractions import Fraction as F
from math import sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text

EDGE, DARK, PALE, ROPE = '#8a7348', '#7a5c36', '#ecd3a4', '#d9c49a'
FENOTH = ('officer', dict(coat='#2b4a8a', hair='#b9b4aa', h=126))
TONES = ('#ecd3a4', '#f3dfb8', '#ecd3a4')


def cup(x, y, c, s=1.0):
    """A cup; (x, y) is the middle of its base."""
    return (f'<path d="M{x-11*s:.1f} {y-20*s:.1f} H{x+11*s:.1f} L{x+8*s:.1f} {y:.1f} H{x-8*s:.1f} Z" fill="{c}" stroke="{INK}" stroke-width="1.4"/>'
            f'<path d="M{x+11*s:.1f} {y-16*s:.1f} q{9*s:.1f} 1 {-1*s:.1f} {10*s:.1f}" fill="none" stroke="{INK}" stroke-width="{2*s:.1f}"/>')


def frac(x, y, t, c=INK, s=13):
    if '/' not in t: return text(x, y+5, t, s+3, c)
    p, q = t.split('/')
    w = 4.5*max(len(p), len(q))+3
    return text(x, y-3, p, s, c)+line(x-w, y+1, x+w, y+1, c, 1.3)+text(x, y+s, q, s, c)


def scrawl(x, y, w, c, n=1, s=2.0):
    """Writing that nobody can read."""
    k = max(2, int(w/11))
    return f'<path d="M{x} {y} '+' '.join(f'q{w/k/4:.1f} {-3-3*abs(sin(i*2.3+n)):.1f} {w/k/2:.1f} 0 t{w/k/2:.1f} 0' for i in range(k))+f'" fill="none" stroke="{c}" stroke-width="{s}" stroke-linecap="round"/>'


def board(x, y, h, c=WOOD):
    return f'<rect x="{x-5:.1f}" y="{y-6}" width="10" height="{h+12}" rx="2" fill="{c}" stroke="{INK}" stroke-width="1.3"/>'


# ---- 1: the ferry house on Friday evening
b = ['<rect width="760" height="390" fill="#d9c5a2"/>'] + [line(0, y, 760, y, '#c5af88', 1.4) for y in range(32, 290, 32)]
b += ['<rect y="292" width="760" height="98" fill="#b3946a"/>'] + [line(0, y, 760, y, '#96784e', 1.3) for y in (316, 344, 372)]
b += [f'<rect x="40" y="70" width="112" height="112" fill="#2f3f55" stroke="{DARK}" stroke-width="7"/>', line(96, 72, 96, 180, DARK, 4), line(42, 126, 150, 126, DARK, 4), '<circle cx="124" cy="98" r="9" fill="#f5e9c4"/>'] + [f'<circle cx="{x}" cy="{y}" r="1.6" fill="#fff"/>' for x, y in ((58, 90), (74, 112), (62, 150), (110, 150), (136, 164), (84, 84))]
b += ['<circle cx="380" cy="96" r="150" fill="#f8e3a8" opacity=".35"/>', '<circle cx="380" cy="96" r="84" fill="#fbecc0" opacity=".5"/>', line(380, 0, 380, 66, INK, 2), f'<path d="M352 92 L364 66 H396 L408 92 Z" fill="{GREEN}" stroke="{INK}" stroke-width="1.6"/>', f'<ellipse cx="380" cy="94" rx="14" ry="8" fill="#fff6d6" stroke="{INK}"/>']
b += [line(560, 84, 730, 84, DARK, 6)] + [cup(578+27*i, 81, ('#fff', '#9cc3d8', '#e8c9a0')[i % 3], .8) for i in range(6)] + [line(560, 134, 730, 134, DARK, 6)] + [cup(578+27*i, 131, ('#e8c9a0', '#fff', '#9cc3d8')[i % 3], .8) for i in range(6)]
b += [person('abel', 120, 330, 1, 1, 6), person('oliver', 258, 330, 1, 1, 8), person('alice', 498, 330, 1, -1, 14), person(FENOTH, 640, 330, 1, -1, 34)]
b += [f'<rect x="170" y="262" width="430" height="15" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>', line(190, 277, 184, 362, DARK, 9), line(580, 277, 586, 362, DARK, 9)]
b += [f'<path d="M314 258 Q352 236 384 254 Q416 236 454 258 V262 H314 Z" fill="#fffdf3" stroke="{INK}" stroke-width="1.6"/>', line(384, 254, 384, 262, INK, 1.4), scrawl(328, 252, 44, INK, 1, 1.5), scrawl(398, 250, 44, INK, 2, 1.5), line(314, 262, 454, 262, '#7d2f2a', 5)]
b += [cup(194, 262, '#fff', .9), cup(282, 262, '#9cc3d8', .9), cup(480, 262, '#fff', .9), cup(576, 262, '#e8c9a0', .9), cup(538, 262, '#fbe3a0', 1.05), f'<path d="M294 262 v-14 h4 v-5 h8 v5 h4 v14 Z" fill="#39507a" stroke="{INK}"/>']
b += [line(530, 240, 527, 232, GOLD, 2), line(538, 238, 538, 229, GOLD, 2), line(546, 240, 549, 232, GOLD, 2), cat(420, 366, .95)]
save('1-book.svg', 760, 390, b, 'A room at night with a lamp over a table. On the table lies a big open book with a bottle of ink. Four people stand round it, and there are five cups. Nobody stands at one of them. A black cat sits under the table')

# ---- 2: two halves and three thirds
b = []
for row, (n, k) in enumerate(((2, 1), (3, 1), (3, 1.5))):
    y, w = 46+104*row, 540
    ok = n == 3
    x = 60+w*k/n
    hit = [i for i in range(n) if i <= k <= i+1]
    b += [f'<rect x="{60+w*i/n:.1f}" y="{y}" width="{w/n:.1f}" height="40" fill="{"#f3c7b4" if i in hit else "#cfe3c4"}"/>' for i in range(n)] + [board(60+w*i/n, y, 40) for i in range(n+1)]
    b += [line(x, y-14, x, y+46, RED, 2.6), f'<circle cx="{x:.1f}" cy="{y-18}" r="7" fill="{RED}"/>'] + [text(60+w*(i+.5)/n, y+28, '✗' if i in hit else '✓', 24, RED if i in hit else GREEN) for i in range(n) if not (i in hit and k == 1.5)]
    if k == 1.5: b.append(text(60+w*.41, y+28, '✗', 24, RED))
    b.append(text(660, y+31, '✓' if ok else '?', 34, GREEN if ok else RED))
save('2-board.svg', 700, 314, b, 'Above, a box is cut into two halves. The red place is on the board in the middle, and both halves are crossed out. Below, the box is cut into three. If the place is on a board, one piece is free, and if it is inside a piece, two are free')

# ---- 3: the four steps
PLACES = (('0.2', F(1, 5)), ('0.5', F(1, 2)), ('0.35', F(7, 20)), ('0.39', F(39, 100)))
ENDS = (('0', '1/3', '2/3', '1'), ('3/9', '4/9', '5/9', '6/9'), ('9/27', '10/27', '11/27', '12/27'), ('30/81', '31/81', '32/81', '33/81'))
b, lo, hi = [], F(0), F(1)
for i, (name, x) in enumerate(PLACES):
    y, h = 36+104*i, (hi-lo)/3

    def at(v, lo=lo, hi=hi):
        return 80+560*float((v-lo)/(hi-lo))
    free = next(j for j in range(3) if not lo+j*h <= x <= lo+(j+1)*h)
    b += [f'<rect x="{at(lo+j*h):.1f}" y="{y}" width="{560/3:.1f}" height="32" fill="{"#a9c4ee" if j == free else TONES[j]}"/>' for j in range(3)] + [board(at(lo+j*h), y, 32) for j in range(4)]
    b += [frac(at(lo+j*h), y+52, ENDS[i][j], BLUE if j in (free, free+1) else INK) for j in range(4)]
    b += [line(at(x), y-10, at(x), y+36, RED, 2.6), f'<circle cx="{at(x):.1f}" cy="{y-14}" r="6" fill="{RED}"/>', text(at(x)+22 if len(name) < 4 else at(x)+26, y-8, name, 15, RED), text(34, y+24, str(i+1), 24)]
    if i < 3: b += [f'<path d="M{at(lo+free*h):.1f} {y+70} L80 {y+98} H640 L{at(lo+(free+1)*h):.1f} {y+70} Z" fill="{BLUE}" opacity=".09"/>']
    lo, hi = lo+free*h, lo+(free+1)*h
save('3-thirds.svg', 700, 424, b, 'Four rows. In each row a box is cut into three. The place 0.2 is in the first piece and the second is kept. Then 0.5 is in the middle, 0.35 in the first piece and 0.39 in the middle. The kept piece of each row is the whole box of the next')

# ---- 4: an old page
b = ['<rect x="96" y="20" width="560" height="392" rx="6" fill="#7d2f2a"/>', f'<path d="M108 30 H372 V398 H108 Z" fill="#f3e6c4" stroke="{INK}"/>', f'<path d="M376 30 H644 V398 H376 Z" fill="#f7ecd0" stroke="{INK}"/>', line(374, 24, 374, 406, INK, 3)]
for side, x0 in enumerate((122, 392)):
    for i in range(19):
        y = 48+17*i
        b += [f'<circle cx="{x0+3}" cy="{y-3}" r="1.7" fill="#8a6a3c"/>', scrawl(x0+14, y, 90+(i*41+side*23) % 105, '#8a6a3c', i+7*side, 1.6)]
for x in (130, 400):
    b += [f'<rect x="{x}" y="368" width="196" height="24" rx="8" fill="{GOLD}" opacity=".32"/>', scrawl(x+10, 386, 40, RED, 3, 2.4), scrawl(x+62, 386, 56, RED, 5, 2.4), scrawl(x+130, 386, 50, RED, 4, 2.4)]
b += [arrow(690, 380, 612, 380, RED, 3.2, 11), cat(700, 340, 1.05, look=-1), cup(48, 398, '#fbe3a0', 1.6), line(34, 356, 30, 344, GOLD, 2.4), line(48, 352, 48, 338, GOLD, 2.4), line(62, 356, 66, 344, GOLD, 2.4)]
save('4-page.svg', 760, 424, b, 'An old open book with brown writing that one cannot read. The last line on each page is not like the others and is marked in gold and red. A cat sits beside it, and on the other side stands a cup with steam')

# ---- 5: down the slope
ROWS = ('314159', '271828', '145092', '577215', '161803', '500005')
b = []
for i, r in enumerate(ROWS):
    y = 40+38*i
    b += [text(96, y, str(i+1), 15, '#8a7348'), text(150, y, '0.', 24)]
    for j, d in enumerate(r):
        x = 184+46*j
        if i == j: b.append(f'<circle cx="{x}" cy="{y-8}" r="17" fill="#f6d9cc" stroke="{RED}" stroke-width="2"/>')
        b.append(text(x, y, d, 24, RED if i == j else INK))
b += [line(130, 256, 440, 256, INK, 2), text(150, 294, '0.', 26, GREEN)]
for j, r in enumerate(ROWS):
    b.append(text(184+46*j, 294, '6' if r[j] == '5' else '5', 26, GREEN))
b += [arrow(490, 60, 560, 246, RED, 3, 12), text(500, 296, '✓', 32, GREEN)]
save('5-slope.svg', 620, 316, b, 'Six numbers with six digits each, one below the other. The first digit of the first, the second digit of the second and so on are marked in red: 3, 7, 5, 2, 0, 5. Below stands the new number 0.556556 in green')

# ---- the still of the play
b = [f'<rect width="640" height="290" fill="{PAPER}"/>', f'<rect x="40" y="30" width="560" height="16" fill="{ROPE}" stroke="{EDGE}"/>', f'<rect x="{40+560/3:.1f}" y="24" width="{560/3:.1f}" height="28" fill="{BLUE}" opacity=".35"/>', f'<path d="M{40+560/3:.1f} 52 L80 110 H560 L{40+1120/3:.1f} 52 Z" fill="{BLUE}" opacity=".09"/>']
b += [f'<rect x="{80+160*j}" y="112" width="160" height="56" fill="{"#f3c7b4" if j == 1 else TONES[j]}"/>'+text(160+160*j-(44 if j == 1 else 0), 148, str(j+1), 22, EDGE) for j in range(3)] + [board(80+160*j, 112, 56) for j in range(4)]
b += [line(320, 96, 320, 176, RED, 2.8), f'<circle cx="320" cy="92" r="7" fill="{RED}"/>', text(350, 98, '0.5', 17, RED)]
b += [f'<rect x="{90+160*j}" y="214" width="140" height="46" rx="10" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'+text(160+160*j, 245, str(j+1), 22) for j in range(3)]
save('play-still.svg', 640, 290, b, 'A rope with a marked box, and below it the same box larger and cut into three pieces. The place 0.5 is in the middle piece. Below are three buttons, 1, 2 and 3')
