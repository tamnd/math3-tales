"""The six pictures of G1 6.5: a claim and its two doors, the three circles, the letters, the empty pedestals, the dictionary town and the road."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BOOK, CIRCLES, LETTERS, ROOM, left

TEXT = {
    'en': dict(
        claim='A claim: "Whoever has A has B."', doors=[('One town', 'with A and without B', 'The claim is false.'), ('Neither of the two,', 'only many towns that nod', 'The question is open.'), ('A reason', 'for every town with A', 'The claim is true.')],
        circles=['first countable', 'separable', 'Lindelöf'], carpet='one book', nobody='nobody',
        letters=[('Letter 1', ['we are compact', 'one has no list']), ('Letter 2', ['any two parted', 'not regular']), ('Letter 3', ['each has a list', 'no representatives'])],
        signs=[(['one book,', 'and not all of', 'the three lists'], ['choose from', 'each page']), (['compact and', 'not Lindelöf', ''], ['finitely many', 'fit on a list']),
               (['compact,', 'Hausdorff and', 'not normal'], ['Bernard folds', 'twice']), (['regular,', 'Lindelöf and', 'not normal'], ['two foremen', 'take turns'])],
        order='the order', district='a district around (s, 1)', s='s', later="s'", top='(s, 1)', stop="(s', 0)", first='(0, 0)', last='(1, 1)',
        road=[('Twelve cards', 'one step, five answers'), ('One row', 'refutes a claim'), ('Three letters', 'answers find a town'), ('Empty pedestals', 'theorems forbid cards'), ('Number 13', 'twelve can be wrong'), ('A reason', 'proves a claim')],
        titles=['A claim with three arrows: one town against it makes it false, a reason for all towns makes it true, and with neither of the two it stays open',
                'Three circles for first countable, separable and Lindelöf with the numbers of the towns. The numbers 1, 2, 3, 5, 8 and 9 stand on a carpet in the middle, and 7 stands beside it',
                'Six rows with the numbers 1 to 12. After each answer of a letter some numbers are crossed out. The letters end with 12, with 5, and with 10 and 11',
                'A visitor in front of four empty pedestals with ropes. Each has a sign with the properties that cannot be together, and a reason',
                'Left: a square of streets with the order going up each street. Right: a district from the last piece of the street s over whole streets to just before the lower end of another street',
                'Six boxes joined by arrows: twelve cards, one row, three letters, empty pedestals, number 13, a reason']),
    'vi': dict(
        claim='Một khẳng định: "Ai có A thì có B."', doors=[('Một thành phố', 'có A mà không có B', 'Khẳng định sai.'), ('Chưa có cả hai,', 'chỉ có nhiều nơi gật đầu', 'Câu hỏi còn để ngỏ.'), ('Một lý do', 'cho mọi nơi có A', 'Khẳng định đúng.')],
        circles=['đếm được thứ nhất', 'khả ly', 'Lindelöf'], carpet='có danh bạ chung', nobody='trống',
        letters=[('Thư 1', ['chúng tôi compact', 'có người thiếu danh sách']), ('Thư 2', ['tách được mọi cặp', 'không chính quy']), ('Thư 3', ['ai cũng có danh sách', 'thiếu đại diện'])],
        signs=[(['có danh bạ chung', 'mà thiếu một', 'trong ba thứ kia'], ['mỗi trang', 'chọn một']), (['compact', 'mà không Lindelöf', ''], ['hữu hạn thì', 'xếp được']),
               (['compact,', 'Hausdorff mà', 'không chuẩn tắc'], ['Bernard gập', 'hai lượt']), (['chính quy,', 'Lindelöf mà', 'không chuẩn tắc'], ['hai đốc công', 'thay phiên'])],
        order='thứ tự', district='một khu quanh (s; 1)', s='s', later="s'", top='(s; 1)', stop="(s'; 0)", first='(0; 0)', last='(1; 1)',
        road=[('Mười hai tấm thẻ', 'một bậc, năm câu trả lời'), ('Một hàng', 'đánh đổ một khẳng định'), ('Ba lá thư', 'trả lời để tìm ra nơi gửi'), ('Bệ trống', 'định lý cấm một số thẻ'), ('Số 13', 'cả mười hai có thể sai'), ('Một lý do', 'chứng minh khẳng định')],
        titles=['Một khẳng định với ba mũi tên: một thành phố chống lại thì nó sai, một lý do cho mọi nơi thì nó đúng, chưa có cả hai thì nó còn để ngỏ',
                'Ba vòng tròn cho đếm được thứ nhất, khả ly và Lindelöf với số của các thành phố. Các số 1, 2, 3, 5, 8, 9 đứng trên tấm thảm ở giữa, số 7 đứng cạnh thảm',
                'Sáu hàng số từ 1 đến 12. Sau mỗi câu trả lời của lá thư, một số nơi bị gạch đi. Ba lá thư dừng ở 12, ở 5, và ở 10 cùng 11',
                'Một bà khách đứng trước bốn bệ trống có dây chắn. Mỗi bệ có biển ghi những tính chất không thể đi cùng nhau, kèm một lý do',
                'Bên trái: hình vuông gồm các phố, thứ tự đi lên dọc từng phố. Bên phải: một khu gồm đoạn cuối của phố s, rồi nhiều phố trọn vẹn, dừng ngay trước đầu dưới của một phố khác',
                'Sáu ô nối bằng mũi tên: mười hai tấm thẻ, một hàng, ba lá thư, bệ trống, số 13, một lý do']),
}
DASH = 'stroke-dasharray="7 6"'


def doors(t, num):
    s = Sheet(700, 270)
    s.rect(160, 14, 380, 48, PALE, INK, 2, r=10)
    s.text(350, 44, t['claim'], bold=True, size=17)
    for k, (one, two, end) in enumerate(t['doors']):
        x = 14 + 230 * k
        colour = (ORANGE, GREY, BLUE)[k]
        s.arrow(250 + 100 * k, 66, x + 106, 112, INK, 2, '6 5' if k == 1 else None)
        s.rect(x, 116, 212, 66, SAND, INK, 1.5, r=8)
        s.text(x + 106, 143, one, bold=True)
        s.text(x + 106, 166, two, size=15)
        s.arrow(x + 106, 186, x + 106, 212, INK, 2, '6 5' if k == 1 else None)
        s.rect(x, 216, 212, 40, '#fff', colour, 3, r=8)
        s.text(x + 106, 242, end, bold=True, size=16)
    return s


def pedestal(s, x, y, n):
    s.rect(x - 15, y - 13, 30, 26, SAND, INK, 1.8, r=4)
    s.text(x, y + 6, n, bold=True, size=16)


def circles(t, num):
    s = Sheet(700, 440)
    for (x, y), colour in zip(((280, 165), (420, 165), (350, 285)), (BLUE, ORANGE, GREY), strict=True):
        s.add(f'<circle cx="{x}" cy="{y}" r="135" fill="{colour}" fill-opacity=".1" stroke="{colour}" stroke-width="2.5"/>')
    for (x, y, at), name in zip(((10, 34, 'start'), (550, 60, 'start'), (480, 380, 'start')), t['circles'], strict=True):
        s.text(x, y, name, bold=True, at=at, size=17)
    s.add(f'<ellipse cx="350" cy="196" rx="64" ry="38" fill="#fff" stroke="{INK}" stroke-width="1.5" stroke-dasharray="3 3"/>')
    for k, n in enumerate(BOOK):
        s.text(318 + 32 * (k % 3), 190 + 24 * (k // 3), n, bold=True, size=17)
    s.line(414, 196, 560, 196, GREY, 1.2)
    s.text(566, 201, t['carpet'], at='start', size=15)
    places = {(True, True, True): (350, 251), (True, True, False): (350, 104), (True, False, False): (204, 138), (False, False, True): (350, 380)}
    for room, (x, y) in places.items():
        for k, n in enumerate(CIRCLES[room]):
            pedestal(s, x + 40 * (k - (len(CIRCLES[room]) - 1) / 2), y, n)
    for x, y in ((258, 262), (442, 262), (496, 130)):
        s.text(x, y, t['nobody'], GREY, size=14, italic=True)
    return s


def letters(t, num):
    s = Sheet(700, 324)
    for i, ((name, answers), letter) in enumerate(zip(t['letters'], LETTERS, strict=True)):
        top = 14 + 104 * i
        s.rect(10, top, 680, 92, PALE if i % 2 == 0 else '#fff', GREY, 1, r=8, opacity=.6)
        s.text(24, top + 52, name, at='start', bold=True)
        before = list(ROOM)
        for j, rest in enumerate(left(letter)):
            y = top + 27 + 40 * j
            s.text(252, y + 5, answers[j], at='end', size=14)
            for n in before:
                x = 278 + 35 * (n - 1)
                last = j == 1 and n in rest
                s.add(f'<circle cx="{x}" cy="{y}" r="14" fill="{ORANGE if last else BLUE if n in rest else "#fff"}" stroke="{GREY}" stroke-width="{0 if n in rest else 1.2}"/>')
                s.text(x, y + 5.5, n, '#fff' if n in rest else GREY, bold=n in rest, size=15)
                if n not in rest:
                    s.line(x - 11, y + 11, x + 11, y - 11, GREY, 1.5)
            before = rest
    return s


def stands(t, num):
    s = Sheet(700, 330)
    s.line(10, 196, 690, 196, INK, 2)
    for k, (sign, reason) in enumerate(t['signs']):
        x = 78 + 147 * k
        s.rect(x - 34, 116, 68, 12, INK)
        s.rect(x - 26, 128, 52, 68, SAND, INK, 1.5)
        s.path(f'M{x - 26} 112v-52q0 -14 14 -14h24q14 0 14 14v52', stroke=GREY, width=1.6, extra=DASH)
        s.text(x, 90, '?', GREY, size=26, bold=True)
        for d in (-58, 58):
            s.line(x + d, 140, x + d, 196, INK, 3)
            s.dot(x + d, 138, INK, 4)
        s.path(f'M{x - 58} 144q58 44 116 0', stroke=ORANGE, width=3)
        s.rect(x - 69, 206, 138, 72, '#fff', INK, 1.2, r=5)
        for j, line in enumerate(sign):
            s.text(x, 227 + 20 * j + (0 if sign[2] else 10), line, size=14, bold=True)
        for j, line in enumerate(reason):
            s.text(x, 298 + 19 * j, line, BLUE, size=14)
    s.add(kit.person(('clara', dict(coat='#3f6b57', hair='#c9c2b4')), 638, 196, 1.02, look=-1, arm=-20))
    return s


def dictionary(t, num):
    s = Sheet(700, 330)
    x0, y0, a = 50, 276, 232
    s.rect(x0, y0 - a, a, a, PALE, opacity=.5)
    s.text(x0 + a / 2, 22, t['order'], bold=True)
    streets = [x0 + a * k / 5 for k in range(6)]
    for x in streets:
        s.arrow(x, y0, x, y0 - a, BLUE, 2.4)
    for x, y in zip(streets, streets[1:], strict=False):
        s.line(x + 3, y0 - a + 8, y - 3, y0 - 4, GREY, 1.3, '4 5')
    s.dot(x0, y0, INK, 5)
    s.dot(x0 + a, y0 - a, INK, 5)
    s.text(x0, y0 + 26, t['first'])
    s.text(x0 + a, y0 - a - 12, t['last'])
    x1 = 420
    s.rect(x1, y0 - a, a, a, PALE, opacity=.5)
    s.text(x1 + a / 2, 22, t['district'], bold=True)
    p, q = x1 + 62, x1 + 158
    s.rect(p, y0 - a, q - p, a, ORANGE, opacity=.2)
    s.line(p, y0, p, y0 - a, GREY, 2)
    s.line(p, y0 - a + 58, p, y0 - a, ORANGE, 6)
    s.line(q, y0, q, y0 - a, GREY, 2, '7 6')
    for x in (p + 24, p + 48, p + 72):
        s.line(x, y0, x, y0 - a, ORANGE, 3)
    s.dot(p, y0 - a, INK, 7)
    s.text(p - 12, y0 - a + 22, t['top'], at='end')
    s.add(f'<circle cx="{p}" cy="{y0 - a + 60}" r="4.5" fill="#fff" stroke="{ORANGE}" stroke-width="2"/><circle cx="{q}" cy="{y0}" r="5.5" fill="#fff" stroke="{ORANGE}" stroke-width="2.4"/>')
    s.text(q + 10, y0 - 10, t['stop'], at='start')
    s.text(p, y0 + 26, t['s'], italic=True, bold=True)
    s.text(q, y0 + 26, t['later'], italic=True, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((doors, circles, letters, stands, dictionary, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
