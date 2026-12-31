"""The pictures of the workshop of D1 Chapter 2: slips, beans, a paper ring, a sea and cards on the floor."""
from math import comb, cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import CASES, beans, mixed

PAPER = '#fffdf6'
MATCH = '#b58b45'
SHADE = '#8d96a0'
TEXT = {
    'en': dict(
        beans=['1 bean: 3 rows', '2 beans: 6 rows', '3 beans: 10 rows'], cut=['a strip', 'its ring', 'another strip'], sea=['start', 'buoy', 'lighthouse', 'north', 'east'],
        members=['members', 'member'],
        titles=['Twelve slips of paper with two of the letters A, B, C, D each, lying in a mixed order',
                'All rows of one, two or three beans with two matchsticks: three, six and ten rows',
                'A paper strip with five squares, two of them shaded, the ring that is made from it, and a second strip that gives the same ring',
                'A grid with five squares to the east and three to the north. The buoy lies two squares east and one north of the start',
                'Cards on the floor in five lines: 1; 1, 1; 1, 2, 1; 1, 3, 3, 1; 1, 4, 6, 4, 1. A sixth line has six blank cards']),
    'vi': dict(
        beans=['1 hạt: 3 dòng', '2 hạt: 6 dòng', '3 hạt: 10 dòng'], cut=['một dải', 'vòng của nó', 'một dải khác'], sea=['xuất phát', 'phao', 'hải đăng', 'bắc', 'đông'],
        members=['người', 'người'],
        titles=['Mười hai mảnh giấy, mỗi mảnh ghi hai trong các chữ A, B, C, D, nằm lẫn lộn',
                'Tất cả các dòng gồm một, hai hoặc ba hạt đậu với hai que diêm: ba, sáu và mười dòng',
                'Một dải giấy năm ô có hai ô tô đậm, chiếc vòng làm từ dải ấy, và một dải khác cho cùng chiếc vòng',
                'Lưới ô có năm ô về phía đông và ba ô về phía bắc. Phao cách nơi xuất phát hai ô về phía đông và một ô về phía bắc',
                'Thẻ trên sàn thành năm dòng: 1; 1, 1; 1, 2, 1; 1, 3, 3, 1; 1, 4, 6, 4, 1. Dòng thứ sáu có sáu thẻ trống']),
}


def slips(t, num):
    s = Sheet(700, 150)
    turns = (-4, 3, -2, 5, -3, 2)
    for i, slip in enumerate(mixed(CASES['crew'][0])):
        x, y = 62 + 115 * (i % 6), 42 + 66 * (i // 6)
        s.add(f'<g transform="rotate({turns[(i + i // 6) % 6]} {x} {y})">')
        s.rect(x - 42, y - 23, 84, 46, PAPER, GREY, 1.5, r=3)
        s.text(x, y + 8, ' '.join(slip), size=22, bold=True)
        s.add('</g>')
    return s


def row(s, x, y, marks):
    for m in marks:
        if m == 'o':
            s.add(f'<ellipse cx="{x + 9}" cy="{y}" rx="8" ry="5.5" fill="{SAND}" stroke="{INK}" stroke-width="1.4"/>')
        else:
            s.line(x + 9, y - 13, x + 9, y + 11, MATCH, 3.5)
            s.dot(x + 9, y - 13, '#c8372d', 3.6)
        x += 20


def beanrows(t, num):
    s = Sheet(700, 246)
    for k, x, wide in ((1, 8, 152), (2, 168, 218), (3, 394, 298)):
        s.rect(x, 8, wide, 230, 'none', GREY, 1.3, r=6)
        s.text(x + wide / 2, 32, t['beans'][k - 1], size=17, bold=True)
        rows = sorted(beans(k), key=lambda r: tuple(-len(p) for p in r.split('|')))
        cols = 1 if k == 1 else 2
        each = 20 * (k + 2)
        gap = (wide - cols * each) / (cols + 1)
        high = -(-len(rows) // cols)
        for i, r in enumerate(rows):
            row(s, x + gap + (each + gap) * (i // high), 64 + 38 * (i % high), r)
    return s


def strip(s, x, y, marks):
    for i, m in enumerate(marks):
        s.rect(x + 36 * i, y, 36, 36, SHADE if m == 'r' else PAPER, INK, 1.8)


def ring(s, x, y, marks, r1=44, r2=78):
    n = len(marks)

    def at(r, a):
        return f'{x + r * sin(a):.2f} {y - r * cos(a):.2f}'

    for i, m in enumerate(marks):
        a, b = 2 * pi * (i - .5) / n, 2 * pi * (i + .5) / n
        s.path(f'M{at(r1, a)} L{at(r2, a)} A{r2} {r2} 0 0 1 {at(r2, b)} L{at(r1, b)} A{r1} {r1} 0 0 0 {at(r1, a)} Z', SHADE if m == 'r' else PAPER, INK, 1.8)


def paper(t, num):
    s = Sheet(700, 210)
    first, other = 'rwrww', 'wrwwr'
    strip(s, 20, 92, first)
    ring(s, 350, 110, first)
    strip(s, 500, 92, other)
    s.arrow(210, 110, 260, 110, ORANGE)
    s.arrow(490, 110, 440, 110, ORANGE)
    for x, words in zip((110, 350, 590), t['cut'], strict=True):
        s.text(x, 22, words, size=17, bold=True)
    return s


def sea(t, num):
    s = Sheet(700, 268)
    x0, y0, u = 200, 220, 60
    for i in range(6):
        s.line(x0 + u * i, y0, x0 + u * i, y0 - 3 * u, '#7fa8cf', 2)
    for j in range(4):
        s.line(x0, y0 - u * j, x0 + 5 * u, y0 - u * j, '#7fa8cf', 2)
    s.dot(x0, y0, INK, 7)
    s.text(x0 - 14, y0 + 6, t['sea'][0], at='end')
    s.dot(x0 + 2 * u, y0 - u, ORANGE, 8)
    s.text(x0 + 2 * u + 12, y0 - u - 11, t['sea'][1], ORANGE, at='start', bold=True)
    s.dot(x0 + 5 * u, y0 - 3 * u, BLUE, 8)
    s.text(x0 + 5 * u + 14, y0 - 3 * u + 6, t['sea'][2], at='start')
    s.arrow(80, 130, 80, 70, GREY)
    s.text(80, 60, t['sea'][3], GREY)
    s.arrow(80, 130, 140, 130, GREY)
    s.text(146, 136, t['sea'][4], GREY, at='start')
    return s


def cards(t, num):
    s = Sheet(700, 344)
    for n in range(6):
        y = 10 + 56 * n
        s.text(120, y + 29, f'{n} {t["members"][n == 1]}', GREY, at='end', size=16)
        for k in range(n + 1):
            x = 415 + 84 * (k - n / 2)
            s.rect(x - 32, y, 64, 44, PAPER, INK if n < 5 else GREY, 1.6, r=5)
            if n < 5:
                s.text(x, y + 30, comb(n, k), size=22, bold=True)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((slips, beanrows, paper, sea, cards), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
