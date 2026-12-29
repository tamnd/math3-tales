"""The pictures of D1 6.4: the path of four days, the tower of three discs, the doorstep and the hole."""
from kit import GOLD, INK, WOOD, cat, line, person, save, text

GREY, SLATE = '#d8d0bd', '#8f9ba6'
DAY = {1: GREY, 2: '#c4553b', 3: '#e0b13a', 4: '#5a7fb0', 5: '#6f9a58'}
GRASS, WALL, EARTH, SKY = '#b9cc9c', '#efe4cc', '#8a6a4a', '#e6f1f5'


def ruler(n):
    """The path after n days: yesterday, one new stone, yesterday again."""
    return [] if n == 0 else [*ruler(n-1), n, *ruler(n-1)]


def row(p, x, y, u, h, edge=1.6):
    return ''.join(f'<rect x="{x+i*u+1.2:.1f}" y="{y+1.2:.1f}" width="{u-2.4:.1f}" height="{h-2.4:.1f}" rx="{min(6, h/4):.1f}" fill="{DAY[k]}" stroke="{INK}" stroke-width="{edge}"/>' for i, k in enumerate(p))


def tower(pegs, x, y, s=1.0):
    """Three pegs with discs; each peg is a list of sizes from the bottom up. (x, y) is the middle of the board."""
    g = f'<rect x="-78" y="0" width="156" height="9" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>'
    for i, p in enumerate(pegs):
        px = (i-1)*50
        g += f'<path d="M{px} 0 V-58" stroke="{WOOD}" stroke-width="6" stroke-linecap="round"/>'
        for j, d in enumerate(p): g += f'<rect x="{px-6-d*5.6:.1f}" y="{-15-j*14}" width="{12+d*11.2:.1f}" height="14" rx="5" fill="{DAY[d]}" stroke="{INK}" stroke-width="1.6"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def moves(n, a=0, b=1, c=2):
    return [] if n == 0 else [*moves(n-1, a, c, b), (n, a, c), *moves(n-1, b, a, c)]


def rabbit(x, y, s=1.0, c='#8a6a4c', look=1):
    """A sitting rabbit; (x, y) is the middle of its base."""
    g = f'<path d="M3 -33 C-2 -54 4 -60 7 -57 C11 -50 10 -40 9 -32 Z M10 -32 C10 -52 17 -58 20 -54 C22 -46 17 -36 15 -30 Z" fill="{c}" stroke="{INK}" stroke-width="1.2"/><circle cx="-19" cy="-7" r="6.5" fill="#fff" stroke="{INK}" stroke-width="1"/>'
    g += f'<path d="M-17 0 C-24 -18 -10 -30 2 -25 C10 -18 13 -8 12 0 Z" fill="{c}" stroke="{INK}" stroke-width="1.2"/><circle cx="11" cy="-26" r="10.5" fill="{c}" stroke="{INK}" stroke-width="1.2"/><circle cx="14" cy="-28" r="1.8" fill="{INK}"/><circle cx="21" cy="-25" r="1.8" fill="#d98a8a"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look} {s})">{g}</g>'


def house(x, ground):
    """The back of the laundry with its door and the old doorstep to the left of the wall."""
    g = f'<rect x="{x}" y="20" width="{800-x}" height="{ground-20}" fill="{WALL}" stroke="{INK}" stroke-width="2"/><rect x="{x+26}" y="{ground-150}" width="76" height="150" fill="#5f86a8" stroke="{INK}" stroke-width="2"/><circle cx="{x+40}" cy="{ground-72}" r="4.5" fill="{GOLD}"/>'
    return g


