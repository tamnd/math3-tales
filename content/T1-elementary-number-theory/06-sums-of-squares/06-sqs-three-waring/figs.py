"""The pictures of T1 6.6: three lamps for four floors, floors counted by eights, seven in a coat, cubes of sugar, and the midsummer night."""
from math import cos, pi, radians, sin

from kit import INK, PAPER, RED, SKIN, WOOD, arrow, cat, person, save, text

TILE, TILE2, LEAF, CORN = '#d98a5b', '#7fa8c4', '#a9c48a', '#e8c25a'
GRASS, DARK = '#9dbb7d', '#5b5f6b'
BOLD = 'font-weight="700"'


def renna(x, y, s=1.0, look=1, arm=-40, up=False):
    """Rennagrun: about sixty, round shoulders, a blue apron, a flat cap, a grey moustache, patches on his knees. up: he stands."""
    a = radians(arm)
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})">'
    if up: g += '<path d="M-7 -44 V-3 H1 M9 -44 V-3 H17" fill="none" stroke="#5a5148" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'+''.join(f'<rect x="{u}" y="-32" width="12" height="13" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="1"/>' for u in (-12, 4))
    else: g += f'<g transform="translate(0 34)"><path d="M-2 -66 L12 -40 M-9 -66 L2 -40" stroke="#5a5148" stroke-width="13" stroke-linecap="round"/><path d="M12 -39 H-26 L-31 -46" fill="none" stroke="#5a5148" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/><path d="M-27 -39 L-34 -48" stroke="{INK}" stroke-width="7" stroke-linecap="round"/><rect x="5" y="-49" width="14" height="13" rx="4" fill="{WOOD}" stroke="{INK}" stroke-width="1"/>'
    g += f'<path d="M-14 -108 C-18 -96 -18 -70 -15 -48 H15 C18 -72 17 -96 11 -108 Z" fill="#c9b27c" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"/><path d="M0 -96 H13 C17 -76 16 -58 17 -42 H-3 Z" fill="#456a8a" stroke="{INK}" stroke-width="1"/>'
    ax, ay = 7+42*cos(a), -98-42*sin(a)
    g += f'<line x1="7" y1="-98" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{PAPER}" stroke-width="12.5" stroke-linecap="round"/><line x1="7" y1="-98" x2="{ax:.1f}" y2="{ay:.1f}" stroke="#c9b27c" stroke-width="9.5" stroke-linecap="round"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="5.4" fill="{SKIN}"/>'
    g += f'<circle cx="2" cy="-125" r="16" fill="{SKIN}"/><path d="M-14 -122 C-19 -132 -14 -138 -6 -138 L-8 -126 Z" fill="#b9b4a8"/><path d="M-15 -132 C-16 -148 16 -150 17 -134 L27 -131 L25 -128 L-15 -130 Z" fill="#7d6f8a" stroke="{INK}" stroke-width="1.1" stroke-linejoin="round"/>'
    g += f'<circle cx="7" cy="-126" r="1.7" fill="{INK}"/><circle cx="13" cy="-126" r="1.7" fill="{INK}"/><path d="M2 -115 C6 -121 14 -121 19 -114 C13 -112 8 -112 2 -115 Z" fill="#b9b4a8" stroke="{INK}" stroke-width=".7"/></g>'
    return g+('' if up else '</g>')


def grid(a, b, u, c, x=0, y=0, w=1.3):
    """a by b tiles of side u, flat; (x, y) is the upper left corner."""
    return ''.join(f'<rect x="{x+i*u:.1f}" y="{y+j*u:.1f}" width="{u}" height="{u}" fill="{c}" stroke="{INK}" stroke-width="{w}"/>' for i in range(a) for j in range(b))


