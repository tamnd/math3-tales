"""The pictures of 4.2: the hatch that gives ten for one, and a hundred boats."""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))

import kit
from landing import waves
from lighthouse import RED, RUST, bubble, crate, guest, mint, packs, quay, roll, room, tin
from peppermint import bag, hatch, table, tiny_boat
from sheet import Sheet, both
from sums import BAG, BOATS, ROLLS, SINGLES
from sums import hatch as times

SAILS = (RED, '#3f78b5', '#edc03e', '#5f8f5b', '#8161ab')

TEXT = {
    'en': dict(
        ten='× 10', first='first', second='second', start='the bag', achoo=['Achoo!'],
        t1='The hatch in the wall. One peppermint lies at the left flap. At the right flap there is a question mark.', t2='A bag with four rolls and five singles, and a hundred boats in ten rows of ten',
        t3='At the right flap stand four tins and five rolls', t4='Ten bags at the left of the hatch. To the right of it each bag has a row of ten bags.',
        t5='Three boards: four rolls and five singles, then four tins and five rolls, then four crates and five tins', t6='Four blocks of ten crates and one pile of five crates fill the whole room, and Yola looks over them',
        t7='Boats sail away from the quay, and two gulls sneeze', t8='A cardboard box with a flap on the left and on the right. One child pushes cards in, and another child sits behind the box.'),
    'vi': dict(
        ten='× 10', first='lần một', second='lần hai', start='túi kẹo', achoo=['Hắt xì!'],
        t1='Ô cửa trong tường. Ở cửa bên trái có một viên kẹo, ở cửa bên phải có dấu hỏi.', t2='Một túi có bốn thỏi và năm viên rời, cùng một trăm con thuyền xếp thành mười hàng, mỗi hàng mười chiếc',
        t3='Ở cửa bên phải có bốn hộp và năm thỏi', t4='Bên trái ô cửa có mười túi. Bên phải, mỗi túi có một dãy mười túi.',
        t5='Ba tấm ván: bốn thỏi và năm viên rời, rồi bốn hộp và năm thỏi, rồi bốn thùng và năm hộp', t6='Bốn khối, mỗi khối mười cái thùng, và một chồng năm cái thùng chật kín căn phòng. Cô Yola ngó qua phía trên.',
        t7='Những con thuyền rời bến, còn hai con chim biển thì hắt hơi', t8='Một cái hộp bìa có cánh bên trái và cánh bên phải. Một bạn đẩy thẻ vào, một bạn ngồi sau cái hộp.'),
}


def gull(x, y, k=1.0, look=1):
    """A gull that stands on a post, 64 wide. (x, y) is between its feet."""
    return (f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke="#2b2b2b" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><path d="M-4 0 V-14 M6 0 V-14" stroke="#d9730d" stroke-width="3"/>'
            '<path d="M-44 -22 Q-20 -46 4 -38 Q8 -60 24 -60 Q38 -58 36 -44 Q34 -14 4 -12 Q-20 -10 -44 -22 Z" fill="#fff"/><path d="M-46 -24 Q-22 -42 6 -30 Q-10 -14 -46 -24 Z" fill="#aab4b8"/>'
            '<path d="M36 -52 L54 -54 L36 -46 Z M35 -44 L50 -38 L34 -40 Z" fill="#edc03e"/><path d="M20 -52 l8 3 l-8 3" fill="none"/></g>')


