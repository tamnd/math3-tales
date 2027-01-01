"""The pictures of 4.3: ten captains, ten bags that are too light, and an eraser."""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))

import kit
from landing import WOOD
from lighthouse import PAPER, RUST, card, crate, guest, mint, opened, roll, room, tin
from peppermint import bag, captain, counter, eraser, open_bag, paper
from sheet import Sheet, both
from sums import ALL, BOATS, LEFT, OLIVER, RIGHT, pieces

TEXT = {
    'en': dict(
        bag1='the first bag', bag2='the second bag', shared='for ten boats', each='for each boat',
        t1='Ten captains behind the counter, each with an open bag in front of him. They look down into their bags.', t2='A paper on which 4050 stood. Both zeros are rubbed out, and an eraser lies beside it.',
        t3='Yola looks at a shelf with three crates and six tins. Oliver looks the other way.', t4='An open crate with ten tins, and the heads of ten captains under it', t5='An open roll with ten peppermints, and the heads of ten captains under it',
        t6='The first bag with four rolls and five singles, and the second bag with four tins and five singles', t7='An open crate: ten tins in two columns, and in each tin ten rolls',
        t8='A very short eraser beside a paper with 405 for each boat on an empty counter', t9='Three cards above: a crate and two rolls. Three empty cards below.'),
    'vi': dict(
        bag1='túi lúc đầu', bag2='túi bây giờ', shared='cho mười thuyền', each='cho mỗi thuyền',
        t1='Mười thuyền trưởng đứng sau quầy, trước mặt mỗi người có một túi mở miệng. Ai cũng nhìn xuống túi mình.', t2='Tờ giấy trước đó ghi 4050. Cả hai chữ số 0 đã bị tẩy mất, bên cạnh là một cục tẩy.',
        t3='Cô Yola nhìn lên cái kệ có ba thùng và sáu hộp. Oliver nhìn đi chỗ khác.', t4='Một thùng mở ra có mười hộp, phía dưới là mười thuyền trưởng', t5='Một thỏi mở ra có mười viên kẹo, phía dưới là mười thuyền trưởng',
        t6='Túi lúc đầu có bốn thỏi và năm viên rời, túi bây giờ có bốn hộp và năm viên rời', t7='Một thùng mở ra: mười hộp xếp thành hai cột, trong mỗi hộp có mười thỏi',
        t8='Một cục tẩy còn rất ngắn cạnh tờ giấy ghi 405 cho mỗi thuyền trên mặt quầy trống', t9='Ba tấm thẻ ở trên: một thùng và hai thỏi. Ba tấm thẻ trống ở dưới.'),
}


def heads(s, y, mood, k=.98, down=False):
    for i in range(BOATS):
        s.add(captain(44 + 68 * i, y, k, i, mood if mood == 1 else -(i % 3 == 1), down))


