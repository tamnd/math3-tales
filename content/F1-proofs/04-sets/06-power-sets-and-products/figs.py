"""The eight pictures of F1 4.6: three hats, eight boxes, a cube, a crate, a pair, and two coats."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from kit import person  # noqa: E402
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both  # noqa: E402
from sums import COATS, HATS, boxes  # noqa: E402
from things import CARD, EDGE, block, thing  # noqa: E402

GENT = ('edmund', dict(coat='#5b4a6b', hair='#c9c4ba'))
TEXT = {
    'en': dict(
        three='3 hats', two='with two', one='with one', all='with all', seven='seven boxes', names=['top hat', 'straw hat', 'nightcap'], coats=['grey', 'red'], none='no hat', hat=['no hat', 'top hat comes', 'straw hat comes', 'nightcap comes'],
        a='A: three hats', pa='the crate 𝒫(A): eight boxes', set='{2, 3} = {3, 2}', which='which one first?', pair='(2, 3): straw hat by day, nightcap by night', kur='{{2}, {2, 3}}', first='in both: first',
        road=[('One question for each hat', 'are you coming?'), ('A row of answers', 'one box, one part'), ('Power set', '2ⁿ boxes, ∅ is one'), ('First and second place', '(a, b)'), ('Product A × B', 'a table, m · n pairs')],
        titles=['A gentleman with a nightcap, a straw hat and a top hat on his head, and seven boxes with one, two or three hats',
                'Eight boxes: one empty, three with one hat, three with two hats, one with three',
                'Four rows: one box, two boxes, four boxes, eight boxes. In each row a new hat is added to half of the boxes',
                'A cube with a box at each corner. Neighbouring boxes differ in one hat',
                'On the left three hats, on the right a crate with eight closed boxes',
                'On the left one box with two hats, on the right a big box with a box for one hat and a box for both hats',
                'A table with three hats and two coats and six pairs',
                'A question for each hat leads to rows of answers and to the power set. First and second place lead to the product']),
    'vi': dict(
        three='3 mũ', two='có hai mũ', one='có một mũ', all='có cả ba', seven='bảy chiếc hộp', names=['mũ chóp cao', 'mũ rơm', 'mũ ngủ'], coats=['xám', 'đỏ'], none='không mũ', hat=['chưa có mũ', 'mũ chóp cao đến', 'mũ rơm đến', 'mũ ngủ đến'],
        a='A: ba chiếc mũ', pa='cái thùng 𝒫(A): tám chiếc hộp', set='{2, 3} = {3, 2}', which='chiếc nào trước?', pair='(2; 3): ban ngày mũ rơm, ban đêm mũ ngủ', kur='{{2}, {2, 3}}', first='có trong cả hai hộp: chiếc thứ nhất',
        road=[('Hỏi từng chiếc mũ', 'bạn có đi không?'), ('Một dãy câu trả lời', 'một hộp, một tập con'), ('Tập lũy thừa', '2ⁿ hộp, kể cả ∅'), ('Chỗ thứ nhất, thứ hai', '(a; b)'), ('Tích A × B', 'một bảng, m · n cặp')],
        titles=['Ông khách đội mũ ngủ, mũ rơm và mũ chóp cao chồng lên nhau, bên cạnh là bảy hộp có một, hai hoặc ba mũ',
                'Tám chiếc hộp: một hộp rỗng, ba hộp một mũ, ba hộp hai mũ, một hộp ba mũ',
                'Bốn hàng: một hộp, hai hộp, bốn hộp, tám hộp. Ở mỗi hàng, một nửa số hộp nhận thêm chiếc mũ mới',
                'Hình lập phương có một chiếc hộp ở mỗi đỉnh. Hai hộp cạnh nhau khác nhau một chiếc mũ',
                'Bên trái ba chiếc mũ, bên phải cái thùng đựng tám chiếc hộp đóng kín',
                'Bên trái một hộp có hai mũ, bên phải một hộp to đựng một hộp một mũ và một hộp hai mũ',
                'Bảng ba chiếc mũ và hai chiếc áo khoác với sáu cặp',
                'Câu hỏi cho từng chiếc mũ dẫn đến dãy câu trả lời và tập lũy thừa. Chỗ thứ nhất và thứ hai dẫn đến tích']),
}


def card(s, a, x, y, k):
    """A small card with a hat drawn on it. (x, y) is the middle of its lower side."""
    s.rect(x - 25.5 * k, y - 50 * k, 51 * k, 53 * k, '#fff', GREY, 1.2, r=2)
    thing(s, a, x, y - 5 * k, .78 * k)


def packed(s, box, x, y, w=104, h=46, k=.62, new=None, pile=False):
    """A box with cards in it. (x, y) is the middle of its upper side. pile puts the cards one above the other."""
    s.rect(x - w / 2, y, w, h, '#dcdcd6' if not box else CARD, GREY if not box else EDGE, 2, r=4, opacity=.8 if not box else .55)
    row = [a for a in HATS if a in box]
    k = k if pile else min(k * 1.15, (w - 8) / 54 / max(1, len(row)), (h - 8) / 54)
    for i, a in enumerate(row):
        if pile:
            card(s, a, x, y + h - 6 - 56 * k * i, k)
        else:
            card(s, a, x + (i - (len(row) - 1) / 2) * 54 * k, y + h - 6, k)
    if new:
        s.rect(x - w / 2, y, w, h, 'none', ORANGE, 3, r=4)


def draw(lang, t, num):
    eight = boxes(HATS)

    s = Sheet(700, 330)
    s.add(person(GENT, 92, 316, 1.3))
    thing(s, 'night', 92, 158, 1.35)
    thing(s, 'straw', 92, 137, 1.25)
    thing(s, 'top', 92, 112, 1.25)
    for (x, y), box in zip(((284, 40), (408, 40), (532, 40), (284, 130), (408, 130), (532, 130), (408, 224)), eight[1:], strict=True):
        packed(s, box, x, y, 112, 56, .72)
    for y, words in ((40, 'one'), (130, 'two'), (220, 'all')):
        s.text(692, y + 34, t[words], at='end', size=15)
    for d in (-1, 1):
        s.path(f'M408 212 L{408 + 9 * d} 230 L{408 + 17 * d} 226 Z', '#c8372d', '#8a2a22', 1.5)
        s.path(f'M408 212 L{408 + 30 * d} 198 C{408 + 36 * d} 206 {408 + 36 * d} 218 {408 + 30 * d} 226 Z', '#e0574b', '#8a2a22', 1.5)
    s.add('<circle cx="408" cy="212" r="6" fill="#c8372d" stroke="#8a2a22" stroke-width="1.5"/>')
    s.text(408, 318, t['seven'], bold=True, size=18)
    s.save('01', lang, t['titles'][0])

    s = Sheet(700, 300)
    for (x, y), box in zip(((80, 20), (90, 116), (222, 116), (354, 116), (90, 206), (222, 206), (354, 206), (566, 156)), eight, strict=True):
        packed(s, box, x if box else 566, y if box else 40, 118 if box else 150, 60, .78)
        words = '{' + ', '.join(str(HATS.index(a) + 1) for a in HATS if a in box) + '}' if box else '∅'
        s.text(x if box else 566, (y if box else 40) + 78, words, size=16, bold=True)
    for i, a in enumerate(HATS):
        thing(s, a, 90 + 132 * i, 62, 1)
        s.text(90 + 132 * i, 84, f'{i + 1}: {t["names"][i]}', size=15)
    s.text(566, 28, t['none'], ORANGE, bold=True)
    s.save('02', lang, t['titles'][1])

    s = Sheet(700, 430)
    rows = [[()]]
    for hat in HATS:
        rows.append([b + e for b in rows[-1] for e in ((), (hat,))])
    for i, row in enumerate(rows):
        y, step = 20 + 80 * i, 576 / len(row)
        s.text(8, y + 6, t['hat'][i], at='start', size=14)
        s.text(8, y + 34, str(len(row)), at='start', size=22, bold=True, colour=BLUE)
        for j, b in enumerate(row):
            x = 118 + step * (j + .5)
            packed(s, b, x, y, 60 if i == 3 else 116, 150 if i == 3 else 50, .82 if i == 3 else .66, new=i and j % 2, pile=i == 3)
            if i < 3:
                for d in (-1, 1):
                    s.line(x, y + 52, x + d * step / 4, y + 78, GREY, 1.5)
    s.save('03', lang, t['titles'][2])

    s = Sheet(700, 400)
    def corner(b):
        return 160 + 250 * ('top' in b) + 130 * ('straw' in b), 316 - 190 * ('night' in b) - 76 * ('straw' in b)
    pairs = [(a, b) for a in eight for b in eight if len(b - a) == 1 and a < b]
    for a, b in pairs:
        (x1, y1), (x2, y2) = corner(a), corner(b)
        s.line(x1, y1 + 24, x2, y2 + 24, {'top': '#4a4a55', 'straw': '#d9a41c', 'night': '#6fa8dc'}[next(iter(b - a))], 3.5)
    for b in eight:
        x, y = corner(b)
        s.rect(x - 54, y, 108, 48, '#fff', '#fff', 1, r=4)
        packed(s, b, x, y, 108, 48, .64)
    for i, colour in enumerate(('#4a4a55', '#d9a41c', '#6fa8dc')):
        s.line(570, 316 + 28 * i, 600, 316 + 28 * i, colour, 4)
        s.text(608, 321 + 28 * i, t['names'][i], at='start', size=14)
    s.save('04', lang, t['titles'][3])

    s = Sheet(700, 290)
    s.ring(120, 130, 108, None, INK, 2.5, '')
    for a, (x, y) in zip(HATS, ((120, 92), (76, 164), (166, 172)), strict=True):
        thing(s, a, x, y, 1.05)
        s.text(x, y + 18, str(HATS.index(a) + 1), size=15, bold=True)
    s.text(120, 270, t['a'], bold=True)
    s.rect(262, 20, 428, 222, '#efe0c4', EDGE, 4, r=4)
    for i, b in enumerate(eight):
        packed(s, b, 316 + 107 * (i % 4), 50 + 96 * (i // 4), 94, 54, .56)
        words = '{' + ', '.join(str(HATS.index(a) + 1) for a in HATS if a in b) + '}' if b else '∅'
        s.text(316 + 107 * (i % 4), 122 + 96 * (i // 4), words, size=14)
    s.text(476, 270, t['pa'], bold=True)
    s.save('05', lang, t['titles'][4])

    s = Sheet(700, 290)
    s.line(290, 16, 290, 274, GREY, 1, '4 5')
    packed(s, {'straw', 'night'}, 144, 76, 220, 100, 1.3)
    s.text(144, 46, t['which'], ORANGE, bold=True, size=18)
    s.text(144, 214, t['set'], bold=True, size=20)
    s.rect(318, 60, 366, 134, '#efe0c4', EDGE, 3, r=4)
    packed(s, {'straw'}, 398, 80, 130, 90, 1.25)
    packed(s, {'straw', 'night'}, 578, 80, 186, 90, 1.15)
    s.ring(398, 146, 48, 24, ORANGE, 3, '')
    s.ring(532, 146, 45, 24, ORANGE, 3, '')
    s.text(500, 46, t['first'], ORANGE, bold=True, size=18)
    s.text(500, 224, t['kur'], bold=True, size=20)
    s.text(500, 262, t['pair'], size=16)
    s.save('06', lang, t['titles'][5])

    s = Sheet(700, 340)
    x0, y0, w, h = 150, 92, 176, 118
    for i, a in enumerate(HATS):
        thing(s, a, x0 + w * (i + .5), 56, 1)
        s.text(x0 + w * (i + .5), 80, t['names'][i], size=15, bold=True)
    for j, c in enumerate(COATS):
        thing(s, c, 88, y0 + h * j + 82, 1.25)
        s.text(88, y0 + h * j + 104, t['coats'][j], size=15, bold=True)
        for i, a in enumerate(HATS):
            s.rect(x0 + w * i, y0 + h * j, w, h, '#fff' if (i + j) % 2 else SAND, INK, 1.5)
            x, y = x0 + w * i + 88, y0 + h * j + 108
            s.text(x - 62, y - 32, '(', size=52)
            thing(s, a, x - 26, y - 30, .8)
            s.text(x + 4, y - 34, ';' if lang == 'vi' else ',', size=30)
            thing(s, c, x + 34, y - 28, .95)
            s.text(x + 66, y - 32, ')', size=52)
    s.save('07', lang, t['titles'][6])

    s = Sheet(700, 290)
    q = t['road']
    block(s, 30, 218, 300, *q[0], fill='#dbe8f5')
    block(s, 30, 118, 300, *q[1])
    block(s, 30, 18, 300, *q[2], fill='#fdf6e3')
    block(s, 390, 168, 280, *q[3], fill='#dbe8f5')
    block(s, 390, 58, 280, *q[4], fill='#fdf6e3')
    for x, a, b in ((180, 214, 182), (180, 114, 82), (530, 164, 122)):
        s.arrow(x, a, x, b, INK, 2)
    s.save('08', lang, t['titles'][7])


if __name__ == '__main__':
    both(draw, TEXT)
