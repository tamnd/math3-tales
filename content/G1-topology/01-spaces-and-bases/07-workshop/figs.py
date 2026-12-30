"""The pictures of the workshop of G1 1: eight scraps, seven boxes, a balloon, seven cups and a lump of clay. The numbers come from sums.py."""
from kit import person
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import BALLOON, CUPS, SHOW, close, run, swap

GREEN, ROOF, WALL, RUBBER, CLAY, GOLD, PALE = '#398d76', '#b5523b', '#fbf3e4', '#f0a58f', '#c98a5e', '#e0b13c', '#cfe6dd'
SETS = ('', 'A', 'B', 'C', 'AB', 'AC', 'BC', 'ABC')
TEXT = {
    'en': dict(
        list='The list: the green sets', lost='A and B are there, but AB is missing', sizes='Sizes of the towns that you have built', none='no town',
        flat='flat', full='blown up', cm='{} cm', garden='garden', harbour='harbour',
        fold='folded', way='the way from A to D', before='before the tear', tear='at the tear', stamps=['CLOSE', 'SWAP'],
        again='seen before', small='The smallest districts, and one coin on cup 1', sheets='Fourteen different sheets are wanted',
        eighth='the eighth cup', ring='a ring',
        titles=['Eight cards with the sets of three houses. The empty set, A, B and the whole town are green, and the card AB has an orange edge because it is missing. Below are seven empty boxes, 2 to 8',
                'Seven boxes with the numbers 2 to 8. Each holds a list of sets as rows of three circles, only the box with 7 is empty',
                'A small flat balloon and a large round one, each with the houses A, B, C and D in a row and two dashed districts. The distances in centimetres stand below',
                'Left: a folded strip of rubber with A above D. Right: a person with a full dashed disc before the tear, and with a half disc at the tear',
                'Two rows of sheets with seven circles each. The first row has five new sheets, the second row has one',
                'Seven cups upside down with dashed frames round their smallest districts and a coin on cup 1. Below are fourteen places for sheets',
                'Alice at a table with a clay cup with a handle and a clay ring']),
    'vi': dict(
        list='Danh sách: các tập màu xanh', lost='có A và B mà thiếu AB', sizes='Những cỡ thị trấn đã lập được', none='không có',
        flat='nằm bẹp', full='thổi căng', cm='{} cm', garden='Vườn', harbour='Cảng',
        fold='gập lại', way='đường từ A đến D', before='trước khi rách', tear='ở chỗ rách', stamps=['ĐÓNG', 'ĐỔI'],
        again='đã gặp', small='Các khu phố nhỏ nhất, và một đồng xu trên tách 1', sheets='Cần mười bốn tờ khác nhau',
        eighth='chiếc tách thứ tám', ring='chiếc vòng',
        titles=['Tám tấm thẻ ghi các tập của ba ngôi nhà. Tập rỗng, A, B và cả thị trấn có màu xanh, thẻ AB viền cam vì còn thiếu. Bên dưới là bảy ô trống từ 2 đến 8',
                'Bảy ô đánh số từ 2 đến 8. Mỗi ô có một danh sách tập hợp vẽ bằng các hàng ba hình tròn, riêng ô số 7 để trống',
                'Một quả bóng bay nhỏ nằm bẹp và một quả lớn thổi căng, trên mỗi quả có các nhà A, B, C, D thành hàng và hai khu phố nét đứt. Các khoảng cách tính bằng xăng-ti-mét ghi bên dưới',
                'Bên trái: dải cao su gập lại, A ở trên D. Bên phải: một người có cả hình tròn nét đứt trước khi rách, và chỉ có nửa hình tròn ở chỗ rách',
                'Hai hàng tờ giấy, mỗi tờ có bảy hình tròn. Hàng thứ nhất có năm tờ mới, hàng thứ hai có một tờ mới',
                'Bảy chiếc tách úp với khung nét đứt quanh các khu phố nhỏ nhất, một đồng xu trên tách 1. Bên dưới là mười bốn chỗ cho các tờ giấy',
                'Alice bên bàn có chiếc tách đất sét có quai và một chiếc vòng đất sét']),
}


def zone(s, x, y, w, h, colour, opacity=.12, r=20):
    """A district: a dashed edge, because it is open."""
    s.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{colour}" fill-opacity="{opacity}" stroke="{colour}" stroke-width="2.3" stroke-dasharray="7 5"/>')


def house(s, x, y, name, k=1.0):
    """(x, y) is the middle of the floor."""
    s.rect(x - 16 * k, y - 26 * k, 32 * k, 26 * k, WALL, INK, 1.4)
    s.poly([(x - 20 * k, y - 25 * k), (x, y - 41 * k), (x + 20 * k, y - 25 * k)], ROOF, INK, 1.4)
    s.text(x, y - 7 * k, name, bold=True, size=max(14, round(16 * k)))


