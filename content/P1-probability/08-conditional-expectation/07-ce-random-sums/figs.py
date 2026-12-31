"""The seven pictures of P1 8.7: the shelf, the mean weight for each number, three spreads, the four rows of a rule, the rule that peeks, the baskets at the end, and the road."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import COUNT, HEAVY, LIGHT, mixed, weight

GREEN, BARK, REED, APPLE = '#5b8a3c', '#7a4a2b', '#d9b25a', '#c43b2f'
TEXT = {
    'en': dict(q='? baskets, ? kg each', shelf='the shelf', n='number of baskets', kg='weight (kg)', mean='mean 80', only=['only the weights: always 4 baskets', 'only the number: each basket 20 kg', 'both'], sd='standard deviation {}',
               rows=['Oliver at once', 'Alice, Oliver', 'Alice, Alice, Oliver', 'three times Alice'], end='stop', kilo='{} kg', chance='chance {}', first='1st basket', second='2nd basket', third='3rd basket', filled='is filled with the chance {}', kind=['wicker, Alice, 17 kg', 'iron, Oliver, 23 kg'], share='chance',
               coin='coin first', stop='Oliver: stop', nobody='no basket', alice="Alice's tree", oliver="Oliver's tree", ordered='ordered: {}', gives='baskets of apples: {}',
               road=[('Number and weight', 'both by chance'), ('In the mean', '4 times 20'), ('Two spreads', '36 and 2200'), ('A rule for stopping', 'still 20 a basket'), ('Peeking', 'no longer 20'), ('The harvest', '4 and 5 baskets')],
               titles=['A shelf in the cellar with baskets of two sizes and a question mark. Oliver and Alice stand beside it',
                       'For each number of baskets the possible weights and their mean, 20 times the number',
                       'Three rows of bars over the weight. With four baskets the weights lie close to 80. With a random number of baskets they reach from 20 to 180, with both from 17 to 207',
                       'The four possible rows of the rule: 23 kilograms with the chance one half, 40 with one quarter, 57 and 51 with one eighth each',
                       'The rule that looks at the coin first. No basket with the chance one half, 17 kilograms with one quarter, 34 and 51 with one eighth each',
                       'Four baskets of apples for two ordered baskets at Alice, five for seven ordered baskets at Oliver',
                       'The road of the tale in six steps, from two unknown numbers to the harvest']),
    'vi': dict(q='? giỏ, mỗi giỏ ? kg', shelf='cái kệ', n='số giỏ', kg='cân nặng (kg)', mean='trung bình 80', only=['chỉ cân nặng đổi: luôn 4 giỏ', 'chỉ số giỏ đổi: giỏ nào cũng 20 kg', 'cả hai'], sd='độ lệch chuẩn {}',
               rows=['Oliver ngay lần đầu', 'Alice, Oliver', 'Alice, Alice, Oliver', 'ba lần Alice'], end='nghỉ', kilo='{} kg', chance='xác suất {}', first='giỏ thứ nhất', second='giỏ thứ hai', third='giỏ thứ ba', filled='được xếp với xác suất {}', kind=['giỏ mây, Alice, 17 kg', 'giỏ đai sắt, Oliver, 23 kg'], share='xác suất',
               coin='tung trước', stop='Oliver: nghỉ', nobody='không giỏ nào', alice='cây của Alice', oliver='cây của Oliver', ordered='đã đặt: {}', gives='số giỏ táo: {}',
               road=[('Số giỏ và cân nặng', 'cả hai đều may rủi'), ('Tính trung bình', '4 lần 20'), ('Hai độ phân tán', '36 và 2200'), ('Quy tắc nghỉ', 'vẫn 20 mỗi giỏ'), ('Xem trước', 'không còn là 20'), ('Ngày hái táo', '4 giỏ và 5 giỏ')],
               titles=['Một cái kệ trong hầm với những giỏ hai cỡ và một dấu hỏi. Oliver và Alice đứng bên cạnh',
                       'Với mỗi số giỏ, các cân nặng có thể có và trung bình của chúng, bằng 20 lần số giỏ',
                       'Ba dòng thanh theo cân nặng. Với bốn giỏ, các cân nặng nằm sát 80. Khi số giỏ ngẫu nhiên, chúng trải từ 20 đến 180, khi cả hai ngẫu nhiên thì từ 17 đến 207',
                       'Bốn dãy có thể xảy ra của quy tắc: 23 ki-lô-gam với xác suất một phần hai, 40 với một phần tư, 57 và 51 mỗi số với một phần tám',
                       'Quy tắc xem đồng xu trước. Không giỏ nào với xác suất một phần hai, 17 ki-lô-gam với một phần tư, 34 và 51 mỗi số với một phần tám',
                       'Alice có bốn giỏ táo mà chỉ đặt hai giỏ đan, Oliver có năm giỏ táo mà đặt bảy giỏ đan',
                       'Sáu bước của câu chuyện, từ hai con số chưa biết đến ngày hái táo']),
}


def basket(s, x, y, k=1, heavy=False, empty=False):
    """A basket whose bottom stands at (x, y). The heavy one has two iron hoops."""
    if not empty:
        for dx, up in ((-16, 0), (0, 0), (16, 0), (-8, 11), (8, 11)):
            s.dot(x + dx * k, y - (38 + up) * k, APPLE, 8 * k)
    s.poly([(x - 28 * k, y - 36 * k), (x + 28 * k, y - 36 * k), (x + 22 * k, y), (x - 22 * k, y)], '#efe6cc' if empty else REED, BARK, 1.6)
    colour, wide = ('#3d4147', 6 * k) if heavy else (BARK, 1.2)
    s.line(x - 26 * k, y - 25 * k, x + 26 * k, y - 25 * k, colour, wide)
    s.line(x - 24 * k, y - 11 * k, x + 24 * k, y - 11 * k, colour, wide)


def shelf(t, num):
    s = Sheet(700, 320)
    for y in (130, 250):
        s.rect(40, y, 420, 14, '#8f6a3d', INK, 1.5)
    for x in (52, 434):
        s.rect(x, 130, 14, 164, '#8f6a3d', INK, 1.5)
    for k, heavy in enumerate((False, True, False, False)):
        basket(s, 110 + 84 * k, 130, 1.1, heavy)
    s.text(426, 118, '?', bold=True, size=34)
    s.text(250, 206, t['q'], bold=True, size=18)
    s.line(20, 294, 680, 294, GREY, 1.5)
    s.add(kit.person('alice', 520, 294, 1.35, -1, 30), kit.person('oliver', 625, 294, 1.35, -1, 15))
    return s


def means(t, num):
    s = Sheet(700, 380)
    x0, y0, u, v = 90, 318, 62, 1.35
    s.line(x0, y0, x0 + 9.5 * u, y0, INK, 2)
    s.line(x0, y0, x0, y0 - 215 * v, INK, 2)
    for kg in range(0, 201, 40):
        s.text(x0 - 10, y0 - kg * v + 5, kg, at='end', size=15)
        s.line(x0 - 5, y0 - kg * v, x0, y0 - kg * v, INK, 1.3)
    s.line(x0, y0, x0 + 9.4 * u, y0 - 188 * v, BLUE, 1.5, '6 5')
    for n in COUNT:
        s.text(x0 + n * u, y0 + 22, n, size=15)
        for w in weight(n):
            s.dot(x0 + n * u, y0 - w * v, ORANGE, 4)
        s.line(x0 + n * u - 14, y0 - 20 * n * v, x0 + n * u + 14, y0 - 20 * n * v, BLUE, 4)
    s.text(x0 + 4.7 * u, 364, t['n'])
    s.text(20, 20, t['kg'], at='start')
    return s


def spreads(t, num):
    s = Sheet(700, 470)
    x0, u = 52, 2.9
    rows = (weight(4), {20 * n: p for n, p in COUNT.items()}, mixed())
    s.line(x0 + 80 * u, 30, x0 + 80 * u, 428, ORANGE, 2, '6 5')
    for k, (chances, name, sd) in enumerate(zip(rows, t['only'], (6, 46.9, 47.3), strict=True)):
        y, v = 134 + 146 * k, (230, 230, 500)[k]
        s.line(x0, y, x0 + 215 * u, y, INK, 1.8)
        s.line(x0, y, x0, y - 104, INK, 1.5)
        for p in ((.2, .4), (.2, .4), (.1, .2))[k]:
            s.line(x0 - 5, y - p * v, x0, y - p * v, INK, 1.3)
            s.text(x0 - 8, y - p * v + 5, num(p), at='end', size=14)
        for w, p in chances.items():
            s.line(x0 + w * u, y, x0 + w * u, y - float(p) * v, BLUE, 6 if k < 2 else 4)
        s.text(690, y - 96, name, at='end', bold=True)
        s.text(690, y - 74, t['sd'].format(num(sd)), at='end', size=15)
    for kg in range(0, 201, 40):
        s.text(x0 + kg * u, 446, kg, size=15)
    s.text(x0 + 80 * u + 8, 20, t['mean'], ORANGE, at='start', bold=True, size=15)
    s.text(12, 20, t['share'], at='start', size=15)
    s.text(x0 + 215 * u, 466, t['kg'], at='end')
    return s


def rows(t, num):
    s = Sheet(700, 430)
    for x, heavy, words in ((60, False, t['kind'][0]), (360, True, t['kind'][1])):
        basket(s, x, 48, .75, heavy)
        s.text(x + 34, 38, words, at='start', size=15)
    s.line(10, 62, 690, 62, GREY, 1.5)
    for k, (row, name, p) in enumerate(zip('O AO AAO AAA'.split(), t['rows'], ('1/2', '1/4', '1/8', '1/8'), strict=True)):
        y = 138 + 90 * k
        s.text(14, y - 20, name, at='start', bold=True)
        s.text(14, y + 2, t['chance'].format(p), at='start', size=15)
        for i, who in enumerate(row):
            basket(s, 245 + 90 * i, y, 1, who == 'O')
            s.text(245 + 90 * i + 32, y - 6, HEAVY if who == 'O' else LIGHT, at='start', size=15)
        s.text(620, y - 10, t['kilo'].format(sum(HEAVY if w == 'O' else LIGHT for w in row)), bold=True, size=19)
        s.line(10, y + 10, 690, y + 10, PALE, 2)
    return s


def peek(t, num):
    s = Sheet(700, 330)
    for k, (row, p) in enumerate(zip(('O', 'AO', 'AAO', 'AAA'), ('1/2', '1/4', '1/8', '1/8'), strict=True)):
        y = 66 + 82 * k
        s.text(14, y - 14, t['chance'].format(p), at='start', size=15)
        for i, who in enumerate(row):
            x = 170 + 100 * i
            if who == 'A':
                basket(s, x, y, .95)
                s.text(x + 31, y - 6, LIGHT, at='start', size=15)
            else:
                s.rect(x - 28, y - 38, 124, 34, '#fffdf5', ORANGE, 2, r=6)
                s.text(x + 34, y - 15, t['stop'], '#9a4d05', bold=True, size=15)
        s.text(620, y - 12, t['kilo'].format(LIGHT * row.count('A')), bold=True, size=19)
        s.line(10, y + 9, 690, y + 9, PALE, 2)
    return s


def harvest(t, num):
    s = Sheet(700, 330)
    for x, name, apples, ordered in ((185, t['alice'], 4, 2), (520, t['oliver'], 5, 7)):
        s.text(x, 26, name, bold=True)
        s.text(x, 50, t['gives'].format(apples), size=15)
        for k in range(apples):
            for dx, up in ((-11, 0), (0, 0), (11, 0), (-5, 9), (6, 9)):
                s.dot(x + (k - (apples - 1) / 2) * 60 + dx, 110 - up, APPLE, 7)
        s.text(x, 306, t['ordered'].format(ordered), bold=True)
        for k in range(ordered):
            row, place = divmod(k, 4)
            wide = min(4, ordered - 4 * row) if ordered > 4 else ordered
            basket(s, x + (place - (wide - 1) / 2) * 68, 206 + 74 * row, .95, empty=True)
    s.line(352, 20, 352, 310, GREY, 1.5, '6 5')
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((shelf, means, spreads, rows, peek, harvest, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
