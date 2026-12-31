"""The seven pictures of D1 4.6: the dream, the last pigeons, three evenings, two logbooks, a thousand digits, the sunrise, and the road."""
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import COUNT, LAST

WOOD, STRAW, FEATHER, NIGHT, SUN = '#ead9b5', '#d9b65a', '#8fa3b5', '#2f3f5c', '#f6d873'
TEXT = {
    'en': dict(
        without='and so on', last='last pigeon', hole='hole', next='number 501', evenings=('in turn', 'odd to 2, even to 5', '1 to 8 alone,|the others to 9'), first='the first book', second='the second book',
        same='the same for 1 000 000 lines', to='to {}', times='how often each digit comes in the first 1000 places', sees='sees the sunrise', not_='does not see it',
        road=[('Nine holes', 'each has a last one?'), ('Nine numbers', 'one is the largest'), ('The next pigeon', 'has no hole'),
              ('One endless hole', 'some, but not each'), ('Watching', 'does not tell which'), ('Endless queue', 'two holes, one stair')],
        titles=['A night sky with a long line of pigeons that gets smaller towards the horizon, and a wall with nine holes. The first pigeons have the numbers 1, 2, 3, 4',
                'Nine lines, one for each hole, with an end mark at the last pigeon. The longest ends at 500 in hole 3. A pigeon with the number 501 stands behind it with a question mark',
                'Three walls. On the first all nine holes are orange, on the second the holes 2 and 5, on the third only hole 9. The orange holes fill without end',
                'Two logbooks with the lines 1, 2, 3 up to 1 000 000, which say hole 3 in both. After that the first book says hole 3 and the second book says hole 7',
                'Ten columns for the digits 0 to 9 with the heights 93, 116, 103, 102, 93, 97, 94, 95, 101 and 106',
                'Columns for the heights 9, 7, 5 and then one half, two thirds, three quarters and so on. A line of sunlight touches the first three from the right. An arrow goes up along the small ones',
                'Six boxes: nine holes, nine numbers, the next pigeon, one endless hole, watching, endless queue']),
    'vi': dict(
        without='cứ thế tiếp', last='con cuối cùng', hole='ô', next='chú số 501', evenings=('lần lượt', 'lẻ vào 2, chẵn vào 5', '1 đến 8 mỗi con một ô,|còn lại vào 9'), first='cuốn thứ nhất', second='cuốn thứ hai',
        same='giống nhau suốt 1 000 000 dòng', to='vào ô {}', times='số lần mỗi chữ số xuất hiện trong 1000 vị trí đầu', sees='thấy mặt trời mọc', not_='không thấy',
        road=[('Chín ô', 'ô nào cũng có con cuối?'), ('Chín số', 'có một số lớn nhất'), ('Con tiếp theo', 'không còn ô để vào'),
              ('Một ô vô tận', 'có ô, không phải mọi ô'), ('Ngồi canh', 'không biết được ô nào'), ('Hàng vô tận', 'hai ô, một cầu thang')],
        titles=['Bầu trời đêm với một hàng bồ câu dài, càng xa càng nhỏ, và bức tường có chín ô. Những con đầu mang số 1, 2, 3, 4',
                'Chín vạch ngang, mỗi ô một vạch, có dấu chặn ở con cuối cùng. Vạch dài nhất dừng ở 500, của ô 3. Chú số 501 đứng sau đó với một dấu hỏi',
                'Ba bức tường. Bức thứ nhất cả chín ô màu cam, bức thứ hai là ô 2 và ô 5, bức thứ ba chỉ có ô 9. Các ô màu cam đầy thêm mãi',
                'Hai cuốn sổ có các dòng 1, 2, 3 đến 1 000 000, dòng nào ở cả hai cuốn cũng ghi ô 3. Sau đó cuốn thứ nhất ghi ô 3, cuốn thứ hai ghi ô 7',
                'Mười cột cho các chữ số từ 0 đến 9, cao 93, 116, 103, 102, 93, 97, 94, 95, 101 và 106',
                'Các cột cao 9, 7, 5, rồi một phần hai, hai phần ba, ba phần tư và cứ thế tiếp. Nắng từ bên phải chạm vào ba cột đầu. Một mũi tên đi lên dọc theo các cột nhỏ',
                'Sáu khung: chín ô, chín số, con tiếp theo, một ô vô tận, ngồi canh, hàng vô tận']),
}


def pigeon(s, x, y, k=1.0, colour=FEATHER, look=1):
    """A pigeon that stands at (x, y)."""
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({k * look:.3f} {k:.3f})"><path d="M-3 -6V0M4 -6V0" stroke="{ORANGE}" stroke-width="2"/>'
          f'<path d="M-15 -14 L-31 -9 L-28 -18 Z" fill="{colour}" stroke="{INK}"/><ellipse cx="0" cy="-15" rx="17" ry="11" fill="{colour}" stroke="{INK}"/>'
          f'<path d="M-13 -16 Q0 -26 7 -13 Q-3 -7 -13 -16Z" fill="#fff" fill-opacity=".45" stroke="{INK}" stroke-width=".8"/>'
          f'<path d="M21 -31 l9 3 l-9 3 Z" fill="{STRAW}" stroke="{INK}" stroke-width=".8"/><circle cx="15" cy="-28" r="8" fill="{colour}" stroke="{INK}"/><circle cx="17" cy="-29.5" r="1.5" fill="{INK}"/></g>')


