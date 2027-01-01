"""The pictures of S1 9.2: the cupboard with its hundred boxes, and the way down and across to box 64.

WAY is the way of Alice. The asserts check it against the rows of ten.
"""
import kit
from landing import CREAM, DARK, INK, RUST, WOOD, cupboard, ferry_side, guest, harbour
from sheet import Sheet, both

WAY = [1, 11, 21, 31, 41, 51, 61, 62, 63, 64]
WALL = '#f6ecd8'
OPENED = {1: 'shoe', 2: 'spoon', 3: 'tooth'}

assert divmod(64 - 1, 10) == (6, 3)                                                # the 7th row and the 4th column
assert [b - a for a, b in zip(WAY, WAY[1:], strict=False)] == [10] * 6 + [1] * 3   # six steps down and three across
assert 60 % 10 == 0 and (60 - 1) // 10 + 1 == 6                                    # the last box of the 6th row


def piece(s, x, y, size, rows, show, mark=None, text=None, plain=(), torn=''):
    """A part of the cupboard, large. rows is a list of rows of numbers; show is the set of numbers that are written.

    torn names the sides on which the cupboard goes on: l, r, t, b. There one sees a strip of the next doors, and the picture ends with a torn edge. Returns the middle of each box."""
    at, more = {}, round(size * .4)
    wide, high = size * len(rows[0]), size * len(rows)
    left, right = x - (more if 'l' in torn else 7), x + wide + (more if 'r' in torn else 7)
    top, low = y - (more if 't' in torn else 7), y + high + (more if 'b' in torn else 7)
    s.rect(left, top, right - left, low - top, WOOD, DARK, 2.5, r=0 if torn else 5)
    for i in range(-('t' in torn), len(rows) + ('b' in torn)):                      # the strips of the next doors, without numbers
        for j in range(-('l' in torn), len(rows[0]) + ('r' in torn)):
            if not (0 <= i < len(rows) and 0 <= j < len(rows[0])):
                x1, x2 = max(x + size * j + 2, left), min(x + size * (j + 1) - 2, right)
                y1, y2 = max(y + size * i + 2, top), min(y + size * (i + 1) - 2, low)
                s.rect(x1, y1, x2 - x1, y2 - y1, CREAM, DARK, 1.4)
    for side in torn:
        steps = 2 * len(rows if side in 'lr' else rows[0])
        a, b = (top, low) if side in 'lr' else (left, right)
        teeth = [(a - 2 + (b - a + 4) * k / (2 * steps), (0, 8)[k % 2]) for k in range(2 * steps + 1)]
        edge = {'l': lambda p, d: (left + d, p), 'r': lambda p, d: (right - d, p), 't': lambda p, d: (p, top + d), 'b': lambda p, d: (p, low - d)}[side]
        s.poly([*(edge(p, d) for p, d in teeth), edge(teeth[-1][0], -4), edge(teeth[0][0], -4)], fill=WALL)
        s.poly([edge(p, d) for p, d in teeth], stroke=DARK, width=1.4, closed=False)
    for i, row in enumerate(rows):
        for j, n in enumerate(row):
            at[n] = x + size * (j + .5), y + size * (i + .5)
            s.rect(x + size * j + 2, y + size * i + 2, size - 4, size - 4, (mark or {}).get(n, CREAM), DARK, 1.4, r=4)
            if n not in show and n not in plain:
                s.dot(x + size * (j + .5), y + size * (i + .8), DARK, size * .05)   # only the knob of the door
            if n in show:
                s.text(at[n][0], at[n][1] + (text or size * .42) * .36, str(n), size=text or round(size * .42), bold=True)
    return at


def thing(name, x, y, k=1.0, look=1):
    """One found thing, about 80 wide, with its middle at (x, y)."""
    body = {
        'shoe': '<path d="M-38 -22 Q-26 -16 -12 -24 Q4 -4 30 0 Q42 4 40 18 H-40 Q-42 0 -38 -22 Z" fill="#cf4a3c"/><path d="M-41 18 H41 V25 H-41 Z" fill="#3b3a36"/><path d="M-8 -14 l8 -6 M0 -8 l8 -7 M9 -3 l6 -7" stroke="#fff" stroke-width="3"/>',
        'spoon': '<path d="M-6 2 L38 -20" fill="none" stroke="#3b3a36" stroke-width="9"/><path d="M-6 2 L38 -20" fill="none" stroke="#b9c6cc" stroke-width="5"/><ellipse cx="-20" cy="8" rx="20" ry="12" transform="rotate(-25 -20 8)" fill="#b9c6cc"/>',
        'tooth': '<path d="M-44 -22 H44 V-8 H-44 Z' + ''.join(f'M{x} -8 V18' for x in (-40, -28, -16, 16, 28, 40)) + '" fill="none" stroke="#a08a6a" stroke-width="1.6" stroke-dasharray="3 5"/><path d="M-6 -10 H6 L3 26 H-3 Z" fill="#e0a35a"/>',   # only the tooth is there; the comb is gone
        'whistle': '<path d="M-14 -16 H40 V2 H10 A20 20 0 1 1 -14 -16 Z" fill="#f2c230"/><circle cx="-10" cy="4" r="8" fill="#fffaf0"/><path d="M12 -16 V-4 H20 V-16" fill="#3b3a36"/><circle cx="-34" cy="-6" r="6" fill="none"/>',
    }[name]
    return f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round">{body}</g>'