def draw(lang, t, num):
    assert BAG == 45 and BOATS == 100

    s = Sheet(700, 380)
    room(s, 200, 250, None)
    hatch(s, 350, 290, t['ten'], 190, 290)
    s.add(guest('yola', 90, 330, 1.3, 1, 12), mint(228, 264, 1.5))
    s.rect(458, 212, 50, 52, '#fffdf7', '#2b2b2b', 2.2, r=8)
    s.text(483, 250, '?', size=34, bold=True)
    s.arrow(150, 120, 232, 120, RUST, 5, head=18)
    s.arrow(468, 120, 550, 120, RUST, 5, head=18)
    s.add(kit.person('alice', 600, 335, 1.3, -1, 10))
    s.save('01', lang, t['t1'])

    s = Sheet(700, 430)
    s.rect(270, 0, 430, 430, '#9dcbd8')
    for i in range(BOATS):
        s.add(tiny_boat(304 + 40 * (i % 10), 44 + 41.5 * (i // 10), .98, SAILS[i // 10 % 5]))
    s.rect(0, 0, 268, 430, '#dff0e0')
    s.line(269, 0, 269, 430, '#5b4a3a', 3)
    s.add(bag(134, 150, 1.55))
    table(s, 20, 340, 228, 50)
    p = packs(s, 34, 338, rolls=ROLLS, mints=SINGLES, k=1.1, gap=26)
    assert len(p['roll']) == 4 and len(p['mint']) == 5
    s.save('02', lang, t['t2'])

    s = Sheet(700, 360)
    room(s, 200, 250, None)
    hatch(s, 190, 300, t['ten'], 180, 300)
    table(s, 318, 274, 366, 60)
    s.arrow(18, 130, 86, 130, RUST, 5, head=16)
    s.arrow(294, 130, 356, 130, RUST, 5, head=18)
    p = packs(s, 336, 272, tins=ROLLS, rolls=SINGLES, k=.92)
    assert len(p['tin']) == 4 and len(p['roll']) == 5 and times(BAG) == 450
    s.save('03', lang, t['t3'])

    s = Sheet(700, 560)
    s.rect(0, 0, 700, 560, '#dff0e0')
    s.rect(112, 14, 96, 532, '#ead9b6', '#5b4a3a', 3)
    s.rect(122, 252, 76, 50, '#f4ecd8', '#d9a63a', 4, r=8)
    s.text(160, 287, t['ten'], size=25, bold=True)
    for i in range(10):
        y = 62 + 53 * i
        s.add(bag(44, y, .56))
        s.arrow(72, y - 20, 104, y - 20, RUST, 3.4, head=12)
        s.rect(222, y - 46, 466, 49, '#fff8e6' if i % 2 else '#fdf3d0', r=8)
        for j in range(10):
            s.add(bag(248 + 46 * j, y, .56))
    s.save('04', lang, t['t4'])

    s = Sheet(700, 620)
    s.rect(0, 0, 700, 620, '#dff0e0')
    base = (140, 320, 592)
    for i, y in enumerate(base):
        s.rect(120, y, 560, 14, '#dcbb8c', '#5b4a3a', 2.4, r=3)
        if i:
            s.arrow(62, base[i - 1] + 18, 62, y - 34, RUST, 6, head=22)
            s.text(62, y - 6, t[('', 'first', 'second')[i]], size=21, bold=True)
    s.text(62, 134, t['start'], size=21, bold=True)
    for j in range(ROLLS):
        s.add(roll(178 + 72 * j, 138, .74), tin(178 + 72 * j, 318, .86), crate(170 + 78 * j, 590, .68))
    for j in range(SINGLES):
        s.add(mint(474 + 44 * j, 138, 1.3), roll(560, 318 - 32 * j, .9), tin(520 + 62 * (j % 3) + 31 * (j // 3), 590 - 50 * (j // 3), .7))
    assert times(BAG, 2) == 4500
    s.save('05', lang, t['t5'])

    s = Sheet(700, 430)
    room(s, 200, 300, (600, 62))
    s.add(guest('yola', 330, 246, 1.3, -1, 70))
    count = 0
    for column in range(9):                                  # four blocks of ten, and the five that were tins
        x = 48 + 69 * column + 9 * (column // 2) + (12 if column == 8 else 0)
        for row in range(5):
            s.add(crate(x, 424 - 56 * row, .64))
            count += 1
    assert count * 1000 == times(BAG, 3) == 45000
    s.save('06', lang, t['t6'])

    s = Sheet(700, 380)
    quay(s, 290, door_at=80)
    for i in range(18):
        s.add(tiny_boat(230 + 78 * (i % 6) + 30 * (i // 6 % 2), 242 + 16 * (i // 6), .8 + .25 * (i // 6), SAILS[i % 5]))
    waves(s, [(250, 264), (470, 262), (640, 268)], 2)
    for x in (330, 560):
        s.rect(x - 12, 310, 24, 62, '#a97c48', '#5b4a3a', 2.4, r=3)
    s.add(gull(330, 311, 1.1, -1), gull(560, 311, 1.1))
    bubble(s, 176, 96, 138, 52, (284, 246), t['achoo'], 24, shout=True)
    bubble(s, 540, 130, 138, 52, (604, 246), t['achoo'], 24, shout=True)
    s.save('07', lang, t['t7'])

    s = Sheet(700, 360)
    s.rect(0, 286, 700, 74, '#dcbb8c', '#5b4a3a', 2.4)
    s.add(kit.person('alice', 350, 222, 1.5, -1))
    s.add('<g stroke="#5b4a3a" stroke-width="3" stroke-linejoin="round"><path d="M220 130 H480 V318 H220 Z" fill="#cfa36c"/><path d="M220 130 L240 112 H500 L480 130 Z" fill="#e0bb85"/><path d="M480 130 L500 112 V300 L480 318 Z" fill="#b98f58"/>'
          '<path d="M220 226 L178 206 V296 L220 316 Z" fill="#e0bb85"/><path d="M500 210 L542 192 V280 L500 298 Z" fill="#e0bb85"/></g>')
    s.text(350, 238, t['ten'], size=42, bold=True)
    s.add(kit.person('oliver', 62, 340, 1.5, 1, 8))
    s.rect(112, 246, 52, 62, '#fffdf7', '#2b2b2b', 2, r=6)
    s.add(mint(138, 288, 1.1))
    s.arrow(118, 232, 168, 232, RUST, 4, head=14)
    s.rect(560, 246, 62, 62, '#fffdf7', '#2b2b2b', 2, r=6)
    s.add(roll(591, 288, .56))
    s.arrow(560, 232, 612, 232, RUST, 4, head=14)
    s.save('08', lang, t['t8'])


if __name__ == '__main__':
    both(draw, TEXT)
