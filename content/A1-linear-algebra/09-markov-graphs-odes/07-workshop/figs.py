"""The six pictures of the workshop of A1 9, drawn from the beans, the houses and the lamp in sums.py."""
from math import cos, exp, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BEANS, CLOSER, LAMP, evening, expected, houses

GREEN, RED, BEAN = '#398d76', '#c8372d', '#fffdf5'
SQUARES = (BLUE, ORANGE, GREEN)
TEXT = {
    'en': dict(
        rounds=['at the start', 'after 1 round', 'after 3 rounds', 'after 8 rounds'], saucer='saucer', beans='beans', round='round', expects='what P expects',
        real='one evening', squares=['Clock', 'Fountain', 'Book'], coins=['stays: ½', 'stays: ½', 'stays: ½'], half='one half', house='house',
        heat=['at the start', 'after 4 rounds', 'after 20 rounds'], degrees='degrees', pipe='the new pipe?',
        place='place', seconds='seconds', cosine='place', partner='the partner number', a='a = −0.15', b='b = 1.5', band='1/20',
        tower='tower', stick='stick', shadow='shadow',
        titles=['Four rows with three saucers. At first sixty beans lie in the first saucer, after eight rounds there are twenty in each. One bean is red',
                'Twelve rounds of the first saucer. A line falls from 60 to 15 and settles at 20, and dots jump about near it',
                'Three boxes in a ring, for Clock, Fountain and Book, each filled to a third. A red line on the middle box stands at one half',
                'Three rows of five houses. First only the first is hot, then the heat goes down from house to house, then all are near 20 degrees',
                'On the left a swing that grows smaller in twenty seconds, on the right a spiral that runs in to the middle',
                'A tall tower and a small upright stick on level ground, each with its shadow, and a small square at the foot of each']),
    'vi': dict(
        rounds=['lúc đầu', 'sau 1 lượt', 'sau 3 lượt', 'sau 8 lượt'], saucer='đĩa', beans='số hạt', round='lượt', expects='P dự đoán',
        real='một buổi tối', squares=['Đồng Hồ', 'Đài Phun Nước', 'Sách'], coins=['ở lại: ½', 'ở lại: ½', 'ở lại: ½'], half='một nửa', house='nhà',
        heat=['lúc đầu', 'sau 4 lượt', 'sau 20 lượt'], degrees='độ', pipe='ống mới?',
        place='vị trí', seconds='giây', cosine='vị trí', partner='số đi kèm', a='a = −0,15', b='b = 1,5', band='1/20',
        tower='tháp', stick='gậy', shadow='bóng',
        titles=['Bốn hàng, mỗi hàng ba chiếc đĩa. Lúc đầu sáu mươi hạt nằm cả ở đĩa thứ nhất, sau tám lượt mỗi đĩa hai mươi hạt. Một hạt màu đỏ',
                'Mười hai lượt của đĩa thứ nhất. Đường liền xuống từ 60 đến 15 rồi yên ở 20, các chấm nhảy quanh nó',
                'Ba chiếc hộp nối thành vòng: Đồng Hồ, Đài Phun Nước, Sách, hộp nào cũng đầy một phần ba. Trên hộp giữa có vạch đỏ ở mức một nửa',
                'Ba hàng, mỗi hàng năm ngôi nhà. Đầu tiên chỉ nhà thứ nhất nóng, sau đó độ nóng giảm dần theo từng nhà, cuối cùng nhà nào cũng gần 20 độ',
                'Bên trái là dao động nhỏ dần trong hai mươi giây, bên phải là đường xoắn ốc đi vào giữa',
                'Ngọn tháp cao và cái gậy nhỏ cắm thẳng trên đất phẳng, mỗi thứ có một chiếc bóng, dưới chân có ô vuông nhỏ']),
}


