"""The seven pictures of D11 1.4, drawn from the games and the lamps in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import GOAL, MOST, QUIET, good_to_say

WOOD, GLOW = '#ecdcc0', '#ffd65a'
TEXT = {
    'en': dict(
        guest='Alice, the guest', host='Talbrisk, the host', turns=['first turn', 'second turn', 'third turn'], i='I say', you='the other one says', again='I say again',
        end='the end', begin='the beginning', bows='counted', times=['once', 'once', 'twice', 'four times'], dark='last lamp dark', lit='last lamp lit',
        road=[('Forwards', '6, 36, 216, too many'), ('From the end', '50, then 43, then 36'), ('The answer', 'to a step a comes 7 − a'), ('Counted twice', '8 + 8 + 8 + 8 is too much'),
              ('The complement', '32 − 13 = 19'), ('No last number', 'the bell that just rings')],
        titles=['Alice and Talbrisk sit at a small table with a card. His hat is under his chair. Below is a strip with the numbers 0 to 50, and 1 to 6 are marked',
                'A tree that grows to the right. From 0 go six branches, from each of them six, and from each of these six again',
                'From the number 43 six arrows go to 44 to 49, and from each of these an arrow goes to 50',
                'A staircase with eight steps. On the lowest stands 1, then 8, 15, 22, 29, 36, 43 and on top 50. Arrows lead downwards',
                'Four rows of five lamps. Bows join lit lamps side by side: one, one, two and four bows',
                'Thirteen rows of five lamps without two lit ones side by side. In eight the last lamp is dark, in five it is lit',
                'Six boxes: forwards, from the end, the answer, counted twice, the complement, no last number']),
    'vi': dict(
        guest='Alice, khách', host='ông Talbrisk, chủ nhà', turns=['lượt một', 'lượt hai', 'lượt ba'], i='tôi nói', you='người kia nói', again='tôi lại nói',
        end='đoạn cuối', begin='đoạn đầu', bows='bị đếm', times=['một lần', 'một lần', 'hai lần', 'bốn lần'], dark='đèn cuối tắt', lit='đèn cuối sáng',
        road=[('Đi từ đầu', '6, 36, 216, nhiều quá'), ('Đi từ cuối', '50, rồi 43, rồi 36'), ('Câu đáp', 'người kia a, ta 7 − a'), ('Đếm trùng', '8 + 8 + 8 + 8 là quá nhiều'),
              ('Phần bù', '32 − 13 = 19'), ('Không có số cuối', 'chuông thích thì reo')],
        titles=['Alice và ông Talbrisk ngồi bên chiếc bàn nhỏ có tấm thẻ. Mũ của ông ở dưới gầm ghế. Phía dưới là dải số từ 0 đến 50, các số từ 1 đến 6 được đánh dấu',
                'Một cái cây mọc sang phải. Từ 0 tỏa ra sáu nhánh, từ mỗi nhánh lại sáu, rồi từ mỗi nhánh ấy lại sáu',
                'Từ số 43 có sáu mũi tên đến các số 44 đến 49, và từ mỗi số này có một mũi tên đến 50',
                'Cầu thang tám bậc. Bậc thấp nhất ghi 1, rồi 8, 15, 22, 29, 36, 43 và trên cùng là 50. Các mũi tên đi xuống',
                'Bốn hàng, mỗi hàng năm ngọn đèn. Vòng cung nối hai đèn sáng cạnh nhau: một, một, hai và bốn vòng cung',
                'Mười ba hàng năm ngọn đèn không có hai đèn sáng cạnh nhau. Tám hàng có đèn cuối tắt, năm hàng có đèn cuối sáng',
                'Sáu ô: đi từ đầu, đi từ cuối, câu đáp, đếm trùng, phần bù, không có số cuối']),
}
SKIN, RED = '#f0cfae', '#b3262e'


def chair(s, x, y, way):
    s.line(x - 18 * way, y - 66, x - 18 * way, y + 34, INK, 4)
    s.line(x - 18 * way, y, x + 18 * way, y, INK, 4)
    s.line(x + 18 * way, y, x + 18 * way, y + 34, INK, 4)
    s.rect(x - 18 * way - 5, y - 66, 10, 34, WOOD, INK, r=3)


def sitter(s, x, y, way, coat, hair, legs, tall):
    """Somebody who sits on the chair at (x, y) and looks to the table."""
    at = lambda dx, dy: f'{x + dx * way} {y + dy}'
    s.path(f'M{at(-2, -7)}L{at(26, -7)}L{at(28, 31)}L{at(35, 31)}', stroke=legs, width=8, extra='stroke-linejoin="round" stroke-linecap="round"')
    s.path(f'M{at(-9, -8)}L{at(-6, -tall)}L{at(6, -tall)}L{at(10, -8)}Z', coat, coat, 7, extra='stroke-linejoin="round"')
    s.path(f'M{at(2, -tall + 4)}L{at(22, -38)}L{at(56, -43)}', stroke='#fffdf7', width=11, extra='stroke-linejoin="round" stroke-linecap="round"')
    s.path(f'M{at(2, -tall + 4)}L{at(22, -38)}L{at(56, -43)}', stroke=coat, width=8, extra='stroke-linejoin="round" stroke-linecap="round"')
    s.dot(x + 58 * way, y - 43, SKIN, 5)
    top = y - tall - 19
    s.dot(x + 2 * way, top, SKIN, 15)
    s.path(f'M{x - 13 * way} {top + 5}C{x - 20 * way} {top - 20} {x + 14 * way} {top - 25} {x + 16 * way} {top - 5}C{x + 6 * way} {top - 4} {x - 2 * way} {top - 7} {x - 13 * way} {top + 5}Z', hair)
    s.dot(x + 9 * way, top + 1, INK, 1.8)


def table(t, num):
    s = Sheet(700, 275)
    s.rect(262, 92, 176, 12, WOOD, INK, r=3)
    for x in (282, 418):
        s.line(x, 104, x, 166, INK, 4)
    s.poly([(326, 91), (340, 76), (382, 76), (370, 91)], '#fffdf7', INK)
    chair(s, 212, 130, 1)
    chair(s, 488, 130, -1)
    sitter(s, 212, 130, 1, '#d9a41c', '#2f2320', '#7a4a2b', 50)
    s.path('M201 64C192 74 196 84 191 94', stroke='#2f2320', width=8, extra='stroke-linecap="round"')
    sitter(s, 488, 130, -1, RED, '#3a2a22', '#2b2b2b', 64)
    s.path('M479 53L471 55', stroke='#3a2a22', width=3, extra='stroke-linecap="round"')
    s.rect(479, 143, 24, 20, INK, r=2)
    s.line(471, 163, 511, 163, INK, 4)
    s.line(479, 158, 503, 158, RED, 3)
    s.text(150, 64, t['guest'], size=15, at='end')
    s.text(540, 64, t['host'], size=15, at='start')
    s.line(30, 166, 670, 166, GREY, 1.5)
    for k in range(GOAL + 1):
        x = 35 + 12.6 * k
        s.line(x, 214, x, 236 if k % 5 == 0 else 228, INK, 2 if k % 5 == 0 else 1.2)
        if 1 <= k <= MOST:
            s.dot(x, 214, ORANGE, 4.5)
            s.text(x, 204, k, ORANGE, size=14, bold=True)
        if k % 5 == 0:
            s.text(x, 256, k, size=15, bold=k in (0, GOAL))
    s.line(35, 214, 35 + 12.6 * GOAL, 214, INK, 2)
    s.text(128, 204, t['turns'][0], ORANGE, size=14, at='start')
    return s


def tree(t, num):
    s = Sheet(700, 396)
    top, high = 40, 336
    def at(level, k):
        return 60 + (0, 130, 330, 560)[level], top + high * (k + .5) / 6 ** level
    for k in range(216):
        s.line(*at(2, k // 6), *at(3, k), GREY, .8)
    for k in range(36):
        s.line(*at(1, k // 6), *at(2, k), BLUE, 1.5)
    for k in range(6):
        s.line(*at(0, 0), *at(1, k), INK, 2.5)
    for k in range(6):
        s.dot(*at(1, k), ORANGE, 13, k + 1)
    s.dot(*at(0, 0), INK, 15, 0)
    for level in (1, 2, 3):
        x = at(level, 0)[0]
        s.text(x, 24, f"{t['turns'][level - 1]}: {6 ** level}", size=15)
    return s


def last(t, num):
    s = Sheet(700, 290)
    mid = 158
    for k in range(1, MOST + 1):
        y = mid + 40 * (k - 3.5)
        s.arrow(182, mid + (y - mid) * .12, 322, y, GREY, 2)
        s.arrow(378, y, 518, mid + (y - mid) * .12, BLUE, 2)
        s.rect(326, y - 15, 48, 30, '#fff', INK, r=5)
        s.text(350, y + 6, 43 + k)
    for x, words in ((150, 43), (550, 50)):
        s.dot(x, mid, ORANGE, 27, words)
    s.text(150, 24, t['i'], size=15)
    s.text(350, 24, t['you'], size=15)
    s.text(550, 24, t['again'], size=15)
    return s


def stairs(t, num):
    s = Sheet(700, 360)
    good = good_to_say()
    for k, n in enumerate(good):
        x, y = 62 + 72 * k, 300 - 32 * k
        s.rect(x, y, 72, 326 - y, WOOD, INK, r=0)
        s.dot(x + 36, y - 20, ORANGE, 17, n)
        if k:
            s.arrow(x + 16, y - 30, x - 14, y - 8, BLUE, 2.5)
            s.text(x - 8, y - 32, '− 7', BLUE, size=15)
    s.text(98, 350, t['begin'], size=15)
    s.text(602, 350, t['end'], size=15)
    return s


def lamps(s, x, y, row, step=36, r=11):
    s.line(x - 14, y - r - 5, x + step * 4 + 14, y - r - 5, GREY, 1.5)
    for k, on in enumerate(row):
        s.line(x + step * k, y - r - 5, x + step * k, y - r, GREY, 1.5)
        s.add(f'<circle cx="{x + step * k}" cy="{y}" r="{r}" fill="{GLOW if on else "#77736a"}" stroke="{INK}" stroke-width="1.5"/>')


def bows(t, num):
    s = Sheet(700, 270)
    for k, row in enumerate(((1, 1, 0, 0, 1), (0, 1, 1, 0, 0), (1, 1, 1, 0, 0), (1, 1, 1, 1, 1))):
        y, found = 34 + 64 * k, sum(row[j] and row[j + 1] for j in range(4))
        lamps(s, 176, y, row, 50, 13)
        for j in range(4):
            if row[j] and row[j + 1]:
                x = 176 + 50 * j
                s.path(f'M{x + 3} {y + 16}C{x + 8} {y + 30} {x + 42} {y + 30} {x + 47} {y + 16}', stroke=ORANGE, width=3)
        assert found == (1, 1, 2, 4)[k]
        s.text(440, y + 6, f"{t['bows']} {t['times'][k]}", at='start')
    return s


def quiet(t, num):
    s = Sheet(700, 302)
    sides = [[r for r in QUIET if not r[4]], [r for r in QUIET if r[4]]]
    for k, row in enumerate(sides[0]):
        lamps(s, 40 + 210 * (k // 4), 74 + 58 * (k % 4), row)
    for k, row in enumerate(sides[1]):
        lamps(s, 496, 74 + 50 * k, row)
    s.line(452, 20, 452, 290, GREY, 1.5)
    s.text(217, 28, f"{t['dark']}: {len(sides[0])}", bold=True)
    s.text(568, 28, f"{t['lit']}: {len(sides[1])}", bold=True)
    return s


def road(t, num):
    s = Sheet(700, 222)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((table, tree, last, stairs, bows, quiet, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
