import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 4, 'figs'))
from sheet import BLUE, INK, ORANGE, PALE, Sheet, both
from sums import ROOT, boxes

WOOD, DARK, PEA = '#e2c79c', '#8a5a2b', '#6c8a4a'

TEXT = {
    'en': dict(
        box='box', card='present: in all boxes', left='left ends', right='right ends', long='distance d', small='too short for both', all='in all the boxes', pea='pea at 0.1',
        out='outside', inside='inside', digit='digit', zoom='ten parts each', both='1 is in each box', larger='ten times larger',
        steps=[('Boxes in boxes', 'one inside the other'), ('The left ends', 'go up to a first place s'), ('s is in all boxes', 'nested interval property'),
               ('Two are too many', 'when lengths go to 0'), ('Without ends', 'the pea falls out'), ('Digits', 'an address for each place')],
        titles=['Five boxes one below the other, each inside the one above, with thick boards at both ends',
                'Left ends that walk to the right and right ends that walk to the left, with a place s between them',
                'Two places at the distance d and a box that is shorter',
                'Boxes that end a little outside 0 and 1, and the piece from 0 to 1 that lies in all of them',
                'Open boxes from 0 to 1/n and a pea at 0.1 that is outside from box 10 on',
                'Three number lines, each showing ten times as much of a tenth part of the one above',
                'The boxes from 0.9, 0.99 and 0.999 to 1, each drawn larger than the one before',
                'The steps of the tale in six boxes']),
    'vi': dict(
        box='hộp', card='quà: nằm trong mọi hộp', left='đầu trái', right='đầu phải', long='khoảng cách d', small='không đủ chỗ cho cả hai', all='nằm trong mọi hộp', pea='đậu ở 0,1',
        out='ở ngoài', inside='ở trong', digit='chữ số', zoom='mỗi hộp chia mười', both='1 nằm trong mọi hộp', larger='vẽ to gấp mười',
        steps=[('Hộp trong hộp', 'hộp sau trong hộp trước'), ('Các đầu trái', 'tiến tới điểm đầu tiên s'), ('s ở trong mọi hộp', 'dãy đoạn lồng nhau'),
               ('Không chứa nổi hai', 'khi độ dài về 0'), ('Bỏ hai đầu', 'hạt đậu rơi ra ngoài'), ('Chữ số', 'địa chỉ cho mỗi điểm')],
        titles=['Năm cái hộp xếp từ trên xuống, hộp dưới nằm trong hộp trên, hai đầu có ván dày',
                'Các đầu trái đi sang phải, các đầu phải đi sang trái, và điểm s ở giữa',
                'Hai điểm cách nhau d và một cái hộp ngắn hơn',
                'Những hộp có đầu nằm ngoài 0 và 1 một chút, và khúc từ 0 đến 1 nằm trong tất cả',
                'Các hộp không có đầu từ 0 đến 1/n, và hạt đậu ở 0,1 nằm ngoài kể từ hộp 10',
                'Ba trục số, trục dưới phóng to gấp mười một phần mười của trục trên',
                'Các hộp từ 0,9, từ 0,99 và từ 0,999 đến 1, hình sau phóng to hơn hình trước',
                'Sáu ô ghi lại các bước của câu chuyện']),
}


def chest(s, x1, x2, y, h=26, ends=True):
    """A box on the line from x1 to x2; the boards at its ends are drawn inside it."""
    s.rect(x1, y, x2 - x1, h, WOOD, None if not ends else DARK, 1.5)
    if ends:
        b = min(6, (x2 - x1) / 4)
        s.rect(x1, y - 3, b, h + 6, DARK)
        s.rect(x2 - b, y - 3, b, h + 6, DARK)
    else:
        for yy in (y, y + h):
            s.line(x1, yy, x2, yy, DARK, 1.5)


def parcel(t, num):
    s = Sheet(700, 330)

    def at(v):
        return 110 + (float(v) - 1) * 540
    for k, (a, b) in enumerate(boxes(5)):
        y = 22 + k * 48
        s.line(at(a), y + 13, at(a), 278, PALE, 1.5, '3 5')
        s.line(at(b), y + 13, at(b), 278, PALE, 1.5, '3 5')
    for k, (a, b) in enumerate(boxes(5)):
        y = 22 + k * 48
        chest(s, at(a), at(b), y)
        s.text(90, y + 19, f"{t['box']} {k + 1}", at='end', bold=True)
    s.line(at(1), 282, at(2), 282, INK, 2.5)
    for v, d in ((1, 0), (1.25, 2), (1.375, 3), (1.5, 1), (2, 0)):
        s.line(at(v), 276, at(v), 288, INK, 2)
        s.text(at(v), 308, num(v, d) if d else str(v))
    return s


