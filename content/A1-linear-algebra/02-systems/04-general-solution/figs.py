"""The seven pictures of A1 2.4, drawn from the receipts of the baker."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import ALICE, OLIVER, THREE, mix, stairs

PIVOT, HOT, FREE = (BLUE, .45), (ORANGE, .35), '#9670b5'
APPLE, PEAR = '#c0503c', '#8a9a34'  # each cake also has its letter
TEXT = {
    'en': dict(
        a='A', p='P', first='First receipt', second='Second receipt', coins='coins', rep='the same box again', new='nothing new', r='rank 1',
        x='price of an apple cake', y='price of a pear cake', plus='pear 1 up', minus='apple 1 down', alice='Alice', oliver='Oliver', mid='half and half', out='outside',
        cols=['apple', 'pear', 'plum', 'coins'], pivot='pivot', free='free: no pivot', whole='whole prices', stop='price below zero', sep=',',
        q1=['Is there a row', '0 = c, with c not 0?'], q2=['Does each column', 'have a pivot?'], yes='yes', no='no',
        ends=[('No solution', 'contradiction'), ('One solution', 'r = n'), ('Infinitely many', 'n − r free')], start='Echelon form',
        titles=['Two boxes: one apple cake and one pear cake for 10 coins, two of each for 20 coins',
                'Three equal rows 1 1 10 become one row with a pivot and two rows of zeros',
                'The line x + y = 10 between the axes, with four marked price lists and a step of one down and one up',
                'The points (7, 3) and (2, 8) on the line, with the middle point (4.5, 5.5) and the point (9, 1) outside',
                'A table with pivots in columns 1 and 3 and a free second column',
                'The part of the line without negative prices has eleven whole points',
                'A tree with two questions and three ends: no solution, one solution, infinitely many']),
    'vi': dict(
        a='T', p='L', first='Hóa đơn thứ nhất', second='Hóa đơn thứ hai', coins='đồng', rep='vẫn là hộp ấy', new='không có gì mới', r='hạng 1',
        x='giá bánh táo', y='giá bánh lê', plus='lê tăng 1', minus='táo giảm 1', alice='Alice', oliver='Oliver', mid='mỗi bên một nửa', out='nằm ngoài',
        cols=['táo', 'lê', 'mận', 'đồng'], pivot='phần tử trụ', free='tự do: không có phần tử trụ', whole='giá nguyên', stop='giá âm', sep=';',
        q1=['Có hàng 0 = c', 'với c khác 0 không?'], q2=['Cột nào cũng có', 'phần tử trụ không?'], yes='có', no='không',
        ends=[('Vô nghiệm', 'mâu thuẫn'), ('Một nghiệm', 'r = n'), ('Vô số nghiệm', 'n − r ẩn tự do')], start='Dạng bậc thang',
        titles=['Hai hộp bánh: một bánh táo và một bánh lê giá 10 đồng, mỗi loại hai chiếc giá 20 đồng',
                'Ba hàng 1 1 10 giống nhau trở thành một hàng có phần tử trụ và hai hàng số 0',
                'Đường x + y = 10 nằm giữa hai trục, có bốn bảng giá được đánh dấu và một bước táo giảm 1, lê tăng 1',
                'Hai điểm (7; 3) và (2; 8) trên đường thẳng, cùng điểm chính giữa (4,5; 5,5) và điểm (9; 1) nằm ngoài',
                'Bảng có phần tử trụ ở cột 1 và cột 3, cột thứ hai tự do',
                'Phần đường thẳng không có giá âm chứa mười một điểm nguyên',
                'Sơ đồ có hai câu hỏi và ba kết cục: vô nghiệm, một nghiệm, vô số nghiệm']),
}


def table(s, x, y, rows, num, w=40, h=34, fill=None):
    """An augmented matrix. It returns its width."""
    n = len(rows[0]) - 1
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            s.cell(x + j * (w + 4) + (12 if j == n else 0), y + i * (h + 4), w, h, num(int(v)), *(fill or {}).get((i, j), (SAND, 1)))
    wide, high = (n + 1) * (w + 4) + 8, len(rows) * (h + 4) - 4
    s.line(x + n * (w + 4) + 4, y - 3, x + n * (w + 4) + 4, y + high + 3, INK, 1.5)
    for side, turn in ((x - 6, 6), (x + wide + 6, -6)):
        s.path(f'M{side + turn} {y - 5}H{side}V{y + high + 5}H{side + turn}', stroke=INK, width=2)
    return wide


def cake(s, x, y, letter, colour):
    """A small cake that stands at (x, y)."""
    s.path(f'M{x - 23} {y - 24}h46l-7 24h-32z', '#e2b878', INK, 1.5)
    s.path(f'M{x - 26} {y - 24}q4 -24 26 -24t26 24z', colour, INK, 1.5)
    s.text(x, y - 27, letter, '#fff', size=15, bold=True)


def receipts(t, num):
    s = Sheet(700, 220)
    for x, count, word, total in ((40, 1, t['first'], 10), (370, 2, t['second'], 20)):
        s.text(x + 145, 28, word, bold=True)
        s.rect(x, 48, 290, 104, SAND, INK, 1.5, r=6)
        for k in range(2 * count):
            cake(s, x + 145 + (k - count + .5) * 64, 134, *((t['a'], APPLE) if k < count else (t['p'], PEAR)))
        s.text(x + 145, 186, f"{total} {t['coins']}", size=18, bold=True)
    return s


def nothing_new(t, num):
    s = Sheet(700, 210)
    rows = [[1, 1, 10]] * 3
    done = stairs(rows)[0]
    table(s, 180, 30, rows, num, 48)
    s.text(160, 91, t['rep'], at='end', size=15)
    s.text(160, 129, t['rep'], at='end', size=15)
    s.arrow(364, 84, 420, 84, INK, 2.5)
    table(s, 444, 30, done, num, 48, fill={(0, 0): PIVOT, **{(i, j): HOT for i in (1, 2) for j in range(3)}})
    s.text(526, 172, t['new'], size=15)
    s.text(526, 196, t['r'], bold=True)
    return s


def the_line(s, t, unit=34, x0=150, y0=385):
    p = s.plane(x0, y0, unit, (0, 11), (0, 10), names=(t['x'], t['y']))
    s.line(*p(0, 10), *p(10, 0), BLUE, 3)
    return p


def all_answers(t, num):
    s = Sheet(700, 440)
    p = the_line(s, t)
    for x in (10, 7, 5, 0):
        s.dot(*p(x, 10 - x), BLUE, 6.5)
        s.text(p(x, 0)[0] + 12, p(0, 10 - x)[1] - 8, f"({x}{t['sep']} {10 - x})", at='start', size=15)
    s.arrow(*p(7, 3), *p(6, 3), INK, 2, head=8)
    s.arrow(*p(6, 3), *p(6, 4), INK, 2, head=8)
    s.text(p(7.1, 0)[0], p(0, 3)[1] + 20, t['minus'], at='end', size=15)
    s.text(p(6, 0)[0] - 8, p(0, 3.4)[1], t['plus'], at='end', size=15)
    return s


def between(t, num):
    s = Sheet(700, 440)
    p = the_line(s, t)
    mid, out = mix(ALICE, OLIVER, .5), mix(ALICE, OLIVER, -.4)
    s.line(*p(*ALICE), *p(*OLIVER), ORANGE, 6)
    for point, word, r in ((OLIVER, t['oliver'], 7), (mid, t['mid'], 7), (ALICE, t['alice'], 7), (out, t['out'], 7)):
        s.dot(*p(*point), INK, r)
        s.text(p(point[0], 0)[0] + 14, p(0, point[1])[1] - 8, f"{word} ({num(round(point[0], 1))}{t['sep']} {num(round(point[1], 1))})", at='start', bold=True)
    return s


def long_step(t, num):
    s = Sheet(700, 250)
    done, places = stairs(THREE)
    w, x, y = 74, 180, 60
    s.rect(x + w + 1, y - 12, w + 6, 102, FREE, FREE, 2, r=6, opacity=.12)
    table(s, x, y, done, num, w, 38, {(i, j): PIVOT for i, j in enumerate(places)})
    for j, word in enumerate(t['cols']):
        s.text(x + j * (w + 4) + w / 2 + (12 if j == 3 else 0), y - 24, word, size=15, bold=True)
    s.path(f'M{x - 2} {y - 2}V{y + 40}H{x + 2 * (w + 4) - 2}V{y + 82}', stroke=INK, width=3)
    s.arrow(x + w * 1.5 + 4, 188, x + w * 1.5 + 4, 156, INK, 2, head=9)
    s.text(x + w * 1.5 + 4, 208, t['free'], bold=True)
    s.rect(400, 194, 20, 20, PIVOT[0], opacity=PIVOT[1], r=3)
    s.text(428, 210, t['pivot'], at='start', size=15)
    return s


def whole(t, num):
    s = Sheet(700, 470)
    p = s.plane(180, 388, 28, (-2, 12), (-2, 12), names=(t['x'], t['y']), step=2)
    s.line(*p(-2, 12), *p(12, -2), GREY, 2, '6 6')
    s.line(*p(0, 10), *p(10, 0), BLUE, 3)
    for k in range(11):
        s.dot(*p(k, 10 - k), BLUE, 6)
    s.text(p(4.4, 0)[0] + 12, p(0, 6.4)[1], t['whole'], at='start', bold=True)
    s.text(p(11, 0)[0] + 34, p(0, -1.4)[1] + 4, t['stop'], at='start', size=15)
    s.text(p(-1.6, 0)[0] - 10, p(0, 10.8)[1], t['stop'], at='end', size=15)
    return s


def tree(t, num):
    s = Sheet(700, 320)

    def box(x, y, w, title, line, fill=SAND):
        s.rect(x, y, w, 62, fill, INK, r=9)
        s.text(x + w / 2, y + 27, title, bold=True)
        s.text(x + w / 2, y + 48, line, size=14 if fill != '#fff' else 15)

    s.rect(20, 20, 150, 62, SAND, INK, r=9)
    s.text(95, 56, t['start'], bold=True)
    box(220, 20, 200, *t['q1'], '#fff')
    box(220, 136, 200, *t['q2'], '#fff')
    s.arrow(174, 51, 216, 51, INK, 2)
    s.arrow(424, 51, 492, 51, INK, 2)
    s.text(456, 40, t['yes'], size=15)
    s.arrow(320, 86, 320, 132, INK, 2)
    s.text(332, 114, t['no'], at='start', size=15)
    s.arrow(424, 167, 492, 167, INK, 2)
    s.text(456, 156, t['yes'], size=15)
    s.path('M320 202V277H486', stroke=INK, width=2)
    s.arrow(480, 277, 492, 277, INK, 2)
    s.text(332, 236, t['no'], at='start', size=15)
    for y, end in ((20, 0), (136, 1), (246, 2)):
        box(496, y, 184, *t['ends'][end])
    return s


PICTURES = [receipts, nothing_new, all_answers, between, long_step, whole, tree]


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
