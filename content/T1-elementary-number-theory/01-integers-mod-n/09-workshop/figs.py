"""The five pictures of the workshop of T1 Chapter 1: strings on a clock face, raisins in two tins, beans on a tray, and the box of the next chapter."""
from math import atan2, cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import CUPS, FIVES, family, loops, tin

GREEN, RED, WOOD = '#5b8a3c', '#b8341b', '#ead9b5'
COLOURS = [ORANGE, BLUE, GREEN, INK, '#8a5a9c', '#a07b1f']
DASHES = ['', '10 5', '4 4', '16 4 4 4', '7 3', '2 4']
TRAY, FOUR = 'rrwrw', 'rwrw'

TEXT = {
    'en': dict(rest='cup 0 stays alone', times='times {}', count=['six loops of two', 'four loops of three', 'one loop of twelve'], first='the loop of cup 1', other='two copies of it',
               tins=['3 rows of 4', '4 rows of 6'], turn='turn', five='five saucers: five pictures', four='four saucers: two pictures', again='the same again',
               door=['7 cups, times 2', '7 cups, times 3', 'units of 8, times 3'], sub=['two loops of three', 'one loop of six', 'two loops of two'],
               titles=['A clock face with twelve cups and cup 0 beside it. Strings for the multiplier 5 make three loops of four', 'Three clock faces with strings for the multipliers 12, 3 and 2',
                       'Two baking tins with numbered raisins. The tin with 4 rows of 6 has twelve empty holes', 'Five turns of a tray with five saucers, and four turns of a tray with four', 'Three rings of cups with strings']),
    'vi': dict(rest='tách 0 đứng riêng', times='nhân {}', count=['sáu vòng hai tách', 'bốn vòng ba tách', 'một vòng mười hai tách'], first='vòng dây của tách 1', other='hai vòng giống hệt',
               tins=['3 hàng 4 cột', '4 hàng 6 cột'], turn='xoay', five='năm đĩa: năm hình', four='bốn đĩa: hai hình', again='lại như lúc đầu',
               door=['7 tách, nhân 2', '7 tách, nhân 3', 'số khả nghịch mod 8, nhân 3'], sub=['hai vòng ba tách', 'một vòng sáu tách', 'hai vòng hai tách'],
               titles=['Mặt đồng hồ có mười hai tách, tách 0 đứng bên cạnh. Dây của số nhân 5 làm thành ba vòng, mỗi vòng bốn tách', 'Ba mặt đồng hồ với dây của các số nhân 12, 3 và 2',
                       'Hai khuôn bánh với các quả nho có đánh số. Khuôn 4 hàng 6 cột có mười hai lỗ trống', 'Năm lần xoay một khay năm đĩa và bốn lần xoay một khay bốn đĩa', 'Ba vòng tách có nối dây']),
}


def place(cx, cy, r, k, n):
    a = 2 * pi * k / n
    return cx + r * sin(a), cy - r * cos(a)


def bow(s, p, q, stop, colour, dash, head, centre):
    """A string that bends to the centre, so that it does not touch the cup between p and q."""
    (x, y), (u, v), (cx, cy) = p, q, centre
    m, n = (x + u) / 2, (y + v) / 2
    m, n = m + .35 * (cx - m), n + .35 * (cy - n)
    a, b = atan2(n - y, m - x), atan2(v - n, u - m)
    x, y, u, v = x + stop * cos(a), y + stop * sin(a), u - (stop + 1) * cos(b), v - (stop + 1) * sin(b)
    s.path(f'M{x:.1f} {y:.1f}Q{m:.1f} {n:.1f} {u - .7 * head * cos(b):.1f} {v - .7 * head * sin(b):.1f}', stroke=colour, width=3, extra=f'stroke-dasharray="{dash}"' if dash else '')
    s.poly([(u, v), (u - head * cos(b - .42), v - head * sin(b - .42)), (u - head * cos(b + .42), v - head * sin(b + .42))], colour, colour, .5)


def string(s, p, q, stop, colour, dash='', both_ways=False, head=12):
    """A straight string from the edge of the cup p to the edge of the cup q, with an arrow at its end."""
    (x, y), (u, v) = p, q
    a = atan2(v - y, u - x)
    x, y, u, v = x + stop * cos(a), y + stop * sin(a), u - (stop + 1) * cos(a), v - (stop + 1) * sin(a)
    back = .7 * head if both_ways else 0
    s.path(f'M{x + back * cos(a):.1f} {y + back * sin(a):.1f}L{u - .7 * head * cos(a):.1f} {v - .7 * head * sin(a):.1f}', stroke=colour, width=3, extra=f'stroke-dasharray="{dash}"' if dash else '')
    for i, j, b in ((u, v, a), (x, y, a + pi))[:2 if both_ways else 1]:
        s.poly([(i, j), (i - head * cos(b - .42), j - head * sin(b - .42)), (i - head * cos(b + .42), j - head * sin(b + .42))], colour, colour, .5)


