"""The eight pictures of F1 4.2: the button in the tin in the chest, and one box as a part of another."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from kit import person  # noqa: E402
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both  # noqa: E402
from sums import SIXES  # noqa: E402
from things import CARD, EDGE, block, paper, piece, quonna, ruler, thing  # noqa: E402

TEXT = {
    'en': dict(
        clock='clock', lamp='lamp', tin='tin', button='button', needle='needle', chest='the chest', list='In the chest', T='the tin T', C='The chest C', D='The chest D', left='the tin is one thing', right='the things of the tin lie loose',
        even='E: the even numbers', six='S: the multiples of 6', add=['−1', '½', '√2'], grey='the grey box', elem='an element: the small box', sub='a subset: the loose 1', nothing='nothing', bring='in the grey box, but not in the chest?', L='L', wide='(−3, 3)', lost='2.5² = 6.25',
        road=[('Is it in the box?', '∈ asks about one thing'), ('Is all of it in there?', '⊆ asks this for each thing'), ('Take any one', 'the proof for the whole box'), ('The empty box', 'is a part of every box'), ('A part of a part', 'A ⊆ B ⊆ C gives A ⊆ C'), ('There and back', 'A = B needs both directions'), ('Only one empty set', 'each is a part of the other')],
        titles=['A chest with a clock, a lamp and a tin. In the tin are a button and a needle. The list has three lines',
                'Two chests: one with clock, lamp and the shut tin, one with clock, lamp, button and needle',
                'A box with a loose 1 and a small box that has a 1 in it',
                'The even numbers from -12 to 24, and among them a ring round -12, -6, 0, 6, 12, 18 and 24',
                'Four rings one in the other, for the natural numbers, the integers, the rational numbers and the real numbers',
                'Oliver with an empty hand beside the flat grey box, and Quonna beside the chest',
                'A number line with the set L from -2 to 2 above the interval from -3 to 3, and the point 2.5',
                'Two questions, one about a thing and one about a whole box, and four facts that rest on the second']),
    'vi': dict(
        clock='đồng hồ', lamp='đèn', tin='hộp thiếc', button='cúc', needle='kim', chest='chiếc rương', list='Trong rương', T='hộp thiếc T', C='Chiếc rương C', D='Chiếc rương D', left='hộp thiếc là một món', right='đồ của hộp thiếc nằm rời',
        even='E: các số chẵn', six='S: các bội của 6', add=['−1', '½', '√2'], grey='hộp xám', elem='một phần tử: hộp nhỏ', sub='một tập con: số 1 để rời', nothing='chẳng có gì', bring='có trong hộp xám mà không có trong rương?', L='L', wide='(−3; 3)', lost='2,5² = 6,25',
        road=[('Có trong hộp không?', '∈ hỏi về một món'), ('Có đủ cả trong đó không?', '⊆ hỏi câu ấy cho từng món'), ('Lấy một món bất kì', 'chứng minh cho cả hộp'), ('Hộp rỗng', 'là tập con của mọi hộp'), ('Tập con của tập con', 'A ⊆ B ⊆ C nên A ⊆ C'), ('Đi rồi về', 'A = B cần cả hai chiều'), ('Chỉ một tập rỗng', 'mỗi hộp là tập con của hộp kia')],
        titles=['Chiếc rương có đồng hồ, đèn và hộp thiếc. Trong hộp thiếc có cúc và kim. Danh sách có ba dòng',
                'Hai chiếc rương: một chiếc có đồng hồ, đèn và hộp thiếc đậy nắp, chiếc kia có đồng hồ, đèn, cúc và kim',
                'Chiếc hộp có một số 1 để rời và một hộp nhỏ, trong hộp nhỏ có số 1',
                'Các số chẵn từ -12 đến 24, trong đó có vòng quanh -12, -6, 0, 6, 12, 18 và 24',
                'Bốn vòng lồng nhau: các số tự nhiên, số nguyên, số hữu tỉ và số thực',
                'Oliver xòe bàn tay không bên chiếc hộp dẹt màu xám, bà Quonna đứng cạnh rương',
                'Trục số với tập hợp L từ -2 đến 2 nằm trên khoảng từ -3 đến 3, và điểm 2,5',
                'Hai câu hỏi, một câu về một món và một câu về cả hộp, cùng các điều dựa vào câu thứ hai']),
}


def chest(s, x, y, w, h):
    s.rect(x, y, w, h, CARD, EDGE, 3, r=4, opacity=.55)
    s.path(f'M{x} {y} L{x + 14} {y - 34} H{x + w - 14} L{x + w} {y} Z', '#b98a4e', EDGE, 3)
    s.rect(x + w / 2 - 9, y - 6, 18, 16, '#e0b84a', EDGE, 1.5, r=2)


def draw(lang, t, num):
    s = Sheet(700, 300)
    paper(s, 20, 70, 160, [t['clock'], t['lamp'], t['tin']], t['list'], 30, 17)
    chest(s, 220, 66, 460, 214)
    thing(s, 'clock', 280, 230, 1.6)
    s.text(280, 262, t['clock'])
    thing(s, 'lamp', 366, 230, 1.6)
    s.text(366, 262, t['lamp'])
    s.rect(430, 124, 226, 114, '#cfdde6', '#6d8ea3', 3, r=6)
    s.rect(424, 108, 238, 20, '#9fb8c9', '#6d8ea3', 3, r=4)
    thing(s, 'button', 490, 192, 1.5)
    s.text(490, 222, t['button'])
    thing(s, 'needle', 588, 196, 1.5)
    s.text(588, 222, t['needle'])
    s.text(543, 262, t['T'], bold=True)
    s.save('01', lang, t['titles'][0])

    s = Sheet(700, 290)
    for x0, title, words, inside in ((16, t['C'], t['left'], ('clock', 'lamp', 'tin')), (364, t['D'], t['right'], ('clock', 'lamp', 'button', 'needle'))):
        s.text(x0 + 160, 24, title, bold=True, size=18)
        chest(s, x0, 80, 320, 150)
        for i, x in enumerate(inside):
            cx = x0 + 320 * (i + .5) / len(inside)
            thing(s, x, cx, 186, 1.4)
            s.text(cx, 214, t[x], size=15, bold=x == 'tin')
        s.text(x0 + 160, 262, words, BLUE, bold=True)
    s.save('02', lang, t['titles'][1])

    s = Sheet(700, 190)
    s.text(110, 104, '{1, {1}}', size=26, bold=True)
    s.rect(240, 20, 220, 150, CARD, EDGE, 3, r=4, opacity=.55)
    s.text(296, 108, '1', size=34, bold=True)
    s.rect(360, 60, 74, 74, '#cfdde6', '#6d8ea3', 3, r=5)
    s.text(397, 108, '1', size=34, bold=True)
    s.ring(296, 96, 30, 38, BLUE, 3, '')
    s.text(480, 62, t['elem'], ORANGE, at='start', bold=True, size=15)
    s.path('M476 57 C458 57 450 70 440 82', stroke=ORANGE, width=2.5)
    s.arrow(444, 77, 437, 86, ORANGE, 2.5)
    s.text(480, 162, t['sub'], BLUE, at='start', bold=True, size=15)
    s.path('M476 157 C400 160 350 156 322 128', stroke=BLUE, width=2.5)
    s.arrow(327, 134, 319, 124, BLUE, 2.5)
    s.save('03', lang, t['titles'][2])

    s = Sheet(700, 250)
    s.rect(16, 16, 668, 218, SAND, GREY, 1.5, r=16)
    s.text(34, 44, t['even'], at='start', bold=True)
    s.rect(30, 62, 640, 70, BLUE, BLUE, 2, r=30, opacity=.12)
    for i, n in enumerate(sorted(SIXES)):
        x = 110 + 80 * i
        s.dot(x, 97, BLUE, 19, num(n))
    for x in (58, 640):
        s.text(x, 103, '...', BLUE, size=24, bold=True)
    s.text(660, 156, t['six'], BLUE, at='end', bold=True)
    rest = [n for n in range(-12, 25, 2) if n not in SIXES]
    for i, n in enumerate(rest):
        x = 86 + 48 * i
        s.add(f'<circle cx="{x}" cy="196" r="17" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
        s.text(x, 201.5, num(n), bold=n == 4)
    for x in (46, 654):
        s.text(x, 202, '...', size=24, bold=True)
    s.save('04', lang, t['titles'][3])

    s = Sheet(700, 330)
    rings = [('ℝ', 340, 158), ('ℚ', 255, 122), ('ℤ', 170, 86), ('ℕ', 88, 50)]
    for (name, rx, ry), fill in zip(rings, ('#f3ead8', '#e6eef6', '#d3e2f1', '#bcd4ec'), strict=True):
        s.add(f'<ellipse cx="350" cy="165" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="1.6"/>')
        s.text(350, 165 - ry + 26, name, size=24)
    s.text(350, 180, '0   1   2   3 ...', size=17)
    for x, words in zip((478, 562, 647), t['add'], strict=True):
        s.dot(x, 165, ORANGE, 5)
        s.text(x, 192, words, ORANGE, size=18, bold=True)
    s.save('05', lang, t['titles'][4])

    s = Sheet(700, 290)
    s.add(person('oliver', 90, 262, 1.25, 1, 15), quonna(630, 262, 1.25, -1))
    s.ring(166, 164, 15, None, ORANGE, 2)
    s.text(176, 138, t['nothing'], ORANGE, size=15, bold=True)
    thing(s, 'flat', 270, 262, 2)
    s.text(270, 284, t['grey'], size=15)
    chest(s, 370, 160, 180, 102)
    for x, x0 in (('clock', 398), ('lamp', 444), ('button', 486), ('needle', 522)):
        thing(s, x, x0, 250, .95)
    s.text(460, 284, t['chest'], size=15)
    s.text(350, 40, t['bring'], bold=True, size=17)
    s.text(350, 72, '?', ORANGE, size=30, bold=True)
    s.save('06', lang, t['titles'][5])

    s = Sheet(700, 230)
    place = ruler(s, 350, 180, 80, -4, 4, num)
    for v in (-3, -2, 2, 3, 2.5):
        s.line(place(v), 60 if abs(v) == 2 else 120, place(v), 176, ORANGE if v == 2.5 else GREY, 1.2, '4 5')
    piece(s, place, 60, -2, 2, False, False)
    s.text(350, 44, t['L'], BLUE, size=20, bold=True)
    piece(s, place, 120, -3, 3, False, False, INK, 5)
    s.text(350, 108, t['wide'], size=18, bold=True)
    s.dot(place(2.5), 120, ORANGE, 7)
    s.text(place(2.5) + 6, 92, t['lost'], ORANGE, at='start', size=17, bold=True)
    s.save('07', lang, t['titles'][6])

    s = Sheet(700, 290)
    r = t['road']
    block(s, 12, 218, 250, *r[0], fill='#fff')
    block(s, 330, 218, 300, *r[1], fill='#dbe8f5')
    s.arrow(266, 248, 326, 248, INK, 2)
    for x0, k in ((12, 4), (242, 2), (472, 3)):
        block(s, x0, 118, 216, *r[k])
        s.arrow(480 + (x0 - 330) * .35, 214, x0 + (150 if k == 4 else 108), 182, INK, 2)
    block(s, 200, 18, 230, *r[5])
    block(s, 456, 18, 232, *r[6])
    s.arrow(330, 114, 318, 82, INK, 2)
    s.arrow(580, 114, 580, 82, INK, 2)
    s.arrow(434, 48, 452, 48, INK, 2)
    s.save('08', lang, t['titles'][7])


if __name__ == '__main__':
    both(draw, TEXT)
