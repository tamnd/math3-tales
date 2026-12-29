"""The pictures of F1 8.5. The litres in the jugs come from sums.py."""
from kit import BLUE, GOLD, INK, PAPER, RED, SOFT, WOOD, cat, line, person, save, text
from sums import BIG, SMALL, WANT, WAY

NIGHT, ROCK, LIT, MOON, WATER, CLAY = '#2f3a55', '#8b8793', '#ffd36b', '#f6efcf', '#7fb2d6', '#b98a5e'
GRASS, SKY, STONES = '#b9c49a', '#e6ebee', ['#c9c5ba', '#bdb8ab', '#d2cec3', '#b4afa4']
MASON = ('clara', dict(coat='#8a8f96', hair='#c9c6bd', h=128))
JEXVER = ('oliver', dict(h=142, coat='#b7a98a', hair='#d8c48a'))


def stone(x, y, w, h, c='#c3bfb4', sw=1.4, turn=0):
    r = f' transform="rotate({turn} {x+w/2:.1f} {y+h/2:.1f})"' if turn else ''
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2.5" fill="{c}" stroke="{INK}" stroke-width="{sw}"{r}/>'


def gate(x, y, h):
    return ''.join(stone(x+d, y-24*(k+1), 26, 24, STONES[k % 4]) for d in (0, 66) for k in range(int(h/24)))+stone(x-8, y-h-15, 108, 15, '#a9a498')+''.join(line(x+29+a*8, y-h+8, x+29+a*8, y-3, WOOD, 4) for a in range(5))+line(x+27, y-h+34, x+65, y-h+34, WOOD, 4)+line(x+27, y-30, x+65, y-30, WOOD, 4)


def rock(x, y, w, h, c=ROCK): return f'<path d="M{x} {y} L{x+6} {y-h*.5} L{x+20} {y-h*.86} L{x+w*.5} {y-h} L{x+w} {y-h*.9} V{y} Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'


def jug(x, y, w, h, size, full, c=CLAY, marks=True, sw=2):
    """A jug cut open: its floor is at (x, y), it holds `size` litres and has `full` in it."""
    g = f'<path d="M{x+w/2-1} {y-h*.86} q{w*.36} 0 {w*.3} {h*.34} t-{w*.3} {h*.3}" fill="none" stroke="{c}" stroke-width="{max(4, w*.09):.1f}"/>'
    g += f'<path d="M{x-w/2} {y-h} L{x-w/2} {y-5} q0 5 5 5 H{x+w/2-5} q5 0 5 -5 V{y-h} Z" fill="#f7f1e6" stroke="none"/>'
    if full:
        t = h*full/size
        g += f'<path d="M{x-w/2} {y-t:.1f} V{y-5} q0 5 5 5 H{x+w/2-5} q5 0 5 -5 V{y-t:.1f} Z" fill="{WATER}"/>'
        if marks: g += ''.join(line(x-w/2+4, y-h*k/size, x+w/2-4, y-h*k/size, '#f7f1e6', 1.2, 'stroke-dasharray="3 3"') for k in range(1, full))
    return g+f'<path d="M{x-w/2-5} {y-h-3} L{x-w/2} {y-h+3} L{x-w/2} {y-5} q0 5 5 5 H{x+w/2-5} q5 0 5 -5 V{y-h}" fill="none" stroke="{c}" stroke-width="{sw+2.4}" stroke-linejoin="round" stroke-linecap="round"/>'


def closed(x, y, w, h, c):
    """A jug from outside."""
    return f'<path d="M{x+w*.4} {y-h*.8} q{w*.5} {h*.04} {w*.34} {h*.36} t-{w*.34} {h*.2}" fill="none" stroke="{INK}" stroke-width="{w*.14+2:.1f}"/><path d="M{x+w*.4} {y-h*.8} q{w*.5} {h*.04} {w*.34} {h*.36} t-{w*.34} {h*.2}" fill="none" stroke="{c}" stroke-width="{w*.14:.1f}"/><path d="M{x-w*.3} {y-h} H{x+w*.3} L{x+w*.27} {y-h*.8} Q{x+w*.62} {y-h*.5} {x+w*.36} {y} H{x-w*.36} Q{x-w*.62} {y-h*.5} {x-w*.27} {y-h*.8} Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'


