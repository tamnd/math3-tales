"""The six pictures of D1 2.6, drawn from the packings in sums.py."""
from sheet import GREY, INK, ORANGE, SAND, Sheet, both
from sums import HATS, KINDS, SPARE, packings, spare

HAT = {0: '#9aa3ab', 1: '#cf3a2e', 2: '#2a6fbb', 3: '#f2c53d'}
FLAG = {1: '#cf3a2e', 2: '#2a6fbb', 3: '#f2c53d', 4: '#ffffff', 5: '#2b2b2b', 6: '#7fb58a'}
CARD = '#efe0c2'
WOOD = '#b58b45'
TEXT = {
    'en': dict(
        who=['Fendrisk', 'Alice', 'Oliver', 'Professor Abel'], names={2: ['L', 'R'], 3: ['1', '2', '3']},
        kinds=['hats different, boxes with names', 'hats alike, boxes with names', 'hats different, boxes without names', 'hats alike, boxes without names'],
        rows=[('different', 'with names'), ('alike', 'with names'), ('different', 'without names'), ('alike', 'without names')],
        rules=['any number', 'at most one', 'at least one'], chapter='Chapter', one=['1, or 0', 'if too many things'], heads=['places choose flags', 'flags choose places'], place='place',
        piles=['the hats together: 3', 'the hats apart: 6'],
        road=[('One question', 'answers 8, 4, 4, 2'), ('Three questions', '2 · 2 · 3 = 12 cases'), ('Thing or box', '6 · 6 · 6 = 216'), ('Seven drawers', 'rules of this chapter'), ('No names', '9 ways, 2 unequal piles'), ('Five slips', 'Chapters 5 and 8')],
        titles=['Four fields with the ways to put three hats into two boxes: eight for Fendrisk, four for Alice, four for Oliver, two for Professor Abel',
                'Four fields with the ways to put two hats into three boxes, at most one in each: six, three, one and one',
                'On the left three places have an arrow each to one of six flags. On the right six flags have an arrow each to one of three places',
                'Nine ways to put a red and a blue hat into the boxes 1, 2 and 3, in a pile of three and a pile of six',
                'A cabinet with four rows and three columns. Seven drawers show a rule, five a slip of paper with Chapter 5 or Chapter 8',
                'The steps of the tale: one question, three questions, thing or box, seven drawers, no names, five slips']),
    'vi': dict(
        who=['Ông Fendrisk', 'Alice', 'Oliver', 'Giáo sư Abel'], names={2: ['T', 'P'], 3: ['1', '2', '3']},
        kinds=['mũ khác nhau, hộp có tên', 'mũ giống nhau, hộp có tên', 'mũ khác nhau, hộp không tên', 'mũ giống nhau, hộp không tên'],
        rows=[('khác nhau', 'có tên'), ('giống nhau', 'có tên'), ('khác nhau', 'không tên'), ('giống nhau', 'không tên')],
        rules=['bao nhiêu cũng được', 'nhiều nhất một', 'ít nhất một'], chapter='Chương', one=['1, hoặc 0', 'nếu quá nhiều đồ vật'], heads=['chỗ chọn cờ', 'cờ chọn chỗ'], place='chỗ',
        piles=['hai mũ ở chung: 3', 'hai mũ nằm riêng: 6'],
        road=[('Một câu hỏi', 'đáp số 8, 4, 4, 2'), ('Ba câu hỏi', '2 · 2 · 3 = 12 trường hợp'), ('Đồ vật hay hộp', '6 · 6 · 6 = 216'), ('Bảy ngăn kéo', 'quy tắc của chương này'), ('Bỏ tên hộp', '9 cách, chồng 3 và chồng 6'), ('Năm mảnh giấy', 'Chương 5 và 8')],
        titles=['Bốn khung với các cách xếp ba mũ vào hai hộp: tám cách của ông Fendrisk, bốn của Alice, bốn của Oliver, hai của giáo sư Abel',
                'Bốn khung với các cách xếp hai mũ vào ba hộp, mỗi hộp nhiều nhất một chiếc: sáu, ba, một và một',
                'Bên trái, mỗi chỗ trong ba chỗ có mũi tên đến một trong sáu lá cờ. Bên phải, mỗi lá trong sáu lá cờ có mũi tên đến một trong ba chỗ',
                'Chín cách xếp một mũ đỏ và một mũ xanh vào các hộp 1, 2 và 3, thành một chồng ba cách và một chồng sáu cách',
                'Chiếc tủ có bốn dòng và ba cột. Bảy ngăn ghi quy tắc, năm ngăn có mảnh giấy ghi Chương 5 hoặc Chương 8',
                'Các bước của truyện: một câu hỏi, ba câu hỏi, đồ vật hay hộp, bảy ngăn kéo, bỏ tên hộp, năm mảnh giấy']),
}


