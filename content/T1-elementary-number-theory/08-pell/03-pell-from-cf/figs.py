"""The pictures of T1 8.3: the tower for 7, the misses for 13, the field beside the sun, and the white place on the door."""
from math import ceil

from kit import BLUE, GOLD, GREEN, INK, RED, WOOD, line, person, save, text

SKY, GRASS, GRASS2, BARN, LEAF = '#dcebf0', '#9dbb7d', '#86a868', '#a9764a', '#5f8f55'
BOLD = 'font-weight="700"'


def notary(x, y, s=1.0, look=1, arm=20, shade=True):
    """The notary: small, a dark blue dress, a grey knot of hair and a green umbrella."""
    g = person(('clara', dict(h=112, coat='#39475c', hair='#b9b4a8')), 0, 0, 1, 1, arm).replace('#b98a55', '#39475c')
    u = f'<path d="M-14 -66 V-150" stroke="{INK}" stroke-width="3"/><path d="M-62 -142 Q-14 -196 34 -142 Q22 -150 10 -142 Q-2 -150 -14 -142 Q-26 -150 -38 -142 Q-50 -150 -62 -142 Z" fill="{GREEN}" stroke="{INK}" stroke-width="1.6"/>' if shade else ''
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{u}{g}</g>'


def eldest(x, y, s=1.0, look=1, arm=-62):
    """The eldest cousin: a hat, a waistcoat and a moustache with wax."""
    return person(('dealer', dict(coat='#55604a', hair='#3d332b')), x, y, s, look, arm)


def middle(x, y, s=1.0, look=1, arm=-40):
    """The middle cousin: a brick red shirt and dark hair."""
    return person(('nell', dict(coat='#a4553f', hair='#3a2c26')), x, y, s, look, arm).replace('#f3ecd9', '#a4553f')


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


def flag(x, y, s=1.0, c=RED):
    return f'<path d="M{x} {y} v{-44*s} l{30*s} {11*s} l{-30*s} {11*s}" fill="{c}" stroke="{c}" stroke-width="{3*s}" stroke-linejoin="round"/>'


