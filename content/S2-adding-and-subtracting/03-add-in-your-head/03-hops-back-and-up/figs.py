"""The pictures of S2 3.3: 63 take away 28. Oliver hops back and stands on the answer. Alice hops up, and her answer is in her hops. A ribbon shows that both are 35."""
import sys
from pathlib import Path

import kit
from lane import BLUE, INK, RUST, basket, open_line, strips
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from orchard import grove, hops, jonas, ribbon, table_top  # noqa: E402

HAD, SOLD = 63, 28
LEFT = HAD - SOLD
BACK, UP = (20, 3, 5), (2, 30, 3)
assert LEFT == 35 and sum(BACK) == SOLD and sum(UP) == LEFT
DOWN = [63, 43, 40, 35]
RISE = [28, 30, 60, 63]
assert all(a - b == n for a, b, n in zip(DOWN, DOWN[1:], BACK, strict=False))
assert all(b - a == n for a, b, n in zip(RISE, RISE[1:], UP, strict=False))
SQUARES, AWAY = 41, 17
assert SQUARES - AWAY == 24 and [17 + 3, 20 + 20, 40 + 1] == [20, 40, 41] and 3 + 20 + 1 == 24
TREES = ((60, .95), (640, 1.0))

TEXT = {
    'en': dict(who='The line in the dust: Oliver stands on 35 and Alice stands on 63, and both lift an arm', back='From 63 Oliver makes a hop of 20, a hop of 3 and a hop of 5 to the left; question marks stand where he lands',
               up='From 28 Alice makes a hop of 2, a hop of 30 and a hop of 3 to the right and stands on 63; Oliver looks behind a basket', ribbon='A red ribbon lies on the line from 28 to 63, just as long as the hops of Alice; an arrow points to the start of the line',
               pulled='The ribbon begins at the start of the line, and its other end lies on 35, at the shoes of Oliver; the cat sits beside it', bars='Two equally long strips. In the upper one 28 are folded away at the right end, in the lower one 28 are folded away at the left end; on each open piece there is a question mark',
               home='Two paper strips with 41 squares each and a thick line after each ten; in the upper one the last 17 squares are grey, in the lower one the first 17'),
    'vi': dict(who='Đường kẻ trên đất: Oliver đứng ở số 35, Alice đứng ở số 63, cả hai cùng giơ tay', back='Từ 63 Oliver nhảy lùi 20, rồi 3, rồi 5 sang trái; chỗ đáp xuống có dấu hỏi',
               up='Từ 28 Alice nhảy tới 2, rồi 30, rồi 3 sang phải và đứng ở số 63; Oliver tìm phía sau cái giỏ', ribbon='Dải ruy băng đỏ nằm trên đường kẻ từ 28 đến 63, dài đúng bằng các bước nhảy của Alice; mũi tên chỉ về đầu đường kẻ',
               pulled='Ruy băng bắt đầu ở đầu đường kẻ, đầu kia nằm ở số 35, ngay dưới giày Oliver; con mèo ngồi bên cạnh', bars='Hai băng giấy dài bằng nhau. Băng trên gấp đi 28 ở đầu bên phải, băng dưới gấp đi 28 ở đầu bên trái; phần còn lại của mỗi băng có dấu hỏi',
               home='Hai băng giấy, mỗi băng 41 ô, cứ mười ô có một vạch đậm; băng trên tô xám 17 ô cuối, băng dưới tô xám 17 ô đầu'),
}


def line(s, y, marks, size=24, dust=True):
    return open_line(s, 50, y, 600, 0, 70, marks, size, dust)


def squares(s, x, y, n, grey, size=15.4, rows=3):
    for i in range(n):
        for j in range(rows):
            s.rect(x + size * i, y + size * j, size, size, '#b9bec2' if i in grey else '#fffdf7', '#8d9aa3', 1.1)
    for i in range(10, n, 10):
        s.line(x + size * i, y - 7, x + size * i, y + size * rows + 7, INK, 3)
        s.text(x + size * i, y + size * rows + 30, i, size=20, bold=True)
    s.rect(x, y, size * n, size * rows, 'none', INK, 2.4, opacity=0)


def draw(lang, t, num):
    s = Sheet(700, 360)
    grove(s, 120, TREES)
    at = line(s, 300, [LEFT, HAD], 28)
    s.add(kit.person('oliver', at(LEFT), 294, 1.45, 1, 50), kit.person('alice', at(HAD), 294, 1.45, -1, 50), jonas(150, 290, 1.15))
    s.save('01', lang, t['who'])

    s = Sheet(700, 340)
    grove(s, 110, TREES)
    at = line(s, 270, {63: 63, 43: '?', 40: '?', 35: '?'}, 26)
    hops(s, at, DOWN, 270, BLUE)
    s.add(kit.person('oliver', at(LEFT) - 40, 264, 1.25, -1))
    s.save('02', lang, t['back'])

    s = Sheet(700, 370)
    grove(s, 120, TREES)
    at = line(s, 285, {28: 28, 30: '', 60: '', 63: 63}, 26)
    hops(s, at, RISE, 285, RUST)
    s.add(kit.person('alice', at(HAD) + 42, 280, 1.25, -1), kit.person('oliver', 92, 262, 1.2, 1, -10), basket(162, 276, .62, 'round', heaped=3), kit.cat(228, 352, .95, '#26241f', -1))
    s.save('03', lang, t['up'])

    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, '#ecdcb4', r=16)
    at = line(s, 190, {0: '', 28: 28, 63: 63}, 28, False)
    ribbon(s, at(SOLD), at(HAD), 190)
    hops(s, at, RISE, 178, RUST)
    s.path(f'M{at(26)} 130 Q{at(14)} 96 {at(3)} 142', stroke=INK, width=4, opacity=0, extra='stroke-linecap="round"')
    s.poly([(at(1.6), 156), (at(1.2), 136), (at(4), 142)], fill=INK)
    s.text(at(14), 96, '?', size=34, bold=True)
    s.save('04', lang, t['ribbon'])

    s = Sheet(700, 370)
    grove(s, 120, TREES)
    at = line(s, 285, {0: '', LEFT: LEFT, SOLD: '', HAD: HAD}, 28)
    ribbon(s, at(0), at(LEFT), 285)
    s.add(kit.person('oliver', at(LEFT) + 4, 274, 1.35, 1, -50), kit.person('alice', at(HAD) - 60, 280, 1.35, -1), kit.cat(at(9), 275, 1.1, '#26241f', 1))
    s.save('05', lang, t['pulled'])

    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#dce8c4', r=16)
    u = 8.6
    strips(s, 116, 46, [LEFT, SOLD], u, ['?', str(SOLD)], h=66, folded=(1,), colours=(0, 0), size=32)
    strips(s, 116, 186, [SOLD, LEFT], u, [str(SOLD), '?'], h=66, folded=(0,), colours=(0, 0), size=32)
    s.add(kit.person('oliver', 62, 126, .95, 1), kit.person('alice', 62, 266, .95, 1))
    s.save('06', lang, t['bars'])

    s = Sheet(700, 270)
    table_top(s)
    squares(s, 34, 44, SQUARES, range(SQUARES - AWAY, SQUARES))
    squares(s, 34, 164, SQUARES, range(AWAY))
    s.save('07', lang, t['home'])


both(draw, TEXT)
