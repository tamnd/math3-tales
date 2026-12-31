"""The seven pictures of F1 12.4: the bench, boxes and bags, the first line, five moments, two orders, twenty cases, the page in brass."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import SQUARES, B, K, L

BRASS, GOOD, WOOD, RED = '#e3c26b', '#398d76', '#b9a27e', '#b5382c'
TEXT = {
    'en': dict(
        have='HAVE', owe='OWE', bags='12 = 3 · 4', all='60 = 12 · 5 = 3 · 20', parts=['its name', 'three letters and their kind', 'given', 'given', 'the claim', 'here the proof begins'],
        steps=['start', 'rcases, twice', 'use k * l', 'rw [hl, hk]', 'ring'], empty='empty', find=['find c', 'find b'], none='no b here', yes='Yes', no='No', rest='remainder',
        page=['1 suppose', '2 lowest terms', '3, 4 a² = 2b²', '5 a² even', '6 a even', '7 a = 2c', '8 b² = 2c²', '9 b even', '10 against line 2'], debt='owed: the lemma', ticket='red ticket',
        titles=['A long bench with two trays, have and owe, a plate with the word PLEASE and a small window with a grille', 'Five boxes, each with four bags of three dots',
                'The first line of the plate in six pieces, each with its meaning', 'Five pairs of trays: the boxes are opened, the goal changes and at the end the tray is empty',
                'On the left the order hl, hk succeeds, on the right the order hk, hl fails because there is no b', 'Twenty cells with n from 0 to 19 and the remainder of the square, 0 or 1',
                'Nine lines of the page; lines 6 and 9 hang on a debt with a red ticket']),
    'vi': dict(
        have='ĐANG CÓ', owe='CÒN NỢ', bags='12 = 3 · 4', all='60 = 12 · 5 = 3 · 20', parts=['cái tên', 'ba chữ cái và loại của chúng', 'đã cho', 'đã cho', 'khẳng định', 'chứng minh bắt đầu ở đây'],
        steps=['lúc đầu', 'rcases, hai lần', 'use k * l', 'rw [hl, hk]', 'ring'], empty='trống', find=['tìm c', 'tìm b'], none='không có b', yes='Có', no='Không', rest='số dư',
        page=['1 giả sử', '2 tối giản', '3, 4 a² = 2b²', '5 a² chẵn', '6 a chẵn', '7 a = 2c', '8 b² = 2c²', '9 b chẵn', '10 trái với dòng 2'], debt='còn nợ: bổ đề', ticket='thẻ đỏ',
        titles=['Bàn thợ dài với hai cái khay đang có và còn nợ, một tấm đồng và ô cửa nhỏ có song sắt', 'Năm chiếc hộp, mỗi hộp có bốn túi ba chấm',
                'Dòng đầu của tấm đồng tách thành sáu mảnh, mỗi mảnh có ghi ý nghĩa', 'Năm cặp khay: các hộp được mở, đích thay đổi và cuối cùng khay trống',
                'Bên trái thứ tự hl, hk thành công, bên phải thứ tự hk, hl hỏng vì không có b', 'Hai mươi ô với n từ 0 đến 19 và số dư của bình phương, 0 hoặc 1',
                'Chín dòng của trang giấy; dòng 6 và dòng 9 treo trên một món nợ có thẻ đỏ']),
}


def window(s, x, y, w=92, h=92):
    s.rect(x - 10, y - 10, w + 20, h + 20, '#8d8579', INK, 2, r=4)
    s.rect(x, y, w, h, '#f7e3a1', INK, 2)
    s.path(f'M{x + 14} {y + h}C{x + 16} {y + h - 36} {x + w - 16} {y + h - 36} {x + w - 14} {y + h}Z', '#8a8d94', INK, 1.4)
    for i in range(1, 5):
        s.line(x + i * w / 5, y, x + i * w / 5, y + h, INK, 3)
    s.rect(x + 8, y + h + 14, w - 16, 7, INK, r=2)


def bench(t, num):
    s = Sheet(700, 270)
    s.rect(20, 160, 660, 18, WOOD, INK, 1.6)
    for x in (50, 330, 640):
        s.rect(x, 178, 14, 78, WOOD, INK, 1.4)
    s.line(10, 256, 690, 256, GREY, 2)
    for x, words, colour in ((150, t['have'], GOOD), (292, t['owe'], ORANGE)):
        s.rect(x, 126, 124, 34, SAND, colour, 2.6, r=5)
        s.text(x + 62, 149, words, colour, bold=True)
    s.rect(436, 140, 106, 20, BRASS, INK, 1.6, r=3)
    s.text(489, 155, 'PLEASE' if t['owe'] == 'OWE' else 'LÀM ƠN', bold=True, size=14)
    s.arrow(489, 128, 566, 128, ORANGE, 2.4)
    window(s, 578, 34)
    s.add(kit.person('oliver', 60, 256, 1.05), kit.cat(230, 256, .8))
    return s


def boxes(t, num):
    s = Sheet(700, 230)
    for i in range(L):
        x = 14 + i * 136
        s.rect(x, 20, 126, 126, SAND, INK, 2, r=6)
        for j in range(K):
            a, b = x + 8 + j % 2 * 57, 28 + j // 2 * 57
            s.rect(a, b, 53, 53, '#fff', BLUE, 1.6, r=12)
            for m in range(B // K):
                s.dot(a + 14 + m * 12.5, b + 27, BLUE, 5)
        s.text(x + 63, 172, t['bags'], GREY, size=15)
    s.text(350, 212, t['all'], bold=True, size=19)
    return s


def anatomy(t, num):
    s = Sheet(700, 330)
    pieces = ("theorem dvd_trans'", '(a b c : ℕ)', '(h1 : a ∣ b)', '(h2 : b ∣ c)', ': a ∣ c', ':= by')
    colours = (GREY, BLUE, GOOD, GOOD, ORANGE, GREY)
    for i, (code, words, colour) in enumerate(zip(pieces, t['parts'], colours, strict=True)):
        y = 14 + i * 52
        s.rect(30, y, 260, 40, BRASS, INK, 1.6, r=4)
        s.add(f'<text x="160" y="{y + 26}" text-anchor="middle" font-family="Menlo, DejaVu Sans Mono, monospace" font-size="16" fill="{INK}">{code}</text>')
        s.line(294, y + 20, 352, y + 20, colour, 2.4)
        s.dot(352, y + 20, colour, 4)
        s.text(368, y + 26, words, INK if colour == GREY else colour, at='start', bold=True)
    return s


def moments(t, num):
    s = Sheet(700, 300)
    opened = ['k,  b = a · k', 'l,  c = b · l']
    have = (['a ∣ b', 'b ∣ c'], opened, opened, opened, opened)
    owe = (['a ∣ c'], ['a ∣ c'], ['c', '= a · (k · l)'], ['a · k · l', '= a · (k · l)'], [t['empty']])
    for i in range(5):
        x = 8 + i * 140
        s.text(x + 62, 24, t['steps'][i], bold=True, size=15)
        s.rect(x, 40, 124, 96, '#fff', GOOD, 2.2, r=6)
        s.text(x + 62, 62, t['have'], GOOD, bold=True, size=14)
        for j, words in enumerate(have[i]):
            s.text(x + 62, 90 + j * 26, words, size=16)
        s.rect(x, 156, 124, 110, '#fff', ORANGE, 2.2, r=6)
        s.text(x + 62, 178, t['owe'], ORANGE, bold=True, size=14)
        for j, words in enumerate(owe[i]):
            s.text(x + 62, (220 if len(owe[i]) == 1 else 208) + j * 26, words, GREY if i == 4 else INK, italic=i == 4, bold=i in (0, 2, 3), size=16)
        if i < 4:
            s.line(x + 126, 212, x + 132, 212, INK, 2.2)
            s.poly([(x + 138, 212), (x + 130, 207), (x + 130, 217)], INK, INK)
    return s


def orders(t, num):
    s = Sheet(700, 310)
    for x, head, goals, finds, good in ((20, 'rw [hl, hk]', ['c = a · (k · l)', 'b · l = a · (k · l)', 'a · k · l = a · (k · l)'], t['find'], True), (370, 'rw [hk, hl]', ['c = a · (k · l)'], [t['find'][1]], False)):
        s.rect(x + 50, 12, 210, 34, BRASS, INK, 1.6, r=4)
        s.add(f'<text x="{x + 155}" y="34" text-anchor="middle" font-family="Menlo, DejaVu Sans Mono, monospace" font-size="17" fill="{INK}">{head}</text>')
        for i, words in enumerate(goals):
            y = 64 + i * 76
            s.rect(x + 20, y, 270, 40, SAND, INK, 1.8, r=8)
            s.text(x + 155, y + 26, words, bold=True, size=17)
        for i, words in enumerate(finds):
            y = 106 + i * 76
            s.arrow(x + 155, y, x + 155, y + 32, GOOD if good else RED, 2.6)
            s.text(x + 170, y + 21, words, GOOD if good else RED, at='start', bold=True, size=15)
        if good:
            s.text(x + 155, 292, t['yes'], GOOD, bold=True, size=20)
        else:
            s.text(x + 155, 166, t['none'], RED, bold=True)
            s.text(x + 155, 206, t['no'], RED, bold=True, size=20)
    return s


def twenty(t, num):
    s = Sheet(700, 200)
    for r in range(2):
        y = 14 + r * 92
        s.text(74, y + 24, 'n', at='end', italic=True, bold=True)
        s.text(74, y + 58, t['rest'], at='end', size=14)
        for i in range(10):
            n = r * 10 + i
            x = 84 + i * 60
            s.text(x + 26, y + 24, n, bold=True)
            s.cell(x, y + 34, 52, 36, SQUARES[n], BLUE if SQUARES[n] == 0 else ORANGE, .2 if SQUARES[n] == 0 else .35, INK, bold=True)
    return s


def brass(t, num):
    s = Sheet(700, 470)
    ys = [12 + i * 50 for i in range(9)]
    for i, (y, words) in enumerate(zip(ys, t['page'], strict=True)):
        owed = i in (4, 7)
        s.rect(60, y, 230, 36, '#fff' if owed else BRASS, RED if owed else INK, 2.4 if owed else 1.6, r=5)
        s.text(175, y + 24, words, bold=True)
        if i < 8:
            s.line(175, y + 38, 175, y + 48, INK, 2)
    s.rect(430, 236, 220, 56, '#fff', RED, 2.6, r=8)
    s.text(540, 270, t['debt'], RED, bold=True, size=17)
    s.line(294, ys[4] + 18, 428, 252, RED, 2.4, '7 5')
    s.line(294, ys[7] + 18, 428, 276, RED, 2.4, '7 5')
    s.line(620, 294, 620, 320, GREY, 1.6)
    s.rect(572, 320, 96, 38, RED, r=5)
    s.text(620, 344, t['ticket'], '#fff', bold=True, size=14)
    s.path(f'M60 {ys[1] + 18}C18 120 18 340 58 {ys[8] + 14}', stroke=INK, width=2)
    return s


def draw(lang, t, num):
    pictures = (bench, boxes, anatomy, moments, orders, twenty, brass)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
