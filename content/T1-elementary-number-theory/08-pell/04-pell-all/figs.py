"""The pictures of T1 8.4: the barn with its two boxes, 36 nuts, the ring of eight triangles, and the stairs."""
from kit import BLUE, GOLD, INK, RED, WOOD, person, save, text

SKY, GRASS, GRASS2, BARN, LEAF = '#dcebf0', '#9dbb7d', '#86a868', '#a9764a', '#5f8f55'
BOLD = 'font-weight="700"'


def eldest(x, y, s=1.0, look=1, arm=-62):
    """The eldest cousin: a hat, a waistcoat and a moustache with wax."""
    return person(('dealer', dict(coat='#55604a', hair='#3d332b')), x, y, s, look, arm)


def youngest(x, y, s=1.0, look=1, arm=-62):
    """The youngest cousin: tall and thin, a light green jacket and boots that are too large."""
    g = person(('oliver', dict(h=140, coat='#7f9a4e', hair='#c08a45', legs='#5a5148')), 0, 0, 1, 1, arm).replace('stroke="#fff" stroke-width="3" opacity=".75"', 'stroke="none"')
    g += ''.join(f'<path d="M{d} -26 h13 l1 14 q12 1 13 12 h-27 Z" fill="#4a3a2c" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"/>' for d in (-14, 1))
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def hills(w, h, top):
    return [f'<rect width="{w}" height="{h}" fill="{SKY}"/><path d="M0 {top} C{w*.16} {top-62} {w*.3} {top-70} {w*.46} {top-14} C{w*.6} {top-86} {w*.82} {top-104} {w} {top-34} V{h} H0 Z" fill="{GRASS2}"/><rect y="{top}" width="{w}" height="{h-top}" fill="{GRASS}"/>']


def barn(x, y, s=1.0, door=''):
    """The barn: boards, a red roof, no window; (x, y) is the middle of its base. door is drawn on the door, 100 wide and 124 high."""
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="-120" y="-160" width="240" height="160" fill="{BARN}" stroke="{INK}" stroke-width="2"/>'
    g += ''.join(f'<path d="M{u} -160 V0" stroke="#8a5d38" stroke-width="1.6"/>' for u in range(-96, 120, 24))+f'<path d="M-140 -156 L-92 -232 H92 L140 -156 Z" fill="#b5533c" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
    return g+f'<rect x="-50" y="-124" width="100" height="124" fill="#8f6137" stroke="{INK}" stroke-width="2"/><g transform="translate(-50 -124)">{door}</g></g>'


