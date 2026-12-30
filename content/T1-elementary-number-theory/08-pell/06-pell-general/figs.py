"""The seven pictures of T1 8.6. The numbers come from sums.py. Orange is what belongs to one too few or to the second family, blue is what a square can leave or one too many."""
from math import log, sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import BLUE_ONES, BOARD, ORANGE_ONES, ROUND_29, ROUND_34, SQUARES, STEP, WINDOW

TEXT = {
    'en': dict(sep=', ', many='9 = 4 + 4 + 1', few='49 = 25 + 25 − 1', left='remainders on division by', need='needed', floor='floor', round='first round', again='second round', small='smallest with −1', seed='smallest with +1',
               window='the window', first='first family', second='second family',
               titles=['A square of 3 by 3 beside two squares of 2 by 2 and one tile. A square of 7 by 7 beside two squares of 5 by 5, of which one tile is white.',
                       'Five rows of boxes for 3, 4, 5, 7 and 13. The last box is framed in orange. It is blue for 5 and 13 and empty for 3, 4 and 7.',
                       'A board with the numbers from 1 to 100. Twenty numbers are orange, 34 has a thick frame, the squares are grey and the forbidden numbers are crossed out.',
                       'Two rows of misses. For 29: −4, 5, −5, 4, −1 and then the same with the other signs. For 34: −9, 2, −9, 1 and then the same again.',
                       'A ruler with marks for 1, η, η² = ε, η³ and η⁴ = ε², which are above the line for +1 and below it for −1.',
                       'A ruler with blue marks at 4.41, 25.73, 149.95 and orange marks at 9.24, 53.87, 313.98. The window reaches from 2.65 to 15.42.',
                       'Six boxes: one too few, ask for remainders, count the floors, square it, a window one step wide, all families.'],
               road=[('One too few', 'the miss −1'), ('Ask for remainders', 'they can only say no'), ('Count the floors', 'odd: yes, even: no'),
                     ('Square the pair', 'from −1 to +1'), ('Any right side', 'a window, one step wide'), ('All families', 'finitely many')]),
    'vi': dict(sep='; ', many='9 = 4 + 4 + 1', few='49 = 25 + 25 − 1', left='các số dư khi chia cho', need='số cần có', floor='tầng', round='vòng thứ nhất', again='vòng thứ hai', small='nhỏ nhất với −1', seed='nhỏ nhất với +1',
               window='cửa sổ', first='gia đình thứ nhất', second='gia đình thứ hai',
               titles=['Hình vuông 3 nhân 3 cạnh hai hình vuông 2 nhân 2 và một ô lẻ. Hình vuông 7 nhân 7 cạnh hai hình vuông 5 nhân 5, trong đó một ô bị trắng.',
                       'Năm hàng ô cho 3, 4, 5, 7 và 13. Ô cuối có khung cam. Với 5 và 13 ô ấy màu xanh, với 3, 4 và 7 thì trống.',
                       'Bảng các số từ 1 đến 100. Hai mươi số màu cam, số 34 có khung đậm, số chính phương màu xám, số bị cấm bị gạch chéo.',
                       'Hai hàng độ lệch. Với 29: −4, 5, −5, 4, −1, rồi lặp lại với dấu ngược. Với 34: −9, 2, −9, 1, rồi lặp lại y hệt.',
                       'Cây thước có các vạch 1, η, η² = ε, η³ và η⁴ = ε², ở trên đường thẳng nếu là +1, ở dưới nếu là −1.',
                       'Cây thước có các vạch xanh ở 4,41, 25,73, 149,95 và các vạch cam ở 9,24, 53,87, 313,98. Cửa sổ đi từ 2,65 đến 15,42.',
                       'Sáu ô: thiếu một, hỏi số dư, đếm số tầng, bình phương, cửa sổ rộng một bước, mọi gia đình.'],
               road=[('Thiếu một', 'độ lệch −1'), ('Hỏi số dư', 'chỉ biết nói không'), ('Đếm số tầng', 'lẻ: có, chẵn: không'),
                     ('Bình phương', 'từ −1 sang +1'), ('Vế phải bất kỳ', 'cửa sổ rộng một bước'), ('Mọi gia đình', 'chỉ có hữu hạn')]),
}


def minus(v):
    return str(v).replace('-', '−')


def tiles(s, x, y, n, u, colour, gap=False):
    for i in range(n):
        for j in range(n):
            hole = gap and i == n - 1 and j == 0
            s.rect(x + i * u, y + j * u, u, u, '#fff' if hole else colour, ORANGE if hole else '#fff', 2.5 if hole else 1.2, opacity=1 if hole else .5)


def fields(t, num):
    s = Sheet(700, 230)
    tiles(s, 20, 60, 3, 30, BLUE)
    s.text(130, 112, '=', size=26)
    tiles(s, 150, 74, 2, 30, INK)
    tiles(s, 220, 74, 2, 30, INK)
    s.rect(290, 104, 30, 30, ORANGE, '#fff', 1)
    s.text(168, 206, t['many'], size=18, bold=True)
    tiles(s, 376, 50, 7, 15, BLUE)
    s.text(502, 112, '=', size=26)
    tiles(s, 524, 65, 5, 15, INK)
    tiles(s, 609, 65, 5, 15, INK, True)
    s.text(530, 206, t['few'], size=18, bold=True)
    return s


