"""The pictures of S4 1.4: a rope with ten equal spaces and a red peg, and a card at the top that the cat turns round."""
# ruff: noqa: E501
import sys
from pathlib import Path

import kit
from landing import CREAM, GOLD, INK, RUST, WOOD, cloud
from lighthouse import MINT, guest, wall
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from thousand import big, broom, card, group, knot_rope, little_tower, mouth, peg  # noqa: E402

SPACES, SWEPT, TOP, OTHER, NEXT = 10, 3500, 10000, 1000000, 100000
AT = SWEPT * SPACES / TOP
LATE = 9400
LATER = LATE + 1000
assert AT == 3.5 and AT * OTHER / SPACES == 350000 and LATER == 10400 and LATER * SPACES / TOP > SPACES and LATER * SPACES / NEXT == 1.04

TEXT = {
    'en': dict(pity='Vesta stands before a tub of warm water; the man with the hat brings a cushion and the tall man brings a jug; behind them a rope with eleven knots hangs on the wall, with the card 1 000 000 at its top knot and a red peg',
               monday='The rope on Monday: at the top knot hangs the card 10 000, at the lowest knot the card 0; Vesta holds the red peg in the middle between the third and the fourth knot above the 0',
               tuesday='The rope on Tuesday: at the top knot hangs the card 1 000 000; the red peg is where it was; Oliver looks up, and one space has a question mark', both='Two ropes with the red peg at the same height; on one each knot is 1000 more, up to 10 000, on the other each knot is 100 000 more, up to 1 000 000',
               cat='Euclid sits on a shelf beside the top knot and strikes the card with his paw; one side of the card says 10 000, the other side 1 000 000', late='The rope with the card 10 000; the red peg is at 9400, and beside it stands the whole lighthouse with 1000 steps',
               over='The rope with the card 100 000; the red peg is a little above the first knot; the man with the hat carries his cushion away', home='A string with eleven clothes pegs, a red paper arrow in the middle between two of them, and the cards 0, 1000 and 100 000',
               mo='Monday', tu='Tuesday', steps='1000 steps'),
    'vi': dict(pity='Bác Vesta đứng trước chậu nước ấm; người đàn ông đội mũ mang gối tới, người đàn ông cao lớn xách bình nước; phía sau, trên tường treo sợi dây có mười một cái nút, nút trên cùng có tấm thẻ 1 000 000 và trên dây có chiếc kẹp đỏ',
               monday='Sợi dây hôm thứ Hai: nút trên cùng có tấm thẻ 10 000, nút dưới cùng có tấm thẻ 0; bác Vesta cầm chiếc kẹp đỏ ở chính giữa nút thứ ba và nút thứ tư phía trên số 0',
               tuesday='Sợi dây hôm thứ Ba: nút trên cùng có tấm thẻ 1 000 000; chiếc kẹp đỏ vẫn ở chỗ cũ; Oliver ngước nhìn, bên cạnh một khoảng dây có dấu hỏi', both='Hai sợi dây có chiếc kẹp đỏ cao bằng nhau; trên dây thứ nhất, cứ qua mỗi nút lại thêm 1000, lên đến 10 000; trên dây thứ hai, cứ qua mỗi nút lại thêm 100 000, lên đến 1 000 000',
               cat='Euclid ngồi trên giá gỗ cạnh nút trên cùng, lấy chân khều tấm thẻ; một mặt thẻ ghi 10 000, mặt kia ghi 1 000 000', late='Sợi dây có tấm thẻ 10 000; chiếc kẹp đỏ ở số 9400, bên cạnh là cả ngọn hải đăng 1000 bậc',
               over='Sợi dây có tấm thẻ 100 000; chiếc kẹp đỏ ở cao hơn nút đầu tiên một chút; người đàn ông đội mũ ôm gối đi về', home='Một sợi dây có mười một chiếc kẹp phơi quần áo, mũi tên giấy đỏ ở chính giữa hai chiếc kẹp, và ba tấm thẻ 0, 1000 và 100 000',
               mo='Thứ Hai', tu='Thứ Ba', steps='1000 bậc'),
}

HAT = ('dealer', dict(hair='#3f4a5c'))
TALL = ('magnus', dict(coat='#5a6b8c', hair='#7b4b2a'))


def cushion(x, y, k=1.0, turn=0):
    return group(x, y, k, '<path d="M-34 -18 Q0 -26 34 -18 Q42 0 34 18 Q0 26 -34 18 Q-42 0 -34 -18 Z" fill="#c9566b"/><circle r="4" fill="#f6ead0"/><path d="M-26 -12 L-5 -2 M26 -12 L5 -2 M-26 12 L-5 2 M26 12 L5 2" stroke-width="1.4"/>', turn)