def sack(x, y, w=54, h=36, c='#e4dcc6'): return f'<path d="M{x+4} {y} Q{x-6} {y-h*.5} {x+6} {y-h} Q{x+w*.5} {y-h-6} {x+w-6} {y-h} Q{x+w+6} {y-h*.5} {x+w-4} {y} Z" fill="{c}" stroke="{INK}" stroke-width="1.5"/>'+line(x+12, y-h+7, x+w-12, y-h+7, SOFT, 1.4)


# 1. the first tub
W, H, G = 760, 350, 222
b = [f'<rect width="{W}" height="{H}" fill="{SKY}"/><path d="M0 {G-40} Q220 {G-66} 440 {G-44} T760 {G-56} V{H} H0 Z" fill="#cdd6b6"/><rect y="{G}" width="{W}" height="{H-G}" fill="{GRASS}"/>']
xl, n, w = 34, 8, 41
b.append(gate(xl+n*w, G, 168)+rock(664, G, 100, 176))
for x0, m in ((xl, n), (xl+n*w+92, 5)):
    b.append(''.join(stone(x0+k*w, G-22, w, 22, STONES[k % 4]) for k in range(m)))
    drop = [0, 2, 5, 3, 7, 4, 1, 6]; turn = [1, -3, 5, -2, 6, -5, 2, -4]
    b.append(f'<rect x="{x0}" y="{G-29}" width="{m*w}" height="9" fill="#9d9c98"/>'+''.join(stone(x0+k*w+1, G-51+drop[k]*.8, w-2, 22, STONES[(k+2) % 4], 1.4, turn[k]) for k in range(m)))
    # the mortar that runs out of the joints
    for k in range(m*2):
        x = x0+10+k*w/2; d = 20+(k*37 % 29)
        b.append(f'<path d="M{x-5:.1f} {G-27} Q{x-3:.1f} {G-27+d*.6:.1f} {x-3:.1f} {G-27+d} a3.4 3.8 0 0 0 6.8 0 Q{x+4:.1f} {G-27+d*.5:.1f} {x+7:.1f} {G-27} Z" fill="#9d9c98"/>')
b.append(f'<ellipse cx="{xl+n*w/2}" cy="{G+7}" rx="{n*w/2-14}" ry="7" fill="#9d9c98" opacity=".75"/><ellipse cx="{xl+n*w+92+103}" cy="{G+7}" rx="88" ry="6" fill="#9d9c98" opacity=".75"/>')
b.append(f'<path d="M232 {G+72} H348 L336 {G+108} H244 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.8"/><ellipse cx="290" cy="{G+72}" rx="58" ry="9" fill="#a9a8a4" stroke="{INK}" stroke-width="1.6"/>')
b.append(person(MASON, 396, G+112, 1.05, -1, 18)+line(350, G+9, 334, G+3, INK, 3.4)+f'<path d="M336 {G+9} L308 {G+2} L333 {G-6} Z" fill="#c9ced3" stroke="{INK}" stroke-width="1.3"/>')
b.append(closed(196, G+112, 34, 46, CLAY)+closed(150, G+112, 28, 34, CLAY)+text(196, G+93, str(BIG), 17, PAPER)+text(150, G+99, str(SMALL), 15, PAPER))
b.append(person('alice', 62, G+112, 1.0, 1)+person('oliver', 106, G+114, 1.0, 1)+person(JEXVER, 508, G+112, 1.0, -1)+''.join(sack(556+r*22+k*46, G+112-r*25, 44, 26) for r, m in enumerate((4, 3, 1)) for k in range(m))+cat(690, G+57, .8, '#1f1e1c', -1))
save('1-tub.svg', W, H, b, 'The first new row of stones left and right of the gate has sunk and stands crooked; grey mortar runs out of all the joints down into the grass; Jorvane stands with a trowel at the tub, beside it stand two brown jugs with the numbers 3 and 5')

