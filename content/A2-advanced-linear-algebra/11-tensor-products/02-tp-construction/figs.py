"""The seven pictures of A2 11.2. The numbers come from sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ALICE, FEES, OLIVER, TICKET, bill, column, turn

GREEN, PLUM, BRASS, IRON = '#398d76', '#8a5aa0', '#c79a2b', '#7b858c'
KIND = ((BLUE, GREEN), (ORANGE, PLUM))
TEXT = {
    'en': dict(
        ol='Oliver', al='Alice', ticket='one ticket', left='left', right='right',
        qs=['What is the bill?', 'And with the trays exchanged?', 'What was on the left?'], two='two answers: not well defined', ledger='pages of the ledger', tickets='tickets', slip3='slip 3', slip4='slip 4', slip1='slip 1',
        pair='pairs (v, w)', tick='tickets v ⊗ w', ans='answers, here 58', direct='direct: bilinear', first='make the ticket', then='exactly one linear map', card='lay the card on the ticket',
        counter='counter: a table', office='office: a column', up='one linear map up', down='and its inverse down', the='pair (v, w)',
        road=[('One ticket', 'two different pairs'), ('A number crosses', 'from bag to bag'), ('Good questions', 'linear in each half'),
              ('The ledger', 'a page for each pair'), ('The slips', 'glue pages together'), ('The promise', 'one linear map for each rule')],
        titles=['Two pairs of open bags with bolts and nuts, and from each pair an arrow to the same table 6, 2, 12, 4',
                'An orange 2 stands on the left tray, before both trays, or on the right tray, and each time the table is 6, 2, 12, 4',
                'A ticket and three questions. Two have one answer. The third has the answers (2, 4) and (1, 2) and is crossed out',
                'Six pages of the ledger. Three of them are tied by slips and lead to one ticket, the other three to a second ticket',
                'A triangle from pairs to tickets to answers, with a direct way at the top',
                'A table and a column of the same four numbers, both reached from one pair, with arrows up and down between them',
                'The road of the tale in six boxes']),
    'vi': dict(
        ol='Oliver', al='Alice', ticket='một tấm phiếu', left='trái', right='phải',
        qs=['Hóa đơn hết bao nhiêu?', 'Đổi chỗ hai khay thì sao?', 'Bên trái đã có gì?'], two='hai câu trả lời: không định nghĩa tốt', ledger='các trang sổ cái', tickets='tấm phiếu', slip3='giấy loại 3', slip4='giấy loại 4', slip1='giấy loại 1',
        pair='cặp (v; w)', tick='tấm phiếu v ⊗ w', ans='kết quả, ở đây là 58', direct='đi thẳng: song tuyến tính', first='lập phiếu', then='đúng một ánh xạ tuyến tính', card='đặt tờ biểu lên tấm phiếu',
        counter='ở quầy: một bảng', office='tầng trên: một cột', up='một ánh xạ tuyến tính đi lên', down='và ánh xạ ngược đi xuống', the='cặp (v; w)',
        road=[('Một tấm phiếu', 'hai cặp túi khác nhau'), ('Số bước qua quầy', 'từ túi này sang túi kia'), ('Câu hỏi hợp lệ', 'tuyến tính theo từng nửa'),
              ('Cuốn sổ cái', 'mỗi cặp một trang'), ('Giấy xóa nợ', 'dán các trang lại'), ('Lời hứa', 'mỗi quy tắc, một ánh xạ')],
        titles=['Hai cặp túi mở đựng bu lông và đai ốc, từ mỗi cặp có mũi tên tới cùng một bảng 6, 2, 12, 4',
                'Số 2 màu cam nằm ở khay trái, trước cả hai khay hoặc ở khay phải, lần nào bảng cũng là 6, 2, 12, 4',
                'Một tấm phiếu và ba câu hỏi. Hai câu có một câu trả lời. Câu thứ ba có hai câu trả lời (2; 4) và (1; 2) nên bị gạch',
                'Sáu trang sổ cái. Ba trang nối nhau bằng giấy xóa nợ dẫn tới một tấm phiếu, ba trang còn lại dẫn tới tấm phiếu thứ hai',
                'Tam giác từ cặp túi đến tấm phiếu đến kết quả, cạnh trên là đường đi thẳng',
                'Một bảng và một cột ghi cùng bốn số, cả hai đến từ một cặp túi, giữa chúng có mũi tên lên và xuống',
                'Con đường của truyện trong sáu ô'])}


def bolt(s, x, y, colour, k=1.0):
    """A bolt that lies on its side; (x, y) is its middle."""
    s.rect(x - 16 * k, y - 8 * k, 8 * k, 16 * k, colour, INK, 1.2, 2)
    s.rect(x - 8 * k, y - 4 * k, 24 * k, 8 * k, colour, INK, 1.2, 1)
    for i in range(4):
        s.line(x + (-3 + 5 * i) * k, y - 4 * k, x + (-1 + 5 * i) * k, y + 4 * k, INK, 1)


def nut(s, x, y, square, r=9):
    if square:
        s.rect(x - r, y - r, 2 * r, 2 * r, '#d9d2bf', INK, 1.5)
    else:
        s.dot(x, y, INK, r)
        s.dot(x, y, '#d9d2bf', r - 1.5)
    s.dot(x, y, INK, r * .42)


def bag(s, x, y, w=104, h=84):
    """An open bag; (x, y) is the middle of its base."""
    s.path(f'M{x - w / 2} {y - h}q{w / 2} 14 {w} 0l6 {h - 12}q0 12 -14 12h{-w + 16}q-14 0 -14 -12z', '#ead9b8', '#8d6f45', 2)


def pair(num, v, w):
    c = '; ' if num(.5) == '0,5' else ', '
    return tuple('(' + c.join(str(a) for a in x) + ')' for x in (v, w))


def table(s, x, y, t=TICKET, w=50, h=36):
    s.matrix(x, y, t, w, h, lambda i, j: (KIND[i][j], .22))


def fill(s, x, y, things, make):
    """Things in rows of four inside a bag whose base stands at (x, y)."""
    for k, kind in enumerate(things):
        make(x - 39 + 26 * (k % 4), y - 16 - 25 * (k // 4), kind)


def two_pairs(t, num):
    s = Sheet(700, 326)
    for y, who, name in ((132, OLIVER, 'ol'), (290, ALICE, 'al')):
        (a, b), (c, d) = who
        s.text(16, y - 44, t[name], at='start', size=17, bold=True)
        bag(s, 150, y, 122, 88)
        bag(s, 306, y, 122, 88)
        fill(s, 150, y, (IRON,) * a + (BRASS,) * b, lambda x, y, k: bolt(s, x, y, k, .72))
        fill(s, 306, y, (False,) * c + (True,) * d, lambda x, y, k: nut(s, x, y, k, 9))
        p = pair(num, *who)
        s.text(150, y + 22, p[0], size=16)
        s.text(306, y + 22, p[1], size=16)
        s.arrow(388, y - 40, 516, 142 if name == 'ol' else 186, ORANGE, 3)
    s.text(588, 106, t['ticket'], bold=True)
    table(s, 535, 126)
    return s


def crossing(t, num):
    s = Sheet(700, 290)
    c = pair(num, *((1, 2), (3, 1)))
    for k, x in enumerate((117, 350, 583)):
        s.rect(x - 98, 52, 196, 60, '#f3ecdf', INK, 1.5, 6)
        s.line(x, 52, x, 112, INK, 1.5)
        s.text(x - 49 + (12 if k == 0 else 0), 88, c[0], size=17)
        s.text(x + 49 + (12 if k == 2 else 0), 88, c[1], size=17)
        at = (x - 78, 82) if k == 0 else (x, 30) if k == 1 else (x + 18, 82)
        s.dot(*at, ORANGE, 13)
        s.text(at[0], at[1] + 6, 2, '#fff', bold=True, size=17)
        s.text(x - 49, 132, t['left'], size=14)
        s.text(x + 49, 132, t['right'], size=14)
        s.arrow(x, 142, 350 + (-68, 0, 68)[k], 192, ORANGE, 2.5)
    table(s, 297, 202)
    return s


def questions(t, num):
    s = Sheet(700, 344)
    table(s, 24, 126)
    s.text(77, 106, t['ticket'], bold=True)
    for k, y in enumerate((60, 172, 284)):
        s.arrow(146, 164 + 10 * (k - 1), 222, y, ORANGE if k == 2 else BLUE, 3)
        s.text(236, y + 6, t['qs'][k], at='start', size=16, bold=True)
    s.cell(520, 38, 90, 44, bill(FEES, TICKET), BLUE, .18, bold=True)
    table(s, 512, 132, turn(TICKET))
    for k, who in enumerate((OLIVER, ALICE)):
        s.cell(472 + 104 * k, 262, 90, 42, pair(num, *who)[0], ORANGE, .2)
    s.line(474, 304, 664, 262, ORANGE, 3)
    s.text(567, 330, t['two'], ORANGE, size=15)
    return s


def ledger(t, num):
    s = Sheet(700, 356)
    s.text(170, 28, t['ledger'], bold=True)
    s.text(600, 28, t['tickets'], bold=True)
    p = [pair(num, *q) for q in (OLIVER, ((1, 2), (3, 1)), ALICE, ((1, 1), (1, 2)), ((1, 0), (1, 2)), ((0, 1), (1, 2)))]
    c = '; ' if num(.5) == '0,5' else ', '
    words = [('2 ' if k == 1 else '') + f'[{a}{c}{b}]' for k, (a, b) in enumerate(p)]
    words[4] = words[4] + ' +'
    for k, y in enumerate((46, 98, 150, 228, 280)):
        w = 178 if k < 4 else 330
        text = words[k] if k < 4 else words[4] + ' ' + words[5]
        s.rect(40, y, w, 34, '#f3ecdf', INK, 1.3, 3)
        s.text(40 + w / 2, y + 23, text, size=16)
    for y, name in ((80, 'slip3'), (132, 'slip4'), (262, 'slip1')):
        s.line(128, y, 128, y + 18, ORANGE, 4)
        s.text(228, y + (14 if y < 200 else -4), t[name], ORANGE, 'start', 14)
    s.arrow(336, 115, 530, 115, BLUE, 3)
    s.arrow(384, 268, 530, 268, BLUE, 3)
    table(s, 547, 76)
    table(s, 547, 230, ((1, 2), (1, 2)))
    s.line(30, 206, 670, 206, PALE, 1.5)
    return s


def triangle(t, num):
    s = Sheet(700, 300)
    for x, y, name, c in ((110, 60, 'pair', SAND), (580, 60, 'ans', BLUE), (110, 244, 'tick', ORANGE)):
        s.cell(x - 96, y - 28, 192, 56, '', c, 1 if c == SAND else .2)
        s.text(x, y + 6, t[name], size=17, bold=True)
    s.arrow(214, 60, 476, 60, INK, 3)
    s.text(345, 44, t['direct'], size=16)
    s.arrow(110, 96, 110, 208, ORANGE, 3)
    s.text(124, 156, t['first'], ORANGE, 'start', 16)
    s.arrow(214, 236, 560, 98, BLUE, 3)
    s.text(420, 210, t['then'], BLUE, 'start', 16, True)
    s.text(420, 234, t['card'], BLUE, 'start', 15)
    return s


def offices(t, num):
    s = Sheet(700, 372)
    s.rect(300, 14, 380, 194, '#f3ecdf', GREY, 1.5, 8)
    s.rect(300, 254, 380, 108, '#f3ecdf', GREY, 1.5, 8)
    s.text(420, 118, t['office'], size=16, bold=True)
    s.text(420, 314, t['counter'], size=16, bold=True)
    for k, n in enumerate(column(TICKET)):
        s.cell(566, 24 + 44 * k, 60, 40, n, KIND[k // 2][k % 2], .22)
    table(s, 543, 270)
    s.cell(20, 200, 130, 56, t['the'], SAND, 1, bold=True)
    s.arrow(156, 212, 290, 126, ORANGE, 3)
    s.arrow(156, 244, 290, 300, ORANGE, 3)
    s.arrow(470, 252, 470, 212, BLUE, 3)
    s.arrow(500, 210, 500, 250, BLUE, 3)
    s.text(458, 236, t['up'], BLUE, 'end', 14)
    s.text(512, 236, t['down'], BLUE, 'start', 14)
    return s


def road(t, num):
    s = Sheet(700, 226)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    for i, make in enumerate((two_pairs, crossing, questions, ledger, triangle, offices, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