def tub(x, y, k=1.0):
    """A tub of warm water, (x, y) is the middle of its foot."""
    steam = ''.join(f'<path d="M{u} -62 q-9 -11 0 -22 q9 -11 0 -22" fill="none" stroke="#9fb9c0" stroke-width="3.5"/>' for u in (-24, 0, 24))
    return group(x, y, k, steam + '<path d="M-56 -46 L-44 0 H44 L56 -46 Z" fill="#c98f4e"/><ellipse cy="-46" rx="56" ry="11" fill="#bfe0ea"/><path d="M-52 -30 H52 M-47 -12 H47" stroke="#6b4a22" stroke-width="4"/>')


def jug(x, y, k=1.0):
    return group(x, y, k, '<path d="M15 -34 q22 2 14 24 q-4 10 -15 10" fill="none" stroke-width="5"/><path d="M-16 -44 L-20 -50 L16 -46 Q12 -34 20 -14 Q22 4 0 4 Q-22 4 -20 -14 Q-12 -34 -16 -44 Z" fill="#5686b0"/>')


def front(s, ground):
    wall(s, bottom=ground)
    s.rect(0, ground, s.w, s.h - ground, WOOD, INK, 2)


def draw(lang, t, num):
    # 1: the pity
    s = Sheet(700, 470)
    front(s, 380)
    s.rect(528, 14, 160, 366, '#fffaf0', '#b79a6a', 2)
    at = knot_rope(s, 550, 44, 31, k=.8, over=30)
    card(s, *at(SPACES), big(OTHER), 18)
    s.add(peg(*at(AT), .7))
    s.add(guest('vesta', 300, 420, 1.75, -1, -30), mouth(300, 420, 1.75, -1, 124, 'oh'), tub(194, 452, 1))
    s.add(kit.person(HAT, 84, 440, 1.75, 1, 12), cushion(152, 300, .95, -8))
    s.add(jug(398, 318, 1), kit.person(TALL, 470, 440, 1.85, -1, -50))
    s.save('01', lang, t['pity'])

    # 2: Monday
    s = Sheet(700, 520)
    front(s, 490)
    s.rect(250, 14, 250, 452, '#fffaf0', '#b79a6a', 2)
    at = knot_rope(s, 300, 54, 38, over=40)
    card(s, *at(SPACES), big(TOP), 28)
    card(s, *at(0), '0', 28)
    s.add(peg(*at(AT), 1.3), guest('vesta', 482, 506, 1.9, -1, 30))
    s.rect(28, 30, 190, 46, CREAM, INK, 2, r=5)
    s.text(123, 62, t['mo'], size=26, bold=True)
    s.add(broom(110, 380, 1.3, 10))
    s.save('02', lang, t['monday'])

    # 3: Tuesday
    s = Sheet(700, 520)
    front(s, 490)
    s.rect(250, 14, 320, 452, '#fffaf0', '#b79a6a', 2)
    at = knot_rope(s, 300, 54, 38, over=40)
    card(s, *at(SPACES), big(OTHER), 28)
    card(s, *at(0), '0', 28)
    s.add(peg(*at(AT), 1.3))
    (a, b), (_, c) = at(7), at(6)
    s.path(f'M{a + 20} {b + 2} H{a + 34} V{c - 2} H{a + 20}', stroke=RUST, width=3.5)
    s.text(a + 46, (b + c) / 2 + 13, '= ?', RUST, 'start', 36, bold=True)
    s.rect(28, 30, 190, 46, CREAM, INK, 2, r=5)
    s.text(123, 62, t['tu'], size=26, bold=True)
    s.add(kit.person('oliver', 130, 506, 2, 1, 50), kit.person('alice', 634, 506, 2, -1, -50))
    s.save('03', lang, t['tuesday'])

    # 4: both ropes
    s = Sheet(700, 540)
    s.rect(0, 0, 700, 540, '#fffaf0')
    for x, top in ((150, TOP), (470, OTHER)):
        at = knot_rope(s, x, 60, 44, over=50, k=1.1)
        for i in range(SPACES + 1):
            n = top * i // SPACES
            a, b = at(i)
            if i == SPACES:
                card(s, a, b, big(n), 27)
            else:
                s.text(a + 24, b + 9, big(n), size=26, at='start', bold=True)
        s.add(peg(*at(AT), 1.25, side=-1))
    s.line(28, at(AT)[1], 672, at(AT)[1], '#d96a5f', 2.5, '4 8')
    s.save('04', lang, t['both'])

    # 5: the cat
    s = Sheet(700, 400)
    wall(s)
    s.rect(30, 250, 210, 16, WOOD, INK, 2.2)
    s.path('M56 266 V300 L90 266 M214 266 V300 L180 266', stroke=INK, width=4)
    s.add(kit.cat(138, 250, 2.3))
    s.line(158, 204, 252, 176, '#26241f', 16)
    s.dot(256, 175, '#26241f', 11)
    from landing import rope
    rope(s, 'M300 0 V400', 1.6)
    for y in (150, 330):
        s.add(f'<ellipse cx="300" cy="{y}" rx="19" ry="15" fill="#e9cf97" stroke="#7a5a2c" stroke-width="3"/><path d="M287 {y + 6} Q300 {y - 13} 313 {y - 4}" fill="none" stroke="#7a5a2c" stroke-width="3"/>')
    s.line(312, 150, 372, 104, '#7a5a2c', 3)
    s.line(312, 150, 372, 270, '#7a5a2c', 3)
    for y, n, colour in ((104, TOP, CREAM), (270, OTHER, MINT)):
        s.rect(372, y - 46, 258, 92, colour, INK, 2.6, r=8)
        s.text(501, y + 18, big(n), size=50, bold=True)
    s.arrow(652, 88, 652, 290, RUST, 5, head=18)
    s.arrow(652, 250, 652, 86, RUST, 5, head=18)
    s.save('05', lang, t['cat'])

    # 6: one staircase more
    s = Sheet(700, 520)
    s.rect(0, 0, 700, 520, '#dff0f4')
    s.add(cloud(590, 70, 1.2))
    s.rect(0, 480, 700, 40, '#d9cfbd')
    s.line(0, 480, 700, 480, INK, 2)
    s.rect(40, 0, 300, 480, '#fffaf0', '#b79a6a', 2)
    at = knot_rope(s, 130, 110, 33, k=.95, over=110)
    card(s, *at(SPACES), big(TOP), 28)
    card(s, *at(0), '0', 28)
    s.add(peg(*at(LATE * SPACES / TOP), 1.15, side=-1))
    little_tower(s, 560, 480, 330, 52, 1)
    s.text(414, 330, '+', size=70, bold=True)
    s.rect(478, 76, 164, 44, GOLD, INK, 2.2, r=5)
    s.text(560, 107, t['steps'], size=26, bold=True)
    s.save('06', lang, t['late'])

    # 7: a greater card
    s = Sheet(700, 520)
    front(s, 490)
    s.rect(90, 14, 300, 452, '#fffaf0', '#b79a6a', 2)
    at = knot_rope(s, 200, 54, 38, over=40)
    card(s, *at(SPACES), big(NEXT), 30)
    card(s, *at(0), '0', 30)
    s.add(peg(*at(LATER * SPACES / NEXT), 1.3, side=-1))
    s.add(kit.person(HAT, 540, 506, 2, 1, 10), cushion(618, 348, 1.05, -8))
    s.save('07', lang, t['over'])

    # 8: at home
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#cfe2e3')
    s.path('M0 96 H700', stroke='#8a6a3a', width=5)
    x = lambda i: 60 + i * 58                                                     # noqa: E731
    for i in range(SPACES + 1):
        s.rect(x(i) - 8, 74, 16, 62, '#d9b27a', INK, 2, r=3)
        s.line(x(i), 104, x(i), 136, INK, 1.6)
        s.line(x(i) - 8, 92, x(i) + 8, 92, '#8a8f94', 4)
    m = (x(2) + x(3)) / 2
    s.poly([(m, 100), (m - 20, 140), (m - 8, 140), (m - 8, 196), (m + 8, 196), (m + 8, 140), (m + 20, 140)], fill='#d3493d', stroke=INK, width=2.2)
    for u, w, n, colour in ((x(0), 46, 0, CREAM), (594, 118, 1000, CREAM), (560, 178, NEXT, '#cfe8c8')):
        v = 156 if n != NEXT else 262
        s.rect(u - w / 2, v, w, 56, colour, INK, 2.2, r=5)
        s.text(u, v + 40, big(n), size=36, bold=True)
    s.line(x(10), 136, x(10), 156, INK, 2)
    s.line(x(0), 136, x(0), 156, INK, 2)
    s.save('08', lang, t['home'])


if __name__ == '__main__':
    both(draw, TEXT)
