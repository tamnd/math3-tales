"""The pictures of T1 7.1: worn wheels and their strips, the rests, the stairs down and up, and the cupboard with the plates."""
from math import cos, pi, sin

from kit import INK, PAPER, RED, WOOD, arrow, cat, person, save, text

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


def bucket(x, y, s=1.0, c=STEEL):
    """A bucket that stands at (x, y)."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-27 -46 C-20 -82 20 -82 27 -46" fill="none" stroke="{INK}" stroke-width="2.4"/><path d="M-28 -46 H28 L20 0 H-20 Z" fill="{c}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/><ellipse cx="0" cy="-46" rx="28" ry="6" fill="#5b6066" stroke="{INK}" stroke-width="1.8"/></g>'


def room(w, h, fl):
    """The workshop: a wall, a floor from height fl on."""
    return f'<rect width="{w}" height="{h}" fill="{WALL}"/><rect y="{fl}" width="{w}" height="{h-fl}" fill="{FLOOR}"/><path d="M0 {fl} H{w}" stroke="{INK}" stroke-width="1.6" opacity=".6"/>'


def strip(x, y, w, h=30, c=BRASS, lw=1.8):
    return f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="{lw}"/>'


def plate(x, y, r, n, label):
    """A dividing plate with n holes on a hook."""
    g = f'<path d="M{x} {y-r-16} v10" stroke="{INK}" stroke-width="3"/><circle cx="{x}" cy="{y}" r="{r}" fill="{STEEL}" stroke="{INK}" stroke-width="2"/>'
    g += ''.join(f'<circle cx="{x+(r-7)*cos(2*pi*k/n):.1f}" cy="{y+(r-7)*sin(2*pi*k/n):.1f}" r="1.35" fill="{INK}"/>' for k in range(n))
    return g+text(x, y+11, label, 32, INK, 'middle', BOLD)


if __name__ == '__main__':
    # ---- 1: two worn wheels, two strips
    b = [room(760, 420, 372)]
    b += [gear(60, 46, 34, 20), gear(140, 30, 24, 14, STEEL), gear(688, 60, 44, 26, STEEL), gear(604, 30, 28, 16)]
    b += [f'<circle cx="190" cy="152" r="100" fill="{BRASS}" stroke="{INK}" stroke-width="2.4"/>', hub(190, 152, 94), f'<circle cx="346" cy="209" r="43" fill="{BRASS}" stroke="{INK}" stroke-width="2.4"/>', hub(346, 209, 40, BRASS, 4)]
    b += [f'<rect x="40" y="252" width="540" height="16" fill="{WOOD}" stroke="{INK}" stroke-width="1.8"/><path d="M66 268 V372 M552 268 V372" stroke="{WOOD}" stroke-width="16"/>']
    b += [strip(60, 292, 67*7, 26, BRASS), strip(60, 334, 29*7, 26, '#efcf86')]
    b += [urra(640, 398, 1.24, -1, 30), cat(452, 252, 1.0, '#14120f', -1), bucket(716, 402, .95), strip(706, 340, 34, 13)]
    save('1-strips.svg', 760, 420, b, 'The workshop of the gear cutter; on a bench stand a large and a small wheel whose teeth are worn off; below lie two strips of brass, a long one and a short one; Urradom stands beside them with a magnifying glass on her forehead, and a piece of brass falls into a bucket')

    # ---- 2: the rests
    u, x0, b = 9.2, 112, ['<rect width="760" height="452" fill="#efe7d3"/>']
    def lab(y, n): return f'<circle cx="54" cy="{y}" r="27" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>'+text(54, y+11, f'{n}×', 30, INK, 'middle', BOLD)
    b += [lab(48, 2), strip(x0, 16, 67*u), strip(x0, 48, 29*u, c='#efcf86'), strip(x0+29*u, 48, 29*u, c='#efcf86'), strip(x0+58*u, 48, 9*u, c=RED)]
    b += [lab(138, 3), strip(x0, 106, 29*u, c='#efcf86')]+[strip(x0+k*9*u, 138, 9*u, c='#dd8a5e') for k in range(3)]+[strip(x0+27*u, 138, 2*u, c=RED)]
    b += [f'<circle cx="560" cy="306" r="132" fill="#f6fafb" stroke="{BRASS2}" stroke-width="13"/><circle cx="560" cy="306" r="139" fill="none" stroke="{INK}" stroke-width="1.6"/><path d="M466 400 L418 444" stroke="{WOOD}" stroke-width="22" stroke-linecap="round"/>']
    v, x1 = 24, 452
    b += [lab(270, 4), arrow(90, 270, 412, 270, INK, 2, 11), strip(x1, 238, 9*v, 30, '#dd8a5e')]+[strip(x1+k*2*v, 270, 2*v, 30, '#8fb3a6') for k in range(4)]+[strip(x1+8*v, 270, v, 30, RED)]
    b += [lab(362, 2), arrow(90, 362, 418, 362, INK, 2, 11), strip(x1+60, 330, 2*v, 30, '#8fb3a6'), strip(x1+60, 362, v, 30, RED), strip(x1+60+v, 362, v, 30, RED)]
    save('2-rests.svg', 760, 452, b, 'Two short strips and a red rest lie under the long strip; three of the rests and a smaller rest lie under the short strip; under a magnifying glass four of the smaller rests and a tiny one are as long as the rest before, and two of the tiny ones are as long as the smaller rest')

    # ---- 3: down and up
    b = ['<rect width="760" height="420" fill="#efe7d3"/>']
    nums, q = (67, 29, 9, 2, 1), (2, 3, 4, 2)
    for k, n in enumerate(nums):
        x, y = 20+k*146, 144+k*52
        b += [f'<rect x="{x}" y="{y}" width="{136+10*(k < 4)}" height="{420-y}" fill="{("#d9b98a", "#cfae7d")[k % 2]}" stroke="{INK}" stroke-width="1.8"/>', text(x+70, y+44, n, 40, INK, 'middle', BOLD)]
        if k < 4: b += [f'<circle cx="{x+146}" cy="{y+26}" r="24" fill="{RED}" stroke="{PAPER}" stroke-width="2.4"/>', text(x+146, y+37, q[k], 31, '#fff', 'middle', BOLD)]
    b += [person('oliver', 72, 144, 1.0, 1, 10), arrow(140, 84, 280, 134, INK, 3.4, 15), person('alice', 682, 352, 1.08, -1, 40), arrow(664, 212, 526, 163, RED, 3.4, 15), cat(384, 248, .85, '#14120f', 1)]
    save('3-stairs.svg', 760, 420, b, 'A staircase with the numbers 67, 29, 9, 2 and 1 on its steps; between the steps stand the red numbers 2, 3, 4 and 2; Oliver goes down and Alice comes up')

    # ---- 4: the cupboard
    b = [room(760, 400, 352), f'<rect x="26" y="22" width="500" height="330" fill="{WOOD}" stroke="{INK}" stroke-width="2.4"/><rect x="40" y="36" width="472" height="302" fill="#6d5236"/><path d="M40 190 H512" stroke="{WOOD}" stroke-width="10"/>']
    b += [plate(120, 122, 54, 64, 64), plate(276, 122, 54, 65, 65), plate(432, 122, 54, 66, 66), plate(276, 272, 54, 68, 68), plate(432, 272, 54, 70, 70)]
    b += [f'<path d="M120 202 v12" stroke="{INK}" stroke-width="3"/><path d="M70 214 H170 V322 L156 312 L70 320 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>', text(120, 262, '67', 34, RED, 'middle', BOLD)]
    b += [f'<path d="M84 {y} H{e}" stroke="{INK}" stroke-width="2.4" opacity=".55"/>' for y, e in ((280, 154), (292, 146), (304, 132))]
    b += [urra(588, 374, 1.2, -1, 24), boy(660, 384, 1.12, -1, 20), bucket(722, 390, 1.0)]
    save('4-cupboard.svg', 760, 400, b, 'A cupboard with round steel plates full of holes, labelled 64, 65, 66, 68 and 70; in the place of 67 hangs a piece of paper; Urradom and the apprentice stand in front of it')

    # ---- the still picture of the play
    u, b = 4.3, ['<rect width="360" height="196" fill="#efe7d3"/>']
    y = 12
    for a, c, k, r, col in ((67, 29, 2, 9, '#efcf86'), (29, 9, 3, 2, '#dd8a5e'), (9, 2, 4, 1, '#8fb3a6')):
        b += [strip(62, y, a*u, 22, BRASS, 1.4)]+[strip(62+i*c*u, y+23, c*u, 22, col, 1.4) for i in range(k)]+[strip(62+k*c*u, y+23, r*u, 22, RED, 1.4), text(32, y+34, f'{k}×', 28, INK, 'middle', BOLD)]
        y += 61
    save('play-still.svg', 360, 196, b, 'Three steps of the measuring: 2 times and a rest, 3 times and a rest, 4 times and a rest')
