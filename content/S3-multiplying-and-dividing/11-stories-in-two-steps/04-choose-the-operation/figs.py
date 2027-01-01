"""The pictures of S3 11.4. I have 12 eggs, 5 more than my sister: she has 7. Two other letters give 30 and 6."""
import runpy
from pathlib import Path

import kit
from market import CREAM, INK, WOOD, brace, cloth, hall, strip, table
from sheet import Sheet, both

P = runpy.run_path(str(Path(__file__).resolve().parent.parent / 'post.py'))
envelope, rufus, sheet, sign_basket = (P[n] for n in 'envelope rufus sheet sign_basket'.split())
MINE, MORE = 12, 5
SISTER = MINE - MORE
NOTE, OTHER = '#f7dc8f', '#9fc6e0'
RACKS, NESTS, EGGS = [10] * 3, 4, 24
TEXT = {
    'en': dict(signs='+−×÷', t1='Four baskets stand on the counter, with the signs plus, minus, times and divided by. Alice and Rufus stand beside them, and letters lie on the floor.',
               t2='A letter: I have 12 eggs, 5 more than my sister. How many eggs does my sister have?',
               t3='A strip of 12, and below it a strip that is longer and one that is shorter, with the letters A and B', t4='A strip of 12, and below it a shorter strip with a question mark. The gap to the end of the long strip is 5.',
               t5='The four baskets with their signs, and a larger fifth basket in front of them. Its label says: Draw it first, then choose. Alice stands on one side and Rufus with a letter on the other.',
               first=('Draw it first,', 'then choose.'),
               t6='Two letters. Below the first is a strip with three parts of 10 and a question mark for the whole. Below the second is a strip with four equal parts, the whole is 24, and a question mark stands in the first part.',
               t7='Rufus stands beside a counter. A short blue strip lies on it, and a long yellow strip hangs down over its edge, runs over the floor and leaves the picture.',
               t8='Four strips with the letters A to D. A: 10, and a shorter one with a question mark and a gap of 4. B: four parts of 3, the whole is a question mark. C: 3, and below it 3 and 5, the whole is a question mark. D: three equal parts, the whole is 15, and a question mark stands in the first part.',
               letter=('I have 12 eggs,', '5 more than my sister.', 'How many eggs', 'does my sister have?'),
               racks=('There are 3 racks with', '10 eggs in each.', 'How many eggs are there?'), nests=('24 eggs lie in 4 nests,', 'the same number in each.', 'How many lie in one nest?'),
               me='I', she='sister'),
    'vi': dict(signs='+−×:', t1='Trên quầy có bốn cái giỏ ghi dấu cộng, dấu trừ, dấu nhân và dấu chia. Alice và chú Rufus đứng cạnh đó, dưới sàn có nhiều lá thư.',
               t2='Một lá thư: Tôi có 12 quả trứng, nhiều hơn em gái tôi 5 quả. Hỏi em gái tôi có mấy quả?',
               t3='Một dải giấy dài 12, bên dưới là một dải dài hơn và một dải ngắn hơn, ghi chữ A và B', t4='Một dải giấy dài 12, bên dưới là một dải ngắn hơn có dấu hỏi. Khoảng trống đến hết dải dài là 5.',
               t5='Bốn cái giỏ có ghi dấu, trước mặt chúng là cái giỏ thứ năm to hơn. Nhãn của nó ghi: Vẽ trước đã, rồi hãy chọn. Alice đứng một bên, chú Rufus cầm lá thư đứng bên kia.',
               first=('Vẽ trước đã,', 'rồi hãy chọn.'),
               t6='Hai lá thư. Dưới lá thứ nhất là dải giấy có ba phần, mỗi phần 10, cả dải là dấu hỏi. Dưới lá thứ hai là dải giấy có bốn phần bằng nhau, cả dải là 24, phần đầu có dấu hỏi.',
               t7='Chú Rufus đứng cạnh quầy. Trên quầy có một dải giấy ngắn màu xanh dương, còn một dải dài màu vàng thõng xuống khỏi mép quầy, chạy trên sàn rồi ra khỏi hình.',
               t8='Bốn hình dải giấy ghi chữ A đến D. A: dải 10, bên dưới là dải ngắn hơn có dấu hỏi và khoảng trống 4. B: bốn phần, mỗi phần 3, cả dải là dấu hỏi. C: dải 3, bên dưới là 3 và 5, cả dải là dấu hỏi. D: ba phần bằng nhau, cả dải là 15, phần đầu có dấu hỏi.',
               letter=('Tôi có 12 quả trứng,', 'nhiều hơn em gái tôi 5 quả.', 'Hỏi em gái tôi', 'có mấy quả trứng?'),
               racks=('Có 3 vỉ trứng,', 'mỗi vỉ 10 quả.', 'Hỏi có bao nhiêu quả?'), nests=('24 quả trứng chia đều', 'vào 4 ổ.', 'Hỏi mỗi ổ có mấy quả?'),
               me='tôi', she='em gái'),
}


def gap(s, x1, x2, y, h, words):
    """The empty place behind a strip: what the other strip has more."""
    s.add(f'<rect x="{x1}" y="{y}" width="{x2 - x1}" height="{h}" fill="#fff" fill-opacity=".45" stroke="{INK}" stroke-width="2" stroke-dasharray="6 6"/>')
    s.text((x1 + x2) / 2, y + h / 2 + 8, words, size=22, bold=True)


