"""The pictures of tale 7.5."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import MOVES, moves, opened

TEXT = {
    'en': dict(left='left', mid='middle', right='right', a='note 2', b='the largest', c='note 2 again', move=('1 move', '3 moves'), own1='one move each', none='does nothing', note='note', step='step', one='one step', two='two steps', count='15 notes opened',
               g='A ground', g1='Note 0 needs no other note.', d='A way down', d1='Each note asks smaller ones.', e='Induction', e1='It climbs along the same way.', r='One value on each note', r1='2 to the n, sums, products, Fibonacci',
               t1='Eight lampshades on the left one of three posts', t2='The move of three shades in three parts', t3='A tree of notes: note 3, two notes 2, four notes 1 and eight notes 0', t4='Steps 8, 9 and 10 with an arrow from step 9 to step 10 and one from step 8', t5='A tree of notes from 5 down to 1 and 0', t6='Boxes that carry the result'),
    'vi': dict(left='trái', mid='giữa', right='phải', a='tờ số 2', b='cái lớn nhất', c='lại tờ số 2', move=('1 lần chuyển', '3 lần chuyển'), own1='mỗi tờ 1 lần chuyển', none='không làm gì', note='tờ', step='bậc', one='một bậc', two='hai bậc', count='15 lượt giở giấy',
               g='Có đáy', g1='Tờ số 0 không cần tờ nào khác.', d='Có đường đi xuống', d1='Tờ nào cũng hỏi tờ nhỏ hơn.', e='Quy nạp', e1='Đi lên theo chính đường ấy.', r='Mỗi tờ có một giá trị', r1='2 mũ n, tổng, tích, số Fibonacci',
               t1='Tám cái chụp đèn trên cọc bên trái trong ba cây cọc', t2='Việc chuyển ba cái chụp đèn chia làm ba phần', t3='Cây các tờ giấy: một tờ số 3, hai tờ số 2, bốn tờ số 1 và tám tờ số 0', t4='Các bậc 8, 9 và 10, một mũi tên từ bậc 9 và một mũi tên từ bậc 8 lên bậc 10', t5='Cây các tờ giấy từ số 5 xuống số 1 và số 0', t6='Các ô đỡ lấy kết luận'),
}


def posts(s, x, base, stacks, u, h, gap, top, n):
    """Three posts with stacks of shades. A shade k is drawn as a bell, wide at the bottom."""
    s.line(x, base, x + 3 * gap, base, INK, 4)
    for i, stack in enumerate(stacks):
        c = x + (i + .5) * gap
        s.line(c, base, c, top, '#8a5a2b', 5)
        for j, k in enumerate(stack):
            y, w = base - 2 - j * h, 9 + k * u
            s.path(f'M{c - w:.1f} {y:.1f}Q{c - w * .8:.1f} {y - h + 3:.1f} {c - w * .45:.1f} {y - h + 2:.1f}H{c + w * .45:.1f}Q{c + w * .8:.1f} {y - h + 3:.1f} {c + w:.1f} {y:.1f}z',
                   fill=ORANGE if k == n else BLUE, stroke='#fff', width=1.4, opacity=.9)


def draw(lang, t, num):
    s = Sheet(700, 270)
    posts(s, 50, 226, [range(8, 0, -1), [], []], 9.5, 22, 200, 34, 8)
    for i, k in enumerate(('left', 'mid', 'right')):
        s.text(150 + 200 * i, 254, t[k], bold=True)
    s.save('01', lang, t['t1'])

    s = Sheet(700, 372)
    held = {'A': [3, 2, 1], 'B': [], 'C': []}
    steps = moves(3)
    for row, (words, cut) in enumerate(((None, 0), ('a', 3), ('b', 4), ('c', 7))):
        done = {p: list(v) for p, v in held.items()}
        for _, a, b in steps[:cut]:
            done[b].append(done[a].pop())
        posts(s, 250, 82 + 90 * row, [done['A'], done['C'], done['B']], 12, 20, 140, 12 + 90 * row, 3)
        if words:
            s.arrow(212, 90 * row - 14, 212, 90 * row + 46, INK, 2, head=9)
            s.text(196, 90 * row + 14, t[words], at='end', bold=True)
            s.text(196, 90 * row + 34, t['move'][words != 'b'], at='end', size=15)
    s.save('02', lang, t['t2'])

    s = Sheet(700, 330)
    left, right = 10, 556
    for d in range(4):
        n, gap, y = 3 - d, (right - left) / 2 ** d, 14 + 82 * d
        w = 82 if n > 1 else 60 if n else 52
        for i in range(2 ** d):
            x = left + (i + .5) * gap
            if n:
                for k in (-1, 1):
                    s.line(x + k * w / 4, y + 48, x + k * gap / 4, y + 82, GREY, 2)
            s.rect(x - w / 2, y, w, 48, '#fbfaf5', INK, 1.6, r=4)
            s.text(x, y + 20, f"{t['note']} {n}", bold=True, size=15)
            s.text(x, y + 40, MOVES[n], ORANGE, bold=True, size=15)
        s.text(right + 14, y + 20, f"{2 ** d} ×", at='start', bold=True, size=15)
        s.text(right + 14, y + 40, t['own1'] if n else t['none'], at='start', size=14)
    s.save('03', lang, t['t3'])

    s = Sheet(700, 330)
    w, h, x0, y0 = 200, 48, 50, 250
    pts = [(x0, 294)]
    for i in range(3):
        pts += [(x0 + i * w, y0 - i * h), (x0 + (i + 1) * w, y0 - i * h)]
    s.poly(pts + [(x0 + 3 * w, 294)], SAND, INK, 1.8)
    for i in range(3):
        s.text(x0 + (i + .5) * w, y0 - i * h + 28, f"{t['step']} {8 + i}", bold=i == 2)
    end = (x0 + 2 * w + 40, y0 - 2 * h - 4)
    for i, c, up, back in ((0, ORANGE, 150, 60), (1, BLUE, 76, 34)):
        X, Y = x0 + (i + .5) * w, y0 - i * h - 6
        s.dot(X, Y + 1, c, 6)
        ex = end[0] + (24 if i == 0 else 0)
        s.path(f'M{X} {Y - 6}C{X} {Y - up} {ex - back} {end[1] - 74 + 30 * i} {ex - 4} {end[1] - 12}', stroke=c, width=2.8)
        s.poly([(ex, end[1]), (ex - 11, end[1] - 11), (ex + 1, end[1] - 15)], c)
    s.text(x0 + 1.0 * w - 30, y0 - 128, t['two'], ORANGE, at='end', bold=True)
    s.text(x0 + 1.5 * w + 16, y0 - h - 22, t['one'], BLUE, at='start', bold=True)
    s.add(kit.person(('bernard', dict(coat='#4b6b4a')), x0 + 2.62 * w, y0 - 2 * h, 1.0, -1))
    s.save('04', lang, t['t4'])

    s = Sheet(700, 330)
    places = []

    def tree(n, left, right, depth):
        a, b = (left + right) / 2, 34 + 66 * depth
        if n > 1:
            cut = left + (right - left) * opened(n - 1) / (opened(n) - 1)
            for m, l, r in ((n - 1, left, cut), (n - 2, cut, right)):
                s.line(a, b, (l + r) / 2, b + 66, GREY, 2)
                tree(m, l, r, depth + 1)
        places.append((a, b, n))

    tree(5, 10, 690, 0)
    for a, b, n in places:
        s.rect(a - 17, b - 17, 34, 34, ORANGE if n == 2 else '#fbfaf5', INK, 1.6, r=4)
        s.text(a, b + 6, n, '#fff' if n == 2 else INK, bold=True)
    assert len(places) == 15 and sum(n == 2 for _, _, n in places) == 3
    s.text(20, 40, t['count'], at='start', bold=True)
    s.save('05', lang, t['t5'])

    s = Sheet(700, 256)
    for i, k in enumerate('gde'):
        x = 8 + 230 * i
        s.rect(x, 168, 224, 72, SAND, INK, r=9)
        s.text(x + 112, 198, t[k], bold=True)
        s.text(x + 112, 222, t[k + '1'], size=14)
        s.arrow(x + 112, 164, 260 + 90 * i, 98, INK, 2)
    s.rect(170, 16, 360, 78, '#fff', ORANGE, 2.5, r=9)
    s.text(350, 48, t['r'], bold=True, size=18)
    s.text(350, 74, t['r1'], size=15)
    s.save('06', lang, t['t6'])


both(draw, TEXT)
