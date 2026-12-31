"""The seven pictures of F1 12.1: the gate, fractions near 2, the plan, the ladder, the page with 4, ten squares, what lies on what."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import NEAR, SQUARES

OAK, CHALK, WOOD, GOOD = '#3d3630', '#f4f1e8', '#b9a27e', '#398d76'
TEXT = {
    'en': dict(
        lines=['1  Suppose that some fraction has the square 2.', '2  a/b in lowest terms: only 1 divides both.', '3  So a²/b² = 2.', '4  So a² = 2b².',
               '5  So a² is even.', '6  So a is even. This is easy.', '7  So a = 2c, with a whole number c.', '8  So 4c² = 2b², which gives b² = 2c².',
               '9  So b is even too, for the same reason.', '10  So 2 divides both, against line 2.'],
        square='square', suppose='1 suppose: a/b has the square 2', low='2 lowest terms', first='lines 3 to 6', first2='show: a is even', second='lines 7 to 9', second2='show: b is even',
        against='10 against line 2', out='outside the frame: no such fraction', easy='easy', like='the same as 6', nailed='nailed: a reason in the margin', loose='loose: no reason yet',
        with2='with 2', with4='with 4', p2=['a² = 2b²', '2 divides a²', '2 divides a'], p4=['a² = 4b²', '4 divides a²', '4 divides a'], q='why?', wrong='a = 2: false', line='line', number='number',
        fr='rules of fractions', even='what "even" means', gap='?', gap2='the missing reason', titles=[
            'A high dark gate with ten lines of chalk, a ladder with ten rungs, Oliver, Alice, the keeper and the cat',
            'A line of numbers from 1.9 to 2.3 with the squares 1.96, 1.9988, 2.0069 and 2.25',
            'A frame with four boxes: suppose, a is even, b is even, against line 2. Outside the frame stands the result',
            'A ladder with ten rungs. The sixth is loose and has the word easy, and the ninth is loose too',
            'Two columns with lines 4, 5 and 6, on the left with 2, on the right with 4, where line 6 is false',
            'The numbers 1 to 10 with their squares; the even ones are dark in both rows',
            'A tree of the ten lines: lines 6 and 9 lie on an empty box']),
    'vi': dict(
        lines=['1  Giả sử có một phân số mà bình phương bằng 2.', '2  Viết thành a/b tối giản: ước chung chỉ có 1.', '3  Vậy a²/b² = 2.', '4  Vậy a² = 2b².',
               '5  Vậy a² là số chẵn.', '6  Vậy a là số chẵn. Điều này dễ.', '7  Vậy a = 2c, với c là số tự nhiên.', '8  Vậy 4c² = 2b², suy ra b² = 2c².',
               '9  Vậy b cũng là số chẵn, lý do như trên.', '10  Vậy 2 là ước chung, trái với dòng 2.'],
        square='bình phương', suppose='1 giả sử: a/b có bình phương bằng 2', low='2 tối giản', first='dòng 3 đến dòng 6', first2='cho thấy a chẵn', second='dòng 7 đến dòng 9', second2='cho thấy b chẵn',
        against='10 trái với dòng 2', out='ra khỏi khung: không có phân số như thế', easy='dễ', like='lý do như bậc 6', nailed='đã đóng đinh: có lý do ghi bên lề', loose='nằm hờ: chưa có lý do',
        with2='với số 2', with4='với số 4', p2=['a² = 2b²', 'a² chia hết cho 2', 'a chia hết cho 2'], p4=['a² = 4b²', 'a² chia hết cho 4', 'a chia hết cho 4'], q='tại sao?', wrong='a = 2: sai', line='dòng', number='số',
        fr='quy tắc phân số', even='nghĩa của chữ "chẵn"', gap='?', gap2='lý do còn thiếu', titles=[
            'Cánh cổng cao màu sẫm có mười dòng phấn, chiếc thang mười bậc, Oliver, Alice, người gác cổng và con mèo',
            'Trục số từ 1,9 đến 2,3 với các bình phương 1,96; 1,9988; 2,0069 và 2,25',
            'Một khung có bốn ô: giả sử, a chẵn, b chẵn, trái với dòng 2. Kết quả nằm ngoài khung',
            'Chiếc thang mười bậc. Bậc thứ sáu nằm hờ và mang chữ dễ, bậc thứ chín cũng nằm hờ',
            'Hai cột với dòng 4, 5, 6: bên trái là số 2, bên phải là số 4 và dòng 6 sai',
            'Các số từ 1 đến 10 và bình phương; số chẵn tô đậm ở cả hai hàng',
            'Cây của mười dòng: dòng 6 và dòng 9 nằm trên một ô trống']),
}
KEEPER = ('dealer', dict(coat='#5b6470', hair='#4a4038'))


def gate(t, num):
    s = Sheet(700, 480)
    s.rect(196, 14, 400, 440, OAK, INK, 3, r=6)
    for x in (296, 396, 496):
        s.line(x, 18, x, 450, '#2f2924', 1.5)
    for i, words in enumerate(t['lines']):
        s.text(212, 52 + i * 41, words, CHALK, at='start', size=16)
    s.line(130, 460, 150, 20, WOOD, 7)
    s.line(172, 460, 188, 20, WOOD, 7)
    for i in range(10):
        y = 46 + i * 41
        a = 130 + (460 - y) * 20 / 440
        b = 172 + (460 - y) * 16 / 440
        s.line(a, y, b, y, WOOD, 6)
    s.line(20, 462, 690, 462, GREY, 2)
    s.add(kit.person('oliver', 50, 462, .95), kit.person('alice', 104, 462, .95), kit.person(KEEPER, 646, 462, .95, look=-1), kit.cat(612, 462, .55, look=-1))
    return s


def near(t, num):
    s, x0, u = Sheet(700, 210), 60, 1450
    y = 120

    def at(v):
        return x0 + (v - 1.9) * u
    s.line(at(1.9), y, at(2.3), y, INK, 2)
    for i in range(5):
        v = 1.9 + i / 10
        s.line(at(v), y - 6, at(v), y + 6, INK, 1.5)
        s.text(at(v), y + 28, num(v, 1) if i != 1 else '2', GREY if i != 1 else INK, size=14 if i != 1 else 18, bold=i == 1)
    s.line(at(2), y - 60, at(2), y + 8, ORANGE, 2.5)
    for q, up, dx in zip(NEAR, (1, 1, 0, 0), (0, 0, 42, -42), strict=True):
        x = at(float(q * q))
        s.dot(x, y, BLUE, 6)
        name = f'{q.numerator}/{q.denominator}'
        if up:
            s.text(x, y - 18, name, size=16, bold=True)
        else:
            s.line(x, y - 8, x + dx * .7, y - 42, GREY, 1.2)
            s.text(x + dx, y - 50, name, size=16, bold=True)
    s.text(at(2.3), y + 62, t['square'] + ' →', GREY, at='end', size=15)
    return s


def plan(t, num):
    s = Sheet(700, 370)
    s.rect(60, 16, 580, 290, SAND, INK, 2.5, r=14, opacity=.5)
    boxes = [(84, 34, 532, 46, t['suppose'], None), (84, 104, 250, 66, t['first'], t['first2']), (366, 104, 250, 66, t['second'], t['second2']), (240, 236, 220, 46, t['against'], None)]
    for x, y, w, h, a, b in boxes:
        s.rect(x, y, w, h, '#fff', INK, 1.8, r=8)
        if b:
            s.text(x + w / 2, y + 27, a, GREY, size=15)
            s.text(x + w / 2, y + 50, b, bold=True)
        else:
            s.text(x + w / 2, y + 29, a, bold=True)
    s.arrow(209, 82, 209, 102)
    s.arrow(336, 137, 364, 137)
    s.arrow(209, 172, 290, 234)
    s.arrow(491, 172, 410, 234)
    s.rect(84, 210, 128, 34, PALE, GREY, 1.2, r=6)
    s.text(148, 232, t['low'], size=15)
    s.line(214, 234, 238, 250, GREY, 1.8)
    s.arrow(350, 284, 350, 330, ORANGE, 3)
    s.text(350, 354, t['out'], bold=True)
    return s


def ladder(t, num):
    s = Sheet(700, 380)
    s.line(90, 366, 90, 14, WOOD, 11)
    s.line(210, 366, 210, 14, WOOD, 11)
    for i in range(10):
        y = 32 + i * 35
        if i in (5, 8):
            s.add(f'<g transform="rotate(-7 150 {y})"><rect x="76" y="{y - 6}" width="148" height="12" rx="6" fill="{ORANGE}"/></g>')
            s.path(f'M236 {y - 14}a17 17 0 1 1 -2 26', stroke=ORANGE, width=2.5)
            s.text(272, y + 6, '"' + t['easy'] + '"' if i == 5 else t['like'], ORANGE, at='start', size=19 if i == 5 else 16, bold=True)
        else:
            s.rect(90, y - 5, 120, 10, WOOD, r=3)
            for x in (90, 210):
                s.dot(x, y, INK, 3)
        s.text(58, y + 6, i + 1, at='end', size=16, bold=True)
    for y, colour, words in ((120, WOOD, t['nailed']), (160, ORANGE, t['loose'])):
        s.rect(380, y - 11, 34, 12, colour, r=4)
        s.text(426, y + 1, words, at='start', size=15)
    s.add(kit.person('alice', 520, 366, 1.25, look=-1, arm=20), kit.cat(610, 366, .9, look=-1))
    return s


def twice(t, num):
    s = Sheet(700, 290)
    for x, head, rows, bad in ((90, t['with2'], t['p2'], False), (400, t['with4'], t['p4'], True)):
        s.text(x + 125, 30, head, size=18, bold=True)
        for i, words in enumerate(rows):
            y = 46 + i * 78
            colour = ORANGE if i == 2 and bad else SAND
            s.rect(x, y, 250, 48, colour, INK, 1.8 if i < 2 else 2.6, r=8, opacity=.35 if colour == ORANGE else 1)
            s.text(x + 125, y + 30, words, bold=True)
            if i < 2:
                s.arrow(x + 125, y + 50, x + 125, y + 76)
        s.text(x + 142, 194, t['q'], ORANGE, at='start', size=15, bold=True)
    for i in range(3):
        s.text(76, 76 + i * 78, f"{t['line']} {i + 4}", GREY, at='end', size=14)
    s.text(525, 274, t['wrong'], ORANGE, size=16, bold=True)
    return s


def squares(t, num):
    s = Sheet(700, 150)
    for y, word, k in ((20, t['number'], 0), (76, t['square'], 1)):
        s.text(100, y + 27, word, at='end', size=14)
        for i, pair in enumerate(SQUARES):
            even = pair[k] % 2 == 0
            s.cell(112 + i * 58, y, 52, 42, pair[k], BLUE, .85 if even else .1, '#fff' if even else INK, bold=True)
    return s


def tree(t, num):
    s = Sheet(700, 560)
    place = {1: (150, 40), 2: (350, 40), 3: (250, 110), 4: (250, 180), 5: (250, 250), 6: (250, 320), 7: (250, 390), 8: (250, 460), 9: (430, 460), 10: (430, 530)}
    short = {1: '1', 2: '2', 3: '3', 4: '4', 5: '5', 6: '6', 7: '7', 8: '8', 9: '9', 10: '10'}

    def join(a, b, colour=INK, dash=''):
        s.line(*a, *b, colour, 2, dash)
    for a, b in ((1, 3), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10)):
        join(place[a], place[b])
    s.path('M250 180C130 200 130 440 250 460', stroke=INK, width=2)
    s.path('M350 40C640 60 660 480 430 530', stroke=INK, width=2)
    s.path('M250 320C330 390 350 500 430 530', stroke=INK, width=2)
    gx, gy = 470, 320
    join((250, 320), (gx, gy), ORANGE, '7 5')
    join((430, 460), (gx, gy), ORANGE, '7 5')
    for x, y, w, words, line in ((100, 145, 160, t['fr'], 4), (100, 250, 180, t['even'], 5)):
        join((x, y), place[line], GREY)
        s.rect(x - w / 2, y - 17, w, 34, PALE, GREY, 1.3, r=6)
        s.text(x, y + 5, words, size=14)
    for n, (x, y) in place.items():
        s.dot(x, y, ORANGE if n in (6, 9) else INK, 19)
        s.text(x, y + 6, short[n], '#fff', bold=True)
    s.rect(gx - 78, gy - 32, 156, 64, '#fff', ORANGE, 2.6, r=8)
    s.text(gx, gy - 4, t['gap'], ORANGE, size=24, bold=True)
    s.text(gx, gy + 20, t['gap2'], ORANGE, size=15)
    return s


def draw(lang, t, num):
    pictures = (gate, near, plan, ladder, twice, squares, tree)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
