"""The pictures of N1 3.4: a fork on two pairs, the tail of lock eight, lock nine, half and half, the cloth, the road."""
import os
import sys
from math import sqrt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import creep, swing

STONE = '#d9d2c3'
BRASS = '#c79a3b'
TEXT = {
    'en': dict(titles=['A fork of ten centimetres on two pairs of marks', 'Thirty marks of lock eight and the band from bell 10 on', 'Lock nine with the rises from 5 to 10 to 20 to 40',
                       'A mark near L and the other marks near to it', 'Fractions that press together, in three enlargements', 'The steps of the tale'],
               pair='mark {} and mark {}', yes='The fork fits.', no='The fork does not fit.', height='height (m)', bells='bells', band='the band is 1/11 m wide', from10='bell 10',
               one='one late mark', other='any other late mark', five='less than 5 cm', ten='together less than 10 cm', gap='not a fraction',
               zoom=['the wall', 'about seven times larger', 'about 120 000 times larger'],
               road=[('A fork', 'it asks for no goal'), ('Any two late marks', 'a Cauchy sequence'), ('Lock nine', 'small steps are too little'),
                     ('The gull on a wall', 'near a place for ever'), ('Half and half', 'so all marks go there'), ('Before the end', 'how much can still come')]),
    'vi': dict(titles=['Nĩa mười xentimét áp vào hai cặp vạch', 'Ba mươi vạch của âu thứ tám và dải từ hồi 10 trở đi', 'Âu thứ chín, nước dâng từ hồi 5 đến 10, đến 20, đến 40',
                       'Một vạch gần L và các vạch khác gần vạch ấy', 'Các phân số xúm lại gần nhau, phóng to ba mức', 'Các bước của câu chuyện'],
               pair='vạch {} và vạch {}', yes='Nĩa vừa.', no='Nĩa không vừa.', height='độ cao (m)', bells='hồi chuông', band='dải rộng 1/11 m', from10='hồi 10',
               one='một vạch về sau', other='vạch về sau bất kỳ khác', five='chưa tới 5 cm', ten='cộng lại chưa tới 10 cm', gap='không phải phân số',
               zoom=['bức tường', 'phóng to khoảng bảy lần', 'phóng to khoảng 120 000 lần'],
               road=[('Cái nĩa', 'không hỏi đích ở đâu'), ('Hai vạch bất kỳ', 'dãy Cauchy'), ('Âu thứ chín', 'bước nhỏ chưa đủ'),
                     ('Hải âu, bức tường', 'quay lại gần mãi'), ('Một nửa, một nửa', 'nên mọi vạch về đó'), ('Khi chưa xong', 'còn thêm được bao nhiêu')]),
}


def fork(s, x, y, wide):
    """A fork that points to the left. Its prongs are at the heights y - wide/2 and y + wide/2, with the space between them."""
    top, low = y - wide / 2, y + wide / 2
    s.add(f'<path d="M{x} {top - 7} H{x + 84} Q{x + 104} {top - 7} {x + 104} {y - 6} H{x + 190} V{y + 6} H{x + 104} '
          f'Q{x + 104} {low + 7} {x + 84} {low + 7} H{x} V{low} H{x + 72} Q{x + 88} {low} {x + 88} {y} Q{x + 88} {top} {x + 72} {top} H{x}Z" '
          f'fill="{BRASS}" stroke="#222" stroke-width="1.6"/>')


def pairs(s, lang, t, num):
    unit = 520
    for j, (m, n) in enumerate(((10, 11), (3, 4))):
        x0 = 14 + 342 * j
        y = lambda v: 250 - (float(v) - .5) * unit
        s.rect(x0, 50, 92, 210, STONE)
        for h in (.5, .6, .7, .8):
            s.line(x0, y(h), x0 + 8, y(h), GREY)
            s.text(x0 + 13, y(h) + 5, num(h, 1), GREY, at='start', size=14)
        middle = (float(swing(m)) + float(swing(n))) / 2
        fork(s, x0 + 76, y(middle), .1 * unit)
        for k in (m, n):
            s.line(x0 + 44, y(swing(k)), x0 + 108, y(swing(k)), BLUE, 5)
        s.text(x0 + 130, 28, t['pair'].format(m, n), bold=True)
        s.text(x0 + 205, 246, t['no' if j else 'yes'], bold=True)
        s.size(x0 + 278, y(middle) - .05 * unit, x0 + 278, y(middle) + .05 * unit, '10 cm', gap=8)


