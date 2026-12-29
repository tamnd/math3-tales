"""The pictures of T1 7.4."""
from math import cos, pi, sin

from kit import INK, PAPER, RED, WOOD, person, save, text

BRASS, BRASS2, STEEL = '#d9b45a', '#b98a35', '#8f9aa3'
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


def room(w, h, fl):
    """The workshop: a wall, a floor from height fl on."""
    return f'<rect width="{w}" height="{h}" fill="{WALL}"/><rect y="{fl}" width="{w}" height="{h-fl}" fill="{FLOOR}"/><path d="M0 {fl} H{w}" stroke="{INK}" stroke-width="1.6" opacity=".6"/>'


def longs(n, m):
    """m long teeth on a wheel with n teeth, spread evenly. With 128 teeth each fourth one is long, and the last one is missing."""
    return [4*k if n == 128 else k*n//m for k in range(m)]


def leap(cx, cy, r, n, m, spokes=5):
    """A wheel for the year: m of its n teeth are long and red."""
    g, d = gear(cx, cy, r, n, BRASS, None, 0, (), spokes), min(12, 2.6*r/n+3); w = pi*r/n*.42+.6
    for k in longs(n, m):
        a = 2*pi*k/n-pi/2; u, v = cos(a), sin(a); q = [(r-d*.5, w), (r+d*.5+9, w*.8), (r+d*.5+9, -w*.8), (r-d*.5, -w)]
        g += '<polygon points="'+' '.join(f'{cx+a1*u-b1*v:.1f},{cy+a1*v+b1*u:.1f}' for a1, b1 in q)+f'" fill="{RED}" stroke="{INK}" stroke-width="1"/>'
    return g


def sun(x, y, r):
    rays = ''.join(f'<line x1="{x+r*1.35*cos(k*pi/4):.1f}" y1="{y+r*1.35*sin(k*pi/4):.1f}" x2="{x+r*1.9*cos(k*pi/4):.1f}" y2="{y+r*1.9*sin(k*pi/4):.1f}" stroke="#c98a12" stroke-width="{r*.3:.1f}"/>' for k in range(8))
    return rays+f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#ffd95e" stroke="{INK}" stroke-width="2"/>'


if __name__ == '__main__':
    # ---- 1: the spot of sunlight
    b = [room(760, 440, 250)]
    b += [f'<rect x="20" y="24" width="112" height="150" fill="{WOOD}" stroke="{INK}" stroke-width="2.4"/>', *(f'<path d="M28 {y} H124" stroke="{INK}" stroke-width="1.4" opacity=".6"/>' for y in range(40, 170, 16))]
    b += ['<path d="M76 88 L300 344 L356 334 Z" fill="#ffe27a" opacity=".55"/>', f'<circle cx="76" cy="90" r="6" fill="#fffbe0" stroke="{INK}" stroke-width="1.6"/>']
    b += [f'<path d="M120 338 H740" stroke="{BRASS2}" stroke-width="8"/>', '<ellipse cx="328" cy="338" rx="30" ry="12" fill="#fff6c2" stroke="#c98a12" stroke-width="2.4"/>']
    b += [f'<circle cx="{x}" cy="{y}" r="4.6" fill="{BRASS}" stroke="{INK}" stroke-width="1.6"/>' for x, y in ((364, 360), (384, 368), (404, 376), (424, 384), (360, 392), (380, 400), (400, 408), (420, 416))]
    b += [gear(262, 104, 44, 20), gear(356, 72, 30, 14, BRASS2), gear(470, 90, 52, 24, STEEL), urra(560, 330, 1.35, -1, 46), person('oliver', 642, 330, 1.2, -1), person('alice', 712, 330, 1.2, -1, 42)]
    b += [f'<g transform="translate(96 398) rotate(90)">{boy(0, 0, 1.2, -1, 60)}</g>']
    save('1-spot.svg', 760, 440, b, 'A ray of sunlight falls through a hole in the shutter on a brass line in the floor of the workshop and makes a bright spot there; beside it are rows of small brass nails, and the apprentice, Urradom, Oliver and Alice look at the spot')

    # ---- 2: four wheels
    b = ['<rect width="760" height="300" fill="#efe7d3"/>']
    for x, r, n, m in ((78, 38, 4, 1), (238, 60, 29, 7), (420, 66, 33, 8), (630, 96, 128, 31)):
        b += [leap(x, 126, r, n, m), text(x, 276, n, 40, INK, 'middle', BOLD)]
    save('2-wheels.svg', 760, 300, b, 'Four brass wheels with 4, 29, 33 and 128 teeth; of their teeth 1, 7, 8 and 31 are long and red')

    # ---- 3: the gap
    lo, hi = 31/128, 8/33
    X = lambda t: 110+540*(t-lo)/(hi-lo)
    b = ['<rect width="760" height="330" fill="#cdb78f"/>', f'<path d="M20 170 H740" stroke="{INK}" stroke-width="4"/>', f'<rect x="110" y="156" width="540" height="28" fill="#fff6c2" stroke="{INK}" stroke-width="2"/>']
    b += [leap(110, 84, 54, 128, 31), leap(650, 84, 42, 33, 8), f'<path d="M110 150 V198 M650 150 V198" stroke="{RED}" stroke-width="6"/>', text(110, 240, 128, 42, INK, 'middle', BOLD), text(650, 240, 33, 42, INK, 'middle', BOLD), sun(X(.2422), 170, 10)]
    for p, q, y in ((39, 161, 240), (47, 194, 240), (55, 227, 302), (63, 260, 240), (70, 289, 302)):
        b += [f'<path d="M{X(p/q):.1f} 184 V{y-32}" stroke="{INK}" stroke-width="2" stroke-dasharray="4 4"/><circle cx="{X(p/q):.1f}" cy="170" r="6" fill="#2f6f9f" stroke="{INK}" stroke-width="1.6"/>', text(round(X(p/q)), y, q, 32, '#2f6f9f', 'middle', BOLD)]
    save('3-gap.svg', 760, 330, b, 'A line with a wheel of 128 teeth at the left end of a gap and one of 33 teeth at the right end; a small sun stands very near the left end; in the gap lie only blue points for the numbers 161, 194, 227, 260 and 289')

    # ---- 4: the night
    b = ['<rect width="760" height="450" fill="#3a3a48"/><rect y="392" width="760" height="58" fill="#6b5a42"/>', '<circle cx="330" cy="70" r="250" fill="#ffe27a" opacity=".16"/><circle cx="330" cy="70" r="140" fill="#ffe27a" opacity=".2"/>']
    b += [f'<path d="M330 0 V44" stroke="{INK}" stroke-width="3"/><path d="M296 72 L314 42 H346 L364 72 Z" fill="{BRASS}" stroke="{INK}" stroke-width="2.4"/><circle cx="330" cy="76" r="11" fill="#fff6c2"/>']
    b += [leap(330, 206, 88, 128, 31), f'<rect x="190" y="318" width="280" height="16" fill="{WOOD}" stroke="{INK}" stroke-width="2.4"/><path d="M212 334 V410 M448 334 V410" stroke="{WOOD}" stroke-width="13"/><path d="M330 294 V318" stroke="{INK}" stroke-width="6"/>']
    b += [urra(140, 430, 1.5, 1, 62), boy(504, 430, 1.4, -1, 62)]
    b += [f'<g transform="rotate(9 710 330)"><rect x="672" y="258" width="66" height="88" fill="{PAPER}" stroke="{INK}" stroke-width="2"/><path d="M682 276 H728 M682 290 H722 M682 304 H726" stroke="{INK}" stroke-width="2.4"/></g>']
    b += [f'<rect x="640" y="326" width="112" height="84" fill="{WOOD}" stroke="{INK}" stroke-width="2.4"/>', *(f'<path d="M{x} 326 V312 a9 9 0 0 1 18 0 V326" fill="{BRASS}" stroke="{INK}" stroke-width="1.6"/>' for x in (648, 670, 692, 714)), person('alice', 594, 430, 1.35, 1, 46)]
    save('4-night.svg', 760, 450, b, 'Night in the workshop: under a lamp stands a large wheel with 128 teeth, 31 of them long and red; Urradom and the apprentice work on it, and Alice stands at a box of plates behind which a sheet of paper sticks out')

    # ---- the still picture of the play
    b = ['<rect width="360" height="200" fill="#efe7d3"/>', leap(112, 100, 66, 33, 8), text(270, 98, 33, 54, INK, 'middle', BOLD), text(270, 152, 8, 46, RED, 'middle', BOLD)]
    save('play-still.svg', 360, 200, b, 'A wheel with 33 teeth, eight of them long and red')