def circles(s, x, y, full, n, step, r, colour=INK, empty='#ffffff'):
    for k in range(n):
        s.add(f'<circle cx="{x + step * k:.1f}" cy="{y:.1f}" r="{r}" fill="{colour if k in full else empty}" stroke="{colour}" stroke-width="1.3"/>')


def places(name):
    return {'ABC'.index(c) for c in name}


def scraps(t, num):
    s = Sheet(700, 312)
    s.text(350, 26, t['list'], bold=True)
    for i, name in enumerate(SETS):
        x, on = 12 + 85.5 * i, name in ('', 'A', 'B', 'ABC')
        s.rect(x, 42, 76, 92, PALE if on else '#ffffff', ORANGE if name == 'AB' else GREEN if on else GREY, 5 if name == 'AB' else 3 if on else 1.4, 8)
        circles(s, x + 18, 74, places(name), 3, 20, 7.5)
        s.text(x + 38, 118, name or '∅', size=19)
    s.text(12 + 85.5 * 4 + 38, 160, t['lost'], size=15, bold=True, colour='#a5560c')
    s.text(350, 200, t['sizes'], bold=True)
    for k in range(2, 9):
        s.rect(31 + 92 * (k - 2), 216, 80, 78, '#ffffff', GREY, 1.4, 8)
        s.text(71 + 92 * (k - 2), 262, num(k), size=26, bold=True)
    return s


def boxes(t, num):
    s = Sheet(700, 268)
    for k in range(2, 9):
        x = 10 + 98 * (k - 2)
        s.rect(x, 12, 90, 244, PALE if k in SHOW else '#ffffff', GREEN if k in SHOW else GREY, 2.4 if k in SHOW else 1.4, 8)
        s.text(x + 45, 40, num(k), size=22, bold=True)
        if k not in SHOW:
            s.text(x + 45, 146, t['none'], size=15, italic=True)
            continue
        for j, name in enumerate(SHOW[k]):
            circles(s, x + 27, 64 + 24 * j, places(name), 3, 18, 7)
    return s


def balloon(t, num):
    s, k = Sheet(700, 330), 19.5
    for j, x0, y0, rx, ry, size, word in ((0, 40, 166, 100, 60, .8, 'flat'), (1, 284, 158, 205, 126, .95, 'full')):
        cx = x0 + rx - 34
        neck = cx + rx
        s.add(f'<path d="M {neck - 14} {y0 - 13} L {neck + 16} {y0 - 7} L {neck + 24} {y0 - 14} L {neck + 24} {y0 + 14} L {neck + 16} {y0 + 7} L {neck - 14} {y0 + 13} Z" fill="{RUBBER}" stroke="{INK}" stroke-width="1.6"/>')
        s.add(f'<ellipse cx="{cx}" cy="{y0}" rx="{rx}" ry="{ry}" fill="#f2b2a0" stroke="{INK}" stroke-width="1.8"/>')
        xs, y = [x0], y0 + 12 * size
        for pair in ('AB', 'BC', 'CD'):
            xs.append(xs[-1] + k * BALLOON[pair][j])
        m, top = 17 * size + 3, 41 * size + 8
        for a, b, colour in ((0, 1, GREEN), (2, 3, BLUE)):
            zone(s, xs[a] - m, y - top, xs[b] - xs[a] + 2 * m, top + 9, colour, .2, 12)
        for x, name in zip(xs, 'ABCD', strict=True):
            house(s, x, y, name, size)
        below = y0 + ry + 20
        for a, pair in enumerate(('AB', 'BC', 'CD')):
            s.line(xs[a], below - 6, xs[a], below + 6, INK, 1.6)
            s.line(xs[a], below, xs[a + 1], below, INK, 1.6)
            s.text((xs[a] + xs[a + 1]) / 2, below + 21, t['cm'].format(num(BALLOON[pair][j])), size=14 + j)
        s.line(xs[3], below - 6, xs[3], below + 6, INK, 1.6)
        s.text(cx, 24 if j else 94, t[word], bold=True)
    return s


