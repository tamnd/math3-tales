"""The pictures of T1 7.6."""
from math import cos, pi, sin

from kit import INK, PAPER, RED, WOOD, cat, person, save, text

BRASS, BRASS2, STEEL = '#d9b45a', '#b98a35', '#8f9aa3'
WALL = '#efe7d3'
BOLD = 'font-weight="700"'


def urra(x, y, s=1.0, look=1, arm=None):
    """Urradom, the gear cutter: about fifty, a red knot of hair, a green dress, a leather apron, a magnifying glass on her forehead."""
    g = person(('clara', dict(coat='#3f6b5e', hair='#b5502c', h=130)), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-14 -121 L14 -125" stroke="{INK}" stroke-width="2.6"/><circle cx="9" cy="-126" r="6.5" fill="#dcebf0" stroke="{BRASS2}" stroke-width="2.6"/></g>'


def boy(x, y, s=1.0, look=1, arm=None):
    """The apprentice: eleven, a grey shirt, brass filings in his dark hair."""
    g = person(('oliver', dict(coat='#8a7f6a', hair='#3a2f2a', h=106)), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})">'+''.join(f'<circle cx="{a}" cy="{b}" r="1.7" fill="#ffd764"/>' for a, b in ((-11, -97), (-6, -103), (1, -100), (6, -104), (-14, -91)))+'</g>'


def gear(cx, cy, r, n, c=BRASS, d=None, turn=0.0, long=(), spokes=5, extra=''):
    """A wheel with n teeth. r is the middle of the teeth, d their height. long: numbers of the teeth that are longer."""
    d = d or min(12, 2.6*r/n+3); p = []
    for k in range(n):
        a = 2*pi*(k+turn)/n-pi/2; h = d*1.9 if k in long else d/2; w = 2*pi/n
        for t, q in ((-.30, -d/2), (-.17, h), (.17, h), (.30, -d/2)): p.append(f'{cx+(r+q)*cos(a+t*w):.1f},{cy+(r+q)*sin(a+t*w):.1f}')
    g = f'<polygon points="{" ".join(p)}" fill="{c}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round" {extra}/>'
    return g+hub(cx, cy, r-d*.9, c, spokes, turn/n)


def hub(cx, cy, r, c=BRASS, spokes=5, turn=0.0):
    """The inside of a wheel: a ring, spokes and an axle."""
    if r < 16: return f'<circle cx="{cx}" cy="{cy}" r="{max(2.5, r*.25):.1f}" fill="{INK}"/>'
    g = f'<circle cx="{cx}" cy="{cy}" r="{r*.80:.1f}" fill="{WALL}" stroke="{INK}" stroke-width="1.3"/>'
    for k in range(spokes):
        a = 2*pi*(k/spokes+turn)-pi/2
        g += f'<line x1="{cx}" y1="{cy}" x2="{cx+r*.84*cos(a):.1f}" y2="{cy+r*.84*sin(a):.1f}" stroke="{INK}" stroke-width="{r*.15+2.4:.1f}"/><line x1="{cx}" y1="{cy}" x2="{cx+r*.88*cos(a):.1f}" y2="{cy+r*.88*sin(a):.1f}" stroke="{c}" stroke-width="{r*.15:.1f}"/>'
    return g+f'<circle cx="{cx}" cy="{cy}" r="{r*.2:.1f}" fill="{c}" stroke="{INK}" stroke-width="1.3"/><circle cx="{cx}" cy="{cy}" r="{max(2.4, r*.07):.1f}" fill="{INK}"/>'


E_FLOORS = [2, 1, 2, 1, 1, 4, 1, 1, 6, 1, 1, 8, 1, 1, 10, 1, 1, 12]
PI_FLOORS = [3, 7, 15, 1, 292, 1, 1, 1, 2, 1, 3, 1, 14, 2, 1, 1]


