"""The pictures of F1 5.3: the hall, Euclid between flour and brush, and the two orders of the rule on the wall."""
from kit import GOLD, INK, PAPER, RED, arrow, cat, person, save, text

RAIL, WALL, FLOOR = '#8a5a33', '#e9dcc3', '#b08a5b'


def seat(x, y, s=1.0, c='#a4413a'):
    """A seat from behind; (x, y) is the middle of its base. It is 26 wide."""
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.3f})"><path d="M-12 0 V-22 Q-12 -32 0 -32 Q12 -32 12 -22 V0 Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/><rect x="-4" y="-21" width="8" height="5" fill="{GOLD}" stroke="{INK}" stroke-width=".7"/></g>'


def tray(x, y, w=120): return f'<path d="M{x-w/2} {y-16} L{x-w/2+10} {y} H{x+w/2-10} L{x+w/2} {y-16} Z" fill="{RAIL}" stroke="{INK}" stroke-width="2"/><path d="M{x-w/2+4} {y-16} q12 -16 28 -9 q14 -14 30 -3 q16 -12 28 2 q14 -4 {w-94} 10 Z" fill="#fffdf4" stroke="{INK}" stroke-width="1.4"/>'


def brush(x, y, r=34):
    g = f'<path d="M{x} {y} V{y-r*2-34}" stroke="{INK}" stroke-width="5"/><path d="M{x-24} {y} H{x+24}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/><g transform="translate({x} {y-r-24})">'
    g += ''.join(f'<path d="M0 {-r*.45:.1f} V{-r}" stroke="#6b4a22" stroke-width="4" transform="rotate({a})"/>' for a in range(0, 360, 12))
    return g+f'<circle r="{r*.52:.1f}" fill="{RAIL}" stroke="{INK}" stroke-width="2"/><circle r="4" fill="{INK}"/></g>'