def draw(lang, t, num):
    s = Sheet(700, 410)
    hall(s, 290)
    s.add(kit.person('alice', 393, 334, 1.9, -1))
    table(s, 395, 366, 560, 96)
    assert len(t['signs']) == 4
    for i, sign in enumerate(t['signs']):
        sign_basket(s, 186 + 138 * i, 270, sign, .9)
    s.add(rufus(62, 384, 1.5, 1, 20))
    for a, b, turn in ((150, 384, -8), (262, 376, 6), (372, 384, -4), (486, 378, 9), (594, 384, -7)):
        s.add(envelope(a, b, .72, turn))
    s.save('01', lang, t['t1'])

    s = Sheet(700, 300)
    cloth(s, '#e9dfc4')
    sheet(s, 110, 30, 480, 236, t['letter'], size=31, gap=52)
    s.save('02', lang, t['t2'])

    s = Sheet(700, 290)
    cloth(s)
    u, x, h = 30, 120, 54
    s.text(100, 72, t['me'], at='end', size=24, bold=True)
    strip(s, x, 36, [MINE], u, h, [MINE])
    for name, y, n in (('A', 122, MINE + MORE), ('B', 200, SISTER)):
        s.text(100, y + 36, name, at='end', size=28, bold=True)
        strip(s, x, y, [n], u, h, None, [OTHER])
    s.save('03', lang, t['t3'])

    s = Sheet(700, 230)
    cloth(s)
    u, x = 42, 140
    s.text(122, 72, t['me'], at='end', size=24, bold=True)
    strip(s, x, 36, [MINE], u, h, [MINE])
    s.text(122, 162, t['she'], at='end', size=24, bold=True)
    strip(s, x, 126, [SISTER], u, h, ['?'], [OTHER])
    gap(s, x + SISTER * u, x + MINE * u, 126, h, MORE)
    s.line(x + SISTER * u, 92, x + SISTER * u, 124, INK, 1.8, '5 5')
    s.save('04', lang, t['t4'])

    s = Sheet(700, 420)
    hall(s, 290)
    s.add(kit.person('alice', 606, 404, 1.9, -1), rufus(84, 404, 1.6, 1, -20))
    table(s, 350, 306, 340, 70)
    for i, sign in enumerate(t['signs']):
        sign_basket(s, 236 + 76 * i, 236, sign, .5)
    sign_basket(s, 350, 408, '', 1.75)
    s.rect(242, 292, 216, 88, CREAM, INK, 2.6, r=6)
    for i, words in enumerate(t['first']):
        s.text(350, 328 + 34 * i, words, size=27, bold=True)
    s.add(envelope(164, 300, .62, -8))
    s.save('05', lang, t['t5'])

    s = Sheet(700, 350)
    cloth(s)
    for x, words in ((28, t['racks']), (358, t['nests'])):
        sheet(s, x, 28, 314, 142, words, size=24, gap=40)
    brace(s, 40, 340, 240, '?', size=28)
    strip(s, 40, 252, RACKS, 10, 54, RACKS)
    brace(s, 370, 370 + EGGS * 12.5, 240, EGGS, size=28)
    strip(s, 370, 252, [EGGS / NESTS] * NESTS, 12.5, 54, ['?'] + [''] * (NESTS - 1))
    s.save('06', lang, t['t6'])

    s = Sheet(700, 400)
    hall(s, 290)
    s.add(rufus(470, 332, 1.55, -1, -20))
    table(s, 190, 350, 320, 104, WOOD)
    for width, tone in ((25, INK), (20, NOTE)):
        s.path('M52 258 H336 Q354 258 354 276 V350 Q354 374 378 374 H720', stroke=tone, width=width, opacity=0)
    for width, tone in ((25, INK), (20, OTHER)):
        s.path('M52 236 H150', stroke=tone, width=width, opacity=0)
    for a, b in ((52, 223.5), (150, 223.5), (52, 248)):
        s.line(a, b, a, b + 22, INK, 2.5)
    s.save('07', lang, t['t7'])

    s = Sheet(700, 424)
    cloth(s)
    u, h = 23, 46
    for name, x, y in (('A', 24, 90), ('B', 372, 90), ('C', 24, 290), ('D', 372, 290)):
        s.text(x + 14, y + 10, name, size=30, bold=True)
    strip(s, 70, 40, [10], u, h, [10])
    strip(s, 70, 108, [6], u, h, ['?'], [OTHER])
    gap(s, 70 + 6 * u, 70 + 10 * u, 108, h, 4)
    brace(s, 410, 410 + 12 * 21, 78, '?', size=28)
    strip(s, 410, 90, [3] * 4, 21, h, [3] * 4)
    strip(s, 70, 222, [3], 28, h, [3])
    strip(s, 70, 290, [3, 5], 28, h, [3, 5], [NOTE, OTHER])
    brace(s, 70, 70 + 8 * 28, 348, '?', below=True, size=28)
    brace(s, 410, 410 + 15 * 17, 278, 15, size=28)
    strip(s, 410, 290, [5] * 3, 17, h, ['?', '', ''])
    s.save('08', lang, t['t8'])


if __name__ == '__main__':
    both(draw, TEXT)
