"""The numbers of D1 13.1, and the five buckets, the counting and the drawing helpers that the whole chapter shares.

Another tale of the chapter loads this program with runpy and takes what it needs.
"""
from itertools import combinations, product

import kit

# ---- the five buckets, always in this order; bucket 0 is no paint
FILL = {0: '#f5f1e8', 1: '#cf4a3c', 2: '#ffffff', 3: '#2a6fbb', 4: '#f3c63b', 5: '#f4a9c0'}
LETTER = {'en': ' RWBYP', 'vi': ' ĐTXVH'}
NAME = {'en': ['', 'red', 'white', 'blue', 'yellow', 'pink'], 'vi': ['', 'đỏ', 'trắng', 'xanh', 'vàng', 'hồng']}
DARK = {1, 3}  # paints with a white letter
INK = '#2b2b2b'


def spot(s, x, y, k, lang, r=17, name=None):
    """A dot in the paint k with the letter of the paint in it. A bare dot, k = 0, has its name in it."""
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{FILL[k]}" stroke="{INK}" stroke-width="2"/>')
    words = LETTER[lang][k] if k else (name or '')
    if words:
        s.text(x, y + 5.5, words, '#fff' if k in DARK else INK, bold=True)


def chart(s, places, lines, lang, paint=None, r=17, names=None, width=2.4, colour=INK):
    """A map: the lines first, then the dots. places and paint are dictionaries by dot."""
    for a, b in lines:
        s.line(*places[a], *places[b], colour, width)
    for dot, (x, y) in places.items():
        spot(s, x, y, (paint or {}).get(dot, 0), lang, r, None if names is None else names.get(dot))


def bucket(s, x, y, k, lang, scale=1.0):
    """A bucket whose bottom stands at (x, y), with the letter of its paint."""
    w, h = 20 * scale, 38 * scale
    s.path(f'M{x - w:.1f} {y - h:.1f}C{x - w:.1f} {y - 2 * h:.1f} {x + w:.1f} {y - 2 * h:.1f} {x + w:.1f} {y - h:.1f}', stroke='#8a8a8a', width=2)
    s.poly([(x - w, y - h), (x + w, y - h), (x + .78 * w, y), (x - .78 * w, y)], FILL[k], INK, 2)
    s.add(f'<ellipse cx="{x:.1f}" cy="{y - h:.1f}" rx="{w:.1f}" ry="{5 * scale:.1f}" fill="{FILL[k]}" stroke="{INK}" stroke-width="2"/>')
    if k:
        s.text(x, y - h * .35 + 5, LETTER[lang][k], '#fff' if k in DARK else INK, bold=True)


def painter(x, y, s=1.0, look=1, arm=None):
    """The painter of the islands: a pale smock with forty years of paint on it, and a paper hat."""
    g = kit.person(('edmund', dict(h=134, coat='#e4dcc8', hair='#7a6248', legs='#cfc6b0')), 0, 0, 1, 1, arm)
    blots = [(-8, -66, 5, 1), (6, -52, 4, 3), (-9, -38, 4, 4), (8, -30, 5, 5), (-2, -50, 3, 1), (-6, -14, 3, 3), (9, -14, 3, 4), (-4, -82, 3, 3)]
    g += ''.join(f'<circle cx="{a}" cy="{b}" r="{c}" fill="{FILL[k]}"/>' for a, b, c, k in blots)
    g += f'<path d="M-17 -124 L-2 -146 L17 -124 Z" fill="#fbf8ee" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"/>'
    g += f'<path d="M-20 -124 H20" stroke="{INK}" stroke-width="2.4"/>'
    return f'<g transform="translate({x} {y}) scale({s * look} {s})">{g}</g>'


# ---- counting
def good(lines, paint):
    return all(paint[a] != paint[b] for a, b in lines)


def least(dots, lines):
    """The least number of colours, found by a try of all colourings."""
    dots = list(dots)
    for k in range(1, len(dots) + 1):
        for c in product(range(1, k + 1), repeat=len(dots)):
            if good(lines, dict(zip(dots, c, strict=True))):
                return k
    return 0


def greedy(order, lines):
    """Each dot in turn gets the first colour that no painted neighbour has."""
    paint = {}
    for dot in order:
        taken = {paint[b] for a, b in [*lines, *[(q, p) for p, q in lines]] if a == dot and b in paint}
        paint[dot] = next(k for k in range(1, len(paint) + 2) if k not in taken)
    return paint


def degrees(dots, lines):
    return {d: sum(d in line for line in lines) for d in dots}


def free_groups(dots, lines):
    """All groups of dots with no line inside."""
    dots, pairs = list(dots), {frozenset(line) for line in lines}
    return [g for n in range(1, len(dots) + 1) for g in combinations(dots, n) if not any(frozenset(p) in pairs for p in combinations(g, 2))]


def full_groups(dots, lines):
    """All groups of dots that are all joined to one another."""
    dots, pairs = list(dots), {frozenset(line) for line in lines}
    return [g for n in range(1, len(dots) + 1) for g in combinations(dots, n) if all(frozenset(p) in pairs for p in combinations(g, 2))]


def ring(dots):
    return list(zip(dots, [*dots[1:], dots[0]], strict=True))


# ---- the six exams
RING = ['P', 'C', 'B', 'H', 'D']  # physics, chemistry, biology, history, drawing
EXAMS = ['M', *RING]
SHARED = [('M', d) for d in RING] + ring(RING)
MORNINGS = {'M': 4, 'P': 1, 'C': 2, 'B': 1, 'H': 2, 'D': 3}

if __name__ == '__main__':
    assert len(SHARED) == 10 and degrees(EXAMS, SHARED) == dict(M=5, P=3, C=3, B=3, H=3, D=3)
    assert good(SHARED, MORNINGS) and least(EXAMS, SHARED) == 4
    assert least(RING, ring(RING)) == 3
    assert max(map(len, full_groups(EXAMS, SHARED))) == 3 and max(map(len, free_groups(EXAMS, SHARED))) == 2
    # nothing goes with mathematics, and no three exams of the ring are free of each other
    assert [g for g in free_groups(EXAMS, SHARED) if 'M' in g] == [('M',)]
    pairs = [g for g in free_groups(EXAMS, SHARED) if len(g) == 2]
    assert len(pairs) == 5
    # the small maps of the table
    square = ring('abcd')
    assert least('abcd', []) == 1 and least('ab', [('a', 'b')]) == 2 and least('abc', ring('abc')) == 3 and least('abcd', square) == 2
    for n in range(1, 6):
        assert least(range(n), list(combinations(range(n), 2))) == n
    assert not good(square, dict(a=1, b=1, c=2, d=2)) and good(square, dict(a=1, b=2, c=1, d=2))
    # the questions: without one line, and with a seventh exam
    assert least(EXAMS, [e for e in SHARED if e != ('M', 'P')]) == 3
    assert least([*EXAMS, 'G'], [*SHARED, ('G', 'D'), ('G', 'M')]) == 4
    six = list('uvwxyz')
    assert least(six, ring(six)) == 2 and least(['M', *six], [('M', d) for d in six] + ring(six)) == 3
    print('ok')