def hop(s, a, b, colour=RUST, width=4):
    """One step from box to box: a dotted line with an arrow head."""
    (x1, y1), (x2, y2) = a, b
    s.line(x1, y1, x2 - 8 * (x2 > x1), y2 - 8 * (y2 > y1), CREAM, width + 4)
    s.arrow(x1, y1, x2, y2, colour, width, head=15)


TEXT = {
    'en': dict(ferry='The ferry lies at the landing with passengers on board. In front is an open book with a picture of a whistle and the number 64', whole='The cupboard with a hundred boxes in ten rows of ten. Box 1 is at the top left. Oliver and Flora stand beside it',
               opened='The first five boxes, large. Box 1 has a shoe in it, box 2 a spoon and box 3 one tooth of a comb, and a dotted line shows the comb that is gone. Boxes 4 and 5 are shut, and the cupboard goes on', edge='The left edge of the cupboard. The first doors say 1, 11 and 21, and the doors below them show no number. Alice stands at the left and points at them',
               rows='Two long rows of the cupboard. The upper one goes from 51 to 60. The doors of the lower one show no number', way='The cupboard with a hundred boxes. Arrows go from 1 down the left edge to 61 and then across to 64, where the whistle lies. Oliver stands on a ladder beside the second row',
               twelve='Box 12 is open, and a shoe lies in it. Oliver stands before it with another shoe under the box. Through the window one sees the ferry go', chart='The chart with the numbers from 1 to 100 in ten rows'),
    'vi': dict(ferry='Con đò chở khách đậu ở bến. Phía trước là quyển sổ mở, có hình cái còi và số 64', whole='Chiếc tủ có một trăm ngăn, xếp thành mười hàng ngang, mỗi hàng mười ngăn. Ngăn 1 ở góc trên bên trái. Oliver và cô Flora đứng bên cạnh',
               opened='Năm ngăn đầu tiên, vẽ to. Ngăn 1 có chiếc giày, ngăn 2 có cái thìa, ngăn 3 có một cái răng lược, nét chấm vẽ chiếc lược không còn ở đó. Ngăn 4 và ngăn 5 đóng, tủ còn kéo dài nữa', edge='Mép trái của chiếc tủ. Ba cánh cửa trên cùng ghi 1, 11 và 21, các cánh cửa bên dưới chưa thấy số. Alice đứng bên trái, chỉ tay vào đó',
               rows='Hai hàng ngang dài của chiếc tủ. Hàng trên đi từ 51 đến 60. Các cánh cửa ở hàng dưới chưa thấy số', way='Chiếc tủ một trăm ngăn. Các mũi tên đi từ 1 xuống theo mép trái đến 61, rồi sang ngang đến 64, nơi có cái còi. Oliver đứng trên thang, cạnh hàng thứ hai',
               twelve='Ngăn 12 mở, bên trong có một chiếc giày. Oliver đứng trước ngăn, bên dưới là một chiếc giày nữa. Ngoài cửa sổ, con đò đang đi', chart='Bảng các số từ 1 đến 100, xếp thành mười hàng ngang'),
}


