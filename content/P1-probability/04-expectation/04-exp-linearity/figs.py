"""The seven pictures of P1 4.4, drawn from the orders and the chances in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import ORDERS, law, right

ALICE, OLIVER, ABEL = '#d9a41c', '#2f6f8f', '#8a6bb0'
WHO, SKIN = (ALICE, OLIVER, ABEL), '#f0c9a4'
NAMES = ['Alice', 'Oliver', 'Abel']
CASES = [(1, 1, 1), (1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, 0), (0, 0, 0)]
APART = [(1, 0, 0), (1, 0, 0), (0, 1, 0), (0, 1, 0), (0, 0, 1), (0, 0, 1)]
TEXT = {
    'en': dict(
        thanks='Thank you!', mine='That one is mine!', case='case {}', right='right: {}',
        rows='along the rows', cols='down the columns', total='together 6',
        both=['the ones stand together', 'the ones avoid each other'], mean='mean {}',
        n='{} guests', hats='right hats', law=['right hats', 'pennies'], old='{} of 6',
        road=[('Fifty hats', 'all orders weigh the same'), ('Six cases', 'the mean is 1'), ('Turn the napkin', 'count by columns'),
              ('One guest', 'a chance of 1 in 50'), ('Add the means', 'dependence does not matter'), ('A new value', 'old weights, moved hooks')],
        titles=['A boy behind a table with a heap of hats, and three guests with hats of the wrong colour',
                'Six cases. In each, three heads with hats: three right hats, one right hat three times, and none twice',
                'A table with six ones. The row totals are 3, 1, 1, 1, 0, 0. The column totals are 2, 2, 2. Both give 6',
                'Two tables with two ones in each column. Row totals 3, 1, 1, 1, 0, 0 and 1, 1, 1, 1, 1, 1',
                'Bars for the number of right hats with 3, 4 and 50 guests, each with a finger at 1',
                'Two rods with the weights 2, 3 and 1. Above at 0, 1, 3 with the finger at 1, below at 0, 1, 9 with the finger at 2',
                'Six steps from fifty hats to the mean of a new value']),
    'vi': dict(
        thanks='Cảm ơn cậu!', mine='Mũ kia của tôi mà!', case='trường hợp {}', right='đúng: {}',
        rows='cộng theo hàng', cols='cộng theo cột', total='tổng cộng 6',
        both=['các số 1 đứng chụm lại', 'các số 1 tránh nhau'], mean='trung bình {}',
        n='{} khách', hats='số mũ đúng', law=['số mũ đúng', 'số xu'], old='{} trên 6',
        road=[('Năm mươi chiếc mũ', 'mọi thứ tự nặng như nhau'), ('Sáu trường hợp', 'trung bình là 1'), ('Xoay tờ giấy', 'đếm theo cột'),
              ('Một vị khách', 'xác suất 1 phần 50'), ('Cộng trung bình', 'phụ thuộc cũng không sao'), ('Giá trị mới', 'cân giữ nguyên, móc dời')],
        titles=['Cậu bé sau chiếc bàn có đống mũ, và ba vị khách đội mũ sai màu',
                'Sáu trường hợp, mỗi trường hợp ba người đội mũ: một lần đúng cả ba, ba lần đúng một, hai lần không ai đúng',
                'Bảng có sáu số 1. Tổng các hàng là 3, 1, 1, 1, 0, 0. Tổng các cột là 2, 2, 2. Cả hai đều cho 6',
                'Hai bảng, mỗi cột có hai số 1. Tổng các hàng là 3, 1, 1, 1, 0, 0 và 1, 1, 1, 1, 1, 1',
                'Các cột cho số mũ đúng khi có 3, 4 và 50 khách, ngón tay đều ở 1',
                'Hai thanh với các quả cân 2, 3 và 1. Trên treo ở 0, 1, 3, ngón tay ở 1. Dưới treo ở 0, 1, 9, ngón tay ở 2',
                'Sáu bước, từ năm mươi chiếc mũ đến trung bình của một giá trị mới']),
}

def finger(s, x, y):
    s.path(f'M{x - 7} {y + 40}v-32q0 -8 7 -8q7 0 7 8v32z', fill=SKIN, stroke=INK, width=1.5)
    s.path(f'M{x - 3.5} {y + 12}q0 -7 3.5 -7q3.5 0 3.5 7z', fill='#fbe6d3', stroke=INK, width=1)

def hat(s, x, y, colour, r=1., turn=0):
    """A bowler hat; (x, y) is the middle of its brim."""
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({r})"><path d="M-13 0C-14 -20 14 -20 13 0z" fill="{colour}" stroke="{INK}" stroke-width="1.4"/>'
          f'<path d="M-21 0q21 5 42 0" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
          f'<path d="M-20 0q20 4 40 0" fill="none" stroke="{colour}" stroke-width="2.6" stroke-linecap="round"/></g>')

def party(t, num):
    s = Sheet(700, 270)
    s.line(20, 246, 680, 246, GREY, 2)
    s.add(kit.person(('oliver', dict(coat='#9b2f3f', hair='#d9b25a')), 66, 226, 1.15, 1, 20))
    s.rect(96, 176, 214, 12, '#b08a5b', INK, 1.4)
    for x in (108, 298):
        s.rect(x - 5, 188, 10, 58, '#b08a5b', INK, 1.2)
    colours = [ALICE, OLIVER, ABEL, '#4d7c5a', '#c2410c', '#7a4a2b', '#c98ba6', '#5a6b7a']
    k = 0
    for row, n in enumerate((6, 5, 4, 3, 1)):
        for j in range(n):
            hat(s, 204 + (j - (n - 1) / 2) * 32 + (row % 2) * 3, 172 - 20 * row, colours[(k * 3 + row) % 8], 1, (j * 37 + row * 23) % 21 - 10)
            k += 1
    people = [('clara', dict(coat=ALICE)), ('dealer', dict(coat=OLIVER, hair='#8a6242')), ('nell', dict(coat='#8a6bb0'))]
    for i, (who, c) in enumerate(((people[0], OLIVER), (people[2], ALICE), (('clara', dict(coat=OLIVER, hair='#5a4632')), ABEL))):
        x, h = 400 + 104 * i, (124, 136, 124)[i]
        s.add(kit.person(who, x, 244, 1.12, 1 if i != 2 else -1, None if i else 40))
        hat(s, x + (2 if i != 2 else -2), 244 - 1.12 * h + 4, c, 1.05)
    s.text(384, 60, t['thanks'], size=16, italic=True)
    s.text(604, 60, t['mine'], size=16, italic=True)

    return s

def head(s, x, y, who, own):
    s.dot(x, y, SKIN, 15)
    s.ring(x, y, 15, colour=INK, dash='', width=1.3)
    s.dot(x - 5, y, INK, 1.8)
    s.dot(x + 5, y, INK, 1.8)
    s.path(f'M{x - 20} {y + 34}q2 -17 20 -17q18 0 20 17z', fill=WHO[who], stroke=INK, width=1.3)
    hat(s, x, y - 10, WHO[own], .92)

def orders(t, num):
    s = Sheet(700, 290)
    seq = sorted(ORDERS, key=lambda o: (-right(o), [-(o[k] == k) for k in range(3)]))
    for i, o in enumerate(seq):
        x, y = 14 + 230 * (i % 3), 10 + 138 * (i // 3)
        assert tuple(int(o[k] == k) for k in range(3)) == CASES[i]
        s.rect(x, y, 212, 128, '#fbf8f0', GREY, 1.2, r=8)
        s.text(x + 12, y + 20, t['case'].format(i + 1), GREY, 'start', 14)
        s.text(x + 200, y + 20, t['right'].format(right(o)), ORANGE, 'end', 15, True)
        for k in range(3):
            head(s, x + 42 + 64 * k, y + 64, k, o[k])
            s.text(x + 42 + 64 * k, y + 116, NAMES[k], size=14)
    return s

def grid(s, x, y, rows, w=62, h=30, ones=True):
    for k in range(3):
        s.text(x + w * (k + .5), y - 8, NAMES[k], WHO[k] if k else '#a87c0c', size=15, bold=True)
    for i, r in enumerate(rows):
        for k, v in enumerate(r):
            s.rect(x + k * w, y + i * h, w, h, WHO[k] if v else '#fff', GREY, 1, opacity=.35 if v else 1)
            s.text(x + (k + .5) * w, y + i * h + 21, v, INK if v else GREY, bold=bool(v))

def napkin(t, num):
    s = Sheet(700, 286)
    for side, x in enumerate((44, 418)):
        y = 60
        s.text(x + 93, 20, t['rows' if side == 0 else 'cols'], bold=True, size=17)
        grid(s, x, y, CASES)
        if side == 0:
            for i, r in enumerate(CASES):
                s.arrow(x + 192, y + 30 * i + 15, x + 220, y + 30 * i + 15, ORANGE, 2, head=8)
                s.text(x + 236, y + 30 * i + 21, sum(r), ORANGE, bold=True)
            s.text(x + 93, 274, '3 + 1 + 1 + 1 + 0 + 0 = 6', ORANGE, bold=True)
        else:
            for k in range(3):
                s.arrow(x + 62 * k + 31, y + 184, x + 62 * k + 31, y + 200, BLUE, 2, head=8)
            s.text(x + 93, 280, '2 + 2 + 2 = 6', BLUE, bold=True)
    return s

def slide(t, num):
    s = Sheet(700, 290)
    for side, (x, rows) in enumerate(((60, CASES), (400, APART))):
        s.text(x + 93, 20, t['both'][side], bold=True)
        grid(s, x, 58, rows)
        assert all(sum(r[k] for r in rows) == 2 for k in range(3))
        for i, r in enumerate(rows):
            s.text(x + 212, 58 + 30 * i + 21, sum(r), ORANGE, bold=True)
        s.text(x + 93, 266, t['mean'].format(num(1)), ORANGE, bold=True)
    return s

def bars(t, num):
    s = Sheet(700, 268)
    for j, n in enumerate((3, 4, 50)):
        x, y, u = 40 + 226 * j, 196, 34
        s.text(x + 128, 22, t['n'].format(n), bold=True)
        s.line(x - 12, y, x + 5.6 * u, y, INK, 2)
        p = law(n)
        for k in range(min(n, 5) + 1):
            v = float(p[k])
            s.rect(x + k * u - 12 + 6, y - v * 330, 24, v * 330, BLUE, opacity=.4 if v > 0 else 0)
            if v > .02:
                s.text(x + k * u + 6, y - v * 330 - 7, num(v, 2), size=14)
            s.text(x + k * u + 6, y + 18, num(k), INK if k != 1 else ORANGE, size=15, bold=k == 1)
        finger(s, x + u + 6, y + 24)
        s.text(x + 5.6 * u, y + 46, t['hats'], GREY, 'end', 14)
    return s

def hooks(t, num):
    s = Sheet(700, 330)
    x, u = 110, 56
    for row, (at, m) in enumerate((((0, 1, 3), 1), ((0, 1, 9), 2))):
        y = 52 + 160 * row
        s.rect(x - 14, y - 5, 9 * u + 28, 8, '#c9a24a', INK, 1.2)
        for v in range(10):
            s.line(x + v * u, y - 5, x + v * u, y + 3, INK, 1.4)
            s.text(x + v * u, y - 13, num(v), size=14)
        s.text(x + 9 * u, y - 36, t['law'][row], at='end', bold=True)
        for v, w, c in zip(at, (2, 3, 1), (GREY, GREY, BLUE), strict=False):
            r = 12 + 3 * w
            s.line(x + v * u, y + 3, x + v * u, y + 58, c, 1.6)
            s.path(f'M{x + v * u - r * .7} {y + 58}h{r * 1.4}l{r * .4} {1.7 * r}h{-2.2 * r}z', fill='#8d99a6' if c == GREY else BLUE, stroke=INK, width=1.4)
            s.text(x + v * u, y + 58 + r * .85 + 6, w, '#fff', bold=True)
        s.path(f'M{x + m * u - 9} {y + 24}l9 -20l9 20z', fill=ORANGE, stroke=INK, width=1.2)
        s.text(x + m * u + 16, y + 26, t['mean'].format(num(m)), ORANGE, 'start', 14, True)
    s.path(f'M{x + 3 * u + 24} 132C{x + 5 * u} 170 {x + 7 * u} 168 {x + 9 * u - 12} 200', stroke=BLUE, width=2, extra='stroke-dasharray="6 5"')
    s.arrow(x + 9 * u - 18, 195, x + 9 * u - 6, 206, BLUE, 2)
    return s

def way(t, num):
    s = Sheet(700, 215)
    s.road(t['road'], w=206)
    return s

def draw(lang, t, num):
    for i, make in enumerate((party, orders, napkin, slide, bars, hooks, way)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])

both(draw, TEXT)
