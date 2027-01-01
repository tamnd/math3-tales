"""The pictures of the workshop of S3 chapter 11: strips for letters, two orders of the nest shop, and parcels with strings."""
import runpy
from pathlib import Path

from market import DARK, INK, brace, cloth, strip
from sheet import Sheet, both

P = runpy.run_path(str(Path(__file__).resolve().parent.parent / 'post.py'))
RED, BLUE, parcel, sheet = (P[n] for n in 'RED BLUE parcel sheet'.split())
YELLOW = '#e0ac24'
NOTE, OTHER = '#f7dc8f', '#9fc6e0'
PIM, MORE = 8, 5
DICE = (5, 2)
PURSE = (10, 5, 5, 2, 2, 2, 2, 1, 1)
TEXT = {
    'en': dict(t1='A letter: Pim has 8 eggs. Nora has 5 more than Pim. How many does Nora have? Below it four strips, all drawn to the same scale. A: parts of 8 and 5, and the whole is a question mark. B: the whole is 8, one part is 5 and the other a question mark. C: five equal parts of 8, and the whole is a question mark. D: the whole is 8, in five equal parts, with a question mark in the first.',
               t2='Two dice with 5 and 2. Strip A has five parts of 4 and a part of 2. Strip B has two parts of 4 and a part of 5. Below them nine coins: one 10, two 5, four 2 and two 1.',
               t3='A parcel with a red and a blue string, and its label: Think of the number of beans. Double the number (red). Add 3 (blue). That is 13.',
               t4='A yellow strip with the number 4. Below it three blue strips: A is long, B is a little longer than the yellow one, and C is very short.',
               t5='A strip with three equal parts of 5 and a part of 4. The whole is a question mark.',
               t6='A parcel with three strings, red, blue and yellow, and its label: Think of the number of eggs. Take it 3 times (red). Take away 4 (blue). Double it (yellow). That is 22.',
               t7='A letter: I bought 5 boxes with 6 eggs in each. 4 eggs are broken. How many good eggs do I have? Beside it a page: 4 times 6 is 24, 24 minus 5 is 19, 19 plus 5 is 24, 24 divided by 4 is 6.',
               letter=('Pim has 8 eggs.', 'Nora has 5 more than Pim.', 'How many does Nora have?'),
               beans=('Think of the number of beans.', 'Double the number.', 'Then add 3.', 'That is 13.'), three=('Think of the number of eggs.', 'Take it 3 times.', 'Take away 4.', 'Double it.', 'That is 22.'),
               boxes=('I bought 5 boxes', 'with 6 eggs in each.', '4 eggs are broken.', 'How many good eggs', 'do I have?'), sums=('4 × 6 = 24', '24 − 5 = 19', '19 + 5 = 24', '24 ÷ 4 = 6')),
    'vi': dict(t1='Một lá thư: Ông Pim có 8 quả trứng. Cô Nora có nhiều hơn ông Pim 5 quả. Hỏi cô Nora có bao nhiêu quả? Bên dưới là bốn dải giấy, vẽ cùng một tỉ lệ. A: hai phần 8 và 5, cả dải là dấu hỏi. B: cả dải là 8, một phần là 5, phần kia là dấu hỏi. C: năm phần bằng nhau, mỗi phần 8, cả dải là dấu hỏi. D: cả dải là 8, chia năm phần bằng nhau, phần đầu có dấu hỏi.',
               t2='Hai con xúc xắc ra 5 và 2. Dải A có năm phần bằng 4 và một phần bằng 2. Dải B có hai phần bằng 4 và một phần bằng 5. Bên dưới là chín đồng xu: một đồng 10, hai đồng 5, bốn đồng 2 và hai đồng 1.',
               t3='Gói hàng buộc dây đỏ và dây xanh dương, kèm cái nhãn: Lấy số hạt đậu trong gói. Gấp đôi số ấy lên (đỏ). Rồi thêm 3 (xanh dương). Được 13.',
               t4='Một dải vàng ghi số 4. Bên dưới là ba dải xanh dương: A rất dài, B dài hơn dải vàng một chút, C rất ngắn.',
               t5='Một dải giấy có ba phần bằng nhau, mỗi phần 5, và một phần 4. Cả dải là dấu hỏi.',
               t6='Gói hàng buộc ba sợi dây đỏ, xanh dương và vàng, kèm cái nhãn: Lấy số trứng trong gói. Gấp 3 lần số ấy (đỏ). Bớt đi 4 (xanh dương). Gấp đôi lên (vàng). Được 22.',
               t7='Một lá thư: Tôi mua 5 hộp trứng, mỗi hộp 6 quả. Có 4 quả bị vỡ. Hỏi tôi còn bao nhiêu quả lành? Bên cạnh là một trang giấy: 6 nhân 4 bằng 24, 24 trừ 5 bằng 19, 19 cộng 5 bằng 24, 24 chia 4 bằng 6.',
               letter=('Ông Pim có 8 quả trứng.', 'Cô Nora có nhiều hơn ông Pim 5 quả.', 'Hỏi cô Nora có bao nhiêu quả?'),
               beans=('Lấy số hạt đậu trong gói.', 'Gấp đôi số ấy lên.', 'Rồi thêm 3.', 'Được 13.'), three=('Lấy số trứng trong gói.', 'Gấp 3 lần số ấy.', 'Bớt đi 4.', 'Gấp đôi lên.', 'Được 22.'),
               boxes=('Tôi mua 5 hộp trứng,', 'mỗi hộp 6 quả.', 'Có 4 quả bị vỡ.', 'Hỏi tôi còn', 'bao nhiêu quả lành?'), sums=('6 × 4 = 24', '24 − 5 = 19', '19 + 5 = 24', '24 : 4 = 6')),
}


