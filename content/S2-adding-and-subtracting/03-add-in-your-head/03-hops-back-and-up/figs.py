"""The pictures of S2 3.3: 63 take away 28. Oliver hops back and stands on the answer. Alice hops up, and her answer is in her hops. A ribbon shows that both are 35."""
import sys
from pathlib import Path

import kit
from lane import BLUE, CREAM, INK, RUST, basket, open_line
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from orchard import bow, child, grove, hops, jonas, on_mark, ribbon, table_top  # noqa: E402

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
    'en': dict(who='The line in the dust: Oliver stands on 35 and Alice stands on 63, and both call and lift an arm', back='From 63 Oliver makes a hop of 20, a hop of 3 and a hop of 5 to the left; question marks stand where he lands, and he stands on the last mark',
               up='From 28 Alice makes a hop of 2, a hop of 30 and a hop of 3 to the right and stands on 63; Oliver looks into the round basket, and the cat looks between his paws', ribbon='A red ribbon lies on the line from 28 to 63, just as long as the hops of Alice; an arrow points to the 0 at the start of the line',
               pulled='The ribbon begins at the 0, and its other end lies on 35, at the shoes of Oliver; Alice stands on 63, and the cat sits on the ribbon', bars='Two equally long strips. The upper one has 28 folded back at the right end, the lower one has 28 folded back at the left end; on each open piece there is a question mark',
               home='A paper strip, 41 squares long and one square wide, with a thick line after each ten squares; the last 17 squares are grey, and an arrow folds them back'),
    'vi': dict(who='Đường kẻ trên đất: Oliver đứng ở số 35, Alice đứng ở số 63, cả hai cùng giơ tay gọi', back='Từ 63 Oliver nhảy lùi 20, rồi 3, rồi 5 sang trái; chỗ đáp xuống có dấu hỏi, và cậu đứng ở vạch cuối',
               up='Từ 28 Alice nhảy tới 2, rồi 30, rồi 3 sang phải và đứng ở số 63; Oliver tìm trong giỏ tròn, con mèo ngó giữa hai chân trước', ribbon='Dải ruy băng đỏ nằm trên đường kẻ từ 28 đến 63, dài đúng bằng các bước nhảy của Alice; mũi tên chỉ về số 0 ở đầu đường kẻ',
               pulled='Ruy băng bắt đầu ở số 0, đầu kia nằm ở số 35, ngay dưới giày Oliver; Alice đứng ở số 63, con mèo ngồi trên ruy băng', bars='Hai băng giấy dài bằng nhau. Băng trên gấp 28 ra sau ở đầu bên phải, băng dưới gấp 28 ra sau ở đầu bên trái; phần còn lại của mỗi băng có dấu hỏi',
               home='Một băng giấy dài 41 ô, rộng một ô, cứ mười ô có một vạch đậm; 17 ô cuối tô xám, có mũi tên gấp ra sau'),
}


def line(s, y, marks, size=24, dust=True):
    return open_line(s, 50, y, 600, 0, 70, marks, size, dust)


def squares(s, x, y, n, grey, size=15.8):
    """A strip of squared paper, one square wide."""
    for i in range(n):
        s.rect(x + size * i, y, size, size, '#b9bec2' if i in grey else '#fffdf7', '#8d9aa3', 1.3)
    s.rect(x, y, size * n, size, 'none', INK, 2.4, opacity=0)
    for i in range(10, n, 10):
        s.line(x + size * i, y - 8, x + size * i, y + size + 8, INK, 3)
        s.text(x + size * i, y + size + 32, i, size=22, bold=True)