def remainders(t, num):
    s = Sheet(700, 290)
    s.text(20, 24, t['left'], at='start', size=15)
    for row, (n, left) in enumerate(SQUARES.items()):
        y = 40 + row * 48
        s.text(50, y + 26, f'{n}:', at='end', size=20, bold=True)
        for r in range(n):
            x = 66 + r * 46
            s.rect(x, y, 40, 38, BLUE if r in left else '#fff', INK if r in left else GREY, 1, r=4, opacity=.35 if r in left else 1)
            s.text(x + 20, y + 26, str(r), INK if r in left else GREY)
            if r == n - 1:
                s.rect(x - 3, y - 3, 46, 44, 'none', ORANGE, 4, r=6)
                if n < 13:
                    s.text(x + 56, y + 26, t['need'], ORANGE, at='start', size=15)
    return s


def board(t, num):
    s = Sheet(700, 410)
    for d, kind in BOARD.items():
        row, col = divmod(d - 1, 10)
        x, y = 70 + col * 57, 10 + row * 39
        fill = {'yes': ORANGE, 'square': PALE, 'forbidden': '#fff', 'other': BLUE}[kind]
        s.rect(x, y, 52, 34, fill, INK if kind == 'other' else GREY, 4 if kind == 'other' else 1, r=4, opacity=.55 if kind == 'yes' else .3 if kind == 'other' else 1)
        if kind == 'other':
            s.rect(x, y, 52, 34, 'none', INK, 4, r=4)
        if kind == 'forbidden':
            s.line(x + 5, y + 29, x + 47, y + 5, GREY, 1.2)
        s.text(x + 26, y + 23, str(d), GREY if kind in ('forbidden', 'square') else INK, bold=kind in ('yes', 'other'))
    return s


def rounds(t, num):
    s = Sheet(700, 340)
    for row, (d, (part, stops)) in enumerate(((29, ROUND_29), (34, ROUND_34))):
        y, k = 84 + row * 164, len(part)
        s.text(20, y + 6, str(d), at='start', size=22, bold=True)
        s.line(64, y, 690, y, INK, 1.5)
        for i in range(2 * k):
            miss = stops[i % k][2] * (-1 if k % 2 and i >= k else 1)
            x = 96 + i * 62
            up = miss > 0
            cy = y - 28 if up else y + 28
            s.dot(x, cy, ORANGE if miss == -1 else BLUE if miss == 1 else GREY, 19)
            s.text(x, cy + 6, minus(miss), '#fff', size=17, bold=True)
        cut = 96 + (k - .5) * 62
        s.line(cut, y - 60, cut, y + 60, INK, 2, dash='6 4')
        s.text(96 + (k - 1) * 31, y + 74, t['round'], size=14)
        s.text(96 + k * 62 + (k - 1) * 31, y + 74, t['again'], size=14)
    return s


def half(t, num):
    s = Sheet(700, 210)
    y = 110
    s.line(30, y, 680, y, INK, 2.5)
    for i, name in enumerate(('1', 'η', 'η² = ε', 'η³', 'η⁴ = ε²')):
        x = 70 + i * 140
        odd = i % 2
        s.line(x, y, x, y + 26 if odd else y - 26, ORANGE if odd else BLUE, 4)
        s.dot(x, y + 26 if odd else y - 26, ORANGE if odd else BLUE, 15, '−1' if odd else '+1')
        s.text(x, y + 66 if odd else y - 54, name, size=20, bold=True)
    s.text(210, y + 90, t['small'], size=14)
    s.text(350, y + 26, t['seed'], size=14)
    return s


def families(t, num):
    s = Sheet(700, 270)
    y, u = 140, 118
    def at(v):
        return 90 + log(v / WINDOW[0]) / log(STEP) * u * 1.55
    a, b = at(WINDOW[0]), at(WINDOW[1])
    s.rect(a, y - 64, b - a, 128, PALE, INK, 2, r=0, opacity=.55)
    s.text((a + b) / 2, y - 76, t['window'], bold=True)
    s.text(a, y + 84, num(WINDOW[0], 2), size=14)
    s.text(b, y + 84, num(WINDOW[1], 2), size=14)
    s.line(20, y, 685, y, INK, 2)
    for ones, colour, side in ((BLUE_ONES, BLUE, -1), (ORANGE_ONES, ORANGE, 1)):
        for p, q in ones:
            x = at(p + q * sqrt(2))
            s.dot(x, y, colour, 11)
            s.text(x, y + side * 26 + (12 if side > 0 else 0), f'({p}{t["sep"]}{q})', bold=True, size=15)
    s.dot(180, 250, BLUE, 8)
    s.text(196, 255, t['first'], at='start', size=15)
    s.dot(420, 250, ORANGE, 8)
    s.text(436, 255, t['second'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 208)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (make, title) in enumerate(zip((fields, remainders, board, rounds, half, families, road), t['titles'], strict=True), 1):
        make(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