def ends(t, num):
    s = Sheet(700, 236)

    def at(v):
        return 60 + (float(v) - 1) * 580
    s.line(at(1), 130, at(2), 130, INK, 2.5)
    row = boxes(6)
    for i, (a, b) in enumerate(row[:-1]):
        c, d = row[i + 1]
        if c != a:
            s.path(f'M{at(a):.1f} 122Q{(at(a) + at(c)) / 2:.1f} {92 - 4 * i} {at(c):.1f} 122', 'none', BLUE, 2.5)
        if d != b:
            s.path(f'M{at(b):.1f} 122Q{(at(b) + at(d)) / 2:.1f} {84 - 4 * i} {at(d):.1f} 122', 'none', ORANGE, 2.5)
    for a, b in row:
        s.dot(at(a), 130, BLUE, 6)
        s.dot(at(b), 130, ORANGE, 6)
    s.arrow(at(1), 40, at(1.33), 40, BLUE, 3)
    s.text(at(1), 28, t['left'], '#1f4f7a', at='start', bold=True)
    s.arrow(at(2), 40, at(1.52), 40, ORANGE, 3)
    s.text(at(2), 28, t['right'], '#a8492e', at='end', bold=True)
    s.line(at(ROOT), 62, at(ROOT), 176, INK, 2.5)
    s.text(at(ROOT), 200, 's', bold=True, size=20)
    for v, d in ((1, 0), (1.25, 2), (1.5, 1), (2, 0)):
        s.text(at(v), 160, num(v, d) if d else str(v))
    return s


def two(t, num):
    s = Sheet(700, 190)
    chest(s, 60, 640, 20, 30)
    chest(s, 232, 372, 78, 30)
    s.line(60, 140, 640, 140, INK, 2.5)
    for x in (250, 452):
        s.line(x, 35, x, 140, ORANGE, 2, '5 4')
        s.dot(x, 140, ORANGE, 7)
    s.size(250, 152, 452, 152, t['long'])
    s.text(486, 99, t['small'], '#a8492e', at='start', bold=True)
    return s


def wide(t, num):
    s = Sheet(700, 300)

    def at(v):
        return 240 + v * 220
    s.rect(at(0), 14, at(1) - at(0), 230, BLUE, opacity=.16)
    for i, n in enumerate((1, 2, 3, 5, 10)):
        y = 24 + i * 44
        chest(s, at(-1 / n), at(1 + 1 / n), y, 22)
        s.text((at(0) + at(1)) / 2, y + 17, f"{t['box']} {n}", bold=True)
    s.line(20, 252, 680, 252, INK, 2.5)
    s.line(at(0), 252, at(1), 252, BLUE, 8)
    for v in (-1, 0, 1, 2):
        s.text(at(v), 282, str(v).replace('-', '−'))
    s.text((at(0) + at(1)) / 2, 282, t['all'], '#1f4f7a', bold=True)
    return s


def openboxes(t, num):
    s = Sheet(700, 330)

    def at(v):
        return 110 + v * 540
    s.line(at(.1), 16, at(.1), 276, PEA, 2, '5 4')
    for i, n in enumerate((1, 2, 3, 9, 10)):
        y = 24 + i * 48
        chest(s, at(0), at(1 / n), y, 24, ends=False)
        s.text(90, y + 18, f"{t['box']} {n}", at='end', bold=True)
        s.dot(at(.1), y + 12, PEA, 6)
        if n >= 9:
            s.text(at(.1) + 22, y + 18, t['inside'] if n == 9 else t['out'], INK if n == 9 else '#a8492e', at='start', bold=True)
    s.line(at(0), 276, at(1), 276, INK, 2.5)
    for v, w in ((0, '0'), (.1, num(.1, 1)), (1 / 3, '1/3'), (.5, '1/2'), (1, '1')):
        s.line(at(v), 270, at(v), 282, INK, 2)
        s.text(at(v), 304, w)
    return s


def zoom(t, num):
    s = Sheet(700, 300)
    x1, x2 = 110, 650
    rows = ((1.0, 1, 4, 0), (1.4, .1, 1, 1), (1.41, .01, 4, 2))
    for i, (a, step, pick, d) in enumerate(rows):
        y = 40 + i * 96
        w = (x2 - x1) / 10
        for j in range(10):
            s.rect(x1 + j * w, y, w, 28, ORANGE if j == pick else WOOD, DARK, 1.2, opacity=.75 if j == pick else .55)
            s.text(x1 + j * w + w / 2, y + 20, j, bold=j == pick)
        s.text(x1 - 4, y - 4, num(a, d) if d else '1', at='end')
        s.text(x2 + 4, y - 4, num(a + step, d) if d else '2', at='start')
        s.text(94, y + 22, f"{t['digit']} {i + 1}", at='end', bold=True)
        if i < 2:
            s.line(x1 + pick * w, y + 28, x1, y + 96, ORANGE, 1.5, '5 4')
            s.line(x1 + (pick + 1) * w, y + 28, x2, y + 96, ORANGE, 1.5, '5 4')
    return s


def nines(t, num):
    s = Sheet(700, 246)
    x1, x2 = 90, 560
    for i in range(3):
        y = 32 + i * 72
        a = 1 - 10 ** -(i + 1)
        chest(s, x1, x2, y, 26)
        if i < 2:
            w = (x2 - x1) / 10
            s.rect(x2 - w, y + 1, w - 6, 24, ORANGE, opacity=.55)
            s.line(x2 - w, y + 30, x1, y + 66, ORANGE, 1.5, '5 4')
        s.text(x1 - 12, y + 19, num(a, i + 1), at='end', bold=True)
        s.text(x2 + 14, y + 19, '1', at='start', bold=True)
        if i:
            s.text(x2 - 24, y - 10, t['larger'], '#a8492e', at='end', size=15)
    s.line(x2, 24, x2, 214, BLUE, 3)
    s.dot(x2, 214, BLUE, 7)
    s.text(x2, 238, t['both'], '#1f4f7a', bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['steps'], w=206)
    return s


PICTURES = [parcel, ends, two, wide, openboxes, zoom, nines, road]


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
