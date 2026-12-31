"""Pictures for the workshop of F1 10: the covered cards, knife, fork and spoon, two walks over the napkin, the empty bowl."""
import runpy
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import CHASE, slants, squares

H = runpy.run_path(str(Path(__file__).parent.with_name('01-same-size') / 'hotel.py'))
sheets, DARK = H['sheets'], H['DARK']

TEXT = {
    'en': dict(beat='beat', card='card', yours='yours', things=dict(K='knife', F='fork', S='spoon'), nothing='nothing', plate='on the plate', slip='the slips',
               slants='along the slants', squares='in squares', next='next',
               titles=['Six cards with six covered beats each and an empty row for the reader', 'Knife, fork and spoon with their slips, and a plate with fork and spoon',
                       'Two walks over a napkin with squares, with the number of each pea', 'An empty bowl, the numbers 0 to 4, and an arrow that leads on']),
    'vi': dict(beat='nhịp', card='thẻ', yours='của bạn', things=dict(K='dao', F='nĩa', S='thìa'), nothing='để trống', plate='trên đĩa', slip='các mẩu giấy',
               slants='theo hàng chéo', squares='theo hình vuông', next='kế tiếp',
               titles=['Sáu tấm thẻ, mỗi thẻ sáu nhịp bị che, và một hàng trống cho người đọc', 'Dao, nĩa, thìa với các mẩu giấy, và một cái đĩa có nĩa và thìa',
                       'Hai lối đi trên chiếc khăn kẻ ô, có ghi số của từng hạt đậu', 'Một cái bát rỗng, các số từ 0 đến 4, và một mũi tên dẫn đi tiếp']),
}


def cards(t, num):
    s = Sheet(700, 380)
    s.text(104, 28, t['beat'], at='end')
    for k in range(6):
        s.text(166 + 84 * k, 28, k)
    for r in range(6):
        y = 40 + 45 * r
        s.text(104, y + 25, f"{t['card']} {r}", at='end')
        for k in range(6):
            s.rect(130 + 84 * k, y, 72, 37, '#cbb994', DARK, 1.6, r=5)
    s.text(104, 346, t['yours'], at='end', bold=True)
    for k in range(6):
        s.rect(130 + 84 * k, 322, 72, 40, '#eef5ee', '#4f7f52', 2.2, r=5)
        s.text(166 + 84 * k, 348, '?', '#4f7f52', size=18, bold=True)
    return s


def thing(s, which, x, y):
    """A knife, a fork or a spoon, 100 high, with its top at (x, y)."""
    s.rect(x - 5, y + 46, 10, 56, '#8d9199', INK, 1.5, r=4)
    if which == 'K':
        s.poly([(x - 6, y + 48), (x - 6, y + 4), (x + 3, y), (x + 8, y + 16), (x + 8, y + 48)], '#d5d9de', INK, 1.6)
    elif which == 'F':
        for d in (-11, -3, 5):
            s.rect(x + d, y, 5, 30, '#d5d9de', INK, 1.3)
        s.poly([(x - 11, y + 28), (x + 10, y + 28), (x + 5, y + 48), (x - 5, y + 48)], '#d5d9de', INK, 1.6)
    else:
        s.ring(x, y + 24, 13, 23, colour=INK, width=2, dash='')
        s.line(x, y + 46, x, y + 50, INK, 3)


def cutlery(t, num):
    s = Sheet(700, 300)
    s.text(210, 28, t['slip'], bold=True)
    s.text(560, 28, t['plate'], bold=True)
    slips = CHASE[0]
    for i, (x, which) in enumerate(((80, 'K'), (210, 'F'), (340, 'S'))):
        thing(s, which, x, 56)
        s.text(x, 184, t['things'][which], bold=True)
        s.rect(x - 56, 198, 112, 60, '#fff', ORANGE if which in slips[i] else INK, 2.6 if which in slips[i] else 1.6, r=4)
        s.text(x, 233, ', '.join(t['things'][c] for c in slips[i]) or t['nothing'], bold=which in slips[i])
    s.ring(560, 150, 104, 104, colour=INK, width=2.4, dash='')
    s.ring(560, 150, 78, 78, colour=GREY, width=1.6, dash='')
    thing(s, 'F', 535, 98)
    thing(s, 'S', 588, 98)
    return s


def walks(t, num):
    s = Sheet(700, 370)
    for x0, walk, name in ((36, slants, 'slants'), (386, squares, 'squares')):
        s.text(x0 + 145, 26, t[name], bold=True)
        at = {}
        for r in range(5):
            for c in range(5):
                at[walk(r, c)] = (x0 + 29 + 58 * c, 94 + 58 * r)
                s.rect(x0 + 58 * c, 65 + 58 * r, 58, 58, '#fff', GREY, 1.2)
                if c == 0:
                    s.text(x0 - 16, 99 + 58 * r, r, GREY, size=15)
                if r == 0:
                    s.text(x0 + 29 + 58 * c, 56, c, GREY, size=15)
        for a, b in zip(sorted(at), sorted(at)[1:], strict=False):
            if b == a + 1:
                (x1, y1), (x2, y2) = at[a], at[b]
                jump = b in (walk(0, c) for c in range(5)) or (name == 'squares' and b in (walk(r, 0) for r in range(5)))
                s.line(x1, y1, x2, y2, GREY if jump else BLUE, 1.8 if jump else 3, '5 5' if jump else '')
        for n, (x, y) in at.items():
            special = (x, y) == (x0 + 29 + 58 * 3, 94 + 58 * 3)
            s.dot(x, y, '#fdeedd' if special else '#e9f0dc', 16)
            s.ring(x, y, 16, 16, colour=ORANGE if special else INK, width=2.6 if special else 1.3, dash='')
            s.text(x, y + 5, n, size=14, bold=special)
    return s


def bowl(t, num):
    s = Sheet(700, 230)
    s.line(20, 196, 680, 196, DARK, 3)
    s.poly([(40, 112), (180, 112), (164, 168), (140, 194), (80, 194), (56, 168)], '#dfeaf6', INK, 2.2)
    s.ring(110, 112, 70, 13, colour=INK, width=2.2, dash='')
    for k in range(5):
        x = 250 + 88 * k
        s.rect(x - 24, 126, 48, 48, '#fff', INK, 1.8, r=7)
        s.text(x, 157, k, size=20, bold=True)
        s.arrow(x + 14, 116, x + 74, 116, ORANGE, 2.2)
        s.text(x + 44, 100, t['next'], size=14)
    return s


both(lambda lang, t, num: sheets((cards, cutlery, walks, bowl), t, num, lang), TEXT)
