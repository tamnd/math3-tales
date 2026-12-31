"""The eight pictures of D1 1.4: ten nails, their handfuls and words, a counter, and three tins."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import HAND, NAILS, handfuls, word

IRON, COPPER, WOOD, RUST = '#7b828a', '#b8702e', '#8a6a48', '#9a5a3a'
TINS = ('#b8372e', BLUE, '#f4f4f0')
TEXT = {
    'en': dict(
        empty='empty', inn='in', out='out', open='open: 2 answers each', word='word:', two='nails 1, 2', new='with nail 3', first='nail 1', last='nail 4',
        road=[('A handful', 'the order is not counted'), ('Who answers?', 'each nail'), ('What answers?', 'in or out'),
              ('Multiply', '2 ten times'), ('A list', 'like a counter')],
        titles=['An open box with ten different nails side by side, with the numbers 1 to 10',
                'Eight small boxes: an empty one, three with one nail, three with two nails and one with nails 1, 2 and 3',
                'Ten nails. Under the nails 2, 5, 6 and 9 stands a 1 and under the others a 0',
                'Two rows of four handfuls. Each handful of the lower row has nail 3 in addition',
                'Sixteen columns with four boxes each. In the lowest row the boxes change at every step, in the top row only once',
                'Ten nails. Nail 1 has a 1, nail 2 has a 0 and the other eight have a question mark',
                'Ten nails above three tins. From each nail one line goes to one tin',
                'Five steps: a handful, who answers, what answers there are, multiply, make a list like a counter']),
    'vi': dict(
        empty='rỗng', inn='vào', out='ra', open='để ngỏ: mỗi đinh 2 cách', word='dãy:', two='đinh 1 và 2', new='thêm đinh 3', first='đinh 1', last='đinh 4',
        road=[('Một nắm', 'không kể thứ tự'), ('Ai trả lời?', 'từng cái đinh'), ('Trả lời thế nào?', 'vào hoặc ra'),
              ('Nhân', 'mười thừa số 2'), ('Danh sách', 'theo kiểu máy đếm')],
        titles=['Hộp mở, trong có mười cái đinh khác nhau nằm cạnh nhau, mang số từ 1 đến 10',
                'Tám ô: một ô rỗng, ba ô có một đinh, ba ô có hai đinh và một ô có các đinh 1, 2 và 3',
                'Mười cái đinh. Dưới các đinh 2, 5, 6 và 9 là số 1, dưới các đinh khác là số 0',
                'Hai hàng, mỗi hàng bốn nắm. Mỗi nắm ở hàng dưới có thêm đinh số 3',
                'Mười sáu cột, mỗi cột bốn ô. Ở hàng cuối, ô đổi màu sau mỗi bước, ở hàng đầu chỉ đổi một lần',
                'Mười cái đinh. Đinh 1 có số 1, đinh 2 có số 0, tám đinh còn lại có dấu hỏi',
                'Mười cái đinh phía trên ba cái lon. Từ mỗi đinh có một đường đi đến một lon',
                'Năm bước: một nắm, ai trả lời, trả lời thế nào, nhân, lập danh sách theo kiểu máy đếm']),
}


def nail(s, x, y, k, z=1.0):
    """Nail number k, standing on its point, with the head at the height y. No two nails are alike."""
    long = {1: 96, 7: 44, 9: 58, 10: 84}.get(k, 70) * z
    colour = {3: COPPER, 5: RUST, 8: INK}.get(k, IRON)
    w = {6: 9, 9: 8}.get(k, 5) * z
    if k == 2:
        s.path(f'M{x} {y}V{y + 26 * z}Q{x + 2 * z} {y + 46 * z} {x + 14 * z} {y + 62 * z}', stroke=colour, width=w)
    else:
        s.path(f'M{x - w / 2} {y}H{x + w / 2}V{y + long - 10 * z}L{x} {y + long}L{x - w / 2} {y + long - 10 * z}Z', fill=colour)
    if k == 4:
        s.rect(x - 8 * z, y - 8 * z, 16 * z, 12 * z, colour)
    elif k == 7:
        s.add(f'<circle cx="{x}" cy="{y - 6 * z}" r="{8 * z}" fill="none" stroke="{colour}" stroke-width="{4 * z}"/>')
    elif k == 10:
        s.dot(x, y, colour, 8 * z)
    elif k == 8:
        for i in range(4):
            s.line(x - 4 * z, y + (18 + 8 * i) * z, x + 4 * z, y + (14 + 8 * i) * z, '#fff', 1.6)
        s.rect(x - 9 * z, y - 3 * z, 18 * z, 5 * z, colour)
    else:
        s.rect(x - 10 * z, y - 3 * z, 20 * z, 5 * z, colour, r=2)
    if k == 5:
        for i in (14, 30, 42):
            s.dot(x, y + i * z, '#d98a4a', 2.6 * z)


def digit(s, x, y, words, on, w=34):
    s.rect(x - w / 2, y, w, 30, ORANGE if on else '#fff', r=4, opacity=.35 if on else 1)
    s.rect(x - w / 2, y, w, 30, stroke=ORANGE if on else GREY, width=1.6, r=4)
    s.text(x, y + 21, words, bold=True)


def box(t):
    s = Sheet(700, 200)
    s.rect(20, 14, 660, 172, WOOD, r=8)
    s.rect(32, 26, 636, 148, SAND, r=4)
    for k in range(1, NAILS + 1):
        x = 66 + (k - 1) * 63
        nail(s, x, 46, k)
        s.text(x, 166, str(k), bold=True)
    return s


def hand(s, x, y, nails, w, words=None, new=None):
    s.rect(x, y, w, 100, SAND, GREY, 1.4, r=8)
    for i, k in enumerate(sorted(nails)):
        u = x + w / 2 + (i - (len(nails) - 1) / 2) * 24
        nail(s, u, y + 16, k, .62)
        s.text(u, y + 92, str(k), size=14, bold=True, colour=ORANGE if k == new else INK)
    if not nails and words:
        s.text(x + w / 2, y + 56, words, size=15)


def eight(t):
    s = Sheet(700, 130)
    for i, h in enumerate(handfuls(3)):
        hand(s, 14 + i * 84.5, 14, h, 78, t['empty'])
    return s


def asked(t, given):
    s = Sheet(700, 210)
    for k in range(1, NAILS + 1):
        x = 100 + (k - 1) * 62
        nail(s, x, 22, k, .95)
        s.text(x, 134, str(k), size=15)
        if given is None:
            digit(s, x, 146, '1' if k in HAND else '0', k in HAND)
        else:
            digit(s, x, 146, given.get(k, '?'), given.get(k) == '1')
    if given is None:
        s.text(14, 167, t['word'], at='start', bold=True)
        s.text(379, 203, word(HAND, NAILS), bold=True, size=20)
    else:
        s.text(100, 201, t['inn'], bold=True)
        s.text(162, 201, t['out'], bold=True)
        s.text(224 + 3.5 * 62, 201, t['open'], bold=True)
    return s


def double(t):
    s = Sheet(700, 290)
    for i, h in enumerate(handfuls(2)):
        x = 150 + i * 136
        hand(s, x, 14, h, 110, t['empty'])
        s.arrow(x + 55, 118, x + 55, 170, GREY, 2)
        hand(s, x, 176, h | {3}, 110, new=3)
    s.text(16, 70, t['two'], at='start', bold=True)
    s.text(16, 232, t['new'], at='start', bold=True)
    return s


def counter(t):
    s, w = Sheet(700, 210), 35
    for k in range(16):
        digits = f'{k:04b}'
        x = 110 + k * w + (k // 8) * 6
        for i, d in enumerate(digits):
            s.rect(x, 16 + i * 34, 31, 30, ORANGE if d == '1' else '#fff', GREY, 1.3, r=3)
        s.text(x + 15.5, 176, digits, size=14)
    for i, name in ((0, t['first']), (3, t['last'])):
        s.text(98, 37 + i * 34, name, at='end', size=15, bold=True)
    return s


def tins(t):
    s = Sheet(700, 320)
    to = (0, 1, 1, 0, 2, 1, 0, 2, 1, 0)
    for k in range(1, NAILS + 1):
        x, c = 70 + (k - 1) * 62, to[k - 1]
        nail(s, x, 18, k, .8)
        s.text(x, 112, str(k), size=15, bold=True)
        n = to[:k - 1].count(c)
        s.line(x, 120, 150 + c * 200 + (n - 1.5) * 18, 224, TINS[c] if c < 2 else GREY, 2.2)
    for c in range(3):
        x = 150 + c * 200
        s.rect(x - 50, 228, 100, 74, TINS[c], INK, 2, r=5)
        s.rect(x - 54, 222, 108, 10, '#c9ced3', INK, 1.6, r=4)
        s.text(x, 274, str(to.count(c)), bold=True, size=22, colour='#fff' if c < 2 else INK)
    return s


def draw(lang, t, num):
    pictures = [box(t), eight(t), asked(t, None), double(t), counter(t), asked(t, {1: '1', 2: '0'}), tins(t)]
    road = Sheet(700, 220)
    road.road(t['road'])
    for i, s in enumerate([*pictures, road]):
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
