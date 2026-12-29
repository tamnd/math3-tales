"""The pictures of N1 9.4: the sledge in the sugar, the four lay-bys without snow, and three curves on their tangent."""
from kit import BLUE, GREEN, INK, RED, SOFT, WOOD, cat, line, person, save, text

SNOW, WALL, STONE, PAPER, GOLDEN = '#f6f8fa', '#efe6d3', '#b9b6ad', '#fffdf6', '#8a6510'
JOTHSEV = ('magnus', dict(coat='#7a5a3c', hair='#eadfb8', legs='#4b4a45'))


def curve(pts, c=BLUE, w=2.4, extra=''):
    return f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def baker(x, y, s=1.0, look=1, arm=None):       # a big man with white eyebrows and a white cap
    b = person(('magnus', dict(coat='#dfe5e8', hair='#ffffff', legs='#6b6a63')), x, y, s, look, arm)
    return b+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-17 -156 C-30 -176 -14 -186 -4 -180 C4 -190 22 -184 18 -172 C22 -164 16 -158 15 -154 Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/><path d="M0 -151 l7 -2 M9 -153 l7 2" stroke="#fff" stroke-width="3.4" stroke-linecap="round"/></g>'


def load(x, y, s=1.0, turn=0.0):                # a sledge with poles, x its middle and y the ground
    b = f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn:.1f}) scale({s})"><path d="M-56 0 H44 Q64 0 60 -18 M-38 0 V-18 M34 0 V-18" fill="none" stroke="{INK}" stroke-width="4.5" stroke-linecap="round"/><rect x="-54" y="-25" width="106" height="8" rx="2" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>'
    for r, n in enumerate((5, 4, 3)):
        b += f'<rect x="{-72+4*r}" y="{-34-9*r}" width="{136-8*r}" height="9" rx="4" fill="#c9a26b" stroke="{INK}" stroke-width="1.4"/><circle cx="{-68+4*r}" cy="{-29.5-9*r}" r="{2.2+n*0}" fill="{WOOD}"/>'
    return b+'<path d="M-30 -52 V-18 M26 -52 V-18" stroke="#6f5236" stroke-width="3"/></g>'


def lay(f, x0, w, top, h, c=BLUE):              # a piece of ground seen from the side, from -1 to 1
    X, Y = (lambda x: x0+w/2+(w/2-4)*x), (lambda y: top+h*.55-h*.36*y)
    pts = [(X(j/30-1), Y(f(j/30-1))) for j in range(61)]
    return X, Y, [f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in pts)} V{top+h} H{pts[0][0]:.1f} Z" fill="#dfe9f1"/>', curve(pts, c, 4)]