def hat(s, x, y, n):
    """A hat whose brim has its middle at (x, y)."""
    s.path(f'M{x - 7} {y} L{x - 5.5} {y - 9} Q{x} {y - 12} {x + 5.5} {y - 9} L{x + 7} {y} Z', HAT[n], INK, 1.1)
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="12" ry="2.8" fill="{HAT[n]}" stroke="{INK}" stroke-width="1.1"/>')


def boxes(s, x, y, packing, names, h=48):
    """The boxes of one packing side by side. The hats lie one above the other."""
    w = 33 if len(packing) == 2 else 30
    for b, hats in enumerate(packing):
        left = x + (w + 2) * b
        s.rect(left, y, w, h, CARD, INK, 1.3)
        for i, n in enumerate(hats):
            hat(s, left + w / 2, y + h - 5 - 14 * i, n)
        if names:
            s.text(left + w / 2, y + h + 16, names[b], GREY, size=14)


def fields(t, s, k, n, rule, heads, counts, high):
    """Four fields, one for each kind, with all packings of k hats in n boxes."""
    each, wide = (4, 82) if n == 2 else (3, 110)
    for i, (different, names) in enumerate(KINDS):
        x, y = 8 + 346 * (i % 2), 8 + (high[0] + 10) * (i // 2)
        ways = packings(k, n, different, names, rule)
        assert len(ways) == counts[i]
        s.rect(x, y, 338, high[i // 2], SAND, GREY, 1.3, r=6)
        s.text(x + 12, y + 24, heads[i], at='start', size=16, bold=True)
        s.text(x + 326, y + 24, counts[i], ORANGE, at='end', size=21, bold=True)
        if heads is not t['kinds']:
            s.text(x + 12, y + 44, t['kinds'][i], at='start', size=14)
        top = y + (56 if heads is not t['kinds'] else 38)
        for j, way in enumerate(ways):
            boxes(s, x + 10 + wide * (j % each), top + 72 * (j // each), way, t['names'][n] if names else None)


def answers(t, num):
    s = Sheet(700, 364)
    fields(t, s, 3, 2, 'any', t['who'], [row[0] for row in HATS], (206, 126))
    return s


def middle(t, num):
    s = Sheet(700, 310)
    fields(t, s, 2, 3, 'most', t['kinds'], [row[1] for row in SPARE], (184, 98))
    return s


def flag(s, x, y, n, w=44, h=30):
    s.rect(x, y, w, h, FLAG[n], INK, 1.3)
    if n == 6:
        for k in (0, 2, 4):
            s.rect(x, y + k * h / 5, w, h / 5, '#2f6b4a')
        s.rect(x, y, w, h, 'none', INK, 1.3)
    s.add(f'<circle cx="{x + w / 2}" cy="{y + h / 2}" r="10" fill="#fff" stroke="{INK}" stroke-width="1"/>')
    s.text(x + w / 2, y + h / 2 + 5, n, size=15, bold=True)


def choose(t, num):
    s = Sheet(700, 330)
    place = [96, 166, 236]
    flags = [46 + 46 * i for i in range(6)]
    for side, x in enumerate((20, 380)):
        s.text(x + 150, 22, t['heads'][side], size=17, bold=True)
        s.line(x + 84, 60, x + 84, 300, WOOD, 6)
        s.dot(x + 84, 58, WOOD, 6)
        for i, y in enumerate(place):
            s.text(x + 68, y + 21, f'{t["place"]} {i + 1}', at='end', size=15)
            s.rect(x + 87, y, 44, 30, '#ffffff', GREY, 1.3)
        for i, y in enumerate(flags):
            flag(s, x + 256, y, i + 1)
    for i, n in enumerate((1, 1, 3)):
        flag(s, 107, place[i], n)
        s.arrow(20 + 135, place[i] + 15, 20 + 252, flags[n - 1] + 15 + (5 if i else -4) * (n == 1), ORANGE, 2.2)
    for i, p in enumerate((0, 0, 2, 1, 1, 2)):
        s.arrow(380 + 252, flags[i] + 15, 380 + 135, place[p] + (8 if i in (0, 3, 2) else 23), ORANGE, 2.2)
    s.line(350, 20, 350, 310, GREY, 1.3, '6 5')
    return s


def nameless(t, num):
    s = Sheet(700, 206)
    piles = sorted(spare().values(), key=len)
    x = 10
    for pile, words in zip(piles, t['piles'], strict=True):
        cols = len(pile) if len(pile) == 3 else 3
        wide = 112 * cols - 2
        s.rect(x, 8, wide, 190, SAND, GREY, 1.3, r=6)
        s.text(x + wide / 2, 32, words, size=17, bold=True)
        for j, way in enumerate(pile):
            boxes(s, x + 9 + 111 * (j % 3), 46 + 74 * (j // 3) + (37 if len(pile) == 3 else 0), way, t['names'][3])
        x += wide + 12
    return s


def binom(s, x, y, top, bottom):
    """A number of combinations. (x, y) is its middle."""
    w = 30 if len(top) > 6 else 19 if len(top) > 1 else 8
    s.text(x, y - 3, top, size=16, italic=True)
    s.text(x, y + 16, bottom, size=16, italic=True)
    for d in (-1, 1):
        a = x + d * w * 1.25
        s.path(f'M{a} {y - 18} Q{a + d * 8} {y} {a} {y + 19}', stroke=INK, width=1.8)


def cabinet(t, num):
    s = Sheet(700, 392)
    left, top, w, h = 128, 40, 184, 80
    s.rect(left - 8, top - 8, 3 * w + 14, 4 * h + 14, '#c9a56b', INK, 2, r=4)
    for j, words in enumerate(t['rules']):
        s.text(left + w * (j + .5) - 1, 22, words, size=16, bold=True)
    for i, (a, b) in enumerate(t['rows']):
        s.text(left - 16, top + h * (i + .5) - 5, a, at='end', size=16, bold=True)
        s.text(left - 16, top + h * (i + .5) + 15, b, at='end', size=15)
        for j in range(3):
            x, y = left + w * j, top + h * i
            s.rect(x, y, w - 6, h - 6, SAND, INK, 1.4, r=4)
            s.dot(x + w / 2 - 3, y + h - 14, WOOD, 4)
            cx, cy = x + w / 2 - 3, y + 30
            if (i, j) == (0, 0):
                s.text(cx - 4, cy + 7, 'n', size=22, italic=True)
                s.text(cx + 8, cy - 3, 'k', size=15, italic=True)
            elif (i, j) == (0, 1):
                s.text(cx, cy + 6, 'n(n − 1) ··· (n − k + 1)', size=15, italic=True)
            elif i == 1:
                binom(s, cx, cy, *[('n + k − 1', 'k'), ('n', 'k'), ('k − 1', 'n − 1')][j])
            elif j == 1:
                s.text(cx, cy - 1, t['one'][0], size=17, bold=True)
                s.text(cx, cy + 19, t['one'][1], size=14)
            else:
                turn = -4 if (i + j) % 2 else 3
                s.add(f'<g transform="rotate({turn} {cx} {cy})">')
                s.rect(cx - 56, cy - 17, 112, 34, '#ffffff', GREY, 1.4)
                s.text(cx, cy + 6, f'{t["chapter"]} {5 if i == 0 else 8}', ORANGE, size=17, bold=True)
                s.add('</g>')
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((answers, middle, choose, nameless, cabinet, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
