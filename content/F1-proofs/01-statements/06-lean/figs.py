"""The pictures of F1 1.6: the window that says no, the line that somebody must look at, two papers that hold, and the first hole."""
from math import cos, pi, sin

from kit import GREEN, INK, PAPER, RED, SKIN, arrow, cat, line, person, save, text

OAK, BRASS, WALL, BOARD, IRON = '#6b4a32', '#c9a13b', '#efe6d2', '#e8dcc0', '#4b5058'
NIGHT, STONE, GRASS = '#222b45', '#8d877b', '#46543f'
VERNAXA = ('officer', dict(h=112, coat='#3c7048', hair='#9a5a2e'))


def dovenn(x, y, s=1.0, look=1, arm=-62, sister=False):
    """The toll keeper: tall and thin, a long grey coat, ink on the cuffs. His sister has a plum coat and a knot of hair."""
    a = arm*pi/180; ax, ay = 6+44*cos(a), -114-44*sin(a); cx, cy = 6+34*cos(a), -114-34*sin(a)
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})">'+''.join(f'<path d="M{d} -22 V-3 H{d+11}" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>' for d in (-6, 5))
    g += '<path d="M-8 -118 L8 -118 L12 -20 L-13 -20 Z" fill="#85868d" stroke="#85868d" stroke-width="6" stroke-linejoin="round"/><path d="M3 -118 L4 -20" stroke="#5f6068" stroke-width="1.5"/>'
    g += ''.join(f'<circle cx="8" cy="{y0}" r="1.8" fill="{INK}"/>' for y0 in (-100, -84, -68))
    g += f'<path d="M6 -114 L{ax:.1f} {ay:.1f}" stroke="{PAPER}" stroke-width="11" stroke-linecap="round"/><path d="M6 -114 L{cx:.1f} {cy:.1f}" stroke="#74757d" stroke-width="8" stroke-linecap="round"/><path d="M{cx:.1f} {cy:.1f} L{ax:.1f} {ay:.1f}" stroke="#2b3a67" stroke-width="8"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="4.6" fill="{SKIN}"/>'
    g += f'<ellipse cx="1" cy="-139" rx="13" ry="17" fill="{SKIN}"/><path d="M12 -141 L20 -134 L12 -132 Z" fill="{SKIN}"/><path d="M-13 -136 C-18 -156 0 -162 13 -152 C4 -152 -6 -150 -8 -138 Z" fill="#4d4540"/>'
    if sister: g = g.replace('#85868d', '#7a4a72').replace('#74757d', '#6b3f64')+'<circle cx="-11" cy="-153" r="8" fill="#4d4540"/>'
    return g+f'<circle cx="5" cy="-142" r="1.7" fill="{INK}"/><circle cx="11" cy="-142" r="1.7" fill="{INK}"/><path d="M5 -128 h8" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/></g>'


def scribble(x, y, w, c=INK, k=1.6):
    """A line of writing that cannot be read."""
    n = max(2, int(w/7)); return f'<path d="M{x:.1f} {y:.1f} '+' '.join(f'q{w/n/2:.1f} {-5 if i % 3 else -8} {w/n:.1f} 0' for i in range(n))+f'" fill="none" stroke="{c}" stroke-width="{k}" stroke-linecap="round"/>'


def lamp(x, y, s=1.0, on=True):
    """The red lamp as a small picture."""
    g = f'<g transform="translate({x} {y}) scale({s})">'+('<circle r="25" fill="#e2572f" opacity=".25"/>' if on else '')
    return g+f'<path d="M-11 13 H11 L9 19 H-9 Z M-8 -13 Q0 -24 8 -13 Z" fill="{IRON}"/><rect x="-12" y="-13" width="24" height="26" rx="4" fill="{"#d9402a" if on else "#8e6d67"}" stroke="{INK}" stroke-width="2"/>'+('<circle r="6" fill="#ffe9a8"/>' if on else '')+'</g>'


def points(x, y, s=1.0):
    """Rails that divide, with a stone between them: stuck points."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-24 -4 H24 M-24 8 H24 M-10 -4 C4 -5 12 -12 22 -20" fill="none" stroke="{IRON}" stroke-width="3.4" stroke-linecap="round"/><path d="M-2 -8 l6 -10 l10 3 l3 8 l-9 4 Z" fill="#a9743f" stroke="{INK}" stroke-width="1.6"/></g>'


def free(x, y, s=1.0):
    """Rails that divide, with nothing between them."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-24 -4 H24 M-24 8 H24 M-10 -4 C4 -5 12 -12 22 -20" fill="none" stroke="{IRON}" stroke-width="3.4" stroke-linecap="round"/></g>'