def saucers(t, num):
    s, night = Sheet(700, 520), evening(8)
    for k in range(3):
        s.text(252 + 176 * k, 24, f"{t['saucer']} {k + 1}", size=16, bold=True)
    for r, k in enumerate((0, 1, 3, 8)):
        heap, red = night[k]
        y = 88 + 120 * r
        s.text(24, y + 6, t['rounds'][r], at='start', size=16)
        for j in range(3):
            x = 252 + 176 * j
            s.ring(x, y, 72, 40, GREY, 2, dash='')
            s.ring(x, y, 60, 31, PALE, 1.5, dash='')
            n, spots = heap[j], []
            for ry, m in ((0, 11), (-8, 10), (8, 10), (-16, 9), (16, 9), (-24, 6), (24, 6)):
                spots += [(x + (i - (m - 1) / 2) * 9.6, y + ry) for i in range(m)]
            spots.sort(key=lambda p: (p[0] - x) ** 2 + 3.2 * (p[1] - y) ** 2)
            for i, (px, py) in enumerate(spots[:n]):
                mine = red == j and i == n // 3
                s.add(f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="4.4" ry="3.3" fill="{RED if mine else BEAN}" stroke="{INK}" stroke-width="1"/>')
            assert len(spots) > BEANS
            s.text(x + 80, y + 38, n, size=17, bold=True, at='middle')
    return s


def first(t, num):
    s = Sheet(700, 330)
    x0, y0, w, h = 70, 272, 44, 3.7
    for v in range(0, 61, 10):
        s.line(x0, y0 - v * h, x0 + 12 * w, y0 - v * h, INK if v == 0 else PALE, 1.5 if v == 0 else 1)
        s.text(x0 - 10, y0 - v * h + 5, v, at='end', size=14)
    s.line(x0, y0 - 20 * h, x0 + 12 * w, y0 - 20 * h, GREY, 2, '6 5')
    s.line(x0, y0, x0, y0 - 60 * h, INK, 1.5)
    for k in range(13):
        s.text(x0 + k * w, y0 + 20, k, size=14)
    s.text(x0 + 6 * w, y0 + 44, t['round'], size=15)
    s.text(x0, 28, t['beans'], size=15)
    line, dots = expected(12), evening(12)
    s.curve([(x0 + k * w, y0 - float(v[0]) * h) for k, v in enumerate(line)], BLUE, 3)
    for k, (heap, _) in enumerate(dots):
        s.dot(x0 + k * w, y0 - heap[0] * h, ORANGE, 6)
    s.line(360, 62, 396, 62, BLUE, 3)
    s.text(406, 67, t['expects'], BLUE, 'start', 15)
    s.dot(378, 92, ORANGE, 6)
    s.text(406, 97, t['real'], ORANGE, 'start', 15)
    return s


def icon(s, k, x, y):
    if k == 0:
        s.rect(x - 11, y - 12, 22, 38, '#c9b48f', INK, 1.5)
        s.poly([(x - 15, y - 12), (x, y - 30), (x + 15, y - 12)], '#8d5a43', INK, 1.5)
        s.add(f'<circle cx="{x}" cy="{y - 1}" r="7" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
        s.line(x, y - 1, x, y - 6, width=1.5)
        s.line(x, y - 1, x + 4, y + 1, width=1.5)
    elif k == 1:
        for d in (-22, -11, 11, 22):
            s.path(f'M{x} {y + 10}C{x} {y - 26} {x + d} {y - 26} {x + d} {y + 10}', stroke='#5b9bd1', width=2)
        s.path(f'M{x - 28} {y + 8}H{x + 28}Q{x + 24} {y + 24} {x + 10} {y + 24}H{x - 10}Q{x - 24} {y + 24} {x - 28} {y + 8}z', '#d9d6cf', INK, 1.5)
    else:
        for i, (c, h) in enumerate((('#9670b5', 38), ('#d9730d', 32), ('#2a6fbb', 42), ('#b58b45', 30), ('#398d76', 36))):
            s.rect(x - 26 + i * 10.5, y + 22 - h, 9.5, h, c, INK, 1)


def boxes(t, num):
    s = Sheet(700, 372)
    top, tall, wide = 96, 180, 120
    for k in range(3):
        x = 60 + 220 * k
        s.text(x + wide / 2, 24, t['squares'][k], size=16, bold=True)
        icon(s, k, x + wide / 2, 62)
        s.rect(x, top, wide, tall, '#fff')
        s.rect(x, top + tall * 2 / 3, wide, tall / 3, SQUARES[k], opacity=.45)
        s.rect(x, top, wide, tall, stroke=INK, width=2, r=4)
        s.text(x + wide / 2, top + tall - 24, num(100 / 3, 1) + ' %', size=17, bold=True)
        s.text(x + wide / 2, top + tall + 24, t['coins'][k], size=16)
        if k < 2:
            s.arrow(x + wide + 12, top + 130, x + 208, top + 130, INK, 3, head=14)
    s.line(272, top + tall / 2, 408, top + tall / 2, RED, 3.5, '7 5')
    s.text(416, top + tall / 2 + 5, t['half'], RED, 'start', 15)
    s.path(f'M560 {top + tall + 36}C560 {top + tall + 84} 120 {top + tall + 84} 120 {top + tall + 50}', stroke=INK, width=3)
    s.arrow(120, top + tall + 51, 120, top + tall + 34, INK, 3, head=14)
    return s


def street(t, num):
    s, days = Sheet(700, 560), houses(20)
    for r, k in enumerate((0, 4, 20)):
        y, x0, w, h = 190 + 165 * r, 170, 104, 1.1
        s.text(20, y - 40, t['heat'][r], at='start', size=16, bold=True)
        for a in range(4):
            s.line(x0 + a * w + 66, y - 8, x0 + (a + 1) * w, y - 8, INK, 4)
        for i in range(5):
            v, x = float(days[k][i]), x0 + i * w
            s.rect(x, y - 110, 66, 110, '#fff')
            s.rect(x, y - v * h, 66, v * h, ORANGE, opacity=.55)
            s.rect(x, y - 110, 66, 110, stroke=INK, width=1.8)
            s.poly([(x - 6, y - 110), (x + 33, y - 134), (x + 72, y - 110)], SAND, INK, 1.8)
            s.text(x + 33, y - 88 if v < 60 else y - 60, num(v, 1), size=16, bold=True)
        s.line(x0 - 14, y - 20 * h, x0 + 5 * w - 24, y - 20 * h, BLUE, 2, '6 5')
        s.text(x0 - 18, y - 20 * h + 5, 20, BLUE, 'end', 14)
    a, b = (170 + 33 + 104 * k for k in CLOSER)
    s.path(f'M{a} {190 - 134}C{a} 18 {b} 18 {b} {190 - 134}', stroke=GREY, width=3.5, extra='stroke-dasharray="2 8" stroke-linecap="round"')
    s.text((a + b) / 2, 18, t['pipe'], GREY, size=15)
    for i in range(5):
        s.text(170 + 104 * i + 33, 544, f"{t['house']} {i + 1}", size=15)
    return s


def swing(t, num):
    s, (a, b) = Sheet(700, 330), LAMP
    x0, y0, w, h = 56, 165, 17, 110
    s.rect(x0 + 10 * w, y0 - h / 20, 10 * w, h / 10, GREY, opacity=.4)
    s.line(x0, y0, x0 + 20 * w, y0, GREY, 1.5)
    s.line(x0, y0 - h - 12, x0, y0 + h + 12, GREY, 1.5)
    for v in (-1, 1):
        s.text(x0 - 10, y0 - v * h + 5, num(v), at='end', size=14)
    s.line(x0 + 10 * w, y0 - h, x0 + 10 * w, y0 + h, PALE, 1.5)
    for m in (10, 20):
        s.text(x0 + m * w, y0 + h + 30, m, size=14)
    s.text(x0 + 5 * w, y0 + h + 30, t['seconds'], size=14)
    s.text(x0 + 6, 32, t['place'], at='start', size=15)
    s.text(x0 + 20 * w + 6, y0 + 5, t['band'], GREY, 'start', 14)
    s.curve([(x0 + m * w / 8, y0 - h * exp(a * m / 8) * cos(b * m / 8)) for m in range(161)], BLUE, 3)
    s.text(x0 + 10 * w + 14, 60, t['a'], at='start', size=16, bold=True)
    s.text(x0 + 10 * w + 14, 84, t['b'], at='start', size=16, bold=True)
    X = 570
    s.line(X - 118, y0, X + 118, y0, GREY, 1.5)
    s.line(X, y0 - 118, X, y0 + 118, GREY, 1.5)
    s.text(X + 118, y0 + 22, t['cosine'], at='end', size=14)
    s.text(X, y0 - 126, t['partner'], size=14)
    s.curve([(X + h * exp(a * m / 16) * cos(b * m / 16), y0 - h * exp(a * m / 16) * sin(b * m / 16)) for m in range(321)], ORANGE, 2.5)
    s.dot(X + h, y0, ORANGE, 6)
    return s


def tower(t, num):
    s, y = Sheet(700, 320), 262
    s.rect(0, y, 700, 58, '#dfe8d2')
    s.dot(36, 34, '#f2b632', 24)
    s.path(f'M90 {y}l8 -150h54l8 150z', '#d8cfbd', INK, 2)
    for x in (94, 110, 126, 142):
        s.rect(x, y - 164, 11, 15, '#d8cfbd', INK, 1.8)
    s.rect(118, y - 112, 14, 24, '#5d5850')
    s.poly([(161, y), (420, y), (420, y + 9), (161, y + 9)], '#6d7462')
    s.line(154, y - 160, 420, y, ORANGE, 1.8, '7 6')
    s.line(540, y, 540, y - 48, '#7a5230', 6)
    s.poly([(543, y), (620, y), (620, y + 6), (543, y + 6)], '#6d7462')
    s.line(540, y - 48, 620, y, ORANGE, 1.8, '7 6')
    for x, q in ((160, 18), (543, 13)):
        s.path(f'M{x} {y - q}h{q}v{q}', stroke=RED, width=2.2)
    s.text(78, y - 60, t['tower'], at='end', size=16)
    s.text(528, y - 22, t['stick'], at='end', size=16)
    s.text(290, y + 32, t['shadow'], size=16)
    s.text(581, y + 32, t['shadow'], size=16)
    return s


def draw(lang, t, num):
    for i, make in enumerate((saucers, first, boxes, street, swing, tower)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
