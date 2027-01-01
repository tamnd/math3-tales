"""The pictures of S3 2.1: fifteen pegs lie all over the bench, then they stand in a board with 3 rows of 5, and at the end they are a fence.

LOOSE is the place of each loose peg. TAKEN are the holes that Oliver empties. The asserts compare them with the words of the tale.
"""
import kit
from market import DARK, GOLD, HOLLOW, INK, LIGHT, cloth, guest, hall, label, table
from sheet import Sheet, both

BLUE, BODY, GAP = '#3f78b5', '#e3b77c', 66
ROWS, COLUMNS = 3, 5
HOLES = [(r, c) for r in range(1, ROWS + 1) for c in range(1, COLUMNS + 1)]
LOOSE = [(70, 70, 20), (176, 118, -50), (262, 62, 75), (356, 104, 10), (452, 58, -35), (78, 196, 80), (172, 232, 15), (268, 176, -20), (352, 232, 60), (440, 172, 100), (540, 226, -10), (96, 312, -30), (232, 316, 40), (372, 330, -5), (492, 318, 50)]
SAID = (14, 15, 16)
TAKEN = HOLES[:8]                                                     # the first row, and three pegs of the second one
SACK = [(528, 120, 10), (606, 106, 70), (652, 164, -20), (548, 186, -60), (614, 210, 25), (540, 256, 5), (646, 274, 80), (590, 300, -35)]

assert len(LOOSE) == len(HOLES) == ROWS * COLUMNS == 15 == SAID[1]
assert all((a - c) ** 2 + (b - d) ** 2 > 66 ** 2 for i, (a, b, _) in enumerate(LOOSE) for c, d, _ in LOOSE[:i])
assert len(TAKEN) == len(SACK) == ROWS + COLUMNS == 8 and len(HOLES) - len(TAKEN) == 7


def peg(x, y, turn=0, k=1.0):
    """A wooden peg that lies there: a stick with a blue head, 58 long."""
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M-12 -7 H24 L30 -3 V3 L24 7 H-12 Z" fill="{BODY}"/>'
            f'<circle cx="-16" cy="0" r="13" fill="{BLUE}"/><path d="M-23 -4 Q-20 -9 -15 -9" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/></g>')


def board(s, x, y, pegs, gap=GAP, rows=ROWS, columns=COLUMNS):
    """A board with holes from above. pegs: the holes that have a peg. Returns at(row, column)."""
    at = lambda r, c: (x + (c - (columns + 1) / 2) * gap, y + (r - (rows + 1) / 2) * gap)
    w, h = columns * gap + 24, rows * gap + 24
    s.rect(x - w / 2, y - h / 2, w, h, LIGHT, DARK, 3, r=8)
    for r in range(1, rows + 1):
        for c in range(1, columns + 1):
            a, b = at(r, c)
            if (r, c) in pegs:
                s.add(f'<circle cx="{a}" cy="{b}" r="19" fill="{BLUE}" stroke="{INK}" stroke-width="2.4"/><path d="M{a - 10} {b - 5} Q{a - 7} {b - 12} {a + 1} {b - 12}" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round"/>')
            else:
                s.add(f'<circle cx="{a}" cy="{b}" r="10" fill="{HOLLOW}" stroke="{DARK}" stroke-width="2"/>')
    return at


def pencil(x, y, turn, long):
    """One of the two pencils of Nora, large, from its pink end at (x, y). turn: 0 is to the right, 90 is up."""
    return (f'<g transform="translate({x} {y}) rotate({-turn})" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"><path d="M0 -14 H{long - 44} L{long} 0 L{long - 44} 14 H0 Z" fill="{GOLD}"/><path d="M{long - 44} -14 L{long} 0 L{long - 44} 14 Z" fill="#f6e0b8"/>'
            f'<path d="M{long - 13} -4 L{long} 0 L{long - 13} 4 Z" fill="{INK}"/><path d="M0 -14 h22 v28 h-22 Z" fill="#e58f8f"/></g>')


def saw(x, y, turn=0, k=1.0):
    teeth = 'L'.join(f'{130 - 10 * i} {12 if i % 2 else 20}' for i in range(14))
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"><path d="M0 -18 L130 4 L{teeth} L0 20 Z" fill="#c3d0d6"/>'
            '<path d="M6 -26 H-34 Q-52 -24 -48 0 Q-46 24 -30 28 H6 Z" fill="#b9763f"/><path d="M-8 -12 H-28 Q-36 -8 -34 2 Q-32 14 -24 14 H-8 Z" fill="#dcc098"/></g>')


