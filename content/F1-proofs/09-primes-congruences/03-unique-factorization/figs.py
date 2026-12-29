"""The pictures of F1 9.3: door 1,260 taken apart twice, the two envelopes, the two letters to door 60, the still of the play."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text

HUE = {2: '#b5483a', 3: '#2f6fb0', 5: '#3f7d4c', 7: '#c98f3a'}
PINK = '#c9698a'


def stamp(x, y, n, s=1.0, c=None, turn=0):
    """A stamp with a jagged edge, its middle at (x, y)."""
    w, h = 34, 42
    dots = ''.join(f'<circle cx="{-w/2+i*w/6:.1f}" cy="{e*h/2}" r="2" fill="#d8cdb6"/>' for i in range(7) for e in (-1, 1))+''.join(f'<circle cx="{e*w/2}" cy="{-h/2+i*h/7:.1f}" r="2" fill="#d8cdb6"/>' for i in range(1, 7) for e in (-1, 1))
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({s})"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" fill="{PAPER}" stroke="{INK}" stroke-width="1"/>{dots}<rect x="{-w/2+5}" y="{-h/2+5}" width="{w-10}" height="{h-10}" fill="{c or HUE.get(n, "#777")}"/>{text(0, 7, str(n), 20, PAPER)}</g>'


def pink(x, y, n, s=1.0, turn=0):
    """A stamp from the even side, with the oval and the head of a gentleman."""
    return stamp(x, y, '', s, PINK, turn)+f'<g transform="translate({x} {y}) rotate({turn}) scale({s})"><ellipse cy="-5" rx="9" ry="9.5" fill="{PAPER}"/><circle cy="-7" r="4" fill="{INK}"/><path d="M-7 3 Q0 -6 7 3 Z" fill="{INK}"/><path d="M-5 -10 h10 M-3 -11 v-3 h6 v3" stroke="{INK}" stroke-width="2" fill="{INK}"/>{text(0, 15, str(n), 13, PAPER)}</g>'


def tree(b, x, y, n, dx, kids, c, dy=66):
    """A number at (x, y) and below it what it splits into. A leaf is a stamp."""
    if not kids: b.append(stamp(x, y+4, n, .95)); return
    for e, k in zip((-1, 1), kids, strict=True):
        b.append(line(x, y+12, x+e*dx, y+dy-18, c, 2.4)); tree(b, x+e*dx, y+dy, k[0], k[1], k[2], c, dy)
    w = 16+9*len(str(n)); b += [f'<rect x="{x-w}" y="{y-18}" width="{2*w}" height="34" rx="9" fill="{PAPER}" stroke="{c}" stroke-width="2.4"/>', text(x, y+8, str(n), 23, INK)]


def envelope(x, y, w, h, c, turn=0):
    return f'<g transform="rotate({turn} {x+w/2} {y+h/2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/><path d="M{x+18} {y+h-32} h{w*.42:.0f} M{x+18} {y+h-17} h{w*.34:.0f}" stroke="{c}" stroke-width="3" stroke-linecap="round"/></g>'


if __name__ == '__main__':
    # ---- 1: two trees
    b = ['<rect width="760" height="430" fill="#e9e2d2"/><rect y="350" width="760" height="80" fill="#c9bda6"/>', f'<rect x="14" y="14" width="352" height="326" fill="#fffdf7" stroke="{BLUE}" stroke-width="2"/><rect x="394" y="14" width="352" height="326" fill="#fffdf7" stroke="{RED}" stroke-width="2"/>']
    two, thr, fiv, sev = ((k, 0, ()) for k in (2, 3, 5, 7))
    tree(b, 160, 46, 1260, 84, ((10, 34, (two, fiv)), (126, 44, (two, (63, 34, (sev, (9, 22, (thr, thr))))))), BLUE)
    tree(b, 580, 46, 1260, 88, ((36, 46, ((6, 22, (two, thr)), (6, 22, (two, thr)))), (35, 34, (fiv, sev))), RED)
    row = (2, 2, 3, 3, 5, 7)
    b += [f'<rect x="250" y="362" width="260" height="58" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>']+[stamp(276+i*41.6, 391, p, 1.0) for i, p in enumerate(row)]
    b += [arrow(186, 391, 240, 391, BLUE, 3.4), arrow(574, 391, 520, 391, RED, 3.4), person('oliver', 146, 424, .82, 1, 40), person('alice', 616, 424, .82, -1, 40)]
    save('1-trees.svg', 760, 430, b, 'Two sheets of paper. On the left 1260 splits into 10 and 126, on the right into 36 and 35, and so on down to stamps that do not split. Both sheets lead to the same six stamps, 2, 2, 3, 3, 5 and 7')

    # ---- 2: peel
    b = [f'<rect width="760" height="400" fill="{PAPER}"/>']
    for r, (a, c) in enumerate((((7, 3, 2), ('?', '?', '?')), ((3, 2), ('?', '?')), ((), ()))):
        y = 26+r*124
        for x, vals in ((60, a), (400, c)):
            b.append(envelope(x, y, 210, 92, '#8d9196'))
            for i, v in enumerate(vals):
                hit = r < 2 and i == (0 if x == 60 else 1 if r == 0 else 0)
                shown = v if x == 60 else (7 if r == 0 else 3) if hit else None
                b.append(stamp(x+188-i*40, y+28, shown, .95) if shown else f'<rect x="{x+172-i*40}" y="{y+8}" width="32" height="40" fill="#e4dcc8" stroke="{INK}" stroke-width="1.4" stroke-dasharray="4 3"/>'+text(x+188-i*40, y+36, '?', 22, INK))
                if hit: b.append(f'<circle cx="{x+188-i*40}" cy="{y+28}" r="29" fill="none" stroke="{RED}" stroke-width="3"/>')
        b.append(text(335, y+58, '=', 34, INK))
        if r < 2: b += [arrow(165, y+97, 165, y+120, INK, 2.6), arrow(505, y+97, 505, y+120, INK, 2.6), stamp(668, y+64, (7, 3)[r], .9, None, -10), stamp(700, y+70, (7, 3)[r], .9, None, 12)]
    b += [text(335, 375, '1 = 1', 22, RED), cat(680, 384, 1.0, -1)]
    save('2-peel.svg', 760, 400, b, 'Three pairs of envelopes, one below the other. In the first pair there is a 7 on the left and a 7 among the hidden stamps on the right, and both have a red ring. In the second pair the two sevens are gone, and there is a 3 on both. In the third pair both envelopes are bare')

    # ---- 3: the even counter
    b = ['<rect width="760" height="430" fill="#e9e2d2"/><rect y="352" width="760" height="78" fill="#c9bda6"/>']
    b += [f'<rect x="30" y="230" width="230" height="140" fill="{WOOD}" stroke="{INK}" stroke-width="2.4"/><rect x="20" y="218" width="250" height="16" rx="3" fill="#8a5a33" stroke="{INK}" stroke-width="2.4"/>']
    b += [pink(x, 300, n, 1.15) for x, n in ((66, 2), (112, 6), (158, 10), (204, 14))]
    b += [person('edmund', 150, 218, 1.0, 1, 50), f'<path d="M36 74 l4 -8 h16 l4 8 l9 30 l-9 3 v34 h-24 v-34 l-9 -3 Z" fill="#7a5230" stroke="{INK}" stroke-width="2"/><circle cx="48" cy="62" r="3" fill="{INK}"/>']
    b += [envelope(330, 54, 260, 128, GREEN, -3), envelope(330, 224, 260, 128, BLUE, 3)]
    b += [text(400, 108, '60', 34, GREEN), text(400, 276, '60', 34, BLUE), pink(560, 86, 2, 1.25, -3), pink(508, 90, 30, 1.25, -3), pink(560, 264, 6, 1.25, 3), pink(508, 260, 10, 1.25, 3)]
    b += [text(534, 150, '2 · 30', 23, INK), text(530, 326, '6 · 10', 23, INK), text(646, 214, '?', 60, RED), person('oliver', 636, 414, 1.0, -1), person('alice', 706, 414, 1.0, -1, 40), cat(300, 412, .95, 1)]
    save('3-even.svg', 760, 430, b, 'At a counter with pink stamps for even numbers stands Mr Edmund, and a small brown coat hangs beside him. There are two letters to door 60. On one there are the stamps 2 and 30, on the other the stamps 6 and 10. Alice and Oliver look at them')

    # ---- the still of the play
    b = [f'<rect width="420" height="236" fill="#e9e2d2"/><rect x="12" y="14" width="192" height="210" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/><rect x="216" y="14" width="192" height="210" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>']
    tree(b, 108, 46, 36, 46, ((4, 22, (two, two)), (9, 22, (thr, thr))), GREEN)
    b += [line(312, 58, 272, 94, BLUE, 2.4), line(312, 58, 352, 94, BLUE, 2.4), line(352, 124, 326, 160, BLUE, 2.4), line(352, 124, 378, 160, BLUE, 2.4), stamp(272, 116, 2, .95), stamp(326, 182, 2, .95)]
    for x, y, n in ((312, 46, 36), (352, 112, 18), (378, 178, 9)): b += [f'<rect x="{x-25}" y="{y-18}" width="50" height="34" rx="9" fill="{PAPER}" stroke="{BLUE if n > 9 else GOLD}" stroke-width="2.4"/>', text(x, y+8, str(n), 23, INK)]
    save('play-still.svg', 420, 236, b, 'Two envelopes for door 36. On the left 36 splits into 4 and 9, and these into 2, 2, 3 and 3. On the right it splits into 2 and 18, and the 18 into 2 and 9, which still splits')
