"""The six pictures of the workshop of D11 Chapter 1, drawn from the numbers in sums.py."""
from math import cos, radians, sin, sqrt

from sheet import GREY, INK, ORANGE, SAND, Sheet, both
from sums import FOUR, ONE_POINT, THREE, line, parts, ring

COIN, BEAN, PLATE = '#e9c46a', '#a0522d', '#fbfaf6'
TEXT = {
    'en': dict(
        count='1, 2, away', goes='goes first', under=['no line', 'one line', 'two lines', 'three lines'], many=['1 part', '2 parts', '4 parts', '?'],
        turn='one turn:', either='or', coins='the coins', new='new numbers', gone='is gone', six='6 parts', seven='7 parts', eleven='11 parts', before='before', after='after',
        titles=['Eight coins in a ring with the numbers 1 to 8. One counts 1, 2, away, and coin 3 goes first',
                'Four plates. Without a line there is one bean, with one line two beans, with two lines four beans. Beside the three lines stands a question mark',
                'A row of 21 beans. One turn takes one, two or three of them',
                'Ten coins in a row, and coin 3 is gone. Under the coins 4 to 10, 1 and 2 stand the new numbers 1 to 9',
                'Three plates with numbered parts. Three lines through one point make 6, three others make 7, and four lines make 11',
                'Above, seven cups stand upside down in a row. Below, the same row after one move: the second and the fifth are upright']),
    'vi': dict(
        count='1, 2, ra', goes='ra đầu tiên', under=['chưa kẻ', 'một đường', 'hai đường', 'ba đường'], many=['1 phần', '2 phần', '4 phần', '?'],
        turn='một lượt:', either='hoặc', coins='đồng xu', new='số mới', gone='đã ra', six='6 phần', seven='7 phần', eleven='11 phần', before='trước', after='sau',
        titles=['Tám đồng xu xếp thành vòng, mang số từ 1 đến 8. Ta đếm 1, 2, ra, và đồng số 3 ra đầu tiên',
                'Bốn cái đĩa. Chưa kẻ thì có một hạt đậu, một đường thì hai hạt, hai đường thì bốn hạt. Với ba đường là một dấu hỏi',
                'Một hàng 21 hạt đậu. Một lượt lấy một, hai hoặc ba hạt',
                'Mười đồng xu thành hàng, đồng số 3 đã ra. Dưới các đồng 4 đến 10, rồi 1 và 2, là các số mới từ 1 đến 9',
                'Ba cái đĩa có đánh số các phần. Ba đường qua một điểm cho 6 phần, ba đường khác cho 7, và bốn đường cho 11',
                'Hàng trên, bảy chiếc cốc úp ngược. Hàng dưới là hàng ấy sau một bước: chiếc thứ hai và chiếc thứ năm đã ngửa lên']),
}


def coin(s, x, y, n, fill=COIN, gone=False):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="23" fill="{"#fff" if gone else fill}" stroke="{GREY if gone else INK}" stroke-width="2"'
          + (' stroke-dasharray="5 4"' if gone else '') + '/>')
    s.text(x, y + 6, n, size=17, bold=True)


def bean(s, x, y, turn=25):
    s.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="9" ry="6" fill="{BEAN}" transform="rotate({turn} {x:.1f} {y:.1f})"/>')


def plate(s, x, y, r, lines):
    """A plate drawn round on paper, with straight lines from rim to rim."""
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PLATE}" stroke="{INK}" stroke-width="2.5"/>')
    for a, b, c in lines:
        h = sqrt(1 - c * c)
        s.line(x + r * (a * c - b * h), y - r * (b * c + a * h), x + r * (a * c + b * h), y - r * (b * c - a * h), ORANGE, 2.5)


def coins(t, num):
    s = Sheet(700, 340)
    first = ring(8)[0][0]
    for n in range(1, 9):
        u = radians(90 - 45 * (n - 1))
        x, y = 350 + 190 * cos(u), 170 - 116 * sin(u)
        coin(s, x, y, n, SAND if n == first else COIN)
        if n == first:
            s.text(x + 34, y + 6, t['goes'], at='start', size=15)
    s.text(350, 177, t['count'], size=20, bold=True)
    return s


def plates(t, num):
    s = Sheet(700, 222)
    for k, lines in enumerate(([], [line(70, .1)], [line(70, .1), line(165, -.05)], [])):
        x = 94 + 171 * k
        plate(s, x, 92, 76, lines)
        if k < 3:
            for u, v in parts(lines, 60):
                bean(s, x + 76 * u, 92 - 76 * v)
        s.text(x, 192, t['under'][k], size=15)
        s.text(x, 212, t['many'][k], size=15, bold=True)
    return s


def beans(t, num):
    s = Sheet(700, 150)
    for k in range(21):
        bean(s, 50 + 30 * k, 40, 25 if k % 2 else -20)
    s.text(50, 112, t['turn'], at='start', size=15)
    x = 170
    for n in (1, 2, 3):
        for k in range(n):
            bean(s, x + 26 * k, 107)
        s.rect(x - 18, 88, 26 * n + 10, 38, stroke=ORANGE, width=2, r=10)
        x += 26 * n + 62
        if n < 3:
            s.text(x - 44, 112, t['either'], size=15)
    return s


def shift(t, num):
    s = Sheet(700, 180)
    s.text(12, 56, t['coins'], at='start', size=15)
    s.text(12, 144, t['new'], at='start', size=15)
    last = ring(9)[1]
    for k, n in enumerate((3, 4, 5, 6, 7, 8, 9, 10, 1, 2)):
        x = 140 + 57 * k
        coin(s, x, 50, n, gone=k == 0)
        if k == 0:
            s.text(x, 98, t['gone'], size=15)
            continue
        s.arrow(x, 80, x, 114, ORANGE if k == last else GREY, 2)
        s.text(x, 144, k, size=17, bold=k == last)
        if k == last:
            s.ring(x, 138, 17, colour=ORANGE, width=2.5, dash='')
    return s


def cuts(t, num):
    s = Sheet(700, 290)
    for k, (lines, words) in enumerate(((ONE_POINT, t['six']), (THREE, t['seven']), (FOUR, t['eleven']))):
        x = 122 + 228 * k
        plate(s, x, 124, 108, lines)
        for n, (u, v) in enumerate(sorted(parts(lines, 100), key=lambda p: (-round(p[1], 1), p[0])), 1):
            s.text(x + 108 * u, 124 - 108 * v + 5, n, size=14)
        s.text(x, 268, words, size=16, bold=True)
    return s


def cups(t, num):
    s = Sheet(700, 268)
    for row, words in enumerate((t['before'], t['after'])):
        top, foot = 20 + 142 * row, 96 + 142 * row
        s.text(14, (top + foot) / 2 + 5, words, at='start', size=15)
        for k in range(7):
            x, moved = 124 + 86 * k, k in (1, 4)
            rim, base = (top, foot) if moved and row else (foot, top)  # an upright cup has its wide rim above
            s.poly([(x - 18, base), (x + 18, base), (x + 27, rim), (x - 27, rim)], '#f0b27a' if moved else SAND, INK)
            s.line(x - 30, rim, x + 30, rim, INK, 4)
            if moved and not row:
                s.arrow(x, foot + 14, x, foot + 56, ORANGE, 3)
        s.line(84, foot + 3, 680, foot + 3, GREY, 1.5)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((coins, plates, beans, shift, cuts, cups), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
