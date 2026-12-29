"""The pictures of A2 1.2. The twelve lines of the board are computed."""
from math import cos, radians, sin, sqrt

from kit import BLUE, INK, RED, SKIN, cat, line, person, save, text

NIGHT = '#24262e'
GLOW = '#f6dd9a'
CREAM = '#f3ead6'
BRASS = '#c79a2b'


def lamp(x, y, s=1.0, lit=True):
    """The one lamp, standing on its base or held at its ring; (x, y) is the middle of the base."""
    glass = GLOW if lit else '#6b7280'
    g = f'<path d="M-12 0 H12 L9 -9 H-9 Z M-8 -36 H8 L5 -45 H-5 Z" fill="#6b4a2a" stroke="{INK}" stroke-width="1.2"/><rect x="-9" y="-36" width="18" height="27" rx="4" fill="{glass}" stroke="{INK}" stroke-width="1.4"/>'
    if lit: g += '<path d="M0 -12 C-7 -18 -2 -23 0 -31 C3 -23 7 -18 0 -12 Z" fill="#e8762c"/>'
    g += f'<path d="M-6 -45 C-9 -62 9 -62 6 -45" fill="none" stroke="{INK}" stroke-width="2"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def dunmirra(x, y, s=1.0, look=1, arm=None):
    """The forewoman: tall, bent a little, a leather apron with chalk in the pocket, and shut eyes."""
    g = person(('clara', dict(h=154, coat='#44566b', hair='#6a4a35', legs='#2f2c2a')), 0, 0, 1, 1, arm)
    g += '<rect x="2" y="-66" width="9" height="11" fill="none" stroke="#7a552c" stroke-width="1.3"/><rect x="5" y="-72" width="3.4" height="10" rx="1" fill="#fff" stroke="#999" stroke-width=".5"/>'
    g += f'<path d="M1 -141 H7 V-135 H1 Z M9 -141 H14 V-135 H9 Z" fill="{SKIN}"/><path d="M1.5 -138 q2.5 2.4 5 0 M9 -138 q2.4 2.4 4.6 0" fill="none" stroke="{INK}" stroke-width="1.3" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s}) rotate(5)">{g}</g>'


def dial(x, y, r, a=0.0, dim=False):
    """A dial of Number Eight; its hand stands at the angle a, measured from the top."""
    face, rim, ink = ('#4a4844', '#4f463a', '#6a675f') if dim else (CREAM, '#8a6a2a', INK)
    t = radians(a-90)
    g = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{face}" stroke="{rim}" stroke-width="{r*.13:.1f}"/>'
    g += ''.join(line(x+r*.7*cos(radians(k)), y+r*.7*sin(radians(k)), x+r*.82*cos(radians(k)), y+r*.82*sin(radians(k)), ink, 1.3) for k in range(0, 360, 30))
    return g + line(x-r*.18*cos(t), y-r*.18*sin(t), x+r*.62*cos(t), y+r*.62*sin(t), ink if dim else '#9a6b10', r*.08) + f'<circle cx="{x}" cy="{y}" r="{r*.09:.1f}" fill="{ink}"/>'


def crate(x, y, w, h, c='#a9814f'):
    """A wooden crate; (x, y) is the left end of its base."""
    n = max(2, round(h/16))
    return f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="1.5"/>' + ''.join(line(x, y-h+h*i/n, x+w, y-h+h*i/n, '#6d4f30', 1.2) for i in range(1, n)) + line(x+7, y-h, x+7, y, '#6d4f30', 1.2) + line(x+w-7, y-h, x+w-7, y, '#6d4f30', 1.2)


FAINT = '#c9bfa8'


