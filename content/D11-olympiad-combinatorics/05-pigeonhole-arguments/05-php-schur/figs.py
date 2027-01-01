"""The eight pictures of D11 5.5, drawn from the crates of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import FILLED, LEFT, OLIVER, THIRTEEN, faults, rounds

WOOD, MARK = '#e6d3b3', '#f6d9bd'
ONE, TWO, THREE, LAST = rounds(FILLED)
TEXT = {
    'en': dict(crates=['first crate', 'second crate', 'third crate'], forbidden='forbidden:', also='also forbidden:', hand='still in the hand', lie=['in the second crate', 'in the third crate'], origin='from 15 − 5',
               first='first crate', rows=['six tags of the first crate', 'differences from 2 that lie in the second crate', 'differences from 5: only the third crate is left', 'the last difference'], bars=['barred from the first', 'barred from the second', 'barred from the third'],
               road=[('Seventeen in three', 'without a + b = c?'), ('Tag after tag', 'fail: 8 and 16 are left'), ('The fullest crate', 'holds at least six'),
                     ('Subtract the smallest', 'five tags for two crates'), ('Subtract once more', 'two tags for one crate'), ('The last difference', 'has no crate at all')],
               titles=['Seventeen numbered tags, three empty crates, and two small crates with the forbidden tags 3, 5, 8 and 4, 8',
                       'Three crates with fifteen tags, and the tags 8 and 16 outside',
                       'Three crates with all seventeen tags',
                       'The tags 2, 7, 8, 11, 12 and 17 on a row of numbers, with the steps 5, 6, 9, 10 and 15 from the 2',
                       'Bars from 2 to 17 and from 2 to 7. Without the common part 5 there remains the step 10 from 7 to 17',
                       'Four rows with six, three, two and one tag. The last is the 9, barred from all crates',
                       'Three crates with the tags 1 to 13 and the sums that keep the 14 out',
                       'Six steps from seventeen tags to the tag without a crate']),
    'vi': dict(crates=['thùng thứ nhất', 'thùng thứ hai', 'thùng thứ ba'], forbidden='sai quy tắc:', also='cũng sai:', hand='còn trên tay', lie=['ở thùng thứ hai', 'ở thùng thứ ba'], origin='từ 15 − 5',
               first='thùng thứ nhất', rows=['sáu tấm thẻ của thùng thứ nhất', 'những hiệu với 2 nằm ở thùng thứ hai', 'hiệu với 5: chỉ còn thùng thứ ba', 'hiệu cuối cùng'], bars=['thùng thứ nhất có', 'thùng thứ hai có', 'thùng thứ ba có'],
               road=[('Mười bảy vào ba', 'không có a + b = c?'), ('Lần lượt từng tấm', 'hỏng: thừa 8 và 16'), ('Thùng đầy nhất', 'có ít nhất sáu tấm'),
                     ('Trừ số nhỏ nhất', 'năm tấm cho hai thùng'), ('Trừ thêm lần nữa', 'hai tấm cho một thùng'), ('Hiệu cuối cùng', 'không thùng nào nhận')],
               titles=['Mười bảy tấm thẻ có số, ba cái thùng trống, và hai thùng nhỏ sai quy tắc với các thẻ 3, 5, 8 và 4, 8',
                       'Ba cái thùng với mười lăm tấm thẻ, hai tấm 8 và 16 ở ngoài',
                       'Ba cái thùng với cả mười bảy tấm thẻ',
                       'Các tấm 2, 7, 8, 11, 12 và 17 trên một hàng số, với các bước 5, 6, 9, 10 và 15 đi từ số 2',
                       'Các thanh từ 2 đến 17 và từ 2 đến 7. Bỏ phần chung 5 thì còn bước 10 từ 7 đến 17',
                       'Bốn hàng với sáu, ba, hai và một tấm thẻ. Tấm cuối là số 9, không thùng nào nhận',
                       'Ba cái thùng với các tấm từ 1 đến 13 và những tổng không cho số 14 vào',
                       'Sáu bước từ mười bảy tấm thẻ đến tấm thẻ không có thùng']),
}


def tag(s, x, y, n, fill='#fff', width=2, w=38):
    s.rect(x - w / 2, y - 15, w, 30, fill, INK, width, 5)
    s.text(x, y + 6, n, bold=True)


def crate(s, x, y, w, h, tags=(), each=4, marked=()):
    s.rect(x, y, w, h, WOOD, INK, 2.5, 3)
    s.line(x, y + h - 12, x + w, y + h - 12, '#b89a68', 2)
    for k, n in enumerate(tags):
        row, place = divmod(k, each)
        inrow = min(each, len(tags) - each * row)
        tag(s, x + w / 2 + 46 * (place - (inrow - 1) / 2), y + 28 + 38 * row, n, MARK if n in marked else '#fff', 3.5 if n in marked else 2)


def first(s, t):
    for n in range(1, 18):
        tag(s, 24 + 40.7 * (n - 1), 24, n)
    for k in range(3):
        crate(s, 30 + 220 * k, 60, 200, 84)
        s.text(130 + 220 * k, 166, t['crates'][k])
    s.text(196, 224, t['forbidden'], at='end', bold=True)
    crate(s, 206, 192, 142, 56, (3, 5, 8))
    s.text(520, 224, t['also'], at='end', bold=True)
    crate(s, 530, 192, 100, 56, (4, 8))


def three(s, t, crates, h=134):
    for k, tags in enumerate(crates):
        crate(s, 10 + 232 * k, 36, 216, h, tags)
        s.text(118 + 232 * k, 24, t['crates'][k], bold=True)


def second(s, t):
    three(s, t, OLIVER)
    s.text(340, 207, t['hand'], at='end')
    for k, n in enumerate(LEFT):
        tag(s, 375 + 48 * k, 202, n, MARK, 3.5)


def third(s, t):
    three(s, t, FILLED, 96)


def fourth(s, t):
    def at(n):
        return 30 + 31 * n
    for n in range(1, 18):
        if n in FILLED[0]:
            tag(s, at(n), 42, n, MARK, 2.5, 28)
        else:
            s.text(at(n), 47, n, '#666', size=14)
    for k, d in enumerate(ONE):
        y = 86 + 32 * k
        inside = d in TWO
        s.line(at(2), y - 9, at(2), y + 9, INK, 2)
        s.arrow(at(2), y, at(2 + d), y, BLUE if inside else ORANGE, 3, '' if inside else '8 5')
        s.add(f'<rect x="{at(2) + 31 * d / 2 - 17:.1f}" y="{y - 13}" width="34" height="26" fill="#fff"/>')
        s.text(at(2) + 31 * d / 2, y + 6, d, bold=True, size=17)
        s.text(at(2 + d) + 12, y + 5, t['lie'][0 if inside else 1], at='start', size=14)


def fifth(s, t):
    def at(n):
        return 40 + 36 * (n - 1)
    for n in (2, 7, 17):
        tag(s, at(n), 24, n, MARK if n in (7, 17) else '#fff', 3.5 if n in (7, 17) else 2)
        s.line(at(n), 40, at(n), 170, GREY, 1.5, '5 5')
    for y, a, b, colour in ((64, 2, 17, BLUE), (102, 2, 7, BLUE), (140, 7, 17, ORANGE)):
        s.rect(at(a), y, at(b) - at(a), 26, colour, INK, 1.5, 2, .45)
        s.text((at(a) + at(b)) / 2, y + 19, f'{b} − {a} = {b - a}', bold=True)
    s.text(at(7) - 12, 159, t['origin'], at='end', size=15)


def sixth(s, t):
    rows = ((FILLED[0], (8, 17)), (TWO, (6, 15)), (THREE, (1, 10)), ([LAST], ()))  # coloured: the two tags that are 9 apart
    for k, (tags, marked) in enumerate(rows):
        y = 26 + 62 * k
        for j, n in enumerate(tags):
            tag(s, 34 + 50 * j, y, n, MARK if n in marked else '#fff', 3.5 if n in marked else 2)
        s.text(340, y + 5, t['rows'][k], at='start', size=15, bold=k == 3)
        if k < 3:
            s.arrow(34, y + 20, 34, y + 42, INK, 2)
    for k, sum_ in enumerate(('8 + 9 = 17', '6 + 9 = 15', '1 + 9 = 10')):
        x = 10 + 232 * k
        s.rect(x, 250, 216, 52, WOOD, INK, 2.5, 3)
        s.text(x + 108, 272, t['bars'][k], size=15)
        s.text(x + 108, 293, sum_, bold=True)


def seventh(s, t):
    three(s, t, THIRTEEN, 96)
    for k, tags in enumerate(THIRTEEN):
        words = ' = '.join(f'{a} + {b}' for a, b, c in faults([*tags, 14]) if c == 14)
        s.text(118 + 232 * k, 156, f'14 = {words}', size=15)


def eighth(s, t):
    s.road(t['road'], w=206)


def draw(lang, t, num):
    for k, (paint, high) in enumerate(((first, 260), (second, 230), (third, 146), (fourth, 232), (fifth, 180), (sixth, 314), (seventh, 170), (eighth, 214))):
        s = Sheet(700, high)
        paint(s, t)
        s.save(f'0{k + 1}', lang, t['titles'][k])


both(draw, TEXT)
