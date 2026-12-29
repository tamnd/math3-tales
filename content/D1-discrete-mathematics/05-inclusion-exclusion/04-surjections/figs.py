"""The pictures of D1 5.4: the queue at the bakery, the lists and the piles, and the cabinet."""
from math import comb, perm

from kit import BLUE, GOLD, GREEN, INK, RED, SKIN, WOOD, line, person, save, text

HEMP, NAVY = '#c9a66b', '#26365e'
FRAME, DRAW, SHUT = '#6d4f30', '#e9d3a8', '#b08655'
COAT = dict(Y='#f3ecd9', P='#1f7a70')
BROTHER = (RED, BLUE, GREEN)
NUMBER = {0: 6**3, 1: perm(6, 3), 2: 3**7-3*2**7+3, 3: comb(9, 7), 4: comb(10, 4), 5: comb(6, 2), 7: 1, 10: 1}


def fendrisk(x, y, s=1.0, look=1, arm=-50):
    """The officer of the flags: a thin man in a long blue coat with a flat cap."""
    return person(('officer', dict(h=146, coat=NAVY, hair='#d9d4c8', legs='#3b3a36')), x, y, s, look, arm)


def dallisk(x, y, s=1.0, look=1):
    """The ropemaker, standing, with a roll of ropes under her arm."""
    g = person(('clara', dict(h=134, coat='#4a6a8a', hair='#8d5a35')), 0, 0, 1.08, 1, -52)
    bulk = '<path d="M-19 -102 C-42 -86 -42 -44 -34 -16 H36 C42 -48 38 -86 19 -102 Z" fill="#4a6a8a"/>'
    roll = ''.join(f'<ellipse cx="{24+3*i}" cy="{-62+3*i}" rx="17" ry="11" fill="{HEMP}" stroke="#6d4f30" stroke-width="1.3"/>' for i in range(3)) + '<ellipse cx="30" cy="-56" rx="7" ry="4" fill="#5a4632"/>'
    front = g[g.index('<line x1="7"'):]
    front = front[:front.index('<circle cx="0"')]
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}{bulk}{roll}<g transform="scale(1.08)">{front}</g></g>'


def pilot(x, y, s=1.0, look=1, arm=None):
    """The pilot of the harbour: a green coat, a white cap and a telescope under her arm."""
    cap = f'<path d="M-17 -115 C-20 -132 14 -134 15 -116 Z" fill="#fff" stroke="{INK}" stroke-width="1.3"/><path d="M-17 -115 L21 -113" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
    g = person(('clara', dict(h=126, coat=COAT['P'], hair='#5a4632')), x, y, s, look, arm)
    return g + f'<g transform="translate({x} {y}) scale({s*look} {s})">{cap}</g>'