def tie(s, at, all_loops, stop, head=12, centre=None):
    """The strings of all loops. Two cups that lead to each other have one string with two arrows."""
    for i, loop in enumerate(all_loops):
        for j, k in enumerate(loop[:1] if len(loop) == 2 else loop):
            to, dash = loop[(j + 1) % len(loop)], DASHES[i % 6] if len(all_loops) > 1 else ''
            if centre and (to - k) % 12 in (2, 10):
                bow(s, at[k], at[to], stop, COLOURS[i % 6], dash, head, centre)
            else:
                string(s, at[k], at[to], stop, COLOURS[i % 6], dash, len(loop) == 2, head)


def cup(s, x, y, r, words, fill='#fff', colour=INK, size=16):
    s.dot(x, y, fill, r)
    s.ring(x, y, r, r, INK, 2, dash=None)
    s.text(x, y + size * .36, words, colour, bold=True, size=size)


def clock(s, cx, cy, r, cup_r, all_loops, size=16, head=12):
    s.ring(cx, cy, r + cup_r + 9, r + cup_r + 9, GREY, 1.4, dash=None)
    at = {k: place(cx, cy, r, k, 12) for k in range(1, 13)}
    tie(s, at, all_loops, cup_r + 1, head, (cx, cy))
    for k, (x, y) in at.items():
        cup(s, x, y, cup_r, k, size=size)


def tray(s, cx, cy, beans):
    s.ring(cx, cy, 40, 40, GREY, 1.6, dash=None)
    s.poly([(cx, cy - 48), (cx - 6, cy - 58), (cx + 6, cy - 58)], INK, INK, .5)
    for i, b in enumerate(beans):
        x, y = place(cx, cy, 25, i, len(beans))
        s.dot(x, y, RED if b == 'r' else '#fff', 10)
        s.ring(x, y, 10, 10, INK, 1.8, dash=None)


def draw(lang, t, num):
    s = Sheet(700, 372)
    clock(s, 220, 186, 142, 21, FIVES, 18)
    for i, (y, words) in enumerate(((130, t['first']), (180, t['other']), (206, ''))):
        s.path(f'M440 {y}h46', stroke=COLOURS[i], width=3, extra=f'stroke-dasharray="{DASHES[i]}"' if DASHES[i] else '')
        s.text(500, y + (18 if i == 1 else 5), words, at='start', size=16)
    s.text(440, 88, t['times'].format(5), at='start', bold=True, size=18)
    cup(s, 424, 306, 21, 0, SAND, size=18)
    s.text(458, 312, t['rest'], at='start', size=16)
    s.save('01', lang, t['titles'][0])

    s = Sheet(700, 282)
    for i, a in enumerate((12, 3, 2)):
        cx = 118 + 232 * i
        clock(s, cx, 116, 90, 13, loops(a, CUPS), 14, 9)
        s.text(cx, 252, t['times'].format(a), bold=True)
        s.text(cx, 273, t['count'][i], size=15)
    s.save('02', lang, t['titles'][1])

    s = Sheet(700, 262)
    for x0, rows, columns, words in ((30, 3, 4, t['tins'][0]), (330, 4, 6, t['tins'][1])):
        holes, w = tin(rows, columns), 54
        s.rect(x0, 10, w * columns + 12, w * rows + 6, WOOD, INK, 2, 10)
        for r in range(rows):
            for c in range(columns):
                x, y, k = x0 + 6 + w * (c + .5), 13 + w * (r + .5), holes.get((r, c))
                s.dot(x, y, '#fff', 22)
                s.ring(x, y, 22, 22, INK if k is not None else GREY, 1.8, dash=None if k is not None else '4 4')
                if k is not None:
                    s.dot(x, y, '#5a3a5e', 14)
                    s.text(x, y + 5, k, '#fff', bold=True, size=15)
        s.text(x0 + 6 + w * columns / 2, w * rows + 38, words, bold=True)
    s.save('03', lang, t['titles'][2])

    s = Sheet(700, 312)
    for y, turns, words in ((66, family(TRAY) + [TRAY], t['five']), (224, family(FOUR) * 2, t['four'])):
        for i, beans in enumerate(turns):
            x = 48 + 121 * i
            tray(s, x, y, beans)
            if i < len(turns) - 1:
                s.arrow(x + 45, y, x + 76, y, INK, 2.2)
                s.text(x + 60, y - 10, t['turn'], size=14)
        s.text(8, y + 66, words, at='start', bold=True, size=15)
        s.text(48 + 121 * (2 if y > 100 else 5) + (0 if y > 100 else 44), y + 66, t['again'], at='middle' if y > 100 else 'end', size=15)
    s.save('04', lang, t['titles'][3])

    s = Sheet(700, 262)
    seven, eight = {k: k - 1 for k in range(1, 7)}, {1: 0, 3: 1, 5: 2, 7: 3}
    for i, (spots, n, group) in enumerate(((seven, 6, loops(2, 7)), (seven, 6, loops(3, 7)), (eight, 4, [[1, 3], [5, 7]]))):
        cx = 118 + 232 * i
        at = {k: place(cx, 104, 74, j, n) for k, j in spots.items()}
        tie(s, at, group, 18)
        for k, (x, y) in at.items():
            cup(s, x, y, 17, k)
        s.text(cx, 230, t['door'][i], bold=True, size=15)
        s.text(cx, 252, t['sub'][i], size=15)
    s.save('05', lang, t['titles'][4])


both(draw, TEXT)
