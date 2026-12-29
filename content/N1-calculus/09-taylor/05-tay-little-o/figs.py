"""The pictures of N1 9.5: the case under the arch with the three sieves, and rust against splinters."""
from kit import BLUE, INK, RED, SOFT, WOOD, cat, line, person, save, text

SNOW, SKY, STONE, DARK = '#f6f8fa', '#dbe6ee', '#b9b6ad', '#8f8c84'


def baker(x, y, s=1.0, look=1, arm=None):       # a big man with white eyebrows and a white cap
    b = person(('magnus', dict(coat='#dfe5e8', hair='#ffffff', legs='#6b6a63')), x, y, s, look, arm)
    return b+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-17 -156 C-30 -176 -14 -186 -4 -180 C4 -190 22 -184 18 -172 C22 -164 16 -158 15 -154 Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/><path d="M0 -151 l7 -2 M9 -153 l7 2" stroke="#fff" stroke-width="3.4" stroke-linecap="round"/></g>'


def digger(x, y, wide, high, look, coat):       # a person who is stretched or pressed, with a shovel in the snow
    who = person(('magnus', dict(coat=coat, hair='#5b4632', legs='#4b4a45')), 0, 0, 1, look, None)
    return f'<g transform="translate({x} {y}) scale({wide} {high})">{who}</g>'


def shovel(x, y, h):
    return line(x, y, x, y-h, WOOD, 5)+line(x-9, y-h, x+9, y-h, WOOD, 5)+f'<path d="M{x-11} {y-4} h22 v18 q-11 12 -22 0 Z" fill="{DARK}" stroke="{INK}" stroke-width="1.4"/>'


def sieve(x, y, w, mesh, lumps, r):             # a wooden ring seen from the side, with something in it
    b = f'<rect x="{x-w/2}" y="{y}" width="{w}" height="17" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>'
    b += line(x-w/2+3, y+18, x+w/2-3, y+18, INK, 2.4, f'stroke-dasharray="{mesh}"')
    return ''.join(f'<circle cx="{x+dx:.1f}" cy="{y-dy:.1f}" r="{r}" fill="#fff" stroke="#c9c6bd" stroke-width="1"/>' for dx, dy in lumps)+b