def platform(x, y, n, s=1.0):
    """The number of a platform on a plate."""
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-19" y="-19" width="38" height="38" rx="5" fill="#fffdf7" stroke="{INK}" stroke-width="2.4"/>{text(0, 9, n, 26)}</g>'


def lantern(x, y):
    return f'<g transform="translate({x} {y})"><path d="M-9 0 C-9 -18 9 -18 9 0" fill="none" stroke="{BRASS}" stroke-width="2.4"/><rect x="-11" y="0" width="22" height="28" rx="3" fill="#ffe08a" stroke="{BRASS}" stroke-width="3"/><path d="M0 22 q-5 -7 0 -15 q5 8 0 15" fill="#e58a2b"/></g>'


def tick(x, y, s=1.0):
    """The clerk says yes."""
    return f'<path d="M{x-10*s} {y} l{8*s} {9*s} l{15*s} {-21*s}" fill="none" stroke="{GREEN}" stroke-width="{5.6*s}" stroke-linecap="round" stroke-linejoin="round"/>'


def stars(n, w, h): return ''.join(f'<circle cx="{(i*173+40) % w}" cy="{(i*67+20) % h}" r="{1.1+i % 3*.4}" fill="#fff" opacity=".85"/>' for i in range(n))


def stones(x, y, w, h):
    """A wall of stones."""
    g = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{STONE}"/>'
    for r in range(int(h/34)+1):
        yy = y+r*34; g += line(x, yy, x+w, yy, '#756f64', 2)
        g += ''.join(line(k, yy, k, min(yy+34, y+h), '#756f64', 2) for k in range(int(x)+(34 if r % 2 else 68), int(x+w), 68))
    return g


def window(x, y, w, h, bars=5, stamp=None):
    """The small window: a green shade, two hands in grey sleeves, a grille and a slot. stamp = height of the stamp over the desk."""
    m, d = x+w/2, y+h-14
    g = f'<rect x="{x-9}" y="{y-9}" width="{w+18}" height="{h+34}" fill="{OAK}" stroke="{INK}" stroke-width="2"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#5d4c33"/>'
    g += f'<path d="M{m-w*.17} {y+32} L{x+8} {y+h} H{x+w-8} L{m+w*.17} {y+32} Z" fill="#ffe9a8" opacity=".8"/><path d="M{m} {y} V{y+10}" stroke="{INK}" stroke-width="3"/><path d="M{m-w*.12} {y+9} H{m+w*.12} L{m+w*.22} {y+34} H{m-w*.22} Z" fill="#2f7a55" stroke="{INK}" stroke-width="2"/>'
    g += f'<rect x="{x}" y="{d}" width="{w}" height="14" fill="#8a6242"/>'
    g += f'<path d="M{x} {d-10} L{m-20} {d-7}" stroke="#8b8f94" stroke-width="19"/><circle cx="{m-15}" cy="{d-7}" r="9" fill="{SKIN}"/>'
    if stamp is None: g += f'<path d="M{x+w} {d-10} L{m+20} {d-7}" stroke="#8b8f94" stroke-width="19"/><circle cx="{m+15}" cy="{d-7}" r="9" fill="{SKIN}"/>'
    else:
        u = d-stamp; g += f'<path d="M{x+w} {d-22} L{m+45} {u-16}" stroke="#8b8f94" stroke-width="19"/><path d="M{m+24} {u} h34 v-10 h-12 v-24 h-10 v24 h-12 Z" fill="{RED}" stroke="{INK}" stroke-width="2"/><circle cx="{m+41}" cy="{u-20}" r="9" fill="{SKIN}"/>'
    g += ''.join(line(x+w*(k+1)/(bars+1), y, x+w*(k+1)/(bars+1), y+h, '#22262b', 4) for k in range(bars))+line(x, y+h*.5, x+w, y+h*.5, '#22262b', 4)
    return g+f'<rect x="{m-w*.32}" y="{y+h+7}" width="{w*.64}" height="9" rx="4" fill="#14161a"/>'


def paper(x, y, w, h, *inner, turn=0): return f'<g transform="translate({x} {y}) rotate({turn})"><rect width="{w}" height="{h}" fill="#fffdf7" stroke="{INK}" stroke-width="1.8"/>'+''.join(inner)+'</g>'


def three(x, y, w, turn=0, ticks=True):
    """A paper with three lines, each with a yes."""
    k = w/150; return paper(x, y, w, 104*k, *(f'<circle cx="{13*k}" cy="{(24+i*30)*k}" r="{3.2*k}" fill="{INK}"/>'+scribble(24*k, (27+i*30)*k, (76 if i else 62)*k)+(tick(128*k, (22+i*30)*k, .85*k) if ticks else '') for i in range(3)), turn=turn)


