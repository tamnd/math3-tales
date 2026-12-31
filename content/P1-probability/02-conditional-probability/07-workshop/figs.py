"""The pictures of the workshop of P1 Chapter 2: a witness to be measured, two rows of coins, thirty rounds with cups, and eight rows that become four numbers."""
from itertools import product

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import INVENTED, thrown

GOLD, SKY, TAIL = '#f0c02a', '#7fa3e0', '#767676'
TEXT = {
    'en': dict(
        yellow='10 yellow', blue='90 blue', nine='he calls nine of ten yellow', ask='and how many of ten here?', half='one half', called='yellow, given his word:',
        hosts=['The host knows it', 'The host does not know it'], win='changing wins', lose='changing loses', seen='raisin appears', h='H', t='T', upper='upper row', lower='lower row', key='H: heads, T: tails', heads='{} heads', head='1 head',
        titles=['A rectangle for 100 cabs, a narrow yellow part and a wide blue part. In the blue part there is a question mark', 'Two rows of 50 coins each, written in two lines of 25',
                'Two strips of 30 rounds. With the host who knows it: 20 and 10. With the other: 10, 10, and 10 rounds that do not count', 'Eight rows of three throws, sorted under the numbers 0, 1, 2 and 3 of heads, with the chances 1/8, 3/8, 3/8 and 1/8']),
    'vi': dict(
        yellow='10 xe vàng', blue='90 xe xanh', nine='mười xe, người ấy gọi đúng chín', ask='còn ở đây, mười xe gọi nhầm mấy?', half='một nửa', called='khả năng xe vàng khi nghe nói "vàng":',
        hosts=['Người dẫn trò biết chỗ', 'Người dẫn trò không biết'], win='đổi thì được', lose='đổi thì hỏng', seen='hạt nho lộ ra', h='N', t='S', upper='dãy trên', lower='dãy dưới', key='N: ngửa, S: sấp', heads='{} lần ngửa', head='1 lần ngửa',
        titles=['Một hình chữ nhật cho 100 chiếc taxi, phần vàng hẹp và phần xanh rộng. Trong phần xanh có một dấu hỏi', 'Hai dãy, mỗi dãy 50 đồng xu, viết thành hai dòng 25 đồng',
                'Hai dải, mỗi dải 30 lượt. Với người dẫn trò biết chỗ: 20 và 10. Với người kia: 10, 10 và 10 lượt không tính', 'Tám dãy của ba lần tung, xếp dưới các số lần ngửa 0, 1, 2 và 3, với các xác suất 1/8, 3/8, 3/8 và 1/8']),
}


def witness(t, num):
    s = Sheet(700, 316)
    x0, w, y0, h = 30, 640, 44, 160
    s.rect(x0, y0, w / 10, h, '#fbf0cf', INK, 1.4)
    s.rect(x0 + w / 10, y0, w * .9, h, '#dfe8f6', INK, 1.4)
    s.rect(x0, y0 + h / 10, w / 10, .9 * h, GOLD, INK, 1.4)
    s.text(x0, 30, t['yellow'], at='start', bold=True)
    s.text(x0 + w, 30, t['blue'], BLUE, 'end', bold=True)
    s.text(x0 + 104, y0 + 40, t['nine'], at='start', size=15)
    s.arrow(x0 + 98, y0 + 35, x0 + 68, y0 + 35, INK, 1.8, head=8)
    s.text(x0 + w * .55, y0 + 122, '?', BLUE, size=48, bold=True)
    s.text(x0 + w * .55, y0 + 76, t['ask'], BLUE, size=15)
    s.text(x0, 232, t['called'], at='start', size=15)
    s.rect(x0, 242, w, 34, 'white', INK, 1.4)
    s.text(x0 + w / 4, 266, '?', size=22, bold=True)
    s.line(x0 + w / 2, 236, x0 + w / 2, 284, INK, 2, '6 4')
    s.text(x0 + w / 2, 304, t['half'], size=15)
    return s


def cups(t, num):
    s = Sheet(700, 230)
    x0, u = 30, 21.3
    for i, parts in enumerate((((20, 'win'), (10, 'lose')), ((10, 'win'), (10, 'lose'), (10, 'seen')))):
        y, x = 48 + 100 * i, x0
        s.text(x0, y - 14, t['hosts'][i], at='start', bold=True)
        for n, what in parts:
            colour = {'win': ORANGE, 'lose': SAND, 'seen': 'white'}[what]
            s.rect(x, y, u * n, 40, colour, INK, 1.4)
            for k in range(1, n):
                s.line(x + u * k, y, x + u * k, y + 6, GREY, 1)
            s.text(x + u * n / 2, y + 28, n, 'white' if what == 'win' else INK, bold=True)
            s.text(x + u * n / 2, y + 60, t[what], size=15)
            x += u * n
    return s


def coins(t, num):
    s = Sheet(700, 306)
    for i, (row, name) in enumerate(((INVENTED, 'upper'), (thrown(), 'lower'))):
        y = 28 + 134 * i
        s.text(28, y, t[name], at='start', bold=True)
        for k, side in enumerate(row):
            s.dot(40 + 25.8 * (k % 25), y + 28 + 34 * (k // 25), BLUE if side == 'H' else TAIL, 11.5, t['h' if side == 'H' else 't'])
    s.line(28, 140, 672, 140, PALE, 2)
    s.text(28, 292, t['key'], at='start', size=15)
    return s


def numbers(t, num):
    s = Sheet(700, 290)
    for k in range(4):
        x = 100 + 168 * k
        rows = [r for r in product('HT', repeat=3) if r.count('H') == k]
        for i, row in enumerate(rows):
            for j, side in enumerate(row):
                s.dot(x - 32 + 32 * j, 130 - 38 * i, BLUE if side == 'H' else TAIL, 14, t['h' if side == 'H' else 't'])
        s.arrow(x, 154, x, 184, INK, 2)
        s.rect(x - 66, 192, 132, 62, SAND, GREY, 1.4, 8)
        s.text(x, 216, t['head'] if k == 1 else t['heads'].format(k), size=15)
        s.text(x, 242, f'{len(rows)}/8', bold=True, size=18)
    s.text(28, 280, t['key'], at='start', size=14)
    return s


def draw(lang, t, num):
    for n, (f, title) in enumerate(zip((witness, coins, cups, numbers), t['titles'], strict=True), 1):
        f(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
