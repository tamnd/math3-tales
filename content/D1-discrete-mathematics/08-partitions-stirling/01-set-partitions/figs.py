"""Pictures of D1 8.1. All numbers come from sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import PIERS, SEVEN, SIDES, TABLE

WOOD = '#c9a878'
WOMAN = ('clara', dict(coat='#446', hair='#222'))
TEXT = {
    'en': dict(
        board='THE FERRY', rules=['Everybody comes along.', 'No boat goes out empty.', 'Any number in a boat.', 'The boats look alike.', 'The bench does not matter.'],
        people=['1 baker', '2 tailor', '3 gardener', '4 postwoman'], alone='one alone', pairs='two and two',
        left='left', right='right', empty='empty boat', same='same company',
        join='He sits down with others', new='He takes a new boat', joins='3 boats to choose from', news='1 way, the boats are alike', before='the four before him',
        people_n='people', boats='boats', times='3 · 25', plus='+ 15', ask='In the boat of number 1?', yes='yes', no='no', no_boat='the second boat is empty',
        lists='8 lists of answers', seven='7 crossings', one='1 boat', two='2 boats', three='3 boats', perm=['1 way to share', '3 ways to share', '1 way to share'], pier='piers',
        steps=[('The ticket', 'who is with whom?'), ('Partitions', '7 and not 16'), ('The last one', 'joins, or a new boat'), ('The triangle', '3 · 25 + 15 = 90'), ('Shortcuts', 'one question for each'), ('Powers', '64 = 4 + 36 + 24')],
        titles=['The ferrywoman, the board with the rules and two boats', 'Seven crossings of four people in two boats', 'Sixteen answers in seven pairs, and two with an empty boat',
                'The fifth passenger joins a boat or takes a new one', 'The triangle of Stirling numbers of the second kind', 'The 64 answers sorted by the number of boats', 'The road of the tale']),
    'vi': dict(
        board='BẾN THUYỀN', rules=['Ai cũng phải đi.', 'Không thuyền nào đi trống.', 'Mỗi thuyền mấy người tùy ý.', 'Các thuyền giống hệt nhau.', 'Ngồi ghế nào cũng thế.'],
        people=['1 thợ bánh', '2 thợ may', '3 làm vườn', '4 đưa thư'], alone='một người ngồi riêng', pairs='hai và hai',
        left='trái', right='phải', empty='thuyền trống', same='vẫn đi với những người ấy',
        join='Bác ngồi ghép', new='Bác lấy thuyền mới', joins='chọn một trong 3 thuyền', news='1 cách, thuyền giống nhau', before='bốn người trước',
        people_n='số người', boats='số thuyền', times='3 · 25', plus='+ 15', ask='Có ngồi với số 1 không?', yes='có', no='không', no_boat='thuyền thứ hai trống',
        lists='8 dãy câu trả lời', seven='7 chuyến', one='1 thuyền', two='2 thuyền', three='3 thuyền', perm=['1 cách chia', '3 cách chia', '1 cách chia'], pier='bến',
        steps=[('Tấm vé', 'ai đi với ai?'), ('Phân hoạch', '7 chứ không phải 16'), ('Người cuối cùng', 'ngồi ghép, hay thuyền mới'), ('Bảng tam giác', '3 · 25 + 15 = 90'), ('Lối tắt', 'mỗi người một câu hỏi'), ('Lũy thừa', '64 = 4 + 36 + 24')],
        titles=['Bà lái đò, tấm bảng nội quy và hai chiếc thuyền', 'Bảy chuyến của bốn người trên hai thuyền', 'Mười sáu câu trả lời: bảy cặp và hai câu có thuyền trống',
                'Người khách thứ năm ngồi ghép hoặc lấy thuyền mới', 'Bảng tam giác các số Stirling loại hai', '64 câu trả lời xếp theo số thuyền', 'Con đường của câu chuyện']),
}


def boat(s, x, y, who, r=11, w=None, new=(), hull=WOOD, colour=BLUE):
    """A rowing boat with its edge at the height y and its middle at x. The people are numbered balls."""
    w = w or max(2.7 * r, len(who) * 2.2 * r + 1.6 * r)
    for i, p in enumerate(who):
        s.dot(x + (i - (len(who) - 1) / 2) * 2.2 * r, y - .75 * r, ORANGE if p in new else colour, r, str(p))
    s.path(f'M{x - w / 2:.1f} {y:.1f} L{x + w / 2:.1f} {y:.1f} Q{x + w / 2 - .5 * r:.1f} {y + 1.4 * r:.1f} {x + w / 2 - 1.2 * r:.1f} {y + 1.4 * r:.1f} '
           f'L{x - w / 2 + 1.2 * r:.1f} {y + 1.4 * r:.1f} Q{x - w / 2 + .5 * r:.1f} {y + 1.4 * r:.1f} {x - w / 2:.1f} {y:.1f} Z', hull, INK, 1.2)


def pier(t, num):
    s = Sheet(700, 270)
    s.rect(0, 200, 330, 14, WOOD, INK, 1.2)
    for x in (40, 150, 260):
        s.rect(x, 214, 12, 40, WOOD, INK, 1.2)
    s.line(330, 226, 700, 226, BLUE, 1.5)
    s.add(kit.person(WOMAN, 290, 200, 1.05, 1, 25))
    s.rect(14, 20, 236, 140, SAND, INK, 1.5, 4)
    s.rect(60, 160, 8, 40, WOOD, INK, 1.2)
    s.rect(196, 160, 8, 40, WOOD, INK, 1.2)
    s.text(132, 42, t['board'], INK, size=17, bold=True)
    for i, rule in enumerate(t['rules']):
        s.text(26, 65 + 21.5 * i, rule, INK, 'start', 15)
    boat(s, 430, 208, [1, 3], 17)
    boat(s, 590, 208, [2, 4], 17)
    for i, name in enumerate(t['people']):
        s.text(385 + 160 * (i % 2), 50 + 26 * (i // 2), name, INK, 'start', 16)
    return s


def seven(t, num):
    s = Sheet(700, 250)
    s.text(20, 24, t['alone'], INK, 'start', bold=True)
    s.text(20, 146, t['pairs'], INK, 'start', bold=True)
    alone = [p for p in SEVEN if min(map(len, p)) == 1]
    for row, y in ((sorted(alone, key=lambda p: min(p, key=len)), 72), ([p for p in SEVEN if p not in alone], 194)):
        for i, p in enumerate(row):
            a, b = sorted(p, key=len) if y == 72 else p
            x = 95 + 170 * i
            boat(s, x - (56 if y == 72 else 38), y, a, 12)
            boat(s, x + (23 if y == 72 else 38), y, b, 12)
            s.text(x, y + 42, ''.join(map(str, a)) + ' | ' + ''.join(map(str, b)), INK)
    return s


def sixteen(t, num):
    s = Sheet(700, 330)
    pairs = [w for w in SIDES if w[0] == 'L' and len(set(w)) == 2]
    def answer(x, y, w, colour):
        for side, dx in (('L', 0), ('R', 74)):
            s.rect(x + dx, y, 70, 26, '#fff', INK, 1)
            who = [str(i + 1) for i, c in enumerate(w) if c == side]
            if who:
                s.text(x + dx + 35, y + 18, ' '.join(who), INK, size=16)
    for i, w in enumerate(pairs):
        x, y = 14 + 172 * (i % 4), 40 + 98 * (i // 4)
        s.rect(x, y, 160, 78, 'none', ORANGE, 2, 8)
        answer(x + 8, y + 9, w, ORANGE)
        answer(x + 8, y + 43, ['R' if c == 'L' else 'L' for c in w], ORANGE)
    x, y = 14 + 172 * 3, 138
    s.rect(x, y, 160, 78, PALE, GREY, 1.5, 8)
    answer(x + 8, y + 9, 'LLLL', GREY)
    answer(x + 8, y + 43, 'RRRR', GREY)
    s.text(57, 26, t['left'], GREY, size=15)
    s.text(131, 26, t['right'], GREY, size=15)
    s.text(272, 244, f"7 · 2 = 14: {t['same']}", ORANGE, bold=True)
    s.text(610, 244, t['empty'], INK)
    s.text(350, 296, '16 − 2 = 14,   14 / 2 = 7', INK, size=20, bold=True)
    return s


def fifth(t, num):
    s = Sheet(700, 300)
    s.line(350, 14, 350, 286, PALE, 2)
    s.text(175, 28, t['join'], INK, bold=True)
    s.text(525, 28, t['new'], INK, bold=True)
    s.text(175, 58, t['before'] + ': 14 | 2 | 3', INK, size=15)
    s.text(525, 58, t['before'] + ': 14 | 23', INK, size=15)
    for j in range(3):
        y = 100 + 50 * j
        for i, who in enumerate(([1, 4], [2], [3])):
            boat(s, 80 + 100 * i, y, who + [5] * (i == j), 12, new=(5,))
    for x, who in ((420, [1, 4]), (520, [2, 3]), (620, [5])):
        boat(s, x, 150, who, 13, new=(5,))
    s.text(175, 246, t['joins'], INK, size=15)
    s.text(525, 246, t['news'], INK, size=15)
    s.text(175, 278, '3 · 6 = 18', ORANGE, size=19, bold=True)
    s.text(525, 278, '1 · 7 = 7', ORANGE, size=19, bold=True)
    return s


def triangle(t, num):
    s = Sheet(700, 330)
    x0, y0, w, h = 170, 44, 72, 42
    s.text(x0 - 20, 28, t['people_n'], INK, 'end', 15)
    s.text(x0 + 6 * w + 14, 28, t['boats'], INK, 'start', 15)
    for k in range(1, 7):
        s.text(x0 + (k - .5) * w, 28, str(k), GREY)
    for n, row in enumerate(TABLE, 1):
        s.text(x0 - 34, y0 + (n - .5) * h + 6, str(n), GREY)
        for k, v in enumerate(row, 1):
            hot = {(5, 3): BLUE, (5, 2): BLUE, (6, 3): ORANGE}.get((n, k))
            s.cell(x0 + (k - 1) * w, y0 + (n - 1) * h, w - 5, h - 5, str(v), hot or '#fff', .22 if hot else 1, INK, bool(hot))
    s.text(x0 + 2 * w - 4, y0 + 6 * h + 26, '3 · 25 + 15 = 90', ORANGE, size=19, bold=True)
    s.arrow(x0 + 2.45 * w, y0 + 5 * h - 9, x0 + 2.45 * w, y0 + 5 * h + 7, BLUE, 2.5)
    s.arrow(x0 + 1.75 * w, y0 + 5 * h - 9, x0 + 2.12 * w, y0 + 5 * h + 8, BLUE, 2.5)
    return s


def piers(t, num):
    s = Sheet(700, 290)
    y = 30
    for k, (who, share, value, how) in enumerate(zip(([[1, 2, 3]], [[1, 2], [3]], [[1], [2], [3]]), t['perm'], PIERS, ('1 · 4', '3 · 4 · 3', '1 · 4 · 3 · 2'), strict=True)):
        y = 50 + 72 * k
        x = 60
        for b in who:
            w = len(b) * 24 + 18
            boat(s, x + w / 2 - 30, y, b, 11, w)
            x += w + 12
        s.text(200, y + 6, f'{share}', INK, 'start', 15)
        s.text(330, y + 6, how, INK, 'start', 16)
        s.rect(430, y - 16, value * 5.2, 32, BLUE if k % 2 == 0 else ORANGE, INK, 1, 0, .55)
        s.text(430 + value * 5.2 + 10, y + 7, str(value), INK, 'start', 19, True)
    s.text(430, 266, '4 + 36 + 24 = 64 = 4 · 4 · 4', INK, 'start', 19, True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['steps'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((pier, seven, sixteen, fifth, triangle, piers, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
