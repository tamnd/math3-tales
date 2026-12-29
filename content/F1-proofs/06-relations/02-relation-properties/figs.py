"""The pictures of F1 6.2: the queue in front of the guildhall, the rule of the next door, the slate of the scribe, the four questions."""
from math import atan2, cos, hypot, pi, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, cat, line, person, save, text

SKY, STONE, STONE2, WOOD, WALL = '#dbe7ea', '#cfc6b4', '#b9ae98', '#8a5a33', '#eadfc8'


def sweep(x, y, s=1.0, look=1, arm=None):
    """The chimney sweep: black from top to toe, a top hat, a brush on the shoulder."""
    g = person(('edmund', dict(h=130, coat='#2c2b2e', hair='#1f1d1c', legs='#2c2b2e')), x, y, s, look, arm)
    d = '<path d="M0 -84 L12 -84 L15 -20 L-4 -20 Z" fill="#3a393d"/><path d="M-14 -122 L-12 -152 H13 L15 -122 Z" fill="#26252a" stroke="#1f1d1c" stroke-width="1.4"/><path d="M-22 -121 H24" stroke="#1f1d1c" stroke-width="5" stroke-linecap="round"/>'
    d += '<path d="M-20 -30 L-34 -150" stroke="#8a5a33" stroke-width="4"/>'+''.join(f'<path d="M-35 -156 L{-35+26*cos(a):.1f} {-156+26*sin(a):.1f}" stroke="#1f1d1c" stroke-width="2.6"/>' for a in [k*pi/9 for k in range(18)])
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})">{d}</g>'


def scribe(x, y, s=1.0, look=1, arm=None, long=True):
    """One of the two scribes: a grey gown, a quill behind the ear, long or short sleeves."""
    g = person(('bernard', dict(h=126, coat='#5c6a78' if long else '#8a7a55', hair='#cfcabd' if long else '#b9834a')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-6 -112 Q-22 -128 -30 -146 Q-16 -138 -4 -116 Z" fill="#fff" stroke="{INK}" stroke-width="1.1"/></g>'


def house(x, y, w, h, c, letter, roof='#a5502f'):
    """A narrow house on the line y; its door carries a letter."""
    g = f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="2"/><path d="M{x-10} {y-h} L{x+w/2} {y-h-52} L{x+w+10} {y-h} Z" fill="{roof}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
    dx = x+w/2-26
    return g+f'<path d="M{dx} {y} V{y-82} Q{dx+26} {y-104} {dx+52} {y-82} V{y} Z" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><circle cx="{dx+43}" cy="{y-42}" r="3.4" fill="{GOLD}" stroke="{INK}"/><circle cx="{dx+26}" cy="{y-66}" r="14" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>'+text(dx+26, y-59.5, letter, 19)


def goose(x, y, s=1.0, look=1):
    return f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-22 -14 Q-20 0 0 0 Q18 0 18 -16 Q18 -22 13 -26 Q11 -42 14 -50 Q18 -58 9 -60 Q1 -60 2 -48 Q3 -34 -2 -28 Q-18 -30 -30 -22 Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/><path d="M14 -56 L26 -53 L15 -50 Z" fill="#e58a2b" stroke="{INK}" stroke-width="1"/><circle cx="10" cy="-55" r="1.6" fill="{INK}"/><path d="M-4 0 v9 h7 M5 0 v9 h7" stroke="#e58a2b" stroke-width="2.6" fill="none"/></g>'


def road(p, q, bend=0.0, r=34, c=INK, w=3.2, head=13):
    """An arrow from the circle around p to the circle around q, bent to its left side by bend."""
    (x1, y1), (x2, y2) = p, q
    d = hypot(x2-x1, y2-y1); ux, uy = (x2-x1)/d, (y2-y1)/d
    mx, my = (x1+x2)/2+uy*bend, (y1+y2)/2-ux*bend
    a, b = atan2(my-y1, mx-x1), atan2(y2-my, x2-mx)
    sx, sy, ex, ey = x1+r*cos(a), y1+r*sin(a), x2-r*cos(b), y2-r*sin(b)
    g = f'<path d="M{sx:.1f} {sy:.1f} Q{mx:.1f} {my:.1f} {ex-head*.7*cos(b):.1f} {ey-head*.7*sin(b):.1f}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
    return g+'<path d="M'+' L'.join(f'{ex-k*cos(b+t):.1f} {ey-k*sin(b+t):.1f}' for k, t in ((0, 0), (head, .42), (head, -.42)))+f' Z" fill="{c}"/>'


def loop(x, y, r=34, c=INK, side=1):
    x0, y0, x1, y1 = x+side*r*.72, y-r*.72, x+side*r*.98, y+r*.28
    return f'<path d="M{x0:.1f} {y0:.1f} C{x+side*r*1.6:.1f} {y-r*2.1:.1f} {x+side*r*3:.1f} {y-r*.7:.1f} {x1+side*10:.1f} {y1+1:.1f}" fill="none" stroke="{c}" stroke-width="3.2" stroke-linecap="round"/><path d="M{x1:.1f} {y1+3:.1f} L{x1+side*13:.1f} {y1-9:.1f} L{x1+side*15:.1f} {y1+6:.1f} Z" fill="{c}"/>'


def icon(k, x, y, s=1.0):
    """The sign beside a door: brush, bag, sack, goose, lantern."""
    if k == 'D': return goose(x, y+20*s, .74*s)
    g = {'A': ''.join(f'<path d="M0 -8 L{17*cos(a):.1f} {-8+17*sin(a):.1f}" stroke="#1f1d1c" stroke-width="2.6"/>' for a in [j*pi/7 for j in range(14)])+'<path d="M0 -8 V24" stroke="#8a5a33" stroke-width="4"/>',
         'B': f'<path d="M-7 -8 Q-7 -18 0 -18 Q7 -18 7 -8" fill="none" stroke="{INK}" stroke-width="3"/><rect x="-20" y="-9" width="40" height="28" rx="5" fill="#6e4a35" stroke="{INK}" stroke-width="1.6"/><path d="M0 -3 V13 M-8 5 H8" stroke="#fff" stroke-width="5"/>',
         'C': f'<path d="M-15 20 Q-22 0 -9 -11 L-13 -20 H13 L9 -11 Q22 0 15 20 Z" fill="#f3ecd9" stroke="{INK}" stroke-width="1.7"/><path d="M-10 -11 H10" stroke="#a5502f" stroke-width="3"/>',
         'E': f'<path d="M-8 -13 Q0 -26 8 -13" fill="none" stroke="{INK}" stroke-width="2.4"/><path d="M-11 -12 H11 L8 -5 H-8 Z M-11 20 H11 V14 H-11 Z" fill="#4a4a55" stroke="{INK}"/><rect x="-8" y="-5" width="16" height="19" fill="#ffd76a" stroke="{INK}" stroke-width="1.4"/>'}[k]
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def keeper(x, y, s=1.0, look=1, arm=None):
    """The doorkeeper: a long red coat, and eleven keys on a ring."""
    g = person(('bernard', dict(h=134, coat='#7d2f35', hair='#4a3a2e')), x, y, s, look, arm)
    d = f'<circle cx="12" cy="-50" r="8" fill="none" stroke="{GOLD}" stroke-width="2.4"/>'+''.join(f'<path d="M{x} {y} l{dx} 17 m-1 -1 h5 m-6 -4 h4" fill="none" stroke="{GOLD}" stroke-width="2.4" stroke-linecap="round"/>' for x, y, dx in ((5, -46, -6), (9, -42, -3), (13, -42, 1), (17, -44, 5), (20, -48, 9)))
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})">{d}</g>'