TEXT = {
    'en': dict(loose='Wooden pegs with blue heads lie all over a workbench beside a saw', three='Oliver holds up a slip with 14, Alice one with 15, and Nora one with 16; Nora has a pencil behind each ear',
               start='A board with three rows of five holes; six pegs stand in it, and the others lie below', full='The board with a peg in each hole', pencils='One pencil lies across below the last row of the board, and another stands beside a column',
               eight='Eight pegs lie beside the board, and some pegs still stand in it', ring='The full board; a red line goes round each of the three rows, and a yellow line goes round the first column', fence='Pegs stand in a line as a fence in front of a strawberry plant, and a black cat sleeps between the fence and the plant', beans='Beans lie in rows on a cloth between two spoons'),
    'vi': dict(loose='Những chiếc chốt gỗ đầu xanh nằm lung tung trên bàn thợ, cạnh một chiếc cưa', three='Oliver giơ mảnh giấy ghi 14, Alice giơ 15, cô Nora giơ 16; mỗi bên tai cô Nora cài một chiếc bút chì',
               start='Tấm ván có ba hàng, mỗi hàng năm lỗ; sáu chiếc chốt đã cắm vào, số còn lại nằm bên dưới', full='Tấm ván lỗ nào cũng có chốt', pencils='Một chiếc bút chì nằm ngang dưới hàng cuối cùng của tấm ván, chiếc kia đứng cạnh một cột',
               eight='Tám chiếc chốt nằm cạnh tấm ván, trên ván vẫn còn chốt', ring='Tấm ván đầy chốt; ba vạch đỏ khoanh ba hàng, một vạch vàng khoanh cột đầu tiên', fence='Chốt cắm thành một hàng rào trước khóm dâu tây, mèo đen ngủ giữa hàng rào và khóm dâu', beans='Hạt đậu xếp thành hàng trên khăn, cạnh hai chiếc thìa'),
}