def folded(s, x, y, unit, left, h=60):
    """A strip of 63 with 28 folded back behind it, at the left end or at the right one. Where the 28 were, there is a dashed empty place."""
    gone, stay = (x, x + SOLD * unit) if left else (x + LEFT * unit, x + SOLD * unit)
    hidden = stay if left else gone - SOLD * unit
    s.rect(hidden, y + 15, SOLD * unit, h, '#b9bec2', INK, 2.2)
    s.rect(stay if left else x, y, LEFT * unit, h, CREAM, INK, 2.2)
    s.path(f'M{gone:.1f} {y} h{SOLD * unit:.1f} v{h} h{-SOLD * unit:.1f} Z', stroke='#6d7f5c', width=2.4, opacity=0, extra='stroke-dasharray="9 7"')
    edge = stay if left else gone
    s.line(edge, y - 4, edge, y + h + 15, INK, 4)
    s.text(gone + SOLD * unit / 2, y + h / 2 + 11, str(SOLD), size=32, bold=True)
    s.text((stay if left else x) + LEFT * unit / 2, y + h / 2 + 11, '?', size=32, bold=True)


def draw(lang, t, num):
    s = Sheet(700, 360)
    grove(s, 120, TREES)
    at = line(s, 300, [LEFT, HAD], 28)
    s.add(on_mark('oliver', at(LEFT), 300, 1.45, 1, 50, 'oh'), on_mark('alice', at(HAD), 300, 1.45, -1, 50, 'oh'), jonas(150, 290, 1.15, mood='flat'))
    s.save('01', lang, t['who'])

    s = Sheet(700, 340)
    grove(s, 110, TREES)
    at = open_line(s, 50, 270, 600, 24, 66, {63: 63, 43: '?', 40: '?', 35: '?'}, 26)
    s.add(on_mark('oliver', at(LEFT), 270, 1.2, -1, -88))
    hops(s, at, DOWN, 270, BLUE)
    s.save('02', lang, t['back'])

    s = Sheet(700, 370)
    grove(s, 120, TREES)
    at = open_line(s, 50, 285, 600, 17, 65, {28: 28, 30: '', 60: '', 63: 63}, 26)
    s.add(on_mark('alice', at(HAD), 285, 1.0, -1, -88, 'flat'))
    hops(s, at, RISE, 285, RUST, ['2', '30', ''])
    s.text(at(60.6), 242, 3, colour=RUST, size=20, bold=True)        # beside the dress, not on it
    s.add(child('oliver', 50, 262, 1.2, 1, -10, 'flat'), basket(114, 274, .52, 'round', heaped=3), kit.cat(140, 356, .95, '#26241f', -1))
    s.save('03', lang, t['up'])

    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, '#ecdcb4', r=16)
    at = line(s, 190, {0: 0, 28: 28, 63: 63}, 28, False)
    ribbon(s, at(SOLD), at(HAD), 190)
    hops(s, at, RISE, 178, RUST)
    bow(s, (at(26), 146), (at(14), 84), (at(1), 162))
    s.text(at(14), 92, '?', size=34, bold=True)
    s.save('04', lang, t['ribbon'])

    s = Sheet(700, 370)
    grove(s, 120, TREES)
    at = line(s, 285, {0: 0, LEFT: LEFT, SOLD: SOLD, HAD: HAD}, 28)
    ribbon(s, at(0), at(LEFT), 285)
    s.add(on_mark('oliver', at(LEFT), 276, 1.35, -1, -40, 'oh'), on_mark('alice', at(HAD), 285, 1.35, -1), kit.cat(at(9), 275, 1.1, '#26241f', 1))
    s.save('05', lang, t['pulled'])

    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#dce8c4', r=16)
    folded(s, 120, 40, 8.6, False)
    folded(s, 120, 180, 8.6, True)
    s.add(kit.person('oliver', 62, 126, .95, 1), kit.person('alice', 62, 266, .95, 1))
    s.save('06', lang, t['bars'])

    s = Sheet(700, 200)
    table_top(s)
    x, size = 26, 15.8
    squares(s, x, 104, SQUARES, range(SQUARES - AWAY, SQUARES), size)
    fold = x + size * (SQUARES - AWAY)
    s.line(fold, 88, fold, 136, RUST, 4, '7 5')
    bow(s, (fold + 200, 92), (fold + 110, 2), (fold + 12, 82))
    s.save('07', lang, t['home'])


both(draw, TEXT)