def machine(x, y, s=1.0):
    """The tower machine: a wooden box on legs with two drums, a crank on the right, a bell on top and a paper ribbon."""
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 -70 V0 M70 -70 V0" stroke="{WOOD}" stroke-width="13"/><rect x="-88" y="-168" width="176" height="104" rx="6" fill="{WOOD}" stroke="{INK}" stroke-width="2.4"/>'
    g += gear(-36, -116, 32, 16)+gear(28, -116, 22, 11, STEEL)
    g += f'<path d="M88 -130 H112 V-105 H130" fill="none" stroke="{STEEL}" stroke-width="7" stroke-linejoin="round"/><circle cx="133" cy="-105" r="7" fill="{RED}" stroke="{INK}" stroke-width="1.8"/>'
    g += f'<path d="M-14 -178 a14 17 0 0 1 28 0 L20 -170 H-20 Z" fill="{BRASS}" stroke="{INK}" stroke-width="2"/><rect x="-88" y="-90" width="10" height="16" fill="{INK}"/>'
    return g+f'<path d="M-84 -82 C-116 -82 -98 -40 -126 -34 S-112 -4 -150 -4" fill="none" stroke="{INK}" stroke-width="15"/><path d="M-84 -82 C-116 -82 -98 -40 -126 -34 S-112 -4 -150 -4" fill="none" stroke="{PAPER}" stroke-width="11"/></g>'


def bars(floors, x0, base, step, unit, top, wide, size):
    """One strip for each floor, with the number under it. A strip that is too long goes out at the top."""
    g = ''
    for k, a in enumerate(floors):
        x = x0+step*k; h = min(a*unit, base-top)
        g += f'<rect x="{x-wide/2:.1f}" y="{base-h:.1f}" width="{wide}" height="{h:.1f}" fill="{BRASS if a == 1 else RED}" stroke="{INK}" stroke-width="1.6"/>'+text(round(x), base+34, a, size, INK, 'middle', BOLD)
    return g