if __name__ == '__main__':
    # ---- 1: the tower for 7
    F, H = [(2, 2, 1, -3), (1, 3, 1, 2), (1, 5, 2, -3), (1, 8, 3, 1), (4, 37, 14, -3)], 60
    b = [f'<path d="M206 86 L276 22 L346 86 Z" fill="#b5533c" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>']
    for i, (a, x, y, m) in enumerate(F):
        t = 86+i*H
        b += [f'<rect x="220" y="{t}" width="112" height="{H}" fill="{'#f4d9a8' if a == 4 else '#fff'}" stroke="{INK}" stroke-width="2.4"/>', text(276, t+42, a, 36, INK, 'middle', BOLD)]
        b += [text(424, t+41, f'{x} | {y}', 32, INK, 'middle', BOLD), text(570, t+41, f'{m:+d}'.replace('-', '−'), 32, RED if m == 1 else INK, 'middle', BOLD)]
        if i: b += [line(370, t, 640, t, '#e6e0d0', 1.6)]
    b += [flag(622, 86+4*H-8), f'<path d="M220 386 v14 M332 386 v14" stroke="{INK}" stroke-width="2.4" stroke-dasharray="4 4"/>']
    b += [person('alice', 134, 396, 1.2, 1, 6), person('oliver', 700, 396, 1.16, -1, 14)]
    save('1-seven.svg', 760, 408, b, 'A tower with five floors 2, 1, 1, 1 and 4, read from the top; beside them the pairs 2 and 1, 3 and 1, 5 and 2, 8 and 3, 37 and 14 with the misses minus 3, plus 2, minus 3, plus 1, minus 3; a flag at 8 and 3; Alice and Oliver point at it')

    # ---- 2: the misses for 13
    M, A = [-4, 3, -3, 4, -1, 4, -3, 3, -4, 1], [3, 1, 1, 1, 1, 6, 1, 1, 1, 1, 6]
    X, Y0, S = lambda i: 84+62*i, 150, 26
    b = [line(56, Y0-S*k, 676, Y0-S*k, INK if k == 0 else '#e6e0d0', 2 if k == 0 else 1.4) for k in (-4, -2, 0, 2, 4)]
    b += [text(44, Y0-S*k+8, f'{k:+d}'.replace('-', '−') if k else 0, 24, INK, 'end') for k in (-4, 0, 4)]
    b += [f'<path d="M{" L".join(f"{X(i)} {Y0-S*m}" for i, m in enumerate(M))}" fill="none" stroke="{BLUE}" stroke-width="3" stroke-dasharray="7 5"/>']
    b += [f'<circle cx="{X(i)}" cy="{Y0-S*m}" r="7" fill="{BLUE}"/>' for i, m in enumerate(M) if abs(m) > 1]
    b += [f'<circle cx="{X(4)}" cy="{Y0+S}" r="11" fill="#fff" stroke="{RED}" stroke-width="4"/>', text(X(4), Y0+S+44, '−1', 28, RED, 'middle', BOLD), flag(X(9), Y0-S), text(X(9)-12, Y0-S-22, '+1', 28, RED, 'end', BOLD), f'<circle cx="{X(9)}" cy="{Y0-S}" r="9" fill="{RED}"/>']
    b += [f'<rect x="{X(i)-23}" y="282" width="46" height="44" fill="{'#f4d9a8' if a == 6 else '#fff'}" stroke="{INK}" stroke-width="2"/>'+text(X(i), 314, a, 28, INK, 'middle', BOLD) for i, a in enumerate(A)]
    save('2-thirteen.svg', 760, 340, b, 'Ten misses in a zigzag line below and above zero; the fifth is minus 1 with an empty ring, the tenth is plus 1 with a flag; under them the floors 3, 1, 1, 1, 1, 6, 1, 1, 1, 1, 6')

    # ---- 3: the field and the sun
    w = 340; k = w/1766319; r = 1391000*k/2; x, y = 60, 20
    b = [f'<rect width="760" height="430" fill="#26324a"/><rect x="{x}" y="{y}" width="{w}" height="{w}" fill="{GRASS}" stroke="#fff" stroke-width="2"/><circle cx="{x+w/2}" cy="{y+w/2}" r="{r:.1f}" fill="#f2c14e" stroke="#fff" stroke-width="2"/>']
    b += [f'<path d="M{x} 384 H{x+w} M{x} 374 V394 M{x+w} 374 V394" stroke="#fff" stroke-width="2.6"/>', text(x+w/2, 418, '1 766 319', 28, '#fff', 'middle', BOLD), text(x+w/2, y+w/2+10, '1 391 000', 28, INK, 'middle', BOLD)]
    q = 384400*k
    b += [f'<circle cx="470" cy="330" r="{ceil(12742*k/2)}" fill="#fff"/><path d="M474 330 H{470+q:.1f}" stroke="#fff" stroke-width="2" stroke-dasharray="4 4"/><circle cx="{470+q:.1f}" cy="330" r="1.4" fill="#fff"/>', text(470+q+16, 339, '384 400', 28, '#fff', 'start', BOLD)]
    b += [f'<circle cx="{a}" cy="{c}" r="1.6" fill="#fff" opacity=".7"/>' for a, c in ((460, 60), (520, 140), (610, 40), (700, 110), (650, 210), (560, 250), (730, 260), (24, 90), (30, 300), (720, 400), (500, 396))]
    save('3-sun.svg', 760, 430, b, 'A square field with a side of 1,766,319 kilometres on a dark sky; in it the sun with a width of 1,391,000 kilometres, and beside it the way from the earth to the moon with 384,400 kilometres')

    # ---- 4: the white place
    b = [*hills(760, 420, 190), '<rect width="760" height="420" fill="#f2a65a" opacity=".16"/>', pear(640, 344, 1.25)]
    b += [f'<rect x="0" y="0" width="476" height="372" fill="{BARN}"/>']+[f'<path d="M{u} 0 V372" stroke="#8a5d38" stroke-width="2"/>' for u in range(30, 476, 44)]
    b += [f'<path d="M476 0 V372" stroke="{INK}" stroke-width="3"/><rect x="60" y="14" width="356" height="358" fill="#8f6137" stroke="{INK}" stroke-width="3"/>']
    b += [text(116, h, 2, 30, '#fff', 'middle', BOLD)+text(156, h, s, 30, '#fff', 'start', BOLD) for h, s in ((58, '3 | 2'), (102, '17 | 12'), (146, '99 | 70'))]
    b += [text(116, 196, 61, 30, '#fff', 'middle', BOLD), '<rect x="148" y="170" width="250" height="34" rx="6" fill="#f1e3c8"/>']
    b += [f'<rect x="148" y="212" width="250" height="34" fill="#fff" stroke="{INK}" stroke-width="1.8"/>', text(273, 237, '1766319049 | 226153980', 19, INK, 'middle', BOLD)]
    b += [person('oliver', 200, 398, 1.16, 1, 56), person('alice', 310, 398, 1.16, -1, 10), eldest(560, 392, 1.0, 1, 50), f'<path d="M595 268 L624 216" stroke="{GOLD}" stroke-width="4"/>']
    save('4-white.svg', 760, 420, b, 'Oliver holds a strip of paper with two long numbers against the barn door, just under a pale smooth place that is equally long; Alice watches; behind them the eldest cousin measures the bell in the pear tree')

    # ---- the still picture of the play
    b = [f'<rect x="{24+58*i}" y="20" width="52" height="46" fill="{'#f4d9a8' if a == 4 else '#fff'}" stroke="{INK}" stroke-width="2"/>'+text(50+58*i, 53, a, 28, INK, 'middle', BOLD) for i, a in enumerate((2, 1, 1, 1, 4))]
    b += [flag(224, 126, 1.1), text(180, 164, '8 | 3', 38, INK, 'middle', BOLD), text(300, 126, '+1', 28, RED, 'middle', BOLD)]
    save('play-still.svg', 360, 196, b, 'Five floors 2, 1, 1, 1 and 4 in a row, a flag before the 4, and the pair 8 and 3')