if __name__ == '__main__':
    # ---- 1: four days
    U, H, b = 42, 40, ['<rect width="800" height="330" fill="#fffdf7"/>', f'<rect x="108" y="10" width="676" height="310" rx="12" fill="{GRASS}" opacity=".5"/>']
    for n in range(1, 5):
        y = 26+(n-1)*76
        p = ruler(n)
        b += [text(52, y+30, len(p), 32), row(p, 126, y, U, H)]
        if n > 1:
            m = len(p)//2
            for x0 in (126, 126+(m+1)*U): b += [f'<path d="M{x0+5} {y+H+5} v7 H{x0+m*U-5} v-7" fill="none" stroke="{INK}" stroke-width="1.8"/>']
    save('4-days.svg', 800, 330, b, 'Four rows of little square stones with 1, 3, 7 and 15 stones. In each row the row above it stands two times, and between the two lies one stone in a new colour')

    # ---- 2: three discs, seven moves
    pegs, b = [[3, 2, 1], [], []], ['<rect width="800" height="390" fill="#fffdf7"/>']
    spots = [(106+(k % 4)*196, 116+(k//4)*180) for k in range(8)]
    b += [tower(pegs, *spots[0], 1.12)]
    for k, (d, s, t) in enumerate(moves(3), 1):
        assert pegs[s].pop() == d and (not pegs[t] or pegs[t][-1] > d)
        pegs[t].append(d)
        x, y = spots[k]
        b += [tower(pegs, x, y, 1.12), row([d], x-20, y+20, 40, 38)]
    assert pegs == [[], [], [3, 2, 1]]
    save('4-tower.svg', 800, 390, b, 'Eight pictures of three pegs with three discs. At the start all of them stand on the left, and at the end all on the right. Under the seven moves lie stones in the colours grey, red, grey, yellow, grey, red, grey')

    # ---- 3: the doorstep on Thursday evening
    u, x0, g = 18.4, 22, 330
    b = [f'<rect width="800" height="420" fill="#e9d9c4"/><rect y="{g}" width="800" height="90" fill="{GRASS}"/>', house(614, g)]
    b += [f'<path d="M0 {g} C30 296 60 300 84 {g} Z" fill="#7f9a62"/>']
    b += [row(ruler(5), x0, 344, u, 34, 1.3), f'<path d="M{x0+31*u} 380 V350 Q{x0+31.5*u+6} 358 {x0+32*u+12} 350 V380 Z" fill="{SLATE}" stroke="{INK}" stroke-width="2.4"/>']
    b += [f'<path d="M96 {g} v-26 h26 v26 M124 {g} v-26 h26 v26 M96 {g-27} v-26 h54 v26 Z M96 {g-54} v-26 h54 v26 Z" fill="#c4553b" stroke="{INK}" stroke-width="1.8"/><path d="M96 {g} h54 v-26 h-54 Z" fill="#c4553b" stroke="{INK}" stroke-width="1.8"/>']
    b += [person(('edmund', dict(coat='#4a5560')), 210, 372, 1.2, 1, 6), person('oliver', 508, 340, 1.12, 1, 30), person('alice', 592, 372, 1.12, -1, 10), cat(404, 338, .85)]
    b += [text(x0+15.5*u, 408, '31', 26), text(x0+32*u+4, 408, '+ 1', 26)]
    save('4-step.svg', 800, 420, b, 'The yard in the evening. From the lane to the house lies a path of 31 small stones in five colours, with a green one in the middle. Before the door is an old grey step with a hollow, and Alice stands on it. Edmund walks along the path. A stack of red stones stands by the hedge')

    # ---- 4: the hole on Friday morning
    b = [f'<rect width="800" height="470" fill="{SKY}"/><rect y="210" width="800" height="260" fill="{EARTH}"/>', house(640, 210)]
    b += [f'<path d="M0 210 V196 C20 172 60 176 76 210 Z" fill="#7f9a62"/><rect y="204" width="66" height="14" fill="{GRASS}"/>']
    b += [f'<path d="M66 204 C80 214 74 250 92 262 C160 282 240 268 330 280 C420 290 500 268 566 276 C590 268 588 226 596 204 Z" fill="{SKY}"/>', '<path d="M66 204 q-4 18 5 26 M72 206 q4 14 10 18 M596 206 q-6 14 -12 16 M592 214 q-2 14 -8 20" stroke="#7f9a62" stroke-width="4" fill="none" stroke-linecap="round"/>']
    rooms = [(118, 330, 44, 28), (246, 344, 50, 30), (380, 336, 46, 28), (512, 340, 50, 30), (180, 426, 46, 27), (322, 430, 48, 27), (462, 430, 46, 27), (690, 420, 50, 28), (620, 338, 40, 26)]
    b += ['<path d="M118 330 L246 344 L380 336 L512 340 L620 338 L690 420 M118 330 L180 426 L322 430 L462 430 L512 340 M246 344 L322 430 M150 276 L118 330 M420 284 L380 336 M548 276 L512 340" stroke="#4f3a27" stroke-width="20" fill="none" stroke-linecap="round" stroke-linejoin="round"/>']
    b += [f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#4f3a27"/>' for x, y, rx, ry in rooms]
    fallen = [(104, 254, 20), (134, 264, -14), (166, 262, 35), (198, 268, 8), (232, 262, -30), (268, 270, 14), (300, 266, 60), (338, 274, -8), (372, 276, 22), (452, 278, -20), (486, 270, 40), (520, 268, 5), (554, 262, -28), (118, 344, 12), (258, 360, -18), (392, 350, 30), (500, 356, 10), (314, 444, -12), (478, 444, 24)]
    for (x, y, a), k in zip(fallen, (1, 2, 1, 3, 1, 1, 4, 2, 1, 5, 1, 2, 1, 1, 3, 1, 4, 1, 2), strict=True): b += [f'<rect x="{x-10}" y="{y-10}" width="20" height="20" rx="4" fill="{DAY[k]}" stroke="{INK}" stroke-width="1.5" transform="rotate({a} {x} {y})"/>']
    b += [rabbit(150, 344, .6, '#8a6a4c'), rabbit(232, 364, .6, '#b08a62', -1), rabbit(528, 362, .6, '#8a6a4c', -1), rabbit(180, 444, .6), rabbit(336, 448, .55, '#e6d3b5'), rabbit(676, 440, .62, '#8a6a4c'), rabbit(706, 440, .5, '#e6d3b5', -1), rabbit(616, 354, .55, '#b08a62'), rabbit(412, 281, .55, '#e6d3b5', -1)]
    b += [f'<path d="M596 214 V196 Q618 204 640 196 V214 Z" fill="{SLATE}" stroke="{INK}" stroke-width="2.4"/>']
    b += [person(('edmund', dict(coat='#4a5560')), 36, 206, 1.08, 1)]
    save('4-hole.svg', 800, 470, b, 'The yard cut open. Where the path was there is a long hole, and below it are passages and rooms with rabbits and fallen stones in five colours. Edmund stands at the left edge. On the right only the old grey doorstep is still in its place')

    # ---- the play, before it starts
    b = ['<rect width="420" height="180" fill="#fffdf7"/>', tower([[3, 2], [1], []], 210, 104, 1.4), row([1], 60, 132, 40, 36)]
    b += [f'<rect x="{62+i*42}" y="133" width="37" height="33" rx="6" fill="none" stroke="{INK}" stroke-width="1.5" stroke-dasharray="4 4"/>' for i in range(1, 7)]
    b += [line(40, 172, 380, 172, '#b8a988', 2)]
    save('play-still.svg', 420, 180, b, 'Three pegs. The two larger discs stand on the left peg and the smallest on the middle peg. Below lies one grey stone, and there is room for six more')
