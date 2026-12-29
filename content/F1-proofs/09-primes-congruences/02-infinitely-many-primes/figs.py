"""The pictures of F1 9.2: the last two houses, the steps that meet at 30, the way round, the still of the play."""
from kit import GOLD, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text

HUE = {2: '#b5483a', 3: '#2f6fb0', 5: '#3f7d4c', 7: '#c98f3a', 11: '#6b5b8c', 13: '#2f7f86', 59: '#3b6fc4', 509: '#4c8f3a'}


def stamp(x, y, n, s=1.0, c=None, turn=0):
    """A stamp with a jagged edge, its middle at (x, y)."""
    w, h = 34, 42
    dots = ''.join(f'<circle cx="{-w/2+i*w/6:.1f}" cy="{e*h/2}" r="2" fill="#d8cdb6"/>' for i in range(7) for e in (-1, 1))+''.join(f'<circle cx="{e*w/2}" cy="{-h/2+i*h/7:.1f}" r="2" fill="#d8cdb6"/>' for i in range(1, 7) for e in (-1, 1))
    size = 20 if len(str(n)) < 3 else 15 if len(str(n)) < 4 else 10
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({s})"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" fill="{PAPER}" stroke="{INK}" stroke-width="1"/>{dots}<rect x="{-w/2+5}" y="{-h/2+5}" width="{w-10}" height="{h-10}" fill="{c or HUE.get(n, "#777")}"/>{text(0, 7 if size > 12 else 4, str(n), size, PAPER)}</g>'


def house(x, y, w, h, c, roof, n, smoke=False):
    g = f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="2"/><path d="M{x-14} {y-h} L{x+w/2} {y-h-62} L{x+w+14} {y-h} Z" fill="{roof}" stroke="{INK}" stroke-width="2"/>'
    g += f'<rect x="{x+w/2-22}" y="{y-84}" width="44" height="84" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><circle cx="{x+w/2+13}" cy="{y-40}" r="3" fill="{GOLD}"/><rect x="{x+w/2-38}" y="{y-116}" width="76" height="26" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>'+text(x+w/2, y-96, str(n), 21, INK)
    if smoke: g = f'<path d="M{x+w-34} {y-h-70} q-14 -14 0 -28 q14 -14 0 -30" fill="none" stroke="#8d9196" stroke-width="5" stroke-linecap="round" opacity=".6"/><rect x="{x+w-44}" y="{y-h-64}" width="20" height="40" fill="#8a4a3a" stroke="{INK}" stroke-width="1.8"/>'+g
    return g


def album(x, y, vals, s=1.0):
    n = len(vals); g = '<path d="M-92 -52 Q-46 -62 0 -50 Q46 -62 92 -52 V52 Q46 42 0 54 Q-46 42 -92 52 Z" fill="#7a4a2f" stroke="'+INK+'" stroke-width="2"/><path d="M-84 -48 Q-44 -56 0 -45 Q44 -56 84 -48 V44 Q44 36 0 47 Q-44 36 -84 44 Z" fill="'+PAPER+'" stroke="'+INK+f'" stroke-width="1.2"/>{line(0, -45, 0, 47, INK, 1.2)}'
    per = 4 if n > 6 else 3
    for i, v in enumerate(vals):
        side, k = divmod(i, per); g += stamp(-84+side*88+(80/per)*(k+.5), -2, v, .62 if per == 3 else .5)
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


