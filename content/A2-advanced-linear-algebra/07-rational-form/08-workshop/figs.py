"""The pictures of the workshop of A2 Chapter 7, drawn from the numbers of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import MESS, WITH_3, walk

BRASS, GREEN = '#d9b36c', '#2f8a57'
TEXT = {
    'en': dict(
        plate='the plate', heads=['the knock', 'after 1 beat', 'after 2 beats'], dial='dial',
        tins=['3 rows of 4', '2 rows of 4'], towel='tea towel', edge='below the last row comes the first', step='one down, one right',
        moves=['add row 2|to row 1', 'add column 2|to column 1', 'add 2 times|row 1 to row 2'],
        label='the label', entries=['d₁', '', 'dₛ'],
        facts=[('how many entries', 'how many knocks'), ('the last entry', 'minimal polynomial m'), ('the product', 'characteristic polynomial χ'), ('equal labels', 'one machine')],
        titles=['A plate with three rows, three dials with 1, 0, 0, and two beats that are still hidden',
                'Two muffin tins: the first four peas in the large one and the first two in the small one',
                'The table 2, 0, 0, 6 and the three moves that make 8, 6, 22, 18 of it',
                'From a label four things are read: the number of knocks, the minimal polynomial, the characteristic polynomial, and which machine it is']),
    'vi': dict(
        plate='tấm biển', heads=['cú gõ', 'sau 1 nhịp', 'sau 2 nhịp'], dial='mặt số',
        tins=['3 hàng, mỗi hàng 4 ô', '2 hàng, mỗi hàng 4 ô'], towel='khăn bếp', edge='hết hàng cuối thì lên hàng đầu', step='xuống một ô, sang phải một ô',
        moves=['cộng hàng 2|vào hàng 1', 'cộng cột 2|vào cột 1', 'cộng 2 lần|hàng 1 vào hàng 2'],
        label='tấm nhãn', entries=['d₁', '', 'dₛ'],
        facts=[('có mấy đa thức', 'cần mấy cú gõ'), ('đa thức cuối', 'đa thức tối tiểu m'), ('tích của chúng', 'đa thức đặc trưng χ'), ('hai nhãn giống nhau', 'cùng một máy')],
        titles=['Tấm biển ba hàng, ba mặt số ghi 1, 0, 0 và hai nhịp còn che kín',
                'Hai cái khay: bốn hạt đậu đầu tiên trong khay lớn, hai hạt đầu tiên trong khay nhỏ',
                'Bảng 2, 0, 0, 6 và ba phép đưa tới bảng 8, 6, 22, 18',
                'Từ tấm nhãn đọc ra bốn điều: số cú gõ, đa thức tối tiểu, đa thức đặc trưng và đó là máy nào']),
}


def knock(t, num):
    s = Sheet(700, 270)
    s.text(130, 30, t['plate'], size=17, bold=True)
    for i, row in enumerate(WITH_3):
        for j, a in enumerate(row):
            s.rect(38 + 64 * j, 48 + 66 * i, 58, 58, BRASS, INK, 1.4, r=7)
            s.text(67 + 64 * j, 85 + 66 * i, num(a), size=23, bold=bool(a))
    for k, head in enumerate(t['heads']):
        x = 392 + 118 * k
        s.text(x, 30, head, BLUE if k else ORANGE, size=16, bold=True)
        for i, a in enumerate((1, 0, 0)):
            s.rect(x - 42, 48 + 66 * i, 84, 58, 'white' if k == 0 else SAND, INK, 1.4, r=7)
            s.text(x, 85 + 66 * i, '?' if k else num(a), BLUE if k else ORANGE, size=23, bold=True)
    for i in range(3):
        s.text(300, 83 + 66 * i, f"{t['dial']} {i + 1}", size=15)
    return s


def tin(t, num):
    s = Sheet(700, 322)
    for x0, rows, shown, name, colour in ((40, 3, 4, t['tins'][0], BLUE), (400, 2, 2, t['tins'][1], ORANGE)):
        s.text(x0 + 110, 20, name, colour, size=17, bold=True)
        s.rect(x0, 52, 260, 204, GREY, INK, 2, r=14, opacity=.25)
        for r in range(3):
            for c in range(4):
                if r < rows:
                    s.add(f'<circle cx="{x0 + 36 + 63 * c}" cy="{86 + 67 * r}" r="27" fill="white" stroke="{INK}" stroke-width="1.5"/>')
        if rows == 2:
            s.rect(x0 - 8, 190, 276, 62, BRASS, INK, 1.5, r=5)
            for k in range(1, 8):
                s.line(x0 - 8 + 276 * k / 8, 191, x0 - 8 + 276 * k / 8, 251, 'white', 2)
            s.rect(x0 + 80, 206, 100, 30, 'white', 'white', 1, r=5)
            s.text(x0 + 130, 226, t['towel'], size=15, bold=True)
        places = walk(rows, 4)[:shown]
        for k, (r, c) in enumerate(places):
            x, y = x0 + 36 + 63 * c, 86 + 67 * r
            s.dot(x, y, GREEN, 15)
            s.text(x, y + 6, num(k + 1), 'white', size=16, bold=True)
            if k + 1 < len(places) and places[k + 1][0] == r + 1:
                s.arrow(x + 15, y + 16, x + 48, y + 51, INK, 2.2)
            elif k + 1 < len(places):  # over the lower edge, and in again at the top
                s.arrow(x + 15, y + 16, x + 46, y + 49, ORANGE, 2.4, dash='5 4')
                s.arrow(x + 63 - 42, 41, x + 63 - 12, 73, ORANGE, 2.4, dash='5 4')
                s.text(x0 + 130, 286, t['edge'], ORANGE, size=14, bold=True)
    s.text(350, 312, t['step'], size=16, bold=True)
    return s


def mess(t, num):
    s = Sheet(700, 196)
    for k, (_, m) in enumerate(MESS):
        x = 26 + 180 * k
        ends = k in (0, len(MESS) - 1)
        s.matrix(x, 34, [[num(a) for a in row] for row in m], w=50, h=46, fill=lambda i, j, e=ends: (ORANGE if e else SAND, .25 if e else 1))
        if k:
            s.arrow(x - 64, 81, x - 16, 81, INK, 2.5)
            for row, words in enumerate(t['moves'][k - 1].split('|')):
                s.text(x - 40, 160 + 20 * row, words, BLUE, size=15, bold=True)

    return s


def reading(t, num):
    s = Sheet(700, 300)
    s.rect(20, 92, 190, 112, BRASS, INK, 2.2, r=9)
    s.text(115, 124, t['label'], size=17, bold=True)
    for k, e in enumerate(t['entries']):
        s.text(60 + 55 * k, 172, '. . .' if k == 1 else e, size=22, bold=True)
    for k, (what, result) in enumerate(t['facts']):
        y = 42 + 71 * k
        s.arrow(214, 148 + 12 * (k - 1.5), 262, y, INK, 2.2)
        s.rect(268, y - 27, 166, 54, SAND, INK, 1.4, r=8)
        s.text(351, y + 6, what, size=16)
        s.arrow(439, y, 470, y, INK, 2.2)
        s.rect(476, y - 27, 216, 54, BLUE, INK, 1.4, r=8, opacity=.18)
        s.text(584, y + 6, result, size=15, bold=True)
    return s


PICTURES = [knock, tin, mess, reading]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