# 2. Oliver's six steps
W, H = 760, 430
b = [f'<rect width="{W}" height="{H}" fill="{PAPER}"/>']
for k, (s, t) in enumerate(WAY[1:]):
    x, y = 30+(k % 3)*244, 176+(k//3)*204
    last = k == len(WAY)-2
    b.append(f'<rect x="{x}" y="{y-150}" width="212" height="190" rx="10" fill="{"#fdf3d8" if last else "#fffdf8"}" stroke="{RED if last else SOFT}" stroke-width="{2.4 if last else 1.3}"/>'+text(x+18, y-124, str(k+1), 18, '#8a857a'))
    b.append(jug(x+62, y, 54, SMALL*23, SMALL, s)+jug(x+148, y, 54, BIG*23, BIG, t))
    b.append(text(x+62, y+28, str(s), 22, BLUE)+text(x+148, y+28, str(t), 22, RED if last else BLUE))
save('2-six-steps.svg', W, H, b, 'Six boxes, each with a small and a big jug. The litres in the small one and the big one: '+', '.join(f'{s} and {t}' for s, t in WAY[1:]))

# 3. the night
W, H, G = 760, 340, 214
GREYS = ['#8d8a8c', '#9a9698', '#a29ea0', '#94908f']
b = [f'<rect width="{W}" height="{H}" fill="{NIGHT}"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="1.7" fill="{MOON}"/>' for x, y in ((40, 40), (130, 74), (230, 28), (476, 30), (560, 70), (716, 110)))+f'<circle cx="650" cy="56" r="25" fill="{MOON}"/><rect y="{G}" width="{W}" height="{H-G}" fill="#46523f"/>']
b.append(''.join(stone(k*24-10*(r % 2), G-19*(r+1), 24, 19, GREYS[(r+k) % 4], 1) for r in range(8) for k in range(3))+rock(676, G, 90, 180, '#6d6577'))
for x0, m in ((74, 7), (482, 5)):
    ww = 38.6
    b.append(''.join(stone(x0+k*ww, G-19*(r+1), ww, 19, GREYS[(k+r*2) % 4], 1.1) for r in range(5) for k in range(m)))
b.append(f'<g opacity=".85">{gate(367, G, 168)}</g>')
b.append(sack(92, G+106, 74, 32, '#b9b3a4')+sack(168, G+106, 74, 32, '#aea898')+sack(94, G+76, 74, 32, '#aea898')+sack(170, G+76, 74, 32, '#b9b3a4'))
# Jexver lies on the sacks
b.append(f'<g transform="translate(240 {G+40}) rotate(-90)">{person(JEXVER, 0, 0, .95, 1)}</g>')
# his notebook lies over his eyes
b.append(f'<g transform="rotate(-8 122 {G+29})"><rect x="108" y="{G+15}" width="25" height="29" rx="2" fill="#8c4a3a" stroke="{INK}" stroke-width="1.4"/>'+line(113, G+15, 113, G+44, INK, 1.2)+f'<rect x="117" y="{G+21}" width="11" height="7" fill="#f4efe0"/></g>')
b.append(text(74, G+8, 'z', 15, MOON)+text(60, G-8, 'z', 20, MOON)+text(42, G-28, 'z', 26, MOON))
b.append(f'<circle cx="452" cy="{G+30}" r="100" fill="{LIT}" opacity=".15"/><rect x="444" y="{G+66}" width="16" height="24" rx="3" fill="{LIT}" stroke="{INK}" stroke-width="1.6"/>'+line(446, G+66, 452, G+58, INK, 1.6)+line(458, G+66, 452, G+58, INK, 1.6))
b.append(person('alice', 330, G+110, 1.0, 1)+person('oliver', 390, G+112, 1.0, 1)+person(MASON, 528, G+110, 1.05, -1, 20)+closed(476, G+46, 32, 42, CLAY)+cat(610, G+110, 1.0, '#1f1e1c', -1))
save('3-night.svg', W, H, b, 'Moonlight; five rows of stones, the foot row and four new ones, stand left and right of the gate; Jexver is asleep on four sacks of lime; Jorvane holds a brown jug beside the lamp with Alice and Oliver')

# the still of the play
W, H = 420, 260
b = [f'<rect width="{W}" height="{H}" fill="{PAPER}"/>'+jug(120, 210, 84, SMALL*30, SMALL, 2, marks=False)+jug(280, 210, 84, BIG*30, BIG, 5, marks=False)]
b.append(text(120, 242, str(SMALL), 24, INK)+text(280, 242, str(BIG), 24, INK)+text(372, 70, f'{WANT}?', 36, RED)+f'<path d="M236 48 Q190 14 142 96" fill="none" stroke="{GOLD}" stroke-width="4" stroke-linecap="round" stroke-dasharray="8 8"/><path d="M152 88 L140 102 L136 84" fill="none" stroke="{GOLD}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
save('play-still.svg', W, H, b, 'A small jug for 3 litres with 2 litres in it and a big jug for 5 litres that is full, and the question how one gets 4')