def draw(lang, t, num):
    # 1: how many?
    s = Sheet(700, 390)
    s.rect(0, 0, 700, 390, '#dcc098')
    for y in (96, 194, 292):
        s.line(0, y, 700, y, '#b9986a', 2)
    for x, y, turn in LOOSE:
        s.add(peg(x, y, turn))
    s.add(saw(628, 92, 78, 1.15))
    s.save('01', lang, t['loose'])

    # 2: three people, three numbers
    s = Sheet(700, 400)
    hall(s, 340)
    people = ((150, 'oliver', SAID[0]), (350, 'alice', SAID[1]), (540, 'nora', SAID[2]))
    for x, who, _ in people:
        s.add(guest('nora', x, 352, 1.65, -1, -50) if who == 'nora' else kit.person(who, x, 352, 1.75, 1, -50))
    table(s, 350, 392, 660, 110)
    for x, _, said in people:
        label(s, x, 318, num(said), 32, 92)
    s.save('02', lang, t['three'])

    # 3: the first six pegs stand
    s = Sheet(700, 470)
    cloth(s)
    board(s, 350, 150, HOLES[:6])
    rest = [(64 + 72 * i + (36 if row else 0), 318 + 82 * row, (-35, 20, 70, -60, 10)[(i + 2 * row) % 5]) for row, n in ((0, 5), (1, 4)) for i in range(n)]
    rest = [(x * 1.35 + 20, y, turn) for x, y, turn in rest]
    assert 6 + len(rest) == 15
    for place in rest:
        s.add(peg(*place))
    s.save('03', lang, t['start'])

    # 4: all of them
    s = Sheet(700, 290)
    cloth(s)
    board(s, 350, 145, HOLES)
    s.save('04', lang, t['full'])

    # 5: the two pencils
    s = Sheet(700, 360)
    cloth(s)
    board(s, 380, 145, HOLES)
    s.add(pencil(216, 296, 0, 328), pencil(166, 244, 90, 198))
    s.save('05', lang, t['pencils'])

    # 6: eight pegs for Oliver
    s = Sheet(700, 390)
    cloth(s)
    board(s, 220, 195, set(HOLES) - set(TAKEN))
    s.add('<path d="M462 70 Q572 44 668 82 Q680 200 664 328 Q572 354 466 330 Q446 200 462 70 Z" fill="#e7a24a" stroke="#8a5a1c" stroke-width="3"/>')
    for x, y, turn in SACK:
        s.add(peg((x - 590) * .92 + 566, y, turn))
    s.save('06', lang, t['eight'])

    # 7: three rows, and each one begins in the first column
    s = Sheet(700, 290)
    cloth(s)
    at = board(s, 350, 145, HOLES)
    for r in range(1, ROWS + 1):
        x, y = at(r, 1)
        s.rect(x - 27, y - 27, (COLUMNS - 1) * GAP + 54, 54, 'none', '#cf4a3c', 4, r=27)
    x, y = at(1, 1)
    s.rect(x - 34, y - 34, 68, (ROWS - 1) * GAP + 68, 'none', '#e0a300', 7, r=30)
    s.save('07', lang, t['ring'])

    # 8: the fence
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#e4f1f2')
    s.path('M0 190 Q200 160 400 186 T700 176 V330 H0 Z', fill='#b3cf99')
    s.path('M40 300 Q50 214 350 208 Q650 214 660 300 Z', fill='#9a6a3e', stroke=DARK, width=2)
    leaf = lambda x, y, turn: f'<g transform="translate({x} {y}) rotate({turn})"><path d="M0 0 C-26 -16 -22 -50 0 -58 C22 -50 26 -16 0 0 Z" fill="#4f8a5b" stroke="#2f5e36" stroke-width="2"/><path d="M0 -4 V-48" stroke="#2f5e36" stroke-width="1.6"/></g>'
    for x, y, turn in ((470, 232, -70), (480, 226, -40), (500, 222, -8), (520, 226, 30), (532, 232, 66)):
        s.add(leaf(x, y, turn))
    for x, y in ((450, 236), (556, 234), (512, 244)):
        s.add(f'<g transform="translate({x} {y})"><path d="M-11 -8 Q0 -16 11 -8 Q10 8 0 14 Q-10 8 -11 -8 Z" fill="#cf4a3c" stroke="#7c231a" stroke-width="1.8"/><path d="M-8 -10 L0 -5 L8 -10" fill="none" stroke="#2f5e36" stroke-width="3"/></g>')
    s.add('<g transform="translate(262 240)" stroke="#111" stroke-width="2" stroke-linejoin="round"><path d="M-92 0 C-100 -50 -30 -66 30 -52 C70 -44 88 -20 84 0 Z" fill="#26241f"/><path d="M84 -2 C60 14 0 12 -36 2" fill="none" stroke="#26241f" stroke-width="13" stroke-linecap="round"/>'
          '<path d="M-116 -22 L-112 -54 L-94 -42 H-74 L-58 -54 L-54 -22 Q-60 2 -86 2 Q-112 2 -116 -22 Z" fill="#26241f"/><path d="M-104 -20 q6 6 12 0 M-78 -20 q6 6 12 0" fill="none" stroke="#f6d66b" stroke-width="2.6" stroke-linecap="round"/><path d="M-88 -11 h6 l-3 4 Z" fill="#e58f8f" stroke="none"/></g>')
    fence = [70 + 40 * i for i in range(ROWS * COLUMNS)]
    assert len(fence) == 15
    for x in fence:
        s.add(f'<path d="M{x - 7} 308 V262 H{x + 7} V308 Z" fill="{BODY}" stroke="{INK}" stroke-width="2"/><circle cx="{x}" cy="254" r="12" fill="{BLUE}" stroke="{INK}" stroke-width="2"/>')
    s.path('M0 306 Q350 296 700 306 V330 H0 Z', fill='#8fbd78')
    s.save('08', lang, t['fence'])

    # 9: now you
    s = Sheet(700, 360)
    cloth(s, '#e9d7e6')
    for r, c in HOLES:
        x, y = 240 + 78 * (c - 1), 66 + 76 * (r - 1)
        s.add(f'<g transform="translate({x} {y}) rotate({(r * 37 + c * 53) % 60 - 30})"><path d="M-20 -3 C-20 -16 20 -16 20 -3 C20 12 8 13 0 8 C-8 13 -20 12 -20 -3 Z" fill="#f3e9d2" stroke="{DARK}" stroke-width="2.2"/><path d="M-5 5 q5 4 10 0" fill="none" stroke="#6f4323" stroke-width="2.6"/></g>')
    spoon = lambda x, y, turn, long: f'<g transform="translate({x} {y}) rotate({turn})"><path d="M0 0 H{long}" stroke="{INK}" stroke-width="13" stroke-linecap="round"/><path d="M0 0 H{long}" stroke="#c98f4e" stroke-width="8" stroke-linecap="round"/><ellipse cx="-20" cy="0" rx="30" ry="19" fill="#c98f4e" stroke="{INK}" stroke-width="2.4"/></g>'
    s.add(spoon(258, 306, 0, 270), spoon(140, 74, 90, 140))
    s.save('09', lang, t['beans'])


both(draw, TEXT)