def heaps():
    W, H = 780, 230
    b = [f'<rect width="{W}" height="{H}" fill="{NIGHT}"/>']
    def o(d, w=2.4): return f'<path d="{d}" fill="none" stroke="{FAINT}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    for x in (30, 285, 540):
        b += [o(f'M{x} 226 L{x+210} 220 M{x} 236 L{x+210} 230 M{x+16} 236 V300 M{x+194} 231 V300')]
    # soft: a sack, half a loaf, a scarf, the cat
    b += [o('M48 224 C34 190 44 160 62 156 C56 148 58 142 64 140 H78 C84 142 84 150 80 156 C98 162 104 196 94 223 M62 156 H80'), o('M106 222 V200 C106 184 140 184 144 200 V221 M116 196 l4 10 M128 193 l4 11'), cat(192, 222, 1.35, '#121318'), '<path d="M181 163 l3 1 M192 163 l3 1" stroke="#e8b52c" stroke-width="4" stroke-linecap="round"/>']
    # cold: a pump handle, a brass plate with six numbers, a nose
    b += [o('M300 222 V150 M300 160 C330 140 352 150 366 176 M292 222 H310', 5), o('M382 221 V166 H456 V219 Z'), *(f'<circle cx="{398+20*j}" cy="{182+22*i}" r="3" fill="{FAINT}"/>' for i in range(2) for j in range(3)), o('M470 188 l8 0 l-4 6 z M474 194 v6 M460 192 h-9 M488 192 h9 M461 197 l-8 3 M487 197 l8 3')]
    # round: a sieve, a clock, a hat
    b += [f'<circle cx="590" cy="188" r="33" fill="none" stroke="{FAINT}" stroke-width="5"/>', *(line(590-28+7*k, 188-sqrt(max(0, 900-(28-7*k)**2)), 590-28+7*k, 188+sqrt(max(0, 900-(28-7*k)**2)), FAINT, .9) for k in range(1, 8)), *(line(590-sqrt(max(0, 900-(28-7*k)**2)), 188-28+7*k, 590+sqrt(max(0, 900-(28-7*k)**2)), 188-28+7*k, FAINT, .9) for k in range(1, 8))]
    b += [f'<circle cx="656" cy="197" r="23" fill="none" stroke="{FAINT}" stroke-width="3"/>', line(656, 197, 656, 182, FAINT, 2.5), line(656, 197, 668, 203, FAINT, 2.5), o('M686 219 C704 212 734 211 752 217 M698 213 C696 186 710 188 718 194 C728 186 742 190 740 212', 3)]
    save('2-heaps.svg', W, H, [b[0], '<g transform="translate(0 -92)">', *b[1:], '</g>'], 'Three crooked shelves in the dark with outlines of things. The cat sits on the first one, and its nose is on the second one')


def wheel(x, y, r, c, teeth, a=0.0):
    """A wheel with teeth."""
    g = ''.join(f'<rect x="{-3.2}" y="{-r-5}" width="6.4" height="9" fill="{c}" transform="translate({x} {y}) rotate({a+360*k/teeth:.1f})"/>' for k in range(teeth))
    return g + f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="1.5"/><circle cx="{x}" cy="{y}" r="{r*.2:.1f}" fill="{INK}"/>'


def frame(x, y, label, c=BRASS):
    """One gear in its frame: an axle on the left, an axle on the right, and the number between them."""
    return line(x-16, y, x+118, y, INK, 7) + f'<rect x="{x}" y="{y-32}" width="102" height="64" rx="8" fill="{c}" stroke="{INK}" stroke-width="2"/><circle cx="{x+51}" cy="{y}" r="25" fill="{CREAM}" stroke="{INK}" stroke-width="1.5"/>' + text(x+51, y+10, label, 28)


def turns(x, y, n):
    """A round arrow with the number of turns."""
    return f'<path d="M{x-19} {y+9} A21 21 0 1 1 {x+15} {y+15}" fill="none" stroke="{RED}" stroke-width="3.4"/><path d="M{x+15} {y+15} l12 -9 l-13 -4 z" fill="{RED}" transform="rotate(38 {x+15} {y+15})"/>' + text(x, y+8, n, 23, RED)


