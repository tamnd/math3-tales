"""The pictures of the workshop of Ten in a Roll."""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))

import kit
from lighthouse import DARK, LEAF, MINT, PAPER, RUST, card, crate, mint, packs, roll, tin
from peppermint import bag, coin, hatch, note, paper, tiny_boat
from sheet import Sheet, both
from sums import CARDS, EVENINGS, MORNING, NEXT, SLIPS, pieces

TEXT = {
    'en': dict(
        kinds=('crate', 'tin', 'roll', 'single'), letters=('A', 'B', 'C'), evening='evening', morning='morning', times='×', by='÷', m='m', each='for each boat',
        t1='Above lie three rolls and six singles. Below are four empty places with question marks.', t2='Sixteen cards on a table. Two of them lie open: 450 and 4050.',
        t3='A sheet with four columns for crates, tins, rolls and singles. In it lie two crates, three tins and four singles as cards.',
        t4='Three evenings. A: two tins and a roll. B: two rolls and a single. C: two tins and a single. In the morning there are two crates and a roll.',
        t5='At the left ten bags with three tins in front of each. At the right three bags with ten tins in front of each.', t6='Three slips: 20 × 40 = 800, 60 × 300 = 18 000, 50 × 60 = 300',
        t7='Five singles at the left of the hatch, and a question mark and five crates at the right. Seven tins stand in the lower row, and seven singles.', t8='Three rolls of ribbon with labels: 3 m, 250 cm and 30 cm',
        t9='A hundred small boats in ten rows of ten, and a bag with two rolls', t10='Three notes of a hundred, and Euclid the cat sitting on a heap of coins of ten', t11='Twenty-four boats: two rows of ten and four more'),
    'vi': dict(
        kinds=('thùng', 'hộp', 'thỏi', 'viên'), letters=('A', 'B', 'C'), evening='buổi tối', morning='buổi sáng', times='×', by=':', m='m', each='mỗi thuyền',
        t1='Phía trên có ba thỏi và sáu viên rời. Phía dưới là bốn chỗ trống có dấu hỏi.', t2='Mười sáu tấm thẻ trên bàn. Hai tấm đã lật: 450 và 4050.',
        t3='Tờ giấy chia bốn cột cho thùng, hộp, thỏi và viên rời. Trên đó có các thẻ: hai thùng, ba hộp và bốn viên rời.',
        t4='Ba buổi tối. A: hai hộp và một thỏi. B: hai thỏi và một viên rời. C: hai hộp và một viên rời. Buổi sáng có hai thùng và một thỏi.',
        t5='Bên trái có mười túi, trước mỗi túi là ba hộp. Bên phải có ba túi, trước mỗi túi là mười hộp.', t6='Ba mảnh giấy: 40 × 20 = 800, 300 × 60 = 18 000, 60 × 50 = 300',
        t7='Bên trái ô cửa có năm viên rời, bên phải có năm thùng. Ở hàng dưới có bảy hộp và bảy viên rời.', t8='Ba cuộn ruy băng có nhãn: 3 m, 250 cm và 30 cm',
        t9='Một trăm con thuyền nhỏ, xếp mười hàng, mỗi hàng mười chiếc, và một túi có hai thỏi', t10='Ba tờ tiền một trăm, và mèo Euclid ngồi trên một đống xu mười', t11='Hai mươi bốn con thuyền: hai hàng mười chiếc và bốn chiếc nữa'),
}
THING = (crate, tin, roll, mint)


def big(value):
    """A number with a thin space from 10 000 on."""
    return f'{value:,}'.replace(',', '\u2009') if value >= 10000 else str(value)


def wood(s, h):
    s.rect(0, 0, 700, h, '#dcbb8c')
    for y in range(70, h, 70):
        s.line(0, y, 700, y, '#c29c68', 2)