# ---- 1: ten past ten at the window
b = [f'<rect width="760" height="430" fill="{NIGHT}"/>', stars(30, 330, 200), f'<path d="M0 250 C90 226 200 232 330 240 V430 H0 Z" fill="#313d58"/><path d="M0 352 C200 338 540 340 760 350 V430 H0 Z" fill="{GRASS}"/>', stones(300, 34, 460, 330), f'<path d="M288 34 H772 V16 H288 Z" fill="#a39c8e" stroke="{INK}" stroke-width="2"/>']
b += ['<ellipse cx="490" cy="398" rx="170" ry="22" fill="#ffe9a8" opacity=".28"/>', window(384, 118, 212, 134)]
b += [paper(444, 262, 92, 60, scribble(9, 20, 74), scribble(9, 40, 52), f'<path d="M12 45 H60 M12 50 H60" stroke="{RED}" stroke-width="2"/>', turn=4)]
b += [f'<circle cx="674" cy="104" r="34" fill="#fffdf7" stroke="{INK}" stroke-width="4"/>', *(line(674+27*sin(i*pi/6), 104-27*cos(i*pi/6), 674+31*sin(i*pi/6), 104-31*cos(i*pi/6), INK, 2.4) for i in range(12))]
b += [line(674, 104, 674+17*sin(305*pi/180), 104-17*cos(305*pi/180), INK, 4.4), line(674, 104, 674+25*sin(pi/3), 104-25*cos(pi/3), INK, 2.8)]
b += [person('oliver', 352, 414, 1.42, 1, 30), person('alice', 254, 416, 1.42, 1, -20), person(VERNAXA, 664, 412, 1.42, -1, -30), paper(604, 300, 34, 44, *(scribble(5, 12+k*11, 22, k=1.2) for k in range(3)), turn=8)]
b += [person('abel', 132, 412, 1.22, 1), cat(56, 414, 1.0)]
save('1-window.svg', 760, 430, b, 'Night at a gate of stone. In a small window with a grille two hands in grey sleeves lie under a green lampshade, and a paper hangs out of the slot. Oliver, Alice, the professor and the cat look at it, the guard holds a form, and the clock on the wall shows ten past ten')

# ---- 2: somebody runs and looks
b = [f'<rect width="760" height="430" fill="{NIGHT}"/>', stars(34, 760, 200), f'<path d="M330 262 C470 226 600 232 760 214 V430 H330 Z" fill="#313d58"/><path d="M0 352 C200 338 540 340 760 346 V430 H0 Z" fill="{GRASS}"/>', stones(0, 30, 300, 334), window(48, 74, 204, 130, 4, stamp=40)]
b += [three(80, 222, 150, -2)]
b += [*(line(x, 380, x-14, 404, '#332a22', 8) for x in range(470, 790, 38)), line(452, 382, 760, 382, '#8b929a', 5), line(444, 402, 760, 402, '#8b929a', 5), '<path d="M560 382 C620 380 690 366 760 340" fill="none" stroke="#8b929a" stroke-width="5"/>']
b += ['<circle cx="585" cy="196" r="150" fill="#ffd97a" opacity=".13"/><circle cx="580" cy="284" r="84" fill="#ffd97a" opacity=".2"/>', '<rect x="634" y="84" width="9" height="292" fill="#7b828b"/>', lamp(638, 92, 1.9, False)]
b += [person('alice', 540, 412, 1.62, 1, 60), lantern(579, 276), '<path d="M430 396 q-24 6 -44 0 M452 408 q-26 6 -52 2 M424 382 q-14 3 -26 0" fill="none" stroke="#cfd6e6" stroke-width="3" stroke-linecap="round" opacity=".7"/>']
b += [person('oliver', 318, 416, 1.42, -1, 40)]
save('2-lamp.svg', 760, 430, b, 'On the left a hand behind the grille holds a stamp in the air, and the paper under it has three lines with three ticks. Oliver watches the stamp. On the right Alice holds a yellow lantern up to the red lamp on its pole, and the lamp is dark')

# ---- 3: two papers that hold
b = [f'<rect width="760" height="410" fill="{NIGHT}"/>', stars(40, 760, 210), f'<path d="M0 268 C120 262 250 210 380 206 C510 210 640 262 760 268 V410 H0 Z" fill="#313d58"/><path d="M0 344 C200 330 560 330 760 344 V410 H0 Z" fill="{GRASS}"/>']
b += [*(line(x, 372, x, 392, '#332a22', 7) for x in range(214, 560, 26)), line(200, 376, 560, 376, '#8b929a', 4), line(200, 388, 560, 388, '#8b929a', 4)]
b += [stones(0, 40, 176, 316), window(24, 74, 128, 92, 4), stones(584, 40, 176, 316), window(608, 74, 128, 92, 4)]
b += [three(200, 58, 150, -4), three(410, 48, 150, 4), dovenn(200, 396, 1.36, 1, -40), dovenn(560, 396, 1.3, -1, -40, True)]
b += [f'<rect x="{x}" y="{y}" width="26" height="17" rx="2" fill="none" stroke="#cfd6e6" stroke-width="2" stroke-dasharray="4 4" transform="rotate({t} {x} {y})"/><path d="M{x} {y} l13 9 l13 -9" fill="none" stroke="#cfd6e6" stroke-width="2" stroke-dasharray="4 4" transform="rotate({t} {x} {y})"/>' for x, y, t in ((322, 262, -8), (412, 256, 8))]
save('3-sisters.svg', 760, 410, b, 'Two small windows at the two ends of a railway. Beside each window hangs a paper with three lines and three ticks. The toll keeper stands on the left and his sister on the right, and between them two letters are drawn only with dashes, because nobody wrote them')

