"""The pictures of tale S3 8.5: three crates with 28 eggs each, the number 624, and a donkey who sits down.

The data of the scene stand below, and the asserts hold the numbers of the text.
"""
import runpy
from pathlib import Path

import kit
from market import BED, INK, RUST, basket, cart, chalk_line, cloth, donkey, yard
from sheet import Sheet, both

F = runpy.run_path(str(Path(__file__).resolve().parent.parent / 'loading.py'))
crate, slate, loose, stack, sum_in_columns = (F[n] for n in 'crate slate loose stack sum_in_columns'.split())

CRATES, RACKS, LOOSE = 3, 2, 8
EGGS = CRATES * (10 * RACKS + LOOSE)
LOW, HIGH = CRATES * 20, CRATES * 30
WRONG = int(f'{CRATES * RACKS}{CRATES * LOOSE}')
assert EGGS == 84 and WRONG == 624 and LOW == 60 < EGGS < HIGH == 90 < WRONG
ALL, LEFT = divmod(EGGS, 10)
assert (ALL, LEFT) == (8, 4)
HOME = (4, 3, 7)

TEXT = {'en': dict(t1='Three open crates with two racks and eight loose eggs each', t2='Alice holds a slate with 624, and the donkey sits down in front of the empty cart', t3='A chalk line from 0 to 100 with flags at 60 and 90, and a wall at its end',
                   t4='The loose eggs of all three crates', t5='The slate with 624, crossed out, and the sum in columns', t6='The donkey stands again, the cart is loaded, and Alice looks at his knees', t7='Four crates with three racks and seven loose eggs each',
                   low='3 × 20', high='3 × 30'),
        'vi': dict(t1='Ba cái thùng mở, mỗi thùng hai vỉ và tám quả lẻ', t2='Alice giơ tấm bảng ghi 624, chú lừa ngồi bệt xuống trước chiếc xe trống', t3='Vạch phấn từ 0 đến 100, cắm cờ ở 60 và 90, cuối vạch là bức tường',
                   t4='Trứng lẻ của cả ba thùng', t5='Tấm bảng ghi 624 đã bị gạch đi và phép tính đặt theo cột', t6='Chú lừa đã đứng dậy, xe đã xếp trứng, Alice nhìn đầu gối chú', t7='Bốn cái thùng, mỗi thùng ba vỉ và bảy quả lẻ',
                   low='20 × 3', high='30 × 3')}


def draw(lang, t, num):
    # 1: three crates
    s = Sheet(700, 270)
    yard(s, 110, False)
    for i in range(CRATES):
        s.add(crate(120 + 230 * i, 246, .64, RACKS, LOOSE))
    s.save('01', lang, t['t1'])

    # 2: he sits
    s = Sheet(700, 350)
    yard(s, 260)
    s.add(cart(150, 320, 1.1), donkey(372, 322, 1.35, 1, True), kit.person('alice', 648, 324, 1.25, -1, -20))
    slate(s, 562, 258, str(WRONG), 104, 60, 36)
    s.save('02', lang, t['t2'])

    # 3: the line
    s = Sheet(760, 300)
    yard(s, 120, False)
    at = chalk_line(s, 44, 226, 5.7, 100, 10)
    for number, words, side in ((LOW, t['low'], -1), (HIGH, t['high'], 1)):   # the cloths turn away from the numbers between the flags
        a = at(number)
        s.add(f'<path d="M{a} 226 V118" stroke="{INK}" stroke-width="5"/><path d="M{a} 118 h{88 * side} v36 h{-88 * side} Z" fill="#fffdf7" stroke="{RUST}" stroke-width="2.6"/>')
        s.text(a + 44 * side, 144, words, size=23, bold=True)
    bricks = ''.join(f'<path d="M656 {y} H744 M{680 + 24 * (i % 2)} {y} v22 M{728} {y} v22" stroke="#8d4a33" stroke-width="2"/>' for i, y in enumerate(range(104, 280, 22)))
    s.add(f'<rect x="656" y="104" width="88" height="176" fill="#c98465" stroke="#8d4a33" stroke-width="3"/>{bricks}<rect x="650" y="94" width="100" height="14" rx="3" fill="#b0694c" stroke="#8d4a33" stroke-width="3"/>')
    s.save('03', lang, t['t3'])

    # 4: the loose eggs
    s = Sheet(700, 282)
    cloth(s)
    s.add(loose(112, 58, CRATES * LOOSE, 1.5, each=LOOSE, gap=45))
    s.save('04', lang, t['t4'])

    # 5: both numbers
    s = Sheet(700, 290)
    cloth(s)
    slate(s, 190, 145, str(WRONG), 200, 110, 66)
    s.line(108, 186, 272, 104, '#e0634a', 8)
    s.line(400, 30, 400, 260, '#fff', 5)
    s.rect(440, 22, 232, 246, '#fffdf7', '#8a8a8a', 2, r=6)
    sum_in_columns(s, 590 if lang == 'en' else 576, 108, 28, CRATES, EGGS, 2, lang, 56)
    s.save('05', lang, t['t5'])

    # 6: he stands
    s = Sheet(740, 380)
    yard(s, 290)
    s.add(cart(170, 350, 1.3), donkey(402, 352, 1.3), kit.person('alice', 650, 354, 1.25, -1, -35))
    for x in (92, 190):
        s.add(stack(x, 350 - BED * 1.3, .36, ALL // 2))
    s.add(basket(267, 350 - BED * 1.3, 'red', LEFT, .5))
    s.save('06', lang, t['t6'])

    # 7: at home
    s = Sheet(720, 196)
    cloth(s, '#f0dfc0')
    for i in range(HOME[0]):
        s.add(crate(98 + 175 * i, 170, .5, HOME[1], HOME[2]))
    s.save('07', lang, t['t7'])


both(draw, TEXT)