def wall(s, x, y, u, inside):
    s.rect(x, y, 3 * u + 16, 3 * u + 16, WOOD, INK, 1.6, r=6)
    for k in range(9):
        inside(k, x + 8 + u * (k % 3 + .5), y + 8 + u * (k // 3 + .5))


def dream(t, num):
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, NIGHT, r=8)
    for x, y in ((60, 40), (150, 90), (240, 30), (330, 70), (420, 28), (90, 150), (670, 40), (480, 26), (20, 104), (300, 118)):
        s.dot(x, y, '#fff', 1.6)
    wall(s, 500, 70, 54, lambda k, cx, cy: s.dot(cx, cy, '#3b2a1e', 21))
    x, y, k = 440, 262, 1.25
    for n in range(1, 34):
        pigeon(s, x, y, k, '#c5d0da')
        if n < 5:
            s.dot(x - 2, y - 17 * k, '#fff', 10 * k)
            s.text(x - 2, y - 17 * k + 5, n, size=15, bold=True)
        x, y, k = x - 66 * k, y - 26 * k * .86, k * .86
        if k < .03:
            break
    return s


def last(t, num):
    s = Sheet(700, 350)
    x0, u = 90, 1.05
    s.text(x0 + 230, 24, t['last'], bold=True)
    for k, n in enumerate(LAST):
        y, top = 52 + k * 31, n == max(LAST)
        colour = ORANGE if top else BLUE
        s.text(x0 - 14, y + 5, f"{t['hole']} {k + 1}", at='end')
        s.line(x0, y, x0 + n * u, y, colour, 5)
        s.line(x0 + n * u, y - 10, x0 + n * u, y + 10, colour, 4)
        s.text(x0 + n * u + 10, y + 5, n, '#a34f00' if top else BLUE, at='start', bold=True)
    pigeon(s, 662, 200, .9, look=-1)
    s.text(655, 160, '?', ORANGE, size=28, bold=True)
    s.text(694, 230, t['next'], at='end', size=14, bold=True)
    return s


def evenings(t, num):
    s = Sheet(700, 250)
    for j, (word, endless) in enumerate(zip(t['evenings'], (range(1, 10), (2, 5), (9,)), strict=True)):
        x = 30 + j * 235

        def one(k, cx, cy, endless=endless):
            hot = k + 1 in endless
            s.dot(cx, cy, ORANGE if hot else '#fff', 21)
            s.ring(cx, cy, 21, colour=INK, width=1.3, dash='')
            s.text(cx, cy + 6, k + 1, '#fff' if hot else INK, bold=hot)
        wall(s, x, 14, 52, one)
        for i, part in enumerate(word.split('|')):
            s.text(x + 86, 212 + 19 * i, part, size=14, bold=True)
    return s


def books(t, num):
    s = Sheet(700, 340)
    rows = ('1', '2', '3', '...', '999 999', '1 000 000', '1 000 001', '1 000 002', '...')
    for j, (head, after) in enumerate(((t['first'], 3), (t['second'], 7))):
        x = 60 + j * 330
        s.rect(x, 34, 250, 284, '#fffdf6', INK, 1.5, r=5)
        s.line(x + 125, 34, x + 125, 318, GREY, 1)
        s.text(x + 125, 24, head, bold=True)
        for i, n in enumerate(rows):
            y = 62 + i * 30
            hot = i > 5
            if hot:
                s.rect(x + 2, y - 20, 246, 29, '#f6c9a0' if j else '#cfe0f2')
            s.text(x + 112, y, n, at='end')
            if n != '...':
                s.text(x + 186, y, t['to'].format(after if hot else 3), '#a34f00' if hot and j else INK, bold=hot)
    s.line(40, 223, 660, 223, ORANGE, 2.5, '7 5')
    return s


def digits(t, num):
    s = Sheet(700, 300)
    y0 = 240
    for d, n in enumerate(COUNT):
        x = 80 + d * 60
        s.rect(x - 20, y0 - n * 1.6, 40, n * 1.6, ORANGE if d == 7 else BLUE, INK, 1)
        s.text(x, y0 - n * 1.6 - 8, n, bold=True)
        s.text(x, y0 + 22, d, bold=True, size=18)
    s.line(40, y0, 660, y0, INK, 2)
    s.text(350, y0 + 50, t['times'], size=15)
    return s


def sunrise(t, num):
    s = Sheet(700, 320)
    y0, u = 262, 21
    s.path(f'M650 {y0}a44 44 0 0 1 50 -44V{y0}Z', SUN)
    s.line(20, y0, 700, y0, INK, 2)
    x = 50
    tops = []
    for h, name in ((9, '9'), (7, '7'), (5, '5'), (1 / 2, '1/2'), (2 / 3, '2/3'), (3 / 4, '3/4'), (4 / 5, '4/5'), (5 / 6, '5/6'), (6 / 7, '6/7')):
        # the small ones are drawn on a larger scale of height than they would have, but in their order
        v = h * u if h > 1 else 18 + (h - .5) * 150
        big = h > 1
        s.rect(x - 15, y0 - v, 30, v, ORANGE if big else BLUE, INK, 1.2)
        s.text(x, y0 + 22, name, bold=True, size=15)
        if big:
            s.arrow(690, y0 - v + 9, x + 19, y0 - v + 9, '#d9a92e', 2.4)
        else:
            tops.append((x, y0 - v - 9))
        x += 62
    for a, b in zip(tops, tops[1:], strict=False):
        s.arrow(*a, *b, BLUE, 2.6)
    s.text(618, y0 + 22, '...', bold=True)
    s.text(76, 26, t['sees'], '#a34f00', at='start', bold=True)
    s.text(400, y0 + 46, t['not_'], BLUE, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((dream, last, evenings, books, digits, sunrise, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
