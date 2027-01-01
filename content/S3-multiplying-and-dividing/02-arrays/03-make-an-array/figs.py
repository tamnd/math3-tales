"""The pictures of S3 2.3: twelve pegs in rows of five with three places open, two pegs that hop, and a tray in which each nest has its egg.

rows_of(n, width) gives the places of n things in rows. MOVES are the two pegs that hop from the end of a full row into the last row.
"""
import kit
from market import DARK, INK, cloth, guest, hall, table, tray, tray_size
from sheet import Sheet, both

BLUE, CHALK, N = '#3f78b5', '#ffffff', 12


def rows_of(n, width):
    return [(i // width + 1, i % width + 1) for i in range(n)]


FIVES, FOURS, SIXES = (rows_of(N, width) for width in (5, 4, 6))
OPEN = [place for place in rows_of(15, 5) if place not in FIVES]
MOVES = {(1, 5): (3, 4), (2, 5): (3, 3)}
assert [sum(r == row for r, _ in FIVES) for row in (1, 2, 3)] == [5, 5, 2] and OPEN == [(3, 3), (3, 4), (3, 5)]
assert sorted(MOVES.get(place, place) for place in FIVES) == FOURS and FOURS[-1] == (3, 4) and SIXES[-1] == (2, 6)


def peg(x, y):
    """A peg that stands on its end, from above: one sees its blue head."""
    return (f'<circle cx="{x}" cy="{y}" r="22" fill="{BLUE}" stroke="{INK}" stroke-width="2.6"/>'
            f'<path d="M{x - 12} {y - 6} Q{x - 8} {y - 14} {x + 1} {y - 14}" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/>')


def bench(s):
    s.rect(0, 0, s.w, s.h, '#c9a676')
    for y in range(92, s.h, 92):
        s.line(0, y, s.w, y, '#a98453', 2)


def grid(x, y, columns, rows, gap=82):
    return lambda r, c: (x + (c - (columns + 1) / 2) * gap, y + (r - (rows + 1) / 2) * gap)


TEXT = {
    'en': dict(order='Nora shows a paper with an order to Oliver and Alice, who stand at the workbench', words=('12 eggs', 'no empty nest'), fives='Pegs stand in rows of five on the bench, and the last row is shorter', chalk='A chalk line goes round the pegs, with a chalk ring for each nest',
               hop='The last peg of the first row and the last peg of the second row hop into the third row', tray='A tray with three rows of four nests, full of eggs', sixes='The pegs stand in two rows', eaten='The tray with three rows of four nests stands in the window of the bakery, and one nest is empty',
               beans='Seven beans lie in rows of three on a cloth'),
    'vi': dict(order='Cô Nora cho Oliver và Alice, đang đứng bên bàn thợ, xem tờ giấy đặt khay', words=('12 quả trứng', 'không ổ nào trống'), fives='Chốt đứng trên bàn mỗi hàng năm chiếc, hàng cuối ngắn hơn', chalk='Một đường phấn bao quanh chỗ chốt, mỗi ổ trứng là một vòng phấn',
               hop='Chiếc chốt cuối hàng một và chiếc chốt cuối hàng hai nhảy xuống hàng ba', tray='Khay ba hàng, mỗi hàng bốn ổ, đầy trứng', sixes='Chốt đứng thành hai hàng', eaten='Khay ba hàng, mỗi hàng bốn ổ, bày trong cửa sổ tiệm bánh, có một ổ trống',
               beans='Bảy hạt đậu xếp trên khăn, mỗi hàng ba hạt'),
}


def draw(lang, t, num):
    # 1: the order
    s = Sheet(700, 410)
    hall(s, 340, behind=False)
    s.add(guest('nora', 560, 352, 1.65, -1, 28), kit.person('oliver', 120, 352, 1.75, 1, -50), kit.person('alice', 232, 352, 1.75, 1, -50))
    s.rect(290, 92, 200, 112, '#fffaf0', DARK, 2.4, r=4)
    s.text(390, 142, t['words'][0], size=26, bold=True)
    s.text(390, 180, t['words'][1], size=19)
    table(s, 350, 400, 660, 118)
    s.save('01', lang, t['order'])

    # 2: rows of five
    s = Sheet(700, 310)
    bench(s)
    at = grid(350, 155, 5, 3)
    for place in FIVES:
        s.add(peg(*at(*place)))
    s.save('02', lang, t['fives'])

    # 3: the chalk line
    s = Sheet(700, 310)
    bench(s)
    a, b = at(1, 1)
    s.rect(a - 44, b - 44, 4 * 82 + 88, 2 * 82 + 88, 'none', CHALK, 5, r=12)
    for place in rows_of(15, 5):
        x, y = at(*place)
        s.add(f'<circle cx="{x}" cy="{y}" r="32" fill="none" stroke="{CHALK}" stroke-width="3.4"/>')
    for place in FIVES:
        s.add(peg(*at(*place)))
    s.save('03', lang, t['chalk'])

    # 4: two pegs hop
    s = Sheet(700, 320)
    bench(s)
    at = grid(330, 158, 5, 3)
    for old, new in MOVES.items():
        (x1, y1), (x2, y2) = at(*old), at(*new)
        s.add(f'<circle cx="{x1}" cy="{y1}" r="22" fill="none" stroke="{INK}" stroke-width="2.6" stroke-dasharray="6 6"/>')
        # the peg of row 1 flies round the outside, and the peg of row 2 slips between the two rows
        if old[0] == 1:
            s.path(f'M{x1 + 28} {y1} Q{x1 + 118} {y1 + 130} {x2 + 42} {y2 + 8}', stroke='#9f2f12', width=5, opacity=0, extra='stroke-linecap="round" stroke-dasharray="1 10"')
            s.poly([(x2 + 27, y2 + 8), (x2 + 48, y2 - 3), (x2 + 48, y2 + 19)], fill='#9f2f12')
        else:
            s.path(f'M{x1 - 24} {y1 + 14} Q{x1 - 50} {y1 + 42} {x1 - 90} {y1 + 41} T{x2 + 20} {y2 - 34}', stroke='#9f2f12', width=5, opacity=0, extra='stroke-linecap="round" stroke-dasharray="1 10"')
            s.poly([(x2 + 11, y2 - 22), (x2 + 14, y2 - 46), (x2 + 32, y2 - 31)], fill='#9f2f12')
    for place in FIVES:
        s.add(peg(*at(*MOVES.get(place, place))))
    s.save('04', lang, t['hop'])

    # 5: the tray for the baker
    s = Sheet(700, 330)
    cloth(s)
    tray(s, 350, 165, 3, 4, k=1.6)
    s.save('05', lang, t['tray'])

    # 6: rows of six
    s = Sheet(700, 240)
    bench(s)
    at = grid(350, 120, 6, 2)
    for place in SIXES:
        s.add(peg(*at(*place)))
    s.save('06', lang, t['sixes'])

    # 7: in the window of the bakery
    s = Sheet(700, 420)
    s.rect(0, 0, 700, 420, '#e9b98a')
    for i, y in enumerate(range(0, 420, 30)):
        s.line(0, y, 700, y, '#d39e6c', 2)
        for x in range(30 + 45 * (i % 2), 700, 90):
            s.line(x, y, x, y + 30, '#d39e6c', 2)
    assert tray_size(3, 4, 1.35)[0] < 308 < tray_size(2, 6, 1.35)[0]      # the long tray does not fit into the narrow window
    s.rect(190, 70, 320, 300, '#fdf3dc', DARK, 12, r=6)
    for i in range(8):
        s.path(f'M{178 + 43 * i} 40 h43 v44 q-21.5 30 -43 0 Z', fill='#cf4a3c' if i % 2 else '#fffaf0', stroke=DARK, width=2)
    eleven = [place for place in FOURS if place != (2, 3)]
    assert len(eleven) == 11
    tray(s, 350, 232, 3, 4, k=1.35, eggs=set(eleven))
    s.rect(176, 364, 348, 18, '#b98f5e', DARK, 2.4, r=3)
    s.save('07', lang, t['eaten'])

    # 8: now you
    s = Sheet(700, 320)
    cloth(s, '#e9d7e6')
    at = grid(350, 160, 3, 3, 88)
    for r, c in rows_of(7, 3):
        x, y = at(r, c)
        s.add(f'<g transform="translate({x} {y}) rotate({(r * 37 + c * 53) % 60 - 30}) scale(1.25)"><path d="M-20 -3 C-20 -16 20 -16 20 -3 C20 12 8 13 0 8 C-8 13 -20 12 -20 -3 Z" fill="#f3e9d2" stroke="{DARK}" stroke-width="2.2"/><path d="M-5 5 q5 4 10 0" fill="none" stroke="#6f4323" stroke-width="2.6"/></g>')
    s.save('08', lang, t['beans'])


both(draw, TEXT)
