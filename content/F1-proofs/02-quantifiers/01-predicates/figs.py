"""The six pictures of F1 2.1: the slip with its hole, the fence, the street at noon, four truth sets, the sugar, and what lies on what."""
import runpy
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import DOORS, LOCKED, SUGAR, high, locked, truth

STREET = runpy.run_path(str(Path(__file__).parents[1] / 'street.py'))
door, padlock, slip, planks, WOOD = (STREET[k] for k in ('door', 'padlock', 'slip', 'planks', 'WOOD'))
TEXT = {
    'en': dict(
        locked='is locked', put=['nothing', 'door 1', 'door 2'], hole=['', 'Door 1', 'Door 2'], says=['neither', 'false', 'true'], notyet='waits for a door',
        domain='the domain D: twelve doors', out='not in the domain', things=['a painted door', 'a piano', 'Sunday'], shut='locked', open='not locked',
        rows=['P(x): locked', 'Q(x): larger than 8', 'P(x) and Q(x)', 'P(x) or Q(x)', 'not P(x)'], note='a coloured cell: true for this door',
        owes='Door        owes door        a cup of sugar.', s='S(3, 8) is true. S(8, 3) is false.', gets='S(3, y): the arrows that leave 3', from_='S(x, 8): the arrows that reach 8',
        planks=[[(40, 200, 'Equations', 'solve = find the truth set'), (240, 180, 'And, or, not', 'door by door')],
                [(40, 380, 'Truth set', 'the elements that make it true'), (420, 240, 'One hole filled', 'a predicate is left')],
                [(40, 380, 'One hole: P(x)', 'true or false when it is filled'), (420, 240, 'Two holes: S(x, y)', 'the order counts')],
                [(20, 660, 'Domain', 'what may go into the hole')]],
        titles=['Three slips with the words is locked. The first has an empty hole and waits, the second says door 1 and is false, the third says door 2 and is true',
                'A fence round the twelve doors of the street. A painted door, a piano and a calendar page with Sunday stand outside the fence',
                'The street with six doors in each of two rows. Doors 2, 5, 6, 9 and 11 have a closed padlock, the others an open one',
                'A table with the doors 1 to 12 and five lines: P, Q, P and Q, P or Q, not P. The filled cells show the truth sets',
                'A slip with two holes, and three arrows between the doors 3, 5 and 8: from 3 to 5, from 3 to 8, from 5 to 8',
                'Planks that lie on each other: the domain at the bottom, then predicates with one and two holes, then the truth set, then equations and connectives']),
    'vi': dict(
        locked='đang khóa', put=['chưa điền', 'cửa 1', 'cửa 2'], hole=['', 'Cửa 1', 'Cửa 2'], says=['chưa đúng, chưa sai', 'sai', 'đúng'], notyet='chờ một cánh cửa',
        domain='miền D: mười hai cánh cửa', out='ở ngoài miền', things=['cửa vẽ', 'đàn piano', 'Chủ nhật'], shut='đang khóa', open='không khóa',
        rows=['P(x): đang khóa', 'Q(x): lớn hơn 8', 'P(x) và Q(x)', 'P(x) hoặc Q(x)', 'không P(x)'], note='ô tô màu: đúng với cửa ấy',
        owes='Cửa        nợ cửa        một chén đường.', s='S(3, 8) đúng. S(8, 3) sai.', gets='S(3, y): các mũi tên đi ra từ 3', from_='S(x, 8): các mũi tên đi tới 8',
        planks=[[(40, 200, 'Phương trình', 'giải = tìm tập đúng'), (240, 180, 'Và, hoặc, không', 'xét từng cửa')],
                [(40, 380, 'Tập đúng', 'những phần tử làm cho câu đúng'), (420, 240, 'Điền một chỗ', 'còn lại một vị từ')],
                [(40, 380, 'Một chỗ trống: P(x)', 'điền vào thì đúng hoặc sai'), (420, 240, 'Hai chỗ trống: S(x, y)', 'thứ tự là quan trọng')],
                [(20, 660, 'Miền của biến', 'những gì được phép điền vào chỗ trống')]],
        titles=['Ba tờ phiếu có chữ đang khóa. Tờ đầu còn chỗ trống và đang chờ, tờ thứ hai ghi cửa 1 và sai, tờ thứ ba ghi cửa 2 và đúng',
                'Hàng rào quanh mười hai cánh cửa của phố. Cửa vẽ, đàn piano và tờ lịch Chủ nhật đứng ngoài hàng rào',
                'Phố có hai dãy, mỗi dãy sáu cửa. Các cửa 2, 5, 6, 9 và 11 có ổ khóa đóng, các cửa khác có ổ khóa mở',
                'Bảng các cửa từ 1 đến 12 với năm dòng: P, Q, P và Q, P hoặc Q, không P. Các ô tô màu cho thấy tập đúng',
                'Tờ phiếu có hai chỗ trống, và ba mũi tên giữa các cửa 3, 5 và 8: từ 3 tới 5, từ 3 tới 8, từ 5 tới 8',
                'Những tấm ván nằm chồng lên nhau: miền của biến ở dưới cùng, rồi vị từ một và hai chỗ trống, rồi tập đúng, rồi phương trình và các phép nối']),
}


def slips(t):
    s = Sheet(700, 250)
    for i in range(3):
        x = 14 + i * 230
        s.text(x + 106, 26, t['put'][i], size=15)
        slip(s, x, 66, 212, 76)
        s.rect(x + 12, 84, 82, 38, '#fff' if i else PALE, INK, 1.5, r=3)
        s.arrow(x + 53, 34, x + 53, 80, GREY, 2)
        s.text(x + 53, 109, t['hole'][i] or '?', bold=True)
        s.text(x + 104, 109, t['locked'], at='start')
        colour = (GREY, BLUE, ORANGE)[i]
        s.arrow(x + 106, 148, x + 106, 178, GREY, 2)
        s.rect(x + 18, 184, 176, 40, colour, r=8, opacity=.22)
        s.text(x + 106, 210, t['says'][i], bold=True)
    return s


