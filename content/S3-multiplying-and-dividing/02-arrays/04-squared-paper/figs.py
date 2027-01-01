"""The pictures of S3 2.4: a tray on squared paper, the lines that Oliver counted, the small tray that Nora built, and one dot in each square.

DRAWN is what stands on the paper, and WANTED is what Oliver wanted. A drawing with r rows and c columns has r + 1 lines across and c + 1 lines down.
"""
from market import CREAM, DARK, GOLD, INK, RUST, SMALL, cloth, egg, squares, tray
from sheet import Sheet, both

WANTED, SIZE = SMALL, 62
DRAWN = (WANTED[0] - 1, WANTED[1] - 1)                                 # he counted 3 lines and 5 lines
HOME, LAID = (2, 4), 5                                              # the paper at home, and the beans that somebody laid in a row
PAINTS = ('#cf4a3c', '#f0a13a', '#f3d13c', '#6aa84f', '#2f8f9d', '#3f78b5', '#7a5aa6', '#3b3a36')
EGGS = WANTED[0] * WANTED[1]
NESTS = DRAWN[0] * DRAWN[1]
assert DRAWN == (2, 4) and EGGS == 15 and NESTS == 8 and EGGS - NESTS == 7 and LAID == HOME[1] + 1


def paper(s, x, y, rows, columns, size=SIZE, dots=False, around=1):
    """Squared paper with a tray drawn on it: pale squares round it, and thick pencil lines. Returns at(row, column) of the drawn tray."""
    w, h = (columns + 2 * around) * size, (rows + 2 * around) * size
    s.rect(x - w / 2 - 10, y - h / 2 - 10, w + 20, h + 20, CREAM, DARK, 2)
    for i in range(columns + 2 * around + 1):
        s.line(x - w / 2 + i * size, y - h / 2, x - w / 2 + i * size, y + h / 2, '#c3d3df', 1.8)
    for i in range(rows + 2 * around + 1):
        s.line(x - w / 2, y - h / 2 + i * size, x + w / 2, y - h / 2 + i * size, '#c3d3df', 1.8)
    at = squares(s, x, y, rows, columns, size, colour='#fff6d8', dots=dots, line='#fff6d8')
    a, b = x - columns * size / 2, y - rows * size / 2
    for i in range(columns + 1):
        s.line(a + i * size, b - 2, a + i * size, b + rows * size + 2, INK, 4.4)
    for i in range(rows + 1):
        s.line(a - 2, b + i * size, a + columns * size + 2, b + i * size, INK, 4.4)
    return at


def pencil(x, y, turn, long=150):
    return (f'<g transform="translate({x} {y}) rotate({-turn})" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"><path d="M0 0 L36 -11 H{long} V11 H36 Z" fill="{GOLD}"/><path d="M0 0 L36 -11 V11 Z" fill="#f6e0b8"/>'
            f'<path d="M0 0 L11 -3.4 V3.4 Z" fill="{INK}"/><path d="M{long - 18} -11 h18 v22 h-18 Z" fill="#e58f8f"/></g>')


def bean(x, y, turn=0, k=1.0):
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})"><path d="M-20 -3 C-20 -16 20 -16 20 -3 C20 12 8 13 0 8 C-8 13 -20 12 -20 -3 Z" fill="#f3e9d2" stroke="{DARK}" stroke-width="2.2"/><path d="M-5 5 q5 4 10 0" fill="none" stroke="#6f4323" stroke-width="2.6"/></g>')


TEXT = {
    'en': dict(first='A tray drawn with thick lines on squared paper, and a pencil', small='A tray with two rows of four nests, and eggs in a bowl beside it', left='The small tray is full, and eggs are left in the bowl',
               lines='The same drawing with the numbers 1 to 3 at the lines across and 1 to 5 at the lines down', dots='The same drawing with a dot in each square', new='A new drawing with three rows of five squares and a dot in each square',
               end='The new tray is full of eggs, and eight pots of paint stand in the small tray', home='A drawing on squared paper with two rows of four squares, and beside it beans in two rows of five'),
    'vi': dict(first='Chiếc khay vẽ nét đậm trên giấy kẻ ô vuông, cạnh đó là bút chì', small='Chiếc khay hai hàng, mỗi hàng bốn ổ, bên cạnh là một bát trứng', left='Khay nhỏ đã đầy, trong bát vẫn còn trứng',
               lines='Vẫn hình vẽ ấy, có số 1 đến 3 ghi ở các vạch ngang và số 1 đến 5 ghi ở các vạch dọc', dots='Vẫn hình vẽ ấy, mỗi ô vuông có một chấm', new='Hình vẽ mới có ba hàng, mỗi hàng năm ô vuông, mỗi ô một chấm',
               end='Khay mới đầy trứng, trong chiếc khay nhỏ có tám lọ màu', home='Hình vẽ trên giấy kẻ ô có hai hàng, mỗi hàng bốn ô, bên cạnh là đậu xếp hai hàng, mỗi hàng năm hạt'),
}