if __name__ == '__main__':
    # ---- 1: the last street
    b = ['<rect width="760" height="430" fill="#cfdbe3"/><path d="M0 300 Q200 262 400 292 T760 280 V430 H0 Z" fill="#eef1ee"/><path d="M330 430 L364 288 H396 L430 430 Z" fill="#c9bda6" stroke="'+INK+'" stroke-width="1.4"/>']
    b += [house(60, 330, 170, 130, '#e3d3a8', '#8a4a3a', 30030), house(530, 330, 150, 112, '#c9b9a0', '#5b7a4a', 30031, True)]
    b += [f'<rect x="28" y="346" width="262" height="74" rx="3" fill="{PAPER}" stroke="{INK}" stroke-width="2"/><rect x="22" y="340" width="274" height="86" rx="3" fill="none" stroke="{GOLD}" stroke-width="6"/>']+[stamp(52+i*42.5, 383, p, 1.0) for i, p in enumerate((2, 3, 5, 7, 11, 13))]
    b += [f'<rect x="486" y="346" width="236" height="74" rx="3" fill="{PAPER}" stroke="{INK}" stroke-width="2"/><rect x="498" y="358" width="34" height="42" fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="4 4"/>', text(515, 387, '?', 26, RED), line(570, 376, 700, 376, '#8d9196', 2), line(570, 394, 668, 394, '#8d9196', 2)]
    b += [person(('bernard', dict(h=124, coat='#7a2f3a', hair='#b9b4aa')), 272, 330, 1.0, 1, 40), person(('clara', dict(h=96, coat='#5b6f8a', hair='#d8d4cb')), 500, 332, 1.0, -1, 50), person('oliver', 372, 392, .95, 1), cat(404, 412, .8, 1)]
    save('1-doors.svg', 760, 430, b, 'The end of a street in the snow. On the left the house 30030 with a man at the door, and below it a framed envelope with the stamps 2, 3, 5, 7, 11 and 13. On the right a new small house 30031 with smoke from the chimney, an old woman, and an envelope whose place for a stamp is empty')

    # ---- 2: steps of 2, 3 and 5
    b = [f'<rect width="760" height="360" fill="{PAPER}"/>']
    P = lambda k: round(34+k*22.3, 1)
    b += [f'<rect x="{P(30)-9}" y="20" width="18" height="322" fill="{GOLD}" fill-opacity=".28"/>', f'<rect x="{P(31)-9}" y="20" width="18" height="322" fill="{RED}" fill-opacity=".14"/>']
    for y, st in ((104, 2), (206, 3), (308, 5)):
        c = HUE[st]; b.append(line(P(0)-10, y, P(31)+12, y, INK, 2.2))
        b += [line(P(k), y-5, P(k), y+5, INK, 1.4) for k in range(32)]
        b += [f'<path d="M{P(k)} {y-6} Q{(P(k)+P(k+st))/2:.1f} {y-16-st*13} {P(k+st)} {y-6}" fill="none" stroke="{c}" stroke-width="2.6"/>' for k in range(0, 30, st)]
        b += [f'<circle cx="{P(k)}" cy="{y}" r="4.6" fill="{c}"/>' for k in range(0, 31, st)]
        b += [stamp(P(0)+8, y-62, st, .82), text(P(30)-4, y+27, '30', 20, INK), text(P(31)+8, y+27, '31', 20, RED)]
    save('2-steps.svg', 760, 360, b, 'Three lines with the numbers 0 to 31. On them one goes in steps of 2, of 3 and of 5. All three arrive at 30, which is marked in yellow. Nobody arrives at 31, which is marked in red')

    # ---- 3: the way round
    b = [f'<rect width="760" height="430" fill="{PAPER}"/>']
    b += [album(190, 110, (2, 3, 5, 7, 11, 13), 1.5), album(190, 318, (2, 3, 5, 7, 11, 13, 59, 509), 1.5)]
    b += [arrow(344, 96, 420, 96, INK, 3)]
    b += [house(446, 176, 118, 96, '#e3d3a8', '#8a4a3a', 30030), house(614, 176, 110, 86, '#c9b9a0', '#5b7a4a', 30031, False), text(590, 196, '+ 1', 24, RED)]
    b += [arrow(670, 200, 670, 262, INK, 3), stamp(630, 318, 59, 1.7, None, -6), stamp(706, 322, 509, 1.7, None, 5), arrow(580, 288, 352, 288, INK, 3), person(('bernard', dict(h=104, coat='#4a5a7a', hair='#6b5a4a')), 470, 418, 1.0, 1, 30), cat(530, 412, .85, 1)]
    b += [f'<path d="M36 300 Q6 214 36 134" fill="none" stroke="{INK}" stroke-width="3"/><path d="M24 148 L38 128 L46 151" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>']
    save('3-round.svg', 760, 430, b, 'An album with the stamps 2, 3, 5, 7, 11 and 13. An arrow leads to the house 30030 and to the house 30031 beside it, one more. From there an arrow leads down to two new stamps, 59 and 509, and on to an album with eight stamps. From this album an arrow leads up again to the beginning')

    # ---- the still of the play
    b = ['<rect width="420" height="236" fill="#cfdbe3"/><path d="M0 176 Q110 158 220 172 T420 166 V236 H0 Z" fill="#eef1ee"/>']
    b += [f'<g transform="translate(20 -10) scale(.62)">{house(20, 316, 170, 130, "#e3d3a8", "#8a4a3a", 14)}{house(400, 316, 150, 112, "#c9b9a0", "#5b7a4a", 15, True)}</g>']
    b += [stamp(60, 211, 2, .9), stamp(104, 211, 7, .9), text(236, 150, '+ 1', 24, RED), stamp(300, 211, 3, .9), stamp(344, 211, 5, .9)]
    save('play-still.svg', 420, 236, b, 'House 14 with the stamps 2 and 7, and opposite, one more, house 15 with the new stamps 3 and 5')