def lamp(x, y, s=1.0, sign='', glow=True):
    """A lantern that hangs with its ring at (x, y). sign: sun, moon or star."""
    g = f'<g transform="translate({x} {y}) scale({s})">'
    if glow: g += '<circle cx="0" cy="30" r="44" fill="#ffe9a3" opacity=".45"/>'
    g += f'<circle cx="0" cy="4" r="5" fill="none" stroke="{INK}" stroke-width="2"/><path d="M-13 16 L0 8 L13 16 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/><path d="M-13 16 H13 L16 46 H-16 Z" fill="#ffdf7a" stroke="{INK}" stroke-width="1.7"/><rect x="-18" y="46" width="36" height="6" rx="2" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/>'
    if sign == 'sun': g += f'<circle cx="0" cy="31" r="5" fill="{RED}"/>'+''.join(f'<path d="M{7*cos(k*pi/4):.1f} {31+7*sin(k*pi/4):.1f} L{11*cos(k*pi/4):.1f} {31+11*sin(k*pi/4):.1f}" stroke="{RED}" stroke-width="2"/>' for k in range(8))
    if sign == 'moon': g += f'<path d="M3 21 A10 10 0 1 0 3 41 A8 10 0 0 1 3 21 Z" fill="{RED}"/>'
    if sign == 'star': g += '<polygon points="'+' '.join(f'{(10 if k % 2 == 0 else 4)*sin(k*pi/5):.1f},{31-(10 if k % 2 == 0 else 4)*cos(k*pi/5):.1f}' for k in range(10))+f'" fill="{RED}"/>'
    return g+'</g>'


def cord(x0, x1, y, dip, w=2.4, c=INK):
    return f'<path d="M{x0} {y} Q{(x0+x1)/2} {y+2*dip} {x1} {y}" fill="none" stroke="{c}" stroke-width="{w}"/>'


def cube(x, y, n, u):
    """A cube of n by n by n lumps; (x, y) is the lowest corner."""
    p, q = u*cos(radians(30)), u*sin(radians(30)); g = ''
    def quad(o, a, b, c): return f'<polygon points="{" ".join(f"{v[0]:.1f},{v[1]:.1f}" for v in (o, (o[0]+a[0], o[1]+a[1]), (o[0]+a[0]+b[0], o[1]+a[1]+b[1]), (o[0]+b[0], o[1]+b[1])))}" fill="{c}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/>'
    R, L, U = (p, -q), (-p, -q), (0, -u)
    for i in range(n):
        for j in range(n):
            g += quad((x+i*p, y-i*q-j*u), R, U, '#e6ddca')+quad((x-i*p, y-i*q-j*u), L, U, '#cfc2a8')+quad((x+(i-j)*p, y-n*u-(i+j)*q), R, L, '#fffdf7')
    return g


def flat(x, y, w, d, c, n, lean=.45):
    """A square floor that lies on the grass, seen from the front; n tiles on a side."""
    top = w*(1-lean*.5); a, b = (w-top)/2, d
    g = f'<path d="M{x} {y} L{x+a:.1f} {y-b} H{x+a+top:.1f} L{x+w} {y} Z" fill="{c}" stroke="{INK}" stroke-width="1.8"/>'
    for k in range(1, n): g += f'<path d="M{x+w*k/n:.1f} {y} L{x+a+top*k/n:.1f} {y-b} M{x+a*k/n:.1f} {y-b*k/n:.1f} H{x+w-a*k/n:.1f}" stroke="{INK}" stroke-width=".7" opacity=".6"/>'
    return g