if __name__ == '__main__':
    # 1: under the arch
    W, H = 640, 400
    b = [f'<rect width="{W}" height="{H}" fill="{SKY}"/><rect x="60" y="0" width="520" height="356" fill="{STONE}"/>']
    b += [line(60, y, 580, y, '#a5a298', 1.4) for y in range(28, 356, 36)]
    b += [line(x+(26 if k % 2 else 0), 28+36*k, x+(26 if k % 2 else 0), 64+36*k, '#a5a298', 1.4) for k in range(9) for x in range(86, 560, 62)]
    b += [f'<path d="M116 356 V226 C116 116 524 116 524 226 V356 Z" fill="#e8eef2" stroke="{INK}" stroke-width="2.4"/>', f'<path d="M116 330 C230 312 400 320 524 330 V356 H116 Z" fill="{SNOW}"/>']
    b += [f'<rect x="284" y="18" width="72" height="82" fill="#4a4640" stroke="{INK}" stroke-width="2.4"/><rect x="276" y="98" width="88" height="10" fill="#d8d5cb" stroke="{INK}" stroke-width="1.8"/>']
    b += ['<clipPath id="w"><rect x="285" y="19" width="70" height="79"/></clipPath><g clip-path="url(#w)">'+person(('clara', dict(coat='#3a3a46', hair='#d8d5cf')), 312, 164, .86, -1, None)+'</g>']
    b += [line(344, 100, 344, 214, INK, 1.8), f'<rect x="326" y="214" width="36" height="24" rx="2" fill="#c3ccd2" stroke="{INK}" stroke-width="1.8"/><path d="M332 214 l5 -13 h16 l-4 13" fill="#fff" stroke="{INK}" stroke-width="1.2"/>']
    b += [f'<rect y="354" width="{W}" height="46" fill="{SNOW}"/>', line(0, 355, W, 355, '#b9c9d6', 2)]
    b += [digger(176, 374, .92, 1.16, 1, '#6d7f8c'), digger(262, 374, 1.06, .74, -1, '#a0673f'), shovel(130, 366, 118), shovel(306, 366, 84)]
    top = [(-34, 5), (-20, 6), (-6, 5), (8, 6), (22, 5), (-13, 15), (2, 16), (15, 15)]
    mid = [(-32+6*k, 3) for k in range(12)]+[(-22+6*k, 8) for k in range(8)]
    low = [(-32+4*k, 1.5) for k in range(17)]
    b += [line(396, 150, 396, 322, INK, 1.6), line(488, 150, 488, 322, INK, 1.6)]
    b += [sieve(442, 196, 96, '7 7', top, 7), sieve(442, 252, 96, '4 4', mid, 3.6), sieve(442, 304, 96, '1.6 1.8', low, 2)]
    b += [f'<circle cx="{402+j*37 % 84}" cy="{330+j*23 % 30}" r="1.5" fill="#fff" stroke="#c9c6bd" stroke-width=".7"/>' for j in range(26)]
    b += ['<path d="M398 366 C420 344 464 346 486 366 Z" fill="#fff" stroke="#c9c6bd" stroke-width="1.2"/>', baker(552, 378, .98, -1, 60), cat(372, 372, .62, INK, 1)]
    save('1-court.svg', W, H, b, 'A stone gate with a wide arch. In the window above it stands the judge, and a tin box with a slip hangs on a rope. On the left are a long and a short person with shovels, on the right the baker beside three sieves that hung one below the other. Lumps lie in the first, grains in the second, and dust falls out of the last')

    # 2: rust and splinters, both scales in steps of ten
    W, H = 640, 440
    X, Y = (lambda k: 566-54*k), (lambda e: 40+(3-e)*36/3)
    b = [line(X(k), Y(3)-8, X(k), Y(-24)+6, '#e3e0d6', 1.4) for k in range(10)]+[line(X(9)-8, Y(e), X(0)+8, Y(e), '#e3e0d6', 1.4) for e in range(3, -25, -3)]
    b += [line(X(0), Y(3), X(9), Y(-24), BLUE, 4.6), line(X(0), Y(-3), X(9), Y(-21), RED, 4.6)]
    b += [f'<circle cx="{X(6)}" cy="{Y(-15)}" r="8" fill="#fffdf6" stroke="{INK}" stroke-width="3"/>', line(X(6), Y(-15)+10, X(6), Y(-24)+8, INK, 1.6, 'stroke-dasharray="4 5"')]
    b += [text(X(1.5)-26, Y(-1.5)-14, '1000 x³', 24, BLUE, 'end'), text(X(2)+6, Y(-7)+34, 'x² : 1000', 24, RED, 'start')]
    b += [text(X(k), Y(-24)+34, s, 20) for k, s in ((0, '1'), (3, '10⁻³'), (6, '10⁻⁶'), (9, '10⁻⁹'))]
    save('2-cross.svg', W, H, b, 'Two straight lines in a grid. On the right the blue one for 1000 times the cube is far above the red one for a thousandth of the square. They cross at ten to the minus six, and further to the left the red one is above')

    # the play on paper
    W, H = 620, 220
    b = [f'<rect x="200" y="96" width="220" height="30" rx="5" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', line(206, 128, 414, 128, INK, 4, 'stroke-dasharray="16 12"')]
    b += [f'<circle cx="262" cy="74" r="21" fill="#e9c98e" stroke="{INK}" stroke-width="1.8"/>', text(262, 82, '?', 24, RED)]
    b += [f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e9c98e" stroke="{INK}" stroke-width="1.2"/>' for x, y, r in ((352, 152, 6), (330, 174, 4.4), (368, 188, 3.2), (342, 198, 2.2))]
    b += [person('oliver', 96, 206, 1.1, 1, 60), person('alice', 530, 206, 1.1, -1, 60), line(14, 207, 606, 207, SOFT, 2)]
    save('play-still.svg', W, H, b, 'A sieve seen from the side. On it lies a round thing with a question mark, and below it small crumbs are falling. Oliver stands on the left and Alice on the right')
