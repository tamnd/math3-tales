"""The pictures of T1 7.2: four towers, the rule, how late it is on Friday, and the evening in front of the clock."""
from math import cos, pi, sin, sqrt

from kit import INK, PAPER, RED, arrow, cat, person, save, text

BRASS, BRASS2 = '#d9b45a', '#b98a35'
WALL, FLOOR = '#efe7d3', '#cdb78f'
BOLD = 'font-weight="700"'


def urra(x, y, s=1.0, look=1, arm=None):
    """Urradom, the gear cutter: about fifty, a red knot of hair, a green dress, a leather apron, a magnifying glass on her forehead."""
    g = person(('clara', dict(coat='#3f6b5e', hair='#b5502c', h=130)), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-14 -121 L14 -125" stroke="{INK}" stroke-width="2.6"/><circle cx="9" cy="-126" r="6.5" fill="#dcebf0" stroke="{BRASS2}" stroke-width="2.6"/></g>'


def boy(x, y, s=1.0, look=1, arm=None):
    """The apprentice: eleven, a grey shirt, brass filings in his dark hair."""
    g = person(('oliver', dict(coat='#8a7f6a', hair='#3a2f2a', h=106)), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})">'+''.join(f'<circle cx="{a}" cy="{b}" r="1.7" fill="#ffd764"/>' for a, b in ((-11, -97), (-6, -103), (1, -100), (6, -104), (-14, -91)))+'</g>'


def room(w, h, fl):
    """The workshop: a wall, a floor from height fl on."""
    return f'<rect width="{w}" height="{h}" fill="{WALL}"/><rect y="{fl}" width="{w}" height="{h-fl}" fill="{FLOOR}"/><path d="M0 {fl} H{w}" stroke="{INK}" stroke-width="1.6" opacity=".6"/>'


def day(x, y, s=1.0):
    """The brass figure Day: a skirt and a sun for a head. (x, y) is the point under her feet."""
    rays = ''.join(f'<line x1="{12*cos(k*pi/5):.1f}" y1="{-50+12*sin(k*pi/5):.1f}" x2="{18*cos(k*pi/5):.1f}" y2="{-50+18*sin(k*pi/5):.1f}" stroke="#c98a12" stroke-width="3"/>' for k in range(10))
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})">{rays}<path d="M-15 0 L-5 -38 H5 L15 0 Z" fill="#f2c84b" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/><circle cx="0" cy="-50" r="11" fill="#ffd95e" stroke="{INK}" stroke-width="2"/></g>'


def night(x, y, s=1.0):
    """The brass figure Night: a long blue cloak and a crescent for a head."""
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M-13 0 L-9 -36 Q0 -44 9 -36 L13 0 Z" fill="#3d5a80" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/><path d="M4 -64 A13 13 0 1 0 12 -44 A11 11 0 0 1 4 -64 Z" fill="#dfe6ee" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/></g>'


def frac(x, y, a, b, size=36, c=INK):
    return text(x, y-13, a, size, c, 'middle', BOLD)+f'<path d="M{x-28} {y} H{x+28}" stroke="{c}" stroke-width="3"/>'+text(x, y+size-1, b, size, c, 'middle', BOLD)


