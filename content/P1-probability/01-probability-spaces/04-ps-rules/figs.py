"""The six pictures of P1 1.4: a strip with five places, signs taken together, overlaps, lamps, and a sum that is too large."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import PLACES, TOGETHER, pearls, six

TEXT = {
    'en': dict(
        places=['garden', 'tea house', 'kite loft', 'orchard', 'ferry'], sign='the sign at the garden: not here', half='half',
        signs=['1 sign', '2 signs', '3 signs', '4 signs', '5 signs'], ok='probably', no='less than half', never='never true', left='left',
        first='first die: 6', second='second die: 6', both_='both', lamp='lamp', night='night {}', counted='counted at lamp {}', none='not counted',
        dice='number of dice', oliver='sum of Oliver: n/6', exact='exact chance', one='1',
        road=[('Three rules', 'the wall in the hall'), ('Opposite', '1 minus the chance'), ('Larger event', 'at least as likely'), ('Or', 'take the overlap away'), ('Union bound', 'the sum is enough'), ('And', 'good promises wear out')],
        titles=['A strip cut into five pieces of different lengths for garden, tea house, kite loft, orchard and ferry. The sign at the garden stands for the other four pieces',
                'Five strips. From one to five signs take their pieces away. What is left is 0.7, 0.45, 0.25, 0.1 and 0',
                'A square of 36 cells for two dice. The bottom row and the last column are coloured and share the corner cell',
                'Five rows for five nights with six lamps each. In each night with a dark lamp the first dark one has a ring',
                'A straight line that rises above 1 at more than six dice, and a curve of points that stays below 1',
                'Six steps: three rules, opposite, larger event, or, union bound, and']),
    'vi': dict(
        places=['vườn', 'quán trà', 'gác diều', 'vườn cây ăn quả', 'bến phà'], sign='tấm biển ở vườn: không ở đây', half='một nửa',
        signs=['1 tấm', '2 tấm', '3 tấm', '4 tấm', '5 tấm'], ok='có lẽ', no='chưa tới một nửa', never='không bao giờ', left='còn',
        first='con thứ nhất ra 6', second='con thứ hai ra 6', both_='cả hai', lamp='đèn', night='đêm {}', counted='tính ở ngọn số {}', none='không tính',
        dice='số con xúc xắc', oliver='tổng của Oliver: n/6', exact='xác suất đúng', one='1',
        road=[('Ba điều luật', 'bức tường ở sảnh'), ('Biến cố đối', '1 trừ đi xác suất'), ('Biến cố lớn hơn', 'xác suất không nhỏ hơn'), ('Phép hoặc', 'bớt đi phần chung'), ('Bất đẳng thức Boole', 'chỉ cần tính tổng'), ('Phép và', 'lời hứa hao dần')],
        titles=['Một dải cắt thành năm mảnh dài ngắn khác nhau cho vườn, quán trà, gác diều, vườn cây ăn quả và bến phà. Tấm biển ở vườn ứng với bốn mảnh còn lại',
                'Năm dải. Từ một đến năm tấm biển lần lượt lấy đi mảnh của mình. Phần còn lại là 0,7, 0,45, 0,25, 0,1 và 0',
                'Hình vuông 36 ô cho hai con xúc xắc. Hàng dưới cùng và cột cuối cùng được tô màu và có chung ô ở góc',
                'Năm hàng cho năm đêm, mỗi hàng sáu ngọn đèn. Đêm nào có đèn tắt thì ngọn tắt đầu tiên được khoanh',
                'Một đường thẳng vượt quá 1 khi có hơn sáu con xúc xắc, và một dãy điểm uốn cong luôn nằm dưới 1',
                'Sáu bước: ba điều luật, biến cố đối, biến cố lớn hơn, phép hoặc, bất đẳng thức Boole, phép và']),
}
X, W = 40, 620


def tiger(s, t, num):
    x = X
    for k, (name, p) in enumerate(zip(t['places'], PLACES, strict=True)):
        w = W * float(p)
        s.rect(x, 40, w, 50, ORANGE if k == 0 else BLUE, '#fff', 2, opacity=.65 if k == 0 else .4)
        s.text(x + w / 2, 61, name, size=12 if len(name) > 11 else 16 if w > 80 else 14)
        s.text(x + w / 2, 82, num(float(p), 2), size=15)
        x += w
    s.line(X + W / 2, 26, X + W / 2, 100, INK, 2, '5 4')
    s.text(X + W / 2, 18, t['half'], size=15)
    a = X + W * float(PLACES[0])
    s.path(f'M{a} 106V116H{X + W}V106', stroke=INK, width=2)
    s.text((a + X + W) / 2, 138, t['sign'], bold=True)


def signs(s, t, num):
    x0, w0 = 100, 400
    s.text(x0 + w0 / 2, 20, t['half'], size=15)
    for k, left in enumerate(TOGETHER):
        y = 34 + k * 42
        s.text(x0 - 12, y + 22, t['signs'][k], at='end')
        x = x0
        for i, p in enumerate(PLACES):
            w = w0 * float(p)
            gone = i <= k
            s.rect(x, y, w, 32, '#fff' if gone else BLUE, PALE if gone else '#fff', 1.5, opacity=1 if gone else .5)
            x += w
        ok = left > .5
        s.text(x0 + w0 + 16, y + 22, f'{num(float(left), 2)}  {t["ok"] if ok else t["no"] if left else t["never"]}', BLUE if ok else INK, at='start', bold=ok, size=15)
    s.line(x0 + w0 / 2, 26, x0 + w0 / 2, 34 + 5 * 42, INK, 2, '5 4')


def cells(s, t, _):
    x0, y0, w, h = 210, 20, 46, 32
    for r in range(6):
        for c in range(6):
            x, y = x0 + c * w, y0 + r * h
            colour = BLUE if r == 5 else ORANGE if c == 5 else SAND
            if r == c == 5:
                s.poly([(x + 1, y + 1), (x + w - 2, y + 1), (x + 1, y + h - 2)], ORANGE, opacity=.65)
                s.poly([(x + w - 2, y + 1), (x + w - 2, y + h - 2), (x + 1, y + h - 2)], BLUE, opacity=.65)
                s.rect(x + 1, y + 1, w - 3, h - 3, stroke=INK, width=2.5)
            else:
                s.rect(x + 1, y + 1, w - 3, h - 3, colour, r=3, opacity=.55 if colour != SAND else 1)
    s.text(x0 - 14, y0 + 5 * h + 21, t['first'], at='end', bold=True)
    s.text(x0 + 6 * w + 12, y0 + 40, t['second'], at='start', bold=True)
    s.text(x0 + 6 * w + 12, y0 + 5 * h + 21, t['both_'], at='start')


def lamps(s, t, _):
    dark = [{3}, set(), {2, 5}, {1, 2, 4}, {6}]
    s.text(116, 24, t['lamp'], at='end', size=15)
    for j in range(1, 7):
        s.text(100 + j * 58, 24, j, GREY)
    for i, out in enumerate(dark):
        y = 54 + i * 42
        s.text(116, y + 6, t['night'].format(i + 1), at='end')
        s.line(136, y, 470, y, PALE, 2)
        for j in range(1, 7):
            x = 100 + j * 58
            s.ring(x, y, 11, colour=INK, width=2, dash='')
            s.dot(x, y, INK if j in out else '#ffe9a8', 10)
        if out:
            s.ring(100 + min(out) * 58, y, 18, colour=ORANGE, width=3, dash='')
        s.text(496, y + 6, t['counted'].format(min(out)) if out else t['none'], ORANGE if out else GREY, at='start', bold=bool(out))


def ceiling(s, t, num):
    x0, y0, dx, uy = 70, 270, 46, 180
    s.line(x0, y0, 660, y0, INK, 2)
    s.line(x0, y0, x0, 24, INK, 2)
    s.line(x0, y0 - uy, 660, y0 - uy, GREY, 2, '6 5')
    s.text(x0 - 12, y0 - uy + 5, '1', at='end')
    s.text(x0 - 12, y0 + 5, '0', at='end')
    s.curve([(x0 + n * dx, y0 - uy * float(pearls(n))) for n in (0, 8)], ORANGE)
    for n in range(1, 13):
        x = x0 + n * dx
        s.text(x, y0 + 22, n, size=15)
        s.dot(x, y0 - uy * float(six(n)), BLUE, 6)
        if n <= 7:
            s.dot(x, y0 - uy * float(pearls(n)), ORANGE, 4)
    s.text(x0 + 8 * dx + 12, y0 - uy * 8 / 6 + 10, t['oliver'], ORANGE, at='start', bold=True)
    s.text(x0 + 9 * dx, y0 - uy * .62, t['exact'], BLUE, at='start', bold=True)
    s.text(x0 + 6 * dx, y0 + 48, t['dice'], size=15)


def draw(lang, t, num):
    for i, (make, height) in enumerate([(tiger, 152), (signs, 256), (cells, 226), (lamps, 246), (ceiling, 332)]):
        s = Sheet(700, height)
        make(s, t, num)
        s.save(f'0{i + 1}', lang, t['titles'][i])
    s = Sheet(700, 215)
    s.road(t['road'])
    s.save('06', lang, t['titles'][5])


both(draw, TEXT)