def gears():
    W, H = 780, 390
    b = []
    rows = [('2', '3', '1', '2', '6', '2 ⊕ 3 = 6', BRASS), ('2', '½', '1', '2', '1', '2 ⊕ ½ = 1', BRASS), ('2', '1', '1', '2', '2', '2 ⊕ 1 = 2', '#8fb08f')]
    for i, (p, q, s, t, u, f, c) in enumerate(rows):
        y = 72+122*i
        b += [turns(46, y, s), frame(96, y, p), turns(262, y, t), frame(312, y, q, c), turns(478, y, u), text(642, y+10, f, 30, BLUE)]
        if i < 2: b += [line(30, y+61, 750, y+61, '#d8d2c2', 1.4)]
    save('2-gears.svg', W, H, b, 'Three pairs of gears. Two and three make six turns, two and a half make one turn, two and one make two turns')


def wall():
    W, H = 780, 400
    b = [f'<rect width="{W}" height="{H}" fill="{NIGHT}"/>', f'<rect y="350" width="{W}" height="50" fill="#17181d" opacity=".7"/>']
    b += [line(20, 150, 700, 150, '#3a3b42', 5)]
    for i in range(8):
        x = 58+80*i
        b += [dial(x, 92, 31, 200+47*i, True)] + [line(x+37*cos(radians(k*9)), 92+37*sin(radians(k*9)), x+(43 if k % 5 == 0 else 40)*cos(radians(k*9)), 92+(43 if k % 5 == 0 else 40)*sin(radians(k*9)), '#8b8577', 1.1) for k in range(40)]
    b += ['<circle cx="180" cy="250" r="66" fill="none" stroke="#6a675f" stroke-width="9"/><circle cx="180" cy="250" r="9" fill="#6a675f"/>'] + [line(180, 250, 180+62*cos(radians(60*k+12)), 250+62*sin(radians(60*k+12)), '#6a675f', 5) for k in range(6)]
    b += ['<path d="M244 214 C262 236 262 266 244 288 L262 296 C282 266 282 234 262 204 Z" fill="#7a4a3a" stroke="#17181d" stroke-width="2"/>', line(270, 250, 304, 250, '#6a675f', 6)]
    b += ['<circle cx="420" cy="236" r="16" fill="#6a675f"/>', line(420, 236, 452, 262, '#8b8577', 8), line(452, 262, 476, 262, '#a9814f', 12)]
    b += [crate(396, 352, 74, 40, '#6d5638'), *(wheel(414+20*k, 312, 9, '#8a6a2a', 9, 9*k) for k in range(3))]
    b += [person('oliver', 516, 366, 1.12, -1, 12).replace('<g ', '<g opacity=".62" ', 1), dunmirra(668, 372, 1.02, -1, -48).replace('<g ', '<g opacity=".6" ', 1), lamp(735, 352, 1, False)]
    save('2-wall.svg', W, H, b, 'Oliver in the dark before a wall with eight dials, a wheel with a brake and a small crank. A box with gears lies at his feet')


def lines():
    W, H = 780, 236
    b = []
    cols = ['#e7a08a', '#9dbbe0', '#a5c99a']
    for p, (u, v) in enumerate(((1, 0), (0, 1), (1, 1), (1, 2))):
        x0 = 34+186*p
        for x in range(3):
            for y in range(3):
                k = (x*v-y*u) % 3  # the points of one line have the same k
                b += [f'<rect x="{x0+52*x}" y="{30+52*y}" width="52" height="52" fill="{cols[k]}" stroke="{INK}" stroke-width="2"/>', text(x0+52*x+26, 30+52*y+34, f'{x}{y}', 21, INK)]
    save('2-lines.svg', W, H, b, 'Four small boards. In each of them three lines with one direction cover the nine squares in three colours')


def still():
    W, H = 420, 250
    b = [f'<rect width="{W}" height="{H}" fill="{NIGHT}"/>', frame(66, 92, '?'), frame(236, 92, '3'), text(210, 190, '? ⊕ 3 = 3', 40, GLOW)]
    save('play-still.svg', W, H, b, 'A gear with a question mark and a gear with a three')


heaps()
gears()
wall()
lines()
still()
