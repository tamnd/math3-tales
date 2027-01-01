"""The seven pictures of D11 7.1: planks, chalk marks and boxes, drawn from the lists in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import OLIVER, SHOWN, planks, there

WOOD = ['#e9d3a8', '#d9b87f', '#c99f63', '#b9d3c4', '#a9c3dd', '#d8c3e0']  # one colour for each length, and each piece has its number
SAW = '#b4442e'
CLEANER = ('clara', dict(coat='#446', hair='#222'))
TEXT = {
    'en': dict(
        whole='one piece', names=['one piece of 6 metres', 'pieces of 2, 1 and 3 metres', 'pieces of 1, 2 and 3 metres'], length='6 metres',
        pieces=['1 piece', '2 pieces', '3 pieces', '4 pieces', '5 pieces', '6 pieces'], nothing='nothing', twice='written twice', no='no', saw='saw', mark='mark', planks='planks of 4 metres', rows='rows of answers', boxes='boxes',
        from_='from', plank=['plank', 'planks'],
        road=[('Plank 2 + 1 + 3', 'hard to count'), ('Five marks', 'saw, or do not'), ('The row', 'no saw saw no no'), ('Count the rows', '2 · 2 · 2 · 2 · 2 = 32'), ('Walk back', 'so 32 planks too')],
        titles=['A plank of six metres in one piece, cut into 2, 1 and 3 metres, and cut into 1, 2 and 3 metres',
                'The twenty ways in the list of Oliver in six lines. The line for four pieces is empty',
                'A plank with five chalk marks and the answers no, saw, saw, no, no',
                'Eight planks on the left, eight rows of answers on the right, and eight lines between them',
                'Ten planks with three pieces. The planks 1 + 3 + 2 and 2 + 3 + 1 have a dark frame',
                'Eight planks of four metres and the five boxes in which their pieces end',
                'Five steps: plank, marks, row of answers, count, walk back']),
    'vi': dict(
        whole='một khúc', names=['một khúc dài 6 mét', 'ba khúc dài 2, 1 và 3 mét', 'ba khúc dài 1, 2 và 3 mét'], length='6 mét',
        pieces=['1 khúc', '2 khúc', '3 khúc', '4 khúc', '5 khúc', '6 khúc'], nothing='trống', twice='ghi hai lần', no='không', saw='cưa', mark='vạch', planks='tấm ván bốn mét', rows='hàng câu trả lời', boxes='thùng',
        from_='từ', plank=['tấm ván', 'tấm ván'],
        road=[('Ván 2 + 1 + 3', 'khó đếm'), ('Năm vạch phấn', 'cưa hay không cưa'), ('Hàng câu trả lời', 'không cưa cưa không không'), ('Đếm các hàng', '2 · 2 · 2 · 2 · 2 = 32'), ('Theo lối về', 'vậy có 32 tấm ván')],
        titles=['Một tấm ván sáu mét để nguyên, cưa thành 2, 1 và 3 mét, và cưa thành 1, 2 và 3 mét',
                'Hai mươi cách trong danh sách của Oliver, chia thành sáu hàng. Hàng bốn khúc để trống',
                'Một tấm ván có năm vạch phấn và các câu trả lời không, cưa, cưa, không, không',
                'Tám tấm ván ở bên trái, tám hàng câu trả lời ở bên phải, và tám đường nối',
                'Mười tấm ván có ba khúc. Hai tấm 1 + 3 + 2 và 2 + 3 + 1 có khung đậm',
                'Tám tấm ván bốn mét và năm cái thùng chứa các khúc của chúng',
                'Năm bước: tấm ván, vạch phấn, hàng câu trả lời, đếm, đi về']),
}


def plank(s, x, y, u, h, pieces, size=16, gap=3):
    at = x
    for p in pieces:
        s.rect(at + gap / 2, y, p * u - gap, h, WOOD[p - 1], INK, 1.3, r=2)
        s.text(at + p * u / 2, y + h / 2 + size * .36, p, size=size, bold=True)
        at += p * u


def three_ways(t, num):
    s, u = Sheet(700, 330), 62
    for who, x, k in ((CLEANER, 62, 1.15), ('oliver', 148, 1)):
        s.add(kit.person(who, x, 300, k))
    for i, pieces in enumerate(((6,), SHOWN, (1, 2, 3))):
        y = 62 + i * 88
        s.text(232, y - 12, t['names'][i], at='start', size=15)
        plank(s, 232, y, u, 36, pieces, 18)
    s.size(232, 298, 232 + 6 * u, 298, t['length'])
    return s


def note(t, num):
    s, u, h = Sheet(700, 372), 17.5, 24
    s.rect(8, 8, 684, 356, '#fffdf6', GREY, 1.3, r=5)
    y = 24
    for k in range(1, 7):
        group, seen = [p for p in OLIVER if len(p) == k], set()
        s.text(24, y + 18, t['pieces'][k - 1], at='start', size=15, bold=True)
        if not group:
            s.rect(118, y - 3, 560, 32, stroke=SAW, width=1.8, r=4)
            s.text(398, y + 19, t['nothing'], SAW, size=15, bold=True)
        for i, p in enumerate(group):
            x, row = 122 + (i % 5) * 112, i // 5
            plank(s, x, y + row * 36, u - .5, h, p, 14, 2)
            if p in seen:
                s.rect(x - 5, y + row * 36 - 5, 6 * u + 7, h + 10, stroke=SAW, width=2.2, r=4)
                s.text(x + 6 * u + 14, y + row * 36 + 17, t['twice'], SAW, 'start', 14)
            seen.add(p)
        y += 54 + 36 * max(0, (len(group) - 1) // 5)
    return s


def marks(t, num):
    s, u, x0, y0 = Sheet(700, 250), 100, 50, 60
    plank(s, x0, 180, u, 42, SHOWN, 20, 6)
    s.rect(x0, y0, 6 * u, 42, WOOD[1], INK, 1.5, r=3)
    for k, cut in enumerate(there(SHOWN), 1):
        x = x0 + k * u
        s.line(x, y0 - 6, x, y0 + 48, 'white', 5)
        s.line(x, y0 - 6, x, y0 + 48, INK, 1.6, '5 4')
        s.text(x, y0 - 18, f"{t['mark']} {k}", '#666', size=14)
        s.text(x, y0 + 72, t['saw'] if cut else t['no'], SAW if cut else INK, size=17, bold=cut)
        if cut:
            s.arrow(x, y0 + 82, x, 176, SAW, 2)
    return s


def answers(s, x, y, row, t, w=62, h=30):
    for cut in row:
        s.rect(x, y, w - 4, h, SAW if cut else PALE, INK, 1.1, r=4, opacity=.28 if cut else .6)
        s.text(x + (w - 4) / 2, y + h / 2 + 5.5, t['saw'] if cut else t['no'], size=15, bold=cut)
        x += w


def eight(t, num):
    s, left = Sheet(700, 412), sorted(planks(4), key=lambda p: (len(p), [-a for a in p]))
    right = sorted((there(p) for p in left), key=list)
    s.text(145, 24, t['planks'], size=16, bold=True)
    s.text(553, 24, t['rows'], size=16, bold=True)
    for i, p in enumerate(left):
        j, y = right.index(there(p)), 42 + i * 46
        s.line(254, y + 15, 452, 42 + j * 46 + 15, [BLUE, ORANGE, '#398d76', '#9670b5'][i % 4], 2.2)
        plank(s, 45, y, 50, 30, p)
        answers(s, 460, 42 + j * 46, there(p), t)
        for x, yy in ((254, y + 15), (452, 42 + j * 46 + 15)):
            s.dot(x, yy, INK, 3.5)
    return s


def ten(t, num):
    s, u = Sheet(700, 330), 46
    three = [p for p in planks(6) if len(p) == 3]
    for i, p in enumerate(three):
        x, y = 50 + (i // 5) * 326, 22 + (i % 5) * 62
        if p not in OLIVER:
            s.rect(x - 9, y - 9, 6 * u + 18, 50, stroke=INK, width=3, r=6)
        plank(s, x, y, u, 32, p, 17)
    return s


def into_boxes(t, num):
    s = Sheet(700, 412)
    boxes = [(4,), (3, 1), (2, 2), (2, 1, 1), (1, 1, 1, 1)]
    left = sorted(planks(4), key=lambda p: (boxes.index(tuple(sorted(p, reverse=True))), [-a for a in p]))
    s.text(145, 24, t['planks'], size=16, bold=True)
    s.text(505, 24, t['boxes'], size=16, bold=True)
    for i, b in enumerate(boxes):
        mine = [k for k, p in enumerate(left) if tuple(sorted(p, reverse=True)) == b]
        y = 42 + sum(mine) / len(mine) * 46
        s.path(f'M448 {y - 3}V{y + 34}H562V{y - 3}', 'none', INK, 2.4)
        for k, a in enumerate(b):
            s.rect(455 + k * 25.5, y + 4, 23, 25, WOOD[a - 1], INK, 1.2, r=2)
            s.text(455 + k * 25.5 + 11.5, y + 22, a, size=15, bold=True)
        s.text(576, y + 20, f"{t['from_']} {len(mine)} {t['plank'][len(mine) > 1]}", at='start', size=14)
        for k in mine:
            s.arrow(254, 42 + k * 46 + 15, 441, y + 15, BLUE if len(mine) == 1 else ORANGE, 2)
    for i, p in enumerate(left):
        plank(s, 45, 42 + i * 46, 50, 30, p)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


PICTURES = [three_ways, note, marks, eight, ten, into_boxes, road]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