def bell(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -8 V4" stroke="{INK}" stroke-width="3"/><path d="M-9 4 Q0 -4 9 4 L14 30 Q18 36 20 40 H-20 Q-18 36 -14 30 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/><circle cy="43" r="4.5" fill="{INK}"/></g>'


def pear(x, y, s=1.0):
    """The pear tree with the eighth bell; (x, y) is the foot of the trunk."""
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-9 0 C-6 -50 -8 -80 -30 -110 M9 0 C6 -50 10 -84 36 -116 M0 -70 V-130" fill="none" stroke="{WOOD}" stroke-width="13" stroke-linecap="round"/>'
    g += ''.join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="{LEAF}"/>' for a, b, r in ((-52, -140, 38), (0, -186, 48), (52, -146, 40), (-24, -160, 38), (28, -168, 36)))
    return g+f'<path d="M0 -150 V-112" stroke="{INK}" stroke-width="2"/>'+bell(0, -108, 1.0)+'</g>'


def nut(x, y, r=9, c='#c98f4e'):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="1.4"/>'


if __name__ == '__main__':
    # ---- 1: the barn, the bar and the boxes
    b = [*hills(760, 420, 178), pear(690, 262, .9), f'<rect x="150" y="0" width="420" height="336" fill="{BARN}" stroke="{INK}" stroke-width="2"/>']
    b += [f'<path d="M{u} 0 V336" stroke="#8a5d38" stroke-width="1.8"/>' for u in range(186, 570, 36)]
    b += [f'<rect x="262" y="34" width="196" height="302" fill="#8f6137" stroke="{INK}" stroke-width="3"/>']
    b += [text(360, h, s, 28, '#fff', 'middle', BOLD) for h, s in ((78, '3 | 2'), (116, '17 | 12'))]
    b += [f'<rect x="182" y="140" width="356" height="24" rx="6" fill="#d9b071" stroke="{INK}" stroke-width="2.4"/>']
    b += [f'<path d="M{x} 164 V{y}" stroke="{INK}" stroke-width="2.4" stroke-dasharray="5 3"/>' for x, y in ((196, 198), (244, 198), (476, 198), (524, 198))]
    b += [f'<rect x="184" y="198" width="72" height="72" fill="#f1e3c8" stroke="{INK}" stroke-width="3"/><path d="M464 198 H536 V270 Z" fill="#f1e3c8" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>']
    b += [nut(194+10.4*i, 208+10.4*j, 4.6) for i in range(6) for j in range(6)]+[nut(530-7.6*i, 203.6+7.6*j, 3.4) for j in range(8) for i in range(8-j)]
    b += [eldest(350, 424, 1.08, 1, -50), youngest(652, 398, 1.02, -1, 40), person('alice', 104, 398, 1.1, 1, 30), person('oliver', 40, 400, 1.08, 1, 12)]
    b += [f'<path d="M560 398 q-12 -46 4 -58 h34 q18 14 6 58 Z" fill="#cdb488" stroke="{INK}" stroke-width="2"/><path d="M562 344 h38" stroke="{INK}" stroke-width="2.4"/>']
    b += [nut(x, y, 6.5) for x, y in [(300+13*i+(j % 2)*6.5, 386+10*j) for j in range(4) for i in range(-j, 9+j)]+[(232, 412), (214, 402), (490, 410), (506, 402), (524, 413)]]
    save('1-barn.svg', 760, 420, b, 'A barn door with chalk rows; across it a bar, and from it hang a square box and a triangular box, both full of nuts; the eldest cousin kneels behind a heap of nuts, the youngest holds a sack, Alice and Oliver look on')

    # ---- 2: thirty-six nuts, twice
    b = [nut(150-14*j+28*i, 30+25*j, 11.5) for j in range(8) for i in range(j+1)]
    b += [text(154, 252, '1 + 2 + 3 + 4 + 5 + 6 + 7 + 8', 20, INK, 'middle', BOLD), text(380, 130, '= 36 =', 40, INK, 'middle', BOLD)]
    b += [nut(536+30*i, 44+30*j, 11.5) for i in range(6) for j in range(6)]+[text(611, 252, '6 · 6', 28, INK, 'middle', BOLD)]
    save('2-nuts.svg', 760, 270, b, 'Left thirty-six nuts as a triangle with eight rows, right the same number as a square of six by six')

    # ---- 3: eight triangles and one
    u, x0, y0 = 40, 60, 24
    COL = ['#d98a5b', '#f3ecd9']
    b = []
    for i in range(7):
        for j in range(7):
            x, y = i-3, j-3
            for _ in range(4):                        # turn until the tile lies in the rectangle at the top left
                if x <= 0 and y < 0: break
                x, y = -y, x
            if (i, j) == (3, 3): c = GOLD
            else: c = COL[0] if (x+3)+(y+3) <= 2 else COL[1]
            b.append(f'<rect x="{x0+u*i}" y="{y0+u*j}" width="{u}" height="{u}" fill="#fff" stroke="#d8d2c2"/>'+nut(x0+u*i+u/2, y0+u*j+u/2, 14 if (i, j) != (3, 3) else 16, c))
    R = [(0, 0, 4, 3), (4, 0, 3, 4), (3, 4, 4, 3), (0, 3, 3, 4)]
    b += [f'<rect x="{x0+u*a}" y="{y0+u*c}" width="{u*w}" height="{u*h}" fill="none" stroke="{INK}" stroke-width="4"/>' for a, c, w, h in R]
    b += [text(560, 120, '8 · 6 + 1', 40, INK, 'middle', BOLD), text(560, 178, '= 49', 40, INK, 'middle', BOLD), text(560, 236, '= 7 · 7', 40, INK, 'middle', BOLD)]
    save('3-eight.svg', 760, 330, b, 'A square of seven by seven nuts, cut into four rectangles of three by four that go round one gold nut in the middle; each rectangle is made of one dark and one light triangle of six nuts')

    # ---- 4: the stairs
    S = [(40, 330, '1 | 0'), (220, 262, '3 | 2'), (400, 194, '17 | 12'), (580, 126, '99 | 70')]
    b = [f'<path d="M0 330 H220 V262 H400 V194 H580 V126 H760 V400 H0 Z" fill="#d9b071" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>']
    b += [text(x+90 if x > 40 else 100, y+44, s, 34, INK, 'middle', BOLD) for x, y, s in S]
    b += [nut(x, y-13, 12, RED if x < 200 else '#c98f4e')+text(x, y-34, '?', 28, INK, 'middle', BOLD) for x, y in ((700, 126), (520, 194), (340, 262), (160, 330))]
    b += [f'<path d="M{x-20} {y-24} Q{x-90} {y-60} {x-146} {y+26}" fill="none" stroke="{BLUE}" stroke-width="3.4" stroke-dasharray="9 6"/><path d="M{x-151} {y+36} l-1 -17 l14 9 Z" fill="{BLUE}"/>' for x, y in ((700, 126), (520, 194), (340, 262))]
    save('4-stairs.svg', 760, 400, b, 'Stairs with the pairs 1 and 0, 3 and 2, 17 and 12, 99 and 70; a nut with a question mark goes down from step to step until it lies on the ground before the first step')

    # ---- the still picture of the play
    b = [nut(80-9*j+18*i, 28+16*j, 7.4) for j in range(8) for i in range(j+1)]+[nut(230+20*i, 36+20*j, 7.4) for i in range(6) for j in range(6)]
    b += [text(180, 184, '36', 34, INK, 'middle', BOLD), text(180, 100, '=', 34, INK, 'middle', BOLD)]
    save('play-still.svg', 360, 196, b, 'Thirty-six nuts as a triangle and as a square')