if __name__ == '__main__':
    # ---- 1: four towers that hang from their roofs
    b = ['<rect width="760" height="428" fill="#e4eef0"/>']
    floors, fr, cols = (2, 3, 4, 2), ((2, 1), (7, 3), (30, 13), (67, 29)), ('#efcf86', '#dd8a5e', '#8fb3a6', '#7fa8c4')
    for k in range(4):
        x = 34+k*184
        b += [f'<path d="M{x-10} 70 L{x+70} 14 L{x+150} 70 Z" fill="{RED}" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>']
        for i in range(k+1):
            y = 70+i*62
            b += [f'<rect x="{x}" y="{y}" width="140" height="62" fill="{cols[i]}" stroke="{INK}" stroke-width="2"/>', text(x+70, y+45, floors[i], 40, INK, 'middle', BOLD)]
            b += [f'<rect x="{x+j}" y="{y+18}" width="18" height="24" rx="8" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>' for j in (14, 108)]
        b += [frac(x+70, 372, *fr[k], 38, RED if k == 2 else INK)]
        if k < 3: b += [arrow(x+70, 74+62*(k+1), x+70, 322, INK, 2.2, 11)]
    save('1-floors.svg', 760, 428, b, 'Four towers that hang from red roofs, with one, two, three and four floors; the floors are numbered 2, 3, 4 and 2 from the top; under them stand the fractions 2 over 1, 7 over 3, 30 over 13 and 67 over 29')

    # ---- 2: the rule as a machine
    b = [room(760, 400, 352)]
    X = (120, 260, 400, 540)
    tops, bots = (2, 7, 30, 67), (1, 3, 13, 29)
    b += [f'<rect x="44" y="26" width="574" height="300" rx="14" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>']
    for x, q, p, d in zip(X, floors, tops, bots, strict=True):
        hot = x == 400
        b += [f'<rect x="{x-38}" y="40" width="76" height="60" fill="{cols[X.index(x)]}" stroke="{INK}" stroke-width="2"/>', text(x, 84, q, 40, INK, 'middle', BOLD)]
        b += [f'<circle cx="{x}" cy="{y}" r="36" fill="{BRASS if not hot else "#fff"}" stroke="{RED if hot else INK}" stroke-width="{4 if hot else 2}"/>'+text(x, y+13, v, 38, RED if hot else INK, 'middle', BOLD) for y, v in ((158, p), (254, d))]
    b += [arrow(300, y, 360, y, RED, 3.4, 14)+text(330, y-14, '×4', 30, RED, 'middle', BOLD) for y in (158, 254)]
    b += [f'<path d="M136 {y+36} Q260 {y+70} 366 {y+26}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="7 6"/>'+f'<circle cx="230" cy="{y+53}" r="13" fill="{PAPER}"/><path d="M221 {y+53} H239 M230 {y+44} V{y+62}" stroke="{INK}" stroke-width="4"/>' for y in (158, 254)]
    b += [person('alice', 680, 378, 1.24, -1, 46), cat(716, 384, .8, '#14120f', -1)]
    save('2-machine.svg', 760, 400, b, 'A sheet with the floors 2, 3, 4 and 2 and under them the numbers 2, 7, 30, 67 and 1, 3, 13, 29; red arrows with times 4 lead from 7 to 30 and from 3 to 13; dashed lines with a plus lead there from 2 and from 1; Alice points at it')

    # ---- 3: how late is it on Friday?
    b = ['<rect width="760" height="400" fill="#efe7d3"/>']
    x0, m = 330, 4.4
    b += [f'<rect x="{x0-15*m}" y="24" width="{30*m}" height="330" fill="#cfe0c8"/><path d="M{x0} 24 V354" stroke="{INK}" stroke-width="3"/>']
    for y, big, small, late, c in ((44, 7, 3, -43, '#dd8a5e'), (150, 66, 29, 64.5, '#7fa8c4'), (256, 30, 13, 5, RED)):
        x = x0+late*m
        b += [f'<rect x="{min(x, x0):.1f}" y="{y}" width="{abs(late)*m:.1f}" height="66" fill="{c}" stroke="{INK}" stroke-width="2"/>']
        b += [frac(716, y+32, big, small, 32)]
    b += [text(x0-43*m-10, 88, '43', 34, INK, 'end', BOLD), text(x0+64.5*m+12, 194, '64', 34, INK, 'start', BOLD), text(x0+5*m+14, 300, '5', 34, RED, 'start', BOLD)]
    b += [f'<circle cx="{x0}" cy="368" r="24" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/><path d="M{x0} 368 V350 M{x0} 368 V382" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>', arrow(x0-40, 368, x0-190, 368, INK, 2.4, 12), arrow(x0+40, 368, x0+300, 368, INK, 2.4, 12)]
    b += [boy(72, 392, 1.3, 1, 30)]
    save('3-late.svg', 760, 400, b, 'Three bars at a line for six o\'clock on Friday: 7 and 3 teeth go 43 minutes to the early side, 66 and 29 teeth go 64 minutes to the late side, 30 and 13 teeth only 5 minutes; a green band shows a quarter of an hour on each side; the apprentice points at it')

    # ---- 4: in front of the clock
    b = ['<rect width="760" height="440" fill="#2f3f5c"/><rect y="372" width="760" height="68" fill="#4d5b3f"/>']
    b += [f'<circle cx="{x}" cy="{y}" r="2.4" fill="#fff4cf"/>' for x, y in ((40, 50), (110, 130), (70, 240), (170, 40), (610, 60), (700, 120), (660, 220), (730, 30), (560, 26), (180, 200))]
    b += [f'<path d="M214 440 V30 H546 V440 Z" fill="#cbbfa8" stroke="{INK}" stroke-width="2.6"/>']
    cx, cy, a = 380, 196, 92
    R = a*sqrt(2)
    b += [f'<circle cx="{cx}" cy="{cy}" r="{R:.1f}" fill="#efe7d3" stroke="{BRASS2}" stroke-width="7"/><rect x="{cx-a}" y="{cy-a}" width="{2*a}" height="{2*a}" fill="{BRASS}" stroke="{INK}" stroke-width="2.4"/><circle cx="{cx}" cy="{cy}" r="{a}" fill="{PAPER}" stroke="{BRASS2}" stroke-width="6"/>']
    b += [f'<path d="M{cx} {cy} L{cx+38} {cy-56} M{cx} {cy} L{cx-3} {cy+42}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="7" fill="{INK}"/><path d="M{cx} 48 V{cy-a+4}" stroke="{RED}" stroke-width="3.4"/>']
    b += [day(cx+a*cos(-2.3), cy+a*sin(-2.3)+16, .92), night(cx+R*cos(-.35), cy+R*sin(-.35)+18, .98)]
    b += [person(('clara', dict(coat='#7b4b6a', hair='#d9d6cf', h=124)), 128, 420, 1.2, 1), f'<ellipse cx="152" cy="342" rx="27" ry="14" fill="#fff" stroke="{INK}" stroke-width="2" transform="rotate(-14 152 342)"/><circle cx="169" cy="335" r="9" fill="#f0c9a4" stroke="{INK}" stroke-width="1.6"/>']
    b += [person('oliver', 606, 424, 1.14, -1, 42), urra(690, 428, 1.18, -1)]
    save('4-evening.svg', 760, 440, b, 'Evening in front of the clock tower: around the dial lie a small ring inside a square brass plate and a large ring around the same plate; a figure with a sun for a head stands on the small ring, one with a moon for a head on the large ring; an old woman with a baby, Oliver and Urradom look up')

    # ---- the still picture of the play
    b = ['<rect width="360" height="176" fill="#efe7d3"/>']
    for x, q, p, d, c in zip((50, 137, 224, 311), floors, tops, bots, cols, strict=True):
        b += [f'<rect x="{x-30}" y="8" width="60" height="46" fill="{c}" stroke="{INK}" stroke-width="1.8"/>', text(x, 43, q, 32, INK, 'middle', BOLD), text(x, 100, p, 34, INK, 'middle', BOLD), f'<path d="M{x-24} 114 H{x+24}" stroke="{INK}" stroke-width="2.6"/>', text(x, 152, d, 34, INK, 'middle', BOLD)]
    save('play-still.svg', 360, 176, b, 'The floors 2, 3, 4, 2 and under them the fractions 2 over 1, 7 over 3, 30 over 13 and 67 over 29')
