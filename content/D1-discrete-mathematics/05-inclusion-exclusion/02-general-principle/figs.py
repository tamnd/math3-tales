"""The pictures of 5.2: the string with sixteen lists, the swinging sum, letter 71 and the dance of its lists."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BY_NUMBER, FAULTS, RUNNING, S, groups

SORTER = ('edmund', dict(coat='#3c4f63', hair='#8f8a82'))
SIGN = {True: ('+', BLUE), False: ('−', ORANGE)}

TEXT = {
    'en': dict(
        titles=['Sixteen lists on the string', 'The sum swings', 'The lists of letter 71', 'The dance of the eight lists', 'None, one, or at least one', 'Numbers with a 1, a 2 and a 3', 'The road to the reason'],
        faults=('wet', 'torn', 'paw print', 'no stamp'), blank='no heading', start='all', steps=('− 1 fault: 276', '+ 2 faults: 184', '− 3 faults: 60', '+ 4 faults: 8'),
        on='letter 71 is on it', off='letter 71 is not on it', add='add A', none='none: 31', some='at least one: 144', one='exactly one: 56', count='faults',
        bars=('all numbers', 'one digit missing', 'two digits missing', 'three digits missing'), left='left over', num='letters',
        road=[('Four lists', '175 − 276 = −101'), ('Pairs, triples, all', '184, 60, 8'), ('The sum is 31', 'but why?'), ('Ask one letter', '1 − 3 + 3 − 1 = 0'), ('Lists in pairs', 'one plus, one minus'), ('Sound letters', 'each counts once')]),
    'vi': dict(
        titles=['Mười sáu danh sách trên dây', 'Kết quả đung đưa', 'Các danh sách của lá thư số 71', 'Điệu nhảy của tám danh sách', 'Không, đúng một, hay ít nhất một', 'Các số có đủ 1, 2 và 3', 'Con đường đến lý do'],
        faults=('ướt', 'rách', 'dấu chân', 'mất tem'), blank='không tiêu đề', start='tất cả', steps=('− 1 lỗi: 276', '+ 2 lỗi: 184', '− 3 lỗi: 60', '+ 4 lỗi: 8'),
        on='có tên lá thư số 71', off='không có tên lá thư số 71', add='thêm lỗi A', none='không lỗi: 31', some='ít nhất một: 144', one='đúng một: 56', count='số lỗi',
        bars=('mọi con số', 'thiếu một chữ số', 'thiếu hai chữ số', 'thiếu ba chữ số'), left='còn lại', num='số thư',
        road=[('Bốn danh sách', '175 − 276 = −101'), ('Cặp, bộ ba, cả bốn', '184, 60, 8'), ('Kết quả là 31', 'nhưng vì sao?'), ('Hỏi một lá thư', '1 − 3 + 3 − 1 = 0'), ('Danh sách xếp đôi', 'một cộng, một trừ'), ('Thư lành lặn', 'mỗi lá đếm một lần')]),
}


def mark(s, fault, x, y):
    """A small sign for each fault: a drop, a jagged edge, a paw print, an empty place for a stamp."""
    if fault == 'A':
        s.path(f'M{x} {y - 8}q8 10 0 15q-8 -5 0 -15z', BLUE)
    elif fault == 'B':
        s.curve([(x - 8, y + 4), (x - 4, y - 5), (x, y + 4), (x + 4, y - 5), (x + 8, y + 4)], ORANGE, 2.5)
    elif fault == 'C':
        s.add(kit.paw(x, y, 1.05))
    else:
        s.add(f'<rect x="{x - 6}" y="{y - 7}" width="12" height="14" fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="3 2"/>')


def room(t, num):
    s = Sheet(700, 372)
    s.rect(0, 322, 700, 50, '#e9dfcb')
    top = lambda x: 22 + 26 * (1 - ((x - 350) / 342) ** 2)
    s.curve([(8 + 6.84 * i, top(8 + 6.84 * i)) for i in range(101)], INK, 1.8)
    for i, g in enumerate(groups(FAULTS)):
        x = 31 + i * 42.5
        s.rect(x - 18, top(x) + 4, 36, 112, SAND if g else '#fff', INK, 1.3)
        s.rect(x - 3, top(x) - 6, 6, 15, '#c9a66b', INK, 1)
        for k, fault in enumerate(g):
            mark(s, fault, x, top(x) + 25 + 24 * k)
        s.text(x, top(x) + 133, *SIGN[len(g) % 2 == 0], bold=True, size=20)
    for x, fault, words in zip((70, 220, 370, 540), FAULTS, t['faults'], strict=True):
        mark(s, fault, x, 204)
        s.text(x + 16, 209, words, at='start', size=15)
    s.add(kit.person(SORTER, 170, 342, .95, 1, -20), kit.person('oliver', 330, 344, .95, 1, 40), kit.person('alice', 470, 344, .95, -1, 45))
    s.path('M198 291 q14 -13 28 0 l9 3 h-37 z', '#3c4f63', INK, 1)
    s.add(kit.cat(590, 344, .85, look=-1))
    return s


def swing(t, num):
    s = Sheet(700, 316)
    at = lambda v: 200 + (v + 101) * 1.62
    s.line(at(0), 22, at(0), 292, GREY, 1.5, '5 5')
    s.text(at(0), 310, '0', GREY, size=15)
    for i, value in enumerate(RUNNING):
        y = 40 + i * 56
        if i:
            before, colour = at(RUNNING[i - 1]), BLUE if i % 2 == 0 else ORANGE
            s.line(before, y - 48, before, y, PALE, 1.5)
            s.arrow(before, y, at(value) + (9 if value < RUNNING[i - 1] else -9), y, colour, 4, head=13)
        s.text(16, y + 5, t['start'] if not i else t['steps'][i - 1], at='start', size=15)
        s.dot(at(value), y, INK if i < 4 else BLUE, 7)
        s.text(at(value) + (14 if i % 2 == 0 else -14), y + 6, num(value), at='start' if i % 2 == 0 else 'end', bold=True, size=16 if i < 4 else 20)
    return s


def heading(t, g):
    return g or t['blank']


def lists(t, num):
    s = Sheet(700, 372)
    for j in range(5):
        row, y, (sign, colour) = [g for g in groups(FAULTS) if len(g) == j], 14 + j * 64, SIGN[j % 2 == 0]
        s.text(34, y + 32, sign, colour, bold=True, size=26)
        for i, g in enumerate(row):
            w = 130 if not g else 84
            x, on = 375 + (i - (len(row) - 1) / 2) * 98 - w / 2, set(g) <= set('ACD')
            s.rect(x, y, w, 46, colour if on else '#fff', None if on else GREY, 1.3, r=5)
            s.text(x + w / 2, y + 29, heading(t, g), '#fff' if on else GREY, bold=on)
    for x, on, words in ((90, True, t['on']), (380, False, t['off'])):
        for k in range(2 if on else 1):
            s.rect(x - 24 * k, 340, 20, 20, SIGN[k == 1][1] if on else '#fff', None if on else GREY, 1.3, r=3)
        s.text(x + 28, 355, words, at='start', size=15)
    return s


def dance(t, num):
    s = Sheet(700, 236)
    for i, g in enumerate(('', 'C', 'D', 'CD')):
        x, more = 92 + i * 172, 'A' + g
        for y, name in ((14, g), (156, more)):
            sign, colour = SIGN[len(name) % 2 == 0]
            s.rect(x - 64, y, 128, 48, colour, r=6)
            s.text(x - 52, y + 31, sign, '#fff', bold=True, size=22)
            s.text(x + 12, y + 30, heading(t, name), '#fff', bold=True, size=16 if name else 14)
        s.arrow(x, 66, x, 152, INK, 2.5)
        s.text(x + 10, 114, t['add'], at='start', size=14)
        s.text(x, 228, '1 − 1 = 0' if len(g) % 2 == 0 else '−1 + 1 = 0', size=15)
    return s


def questions(t, num):
    s, x, u = Sheet(700, 210), 14, 672 / 175
    s.text(14, 90, t['count'] + ':', at='start', size=15)
    edges = [x]
    for k, n in enumerate(BY_NUMBER):
        w = n * u
        s.rect(x, 100, w - 2, 46, BLUE if k == 0 else ORANGE, opacity=(.75, .25, .45, .65, .9)[k])
        if k:
            s.text(x + w / 2, 90, k, size=15, bold=True)
        s.text(x + w / 2, 129, n, bold=True)
        x += w
        edges.append(x)
    s.text(edges[0] + 100, 90, '0', bold=True, size=15)
    s.size(edges[0], 156, edges[1] - 4, 156)
    s.text(14, 186, t['none'], at='start', bold=True, size=15)
    s.size(edges[1], 156, edges[5] - 2, 156, t['some'])
    s.size(edges[1], 62, edges[2] - 2, 62)
    s.text((edges[1] + edges[2]) / 2, 44, t['one'], bold=True, size=15)
    return s


def digits(t, num):
    s = Sheet(700, 286)
    for i, (v, words) in enumerate(zip((1000, 2187, 1536, 343), t['bars'], strict=True)):
        y, (sign, colour) = 14 + i * 46, SIGN[i % 2 == 0]
        s.text(190, y + 21, words, at='end', size=15)
        s.text(208, y + 23, sign, colour, bold=True, size=20)
        s.bar(222, y, v * .185, 30, colour, .75)
        s.text(222 + v * .185 + 8, y + 21, v, at='start', bold=True)
    s.line(20, 204, 680, 204, INK, 1.5)
    s.text(190, 244, f"{t['left']}: 6", at='end', bold=True)
    for i, n in enumerate((123, 132, 213, 231, 312, 321)):
        s.cell(222 + i * 76, 220, 66, 38, n, SAND, 1, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((room, swing, lists, dance, questions, digits, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


assert S == [175, 276, 184, 60, 8]
both(draw, TEXT)