if __name__ == '__main__':
    # ---- 1: three lamps for four floors
    u, g, b = 24, 12, [f'<rect width="760" height="400" fill="{GRASS}"/><rect width="760" height="206" fill="#dcebf0"/><path d="M0 206 C120 150 240 150 360 196 C470 130 640 124 760 178 V206 Z" fill="#86a868"/>']
    x = 14
    for n, sides in ((7, (2, 1, 1, 1)), (15, (3, 2, 1, 1)), (28, (4, 2, 2, 2))):
        w, x0 = sum(sides)*u+3*g, x
        mid = []
        for k, t in enumerate(sides):
            mid += [x+t*u/2]
            b += [grid(t, t, u, (TILE, TILE2, CORN, DARK)[k], x, 330-t*u)]
            x += t*u+g
        m = x0+w/2; at = [(m+d, y, s) for d, y, s in ((-54, 74, 'sun'), (0, 80, 'moon'), (54, 74, 'star'))]
        b += [f'<circle cx="{p}" cy="{q+30}" r="42" fill="#ffe9a3" opacity=".5"/>' for p, q, _ in at]+[cord(m-90, m+90, 54, 26)]+[lamp(p, q, 1.0, s, False) for p, q, s in at]
        coat = {7: '#7a4a72', 15: '#446a55', 28: '#8a4b3a'}[n]
        b += [person(('clara', dict(coat=coat, hair={7: '#a9a39a', 15: '#5a3a28', 28: '#d9d5cb'}[n])), mid[3]+3, 330-u*sides[3]/2+6, .92, -1, -70)]
        b += [f'<rect x="{x0+w/2-30:.1f}" y="348" width="60" height="42" rx="5" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>', text(x0+w/2, 379, n, 32, INK, 'middle', BOLD)]
        x += 24
    save('1-lamps.svg', 760, 400, b, 'The loads 7, 15 and 28 lie as four square floors each; over the first three floors of each load hang three lamps on one cord, with a sun, a moon and a star; the fourth floor is dark, and somebody stands on it alone')

    # ---- 2: by eights
    u, x, b = 23, 26, ['<rect width="760" height="272" fill="#efe7d3"/>']
    for n in range(1, 7):
        m, r = n*n, n*n % 8
        b += [grid(1, 1, u, RED if k >= m-r else (CORN if (k//8) % 2 == 0 else TILE2), x+(k % n)*u, 176-n*u+(k//n)*u) for k in range(m)]
        b += [text(x+n*u/2, 206, m, 27, INK, 'middle', BOLD), text(x+n*u/2, 252, r, 38, RED, 'middle', BOLD)]
        x += n*u+45
    save('2-eights.svg', 760, 272, b, 'The squares 1, 4, 9, 16, 25 and 36; groups of eight tiles have two light colours in turn, and the tiles that are left over are red; under them stand the remainders 1, 4, 1, 0, 1 and 4')

    # ---- 3: seven in a coat
    b = ['<rect width="760" height="392" fill="#efe7d3"/>']
    for y, k, n in ((22, 1, 7), (152, 2, 28)):
        u, x = 46, 118 if k == 1 else 118
        b += [text(58, y+k*46+14, n, 46, INK, 'middle', BOLD)]
        for t, c in ((2, TILE), (1, TILE2), (1, CORN), (1, RED)):
            b += [grid(t*k, t*k, u, c, x, y, 1.2)]
            if k == 2: b += [grid(t, t, 2*u, 'none', x, y, 5)]
            x += t*k*u+22
        b += [text(x+8, y+k*46/2+14+(0 if k == 1 else 6), '?', 50, RED, 'middle', BOLD)]
    b += [person('oliver', 500, 384, 1.0, -1, 40), person('alice', 580, 384, 1.08, -1, 30)]
    save('3-coat.svg', 760, 392, b, 'Above: seven tiles as a square of two by two and two single tiles, and one red tile is left over. Below: the same picture with big tiles of two by two, that is twenty-eight tiles, and one big red tile is left over')

    # ---- 4: sugar
    b = ['<rect width="760" height="380" fill="#8fb3a6"/><rect y="188" width="760" height="4" fill="#3b3a36" opacity=".25"/>']
    for y, n, k in ((172, 24, 3), (362, 23, 2)):
        b += [f'<rect x="18" y="{y-88}" width="74" height="50" rx="6" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>', text(55, y-51, n, 38, INK, 'middle', BOLD)]
        b += [cube(168+i*132, y, 2, 34) for i in range(k)]
    b += [cube(410+(i % 4)*58+(29 if i > 3 else 0), 300+(i//4)*58, 1, 25) for i in range(7)]
    b += [f'<path d="M654 92 H736 C736 132 722 150 695 150 C668 150 654 132 654 92 Z" fill="#fff" stroke="{INK}" stroke-width="2"/><path d="M736 100 c22 -4 22 32 -6 30" fill="none" stroke="{INK}" stroke-width="5"/><ellipse cx="695" cy="92" rx="41" ry="11" fill="#5a3a28" stroke="{INK}" stroke-width="2"/><ellipse cx="695" cy="156" rx="58" ry="8" fill="#fff" stroke="{INK}" stroke-width="1.8"/>']
    b += [cube(695, 66, 1, 25), arrow(650, 30, 676, 44, RED, 4, 14), text(612, 38, '−1', 38, RED, 'middle', BOLD)]
    save('4-sugar.svg', 760, 380, b, 'Above: 24 lumps of sugar are three cubes of two by two by two, and one lump falls into a cup of coffee. Below: 23 lumps are two cubes of two by two by two and seven single lumps')

    # ---- 5: the midsummer night
    b = ['<rect width="760" height="460" fill="#27325a"/><path d="M0 190 C110 110 230 104 340 168 C450 84 640 74 760 150 V460 H0 Z" fill="#2f4549"/><rect y="236" width="760" height="224" fill="#4b6650"/>']
    b += [f'<circle cx="{x}" cy="{y}" r="1.8" fill="#fff6d8"/>' for x, y in ((40, 40), (112, 84), (176, 28), (262, 66), (330, 22), (404, 60), (470, 26), (560, 44), (704, 74), (742, 28), (640, 20), (60, 120))]
    b += ['<ellipse cx="400" cy="330" rx="350" ry="120" fill="#ffe9a3" opacity=".22"/>', flat(120, 408, 330, 136, '#c9a98a', 14), flat(470, 408, 178, 74, '#8fa9b5', 8)]
    b += [f'<path d="M{x} {y} V{t}" stroke="{WOOD}" stroke-width="8" stroke-linecap="round"/>' for x, y, t in ((86, 300, 96), (404, 262, 82), (700, 300, 96))]
    b += [cord(86, 404, 98, 26, 2.6, '#e9e0c8'), cord(404, 700, 86, 26, 2.6, '#e9e0c8')]
    at = ((166, 118, 'sun'), (245, 124, 'moon'), (324, 116, 'star'), (478, 106, 'sun'), (552, 112, 'moon'), (626, 107, 'star'))
    b += [f'<circle cx="{x}" cy="{y+28}" r="44" fill="#ffe9a3" opacity=".4"/>' for x, y, _ in at]+[lamp(x, y, .95, s, False) for x, y, s in at]
    P = lambda c, h, x, y, s, l, a, w='clara': person((w, dict(coat=c, hair=h)), x, y, s, l, a)
    b += [P('#4b5b8c', '#3c2e26', 214, 332, .84, 1, 18), P('#8a4b3a', '#d9d5cb', 268, 332, .84, -1, 18, 'bernard'), person('oliver', 322, 374, .96, 1, 26), P('#c9566b', '#4b3425', 380, 374, .96, -1, 26, 'alice'), P('#3f6b52', '#a5552f', 176, 388, .92, 1, 30, 'bernard'), P('#7a4a72', '#a9a39a', 232, 388, .92, -1, 30)]
    b += [P('#a2473b', '#5a4632', 530, 384, .9, 1, 10, 'dealer'), P('#55753a', '#5a3a28', 592, 384, .9, -1, 10), renna(690, 428, .94, -1, -56, up=True), person('alice', 60, 440, 1.0, 1, -30), lamp(436, 396, .9, 'star'), cat(484, 450, .9, '#14120f', -1)]
    save('5-night.svg', 760, 460, b, 'Night on the green; two old square floors, a large one and a small one, lie in the light of six lamps with sun, moon and star, and people dance on them; one more lamp stands in the grass, and the cat sits beside it')

    # ---- the still picture of the play
    C, b = {1: CORN, 2: LEAF, 3: TILE2, 4: RED}, ['<rect width="360" height="184" fill="#27325a"/>']
    best = [0]+[5]*32
    for m in range(1, 33): best[m] = min(best[m-t*t]+1 for t in range(1, 6) if t*t <= m)
    for m in range(1, 33):
        x, y = 33+((m-1) % 8)*42, 28+((m-1)//8)*43
        b += [f'<circle cx="{x}" cy="{y}" r="18.5" fill="{C[best[m]]}" stroke="{PAPER}" stroke-width="{3.4 if best[m] == 4 else 1}"/>', text(x, y+7, m, 20, '#fff' if best[m] == 4 else INK, 'middle', BOLD)]
    save('play-still.svg', 360, 184, b, 'The numbers from 1 to 32 as lamps in rows of eight; 7, 15, 23 and 31 stand in one column and are red, and 28 is red too, in another column')