def bowl(s, x, y, n):
    """A bowl from above with n eggs that do not touch each other."""
    s.add(f'<circle cx="{x}" cy="{y}" r="132" fill="#dfe7ea" stroke="{INK}" stroke-width="2.6"/><circle cx="{x}" cy="{y}" r="118" fill="#8fa3ad" stroke="{INK}" stroke-width="1.6"/>')
    rows = {15: (3, 5, 4, 3), 7: (2, 3, 2)}[n]
    assert sum(rows) == n
    for i, m in enumerate(rows):
        for j in range(m):
            s.add(egg(x + (j - (m - 1) / 2) * 44, y + (i - (len(rows) - 1) / 2) * 52, 1.05, turn=(17 * i + 29 * j) % 50 - 25))


def draw(lang, t, num):
    # 1: what Oliver has drawn
    s = Sheet(700, 330)
    cloth(s)
    paper(s, 290, 165, *DRAWN)
    s.add(pencil(560, 220, 62))
    s.save('01', lang, t['first'])

    # 2 and 3: what Nora has built
    for name, title, inside in (('02', 'small', 0), ('03', 'left', NESTS)):
        s = Sheet(700, 310)
        cloth(s)
        tray(s, 210, 155, *DRAWN, k=1.55, eggs=inside)
        bowl(s, 540, 155, EGGS - inside)
        s.save(name, lang, t[title])

    # 4: what Oliver has counted
    s = Sheet(700, 370)
    cloth(s)
    at = paper(s, 350, 190, *DRAWN, size=70)
    (a, b), half = at(1, 1), 35
    for i in range(DRAWN[1] + 1):
        s.text(a - half + 70 * i, b - half - 18, num(i + 1), RUST, size=34, bold=True)
    for i in range(DRAWN[0] + 1):
        s.text(a - half - 24, b - half + 70 * i + 12, num(i + 1), '#2f6fb3', size=34, bold=True)
    s.save('04', lang, t['lines'])

    # 5: one dot in each square
    s = Sheet(700, 330)
    cloth(s)
    paper(s, 290, 165, *DRAWN, dots=True)
    s.add(pencil(560, 220, 62))
    s.save('05', lang, t['dots'])

    # 6: the new drawing
    s = Sheet(700, 400)
    cloth(s)
    paper(s, 290, 200, *WANTED, dots=True)
    s.add(pencil(562, 262, 62))
    s.save('06', lang, t['new'])

    # 7: both trays
    s = Sheet(700, 370)
    cloth(s)
    tray(s, 205, 185, *WANTED, k=1.45)
    at = tray(s, 545, 185, *DRAWN, k=1.3, eggs=0)
    assert len(PAINTS) == NESTS
    for i, paint in enumerate(PAINTS):
        x, y = at(i // DRAWN[1] + 1, i % DRAWN[1] + 1)
        s.add(f'<circle cx="{x}" cy="{y}" r="22" fill="#fffdf6" stroke="{INK}" stroke-width="2.4"/><circle cx="{x}" cy="{y}" r="16" fill="{paint}"/><path d="M{x - 9} {y - 4} Q{x - 6} {y - 10} {x + 1} {y - 10}" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-opacity=".8"/>')
    s.save('07', lang, t['end'])

    # 8: now you
    s = Sheet(700, 330)
    cloth(s, '#e9d7e6')
    paper(s, 190, 165, *HOME, size=52)
    for r in range(1, HOME[0] + 1):
        for c in range(1, LAID + 1):                                    # a bean for each line that goes down, and not for each square
            s.add(bean(412 + 60 * (c - 1), 165 + 70 * (r - 1.5), (r * 37 + c * 53) % 60 - 30))
    s.save('08', lang, t['home'])


both(draw, TEXT)