def draw(lang, t, num):
    assert ALL == 4050 and OLIVER == 45 and RIGHT == 405

    s = Sheet(700, 330)
    room(s, 200, 250, None)
    for i in range(BOATS):
        s.rect(20 + 68 * i, 158, 48, 60, ('#26365e', '#2f6b5e', '#7a3b2e', '#4a5560', '#5b4a7c')[i % 5], r=12)
    heads(s, 152, 0, down=True)
    counter(s, 0, 236, 700, 80)
    for i in range(BOATS):
        s.add(open_bag(44 + 68 * i, 235, .86))
    s.save('01', lang, t['t1'])

    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#dcbb8c')
    for y in (72, 150, 228):
        s.line(0, y, 700, y, '#c29c68', 2)
    paper(s, 90, 40, 380, 220)
    for i, d in enumerate(str(ALL)):
        x = 155 + 84 * i
        if d == '0':
            s.add(f'<ellipse cx="{x}" cy="122" rx="38" ry="46" fill="#d9d2c6" opacity=".75"/>')
            s.text(x, 150, d, '#cbc3b5', size=84, bold=True)
            for j in range(4):
                s.line(x - 34 + 7 * j, 92 + 17 * j, x + 26 + 3 * j, 82 + 19 * j, '#fffdf7', 6)
        else:
            s.text(x, 150, d, size=84, bold=True)
    s.text(280, 226, t['shared'], size=30, bold=True)
    s.add(eraser(570, 130, 1.3, -24))
    for x, y in ((240, 186), (262, 178), (420, 184), (442, 176), (500, 196), (520, 176), (404, 176)):
        s.add(f'<path d="M{x} {y} q5 -5 9 0 q-3 5 -9 0 Z" fill="#b06a5c"/>')
    s.save('02', lang, t['t2'])

    s = Sheet(700, 400)
    room(s, 200, 290, None)
    for y in (190, 350):
        s.rect(230, y, 450, 14, WOOD, '#5b4a3a', 2.4, r=3)
    s.rect(224, 50, 12, 318, WOOD, '#5b4a3a', 2.4)
    s.rect(674, 50, 12, 318, WOOD, '#5b4a3a', 2.4)
    crates, tins, _, _ = pieces(LEFT)
    for i in range(crates):
        s.add(crate(320 + 136 * i, 190, 1.1))
    for i in range(tins):
        s.add(tin(280 + 71 * i, 350, .88))
    s.add(kit.person('oliver', 54, 372, 1.3, -1), guest('yola', 152, 368, 1.45, 1, 30))
    s.save('03', lang, t['t3'])

    for name, kind in (('04', 'crate'), ('05', 'roll')):
        s = Sheet(700, 380)
        s.rect(0, 0, 700, 380, '#dff0e0')
        s.add(opened(kind, 350, 236, 1.7))
        heads(s, 358, 0)
        s.save(name, lang, t['t4' if kind == 'crate' else 't5'])

    s = Sheet(700, 430)
    for x, words, number in ((176, t['bag1'], OLIVER), (524, t['bag2'], RIGHT)):
        s.rect(x - 164, 12, 328, 406, '#fff8e6', r=16)
        s.add(bag(x, 130, 1.4))
        s.text(x, 168, words, size=23, bold=True)
        s.line(x - 140, 388, x + 140, 388, '#5b4a3a', 3)
        _, a, b, c = pieces(number)
        for i in range(a):
            s.add(tin(x - 110 + 82 * (i % 2), 384 - 68 * (i // 2), 1.06))
        for i in range(b):
            s.add(roll(x - 84, 384 - 32 * i, 1.06))
        for i in range(c):
            s.add(mint(x + 62 + 30 * (i % 3), 384 - 30 * (i // 3), 1.15))
        assert a + b + c == 9
    s.save('06', lang, t['t6'])

    s = Sheet(700, 470)
    s.rect(14, 14, 672, 442, '#dcbb8c', '#5b4a3a', 6, r=3)
    n = 0
    for i in range(10):
        x, y = 30 + 326 * (i % 2), 28 + 84 * (i // 2)
        s.rect(x, y, 314, 76, '#c3d0d6', '#5b6a72', 2.4, r=9)
        for j in range(10):
            s.add(roll(x + 33 + 62 * (j % 5), y + 34 + 34 * (j // 5), .66))
            n += 1
    assert n * 10 == 1000
    s.save('07', lang, t['t7'])

    s = Sheet(700, 280)
    room(s, 200, 130, None)
    counter(s, 20, 220, 660, 50)
    paper(s, 184, 62, 222, 118)
    s.text(295, 126, str(RIGHT), size=62, bold=True)
    s.text(295, 162, t['each'], size=23, bold=True)
    s.rect(180, 180, 230, 40, '#a97c48', '#5b4a3a', 2)
    s.add(eraser(490, 200, 1.3, 0, 40))
    s.save('08', lang, t['t8'])

    s = Sheet(700, 360)
    for i, kind in enumerate(('crate', 'roll', 'roll')):
        x = 200 + i * 150
        s.add(card(kind, x, 152, 1.08))
        s.arrow(x, 162, x, 198, RUST, 4, head=16)
        s.rect(x - 54, 208, 108, 136, '#fffdf7', PAPER, 2.4, r=10)
        s.text(x, 290, '?', size=42, bold=True)
    s.save('09', lang, t['t9'])


if __name__ == '__main__':
    both(draw, TEXT)
