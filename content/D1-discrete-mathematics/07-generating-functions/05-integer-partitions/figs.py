"""The seven pictures of D1 7.5, drawn from the lists of payments in sums.py."""
import sys
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import DIFFERENT, ODD, ROWS, START, melt, payments, turn

sys.path.append(str(Path(__file__).parents[1]))
from washing import washing

GREEN, GOLD, RED = '#398d76', '#e9c65a', '#c4573f'
TEXT = {
    'en': dict(
        ones='coin 1', twos='coin 2', both='coins 1, 2', few='at most two coins', low='only ones and twos',
        odd='only odd coins', once='no coin twice', top='above', bottom='below', melt='melt', saw='saw',
        road=[('A payment', 'the order does not count'), ('One line per coin', '1/(1 − x³) for the 3'), ('Fill the table', 'one addition each'),
              ('The tray', 'rows become columns'), ('The brackets', 'even ones cancel'), ('The oven', 'who belongs to whom')],
        titles=['Eleven rows of coins with the sum 6, from one coin 6 to six coins 1',
                'Three lines: 1, 1, 1, 1, 1, 1, 1; then 1, 0, 1, 0, 1, 0, 1; and their product 1, 1, 2, 2, 3, 3, 4',
                'Four trays of buttons with one or two rows, and below them the same trays with the rows as columns',
                'Two lists of four payments of 6. Only odd coins: 5+1, 3+3, 3+1+1+1, six ones. No coin twice: 6, 5+1, 4+2, 3+2+1',
                'Brackets with 2, 4, 6, 8, 10, 12 above a line and with 1 to 6 below it. The brackets with 2, 4 and 6 are crossed out',
                'The coins 5, 3, 3, 1, 1, 1, 1 melt into 6, 5, 4',
                'Six steps: a payment, one line per coin, fill the table, the tray, the brackets, the oven']),
    'vi': dict(
        ones='đồng 1', twos='đồng 2', both='đồng 1, 2', few='nhiều nhất hai đồng', low='chỉ có đồng 1 và đồng 2',
        odd='chỉ xu lẻ', once='không xu nào lặp', top='trên', bottom='dưới', melt='nấu', saw='cưa',
        road=[('Một cách trả', 'không kể thứ tự'), ('Mỗi loại xu một dây', '1/(1 − x³) cho đồng 3'), ('Điền bảng', 'mỗi thẻ một phép cộng'),
              ('Cái khay', 'hàng thành cột'), ('Các dấu ngoặc', 'gạch hết số chẵn'), ('Cái lò', 'ai ghép với ai')],
        titles=['Mười một hàng xu có tổng 6, từ một đồng 6 đến sáu đồng 1',
                'Ba sợi dây: 1, 1, 1, 1, 1, 1, 1; rồi 1, 0, 1, 0, 1, 0, 1; và tích của chúng 1, 1, 2, 2, 3, 3, 4',
                'Bốn khay khuy áo có một hoặc hai hàng, bên dưới là các khay ấy với hàng đổi thành cột',
                'Hai danh sách, mỗi bên bốn cách trả 6 xu. Chỉ xu lẻ: 5+1, 3+3, 3+1+1+1, sáu đồng 1. Không xu nào lặp: 6, 5+1, 4+2, 3+2+1',
                'Các dấu ngoặc với 2, 4, 6, 8, 10, 12 trên một vạch và với 1 đến 6 dưới vạch. Các dấu ngoặc với 2, 4 và 6 bị gạch',
                'Các đồng 5, 3, 3, 1, 1, 1, 1 nấu chảy thành 6, 5, 4',
                'Sáu bước: một cách trả, mỗi loại xu một dây, điền bảng, cái khay, các dấu ngoặc, cái lò']),
}


def coin(s, x, y, value, hot=False, r=None):
    r = r or 11 + 1.5 * value
    fill = ORANGE if hot else GOLD
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" fill-opacity="{.55 if hot else .8}" stroke="{INK}" stroke-width="1.3"/>')
    s.text(x, y + 5, value, size=15, bold=True)
    return r


def heap(s, x, y, coins, gap=5, hot=()):
    """Coins in a row that starts at x."""
    for c in coins:
        r = 11 + 1.5 * c
        coin(s, x + r, y, c, c in hot)
        x += 2 * r + gap
    return x


def eleven(t, num):
    s = Sheet(700, 270)
    spots = [(0, 0), (0, 1), (0, 2), (0, 3), (1, 0), (1, 1), (1, 2), (1, 3), (2, 0), (2, 1), (2, 2)]
    for (column, row), p in zip(spots, payments(6), strict=True):
        x, y = 22 + column * 222, 36 + row * 62
        s.rect(x, y - 25, 212, 52, SAND, None, 0, 6)
        heap(s, x + 12, y, p)
    return s


