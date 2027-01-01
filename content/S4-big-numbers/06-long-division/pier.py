"""The things of Chapter 6 that stand in more than one tale: the written division in both languages, the captains, an open tin and a page of the logbook.

WRITTEN DIVISION. steps(n, d) calculates each round. written() draws it stroke by stroke, so a picture can stop in the middle of a division.
English: the divisor at the left of the bracket, the quotient above, and each product is written. Vietnamese: the divisor at the right of a line, the quotient under it, and only the rests are written.
"""
from landing import BOATS, CREAM
from lighthouse import LEAF, TIN, _at

import kit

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
        s.line(edge, y + size * .3, edge + cell * max(len(str(d)), len(rounds)) + cell * .7, y + size * .3, INK, 2.6)
        for i, words in enumerate(str(d)):
            s.text(round(edge + cell * (i + .85), 1), y, words, INK, size=size, bold=True)
        place = lambda i: (edge + cell * (i + .85), y + high * 1.12)           # noqa: E731
        right = edge + cell * (max(len(str(d)), len(rounds)) + .7)
    else:
        for i, words in enumerate(str(d)):
            s.text(round(x + cell * (i + .5), 1), y, words, INK, size=size, bold=True)
        s.path(f'M{left - cell * .28:.1f} {y + size * .3:.1f} Q{left + cell * .08:.1f} {y - size * .35:.1f} {left - cell * .28:.1f} {y - size:.1f} H{end + cell * .2:.1f}', stroke=INK, width=2.6, opacity=0)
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
        if seen(i, 'p') and not vi:
            line += high
            row(c, line, product)
            s.text(round(col(c - len(str(now))), 1) if c - len(str(now)) >= 0 else round(left - cell * .42, 1), round(line, 1), '\u2212', INK, size=size * .8, bold=True)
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


def open_tin(x, y, k=1.0):
    """An empty tin without its lid, 74 x 60; the lid leans at its right side."""
    return _at(x, y, k, f'<path d="M-34 -48 V-6 Q-34 -1 -29 -1 H29 Q34 -1 34 -6 V-48" fill="{TIN}" stroke="#5b6a72"/><ellipse cy="-48" rx="34" ry="9" fill="#7d8c94" stroke="#5b6a72"/>'
               f'<path d="M-34 -37 Q0 -19 34 -37 V-10 Q0 6 -34 -10 Z" fill="#3f8f5b" stroke="#5b6a72" stroke-width="1.4"/><circle cy="-14" r="9" fill="#fff" stroke="none"/><path d="M38 -2 L52 -58" stroke="#5b6a72" stroke-width="8"/><path d="M38 -2 L52 -58" stroke="#e3eaed" stroke-width="4.5"/>')


def page(s, x, y, w, h, ruled=True):
    """A page of Sorrel's logbook, with its blue cover behind it."""
    s.rect(x - 9, y - 8, w + 18, h + 18, '#26365e', '#1a2440', 2.4, r=9)
    s.rect(x, y, w, h, CREAM, '#8a8276', 1.6, r=4)
    if ruled:
        for v in range(int(y) + 34, int(y + h) - 8, 34):
            s.line(x + 12, v, x + w - 12, v, '#d9e4ea', 1.6)