if __name__ == '__main__':
    # ---- 1: the machine in the yard
    b = ['<rect width="760" height="430" fill="#cfe4ea"/><rect y="330" width="760" height="100" fill="#b9cf95"/>']
    b += [f'<rect x="0" y="0" width="210" height="330" fill="{WALL}" stroke="{INK}" stroke-width="2"/>', f'<rect x="34" y="30" width="150" height="120" fill="#46524b" stroke="{WOOD}" stroke-width="7"/>', *(text(60, y, a, 26, PAPER, 'middle') for a, y in ((1, 64), (2, 100), (3, 136)))]
    b += [f'<path d="M{86+i*11} {y-18} V{y}" stroke="{PAPER}" stroke-width="2.6"/>' for y, m in ((64, 8), (100, 4), (136, 2)) for i in range(m)]
    b += [machine(330, 400, 1.15), boy(520, 408, 1.3, -1, 62), urra(92, 408, 1.45, 1)]
    b += [person(('clara', dict(coat='#7a5a86', hair='#d8d4cc', h=118)), 604, 404, 1.25, -1, 36), f'<ellipse cx="574" cy="322" rx="17" ry="11" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/><circle cx="560" cy="316" r="8" fill="#f1cfae" stroke="{INK}" stroke-width="1.6"/>']
    b += [person('oliver', 668, 404, 1.3, -1), person('alice', 724, 404, 1.25, -1), cat(392, 207, .9)]
    save('1-machine.svg', 760, 430, b, 'In the yard of the workshop stands a wooden machine with wheels, a bell and a crank; a paper ribbon comes out of it; the apprentice turns the crank, Urradom stands beside it, and a grandmother with a baby, Oliver and Alice wait in a queue; the cat sits on the machine, and on a board there are strokes for the ones, twos and threes')

    # ---- 2: the floors of e
    b = ['<rect width="760" height="330" fill="#efe7d3"/>', bars(E_FLOORS, 38, 276, 40.2, 20, 16, 24, 28)]
    save('2-e.svg', 760, 330, b, 'Eighteen strips for the first floors of e: 2, 1, 2, 1, 1, 4, 1, 1, 6, 1, 1, 8, 1, 1, 10, 1, 1, 12; the ones are brass, and the red strips between them grow like a stair')

    # ---- 3: the floors of pi
    b = ['<rect width="760" height="350" fill="#efe7d3"/>', bars(PI_FLOORS, 38, 296, 45.6, 16, 0, 27, 28)]
    save('3-pi.svg', 760, 350, b, 'Sixteen strips for the first floors of pi: 3, 7, 15, 1, 292, 1, 1, 1, 2, 1, 3, 1, 14, 2, 1, 1; the strip for 292 goes out of the picture at the top')

    # ---- 4: the law
    law, have = [415, 170, 93, 59, 41, 30, 23, 18], [413, 178, 82, 65, 40, 29, 27, 17]
    b = ['<rect width="760" height="350" fill="#efe7d3"/>', f'<path d="M20 292 H740" stroke="{INK}" stroke-width="2.4"/>']
    for k in range(8):
        x = 66+90*k
        b += [f'<rect x="{x+d}" y="{292-n*.62:.1f}" width="30" height="{n*.62:.1f}" fill="{c}" stroke="{INK}" stroke-width="1.8"/>' for d, n, c in ((-31, law[k], BRASS), (1, have[k], RED))]+[text(x, 332, k+1, 34, INK, 'middle', BOLD)]
    save('4-law.svg', 760, 350, b, 'Pairs of bars for the floors 1 to 8: brass for the law of Gauss and red for the first thousand floors of pi; the bars of each pair are almost equally high, and the ones are by far the most frequent')

    # ---- 5: midnight
    b = ['<rect width="760" height="450" fill="#26304a"/><rect y="380" width="760" height="70" fill="#4d5a44"/>', *(f'<circle cx="{x}" cy="{y}" r="2.2" fill="#fff6c2"/>' for x, y in ((60, 50), (130, 110), (90, 190), (440, 40), (520, 96), (610, 48), (700, 100), (660, 170), (480, 180)))]
    b += ['<path d="M520 380 Q640 250 760 300 V380 Z" fill="#1b2336"/>']
    b += [f'<path d="M180 380 V120 L285 20 L390 120 V380 Z" fill="#8c8573" stroke="{INK}" stroke-width="2.6"/><circle cx="285" cy="160" r="74" fill="#fff6d8" stroke="{INK}" stroke-width="4"/>', *(f'<line x1="{285+60*sin(k*pi/6):.1f}" y1="{160-60*cos(k*pi/6):.1f}" x2="{285+69*sin(k*pi/6):.1f}" y2="{160-69*cos(k*pi/6):.1f}" stroke="{INK}" stroke-width="4"/>' for k in range(12)), f'<path d="M285 160 V98" stroke="{INK}" stroke-width="5"/><path d="M285 160 V118" stroke="{INK}" stroke-width="9"/><circle cx="285" cy="160" r="7" fill="{INK}"/>']
    b += [f'<rect x="262" y="306" width="46" height="74" rx="4" fill="#ffd98a" stroke="{INK}" stroke-width="2.4"/>']
    b += [f'<rect x="596" y="336" width="120" height="13" fill="{WOOD}" stroke="{INK}" stroke-width="2.2"/><path d="M610 349 V424 M702 349 V424" stroke="{WOOD}" stroke-width="11"/>', f'<rect x="668" y="322" width="40" height="13" fill="{RED}" stroke="{INK}" stroke-width="2"/>']
    b += [person('abel', 80, 428, 1.45, 1), person('oliver', 160, 430, 1.35, 1), person('alice', 410, 430, 1.3, 1), urra(476, 430, 1.45, 1), boy(554, 430, 1.3, 1, 56)]
    b += [f'<g transform="translate(604 288) rotate(-6)"><rect x="0" y="0" width="70" height="46" fill="{PAPER}" stroke="{INK}" stroke-width="7"/><path d="M4 4 L35 26 L66 4" fill="none" stroke="{INK}" stroke-width="2"/></g>']
    save('5-midnight.svg', 760, 450, b, 'Night on the seventh hill: the clock on the tower shows twelve; Professor Abel, Oliver, Alice and Urradom stand in front of it, and the apprentice holds a white letter with a black edge beside the table with the guest book')

    # ---- the still picture of the play
    b = ['<rect width="360" height="200" fill="#efe7d3"/>', bars([1, 2, 1, 3, 1], 44, 150, 52, 32, 10, 30, 36), f'<rect x="289" y="22" width="44" height="128" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="7 6"/>', text(311, 186, '?', 40, RED, 'middle', BOLD)]
    save('play-still.svg', 360, 200, b, 'Strips for the floors 1, 2, 1, 3, 1, and then an empty place with a question mark')
