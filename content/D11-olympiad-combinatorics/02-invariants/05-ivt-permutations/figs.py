"""The pictures of D11 2.5. The box, the walk of the hole and the queue are the ones of sums.py."""
from kit import BLUE, GOLD, GREEN, INK, RED, SKIN, SOFT, arrow, cat, line, person, save, text
from sums import BOX, PLAY, QUEUE, WALK

DARK, LIGHT, WOOD = '#5a3a22', '#ecd6ab', '#d9b27a'


def tiles(x, y, u, w, s, mark=(), seen=False):
    """A flat box of width w; the hole shows the chequered bottom. mark: tiles with a red edge."""
    h = len(s)//w
    g = f'<rect x="{x-9}" y="{y-9}" width="{w*u+18}" height="{h*u+18}" rx="6" fill="#8a5a2b" stroke="{INK}" stroke-width="2.4"/>'
    for i, n in enumerate(s):
        r, c = divmod(i, w); a, b = x+c*u, y+r*u
        if n == len(s): g += f'<rect x="{a}" y="{b}" width="{u}" height="{u}" fill="{DARK if (r+c+w+h) % 2 == 0 else LIGHT}"/>'; continue
        g += f'<rect x="{a+1.5}" y="{b+1.5}" width="{u-3}" height="{u-3}" rx="4" fill="{WOOD}" stroke="{RED if n in mark else "#6b4526"}" stroke-width="{4 if n in mark else 1.6}"/>'+text(a+u/2, b+u*.67, n, round(u*.46), INK)
    return g


def lamp(x, y, s=1.0):
    """The best lamp of Edmund: two chains and panes of many colours; (x, y) is the middle of its top."""
    cols = ('#c0392b', '#e9c03a', '#4f8f6b', '#4f7f9b', '#8c5a78')
    g = f'<path d="M-34 -60 L-20 4 M34 -60 L20 4" stroke="{INK}" stroke-width="2.4"/><circle cy="62" r="13" fill="#ffe79a" stroke="{GOLD}"/>'
    g += ''.join(f'<path d="M{-20+8*i} 4 H{-12+8*i} L{-33+22*i} 60 H{-55+22*i} Z" fill="{c}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>' for i, c in enumerate(cols))
    g += f'<path d="M-55 60 H55" stroke="{INK}" stroke-width="4"/>'+''.join(f'<path d="M{-50+20*i} 62 v9" stroke="{GOLD}" stroke-width="3" stroke-linecap="round"/>' for i in range(6))
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def head(x, y, who, s=1.0):
    """A face for the queue: the fat man, one of three others, or the small son."""
    c, r, hat = {5: ('#5f8f6b', 21, '<path d="M-22 -10 H22 M-13 -11 V-26 H13 V-11" fill="#3b3a36" stroke="#3b3a36" stroke-width="4" stroke-linejoin="round"/>'), 1: (RED, 13, f'<path d="M-13 -5 A13 13 0 0 1 13 -5 H20" fill="{RED}" stroke="{INK}" stroke-width="1.6"/>')}.get(who, ('#8b9096', 15, {2: '<path d="M-15 -4 C-16 -22 16 -22 15 -4 L19 12 M-15 -4 L-19 12" fill="none" stroke="#7a5230" stroke-width="6"/>', 3: '<path d="M-15 -6 H15 L8 -17 H-8 Z" fill="#35506e"/>', 4: '<circle cy="-18" r="7" fill="#b9b4a6"/><path d="M-15 -4 C-14 -18 14 -18 15 -4 Z" fill="#b9b4a6"/>'}.get(who, '')))
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M{-r-6} {r+22} C{-r-6} {r} {r+6} {r} {r+6} {r+22} Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/><circle r="{r}" fill="{SKIN}" stroke="{INK}" stroke-width="1.4"/>{hat}<circle cx="-5" cy="1" r="1.8" fill="{INK}"/><circle cx="5" cy="1" r="1.8" fill="{INK}"/><path d="M-4 {r*.5:.1f} q4 3 8 0" fill="none" stroke="{INK}" stroke-width="1.5" stroke-linecap="round"/></g>'