# ---- 4: the town in the hole
DOORS = ['#7a4a2b', '#2f6b5e', '#8f2f3f', '#35557a', '#a8742e', '#5a4a72']
b = ['<defs><clipPath id="hole"><circle cx="300" cy="205" r="176"/></clipPath></defs>', '<rect width="760" height="410" fill="#4f8a63"/><path d="M0 14 H760 M0 396 H760" stroke="#e9f1e4" stroke-width="4"/>', '<g clip-path="url(#hole)"><rect width="760" height="410" fill="#cfe3ec"/><circle cx="392" cy="82" r="24" fill="#ffd36b"/><path d="M0 268 H760 V410 H0 Z" fill="#cbbfa6"/>']
for i, (x, w, h, c) in enumerate(((112, 126, 150, '#e9cfae'), (238, 118, 122, '#cfd5c0'), (356, 128, 162, '#d9b7a0'))):
    b += [f'<rect x="{x}" y="{270-h}" width="{w}" height="{h}" fill="{c}" stroke="{INK}"/><path d="M{x-5} {270-h} L{x+w/2} {270-h-32} L{x+w+5} {270-h} Z" fill="#b4533a" stroke="{INK}"/><rect x="{x+w/2-8}" y="{270-h+6}" width="16" height="13" fill="#7fb0ca" stroke="{INK}"/>']
    for k in range(6):
        dx, dy = x+12+k % 3*(w-14)/3, 270-k//3*50; b += [f'<rect x="{dx:.1f}" y="{dy-42}" width="22" height="42" fill="{DOORS[(k*5+i*2) % 6]}" stroke="{INK}"/><circle cx="{dx+17:.1f}" cy="{dy-20}" r="1.8" fill="{BRASS}"/>']
b += [person(('abel', dict(h=132, coat='#8f2f3f', hair='#7d5a3c')), 238, 350, 1.0, 1, 34), person(('clara', dict(h=130, coat='#31564f', hair='#26211f')), 368, 350, 1.0, -1, 34), paper(280, 224, 28, 36, *(scribble(4, 10+k*10, 19, k=1.2) for k in range(3)), turn=-6), paper(300, 236, 28, 36, *(scribble(4, 10+k*10, 19, k=1.2) for k in range(3)), turn=6)]
b += [f'<circle cx="{x}" cy="243" r="4.4" fill="#d9402a" opacity=".55"/>' for x in (246, 360)]
b += ['</g>', f'<circle cx="300" cy="205" r="176" fill="none" stroke="{INK}" stroke-width="3"/>', '<circle cx="700" cy="205" r="176" fill="#5f9a73" stroke="#e9f1e4" stroke-width="5" stroke-dasharray="14 9"/>']
save('4-town.svg', 760, 410, b, 'A green ticket seen from very near. Through its first hole one sees a sunny street where each house has six doors and one window. Two people with red cheeks hold papers up to the noses of each other. The next circle of the ticket has no hole yet')

# ---- the still of the play
b = [f'<rect width="620" height="330" fill="{WALL}"/>', stones(408, 0, 212, 330), window(444, 70, 140, 108, 4), tick(514, 250, 2.4)]
rows = [(IRON, lambda y: points(120, y, .95)+arrow(160, y, 196, y, INK, 4, 14)+lamp(236, y, .95)), (IRON, lambda y: lamp(120, y, .95, False)), (GREEN, lambda y: free(120, y+4, 1.05)), (GREEN, lambda y: platform(120, y, 2, .95))]
b += [paper(40, 26, 330, 278)]
for i, (c, pic) in enumerate(rows): y = 64+i*67; b += [line(64, y-24, 64, y+24, c, 7), pic(y)]
b += [tick(330, 198, 1.2), tick(330, 265, 1.2)]
save('play-still.svg', 620, 330, b, 'A paper with four lines beside the small window. The first two are given: a sign from stuck points to a burning lamp, and a dark lamp. The next two are new and have a tick each: points that are free, and the number 2')