if __name__ == '__main__':
    # ---- 1: the hall, seen from the back
    b = ['<rect width="760" height="430" fill="#4a3038"/><path d="M0 0 H760 V96 H0 Z" fill="#7d2f33"/>']
    b += [f'<path d="M{x} 0 Q{x+12} 50 {x} 96" stroke="#5f2328" stroke-width="5" fill="none"/>' for x in range(20, 760, 40)]
    b += [f'<rect y="94" width="760" height="14" fill="{FLOOR}" stroke="{INK}" stroke-width="1.6"/>', '<path d="M360 108 H400 L436 430 H324 Z" fill="#a9524a"/>']
    for i, L in enumerate('ABCDEF'):
        s = .82+.13*i; y = 152+[0, 42, 90, 143, 202, 268][i]; gap = 24+8.5*i
        for k in range(1, 13):
            for side in (-1, 1):
                x = 380+side*(gap+(k-.5)*26*s)
                if -20 < x < 780: b.append(seat(x, y, s, '#d9a441' if (L, side, k) == ('C', 1, 5) else '#a4413a'))
        if L == 'C': b.append(cat(380+(gap+4.5*26*s), y-28*s, .62, '#17171a', -1))
        if L == 'D': b += [person('oliver', 362, 330, 1.0, 1, 30), person('alice', 400, 336, 1.0, 1, 40), f'<path d="M430 246 h14 l4 20 h-22 Z" fill="#ffe9a8" stroke="{INK}" stroke-width="1.8"/><path d="M432 246 q5 -11 10 0" fill="none" stroke="{INK}" stroke-width="1.8"/>']
    b += [f'<rect x="596" y="16" width="128" height="62" rx="5" fill="{GOLD}" stroke="{INK}" stroke-width="2.4"/>', text(660, 59, 'C 5', 36), f'<path d="M640 78 Q600 150 566 186" fill="none" stroke="{GOLD}" stroke-width="3" stroke-dasharray="7 5"/>']
    save('1-hall.svg', 760, 430, b, 'The hall of the opera from behind, with rows of red seats on both sides of the aisle. The cat sits on the fifth seat to the right in the third row. Oliver and Alice stand in the aisle with a lantern. A brass plate says C 5')

    # ---- 2: Euclid, twice
    b = [f'<rect width="760" height="420" fill="{WALL}"/><rect y="196" width="760" height="14" fill="{RAIL}" stroke="{INK}" stroke-width="1.6"/><rect y="406" width="760" height="14" fill="{RAIL}" stroke="{INK}" stroke-width="1.6"/>']
    for y, first in ((196, brush), (406, tray)):
        a, z = (brush, tray) if first is brush else (tray, brush)
        b += [cat(70, y, 1.5, '#17171a'), a(270, y), z(470, y), arrow(122, y-40, 196, y-40, INK, 4, 15), arrow(326, y-40, 396, y-40, INK, 4, 15), arrow(546, y-40, 612, y-40, INK, 4, 15)]
        if z is tray: b += [f'<g stroke="{INK}" stroke-width="1.6">{cat(680, y, 1.5, "#fffdf4")}</g><circle cx="689" cy="{y-66}" r="2.8" fill="#3f8a4a"/>']+[f'<circle cx="{x}" cy="{y-v}" r="2.4" fill="#fffdf4" stroke="#b9ae93"/>' for x, v in ((640, 20), (650, 70), (722, 60), (728, 24), (704, 108), (660, 104))]
        else: b += [cat(680, y, 1.5, '#17171a'), f'<path d="M683 {y-80} V{y-60} M680 {y-50} V{y-6}" stroke="#8a8d92" stroke-width="2.2"/>']
    save('2-euclid.svg', 760, 420, b, 'Above, the black cat runs first under the round brush and then through the tray of flour, and comes out white. Below, it runs first through the flour and then under the brush, and comes out black with a parting')

    # ---- 3: the two orders
    b = [f'<rect width="760" height="380" fill="{WALL}"/>']
    ops = {'d': ('\u00d72', lambda k: 2*k), 'm': ('\u22121', lambda k: k-1)}
    for x, order in ((14, 'dm'), (388, 'md')):
        b.append(f'<rect x="{x}" y="14" width="358" height="352" rx="8" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>')
        b.append(seat(x+56, 74, 1.5))
        for j, o in enumerate(order): b += [f'<rect x="{x+100+j*98}" y="32" width="64" height="46" rx="8" fill="{"#f3d9a0" if o == "d" else "#cfe0d6"}" stroke="{INK}" stroke-width="2"/>', text(x+132+j*98, 63, ops[o][0], 26)]
        b.append(f'<rect x="{x+280}" y="38" width="60" height="9" rx="3" fill="{RAIL}" stroke="{INK}" stroke-width="1.4"/><path d="M{x+306} 48 v10 q0 12 10 12 q10 0 9 -10" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
        for i, k in enumerate((1, 2, 6, 11)):
            y = 126+i*62; v = [k]
            for o in order: v.append(ops[o][1](v[-1]))
            good = v[-1] == 2*k-1
            for j, n in enumerate(v):
                cx = x+56+j*(128 if j < 2 else 127)
                b.append(text(cx, y+9, n, 27, INK if j < 2 or good else RED))
                if j < 2: b.append(arrow(cx+26, y, cx+100, y, INK, 2.6, 11))
            if v[-1] == 0: b.append(f'<path d="M{x+288} {y+16} L{x+334} {y-16}" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>')
    save('3-orders.svg', 760, 380, b, 'Two tables. On the left the seats 1, 2, 6 and 11 are first doubled and then made one less, and this gives the hooks 1, 3, 11 and 21. On the right they are first made one less and then doubled, and this gives 0, 2, 10 and 20. The 0 is crossed out')

    # ---- the play, standing still
    b = [f'<rect width="420" height="236" fill="{WALL}"/><rect y="150" width="420" height="14" fill="{RAIL}" stroke="{INK}" stroke-width="1.6"/>']
    for x, t, c in ((128, '\u22121', '#cfe0d6'), (268, '\u00d72', '#f3d9a0')): b += [f'<rect x="{x-38}" y="84" width="76" height="66" rx="9" fill="{c}" stroke="{INK}" stroke-width="2.2"/><path d="M{x-12} 84 V68 H{x+12} V84" fill="{RAIL}" stroke="{INK}" stroke-width="2"/>', text(x, 128, t, 30)]
    for x, n in ((44, 6), (198, 5), (344, 10)): b += [f'<circle cx="{x}" cy="129" r="21" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>', text(x, 137, n, 24)]
    b += [f'<path d="M376 60 V150" stroke="{INK}" stroke-width="3"/><path d="M376 32 h36 v34 h-36 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>', text(394, 57, 11, 22, RED)]
    save('play-still.svg', 420, 236, b, 'The number 6 runs through two machines, first one less and then times two, and comes out as 10. On a flag stands the wish, 11')