def chest(x, y, w, h, put, gap=6, dark=()):
    """A cabinet with four rows of three drawers; put(i, x, y) draws what is on drawer i, around its middle."""
    g = f'<rect x="{x}" y="{y}" width="{3*w+4*gap}" height="{4*h+5*gap}" rx="6" fill="{WOOD}" stroke="{FRAME}" stroke-width="3"/>'
    for i in range(12):
        u, v = x+gap+(w+gap)*(i % 3), y+gap+(h+gap)*(i//3)
        g += f'<rect x="{u}" y="{v}" width="{w}" height="{h}" rx="3" fill="{SHUT if i in dark else DRAW}" stroke="{FRAME}" stroke-width="1.8"/>{put(i, u+w/2, v+h/2)}<circle cx="{u+w/2}" cy="{v+h-7}" r="4" fill="{GOLD}" stroke="{INK}" stroke-width="1"/>'
    return g


def ticket(x, y, who, s=1.0, fill='#fffdf7'):
    """One ticket: a dot for each letter, in the colour of the brother who gets it."""
    g = f'<rect x="-66" y="-15" width="132" height="30" rx="3" fill="{fill}" stroke="#8d7a58" stroke-width="1.4"/>'
    g += ''.join(f'<circle cx="{-51+17*i}" cy="0" r="6.2" fill="{BROTHER[w]}"/>' for i, w in enumerate(who))
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def hatless(k, x, y, s=1.0, look=1, arm=None):
    """One of the three brothers, k = 0, 1, 2 from tall to small, without a hat."""
    h, coat = ((140, '#8a5a3c'), (118, '#5b6f8f'), (92, '#6f8a4d'))[k]
    return person(('edmund', dict(h=h, coat=coat, hair='#b5702f')), x, y, s, look, arm)


if __name__ == '__main__':
    # ---- 1: no bread
    b = ['<rect width="800" height="440" fill="#cfe3ea"/>', f'<circle cx="92" cy="74" r="34" fill="{GOLD}"/>'] + [f'<path d="M92 26 V8" stroke="{GOLD}" stroke-width="5" stroke-linecap="round" transform="rotate({i*30} 92 74)"/>' for i in range(12)]
    b += ['<path d="M0 372 V250 L60 212 L120 250 V270 L190 222 L262 270 V372 Z" fill="#b9c4bd"/>', '<rect y="368" width="800" height="72" fill="#b5aa98"/>', '<path d="M0 396 H800" stroke="#a09583" stroke-width="2"/>']
    b += [f'<rect x="500" y="66" width="260" height="304" fill="#e9d6b4" stroke="{INK}" stroke-width="2"/><path d="M480 70 L630 6 L780 70 Z" fill="#a5553c" stroke="{INK}" stroke-width="2"/>']
    b += [f'<rect x="586" y="92" width="92" height="96" fill="#3a2c20" stroke="{INK}" stroke-width="3"/><path d="M586 92 l-34 8 v88 l34 0 Z M678 92 l34 8 v88 l-34 0 Z" fill="#4d7c5a" stroke="{INK}" stroke-width="1.6"/>']
    b += [f'<path d="M600 188 C602 160 662 160 664 188 Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/><circle cx="632" cy="148" r="20" fill="{SKIN}"/><path d="M611 143 C612 116 646 108 676 128 L686 154 C668 140 660 138 653 143 Z" fill="#b9cfe0" stroke="{INK}" stroke-width="1.6"/><path d="M611 143 H653" stroke="#fff" stroke-width="6" stroke-linecap="round"/><circle cx="687" cy="157" r="5.5" fill="#fff" stroke="{INK}"/>']
    b += [f'<path d="M617 152 h8 M633 152 h8" stroke="{INK}" stroke-width="2" stroke-linecap="round"/><path d="M622 162 q5 -4 10 0" fill="none" stroke="{INK}" stroke-width="1.6"/>']
    b += [f'<path d="M560 214 H704 L720 250 H544 Z" fill="#f3ecd9" stroke="{INK}" stroke-width="1.6"/>'] + [f'<path d="M{564+i*48:.0f} 214 h24 l{-2+i*2} 36 h-26 Z" fill="#c2714f"/>' for i in range(3)]
    b += [f'<rect x="654" y="262" width="60" height="108" fill="#7a5a3a" stroke="{INK}" stroke-width="2"/><circle cx="664" cy="320" r="3.5" fill="{GOLD}"/><rect x="540" y="262" width="96" height="64" fill="#8a8f94" stroke="{INK}" stroke-width="2"/>'] + [f'<path d="M540 {272+i*11} H636" stroke="#6f757b" stroke-width="2"/>' for i in range(5)]
    b += [dallisk(452, 408, .98, 1), person('bernard', 372, 408, 1, 1, 30), person('clara', 300, 408, 1, 1, 20), person('nell', 232, 408, 1, 1, 30), person('oliver', 100, 412, 1, 1, 20), person('alice', 160, 412, 1, 1, 30), pilot(536, 412, .98, 1, 70)]
    save('4-bakery.svg', 800, 440, b, 'The sun is high. Seven people stand in a queue before a bakery with closed shutters. The baker looks out of the window above the door in a nightcap, with his eyes nearly shut')

    # ---- 2: the lists and the piles
    b = ['<rect width="800" height="480" fill="#fffdf7"/>', line(24, 268, 776, 268, '#a89878', 1.5)]
    for i, (listed, found) in enumerate(((128, 128), (128, 127), (128, 126))):
        x = 150+i*250
        b += [f'<circle cx="{x-62}" cy="38" r="15" fill="none" stroke="{BROTHER[i]}" stroke-width="5"/><path d="M{x-73} 49 L{x-51} 27" stroke="{BROTHER[i]}" stroke-width="5"/>', f'<rect x="{x-36}" y="10" width="104" height="56" fill="#f3ecd9" stroke="{INK}" stroke-width="1.6"/>', text(x+16, 51, listed, 38)]
        b += [f'<rect x="{x-60+k*1.5}" y="{160-k*7}" width="120" height="26" rx="3" fill="#fffdf7" stroke="#8d7a58" stroke-width="1.4"/>' for k in range(10)] + [f'<path d="M{x} 97 V186" stroke="{HEMP}" stroke-width="5"/>']
        b += [text(x, 244, found, 46, INK if i == 0 else RED)]
    for i, (who, two) in enumerate(((2, (0, 1)), (1, (0, 2)), (0, (1, 2)))):
        x = 150+i*250
        b += [ticket(x, 314, [who]*7, 1.35, '#ffe58a')]
        b += [f'<circle cx="{x-26+52*j}" cy="364" r="13" fill="none" stroke="{BROTHER[w]}" stroke-width="4.5"/><path d="M{x-35+52*j} 373 L{x-17+52*j} 355" stroke="{BROTHER[w]}" stroke-width="4.5"/>' for j, w in enumerate(two)]
    b += [text(400, 450, '2187 \u2212 384 + 3 = 1806', 44)]
    save('4-piles.svg', 800, 480, b, 'Three lists say 128, 128 and 128, but the piles below them hold 128, 127 and 126 tickets. Below are three yellow tickets with seven dots of one colour, and each belongs to two lists. At the bottom: 2187 minus 384 plus 3 is 1806')

    # ---- 3: the first row is full
    b = ['<rect width="800" height="460" fill="#dfe6e4"/>', '<rect y="410" width="800" height="50" fill="#b8966a"/>', f'<rect x="196" y="28" width="396" height="384" fill="{WOOD}" stroke="{FRAME}" stroke-width="3"/>']
    b += [chest(204, 34, 118, 84, lambda i, x, y: text(x, y+10, NUMBER[i], 36 if i != 2 else 40, INK if i != 2 else RED) if i in NUMBER else '', gap=6, dark=(6, 8, 9, 11))]
    b += [f'<rect x="458" y="40" width="118" height="84" rx="3" fill="none" stroke="{GOLD}" stroke-width="6"/>']
    b += [fendrisk(664, 430, 1.35, -1, 62), person('alice', 120, 432, 1.25, 1, 60), person('oliver', 56, 436, 1.2, 1, 20)]
    save('4-drawer.svg', 800, 460, b, 'A cabinet with four rows of three drawers. The first row now has the numbers 216, 120 and 1806, and four other drawers are still dark. Fendrisk points at the new drawer, Alice and Oliver look on')

    # ---- the play, before it starts
    b = ['<rect width="420" height="230" fill="#fffdf7"/>']
    for t in range(27):
        who = (t//9, t//3 % 3, t % 3)
        x, y = 42+(t % 9)*42, 34+(t//9)*56
        missing = [k for k in range(3) if k not in who]
        b += [f'<rect x="{x-19}" y="{y-20}" width="38" height="44" rx="4" fill="{"#ffe58a" if len(missing) > 1 else "#ddd6c8" if missing else "#fffdf7"}" stroke="#8d7a58" stroke-width="1.4"/>'] + [f'<circle cx="{x}" cy="{y-11+13*j}" r="5" fill="{BROTHER[w]}"/>' for j, w in enumerate(who)]
    b += [text(210, 216, '27 \u2212 3 \u00b7 8 + 3 = 6', 30)]
    save('play-still.svg', 420, 230, b, 'The twenty-seven tickets for three letters and three brothers. Three tickets with one colour are yellow, eighteen with two colours are grey, and six with all three colours are white')
