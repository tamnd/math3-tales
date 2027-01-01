"""The pictures of S5 1.4. All lengths and corners come from sums.py."""
import sys
from pathlib import Path

from cakes import CREAM, DARK, INK, OAK, OAK_TOP, PAPER_A, PAPER_B, RUST, WOOD, cake, cloth, guest, shop
from cakes import _piece as piece
from sheet import Sheet, both
from sums import CAKE, HERS, HIS, LOWER, MORE, ROLL, SMALL, TRIANGLE, TURNED, A

sys.path.append(str(Path(__file__).parents[1]))
from doorway import half_roll, who

TEXT = {
    'en': dict(quarrel='A man and a woman stand at the counter. In front of the man lies a piece of a roll, 10 cm long. In front of the woman lies a piece of cake, 15 cm long', wholes='The piece of roll lies beside the other half of the small roll. The piece of cake lies beside the other three quarters of the long cake',
               napkins='Two half napkins. One is a triangle, and the other one is an oblong', tear='The triangle with a dashed line across its middle. Beside it lies the lower part, and an arrow shows that the small upper part turns',
               cover='The two parts of the triangle lie together as an oblong. Beside it lies the other oblong', home='A man sits at a table. Before him lie a long piece of cake and a short piece of roll, pushed together', fold='Two equal squares. One has a dashed line from corner to corner, and the other one has a dashed line down its middle', cm=' cm'),
    'vi': dict(quarrel='Một ông khách và một bà khách đứng bên quầy. Trước mặt ông khách là một miếng bánh nhỏ dài 10 cm. Trước mặt bà khách là một miếng bánh dài 15 cm', wholes='Miếng của ông khách nằm cạnh nửa kia của ổ bánh nhỏ. Miếng của bà khách nằm cạnh ba phần tư còn lại của chiếc bánh dài',
               napkins='Hai nửa khăn giấy. Một nửa hình tam giác, một nửa hình chữ nhật', tear='Tam giác có đường gạch đứt ngang ở giữa. Bên cạnh là phần dưới, mũi tên cho thấy phần nhỏ ở trên xoay lại',
               cover='Hai mảnh của tam giác ghép thành hình chữ nhật. Bên cạnh là hình chữ nhật kia', home='Ông khách ngồi bên bàn. Trước mặt ông là một miếng bánh dài và một miếng bánh nhỏ đặt sát nhau', fold='Hai hình vuông bằng nhau. Một hình có đường gạch đứt từ góc này sang góc kia, hình kia có đường gạch đứt ở chính giữa', cm=' cm'),
}
PAPER = '#f7c9a0'                                              # the napkins


def table_top(s, top):
    s.rect(0, top, 700, 24, OAK_TOP, DARK, 2.4)
    s.rect(0, top + 24, 700, s.h - top - 24, OAK, DARK, 2)