def bow(x, y, colour, k=1.0):
    """The small bow of a string beside a line of a label, with its knot at (x, y)."""
    loops = 'M0 0 C-30 -30 -40 2 0 0 C40 2 30 -30 0 0'
    return (f'<g transform="translate({x} {y}) scale({k})" stroke-linecap="round" fill="none"><path d="{loops}" stroke="{INK}" stroke-width="8"/><path d="{loops} M0 0 l-13 17 M0 0 l13 17" stroke="{colour}" stroke-width="5"/>'
            f'<circle r="6.5" fill="{colour}" stroke="{INK}" stroke-width="1.8"/></g>')


def die(x, y, n, size=74):
    """One dice from the front with its middle at (x, y)."""
    d = size * .27
    spots = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)],
             6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}[n]
    return (f'<rect x="{x - size / 2}" y="{y - size / 2}" width="{size}" height="{size}" rx="12" fill="#fff" stroke="{INK}" stroke-width="3"/>'
            + ''.join(f'<circle cx="{x + a * d:.1f}" cy="{y + b * d:.1f}" r="7" fill="{INK}"/>' for a, b in spots))


def coin(s, x, y, n):
    """A coin of the village: 1 is brown and the largest, 2 has a hole, 5 is silver with a wavy edge, 10 is gold and the smallest."""
    r, fill = {1: (33, '#b9793f'), 2: (30, '#d9b25a'), 5: (28, '#d5dade'), 10: (24, '#f0c53a')}[n]
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="2.2"/>')
    if n == 5:
        s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="4 4.800"/>')
    if n == 2:
        s.add(f'<circle cx="{x}" cy="{y + 13}" r="6" fill="#cfe2e3" stroke="{INK}" stroke-width="2"/>')
    s.text(x, y + (2 if n == 2 else 9), n, size=24, bold=True)


def draw(lang, t, num):
    s = Sheet(700, 562)
    cloth(s)
    sheet(s, 130, 26, 440, 142, t['letter'], size=24, gap=40)
    u, h = 14.8, 48
    for name, x, y, sizes, whole, words, colours in (
            ('A', 74, 246, [PIM, MORE], '?', [PIM, MORE], [NOTE, OTHER]), ('B', 414, 246, [PIM - MORE, MORE], PIM, ['?', MORE], [NOTE, OTHER]),
            ('C', 74, 362, [PIM] * MORE, '?', [PIM] * MORE, None), ('D', 74, 478, [PIM / MORE] * MORE, PIM, ['?'] + [''] * (MORE - 1), None)):
        s.text(x - 28, y + 34, name, size=30, bold=True)
        brace(s, x, x + sum(sizes) * u, y - 12, whole, size=26)
        strip(s, x, y, sizes, u, h, words, *([colours] if colours else []))
    s.save('01', lang, t['t1'])

    s = Sheet(700, 400)
    cloth(s)
    u, a, b = 24, *DICE
    s.add(die(306, 72, a) + die(404, 72, b))
    for name, y, n, price in (('A', 138, a, b), ('B', 222, b, a)):
        s.text(62, y + 38, name, size=30, bold=True)
        strip(s, 92, y, [4] * n + [price], u, 54, [4] * n + [price], [NOTE] * n + [OTHER])
    for i, n in enumerate(PURSE):
        coin(s, 72 + 69.5 * i, 336, n)
    s.save('02', lang, t['t2'])

    def riddle(number, title, words, strings, size):
        s = Sheet(700, 300)
        cloth(s)
        s.add(parcel(186, 150, 1.2, strings))
        sheet(s, 356, 36 if len(words) > 4 else 52, 316, 228 if len(words) > 4 else 196, words, size=size, gap=41)
        for i, colour in enumerate((RED, BLUE, YELLOW)[:len(strings)]):
            s.add(bow(636, (36 if len(words) > 4 else 52) + 14 + size + (i + 1) * 41 - 4, colour, .68))
        s.save(number, lang, title)

    riddle('03', t['t3'], t['beans'], ('red', 'blue'), 21)

    s = Sheet(700, 360)
    cloth(s)
    u, x, h = 44, 110, 52
    strip(s, x, 30, [4], u, h, [4])
    for name, y, n in (('A', 116, 12), ('B', 196, 7), ('C', 276, 1)):
        s.text(74, y + 37, name, size=30, bold=True)
        strip(s, x, y, [n], u, h, None, [OTHER])
    s.save('04', lang, t['t4'])

    s = Sheet(700, 190)
    cloth(s)
    brace(s, 65, 65 + 19 * 30, 76, '?', size=30)
    strip(s, 65, 88, [5, 5, 5, 4], 30, 62, [5, 5, 5, 4], [NOTE] * 3 + [OTHER])
    s.save('05', lang, t['t5'])

    riddle('06', t['t6'], t['three'], ('red', 'blue', 'yellow'), 22)

    s = Sheet(700, 300)
    cloth(s)
    sheet(s, 32, 34, 350, 232, t['boxes'], size=25, gap=40)
    s.rect(420, 34, 248, 232, '#fff', DARK, 2.2, r=3)
    for y in range(94, 260, 46):
        s.line(422, y, 666, y, '#bcd3e6', 1.6)
    for i, words in enumerate(t['sums']):
        s.text(448, 86 + 46 * i, words, at='start', size=29, bold=True)
    s.save('07', lang, t['t7'])


if __name__ == '__main__':
    both(draw, TEXT)
