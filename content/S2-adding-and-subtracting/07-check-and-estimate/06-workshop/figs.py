"""The pictures of the workshop of S2 chapter 7. Every number of a puzzle is worked out here with asserts.

Picture 1 is the still picture of the play. Pictures 2 and 3 belong to the game and to the paper parrot, 4 to 10 to the puzzles.
"""
import runpy
from pathlib import Path

import kit
from lane import CREAM, DARK, GOLD, INK, RED, cloud, kip, room, wall
from sheet import Sheet, both

F = runpy.run_path(str(Path(__file__).resolve().parent.parent / 'fair.py'))
perch, grass, tag, piece, page = (F[n] for n in 'perch grass tag piece page'.split())


def nearest(n, step=10):
    return (n + step // 2) // step * step


# the play and its three birds
assert [(nearest(n), nearest(n, 100)) for n in (283, 364, 650, 595, 236, 418)] == [(280, 300), (360, 400), (650, 700), (600, 600), (240, 200), (420, 400)]
assert (nearest(37), nearest(37, 100)) == (40, 0)
# the game: 37 + 52, with both numbers made round, and with the ones forgotten
assert 37 + 52 == 89 and nearest(37) + nearest(52) == 90 and 30 + 50 == 80 and (90 - 89, 89 - 80) == (1, 9)
# the puzzles
BIRDS = ((27, '#5bb04f'), (34, RED), (38, '#4f86c6'))
assert [nearest(n) for n, _ in BIRDS] == [30, 30, 40]
assert 46 + 24 == 70 and 80 - 70 == 10
assert [n for n in range(1000) if nearest(n) == 50] == list(range(45, 55))
assert 250 + 250 == 500 and max(238, 247) < 250
assert 50 + 60 == 110 and 46 + 57 == 103
PAGES = ((563, 248, 711), (267, 186, 453), (318, 495, 803))
assert [a + b for a, b, _ in PAGES] == [811, 453, 813] and 453 - 186 == 267
assert [nearest(a) + nearest(b) for a, b, _ in PAGES] == [810, 460, 820]
assert 345 + 168 == 513 and 503 - 168 == 335 and 335 + 168 == 503
assert [n for n in range(1000) if nearest(n) == 250 and nearest(n, 100) == 200] == [245, 246, 247, 248, 249]
TEXT = {'en': dict(), 'vi': dict()}


def paper(x, y, k=1.0, colour='#5bb04f', flat=False):
    """The paper parrot, 92 k high. Its fold is the flat top of the head, 36 k wide. flat: only the drawn outline; else it stands with its front feet at (x, y)."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round">'
    if not flat:
        g += f'<path d="M-8 -30 V-9 H2 V-30 Z M11 -30 V-9 H21 V-30 Z" fill="{DARK}"/>'
    g += f'<path d="M-14 -16 V0 H-3 V-16 Z M5 -16 V0 H16 V-16 Z" fill="{"#fffdf7" if flat else GOLD}"/><path d="M-19 -86 Q-44 -86 -39 -58 Q-32 -69 -19 -68 Z" fill="{"#fffdf7" if flat else GOLD}"/>'
    g += f'<path d="M-18 -92 H18 Q25 -76 20 -62 Q30 -46 27 -32 L54 -2 L38 -3 L19 -12 H-14 Q-26 -28 -20 -48 Q-23 -58 -20 -66 Z" fill="{"#fffdf7" if flat else colour}"/><path d="M0 -54 Q27 -50 20 -22 Q2 -24 0 -54 Z" fill="none"/><circle cx="-8" cy="-77" r="6.5" fill="#fff"/><circle cx="-9.5" cy="-77" r="2.6" fill="{INK}"/>'
    return g + '</g>'


def strip(s, x, y, length, first, last, ones=True, size=24):
    """A line on a strip of paper with its tens. Returns where n stands."""
    at = lambda n: x + (n - first) * length / (last - first)                     # noqa: E731
    s.rect(x - 34, y - 26, length + 68, 78, CREAM, INK, 2, r=4)
    s.line(x, y, x + length, y, INK, 3.4)
    for n in range(first, last + 1):
        if n % 10 == 0:
            s.line(at(n), y - 15, at(n), y + 15, INK, 4)
            s.text(at(n), y + 20 + size, n, size=size, bold=True)
        elif ones:
            s.line(at(n), y - 8, at(n), y + 8, INK, 2)
    return at


def scissors(x, y, k=1.0, turn=0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"><path d="M0 0 L50 -16 L54 -10 Z M0 0 L50 16 L54 10 Z" fill="#c9d1d6"/>'
            f'<circle cx="-16" cy="-12" r="11" fill="none" stroke="{RED}" stroke-width="6"/><circle cx="-16" cy="12" r="11" fill="none" stroke="{RED}" stroke-width="6"/></g>')


def chair(x, y, k=1.0):
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" fill="none" stroke="{DARK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"><path d="M-12 0 V-50 M-12 -24 H14 V0"/></g>'


def sky(s, ground):
    s.rect(0, 0, s.w, s.h, '#dff0f4')
    s.add(cloud(130, 40, .8), cloud(570, 48, .7))
    grass(s, ground)


def draw(lang, t, num):
    s = Sheet(700, 520)
    sky(s, 244)
    s.rect(0, 268, 700, 252, '#dff0f4')
    s.add(cloud(90, 316, .8), cloud(360, 306, .7))
    grass(s, 496)
    s.rect(0, 262, 700, 7, '#fff')
    for y, first, last in ((180, 280, 290), (432, 200, 300)):
        at = wall(s, 60, y, 580, first, last, [first, 283, last], size=26, stones=False)
        for n in (first, last):
            s.add(perch(at(n), y - 42, 1.15, big=n % 100 == 0))
        s.add(kip(at(283), y - 42, 1.15, -1))
    s.save('01', lang, 'Two walls. Above, from 280 to 290 with a small perch at each end. Below, from 200 to 300 with a big red perch at each end. Kip is at 283 on both')

    s = Sheet(700, 320)
    s.rect(0, 0, 700, 320, '#e9d3ae')
    for x, d in ((196, 3), (278, 7), (422, 5), (504, 2)):
        s.rect(x - 35, 24, 70, 96, '#fff', INK, 2.6, r=8)
        s.text(x, 92, d, size=56, bold=True)
    s.text(350, 88, '+', size=44, bold=True)
    for who, x, look, n, nx in (('alice', 90, 1, 80, 215), ('oliver', 610, -1, 90, 485)):
        s.add(kit.person(who, x, 306, 1.3, look, 30), tag(nx, 226, n, 1.7, 70))
    s.save('02', lang, 'The cards 3, 7 and 5, 2 on the table. Alice has written 80, and Oliver has written 90')

    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#e9d3ae')
    s.rect(44, 66, 250, 166, '#fffdf7', INK, 2.4, r=2)
    s.add(paper(160, 224, 1.72, flat=True), scissors(66, 262, .9, -52))
    s.line(160 - 18 * 1.72, 66, 160 + 18 * 1.72, 66, '#c2410c', 8)
    s.arrow(322, 150, 372, 150, INK, 5, head=16)
    at = strip(s, 430, 224, 220, 20, 50, ones=False)
    s.add(paper(at(35), 240, 1.5))
    s.save('03', lang, 'At the left a folded card with the outline of a parrot and scissors. A red line marks the fold on top of the head. At the right the parrot stands over a line')

    s = Sheet(700, 230)
    s.rect(0, 0, 700, 230, '#f3ead8')
    at = strip(s, 70, 156, 560, 20, 50)
    for n, colour in BIRDS:
        s.add(paper(at(n), 130, .78, colour))
        s.line(at(n), 132, at(n), 144, colour, 6)
    s.save('04', lang, 'A line from 20 to 50. A green paper parrot is at 27, a red one at 34, and a blue one at 38')

    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#cfa673')
    s.add(tag(350, 54, 80, 1.5, 90))
    piece(s, 40, 400, 120, 72, torn=('right',), label=46, size=34)
    piece(s, 466, 654, 140, 72, torn=('left',), label=24, size=34)
    s.save('05', lang, 'A card with 80, and two torn strips of tickets with the numbers 46 and 24')

    s = Sheet(700, 300)
    sky(s, 274)
    at = wall(s, 60, 210, 580, 30, 70, [30, 40, 50, 60, 70], size=26, stones=False)
    for n in range(30, 71, 10):
        s.add(perch(at(n), 168, 1.1))
    s.add(kip(at(50), 168 - 28.6, 1.2, 1, beak=True))
    s.save('06', lang, 'The wall from 30 to 70, and Kip sits on the perch of 50')

    s = Sheet(700, 330)
    sky(s, 250)
    g = f'<g stroke="{DARK}" stroke-width="3" stroke-linejoin="round"><path d="M190 120 L350 24 L510 120 V282 H190 Z" fill="{CREAM}"/>'
    for i in range(4):
        a = 190 + 80 * i
        g += f'<path d="M{a} 120 L350 24 L{a + 80} 120 q-40 28 -80 0 Z" fill="{RED if i % 2 == 0 else CREAM}"/>'
    s.add(g + '</g>', tag(350, 168, 100, 1.5, 84), chair(290, 270), chair(350, 270), chair(410, 270))
    s.add(kit.person('alice', 52, 316, 1.3, 1), tag(120, 212, 46, 1.25, 64), kit.person('abel', 652, 316, 1.25, -1), tag(576, 212, 57, 1.25, 64))
    s.save('07', lang, 'A striped tent with the number 100 and chairs. At the left a child with 46, at the right a grown-up with 57')

    s = Sheet(700, 270)
    s.rect(0, 0, 700, 270, '#cfa673')
    for i, (a, b, c) in enumerate(PAGES):
        x = 42 + 224 * i
        page(s, x, 70, a, b, '+', c, lang, 42)
        s.text(x + 84, 42, 'ABC'[i], size=28, bold=True)
    s.save('08', lang, 'Three pages. A: 563 plus 248 is 711. B: 267 plus 186 is 453. C: 318 plus 495 is 803')

    s = Sheet(700, 290)
    room(s, 200)
    page(s, 200, 50, 503, 168, '−', 345, lang, 52)
    s.add(kit.person('alice', 560, 282, 1.55, -1, 24))
    s.save('09', lang, 'Alice beside a page: 503 minus 168 is 345')

    s = Sheet(700, 290)
    sky(s, 264)
    at = wall(s, 60, 200, 580, 200, 300, [200, 250, 300], size=26, stones=False)
    for n in range(200, 301, 10):
        s.add(perch(at(n), 158, 1.05, big=n % 100 == 0))
    s.add(f'<path d="M{at(250) - 30:.0f} 82 L{at(250) + 30:.0f} 82 L{at(250):.0f} 116 Z" fill="{GOLD}" stroke="{INK}" stroke-width="2.4"/>')
    s.add(f'<path d="M{at(200) - 30:.0f} 68 L{at(200) + 30:.0f} 68 L{at(200):.0f} 102 Z" fill="{RED}" stroke="{INK}" stroke-width="2.4"/>')
    s.save('10', lang, 'The wall from 200 to 300 with a perch at each ten. A yellow arrow points to the perch at 250, a red one to the big perch at 200')


both(draw, TEXT)