def lines(t, num):
    s = Sheet(700, 330)
    ones, twos = [1] * 7, [1, 0] * 3 + [1]
    washing(s, 180, 46, ones, 66, name=t['ones'])
    s.text(645, 96, '×', size=22, bold=True)
    washing(s, 180, 142, twos, 66, name=t['twos'], colour=ORANGE, hot=(0, 2, 4, 6))
    s.line(80, 206, 640, 206, GREY, 1.2)
    washing(s, 180, 252, ROWS[1], 66, name=t['both'], colour=GREEN, hot=(6,))
    return s


def tray(s, x, y, coins, colour, u=22):
    """The rows of buttons with their left upper corner at x, y."""
    for i, c in enumerate(coins):
        for j in range(c):
            cx, cy = x + u * (j + .5), y + u * (i + .5)
            s.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="8.5" fill="{colour}" fill-opacity=".75" stroke="{INK}" stroke-width="1.1"/>')
            for d in (-2.4, 2.4):
                s.add(f'<circle cx="{cx + d:.1f}" cy="{cy:.1f}" r="1.2" fill="{INK}"/>')


def trays(t, num):
    s = Sheet(700, 340)
    s.text(350, 24, t['few'], bold=True, size=15)
    s.text(350, 158, t['low'], bold=True, size=15)
    for k, p in enumerate(q for q in payments(6) if len(q) <= 2):
        x = 20 + k * 170
        s.rect(x, 34, 150, 74, SAND, INK, 1.2, 6)
        tray(s, x + 9, 48, p, BLUE)
        s.text(x + 75, 130, ' + '.join(map(str, p)), size=15)
        q = turn(p)
        s.rect(x + 40, 168, 70, 142, SAND, INK, 1.2, 6)
        tray(s, x + 53, 174, q, GREEN)
        s.text(x + 75, 330, ' + '.join(map(str, q)), size=14)
    return s


def notes(t, num):
    s = Sheet(700, 290)
    for x, group, words in ((20, ODD[6], t['odd']), (365, DIFFERENT[6], t['once'])):
        s.text(x + 157, 26, words, bold=True)
        for k, p in enumerate(group):
            y = 62 + k * 60
            s.rect(x, y - 24, 315, 50, SAND, None, 0, 6)
            heap(s, x + 14, y, p)
    return s


def brackets(t, num):
    s = Sheet(700, 190)
    sup = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')
    s.text(64, 62, t['top'], at='end', size=15, italic=True)
    s.text(64, 144, t['bottom'], at='end', size=15, italic=True)
    s.line(78, 96, 680, 96, INK, 2)
    for y, numbers, colour in ((36, [2, 4, 6, 8, 10, 12], BLUE), (118, [1, 2, 3, 4, 5, 6], ORANGE)):
        for k, n in enumerate(numbers):
            x = 84 + k * 100
            gone = n in (2, 4, 6)
            words = '1 − x' + ('' if n == 1 else str(n).translate(sup))
            s.cell(x, y, 92, 38, words, colour, .1 if gone else .3, INK, not gone)
            if gone:
                s.line(x + 6, y + 34, x + 86, y + 4, RED, 1.8)
    return s


def oven(t, num):
    s = Sheet(700, 330)
    y1, y2, y3 = 48, 160, 276
    x5, x3, x1 = 70, (196, 266), (410, 470, 530, 590)
    s.rect(20, 14, 640, 68, SAND, None, 0, 8)
    s.rect(20, 238, 640, 76, SAND, None, 0, 8)
    coin(s, x5, y1, 5)
    for x in x3:
        coin(s, x, y1, 3)
        s.arrow(x, y1 + 20, 231 + (6 if x > 231 else -6), y3 - 26, GREY, 1.8, head=9)
    for x in x1:
        coin(s, x, y1, 1)
    s.arrow(x5, y1 + 24, x5, y3 - 25, GREY, 1.8, '5 5', 9)
    for a, b, x in ((410, 470, 440), (530, 590, 560)):
        s.arrow(a, y1 + 16, x - 5, y2 - 18, GREY, 1.8, head=9)
        s.arrow(b, y1 + 16, x + 5, y2 - 18, GREY, 1.8, head=9)
        coin(s, x, y2, 2, True)
        s.arrow(x, y2 + 17, 500 + (6 if x > 500 else -6), y3 - 23, GREY, 1.8, head=9)
    six, five, four = melt(START)
    coin(s, x5, y3, five)
    coin(s, 231, y3, six, True)
    coin(s, 500, y3, four, True)
    s.arrow(672, 90, 672, 232, INK, 2)
    s.text(664, 150, t['melt'], at='end', size=15, bold=True)
    s.arrow(330, 232, 330, 90, INK, 2)
    s.text(338, 166, t['saw'], at='start', size=15, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (eleven, lines, trays, notes, brackets, oven, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
