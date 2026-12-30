"""The pictures of N1 3.3: a wall with landings, two groups, a wall that is halved, forty landings, lookouts, the road."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import CHOSEN, PIECES, first, wide, wild

STONE = '#d9d2c3'
TEXT = {
    'en': dict(titles=['The wall with ten landings', 'The landings after each bell, two groups', 'A wall that is divided five times', 'Forty landings without a rule',
                       'A list with lookouts and a list without', 'The steps of the tale'],
               lamp='lamp', bell='bell', place='place (m)', bells='bells', kept='odd bells: to −½', other='even bells: to ½', chosen='chosen bell', whole='the whole wall', count='{} on the left', count2='{} on the right',
               yes='lookouts', no='no lookout',
               road=[('A list', 'she flies to and fro'), ('Struck out lines', 'a subsequence'), ('Two places', 'so there is no limit'),
                     ('No rule', 'only the wall is sure'), ('Halving', 'endlessly many each time'), ('A place', 'nobody can point to it')]),
    'vi': dict(titles=['Bức tường với mười chỗ đậu', 'Các chỗ đậu theo từng hồi chuông, chia hai nhóm', 'Bức tường được chia năm lần', 'Bốn mươi lần đậu không theo quy tắc',
                       'Một danh sách có chỗ canh và một danh sách không có', 'Các bước của câu chuyện'],
               lamp='cây đèn', bell='hồi', place='chỗ đậu (m)', bells='hồi chuông', kept='hồi lẻ: đến −½', other='hồi chẵn: đến ½', chosen='hồi được chọn', whole='cả bức tường', count='{} lần bên trái', count2='{} lần bên phải',
               yes='chỗ canh', no='không có chỗ canh',
               road=[('Danh sách', 'chim bay qua bay lại'), ('Gạch bớt dòng', 'được dãy con'), ('Hai chỗ', 'nên không có giới hạn'),
                     ('Không quy tắc', 'chỉ biết còn trên tường'), ('Chia đôi mãi', 'luôn được đậu vô hạn lần'), ('Có một chỗ', 'mà không ai chỉ ra được')]),
}


def gull(s, x, y, k=1, flip=1):
    """A sitting gull with its feet at (x, y)."""
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({k * flip:.2f} {k:.2f})">'
          '<path d="M-6 0 V-9 M4 0 V-9" stroke="#d2691e" stroke-width="2.5" fill="none"/>'
          '<path d="M-34 -16 Q-14 -36 10 -30 Q14 -48 26 -46 Q37 -44 34 -32 Q30 -10 2 -8 Q-16 -7 -34 -16Z" fill="#fff" stroke="#222" stroke-width="1.8"/>'
          '<path d="M-42 -17 Q-18 -33 8 -25 Q2 -13 -18 -13 Z" fill="#9aa5ad" stroke="#222" stroke-width="1.5"/>'
          '<path d="M34 -40 L47 -36 L34 -34Z" fill="#e8a33d" stroke="#222" stroke-width="1.2"/><circle cx="28" cy="-39" r="2" fill="#222"/></g>')


def lamp(s, x, y, h=80):
    s.line(x, y, x, y - h, INK, 4)
    s.add(f'<path d="M{x - 10} {y - h - 24} H{x + 10} L{x + 7} {y - h} H{x - 7}Z" fill="#f4d27a" stroke="#222" stroke-width="1.6"/>')


def wall(s, lang, t, num):
    x = lambda v: 350 + 155 * float(v)
    s.rect(x(-2), 150, 620, 60, STONE)
    for i in range(1, 8):
        s.line(x(-2 + i / 2), 180 if i % 2 else 150, x(-2 + i / 2), 210 if i % 2 else 180, '#b9b09c', 1.5)
    s.line(x(-2), 180, x(2), 180, '#b9b09c', 1.5)
    s.line(x(-2), 150, x(2), 150, INK, 2)
    lamp(s, 350, 150)
    s.text(350, 34, t['lamp'], GREY)
    gull(s, x(first(1)), 146, 1.15)
    s.line(x(-2), 240, x(2), 240, GREY)
    for v in (-2, -1, 0, 1, 2):
        s.line(x(v), 234, x(v), 246, GREY)
        s.text(x(v), 264, str(v).replace('-', '−') + ' m', GREY, size=14)
    for n in range(1, 11):
        s.dot(x(first(n)), 150, ORANGE if n % 2 else BLUE, 5.5)
        if n < 6:
            s.text(x(first(n)) - (6 if n == 5 else 0) - (9 if n == 3 else 0) + (6 if n == 2 else 0), 174, n, size=15, bold=True)
    s.text(x(first(6)) - 5, 174, '6', bold=True, size=15)


def axes(s, x0, x1, y, t, marks, bells, label):
    s.arrow(x0, y(0), x1, y(0), GREY, 1.5, head=8)
    s.line(x0, y(-1.62), x0, y(1.62), GREY)
    for v, name in marks:
        s.text(x0 - 8, y(v) + 5, name, GREY, at='end', size=14)
        s.line(x0 - 4, y(v), x0 + 4, y(v), GREY)
    s.text(x0 - 30, y(1.62) - 12, t['place'], GREY, at='start', size=14)
    if label:
        s.text(x1 + 6, y(0) + 5, bells, at='start', size=15)


def groups(s, lang, t, num):
    x, y = (lambda n: 60 + 25 * n), (lambda v: 160 - 78 * float(v))
    axes(s, 60, 580, y, t, ((1, '1'), (0, '0'), (-1, '−1')), t['bells'], True)
    s.line(60, y(.5), 575, y(.5), BLUE, 1.5, '6 5')
    s.line(60, y(-.5), 575, y(-.5), ORANGE, 1.5, '6 5')
    s.curve([(x(n), y(first(n))) for n in range(1, 21)], '#cccccc', 1.2)
    for n in range(1, 21):
        s.dot(x(n), y(first(n)), ORANGE if n % 2 else BLUE, 5.5)
    s.text(582, y(.5) + 5, '½', at='start')
    s.text(582, y(-.5) + 5, '−½', at='start')
    s.text(330, y(1.05), t['other'], BLUE, bold=True)
    s.text(330, y(-1.15), t['kept'], '#a85000', bold=True)
    for n in (1, 5, 10, 15, 20):
        s.text(x(n), y(0) + (-8 if n % 2 else 20), n, GREY, size=14)


def halving(s, lang, t, num):
    x = lambda v: 310 + 135 * float(v)
    s.text(632, 26, t['chosen'], bold=True, size=15)
    for k, (a, b) in enumerate(PIECES):
        y = 48 + 44 * k
        s.line(x(-2), y, x(2), y, '#c9c9c9', 2)
        s.rect(x(a), y - 9, x(b) - x(a), 18, ORANGE, opacity=.55, r=2)
        for n in range(1, 41):
            s.line(x(first(n)), y - 7, x(first(n)), y + 7, GREY, 1)
        if k:
            s.dot(x(first(CHOSEN[k - 1])), y, INK, 5)
            s.text(632, y + 6, CHOSEN[k - 1], bold=True)
        else:
            s.text(632, y + 5, t['whole'], GREY, size=14)
    s.line(x(-.5), 30, x(-.5), 292, INK, 1.5, '5 5')
    s.text(x(-.5), 312, '−½', bold=True)
    for v in (-2, 0, 2):
        s.text(x(v), 312, str(v).replace('-', '−'), GREY, size=14)
    s.line(x(0), 280, x(0), 292, GREY)


def forty(s, lang, t, num):
    x = lambda v: 350 + 155 * float(v)
    row = [wild(n) for n in range(1, 41)]
    s.rect(x(-2), 90, 620, 44, STONE)
    s.line(x(-2), 90, x(2), 90, INK, 2)
    lamp(s, 350, 90, 40)
    s.line(350, 90, 350, 160, INK, 2, '6 5')
    for v in row:
        s.line(x(v), 94, x(v), 128, BLUE if v < 0 else ORANGE, 1.6)
    left = sum(v < 0 for v in row)
    s.text(x(-1), 165, t['count'].format(left), BLUE, bold=True)
    s.text(x(1), 165, t['count2'].format(40 - left), '#a85000', bold=True)
    gull(s, x(row[-1]), 88, 1)


def look(s, lang, t, num):
    for j, (f, name) in enumerate(((first, 'yes'), (wide, 'no'))):
        x0 = 50 + 340 * j
        x, y = (lambda n: x0 + 22 * n), (lambda v: 160 - 72 * float(v))
        axes(s, x0, x0 + 292, y, t, ((1, '1'), (0, '0'), (-1, '−1')), '', False)
        s.curve([(x(n), y(f(n))) for n in range(1, 13)], '#cccccc', 1.2)
        chosen = [(x(n), y(f(n))) for n in range(2, 13, 2)]
        for a, b in chosen:
            if j == 0:
                s.line(a, b, x0 + 285, b, ORANGE, 1, '3 4')
        if j:
            s.curve(chosen, ORANGE, 2)
        for n in range(1, 13):
            s.dot(x(n), y(f(n)), BLUE if n % 2 else ORANGE, 5.5)
        s.text(x0 + 160, 28, t[name], bold=True)
        for n in (2, 6, 12):
            s.text(x(n), y(0) + 20, n, GREY, size=14)
        s.text(x0 + 292, 294, t['bells'], GREY, at='end', size=14)


def draw(lang, t, num):
    for i, (picture, h) in enumerate(((wall, 280), (groups, 310), (halving, 325), (forty, 185), (look, 303), (lambda s, *_: s.road(t['road']), 215))):
        s = Sheet(700, h)
        picture(s, lang, t, num)
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