if __name__ == '__main__':
    # 1: the sledge in the bakery
    W, H = 640, 350
    b = [f'<rect width="{W}" height="{H}" fill="{WALL}"/>', '<path d="M0 0 H206 V318 H0 Z" fill="#cfdbe4"/>', f'<path d="M0 214 C70 236 130 300 206 318 V350 H0 Z" fill="{SNOW}"/>']
    b += ['<path d="M0 40 L150 0 H0 Z" fill="#dce6ee"/>', f'<rect x="196" y="0" width="16" height="92" fill="{STONE}" stroke="{INK}" stroke-width="1.6"/>', f'<path d="M212 92 L252 106 V322 L212 318 Z" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', f'<rect x="196" y="88" width="20" height="9" fill="{INK}"/>']
    b += [curve([(6, 222), (70, 240), (130, 288), (206, 316)], '#a9bccb', 3), curve([(0, 236), (62, 254), (122, 302), (200, 326)], '#a9bccb', 3)]
    b += ['<path d="M0 330 H640 V350 H0 Z" fill="#c9b48e"/>', line(206, 330, 640, 330, INK, 2)]
    b += ['<path d="M470 318 C420 300 414 252 452 240 C440 196 490 170 520 190 C548 160 606 176 602 214 C640 226 640 290 604 306 C606 330 500 336 470 318 Z" fill="#fff" stroke="#d8d2c4" stroke-width="2"/>']
    b += [f'<g transform="rotate(14 520 300)"><path d="M486 248 Q478 288 486 328 H556 Q564 288 556 248 Z" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>'+line(483, 268, 559, 268, INK, 4)+line(483, 310, 559, 310, INK, 4)+f'<ellipse cx="521" cy="248" rx="35" ry="8" fill="#fff" stroke="{INK}" stroke-width="2"/></g>']
    b += ['<path d="M444 330 q30 -30 66 -20 q40 -16 70 0 q24 4 34 20 Z" fill="#fff" stroke="#d8d2c4" stroke-width="2"/>']+[f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#c9c2b2" stroke-width="1"/>' for x, y, r in ((436, 210, 5), (462, 176, 4), (560, 150, 4), (616, 180, 5), (420, 270, 4), (500, 150, 3), (590, 142, 3))]
    b += [load(392, 330, 1.02), cat(378, 277, .72, '#fbfaf6', 1), baker(292, 330, .98, 1, 40)]
    b += ['<g transform="translate(36 224)">'+person('oliver', 0, 0, .5, 1, 60)+'</g>', person('alice', 72, 240, .5, 1, 40)]
    save('1-sugar.svg', W, H, b, 'A sledge with a high load of poles has come in through the back door of a bakery and stands in a white cloud beside a burst barrel. On the topmost pole sits a white cat. The baker has taken a step to the side. Up on the slope outside stand Oliver and Alice')

    # 2: four lay-bys
    W, H = 640, 430
    b = []
    for k, (card, f, at, c) in enumerate(((('0', '0', '−2'), lambda x: -x*x, (-.62, .62), RED), (('0', '0', '0', '6'), lambda x: x**3, (-.72,), RED), (('0', '0', '0', '0', '−24'), lambda x: -x**4, (-.8, .8), RED), (('0', '0', '0', '0', '24'), lambda x: x**4, (), GREEN))):
        x0, y0 = 10+314*(k % 2), 8+212*(k//2)
        X, Y, g = lay(f, x0, 306, y0+44, 158)
        b += [f'<rect x="{x0}" y="{y0}" width="306" height="202" fill="#fff"/>']+g+[f'<rect x="{x0}" y="{y0}" width="306" height="202" fill="none" stroke="{INK}" stroke-width="1.4"/>']
        n = len(card)
        for j, s in enumerate(card):
            on = j == n-1
            b += [f'<rect x="{x0+10+42*j}" y="{y0+10}" width="38" height="30" fill="{"#f3dcae" if on else PAPER}" stroke="{INK}" stroke-width="{2 if on else 1.1}"/>', text(x0+29+42*j, y0+32, s, 20, c if on else INK)]
        b += [load(X(0), Y(0)-2, .5)]
        for t in at:
            s = 1 if t > 0 else -1
            b += [curve([(X(t*(.45+.55*j/12)), Y(f(t*(.45+.55*j/12)))-22) for j in range(13)], RED, 4), f'<path d="M{X(t)+s*12:.1f} {Y(f(t))-16+abs(f(t))*8:.1f} l{-s*15} -13 l{-s*1} 17 Z" fill="{RED}"/>']
        if not at:
            for s in (-1, 1):
                b += [curve([(X(s*(.9-.42*j/12)), Y(f(s*(.9-.42*j/12)))-20) for j in range(13)], GREEN, 4), f'<path d="M{X(s*.44):.1f} {Y(f(.44))-20:.1f} l{s*15} -9 l0 17 Z" fill="{GREEN}"/>']
    save('2-four.svg', W, H, b, 'Four pieces of ground, each with a sledge in the level middle and a card. On the first and on the third the ground falls on both sides. On the second it falls only on the left. On the fourth it rises on both sides, and there the arrows point back to the sledge')

    # 3: order of contact
    W, H = 640, 350
    X, Y = (lambda x: 70+470*x), (lambda y: 306-280*y)
    b = [line(X(-.06), Y(0), X(1.1), Y(0), INK, 2.4)]
    for n, c in ((2, BLUE), (3, GOLDEN), (4, RED)):
        b += [curve([(X(j/60), Y((j/60)**n)) for j in range(61)], c, 4.2), f'<circle cx="{X(.5)}" cy="{Y(.5**n):.1f}" r="6" fill="{c}" stroke="#fff" stroke-width="1.5"/>']
    b += [line(X(.5), Y(0), X(.5), Y(.32), SOFT, 1.8, 'stroke-dasharray="4 5"')]
    b += [text(X(.5)-14, Y(.25)-6, '25 cm', 20, BLUE, 'end'), text(X(.62), Y(.62**2)-50, 'x²', 26, BLUE), text(X(.752), Y(.487)+7, 'x³', 20, GOLDEN), text(X(.86), Y(.86**4)+22, 'x⁴', 26, RED, 'start')]
    b += [text(X(0), Y(0)+30, '0', 19), text(X(.5), Y(0)+30, '20 m', 19), text(X(1), Y(0)+30, '40 m', 19), text(X(1)+12, Y(1)+8, '1 m', 19, INK, 'start'), f'<circle cx="{X(1)}" cy="{Y(1)}" r="5" fill="{INK}"/>']
    save('3-order.svg', W, H, b, 'Three curves leave the level line at 0 and meet again at 40 metres, one metre high. In the middle the blue one is 25 centimetres high, the golden one half as high and the red one a quarter as high')

    # the play on paper
    W, H = 620, 220
    b = [f'<path d="M150 150 C210 120 250 168 310 150 C370 132 420 176 482 144 V206 H150 Z" fill="{SNOW}" stroke="#b9c9d6" stroke-width="2"/>', load(314, 150, .86)]
    b += [f'<rect x="{204+43*j}" y="24" width="39" height="38" fill="{"#f3dcae" if j == 4 else PAPER}" stroke="{INK}" stroke-width="{2 if j == 4 else 1.2}"/>' for j in range(5)]+[text(223.5+43*j, 51, '?' if j == 4 else '0', 23, RED if j == 4 else INK) for j in range(5)]
    b += [person('oliver', 96, 206, 1.1, 1, 26), person('alice', 530, 206, 1.1, -1, 30), cat(300, 109, .62, INK, 1), line(14, 207, 606, 207, SOFT, 2)]
    save('play-still.svg', W, H, b, 'A sledge with poles on a level spot in deep snow, and a cat on top. Above it a card with four noughts and a question mark. Oliver and Alice stand beside it')