def draw(lang, t, num):
    u = 9.4                                                    # 1 cm in the first pictures
    place = lambda x, y, unit: lambda points: [(x + unit * a, y - unit * b) for a, b in points]
    side = 15                                                  # 1 step of the napkin; its side is 12 steps

    # 1 the quarrel
    s = Sheet(700, 400)
    shop(s, ground=340, rail=False, lamp=False)
    s.add(guest('berta', 350, 340, 1.4, -1))
    table_top(s, 286)
    s.add(half_roll(170, 286, float(HIS) * u, 1.5))
    s.add(piece(410, 410 + float(HERS) * u, 286, 1.15, 'rose'))
    for a, cm in ((170, HIS), (410, HERS)):
        s.size(a, 332, a + float(cm) * u, 332)
        s.text(a + float(cm) * u / 2, 366, f'{cm}{t["cm"]}', size=24, bold=True)
    s.add(who('man', 84, 392, 1.6, 1, 26), who('lady', 628, 392, 1.6, -1))
    s.save('01', lang, t['quarrel'])

    # 2 the two wholes
    s = Sheet(700, 380)
    cloth(s)
    u, x0 = 10, 50
    s.add(half_roll(x0, 120, float(HIS) * u, 1.7), half_roll(x0 + 14 + float(HIS) * u, 120, float(HIS) * u, 1.7, left=False))
    s.size(x0, 142, x0 + float(HIS) * u, 142)
    s.text(x0 + float(HIS) * u / 2, 174, f'{HIS}{t["cm"]}', size=24, bold=True)
    at = cake(s, x0, 302, CAKE * u, 4, k=1.35, icing={i: 'rose' if i == 1 else 'vanilla' for i in range(1, 5)})
    assert abs(at(1)[2] - x0 - float(HERS) * u) < 1e-6
    s.size(x0, 322, at(1)[2], 322)
    s.text(at(1)[1], 354, f'{HERS}{t["cm"]}', size=24, bold=True)
    s.save('02', lang, t['wholes'])

    # 3 the half napkins
    s = Sheet(700, 270)
    s.rect(0, 0, 700, 270, OAK_TOP)
    s.poly(place(90, 226, side)(TRIANGLE), fill=PAPER, stroke=INK, width=2.6)
    s.poly(place(420, 226, side)([(0, 0), (A / 2, 0), (A / 2, A), (0, A)]), fill=PAPER, stroke=INK, width=2.6)
    s.save('03', lang, t['napkins'])

    # 4 one tear
    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, OAK_TOP)
    p = place(50, 240, side)
    s.poly(p(TRIANGLE), fill=PAPER, stroke=INK, width=2.6)
    (ax, ay), (bx, by) = p(SMALL[:2])
    s.line(ax, ay, bx, by, RUST, 4, '9 7')
    q = place(350, 240, side)
    s.poly(q(LOWER), fill=PAPER, stroke=INK, width=2.6)
    s.add('<path d="M' + ' L'.join(f'{x:g} {y:g}' for x, y in q(TURNED)) + f' Z" fill="none" stroke="{INK}" stroke-width="2.4" stroke-dasharray="7 6"/>')
    lift = [(x + 44, y - 26) for x, y in q(SMALL)]
    s.poly(lift, fill=PAPER, stroke=INK, width=2.6)
    s.path('M502 84 A74 74 0 0 1 574 142', stroke=RUST, width=6)
    s.poly([(577, 168), (561, 140), (590, 139)], fill=RUST)
    s.save('04', lang, t['tear'])

    # 5 it covers
    s = Sheet(700, 210)
    s.rect(0, 0, 700, 210, OAK_TOP)
    q = place(90, 150, side)
    s.poly(q(LOWER), fill=PAPER, stroke=INK, width=2.6)
    s.poly(q(TURNED), fill=PAPER, stroke=INK, width=2.6)
    s.poly(place(430, 150, side)([(0, 0), (A, 0), (A, A / 2), (0, A / 2)]), fill=PAPER, stroke=INK, width=2.6)
    s.save('05', lang, t['cover'])

    # 6 in the evening
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#dfe5ea')
    s.rect(70, 40, 120, 130, '#33476b', DARK, 4)
    s.line(130, 40, 130, 170, DARK, 4)
    s.line(70, 105, 190, 105, DARK, 4)
    s.add('<circle cx="160" cy="74" r="13" fill="#f6ecc0"/>')
    s.line(430, 0, 430, 34, INK, 2.6)
    s.path('M394 64 Q400 34 430 34 Q460 34 466 64 Z', fill='#c9503f', stroke=INK, width=2.4)
    s.add(who('man', 430, 372, 1.75, -1, -30))
    u = 9
    s.rect(60, 262, 580, 22, WOOD, DARK, 2.6)
    s.rect(60, 284, 580, 90, '#8a6238', DARK, 2.4)
    s.add(piece(110, 110 + float(MORE) * u, 262, 1.1, 'vanilla'))
    s.add(half_roll(110 + float(MORE) * u, 262, float(HIS) * u, 1.45, left=False))
    s.save('06', lang, t['home'])

    # 7 at home
    s = Sheet(700, 270)
    cloth(s)
    for x in (100, 410):
        s.rect(x, 40, 190, 190, PAPER, INK, 2.6)
    s.line(100, 40, 290, 230, INK, 3, '9 7')
    s.line(505, 40, 505, 230, INK, 3, '9 7')
    s.save('07', lang, t['fold'])


both(draw, TEXT)
