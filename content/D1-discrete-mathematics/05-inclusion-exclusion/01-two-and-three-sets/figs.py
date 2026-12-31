"""The pictures of 5.1: the sorting room, two and three rings of string, the wall of pigeonholes and the 175 letters."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ALL, PAWS, TORN, WET, regions

SORTER = ('edmund', dict(coat='#3c4f63', hair='#8f8a82'))
PLUM = '#8a4b8f'  # the third ring; it always has a label

TEXT = {
    'en': dict(
        titles=['The sorting room after the storm', 'Twelve envelopes in two rings', 'Seven and six make ten', 'The wall of a hundred pigeonholes',
                'Twelve envelopes in three rings', 'Three envelopes on their way through the sum', 'The seven parts of the 175 letters', 'The road from two lists to three'],
        wet='Wet', torn='Torn', paws='Paw prints', no='Letters', end='end to end: 13', over='pushed over each other: 10', first='7 wet', second='6 torn', twice='counted twice: 3',
        water='water', door='no door', incl='The 25 and the 16 include the 8 with both faults.', both='both', good='in order', lists='in the lists', pairs='in the pairs', three='all three', last='at the end',
        one='1 fault', two='2 faults', faults='3 faults', sound='35 sound', all='175 letters',
        road=[('Two lists', '7 + 6 = 13'), ('Take the pair away', '13 − 3 = 10'), ('A third list', '7 + 6 + 4 = 17'), ('Take three pairs away', '17 − 7 = 10'), ('Give the middle back', '10 + 1 = 11'), ('The real letters', '240 − 120 + 20 = 140')]),
    'vi': dict(
        titles=['Phòng phân thư sau trận bão', 'Mười hai phong bì trong hai vòng dây', 'Bảy với sáu thành mười', 'Bức tường một trăm ô đựng thư',
                'Mười hai phong bì trong ba vòng dây', 'Ba phong bì đi qua phép tính', 'Bảy phần của 175 lá thư', 'Con đường từ hai danh sách đến ba'],
        wet='Ướt', torn='Rách', paws='Dấu chân', no='Số lá', end='nối tiếp nhau: 13', over='chồng lên nhau: 10', first='7 chiếc ướt', second='6 chiếc rách', twice='đếm hai lần: 3',
        water='đọng nước', door='mất cửa', incl='Trong 25 ô và trong 16 ô đều có cả 8 ô bị hai lỗi.', both='cả hai lỗi', good='còn tốt', lists='trong danh sách', pairs='trong các cặp', three='cả ba', last='cuối cùng',
        one='1 lỗi', two='2 lỗi', faults='3 lỗi', sound='35 lành lặn', all='175 lá thư',
        road=[('Hai danh sách', '7 + 6 = 13'), ('Bớt phần chung', '13 − 3 = 10'), ('Danh sách thứ ba', '7 + 6 + 4 = 17'), ('Bớt ba cặp', '17 − 7 = 10'), ('Trả lại phần giữa', '10 + 1 = 11'), ('Những lá thư thật', '240 − 120 + 20 = 140')]),
}


def envelope(s, x, y, label='', wet=False, torn=False, paws=False, w=62, h=40):
    """An envelope with its middle at (x, y): blue and with drops if wet, a jagged side if torn, a paw print if stepped on."""
    a, b, c, d = x - w / 2, y - h / 2, x + w / 2, y + h / 2
    side = [(c, b), (c - 7, b + 7), (c - 2, b + 14), (c - 10, b + 21), (c - 3, b + 28), (c - 11, d)] if torn else [(c, b), (c, d)]
    s.poly([(a, b), *side, (a, d)], '#cfe0f2' if wet else SAND, INK, 1.5)
    s.poly([(a, b), (x, b + 12), (c - 4 if torn else c, b + 3 if torn else b)], stroke=GREY, width=1.2, closed=False)
    for dx, dy in ((8, 9), (14, 17)) if wet else ():
        s.path(f'M{a + dx} {d - dy - 6}q4 6 0 8q-4 -2 0 -8z', BLUE)
    if paws:
        s.add(kit.paw(c - 21 if torn else c - 11, d - 9, .85))
    s.text(x - (11 if torn and paws else 0), y + 13, label, bold=True, size=15)


def one(s, x, y, k, third=False, w=62, h=40):
    envelope(s, x, y, k, k in WET, k in TORN, third and k in PAWS, w, h)


def room(t, num):
    s = Sheet(700, 330)
    s.rect(0, 280, 700, 50, '#e9dfcb')
    s.rect(28, 40, 104, 92, '#dfe8ef', INK)
    s.line(80, 40, 80, 132, INK, 1.5)
    s.line(28, 86, 132, 86, INK, 1.5)
    # the string with pegs and nothing on it
    s.curve([(160 + 18 * i, 62 + .28 * (i * 2 - 21) * (21 - i * 2) / 10 + 12) for i in range(22)], INK, 1.8)
    for i in range(1, 21, 2):
        s.rect(160 + 18 * i - 3, 62 + 12 - .028 * (i * 2 - 21) ** 2 - 3, 6, 15, '#c9a66b', INK, 1)
    # the two lists
    for x, name, n in ((160, t['wet'], 102), (244, t['torn'], 88)):
        s.rect(x, 96, 72, 112, '#fff', INK)
        s.text(x + 36, 118, name, bold=True, size=15)
        for i in range(4):
            s.line(x + 10, 156 + 11 * i, x + 62, 156 + 11 * i, PALE, 3)
        s.text(x + 36, 140, n, size=16)
    # the stove
    s.rect(566, 60, 22, 92, '#55565c')
    s.rect(516, 150, 124, 104, '#55565c', INK, r=6)
    s.rect(538, 176, 80, 44, '#e9a15a', INK, r=4)
    for x in (524, 622):
        s.rect(x, 254, 10, 26, '#3c3d42')
    s.path('M596 150 l4 -24 h26 l4 24 z', '#b7bcc2', INK, 1.5)
    s.path('M630 142 q14 -6 14 -18', stroke=INK, width=3)
    s.path('M640 108 q8 -10 0 -20 q-8 -10 0 -20', stroke=GREY, width=1.8)
    s.add(f'<g transform="translate(352 292) rotate(90)">{kit.person(SORTER, 0, 0, 1, 1, 60)}</g>')
    s.dot(520, 271, '#f2c14e', 7)
    s.ring(520, 271, 16, 12, '#e0a92f', 1.5)
    s.add(kit.person('oliver', 212, 300, .92, 1, -40), kit.person('alice', 300, 302, .92, 1, 5))
    s.add(kit.cat(668, 300, .8, look=-1))
    return s


def label(s, x, y, words, colour, at='middle', size=16):
    s.text(x, y, words, colour, at=at, bold=True, size=size)


def two_rings(t, num):
    s = Sheet(700, 312)
    s.ring(230, 162, 196, 126, BLUE, 3, '')
    s.ring(436, 162, 196, 126, ORANGE, 3, '9 5')
    label(s, 96, 34, t['wet'] + ': 7', BLUE)
    label(s, 572, 34, t['torn'] + ': 6', ORANGE)
    for k, x, y in ((1, 98, 132), (2, 98, 194), (3, 184, 106), (4, 184, 220), (5, 333, 104), (6, 333, 162), (7, 333, 220), (8, 484, 106), (9, 484, 220), (10, 568, 162), (11, 656, 60), (12, 656, 268)):
        one(s, x, y, k)
    return s


def blocks(t, num):
    s, w, x0 = Sheet(700, 268), 46, 40
    s.text(x0, 24, t['end'], at='start', bold=True)
    for i in range(13):
        s.cell(x0 + i * w, 34, w - 4, 38, i + 1 if i < 7 else i - 2, BLUE if i < 7 else ORANGE, .28)
    s.size(x0, 80, x0 + 7 * w - 4, 80, t['first'])
    s.size(x0 + 7 * w, 80, x0 + 13 * w - 4, 80, t['second'])
    s.text(x0, 146, t['over'], at='start', bold=True)
    for i in range(7):
        s.cell(x0 + i * w, 156, w - 4, 34, i + 1, BLUE, .28)
    for i in range(4, 10):
        s.cell(x0 + i * w, 194, w - 4, 34, i + 1, ORANGE, .28)
    s.rect(x0 + 4 * w - 4, 150, 3 * w + 4, 84, stroke=INK, width=2, r=6)
    s.text(x0 + 5.5 * w - 2, 256, t['twice'], size=15)
    return s


def wall(t, num):
    s, w = Sheet(700, 312), 34
    for k in range(1, 101):
        x, y = 10 + (k - 1) % 20 * w, 10 + (k - 1) // 20 * 44
        four, six = k % 4 == 0, k % 6 == 0
        s.rect(x + 1, y, w - 3, 40, SAND if not six else '#fff', INK, 1.3, r=3)
        if four:
            s.rect(x + 2, y + 25, w - 5, 14, BLUE, opacity=.45)
        if six:
            s.rect(x + 3, y + 2, w - 7, 36, stroke=ORANGE, width=3.5, r=2)
        s.text(x + w / 2, y + 21, k, size=14, bold=four and six)
    for x, four, six, words in ((14, True, False, f"{t['water']}: 25"), (190, False, True, f"{t['door']}: 16"), (366, True, True, f"{t['both']}: 8"), (546, False, False, f"{t['good']}: 67")):
        s.rect(x, 246, 30, 32, '#fff' if six else SAND, INK, 1.3, r=3)
        if four:
            s.rect(x + 1, 264, 28, 13, BLUE, opacity=.45)
        if six:
            s.rect(x + 2, 248, 26, 28, stroke=ORANGE, width=3.5, r=2)
        s.text(x + 38, 267, words, at='start', size=15)
    s.text(14, 301, t['incl'], at='start', size=15)
    return s


def rings(s, r=134):
    s.ring(276, 154, r, r, BLUE, 3, '')
    s.ring(424, 154, r, r, ORANGE, 3, '9 5')
    s.ring(350, 278, r, r, PLUM, 3, '2 6')


def three_rings(t, num):
    s = Sheet(700, 424)
    rings(s)
    label(s, 138, 60, t['wet'] + ': 7', BLUE)
    label(s, 562, 60, t['torn'] + ': 6', ORANGE)
    label(s, 494, 382, t['paws'] + ': 4', PLUM, 'start')
    for k, x, y in ((1, 240, 66), (2, 186, 122), (3, 186, 178), (4, 262, 238), (5, 350, 82), (6, 350, 122), (7, 350, 192), (8, 460, 66), (9, 514, 150), (10, 438, 238), (11, 350, 356), (12, 100, 372)):
        one(s, x, y, k, True, 50, 32)
    return s


def through(t, num):
    s, cols = Sheet(700, 280), (246, 398, 530, 634)
    for x, words in zip(cols, (t['lists'], t['pairs'], t['three'], t['last']), strict=True):
        s.text(x, 26, words, size=15, bold=True)
    for i, (k, words) in enumerate(((3, t['one']), (5, t['two']), (7, t['faults']))):
        y, m = 76 + i * 78, i + 1
        s.line(16, y - 38, 684, y - 38, PALE, 1.5)
        s.text(16, y + 5, words, at='start', size=15)
        one(s, 130, y, k, True)
        for j in range(m):
            s.dot(246 + (j - (m - 1) / 2) * 34, y, BLUE, 13, '+')
        n = m * (m - 1) // 2
        for j in range(n):
            s.ring(398 + (j - (n - 1) / 2) * 34, y, 13, colour=ORANGE, width=2.5, dash='')
            s.text(398 + (j - (n - 1) / 2) * 34, y + 6, '−', ORANGE, bold=True)
        if m == 3:
            s.dot(530, y, BLUE, 13, '+')
        s.text(634, y + 7, 1, size=22, bold=True)
    return s


def parts(t, num):
    s, r = Sheet(700, 424), regions()
    s.rect(8, 8, 684, 408, stroke=INK, width=1.5, r=10)
    rings(s)
    label(s, 130, 60, t['wet'] + ': 102', BLUE)
    label(s, 566, 60, t['torn'] + ': 88', ORANGE)
    label(s, 492, 376, t['paws'] + ': 50', PLUM, 'start')
    for key, x, y in (('a', 210, 132), ('b', 490, 132), ('c', 350, 354), ('ab', 350, 108), ('ac', 262, 238), ('bc', 438, 238), ('abc', 350, 200)):
        s.text(x, y + 8, r[key], size=26, bold=key == 'abc')
    s.text(28, 398, t['sound'], at='start', bold=True)
    s.text(672, 36, t['all'], at='end', size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((room, two_rings, blocks, wall, three_rings, through, parts, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


assert len(ALL) == 12
both(draw, TEXT)
