"""The pictures of tale 7.5."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import MOVES, moves, opened

TEXT = {
    'en': dict(left='left', mid='middle', right='right', a='note 2', b='the largest', c='note 2 again', call='calls', note='note', none='Do nothing.', back='gives back', step='step', one='one', two='two', count='15 notes opened',
               g='A ground', g1='Note 0 needs no other note.', d='A way down', d1='Each note asks smaller ones.', e='Induction', e1='It climbs along the same way.', r='One value on each note', r1='2 to the n, sums, products, Fibonacci',
               t1='Eight lampshades on the left one of three posts', t2='The move of three shades in three parts', t3='A chain of notes from 3 down to 0 and the results back up', t4='Four steps with an arrow from the step below and one from two steps below', t5='A tree of notes from 5 down to 1 and 0', t6='Boxes that carry the result'),
    'vi': dict(left='trái', mid='giữa', right='phải', a='tờ số 2', b='cái lớn nhất', c='lại tờ số 2', call='gọi', note='tờ số', none='Không làm gì cả.', back='trả lại', step='bậc', one='một', two='hai', count='15 lượt giở giấy',
               g='Có đáy', g1='Tờ số 0 không cần tờ nào khác.', d='Có đường đi xuống', d1='Tờ nào cũng hỏi tờ nhỏ hơn.', e='Quy nạp', e1='Đi lên theo chính đường ấy.', r='Mỗi tờ có một giá trị', r1='2 mũ n, tổng, tích, số Fibonacci',
               t1='Tám cái chụp đèn trên cọc bên trái trong ba cây cọc', t2='Việc chuyển ba cái chụp đèn chia làm ba phần', t3='Chuỗi các tờ giấy từ số 3 xuống số 0 và kết quả đi ngược lên', t4='Bốn bậc thang, mũi tên từ bậc ngay dưới và từ dưới hai bậc', t5='Cây các tờ giấy từ số 5 xuống số 1 và số 0', t6='Các ô đỡ lấy kết luận'),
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


def paper(s, x, y, w, h, title, words=''):
    s.poly([(x, y), (x + w - 14, y), (x + w, y + 14), (x + w, y + h), (x, y + h)], '#fbfaf5', INK, 1.6)
    s.path(f'M{x + w - 14} {y}v14h14', stroke=INK, width=1.6)
    s.text(x + w / 2, y + 27, title, bold=True)
    if words:
        s.text(x + w / 2, y + 48, words, size=14)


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
            s.text(196, 90 * row + 34, '3' if words != 'b' else '1', at='end', size=15)
    s.save('02', lang, t['t2'])

    s = Sheet(700, 250)
    for i, n in enumerate((3, 2, 1, 0)):
        x = 16 + 176 * i
        paper(s, x, 90, 140, 66, f"{t['note']} {n}", t['none'] if n == 0 else '')
        if n:
            s.path(f'M{x + 74} 84Q{x + 158} 20 {x + 236} 80', stroke=INK, width=2)
            s.poly([(x + 242, 85), (x + 230, 81), (x + 238, 73)], INK)
            s.text(x + 158, 42, t['call'], size=15)
            s.path(f'M{x + 242} 164Q{x + 158} 226 {x + 80} 168', stroke=ORANGE, width=2.4)
            s.poly([(x + 73, 162), (x + 85, 165), (x + 78, 175)], ORANGE)
            s.text(x + 158, 222, f"{t['back']} {MOVES[n - 1]}", ORANGE, bold=True, size=15)
    s.arrow(60, 160, 60, 206, ORANGE, 2.4)
    s.text(60, 226, MOVES[3], ORANGE, bold=True, size=18)
    s.save('03', lang, t['t3'])

    s = Sheet(700, 300)
    w, h, x0, y0 = 150, 48, 50, 236
    pts = [(x0, 276)]
    for i in range(4):
        pts += [(x0 + i * w, y0 - i * h), (x0 + (i + 1) * w, y0 - i * h)]
    s.poly(pts + [(x0 + 4 * w, 276)], SAND, INK, 1.8)
    for i, name in enumerate(('n - 1', 'n', 'n + 1', 'n + 2')):
        s.text(x0 + (i + .5) * w, y0 - i * h + 26, f"{t['step']} {name}", bold=i == 3)
        s.dot(x0 + (i + .5) * w, y0 - i * h - 7, INK if i < 3 else ORANGE, 7)
    x = lambda i: x0 + (i + .5) * w
    y = lambda i: y0 - i * h - 12
    for a, c, up in ((1, ORANGE, 118), (2, BLUE, 22)):
        X, Y, X2, Y2 = x(a), y(a) - 4, x(3) - 10, y(3) - 2
        s.path(f'M{X} {Y}C{X} {Y - up} {X2 - 60} {Y2 - 26} {X2 - 8} {Y2 - 5}' if a == 1 else f'M{X} {Y}C{X} {Y - 40} {X2 - 40} {Y2 + 2} {X2 - 8} {Y2 + 4}', stroke=c, width=2.8)
    s.poly([(x(3) - 9, y(3) - 4), (x(3) - 22, y(3) - 14), (x(3) - 26, y(3) - 3)], ORANGE)
    s.poly([(x(3) - 9, y(3) + 3), (x(3) - 24, y(3) - 1), (x(3) - 22, y(3) + 11)], BLUE)
    s.text(x(1) + 8, y(3) - 12, t['two'], ORANGE, bold=True)
    s.text(x(2) + 44, y(2) - 18, t['one'], BLUE, bold=True)
    s.add(kit.cat(x(0) - 40, y0, .55))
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
