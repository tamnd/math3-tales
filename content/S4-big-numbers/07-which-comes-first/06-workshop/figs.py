"""The pictures of When the Cook Is Asleep: the workshop of chapter 7."""
# ruff: noqa: E501
import sys
from pathlib import Path

from lighthouse import CREAM, DARK, INK, ROOMS, RUST, tube
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from kitchen import SKIN, at, calculator, cup, hand, note, slate, tray  # noqa: E402

CARD = (2, 4, 5, 6)
assert 6 + 2 * (4 + 5) == 24
SHEETS = ((6, 3, 0), (4, 2, 3), (2, 3, 4))                                  # trays, cups on a tray, loose cups
LINES = ('4 + 2 × 3', '(4 + 2) × 3', '4 × 2 + 3')
assert [a * b + c for a, b, c in SHEETS] == [18, 11, 10]
NO_HANDS = (('3 + 5 × 2', 16), ('18 − 9 + 3', 6), ('12 ÷ 2 + 4', 2), ('5 × 6 − 4', 10))
TIBOR = (('18 − 6 − 4', 8), ('18 − 6 + 4', 8), ('24 ÷ 6 × 2', 2), ('7 + 3 × 5', 22))
BOTH = ('5 × 3 + 2', '5 + 3 × 2', '20 − 4 − 3', '20 − 4 × 3')
GAPS = (15, 8, 25, 1)
assert (9 + 3 * 2, 9 - 3 + 2, 9 * 3 - 2, 9 // 3 - 2) == GAPS

TEXT = {
    'en': dict(play=['First say how many cups', 'there are in all.'],
               asleep='Tibor lies asleep in his bed. His hat hangs on the bedpost, and beside the bed the brass tube comes out of the wall. In a bubble over his head one sees a bowl of soup between two brackets.',
               still='The line 2 + 3 × 4 and under it a place for the cups, which is still covered by a cloth with a question mark.',
               game='Four cards with the numbers 2, 4, 5 and 6, and beside them a paper on which stands 24.',
               strip='A strip of paper with the line 24 − 12 ÷ 4 + 2. Under it lie a left hand and a right hand, cut out of card.',
               three='Three tables with cups. A: six trays with three cups each. B: four trays with two cups each, and three loose cups. C: four loose cups and two trays with three cups each.',
               hands='Four notes: 3 + 5 × 2 = 16, 18 − 9 + 3 = 6, 12 ÷ 2 + 4 = 2 and 5 × 6 − 4 = 10.',
               slate='The slate with four lines: 18 − 6 − 4 = 8, 18 − 6 + 4 = 8, 24 ÷ 6 × 2 = 2 and 7 + 3 × 5 = 22.',
               machines='The red and the blue calculator, and between them four notes: 5 × 3 + 2, 5 + 3 × 2, 20 − 4 − 3 and 20 − 4 × 3.',
               gaps='Four lines with the numbers 9, 3 and 2 and two empty circles between them. The results are 15, 8, 25 and 1.'),
    'vi': dict(play=['Em đoán trước xem', 'có tất cả mấy cái chén.'],
               asleep='Bác Tibor ngủ trên giường. Mũ treo ở cột giường, cạnh giường có ống đồng chui ra từ bức tường. Trong bong bóng trên đầu bác có một bát xúp nằm giữa hai dấu ngoặc.',
               still='Dòng tính 2 + 3 × 4, phía dưới là chỗ để chén, còn phủ tấm khăn có dấu hỏi.',
               game='Bốn tấm thẻ ghi các số 2, 4, 5 và 6, bên cạnh là tờ giấy ghi số 24.',
               strip='Một dải giấy ghi dòng tính 24 − 12 : 4 + 2. Phía dưới là một bàn tay trái và một bàn tay phải cắt bằng bìa.',
               three='Ba bàn để chén. A: sáu khay, mỗi khay ba cái chén. B: bốn khay, mỗi khay hai cái chén, và ba cái chén để rời. C: bốn cái chén để rời và hai khay, mỗi khay ba cái chén.',
               hands='Bốn mảnh giấy: 3 + 5 × 2 = 16, 18 − 9 + 3 = 6, 12 : 2 + 4 = 2 và 5 × 6 − 4 = 10.',
               slate='Tấm bảng đen có bốn dòng: 18 − 6 − 4 = 8, 18 − 6 + 4 = 8, 24 : 6 × 2 = 2 và 7 + 3 × 5 = 22.',
               machines='Chiếc máy tính đỏ và chiếc máy tính xanh dương, ở giữa là bốn mảnh giấy: 5 × 3 + 2, 5 + 3 × 2, 20 − 4 − 3 và 20 − 4 × 3.',
               gaps='Bốn dòng có các số 9, 3 và 2, giữa các số là hai vòng tròn trống. Kết quả lần lượt là 15, 8, 25 và 1.'),
}


def div(words, lang):
    return words.replace('÷', ':') if lang == 'vi' else words


def asleep(lang, t):
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#3f4a68')
    s.rect(0, 318, 700, 42, '#6d5a48', DARK, 2)
    tube(s, [(655, 0), (655, 176), (600, 176)], 1.0)
    for x, h in ((66, 190), (520, 130)):                                    # the bed
        s.rect(x, 330 - h, 16, h, '#8a5f3c', INK, 2, r=5)
    s.rect(70, 262, 464, 26, '#8a5f3c', INK, 2)
    s.rect(82, 222, 130, 42, '#f4f7f9', INK, 2, r=16)
    s.add(at(146, 212, 1.5, f'<circle r="18" fill="{SKIN}"/><path d="M-17 -4 C-20 -20 -4 -22 2 -18" fill="#3a2a20"/><path d="M-9 -2 q3 3 6 0 M3 -2 q3 3 6 0" fill="none"/><path d="M-9 7 q5 -6 9 -2 q4 -4 9 2 q-5 3 -9 0 q-4 3 -9 0 Z" fill="#3a2a20"/>'))
    s.path('M178 264 C178 216 206 208 240 218 C330 190 420 214 520 224 V272 H178 Z', '#a8685a', INK, 2.2)
    s.add(at(74, 146, 1.25, '<path d="M-17 0 V-16 C-36 -18 -28 -42 -13 -36 C-9 -50 11 -50 14 -36 C30 -40 34 -18 18 -16 V0 Z" fill="#fff"/>', -14))
    for x, y, r in ((196, 166, 6), (214, 146, 9)):
        s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/>')
    s.add('<ellipse cx="360" cy="86" rx="146" ry="68" fill="#fff"/>')
    s.text(272, 112, '(', size=86, bold=True, colour=RUST)
    s.text(448, 112, ')', size=86, bold=True, colour=RUST)
    s.add(at(360, 126, 1.35, '<path d="M-48 -34 H48 Q44 0 16 0 H-16 Q-44 0 -48 -34 Z" fill="#5b86a8"/><ellipse cy="-34" rx="48" ry="8" fill="#e0a552"/>'))
    s.save('01', lang, t['asleep'])


def still(lang, t):
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#fbf3e2')
    s.text(350, 74, '2 + 3 × 4', size=58, bold=True)
    s.rect(40, 250, 620, 16, '#b98a55', DARK, 2, r=3)
    s.path('M60 250 V150 Q60 112 104 112 H596 Q640 112 640 150 V250 Z', '#bcd9e6', DARK, 2.4)
    s.text(140, 212, '?', size=84, bold=True, colour=RUST)
    for i, words in enumerate(t['play']):
        s.text(396, 174 + i * 36, words, size=28)
    s.save('02', lang, t['still'])


def game(lang, t):
    s = Sheet(700, 230)
    s.rect(0, 0, 700, 230, '#e9d3a8')
    for i, n in enumerate(CARD):
        note(s, 82 + i * 116, 114 + (-8, 8, -4, 10)[i], 92, 124, str(n), 64, (-4, 3, -2, 5)[i])
    note(s, 590, 114, 164, 124, '24', 76, 0, '#ffe9a8')
    s.save('03', lang, t['game'])


def strip(lang, t):
    s = Sheet(700, 380)
    s.rect(0, 0, 700, 380, '#eef3ee')
    s.rect(24, 34, 652, 104, '#fffdf6', DARK, 2, r=3)
    for i, words in enumerate(div('24 − 12 ÷ 4 + 2', lang).split()):
        s.text(76 + i * 91, 106, words, size=54, bold=True)
    s.add(hand(262, 254, 1.15, -1, '#cfe0b4'))
    s.add(hand(438, 254, 1.15, 1, '#cfe0b4'))
    s.save('04', lang, t['strip'])


def three_tables(lang, t):
    s = Sheet(700, 660)
    for i, ((trays, each, loose), name) in enumerate(zip(SHEETS, 'ABC', strict=True)):
        y = i * 222
        s.rect(0, y, 700, 216, ('#fbf3e2', '#eaf1ee', '#f3ecdf')[i])
        s.text(36, y + 52, name, size=40, bold=True)
        for j in range(loose):
            s.add(cup(110 + (j % 2) * 60, y + 92 + (j // 2) * 72, 1.4))
        left, per = (232, 2) if loose else (66, 3)
        for j in range(trays):
            s.add(tray(left + (j % per + .5) * (600 - left + 70) / per, y + 88 + (j // per) * 84, each, 1.16))
    s.save('05', lang, t['three'])


def no_hands(lang, t):
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#e9d3a8')
    for i, (line, value) in enumerate(NO_HANDS):
        note(s, 180 + (i % 2) * 342, 68 + (i // 2) * 114, 318, 84, f'{div(line, lang)} = {value}', 42)
    s.save('06', lang, t['hands'])


def on_slate(lang, t):
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, ROOMS[0])
    slate(s, 130, 26, 440, 278, [f'{div(line, lang)} = {value}' for line, value in TIBOR], 42)
    s.save('07', lang, t['slate'])


def machines(lang, t):
    s = Sheet(700, 370)
    s.rect(0, 0, 700, 370, ROOMS[0])
    s.rect(16, 338, 668, 16, '#b98a55', DARK, 2, r=3)
    calculator(s, 26, 120, '', 1.0)
    calculator(s, 488, 76, '', 1.0, hasty=False)
    for i, line in enumerate(BOTH):
        note(s, 332, 52 + i * 76, 226, 62, line, 36)
    s.save('08', lang, t['machines'])


def gaps(lang, t):
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#eef3ee')
    for i, value in enumerate(GAPS):
        y = 48 + i * 78
        for x, n in ((150, 9), (306, 3), (462, 2)):
            s.text(x, y + 17, str(n), size=48, bold=True)
        for x in (228, 384):
            s.add(f'<circle cx="{x}" cy="{y}" r="28" fill="{CREAM}" stroke="{RUST}" stroke-width="3.4"/>')
        s.text(520, y + 17, '=', size=48, bold=True)
        s.text(560, y + 17, str(value), at='start', size=48, bold=True)
    s.save('09', lang, t['gaps'])


def draw(lang, t, num):
    for picture in (asleep, still, game, strip, three_tables, no_hands, on_slate, machines, gaps):
        picture(lang, t)


both(draw, TEXT)