def fence(t):
    s = Sheet(700, 300)
    s.rect(18, 46, 440, 236, '#f3f7ec', None, r=16)
    for x in range(28, 456, 22):
        for y in (40, 268):
            s.path(f'M{x} {y + 18}v-14l5 -6l5 6v14z', fill='#a88b5e', stroke=INK, width=1)
    for y in (52, 280):
        s.line(22, y, 456, y, '#a88b5e', 3)
    for x in (22, 456):
        s.line(x, 52, x, 280, '#a88b5e', 5)
    for i, n in enumerate(DOORS):
        door(s, 46 + i % 6 * 68, 72 + i // 6 * 100, 46, 82, n)
    s.text(238, 26, t['domain'], bold=True)
    s.text(580, 26, t['out'], bold=True)
    door(s, 492, 52, 40, 66, painted=True)
    s.text(546, 92, t['things'][0], at='start', size=15)
    s.path('M488 188h56v-28c-12 -12 -20 4 -32 -6c-10 -8 -24 -4 -24 8z', fill=INK)
    for x in (492, 540):
        s.line(x, 188, x, 204, INK, 4)
    s.rect(488, 176, 56, 6, '#fff')
    s.text(558, 184, t['things'][1], at='start', size=15)
    s.rect(490, 224, 50, 54, '#fff', INK, 1.6, r=3)
    s.rect(490, 224, 50, 14, ORANGE, r=3)
    s.text(515, 266, '7', size=22, bold=True)
    s.text(552, 258, t['things'][2], at='start', size=15)
    return s


def noon(t):
    s = Sheet(700, 336)
    for row, first in enumerate((1, 2)):                       # odd numbers on one side of the street, even numbers on the other
        for i in range(6):
            n, x, y = first + 2 * i, 50 + i * 108, 14 + row * 156
            on = locked(n)
            door(s, x, y, 60, 104, n, '#f2c79c' if on else '#efe6d6')
            padlock(s, x + 30, y + 66, on, k=1.15)
    s.rect(0, 130, 700, 24, PALE, opacity=.8)
    padlock(s, 200, 312, True)
    s.text(220, 319, t['shut'], at='start', size=15)
    padlock(s, 372, 312, False)
    s.text(400, 319, t['open'], at='start', size=15)
    return s


def lines(t):
    s = Sheet(700, 290)
    tests = [locked, high, lambda x: locked(x) and high(x), lambda x: locked(x) or high(x), lambda x: not locked(x)]
    for n in DOORS:
        s.text(204 + n * 38, 26, n, bold=True)
    for r, (name, p) in enumerate(zip(t['rows'], tests, strict=True)):
        y, true = 40 + r * 41 + (10 if r > 1 else 0), truth(p, DOORS)
        s.text(206, y + 22, name, at='end', size=15)
        for n in DOORS:
            on = n in true
            s.rect(188 + n * 38, y, 32, 32, (ORANGE if r < 2 else BLUE) if on else PALE, None, r=4, opacity=.75 if on else .5)
            if on:
                s.dot(204 + n * 38, y + 16, INK, 5)
    for x, colour in ((198, ORANGE), (220, BLUE)):
        s.rect(x, 262, 16, 16, colour, r=3, opacity=.75)
        s.dot(x + 8, 270, INK, 3)
    s.text(244, 275, t['note'], at='start', size=14)
    return s


def sugar(t):
    s = Sheet(700, 350)
    slip(s, 110, 12, 480, 62)
    vi = 'nợ' in t['owes']
    parts = t['owes'].split('        ')
    x = 132
    for i, word in enumerate(parts):
        s.text(x, 50, word, at='start', size=18)
        x += {0: 38 if vi else 48, 1: 66 if vi else 92, 2: 0}[i] + 6
        if i < 2:
            s.rect(x, 28, 52, 32, PALE, INK, 1.4, r=3)
            s.text(x + 26, 50, 'xy'[i], italic=True, size=18)
            x += 62
    at = {3: (140, 150), 5: (350, 220), 8: (560, 150)}
    colours = {(3, 5): ORANGE, (3, 8): ORANGE, (5, 8): BLUE}
    for a, b in SUGAR:
        (x1, y1), (x2, y2) = at[a], at[b]
        x1, x2 = x1 + 28, x2 - 28
        y1, y2 = y1 + (20 if (a, b) == (3, 8) else 44), y2 + (20 if (a, b) == (3, 8) else 44)
        s.arrow(x1, y1, x2 - 3, y2, colours[a, b], 3.5, head=14)
        if (a, b) == (3, 8):
            s.line(x1 + 6, y1 + 6, x2 - 24, y2 + 6, BLUE, 2, '7 5')     # this arrow belongs to both questions
    for n, (x, y) in at.items():
        door(s, x - 24, y - 4, 48, 82, n)
    s.line(60, 330, 92, 330, ORANGE, 3.5)
    s.text(100, 335, t['gets'], at='start', size=14)
    s.line(386, 330, 418, 330, BLUE, 3.5)
    s.text(426, 335, t['from_'], at='start', size=14)
    return s


def lies(t):
    s = Sheet(700, 270)
    planks(s, t['planks'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((slips, fence, noon, lines, sugar, lies), t['titles'], strict=True), 1):
        picture(t).save(f'{n:02d}', lang, title)


assert LOCKED == [2, 5, 6, 9, 11] and SAND and WOOD
both(draw, TEXT)