def tear(t, num):
    s = Sheet(700, 262)
    s.text(150, 30, t['fold'], bold=True)
    k, x0 = 44, 56
    s.path(f'M 30 104 L {x0 + 3.5 * k} 104 A 31 31 0 0 1 {x0 + 3.5 * k} 166 L 30 166', fill='none', stroke=RUBBER, width=13)
    s.path(f'M {x0 + 20} 116 L {x0 + 3.5 * k} 116 A 19 19 0 0 1 {x0 + 3.5 * k} 154 L {x0 + 26} 154', fill='none', stroke=INK, width=1.8)
    s.arrow(x0 + 30, 154, x0 + 12, 154, INK, 1.8)
    for x, name in ((0, 'A'), (2, 'B')):
        house(s, x0 + k * x, 98, name, .8)
    for x, name in ((0, 'D'), (2, 'C')):
        house(s, x0 + k * x, 209, name, .8)
    s.text(150, 246, t['way'], size=15)
    s.line(290, 20, 290, 248, GREY, 1.2, '3 5')
    s.text(396, 30, t['before'], bold=True)
    s.text(592, 30, t['tear'], bold=True)
    s.rect(316, 56, 160, 170, RUBBER, INK, 1.6, 8, .75)
    s.add(f'<circle cx="396" cy="141" r="46" fill="{ORANGE}" fill-opacity=".45" stroke="{ORANGE}" stroke-width="2.6" stroke-dasharray="7 5"/>')
    s.dot(396, 141, INK, 6)
    jag = [(592, 56), (586, 80), (596, 104), (588, 124), (592, 141), (586, 160), (597, 184), (588, 206), (592, 226)]
    s.poly([(512, 56), *jag, (512, 226)], RUBBER, INK, 1.8)
    s.poly([(x + 48, y) for x, y in jag] + [(680, 226), (680, 56)], RUBBER, INK, 1.8)
    s.add(f'<path d="M 594 95 A 46 46 0 0 0 592 187" fill="none" stroke="{ORANGE}" stroke-width="2.6" stroke-dasharray="7 5"/>')
    s.add(f'<path d="M 594 95 A 46 46 0 0 0 594 187 L 586 160 L 592 141 L 588 124 L 596 104 Z" fill="{ORANGE}" fill-opacity=".45"/>')
    s.path('M 594 95 L 596 104 L 588 124 L 592 141 L 586 160 L 594 187', fill='none', stroke=ORANGE, width=4)
    s.dot(592, 141, INK, 6)
    return s


def card(s, x, y, full, fresh=True):
    s.rect(x, y, 84, 36, '#fff6dc' if fresh else '#ffffff', INK if fresh else '#cccccc', 1.9 if fresh else 1.3, 5)
    circles(s, x + 9, y + 18, full, 7, 11, 4.5, INK if fresh else '#c4c4c4')


def row(t, num):
    s, seen = Sheet(700, 206), set()
    for j, first in enumerate((close, swap)):
        y, word = 44 + 96 * j, j
        for i, sheet in enumerate(run(CUPS, {1}, first, 5 - 3 * j)):
            x = 8 + 120 * i
            card(s, x, y, sheet, sheet not in seen)
            if i:
                s.arrow(x - 31, y + 18, x - 5, y + 18, GREY, 2)
                s.text(x - 18, y - 9, t['stamps'][word], size=14, bold=True, colour=BLUE if word == 0 else '#a5560c')
                word = 1 - word
            if sheet in seen:
                s.text(x + 42, y + 56, t['again'], size=14, italic=True, colour=GREY)
            seen.add(sheet)
    return s


def cup(s, x, y, name):
    s.add(f'<path d="M {x - 17} {y - 14} L {x + 17} {y - 14} L {x + 25} {y + 34} L {x - 25} {y + 34} Z" fill="#ffffff" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
    s.text(x, y + 19, name, size=21, bold=True)


def cups(t, num):
    s = Sheet(700, 336)
    s.text(350, 24, t['small'], bold=True)
    zone(s, 10, 40, 680, 148, GREY, .06)
    for x, colour in ((130, BLUE), (322, GREEN), (512, ORANGE)):
        zone(s, x, 56, 166, 116, colour, .1)
        if colour != ORANGE:
            zone(s, x + 86, 67, 70, 94, colour, .2)
    for k, x in enumerate((68, 173, 251, 365, 443, 555, 633)):
        cup(s, x, 112, num(k))
        if k == 1:
            s.add(f'<ellipse cx="{x}" cy="92" rx="15" ry="7" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/>')
    s.text(350, 220, t['sheets'], bold=True)
    for j in range(2):
        for i in range(7):
            s.rect(13 + 97 * i, 238 + 48 * j, 90, 36, '#ffffff', GREY, 1.3, 5)
    return s


def clay(t, num):
    s = Sheet(700, 250)
    s.line(60, 196, 660, 196, INK, 2.4)
    s.add(person('alice', 130, 196, 1.3, 1, 8))
    s.path('M 346 104 C 404 88 404 176 338 160', fill='none', stroke=CLAY, width=17)
    s.add(f'<path d="M 256 82 L 350 82 L 338 188 C 330 197 276 197 268 188 Z" fill="{CLAY}" stroke="{INK}" stroke-width="1.8"/>')
    s.add(f'<ellipse cx="303" cy="82" rx="47" ry="13" fill="#8f5a35" stroke="{INK}" stroke-width="1.8"/>')
    s.arrow(424, 138, 488, 138, GREY, 3)
    s.text(456, 124, '?', size=26, bold=True)
    s.add(f'<ellipse cx="582" cy="166" rx="62" ry="20" fill="none" stroke="{INK}" stroke-width="25"/><ellipse cx="582" cy="166" rx="62" ry="20" fill="none" stroke="{CLAY}" stroke-width="21"/>')
    s.text(312, 226, t['eighth'], size=16)
    s.text(582, 226, t['ring'], size=16)
    return s


def draw(lang, t, num):
    for i, make in enumerate((scraps, boxes, balloon, tear, row, cups, clay)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
