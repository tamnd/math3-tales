"""The things of Chapter 6 that stand in more than one tale: the written division in both languages, the captains, an open tin and a page of the logbook.

WRITTEN DIVISION. steps(n, d) calculates each round. written() draws it stroke by stroke, so a picture can stop in the middle of a division.
English: the divisor at the left of the bracket, the quotient above, and each product is written.
If nobody gets one, nothing is taken away: the rest stands once more in a new line, and the next digit comes down beside it.
Vietnamese: the divisor at the right of a line, the quotient under it, and only the rests are written.
"""
import kit
from landing import BOATS, CREAM, DARK, boat
from lighthouse import LEAF, NIGHT, TIN, _at, mint, tin

INK = '#2b2b2b'
STROKES = 'qprd'                                     # one round: the digit of the quotient, the product, the rest, the next digit that comes down


def steps(n, d):
    """The rounds of n divided by d: (column, what is shared, the digit, the product, the rest). Nothing is written for a first digit that is too small."""
    digits, out, now = str(n), [], 0
    for column, digit in enumerate(digits):
        now = now * 10 + int(digit)
        if out or now >= d:
            out.append((column, now, now // d, now // d * d, now % d))
            now %= d
    assert int(''.join(str(r[2]) for r in out)) * d + out[-1][4] == n
    return out


def written(s, lang, n, d, x, y, stop=None, cell=32, size=36, colour=LEAF, boxes=(), rounds=None):
    """The written division with its dividend on the line y and its left edge at x. stop: how many strokes are done, None for all.
    colour: of the digits that came down. boxes: the digits of the quotient (0, 1, 2) that are an empty box. rounds: other rounds, for a mistake.
    Returns the places: ('q', i), ('p', i), ('r', i) for the round i, ('n', c) for the digit c of the dividend, and bottom and right."""
    rounds, digits = rounds or steps(n, d), str(n)
    done = 4 * len(rounds) if stop is None else stop
    seen = lambda i, stroke: 4 * i + STROKES.index(stroke) < done              # noqa: E731
    vi, high, at = lang == 'vi', size * 1.18, {}
    left = x if vi else x + cell * (len(str(d)) + .55)
    col = lambda c: left + cell * (c + .5)                                     # noqa: E731

    def digit(c, line, words, paint=INK):
        s.text(round(col(c), 1), round(line, 1), words, paint, size=size, bold=True)

    def row(last, line, number):
        for i, words in enumerate(str(number)):
            digit(last - len(str(number)) + 1 + i, line, words)

    for c, words in enumerate(digits):
        digit(c, y, words)
        at['n', c] = (col(c), y)
    end = left + cell * len(digits)
    if vi:
        edge = end + cell * .3
        s.line(edge, y - size, edge, y + high * 1.25, INK, 2.6)
        s.line(edge, y + size * .3, edge + cell * max(len(str(d)), len(rounds)) + cell * .45, y + size * .3, INK, 2.6)
        for i, words in enumerate(str(d)):
            s.text(round(edge + cell * (i + .85), 1), y, words, INK, size=size, bold=True)
        place = lambda i: (edge + cell * (i + .85), y + high * 1.12)           # noqa: E731
        right = edge + cell * (max(len(str(d)), len(rounds)) + .45)
    else:
        for i, words in enumerate(str(d)):
            s.text(round(x + cell * (i + .5), 1), y, words, INK, size=size, bold=True)
        a = left - cell * .28
        s.path(f'M{a:.1f} {y + size * .3:.1f} Q{left + cell * .08:.1f} {y - size * .35:.1f} {a:.1f} {y - size:.1f} H{end + cell * .2:.1f}',
               stroke=INK, width=2.6, opacity=0)
        place = lambda i: (col(rounds[i][0]), y - size * 1.22)                 # noqa: E731
        right = end + cell * .2
    line = y
    for i, (c, now, q, product, rest) in enumerate(rounds):
        if seen(i, 'q'):
            at['q', i] = place(i)
            if i in boxes:
                a, b = place(i)
                s.rect(round(a - cell * .42, 1), round(b - size * .84, 1), round(cell * .84, 1), round(size * 1.02, 1), '#fff', '#c2410c', 2.6, r=4)
            else:
                s.text(round(place(i)[0], 1), round(place(i)[1], 1), q, INK, size=size, bold=True)
        if i and not q and not vi:                       # nobody gets one: 0 on top, no product
            if seen(i, 'r') and i + 1 < len(rounds):
                line += high
                row(c, line, rest)
                at['r', i] = (col(c), line)
            if seen(i, 'd') and i + 1 < len(rounds):
                digit(c + 1, line, digits[c + 1], colour)
                at['d', i] = (col(c + 1), line)
            continue
        if seen(i, 'p') and not vi:
            line += high
            row(c, line, product)
            before = c - len(str(now))
            s.text(round(col(before) if before >= 0 else left - cell * .42, 1), round(line, 1), '\u2212', INK, size=size * .8, bold=True)
            at['p', i] = (col(c), line)
        if seen(i, 'r'):
            if not vi:
                s.line(col(c - len(str(now)) + 1) - cell * .5, line + size * .24, col(c) + cell * .5, line + size * .24, INK, 2.2)
            line += high * (1 if vi else 1.1)
            row(c, line, rest)
            at['r', i] = (col(c), line)
        if seen(i, 'd') and i + 1 < len(rounds):
            digit(c + 1, line, digits[c + 1], colour)
            at['d', i] = (col(c + 1), line)
    return at | dict(bottom=line, right=right, left=x)


def captain(name, x, y, k=1.0, look=1, arm=None):
    """The captain of the boat with this name: a coat in the colour of the boat, brass buttons and a cap."""
    hair = dict(red='#8d8a86', blue='#26211f', yellow='#7b4b2a', white='#d9b25a', purple='#a8492e', pink='#3a2418')[name]
    coat = '#eef1f2' if name == 'white' else BOATS[name]
    return kit.person(('officer', dict(coat=coat, hair=hair, h=122)), x, y, k, look, arm)


def sitting(name, x, y, k=1.0, look=1, arm=None):
    """A captain who sits on a full tin. (x, y) is the middle of the lower edge of the tin; the tin is 1.1 times k."""
    hair, coat = dict(red='#8d8a86', yellow='#7b4b2a', pink='#3a2418')[name], BOATS[name]
    who = kit.person(('officer', dict(coat=coat, hair=hair, h=101)), 0, -39, 1, 1, arm)
    legs = ''.join(f'<path d="M{a} -57 H{a + 29} L{a + 31} -5" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
                   for a in (-3, 5) for c, w in (('#fff', 12), ('#3b3a36', 9)))
    feet = ''.join(f'<path d="M{a} -4 h9" stroke="#26211f" stroke-width="8" stroke-linecap="round"/>' for a in (28, 36))
    return f'<g transform="translate({x} {y}) scale({k * look} {k})">{who}{tin(0, 0, 1.1)}{legs}{feet}</g>'


def stars(s, low, n=30):
    """A night sky of our own down to the line low: each star stands in a field of its own, a little beside the middle, so no rows are seen."""
    s.rect(0, 0, s.w, low, NIGHT)
    columns = 10
    for i in range(n):
        row, column = divmod(i, columns)
        a, b = (i * 37 + 11 * row * row) % 53 / 53, (i * 29 + 17 * column) % 47 / 47
        x, y = s.w / columns * (column + .12 + .76 * a), low * columns / n * (row + .12 + .76 * b)
        s.dot(round(x, 1), round(y, 1), '#fdf3d0', (1.5, 2.1, 1.8, 2.7)[(i * 7 + row) % 4])


def open_tin(x, y, k=1.0):
    """An empty tin without its lid, 74 x 60; the lid leans at its right side."""
    return _at(x, y, k, f'<path d="M-34 -48 V-6 Q-34 -1 -29 -1 H29 Q34 -1 34 -6 V-48" fill="{TIN}" stroke="#5b6a72"/>'
            f'<ellipse cy="-48" rx="34" ry="9" fill="#7d8c94" stroke="#5b6a72"/>'
            f'<path d="M-34 -37 Q0 -19 34 -37 V-10 Q0 6 -34 -10 Z" fill="#3f8f5b" stroke="#5b6a72" stroke-width="1.4"/>'
            f'<circle cy="-14" r="9" fill="#fff" stroke="none"/><path d="M38 -2 L52 -58" stroke="#5b6a72" stroke-width="8"/>'
            f'<path d="M38 -2 L52 -58" stroke="#e3eaed" stroke-width="4.5"/>')


def page(s, x, y, w, h, ruled=True):
    """A page of Sorrel's logbook, with its blue cover behind it."""
    s.rect(x - 9, y - 8, w + 18, h + 18, '#26365e', '#1a2440', 2.4, r=9)
    s.rect(x, y, w, h, CREAM, '#8a8276', 1.6, r=4)
    if ruled:
        for v in range(int(y) + 34, int(y + h) - 8, 34):
            s.line(x + 12, v, x + w - 12, v, '#d9e4ea', 1.6)


MORE = ('#5f8f5b', '#d9822b', '#3f9c9a', '#8a6238', '#8d98a0')


def ship(number, x, y, k=1.0, label=False):
    """Boat 1 to 11: the six boats of the village, and five more in other colours with a plain sail.
    label: the number stands on the sail instead of the sign."""
    name = tuple(BOATS)[number - 1] if number <= 6 else None
    if name and not label:
        return boat(name, x, y, 0, k)
    c, edge = (BOATS[name] if name else MORE[number - 7]), '#7d8790' if name == 'white' else DARK
    words = ''
    if label:
        words = (f'<text x="19" y="-19" text-anchor="middle" font-size="{30 if number < 10 else 25}" '
                 f'font-weight="700" fill="{INK}" stroke="none">{number}</text>')
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{edge}" stroke-width="2" stroke-linejoin="round">'
            f'<path d="M0 4 V-84" stroke="{DARK}" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M4 -76 Q46 -46 36 -12 H4 Z" fill="{CREAM}" stroke-width="1.5"/>'
            f'<path d="M-4 -66 Q-24 -36 -26 -12 H-4 Z" fill="{c}" stroke-width="1.5" opacity=".85"/>{words}'
            f'<path d="M-42 -4 H42 Q36 22 22 22 H-22 Q-36 22 -42 -4 Z" fill="{c}"/>'
            f'<path d="M-40 3 H40" stroke="#fff" stroke-width="2.5" opacity=".65"/></g>')


def bag(x, y, k=1.0, note=None, shut=False):
    """The bag of a captain, 400 x 230 times k, (x, y) is the middle of its lower edge. Three pockets: a tin, nothing, two singles.
    note: what stands on the piece of paper in the middle pocket. shut: a flap with a buckle covers the pockets."""
    g = ('<path d="M-150 -196 Q-150 -262 0 -262 Q150 -262 150 -196" fill="none" stroke="#6b4423" stroke-width="14"/>'
            '<rect x="-200" y="-206" width="400" height="206" rx="22" fill="#a9744a" stroke="#5b3a1e" stroke-width="3"/>'
            '<path d="M-188 -194 H188" stroke="#e0b98c" stroke-width="2.4" stroke-dasharray="9 7"/>')
    for i in (-1, 0, 1):
        g += f'<rect x="{128 * i - 56}" y="-122" width="112" height="106" rx="9" fill="#4f331c" stroke="none"/>'
    g += tin(-128, -62, 1.12) + mint(108, -96, 1.5) + mint(146, -96, 1.5)
    if note is not None:
        g += (f'<g transform="rotate(-5 0 -100)">'
            f'<rect x="-40" y="-164" width="80" height="120" rx="3" fill="#fffdf4" stroke="{INK}" stroke-width="2"/>'
            f'<text y="-122" text-anchor="middle" font-size="34" font-weight="700" fill="{INK}" stroke="none">{note}</text></g>')
    for i in (-1, 0, 1):
        g += (f'<path d="M{128 * i - 56} -94 Q{128 * i} -78 {128 * i + 56} -94 V-25 Q{128 * i + 56} -16 {128 * i + 47} -16 '
              f'H{128 * i - 47} Q{128 * i - 56} -16 {128 * i - 56} -25 Z" fill="#c98f5e" stroke="#5b3a1e" stroke-width="2.4"/>')
    if shut:
        g += ('<path d="M-204 -196 Q-204 -210 -190 -210 H190 Q204 -210 204 -196 V-60 Q204 -36 180 -36 H-180 Q-204 -36 -204 -60 Z" '
              'fill="#b57f52" stroke="#5b3a1e" stroke-width="3"/>'
              '<path d="M-190 -64 Q-190 -50 -176 -50 H176 Q190 -50 190 -64" fill="none" stroke="#e0b98c" stroke-width="2.4" stroke-dasharray="9 7"/>'
              '<rect x="-26" y="-64" width="52" height="46" rx="7" fill="#d9a41c" stroke="#5b3a1e" stroke-width="3"/>'
              '<path d="M-8 -42 H8" stroke="#5b3a1e" stroke-width="5"/>')
    return _at(x, y, k, g)