def tail(s, lang, t, num):
    x, y = (lambda n: 56 + 17 * n), (lambda v: 280 - (float(v) - .45) * 430)
    s.rect(x(10) - 8, y(swing(11)), x(31) - x(10) + 8, y(swing(10)) - y(swing(11)), ORANGE, opacity=.3)
    s.arrow(56, 280, 610, 280, GREY, 1.5, head=8)
    s.line(56, 280, 56, 36, GREY)
    s.text(616, 285, t['bells'], at='start', size=15)
    s.text(26, 24, t['height'], GREY, at='start', size=14)
    for h in (.5, .75, 1):
        s.line(52, y(h), 60, y(h), GREY)
        s.text(46, y(h) + 5, num(h, 2 if h == .75 else None), GREY, at='end', size=14)
    s.curve([(x(n), y(swing(n))) for n in range(1, 31)], '#cccccc', 1.2)
    for n in range(1, 31):
        s.dot(x(n), y(swing(n)), INK if n < 10 else BLUE, 4.5)
    for n in (1, 5, 15, 20, 30):
        s.text(x(n), 300, n, GREY, size=14)
    s.line(x(10), y(swing(10)) + 8, x(10), 280, INK, 1.5, '4 4')
    s.text(x(10), 300, t['from10'], bold=True, size=15)
    s.text(x(21), y(swing(11)) - 14, t['band'], bold=True)
    s.text(x(10) + 6, y(swing(10)) + 22, num(float(swing(10)), 3), at='start', size=14)
    s.text(x(11), y(swing(11)) - 12, num(float(swing(11)), 3), size=14)


def nine(s, lang, t, num):
    x, y = (lambda n: 56 + 13 * n), (lambda v: 290 - 58 * float(v))
    s.arrow(56, 290, 610, 290, GREY, 1.5, head=8)
    s.line(56, 290, 56, 34, GREY)
    s.text(616, 295, t['bells'], at='start', size=15)
    s.text(26, 22, t['height'], GREY, at='start', size=14)
    for h in range(1, 5):
        s.line(52, y(h), 60, y(h), GREY)
        s.text(46, y(h) + 5, h, GREY, at='end', size=14)
    for a, b in ((5, 10), (10, 20), (20, 40)):
        s.line(x(a), y(creep(a)), x(b), y(creep(a)), ORANGE, 1.5, '5 4')
        s.arrow(x(b), y(creep(a)), x(b), y(creep(b)) + 7, ORANGE, 3, head=8)
        s.text(x(b) + 10, y((creep(a) + creep(b)) / 2) + 6, '+ ' + num(float(creep(b) - creep(a)), 3), at='start', bold=True, size=15)
    for n in range(1, 41):
        s.dot(x(n), y(creep(n)), BLUE, 4)
    for n in (1, 5, 10, 20, 30, 40):
        s.text(x(n), 310, n, GREY, size=14)


def half(s, lang, t, num):
    x = lambda v: 330 + 26 * v
    s.rect(x(-10), 88, 520, 40, ORANGE, opacity=.2)
    s.line(30, 108, 670, 108, INK, 2)
    s.line(x(0), 80, x(0), 136, INK, 3)
    s.text(x(0), 70, 'L', bold=True, size=20)
    s.dot(x(4), 108, BLUE, 8)
    s.dot(x(8.2), 108, ORANGE, 8)
    s.text(x(4), 34, t['one'], BLUE, bold=True)
    s.line(x(4), 42, x(4), 98, BLUE, 1.2)
    s.text(x(9), 62, t['other'], '#a85000', bold=True, size=15)
    s.line(x(8.2), 68, x(8.2), 98, ORANGE, 1.2)
    s.size(x(0), 152, x(4), 152, '')
    s.size(x(4), 152, x(8.2), 152, '')
    s.text(x(2) - 10, 178, t['five'], size=15)
    s.text(x(6.1) + 14, 178, t['five'], size=15)
    s.size(x(0), 200, x(8.2), 200, '')
    s.text(x(4.1), 226, t['ten'], bold=True)
    for v in (-10, 10):
        s.line(x(v), 88, x(v), 128, ORANGE, 1.5, '4 4')
    s.text(x(-10), 150, 'L − 10 cm', GREY, size=14)
    s.text(x(10) + 18, 150, 'L + 10 cm', GREY, size=14)


def crowd(s, lang, t, num):
    root = sqrt(2)
    rows = ((1.3, 2.1, ((2, '2'), (1.5, '3/2'), (17 / 12, '17/12'))), (1.40, 1.51, ((1.5, '3/2'), (17 / 12, '17/12'))),
            (root - 2e-6, root + 4.5e-6, ((577 / 408, '577/408'),)))
    for i, (a, b, marks) in enumerate(rows):
        x = lambda v: 40 + 620 * (v - a) / (b - a)
        y = 78 + 100 * i
        s.text(660, y - 46, t['zoom'][i], GREY, at='end', size=15)
        s.line(40, y, 660, y, INK, 2)
        for v, name in marks:
            s.line(x(v), y - 20, x(v), y + 9, BLUE, 4)
            s.text(x(v) + (6 if i == 0 and name == '17/12' else 0), y - 26, name, bold=True, size=15)
        s.add(f'<circle cx="{x(root):.1f}" cy="{y}" r="7" fill="#fff" stroke="{ORANGE}" stroke-width="3"/>')
        s.text(x(root) - 8, y + 30, '√2: ' + t['gap'], '#a85000', at='start', size=15)


def draw(lang, t, num):
    for i, (picture, h) in enumerate(((pairs, 275), (tail, 315), (nine, 325), (half, 245), (crowd, 325), (lambda s, *_: s.road(t['road']), 215))):
        s = Sheet(700, h)
        picture(s, lang, t, num)
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