def draw(lang, t, num):
    # 1: the ferry waits
    s = Sheet(700, 400)
    harbour(s)
    s.add(guest('flora', 490, 172, .95, 1, -20), kit.person('alice', 580, 172, .9, -1), kit.person('oliver', 420, 172, .9, 1))
    s.add(ferry_side(190, 292, 1.25, 5))
    s.path('M400 236 Q470 222 540 240 Q610 222 680 236 V372 Q610 358 540 376 Q470 358 400 372 Z', fill='#fffdf7', stroke=DARK, width=3)
    s.line(540, 240, 540, 376, DARK, 2)
    s.add(thing('whistle', 466, 298, 1.1))
    s.text(610, 324, '64', size=68, bold=True)
    s.save('01', lang, t['ferry'])

    # 2: the whole cupboard
    s = Sheet(700, 540)
    s.rect(0, 0, 700, 540, '#f6ecd8')
    s.rect(0, 496, 700, 44, '#d9c09a')
    cupboard(s, 22, 20, 48, text=21)
    s.add(kit.person('oliver', 560, 516, 1.55, -1, 62), guest('flora', 642, 510, 1.75, -1, -40))
    s.save('02', lang, t['whole'])

    # 3: Oliver opens the first boxes
    s = Sheet(700, 204)
    s.rect(0, 0, 700, 204, WALL)
    at = piece(s, 22, 20, 124, [[1, 2, 3, 4, 5]], {4, 5}, dict.fromkeys(OPENED, '#d8bf98'), text=50, plain=OPENED, torn='rb')
    for n, name in OPENED.items():
        x, y = at[n]
        s.add(thing(name, x, y + 18, 1.1))
        s.text(x - 42, y - 28, str(n), size=30, bold=True)
    s.save('03', lang, t['opened'])

    # 4: the left edge
    s = Sheet(700, 458)
    s.rect(0, 0, 700, 458, WALL)
    rows = [[10 * i + 1, 10 * i + 2, 10 * i + 3] for i in range(6)]
    at = piece(s, 390, 20, 66, rows, {n for row in rows[:3] for n in row}, text=30, torn='rb')
    for i in range(5):
        y = at[rows[i][0]][1]
        s.path(f'M376 {y} q-44 33 -6 60', stroke=RUST, width=4, opacity=0, extra='stroke-linecap="round"')
        s.poly([(377, y + 66), (360, y + 63), (371, y + 50)], fill=RUST)
    s.add(kit.person('alice', 190, 430, 2.6, 1, 8))
    s.save('04', lang, t['edge'])

    # 5: two rows, large
    s = Sheet(700, 204)
    s.rect(0, 0, 700, 204, WALL)
    upper, lower = list(range(51, 61)), list(range(61, 71))
    piece(s, 20, 36, 66, [upper, lower], set(upper), {60: '#fbdc86'}, text=30, torn='tb')
    s.save('05', lang, t['rows'])

    # 6: the way to box 64
    s = Sheet(700, 500)
    s.rect(0, 0, 700, 500, '#f6ecd8')
    at = cupboard(s, 110, 10, 48, mark=dict.fromkeys(WAY, '#fbdc86'), text=21, show=set(range(1, 101)) - {64})
    for a, b in zip(WAY, WAY[1:], strict=False):
        (x1, y1), (x2, y2) = at(a), at(b)
        down = x1 == x2
        s.arrow(x1 + (-17 if down else 15), y1 + (12 if down else 17), x2 + (-17 if down else -15), y2 - (14 if down else -17), RUST, 3.4, head=12)
    s.add(thing('whistle', *at(64), .5), kit.person('alice', 650, 486, 1.4, -1, 62))
    for x in (36, 86):
        s.line(x, 170, x, 490, DARK, 5)                                             # Oliver stands on a ladder, for he is still in the second row
    for y in range(190, 480, 40):
        s.line(36, y, 86, y, DARK, 4)
    s.add(kit.person('oliver', 56, 190, 1.4, 1, 0))
    s.save('06', lang, t['way'])

    # 7: box twelve
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#f6ecd8')
    s.rect(0, 318, 700, 42, '#d9c09a')
    at = piece(s, 30, 24, 114, [[1, 2, 3], [11, 12, 13]], {1, 2, 3, 11, 13}, {12: '#d8bf98'}, text=44, plain={12}, torn='rb')
    x, y = at[12]
    s.add(thing('shoe', x, y + 16, 1.05, -1), thing('shoe', 470, 306, 1.05))
    s.text(x - 32, y - 26, '12', size=28, bold=True)
    s.add(kit.person('oliver', 560, 336, 1.7, -1, 30))
    s.rect(480, 20, 200, 110, '#dff0f4', DARK, 5)
    s.rect(483, 86, 194, 41, '#9dcbd8')
    s.add(ferry_side(580, 92, .5, 5))
    s.save('07', lang, t['twelve'])

    # 8: the chart for the table
    s = Sheet(700, 700)
    at = cupboard(s, 15, 15, 67, text=30)
    assert at(100) == (15 + 67 * 9.5, 15 + 67 * 9.5) and at(64) == (15 + 67 * 3.5, 15 + 67 * 6.5)
    s.save('08', lang, t['chart'])


both(draw, TEXT)