def room(h, floor):
    return [f'<rect width="800" height="{h}" fill="#efdcb8"/><path d="M0 {floor} H800 V{h} H0 Z" fill="#9a7450"/>', *(line(0, y, 800, y, '#7d5c3e', 1.8) for y in range(floor+24, h, 32))]


if __name__ == '__main__':
    # ---- 1: the flat box and the best lamp
    b = [*room(470, 346), '<path d="M24 34 H150 V212 H24 Z" fill="#22304d" stroke="#8a5a2b" stroke-width="8"/><path d="M24 156 H150 V212 H24 Z" fill="#2f4f6e"/><path d="M87 34 V212 M24 122 H150" stroke="#8a5a2b" stroke-width="5"/><circle cx="120" cy="70" r="11" fill="#f7e9b8"/>', lamp(400, 34, 1.15)]
    b += ['<path d="M252 330 H548 L572 352 H228 Z" fill="#b98a55" stroke="#6b4526" stroke-width="2"/><path d="M252 352 V446 M548 352 V446" stroke="#6b4526" stroke-width="12"/>', tiles(316, 144, 44, 4, BOX, (14, 15))]
    b += [person('edmund', 636, 446, 1.5, -1, -44), person('oliver', 214, 450, 1.42, 1, -12), person('alice', 118, 450, 1.4, 1, 40), person('abel', 738, 440, 1.24, -1, 60), cat(42, 452, 1.0)]
    save('5-box.svg', 800, 470, b, 'A flat box stands on a table under a large lamp with panes of five colours. In the box are the tiles 1 to 13 in order, then 15 and 14, and in the last corner is a dark hole. Edmund stands beside it, Oliver and Alice look on from the left and the professor from the right')

    # ---- 2: the walk of the hole on the chequered bottom
    b, u = ['<rect width="780" height="372" fill="#fbf4e4"/>', tiles(40, 42, 72, 4, BOX, (14, 15))], 72
    ox = 446
    b += [f'<rect x="{ox-9}" y="33" width="{4*u+18}" height="{4*u+18}" rx="6" fill="#8a5a2b" stroke="{INK}" stroke-width="2.4"/>', *(f'<rect x="{ox+c*u}" y="{42+r*u}" width="{u}" height="{u}" fill="{DARK if (r+c) % 2 == 0 else LIGHT}"/>' for r in range(4) for c in range(4))]
    mid = lambda p, k=0: (ox+p[1]*u+u/2, 42+p[0]*u+u/2+k)  # noqa: E731
    pts = [mid(p, -5 if i <= 1 else 15 if i >= 9 else 0) for i, p in enumerate(WALK)]
    b += [arrow(*p, *q, '#f0b429', 5, 13) for p, q in zip(pts, pts[1:], strict=False)]
    b += [f'<circle cx="{x}" cy="{y}" r="5" fill="#f0b429"/>' for x, y in pts]
    b += [text(ox+WALK[i][1]*u+15, 42+WALK[i][0]*u+22, i, 18, '#fff' if sum(WALK[i]) % 2 == 0 else INK) for i in range(1, 9)]
    b += [text(ox+3*u+15, 42+3*u+22, 0, 18, '#fff'), text(ox+4*u-15, 42+4*u-6, 10, 18, '#fff')]
    save('5-hole.svg', 780, 372, b, 'On the left is the box with 14 and 15 exchanged. On the right is its bottom without the tiles, chequered dark and light like a chessboard. Yellow arrows show a walk of the hole from the last corner and back to it in ten steps. The steps with even numbers end on dark squares, and those with odd numbers on light ones')

    # ---- 3: the queue, one exchange after the other
    b, dx, x0, y0, dy = ['<rect width="720" height="520" fill="#fbf4e4"/>'], 120, 122, 118, 40
    X = lambda i: x0+dx*i  # noqa: E731
    look = {5: (GREEN, 8, ''), 1: (RED, 6, ' stroke-dasharray="12 7"')}
    for who in (2, 3, 4, 5, 1):
        c, w, extra = look.get(who, ('#a9a498', 3.4, ''))
        d = f'M{X(QUEUE[0].index(who))} {y0-28} V{y0}'
        for k, (p, q) in enumerate(zip(QUEUE, QUEUE[1:], strict=False)):
            i, j = p.index(who), q.index(who); ya, yb = y0+dy*k, y0+dy*(k+1)
            d += f' C{X(i)} {ya+dy/2} {X(j)} {ya+dy/2} {X(j)} {yb}' if i != j else f' V{yb}'
        b += [f'<path d="{d} v24" fill="none" stroke="{c}" stroke-width="{w}"{extra}/>']
    for k, (p, q) in enumerate(zip(QUEUE, QUEUE[1:], strict=False)):
        i = next(i for i in range(5) if p[i] != q[i])
        b += [f'<circle cx="{X(i)+dx/2}" cy="{y0+dy*k+dy/2}" r="9" fill="none" stroke="{INK}" stroke-width="2.4"/>', text(676, y0+dy*k+dy/2+8, k+1, 22, GREEN if k < 4 else RED), line(X(i)+dx/2+13, y0+dy*k+dy/2, 656, y0+dy*k+dy/2, SOFT, 1.4, 'stroke-dasharray="2 5"')]
    for row, y in ((QUEUE[0], 42), (QUEUE[-1], 464)): b += [head(X(i), y, who, 1.05) for i, who in enumerate(row)]
    save('5-queue.svg', 720, 520, b, 'Five people in a queue above, and the same five below. The fat man with the hat was first and is last, and his small son was last and is first. Lines show how they went. The line of the father crosses four others, and then the line of the son crosses three. There are seven crossings')

    # ---- 4: Edmund on his scales
    b = [*room(430, 310), lamp(404, 40, 1.2)]
    b += [f'<path d="M150 398 H650 L632 372 H168 Z" fill="#8a5a2b" stroke="{INK}" stroke-width="2"/><rect x="520" y="138" width="22" height="236" fill="#b08a3a" stroke="{INK}" stroke-width="2"/><circle cx="531" cy="122" r="50" fill="#fffdf4" stroke="#b08a3a" stroke-width="9"/>', *(f'<path d="M531 80 v8" stroke="{INK}" stroke-width="2.4" transform="rotate({30*i} 531 122)"/>' for i in range(12)), line(531, 122, 505, 148, RED, 5), f'<circle cx="531" cy="122" r="6" fill="{INK}"/>', '<ellipse cx="372" cy="352" rx="150" ry="16" fill="#cfa84e" stroke="#7d6321" stroke-width="3"/><path d="M372 352 V376" stroke="#7d6321" stroke-width="14"/>']
    b += [person('edmund', 372, 350, 1.36, 1, -14), person('alice', 238, 418, 1.36, 1, 34), person('oliver', 120, 420, 1.4, 1, -10), person('abel', 690, 414, 1.24, -1, 20)]
    save('5-scales.svg', 800, 430, b, 'Edmund stands with drooping arms on the plate of his large scales, below the lamp with the coloured panes. The needle points down to the left. Alice holds out her hand to him, and Oliver and the professor stand beside them')

    # ---- the still picture of the play
    b = ['<rect x="4" y="4" width="410" height="284" rx="8" fill="#e3c9a4" stroke="#6b4526" stroke-width="3"/>', tiles(74, 40, 90, 3, PLAY[0][0]), text(110, 268, 4, 26, INK), text(209, 268, '+', 26, INK), text(308, 268, 0, 26, BLUE)]
    save('play-still.svg', 418, 292, b, 'A small box with five tiles. Above are 1, 3 and 5, below are 4 and 2 and the hole. Below the box stands 4 + 0')
