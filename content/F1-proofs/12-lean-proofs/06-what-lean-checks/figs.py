"""The seven pictures of F1 12.6: the second bolt, Oliver's plate, one prime and many, no number, the claim word by word, two things hold the gate open."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import PRIMES, SMALL

BRASS, GOOD, OAK, RED = '#e3c26b', '#398d76', '#3d3630', '#b5382c'
KEEPER = ('dealer', dict(coat='#5b6470', hair='#4a4038'))
TEXT = {
    'en': dict(
        board=['I have read the claim,', 'and it says what we meant.'], title=['NO FRACTION HAS', 'THE SQUARE 2'], notread='not read', plates=['no q with q = 2 · q', 'no q ≠ 0 with q = 2 · q'], ans=['No: 0 = 2 · 0', 'Yes'],
        says='the plate says: there is a prime', name='the name says: beyond each number there is one', n='n', less='n < 3', more='5 < n', both='in both: no number',
        rows=['number', 'only divisors 1 and itself', 'prime'], yes='yes', no='no', claim=['there is no', 'fraction q', 'with q · q', '= 2'], swaps=[['there is a'], ['whole number', 'length'], ['2 · q'], ['4']],
        marks=[['false'], ['true, says less', 'false'], ['false'], ['false']], clerk=['the clerk', 'each step follows'], person=['a reader', 'the claim is the one we meant'], under=[['rules, definitions, axioms', 'no case is missing'], ['no hidden debts', 'word by word', 'tests and examples']], gate='the gate is open',
        titles=['The dark gate with the first bolt back and the second shut, a board with an empty line, Oliver, Alice and the keeper',
                'Two plates with the same title. The title is grey. The first claim fails at 0, the second is accepted', 'Two lines of numbers. Above only the 2 is marked. Below all the primes up to 29 are marked and the line goes on',
                'A line of numbers with the region below 3 and the region above 5, which do not meet', 'A table for the numbers 0 to 5: the definition of the plate says yes at 1, the real one says no',
                'The claim in four pieces, and under each piece other words with true or false', 'The open gate rests on two boxes, the clerk and a reader, and the clerk rests on two smaller ones and the reader on three']),
    'vi': dict(
        board=['Tôi đã đọc khẳng định này,', 'và đây đúng là điều chúng tôi', 'muốn nói.'], title=['KHÔNG PHÂN SỐ NÀO CÓ', 'BÌNH PHƯƠNG BẰNG 2'], notread='không đọc', plates=['không có q để q = 2 · q', 'không có q ≠ 0 để q = 2 · q'], ans=['Không: 0 = 2 · 0', 'Có'],
        says='tấm đồng nói: có một số nguyên tố', name='cái tên nói: sau số nào cũng còn một số nguyên tố', n='n', less='n < 3', more='5 < n', both='thuộc cả hai: không số nào',
        rows=['số', 'chỉ có ước 1 và chính số đó', 'nguyên tố'], yes='có', no='không', claim=['không có', 'phân số q', 'để q · q', '= 2'], swaps=[['có một'], ['số tự nhiên', 'độ dài'], ['2 · q'], ['4']],
        marks=[['sai'], ['đúng, nói ít hơn', 'sai'], ['sai'], ['sai']], clerk=['người thư ký', 'bước nào cũng suy ra được'], person=['người đọc', 'đúng điều ta muốn nói'], under=[['quy tắc, định nghĩa, tiên đề', 'không sót trường hợp nào'], ['không có nợ giấu', 'đọc từng chữ', 'phép thử và ví dụ']], gate='cổng mở',
        titles=['Cánh cổng sẫm màu, then thứ nhất đã mở, then thứ hai còn đóng, tấm bảng có một dòng trống, Oliver, Alice và người gác cổng',
                'Hai tấm đồng cùng một nhan đề. Nhan đề màu xám. Khẳng định thứ nhất hỏng ở số 0, khẳng định thứ hai được nhận', 'Hai hàng số. Hàng trên chỉ đánh dấu số 2. Hàng dưới đánh dấu mọi số nguyên tố tới 29 và còn tiếp',
                'Trục số với phần nhỏ hơn 3 và phần lớn hơn 5, hai phần không gặp nhau', 'Bảng cho các số từ 0 đến 5: định nghĩa trên tấm đồng nói có ở số 1, định nghĩa đúng nói không',
                'Khẳng định chia làm bốn mảnh, dưới mỗi mảnh là chữ khác kèm đúng hoặc sai', 'Cánh cổng mở tựa trên hai ô, người thư ký và người đọc, người thư ký tựa trên hai ô nhỏ hơn, người đọc tựa trên ba ô']),
}


def bolt(t, num):
    s = Sheet(700, 330)
    s.rect(20, 10, 250, 300, OAK, INK, 2.4)
    s.rect(290, 10, 46, 300, '#8d8579', INK, 2.4)
    for y, back in ((80, True), (210, False)):
        s.rect(176, y - 20, 74, 40, '#6d6257', INK, 1.6)
        s.rect(120 if back else 190, y - 8, 120, 16, BRASS, INK, 1.8, r=3)
    s.rect(352, 54, 250, 112, '#fffdf6', INK, 2, r=5)
    s.line(372, 90, 582, 90, INK, 2)
    for i, words in enumerate(t['board']):
        s.text(477, 112 + i * 19, words, size=14, italic=True)
    s.line(10, 312, 692, 312, GREY, 2)
    s.add(kit.person('alice', 400, 312, .95, look=-1), kit.person('oliver', 470, 312, .95, look=-1), kit.person(KEEPER, 632, 312, .95, look=-1), kit.cat(546, 312, .6, look=-1))
    return s


def plates(t, num):
    s = Sheet(700, 210)
    for i, x in enumerate((20, 360)):
        s.rect(x, 14, 320, 124, BRASS, INK, 2, r=6)
        for j, words in enumerate(t['title']):
            s.text(x + 160, 40 + j * 20, words, '#8d7a48', bold=True, size=15)
        s.line(x + 14, 72, x + 306, 72, '#8d7a48', 1.4, '5 4')
        s.text(x + 300, 88, t['notread'], '#7a6a3c', at='end', size=14, italic=True)
        s.text(x + 160, 118, t['plates'][i], bold=True, size=18)
        s.text(x + 160, 178, t['ans'][i], (RED, GOOD)[i], bold=True, size=19)
    return s


def primes(t, num):
    s = Sheet(700, 230)
    for y, words, marked, more in ((62, t['says'], [2], False), (172, t['name'], PRIMES, True)):
        s.text(20, y - 30, words, GOOD if more else ORANGE, at='start', bold=True)
        s.line(20, y, 660, y, INK, 2)
        for n in range(30):
            x = 30 + n * 21
            if n in marked:
                s.dot(x, y, GOOD if more else ORANGE, 7)
                s.text(x, y + 26, n, bold=True, size=14)
            else:
                s.line(x, y - 4, x, y + 4, GREY, 1.4)
        if more:
            s.arrow(655, y, 690, y, INK, 2)
        else:
            s.line(655, y, 690, y, INK, 2)
    return s


def gap(t, num):
    s = Sheet(700, 180)

    def at(n):
        return 60 + n * 64
    s.rect(at(0) - 24, 50, 176, 54, GOOD, r=8, opacity=.25)
    s.rect(at(6) - 24, 50, 250, 54, BLUE, r=8, opacity=.25)
    s.text(at(1), 34, t['less'], GOOD, bold=True, size=18)
    s.text(at(7.5), 34, t['more'], BLUE, bold=True, size=18)
    s.arrow(30, 77, 690, 77, INK, 2)
    for n in range(10):
        s.dot(at(n), 77, GOOD if n < 3 else BLUE if n > 5 else GREY, 7)
        s.text(at(n), 126, n, bold=n < 3 or n > 5)
    s.text(at(4), 162, t['both'], RED, bold=True)
    return s


def definition(t, num):
    s = Sheet(700, 180)
    for r, words in enumerate(t['rows']):
        s.text(232, 42 + r * 52, words, INK if r else GREY, at='end', bold=r > 0, size=15)
    for i, (n, a, b) in enumerate(SMALL):
        x = 248 + i * 74
        s.cell(x, 14, 66, 44, n, SAND, 1, INK, bold=True)
        for r, v in enumerate((a, b)):
            s.cell(x, 66 + r * 52, 66, 44, t['yes'] if v else t['no'], GOOD if v else GREY, .35 if v else .15, INK, bold=v)
        if a != b:
            s.rect(x - 4, 62, 74, 104, 'none', RED, 3, r=6)
    return s


def words(t, num):
    s = Sheet(700, 220)
    for i, piece in enumerate(t['claim']):
        x = 12 + i * 172
        s.rect(x, 14, 160, 44, BRASS, INK, 2, r=5)
        s.text(x + 80, 42, piece, bold=True, size=18)
        for j, (other, mark) in enumerate(zip(t['swaps'][i], t['marks'][i], strict=True)):
            y = 80 + j * 68
            good = j == 0 and i == 1
            s.rect(x + 6, y, 148, 54, '#fff', GOOD if good else RED, 2, r=8)
            s.text(x + 80, y + 22, other, bold=True, size=16)
            s.text(x + 80, y + 43, mark, GOOD if good else RED, size=14)
        s.line(x + 80, 60, x + 80, 78, GREY, 1.8)
    return s


def holds(t, num):
    s = Sheet(700, 380)
    s.rect(250, 14, 200, 48, OAK, INK, 2.4, r=5)
    s.text(350, 44, t['gate'], '#f4f1e8', bold=True, size=18)
    for i, (box, colour) in enumerate(((t['clerk'], BLUE), (t['person'], ORANGE))):
        x = 60 + i * 320
        s.arrow(x + 130, 118, (310, 390)[i], 68, colour, 3)
        s.rect(x, 120, 260, 66, '#fff', colour, 2.6, r=8)
        s.text(x + 130, 146, box[0], colour, bold=True, size=18)
        s.text(x + 130, 172, box[1], size=15)
        for j, words in enumerate(t['under'][i]):
            y = 226 + j * 50
            s.rect(x + 10, y, 240, 38, SAND, INK, 1.6, r=6)
            s.text(x + 130, y + 25, words, size=15)
            if j:
                s.line(x + 130, y - 12, x + 130, y, INK, 1.8)
        s.arrow(x + 130, 222, x + 130, 192, colour, 2.4)
    return s


def draw(lang, t, num):
    pictures = (bolt, plates, primes, gap, definition, words, holds)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
