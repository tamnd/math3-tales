"""The pictures of 4.4: thirty sailors, rows of ten, and twelve of something."""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))

import kit
from landing import head, waves
from lighthouse import RUST, crate, guest, roll, room, tin
from peppermint import captain, counter, paper, sailor
from sheet import Sheet, both
from sums import CRATES, ROLLS, ROWER_ROWS, ROWS, SAILORS, TINS, TINS_FOR_ROWERS

TEXT = {
    'en': dict(
        each='for each', t1='Thirty sailors crowd together in front of the counter. Beside them are four tins: that is what each one wants.', t2='Ten sailors in a row, and above each of them one tin',
        t3='Ten sailors in a row with four tins above each. Each of the four rows of ten tins has an arrow to a crate.', t4='Three rows of ten sailors, and beside each row four crates',
        t5="Five rows of ten rowers, seen from above. Each one wants four rolls. On Alice's paper stands 200.", t6='Five rows of ten rowers, and beside each row four tins',
        t7='A captain with a paper that says 11 970. Thirty sailors look out to sea, and each one has a round cheek.', t8='Squared paper: two rows of ten crosses, and a frame with a question mark beside each row'),
    'vi': dict(
        each='mỗi người', t1='Ba mươi thủy thủ chen chúc trước quầy. Bên cạnh là bốn cái hộp: mỗi người muốn mua chừng ấy.', t2='Mười thủy thủ đứng thành một hàng, phía trên mỗi người có một hộp',
        t3='Mười thủy thủ đứng thành một hàng, phía trên mỗi người có bốn hộp. Mỗi dãy mười hộp có một mũi tên chỉ sang một cái thùng.', t4='Ba hàng thủy thủ, mỗi hàng mười người, cạnh mỗi hàng có bốn thùng',
        t5='Năm hàng tay chèo nhìn từ trên xuống, mỗi hàng mười người. Mỗi người muốn bốn thỏi. Tờ giấy của Alice ghi 200.', t6='Năm hàng tay chèo, mỗi hàng mười người, cạnh mỗi hàng có bốn hộp',
        t7='Một thuyền trưởng cầm tờ giấy ghi 11 970. Ba mươi thủy thủ nhìn ra biển, má người nào cũng phồng lên.', t8='Giấy kẻ ô: hai hàng dấu nhân, mỗi hàng mười dấu, cạnh mỗi hàng có một khung ghi dấu hỏi'),
}


def draw(lang, t, num):
    s = Sheet(700, 440)
    room(s, 200, 330, None)
    crowd = []
    for r, (m, y) in enumerate(((9, 196), (11, 272), (10, 350))):
        for i in range(m):
            crowd.append((y + (-20, 6, -8, 14)[(i * 5 + r * 3) % 4], 34 + 420 / (m - 1) * i + (-9, 8, 3, -4)[(i * 3 + r) % 4], len(crowd)))
    assert len(crowd) == SAILORS
    for y, x, i in sorted(crowd):
        s.rect(x - 17, y - 2, 34, 62, '#fffdf7', '#1d2533', 2, r=6)
        for u in (14, 26, 38):
            s.line(x - 16, y + u, x + 16, y + u, '#2f63a8', 4)
        s.add(sailor(x, y, .88, i))
    s.add(guest('yola', 596, 372, 1.3, -1))
    counter(s, 496, 356, 200, 66)
    for i in range(TINS):
        s.add(tin(546 + 76 * (i % 2), 126 - 62 * (i // 2), .9))
    s.text(584, 156, t['each'], size=24, bold=True)
    s.save('01', lang, t['t1'])

    s = Sheet(700, 230)
    s.rect(0, 0, 700, 230, '#dff0e0')
    for i in range(10):
        s.add(tin(44 + 68 * i, 96, .8))
        s.add(sailor(44 + 68 * i, 196, 1.04, i))
    s.save('02', lang, t['t2'])

    s = Sheet(700, 450)
    s.rect(0, 0, 700, 450, '#dff0e0')
    for j in range(TINS):
        y = 84 + 84 * j
        s.rect(8, y - 62, 544, 72, '#fff8e6', '#c9b88f', 2, r=10)
        for i in range(10):
            s.add(tin(35 + 54 * i, y, .68))
        s.arrow(556, y - 26, 596, y - 26, RUST, 4, head=16)
        s.add(crate(648, y + 6, .82))
    for i in range(10):
        s.add(sailor(35 + 54 * i, 432, .94, i))
    s.save('03', lang, t['t3'])

    s = Sheet(700, 310)
    s.rect(0, 0, 700, 310, '#dff0e0')
    n = 0
    for j in range(ROWS):
        y = 92 + 96 * j
        s.line(8, y + 14, 692, y + 14, '#a9cfae', 2)
        for i in range(10):
            s.add(sailor(24 + 37 * i, y, .68, i + 10 * j))
        for i in range(TINS):
            s.add(crate(424 + 78 * i, y + 4, .67))
            n += 1
    assert n == CRATES
    s.save('04', lang, t['t4'])

    def rowers(y):
        for j in range(ROWER_ROWS):
            for i in range(10):
                s.add(head(30 + 38 * i, y + 58 * j, 1, i * 3 + j * 2))

    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#dcbb8c')
    for y in (66, 132, 198, 264):
        s.line(0, y, 700, y, '#c29c68', 2)
    rowers(50)
    s.rect(414, 22, 122, 176, '#fff8e6', '#c9b88f', 2, r=12)
    for i in range(ROLLS):
        s.add(roll(475, 64 + 30 * i, 1))
    s.text(475, 184, t['each'], size=22, bold=True)
    s.add(kit.person('alice', 626, 312, 1.45, -1))
    paper(s, 414, 222, 130, 80, ['200'], size=48)
    s.save('05', lang, t['t5'])

    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#dff0e0')
    rowers(50)
    n = 0
    for j in range(ROWER_ROWS):
        for i in range(ROLLS):
            s.add(tin(446 + 70 * i, 74 + 58 * j, .78))
            n += 1
    assert n == TINS_FOR_ROWERS
    s.save('06', lang, t['t6'])

    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#dff0f4')
    s.rect(0, 110, 700, 80, '#9dcbd8')
    waves(s, [(40 + 90 * i, 132 + 18 * (i % 2)) for i in range(8)])
    s.rect(0, 186, 700, 174, '#d9cfbd')
    s.rect(64, 236, 84, 130, '#26365e', '#1d2533', 2.4, r=18)
    s.add(captain(106, 240, 1.5, 4, -1))
    paper(s, 20, 268, 172, 64, ['11\u2009970'], size=38)
    for j in range(3):
        for i in range(10):
            x = 226 + 48 * i + 12 * (j % 2)
            s.add(sailor(x, 200 + 68 * j, .86, i + 10 * j, True))
    s.save('07', lang, t['t7'])

    s = Sheet(700, 230)
    s.rect(0, 0, 700, 230, '#fffef9')
    for i in range(15):
        s.line(20 + 46 * i, 10, 20 + 46 * i, 220, '#c6dbe6', 1.6)
    for j in range(5):
        s.line(20, 18 + 46 * j, 664, 18 + 46 * j, '#c6dbe6', 1.6)
    for y in (87, 179):
        for i in range(10):
            s.text(43 + 46 * i, y + 11, '×', size=36, bold=True)
        s.rect(488, y - 36, 168, 66, '#fff8e6', RUST, 3, r=6)
        s.text(572, y + 11, '?', size=38, bold=True)
    s.save('08', lang, t['t8'])


if __name__ == '__main__':
    both(draw, TEXT)