def mayor(x, y, s=1.0, look=1, arm=None):
    """Grovexa, the mayor: tall, a dark green gown, a silver chain."""
    g = person(('clara', dict(h=138, coat='#2f5d50', hair='#5a5550')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-11 -84 Q1 -58 13 -84" fill="none" stroke="#d9dde0" stroke-width="3.6"/><path d="M-11 -84 Q1 -58 13 -84" fill="none" stroke="{INK}" stroke-width=".7"/><circle cx="1" cy="-68" r="6" fill="#d9dde0" stroke="{INK}"/></g>'


def tick(x, y, ok, s=1.0):
    return f'<path d="M{x-9*s} {y} l{7*s} {8*s} l{12*s} {-17*s}" fill="none" stroke="{GREEN}" stroke-width="{5*s}" stroke-linecap="round" stroke-linejoin="round"/>' if ok else line(x-8*s, y-8*s, x+8*s, y+8*s, RED, 5*s)+line(x+8*s, y-8*s, x-8*s, y+8*s, RED, 5*s)


def dot(x, y, k='', r=20, c=PAPER): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="2"/>'+(text(x, y+r*.36, k, r*1.05) if k else '')


if __name__ == '__main__':
    # ---- 1: the queue in front of the guildhall
    b = [f'<rect width="760" height="440" fill="{SKY}"/><path d="M0 344 H760 V440 H0 Z" fill="{STONE}"/>']
    b += [f'<path d="M{x} {y} h{w}" stroke="{STONE2}" stroke-width="3" stroke-linecap="round"/>' for x, y, w in ((60, 420, 50), (190, 384, 60), (350, 428, 46), (470, 372, 60), (580, 424, 60), (700, 392, 40))]
    b += [f'<rect x="20" y="96" width="270" height="250" fill="{WALL}" stroke="{INK}" stroke-width="2"/><path d="M4 98 L155 18 L306 98 Z" fill="#7c4a3a" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>']
    b += [f'<rect x="{x}" y="112" width="40" height="62" fill="{c}" stroke="{INK}" stroke-width="1.6"/><path d="M{x} 174 l20 -12 l20 12 v14 l-20 -12 l-20 12 Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/>' for x, c in ((32, '#c98f3a'), (83, '#8fa9b8'), (134, '#a5502f'), (185, '#5b7a4a'), (236, '#6b5b8c'))]
    b += [f'<path d="M94 346 V236 Q155 178 216 236 V346 Z" fill="{WOOD}" stroke="{INK}" stroke-width="2.4"/><path d="M155 207 V346" stroke="{INK}" stroke-width="2"/><circle cx="146" cy="290" r="4" fill="{GOLD}" stroke="{INK}"/><circle cx="164" cy="290" r="4" fill="{GOLD}" stroke="{INK}"/>', ''.join(text(x, 262, '?', 40, GOLD) for x in (120, 155, 190))]
    b += [keeper(262, 402, 1.05, 1, 20), sweep(340, 404, 1.0, -1, 10), person(('clara', dict(h=116, coat='#b06a7e', hair='#c9c2b4')), 424, 402, 1.0, -1, 12), goose(464, 410, .8, -1), goose(498, 402, .7, -1)]
    b += [person(('bernard', dict(h=112, coat='#4d5a78', hair='#f0eee8')), 548, 400, 1.0, -1, 6), line(528, 356, 522, 402, WOOD, 4), scribe(610, 402, .98, -1, 6, long=False), person('oliver', 668, 420, 1.0, -1, 40), person('alice', 716, 424, .96, -1), cat(388, 428, .62, look=-1)]
    save('1-queue.svg', 760, 440, b, 'The guildhall with five banners and a closed double door with three question marks. In front stands the doorkeeper with a ring of keys. A queue: the chimney sweep, a lady with two geese, an old gentleman with a stick, a scribe, Oliver and Alice')

    # ---- 2: the rule of the next door
    b = [f'<rect width="760" height="400" fill="{SKY}"/><path d="M0 268 H760 V400 H0 Z" fill="{STONE}"/>']
    for i, (k, c, r) in enumerate(zip('ABCDE', ('#d9c49a', WALL, '#c9d2c0', '#e2cfae', '#d6c3c0'), ('#a5502f', '#7c4a3a', '#a5502f', '#7c4a3a', '#5c6a78'), strict=True)): b.append(house(28+i*146, 270, 120, 128, c, k, r))
    X = [88+i*146 for i in range(5)]
    b += [f'<ellipse cx="{(X[0]+X[1])/2}" cy="318" rx="118" ry="38" fill="{BLUE}" fill-opacity=".16" stroke="{BLUE}" stroke-width="3"/><ellipse cx="{(X[1]+X[2])/2}" cy="318" rx="118" ry="38" fill="{GREEN}" fill-opacity=".18" stroke="{GREEN}" stroke-width="3"/>']
    b += [dot(x, 318, k, 19) for x, k in zip(X[:3], 'ABC', strict=True)]+[dot(x, 318, k, 15, '#e9e2d2') for x, k in zip(X[3:], 'DE', strict=True)]
    b += [f'<path d="M{X[0]} 344 Q{X[1]} 412 {X[2]} 344" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="7 6"/>', f'<circle cx="{X[1]}" cy="379" r="15" fill="{PAPER}"/>', tick(X[1], 379, False, .9)]
    save('2-lane.svg', 760, 400, b, 'Five houses A to E in a row. A blue loop goes round A and B, a green loop goes round B and C, so B lies in both. A dashed line from A to C is crossed out')

    # ---- 3: the slate of the scribe
    b = [f'<rect width="760" height="380" fill="{WALL}"/><path d="M0 326 H760 V380 H0 Z" fill="{STONE}"/>', f'<rect x="150" y="26" width="580" height="250" rx="8" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><rect x="164" y="40" width="552" height="222" fill="#39403f"/>']
    W = '#f2efe4'
    for i in range(3):
        x = 180+i*180
        b += [text(x+18, 78, str(i+1), 30, GOLD), f'<circle cx="{x+30}" cy="166" r="13" fill="{W}"/><circle cx="{x+130}" cy="166" r="13" fill="#9fb3b0"/>']
        b.append(road((x+30, 166), (x+130, 166), 18 if i else 0, 17, W, 3.6, 15))
        if i: b.append(road((x+130, 166), (x+30, 166), 18, 17, '#f0c24a' if i == 1 else W, 3.6, 15))
        if i == 2: b.append(f'<path d="M{x+20} 152 C{x-18} 104 {x+78} 104 {x+42} 149" fill="none" stroke="#f0c24a" stroke-width="3.6"/><path d="M{x+37} 153 l1 -16 l12 9 Z" fill="#f0c24a"/>')
        if i: b.append(line(x-2, 62, x-2, 240, '#6c7674', 2))
    b += [scribe(84, 356, 1.18, 1, 30, long=False)]
    save('3-slate.svg', 760, 380, b, 'A scribe with a slate. On it three steps. One: an arrow from a white dot to a grey dot. Two: the arrow back is added. Three: a loop at the white dot is added')

    # ---- 4: the four questions and the four rules
    b = [f'<rect width="760" height="470" fill="{PAPER}"/>']
    cx = [214, 368, 522, 676]
    b += [f'<rect x="{x-73}" y="14" width="146" height="146" rx="8" fill="{"#f6efdc" if i < 3 else "#e3eaf3"}" stroke="#b7ab8e" stroke-width="1.6"/>' for i, x in enumerate(cx)]
    b += [loop(cx[0]-14, 98, 16, BLUE), dot(cx[0]-14, 98, r=13)]
    for i, c in ((1, BLUE), (3, RED)): b += [road((cx[i]-42, 88), (cx[i]+42, 88), 24, 16, INK, 3.4, 14), road((cx[i]+42, 88), (cx[i]-42, 88), 24, 16, c, 3.4, 14), dot(cx[i]-42, 88, r=13), dot(cx[i]+42, 88, r=13)]
    b += [tick(cx[3], 106, False, 1.2)]
    b += [road((cx[2]-48, 118), (cx[2], 48), 0, 16, INK, 3.4, 14), road((cx[2], 48), (cx[2]+48, 118), 0, 16, INK, 3.4, 14), road((cx[2]-48, 118), (cx[2]+48, 118), 0, 16, BLUE, 3.4, 14), dot(cx[2]-48, 118, r=13), dot(cx[2], 48, r=13), dot(cx[2]+48, 118, r=13)]
    hut = lambda x, y: f'<path d="M{x-15} {y+16} V{y-4} L{x} {y-18} L{x+15} {y-4} V{y+16} Z" fill="#d9c49a" stroke="{INK}" stroke-width="1.7"/><path d="M{x-4} {y+16} v-11 h8 v11" fill="{WOOD}"/>'
    lab = [lambda y: icon('A', 38, y-2, .9)+road((52, y), (84, y), 0, 2, INK, 3, 12)+icon('B', 106, y-2, .82), lambda y: hut(50, y)+hut(84, y),
           lambda y: text(72, y+9, '91 \u2265 44', 25), lambda y: f'<ellipse cx="70" cy="{y+2}" rx="26" ry="13" fill="#c9a36b" stroke="{INK}" stroke-width="1.8"/>'+''.join(f'<circle cx="{70+a}" cy="{y+2+c}" r="7" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>' for a, c in ((-34, -4), (34, -4), (-12, -20), (12, -20)))+dot(128, y+16, r=7)]
    for i, v in enumerate(((0, 0, 0, 0), (1, 1, 0, 0), (1, 0, 1, 1), (0, 1, 1, 0))):
        y = 202+i*70; b += [line(14, y-35, 746, y-35, '#d8cfb8', 1.4), lab[i](y)]+[tick(x, y, ok, 1.15) for x, ok in zip(cx, v, strict=True)]
    save('4-questions.svg', 760, 470, b, 'A table with four questions as columns: a loop, an arrow back, a short cut, and two opposite arrows crossed out. Four rules as rows. Knowing: no, no, no, no. Next door: yes, yes, no, no. At least as old: yes, no, yes, yes. The same table: no, yes, yes, no')

    # ---- the play, standing still: three people and four arrows
    Q = [(120, 186), (210, 52), (300, 186)]
    b = [f'<rect width="420" height="236" fill="{STONE}"/>', road(Q[0], Q[1], 0, 25, BLUE, 3, 13), road(Q[1], Q[2], 0, 25, BLUE, 3, 13), road(Q[0], Q[2], 0, 25, BLUE, 3, 13), loop(*Q[1], 24, BLUE)]
    b += [dot(x, y, k, 24) for (x, y), k in zip(Q, 'ABC', strict=True)]+[text(50, 56+i*52, '?', 34, RED) for i in range(3)]
    save('play-still.svg', 420, 236, b, 'Three people A, B and C with arrows between them, and three question marks at the side')