def lie(s, kind, n, x, y, k):
    """Up to nine things of one kind in rows of three round the middle x, with the lowest row on y."""
    wide, high = ((98, 82), (68, 58), (0, 28), (28, 27))[kind]
    for i in range(n):
        row = 1 if kind == 2 else 3
        m = min(row, n - i // row * row)
        s.add(THING[kind](x + k * wide * (i % row - (m - 1) / 2), y - k * high * (i // row), k))


def draw(lang, t, num):
    s = Sheet(700, 400)
    for c in range(4):
        x = 92 + 172 * c
        s.text(x, 32, t['kinds'][c], size=25, bold=True)
        s.rect(x - 78, 46, 156, 140, '#fff8e6', '#c9b88f', 2, r=10)
        s.rect(x - 78, 244, 156, 140, '#fffdf7', PAPER, 2.6, r=10)
        s.text(x, 332, '?', size=50, bold=True)
        lie(s, c, pieces(36)[c], x, 166, 1.1)
    s.arrow(350, 192, 350, 236, RUST, 7, head=20)
    s.save('01', lang, t['t1'])

    s = Sheet(700, 370)
    wood(s, 370)
    for i in range(16):
        x, y = 30 + 82 * (i % 8), 30 + 168 * (i // 8)
        value = {3: 450, 13: 4050}.get(i)
        s.rect(x, y, 68, 140, '#fffdf7' if value else PAPER, DARK, 2.4, r=8)
        if value:
            assert value in CARDS
            s.text(x + 34, y + 80, str(value), size=28, bold=True)
        else:
            s.add(mint(x + 34, y + 92, 1.9))
    s.save('02', lang, t['t2'])

    s = Sheet(700, 500)
    wood(s, 500)
    for c, n in enumerate(pieces(2304)):
        x = 96 + 169 * c
        s.rect(x - 84.5, 16, 169, 468, '#fffdf7', DARK, 2.4)
        s.rect(x - 84.5, 16, 169, 50, MINT, DARK, 2.4)
        s.text(x, 50, t['kinds'][c], size=25, bold=True)
        for i in range(n):
            s.add(card(('crate', 'tin', 'roll', 'mint')[c], x + (-38 if i % 2 == 0 else 38) * (n > 1), 176 + 104 * (i // 2), .7))
    s.save('03', lang, t['t3'])

    s = Sheet(700, 500)
    for i, e in enumerate(EVENINGS):
        x = 122 + 228 * i
        s.rect(x - 108, 12, 216, 210, '#26365e', DARK, 2, r=12)
        s.text(x, 46, f"{t['letters'][i]}: {t['evening']}", size=23, bold=True, colour='#ffffff')
        s.rect(x - 98, 196, 196, 14, '#c99b62', DARK, 2, r=3)
        _, a, b, c = pieces(e)
        p = packs(s, x - (88 if a and b else 72), 196, tins=a, rolls=b, mints=c, k=.66 if a and b else .8, gap=20)
        assert sum(len(v) for k, v in p.items() if k != 'end') == 3
    s.rect(110, 262, 480, 224, '#fff3cf', DARK, 2, r=12)
    s.text(350, 298, t['morning'], size=25, bold=True)
    s.rect(130, 454, 440, 16, '#c99b62', DARK, 2, r=3)
    a, _, b, _ = pieces(MORNING)
    packs(s, 170, 454, crates=a, rolls=b, k=1.05, gap=40)
    s.save('04', lang, t['t4'])

    s = Sheet(700, 420)
    for x, w in ((10, 300), (322, 368)):
        s.rect(x, 10, w, 400, '#fff8e6', '#c9b88f', 2, r=14)
    for i in range(10):
        x, y = 22 + 144 * (i // 5), 82 + 78 * (i % 5)
        s.add(bag(x + 20, y, .62))
        for j in range(3):
            s.add(tin(x + 54 + 31 * j, y, .4))
    for i in range(3):
        y = 128 + 128 * i
        s.add(bag(364, y, 1))
        for j in range(10):
            s.add(tin(426 + 54 * (j % 5), y - 48 * (1 - j // 5), .66))
    s.save('05', lang, t['t5'])

    s = Sheet(700, 200)
    wood(s, 200)
    for i, (a, b, c) in enumerate(SLIPS):
        a, b = (a, b) if lang == 'en' else (b, a)
        paper(s, 16 + 228 * i, 34, 212, 130, [f'{big(a)} × {big(b)}', f'= {big(c)}'], size=33)
    s.save('06', lang, t['t6'])

    s = Sheet(700, 470)
    for y in (226, 454):
        s.rect(8, y - 26, 684, 14, '#c99b62', DARK, 2, r=3)
        hatch(s, 350, y, '?')
    for i in range(5):
        s.add(mint(70 + 50 * (i % 3) + 25 * (i // 3), 200 - 46 * (i // 3), 1.8))
        s.add(crate(506 + 72 * (i % 3) + 36 * (i // 3), 200 - 62 * (i // 3), .64))
    for i in range(7):
        s.add(tin(36 + 50 * (i % 4) + 25 * (i // 4), 428 - 50 * (i // 4), .64))
        s.add(mint(490 + 50 * (i % 4) + 25 * (i // 4), 428 - 46 * (i // 4), 1.8))
    s.save('07', lang, t['t7'])

    s = Sheet(700, 230)
    for i, words in enumerate((f"3 {t['m']}", '250 cm', '30 cm')):
        x = 120 + 230 * i
        s.add(f'<g transform="translate({x} 130)" stroke="{DARK}" stroke-width="2.4"><circle cy="-50" r="50" fill="{("#5aa873", "#7fa8c9", "#e7b04a")[i]}"/><circle cy="-50" r="36" fill="none"/><circle cy="-50" r="22" fill="none"/><circle cy="-50" r="10" fill="#fffdf7"/></g>')
        s.rect(x - 70, 150, 140, 54, '#fffdf7', DARK, 2.4, r=6)
        s.text(x, 188, words, size=32, bold=True)
    s.save('08', lang, t['t8'])

    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#9dcbd8')
    for i in range(100):
        s.add(tiny_boat(34 + 44 * (i % 10), 46 + 41 * (i // 10), .98))
    s.rect(478, 70, 206, 290, '#fff8e6', '#c9b88f', 2, r=14)
    s.add(bag(581, 196, 1.3))
    for i in range(2):
        s.add(roll(581, 246 + 42 * i, 1.3))
    s.text(581, 332, t['each'], size=22, bold=True)
    s.save('09', lang, t['t9'])

    s = Sheet(700, 250)
    wood(s, 250)
    for i in range(3):
        s.add(note(84 + 122 * i, 130, 1.8))
    for i in range(13):
        s.add(coin(470 + 16 * i, 212 - 7 * (i % 3), 1.1))
    s.add(kit.cat(566, 214, 2.4))
    s.save('10', lang, t['t10'])

    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#9dcbd8')
    for i in range(NEXT):
        s.add(tiny_boat(44 + 68 * (i % 10), 76 + 70 * (i // 10), 1.7, LEAF if i >= 20 else '#cf4a3c'))
    s.save('11', lang, t['t11'])


if __name__ == '__main__':
    both(draw, TEXT)
