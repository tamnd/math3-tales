"""The seven pictures of F1 5.7: the small window, a rule with its type, two names on one hook, what rests on what, the way back, two sentences, the road."""
import sys
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import SHARED, TRIED, double

sys.path.append(str(Path(__file__).resolve().parents[1]))
from cloak import BRASS, RED, TAG, coat, rail, umbrella  # noqa: E402

GOOD = '#3f7d5a'
TEXT = {
    'en': dict(no='no', yes='yes', into='goes in', out='comes out', number='a natural number', type='type: ℕ → ℕ', names=['Mr a', 'Mr b'], list='the list',
               so='If no hook is shared:', one='one guest, two names', claim='No two umbrellas share a hook.', same='a and b are the same ticket: a = b',
               calc='If 2a = 2b, then a = b.', note='h: a and b have the same hook, so 2a = 2b', tools=['intro', 'omega', 'have'],
               way=['guest', 'ticket', 'hook'], steps=['first step f', 'second step g'], goal=['same guest', 'same ticket', 'same hook'], enough='enough:', mark=['goal', 'given: h'],
               wrote='"For each umbrella there is a hook."', meant='"For each hook there is an umbrella."',
               road=[('Examples', 'a hundred are not all'), ('Language', 'a rule and its type'), ('Two names', 'one hook, one ticket'), ('Proof', 'each line has a reason'),
                     ('Backwards', 'what would be enough?'), ('Meaning', 'a person must judge')],
               titles=['Oliver stands before a small window with a grille. Behind it are two grey sleeves, a lamp and a stamp, in front of it a stack of tickets. On a sign stands "no"',
                       'A box with the rule n goes to 2n. The number 7 goes in, the number 14 comes out. On the box is a tag with the type',
                       'A list with the names a and b. Two arrows lead to one coat on hook 12, and beside it stands one gentleman',
                       'Four blocks on each other. At the bottom is the note h, above it the calculation, then a = b, and on top the claim',
                       'Above, two arrows from guest to ticket to hook. Below, two arrows back from the same guest to the same ticket and to the same hook',
                       'On the left, three umbrellas each have an arrow to a hook. On the right, seven hooks ask for an umbrella, and those with an odd number find none',
                       'Six steps: examples, language, two names, proof, backwards, meaning']),
    'vi': dict(no='không', yes='đúng', into='đưa vào', out='nhận ra', number='một số tự nhiên', type='kiểu: ℕ → ℕ', names=['ông a', 'ông b'], list='danh sách',
               so='Nếu không có móc chung:', one='một khách, hai tên', claim='Không có hai chiếc ô nào chung móc.', same='a và b là cùng một vé: a = b',
               calc='Nếu 2a = 2b thì a = b.', note='h: a và b có cùng một móc, nên 2a = 2b', tools=['intro', 'omega', 'have'],
               way=['khách', 'vé', 'móc'], steps=['bước thứ nhất f', 'bước thứ hai g'], goal=['cùng một khách', 'cùng một vé', 'cùng một móc'], enough='chỉ cần:', mark=['đích', 'đã cho: h'],
               wrote='"Mỗi chiếc ô đều có một cái móc."', meant='"Mỗi cái móc đều có một chiếc ô."',
               road=[('Ví dụ', 'một trăm chưa phải là tất cả'), ('Ngôn ngữ', 'quy tắc và kiểu'), ('Hai cái tên', 'cùng móc thì cùng vé'), ('Chứng minh', 'dòng nào cũng có lý do'),
                     ('Đi lùi', 'cần gì là đủ?'), ('Ý định', 'con người phải tự xét')],
               titles=['Oliver đứng trước ô cửa nhỏ có song sắt. Bên trong có hai ống tay áo xám, một ngọn đèn và một con dấu, phía trước là một chồng vé. Trên tấm biển có chữ "không"',
                       'Một chiếc hộp có quy tắc n ứng với 2n. Số 7 đi vào, số 14 đi ra. Trên hộp có tấm biển ghi kiểu',
                       'Danh sách có hai tên a và b. Hai mũi tên cùng dẫn đến một chiếc áo ở móc 12, bên cạnh là một vị khách',
                       'Bốn khối chồng lên nhau. Dưới cùng là tờ giấy h, trên đó là phép tính, rồi a = b, và trên cùng là điều khẳng định',
                       'Ở trên, hai mũi tên từ khách đến vé đến móc. Ở dưới, hai mũi tên lùi từ cùng một khách đến cùng một vé đến cùng một móc',
                       'Bên trái, ba chiếc ô đều có mũi tên đến một cái móc. Bên phải, bảy cái móc đi tìm ô, và các móc số lẻ không tìm được',
                       'Sáu bước: ví dụ, ngôn ngữ, hai cái tên, chứng minh, đi lùi, ý định']),
}


def window(s, x, y, w, h):
    """The small window: a lamp, two grey sleeves with hands, a stamp, a grille in front and a slot below."""
    m, desk = x + w / 2, y + h - 16
    s.rect(x - 12, y - 12, w + 24, h + 44, '#6b4a32', INK, 2)
    s.rect(x, y, w, h, '#5d4c33', INK, 1.4)
    s.poly([(m - 24, y + 36), (x + 10, desk), (x + w - 10, desk), (m + 24, y + 36)], '#ffe9a8', 'none', 0)
    s.line(m, y, m, y + 12, INK, 3)
    s.poly([(m - 16, y + 12), (m + 16, y + 12), (m + 32, y + 38), (m - 32, y + 38)], '#2f7a55', INK, 1.8)
    s.rect(x, desk, w, 16, '#8a6242', INK, 1)
    for a, b in ((x + 2, m - 28), (x + w - 2, m + 28)):
        s.line(a, desk - 12, b, desk - 9, '#8b8f94', 19)
        s.dot(b, desk - 9, kit.SKIN, 9)
    s.path(f'M{m - 11} {desk - 2}h22v-7h-7v-13h-8v13h-7z', RED, INK, 1.4)
    for k in range(1, 7):
        s.line(x + w * k / 7, y, x + w * k / 7, y + h, '#22262b', 3.5)
    s.line(x, y + h * .5, x + w, y + h * .5, '#22262b', 3.5)
    s.rect(m - 46, y + h + 10, 92, 9, '#14161a', INK, 1, 4)


def ticket(s, x, y, n):
    s.rect(x - 24, y - 14, 48, 28, TAG, BRASS, 1.5, 4)
    s.text(x, y + 6, n, bold=True)


def visit(t):
    s = Sheet(700, 310)
    window(s, 296, 40, 190, 150)
    s.rect(120, 240, 570, 16, '#8a6242', INK, 1.6)
    s.rect(136, 256, 538, 40, '#a57f5b', INK, 1.4)
    s.add(kit.person('oliver', 80, 296, 1.35, 1, 18))
    for k in range(9):
        s.rect(196, 232 - 8 * k, 64, 7, TAG, BRASS, 1.2, 2)
    ticket(s, 228, 150, TRIED)
    for k, n in enumerate((101, 102, 103)):
        ticket(s, 560 + 52 * k, 225, n)
    s.rect(536, 74, 92, 48, '#ffffff', ORANGE, 2.5, 6)
    s.text(582, 106, t['no'], ORANGE, size=24, bold=True)
    s.line(499, 98, 536, 98, ORANGE, 2.5)
    return s


def machine(t):
    s = Sheet(700, 230)
    s.rect(240, 66, 220, 116, SAND, BRASS, 2.5, 12)
    s.text(350, 118, 'double', BLUE, size=22, bold=True)
    s.text(350, 152, 'n ↦ 2n', size=20)
    s.rect(272, 34, 156, 34, TAG, BRASS, 1.6, 6)
    s.text(350, 57, t['type'], bold=True)
    for x, n, word in ((90, 7, t['into']), (610, double(7), t['out'])):
        s.dot(x, 124, '#ffffff', 30)
        s.ring(x, 124, 30, None, BLUE, 2.5, '')
        s.text(x, 132, n, BLUE, size=22, bold=True)
        s.text(x, 78, word, bold=True)
        s.text(x, 184, t['number'], GREY)
    s.arrow(128, 124, 232, 124, INK, 2.5)
    s.arrow(468, 124, 572, 124, INK, 2.5)
    return s


def twice(t):
    s = Sheet(700, 270)
    s.rect(24, 46, 150, 160, '#ffffff', GREY, 2, 6)
    s.text(99, 34, t['list'], bold=True)
    for y, name in zip((96, 164), t['names'], strict=True):
        s.line(44, y + 14, 154, y + 14, PALE, 1.5)
        s.text(99, y + 4, name, BLUE, size=20, bold=True)
    rail(s, 280, 400, 70, (340,), (SHARED,))
    coat(s, 340, 88, RED)
    s.arrow(182, 94, 296, 118, BLUE, 2.6)
    s.arrow(182, 162, 296, 142, BLUE, 2.6)
    s.text(500, 98, t['so'], GREY)
    s.arrow(420, 130, 560, 130, INK, 2.5)
    s.add(kit.person(('edmund', dict(coat='#3a4a6b', hair='#8a8f96')), 630, 214, 1.25, -1, -50))
    s.text(590, 246, t['one'], bold=True)
    return s


def tower(t):
    s = Sheet(700, 316)
    rows = [(150, 400, t['claim'], 'example', TAG), (130, 440, t['same'], t['tools'][0], '#ffffff'), (110, 480, t['calc'], t['tools'][1], '#ffffff'),
            (90, 520, t['note'], t['tools'][2], SAND)]
    for i, (x, w, words, tool, fill) in enumerate(rows):
        y = 16 + 74 * i
        s.rect(x, y, w, 66, fill, BRASS if i in (0, 3) else INK, 2, 8)
        s.text(x + 14, y + 22, tool, BLUE, 'start', 14, True)
        s.text(x + w / 2, y + 44, words, bold=i == 0)
        s.path(f'M{x + w - 28} {y + 33}l7 8l12 -16', 'none', GOOD, 3.5)
    return s


def back(t):
    s = Sheet(700, 280)
    xs = (110, 350, 590)
    for x, word in zip(xs, t['way'], strict=True):
        s.rect(x - 60, 40, 120, 44, SAND, BRASS, 2, 10)
        s.text(x, 68, word, bold=True)
    for i, word in enumerate(t['steps']):
        s.arrow(xs[i] + 66, 62, xs[i + 1] - 66, 62, INK, 2.4)
        s.text((xs[i] + xs[i + 1]) / 2, 28, word, GREY)
    s.line(30, 118, 670, 118, PALE, 1.6)
    for i, (x, word) in enumerate(zip(xs, t['goal'], strict=True)):
        s.rect(x - 72, 172, 144, 46, '#ffffff', (ORANGE, INK, GOOD)[i], 2.4, 10)
        s.text(x, 201, word, bold=True)
    for i in (0, 1):
        s.arrow(xs[i] + 78, 195, xs[i + 1] - 78, 195, ORANGE, 2.6)
        s.text((xs[i] + xs[i + 1]) / 2, 158, t['enough'], ORANGE)
        s.text((xs[i] + xs[i + 1]) / 2, 234, ('apply hf', 'apply hg')[i], BLUE, size=14)
    s.text(xs[0], 246, t['mark'][0], ORANGE, bold=True)
    s.text(xs[2], 246, t['mark'][1], GOOD, bold=True)
    return s


def sentences(t):
    s = Sheet(700, 330)
    for x0, words, answer, colour in ((10, t['wrote'], t['yes'], GOOD), (360, t['meant'], t['no'], ORANGE)):
        s.rect(x0, 8, 330, 314, '#ffffff', PALE, 1.8, 10)
        s.text(x0 + 165, 38, words, bold=True)
        hooks = [x0 + 32 + 44 * k for k in range(7)]
        rail(s, x0 + 12, x0 + 318, 112, hooks, range(1, 8))
        for n in (1, 2, 3):
            x = hooks[double(n) - 1]
            umbrella(s, x, 214, BLUE, .7)
            s.text(x + 2, 296, n, BLUE, bold=True)
            if colour == GOOD:
                s.arrow(x, 208, x, 142, BLUE, 2.4)
            else:
                s.arrow(x, 142, x, 208, BLUE, 2.4)
        if colour == ORANGE:
            for x in hooks[::2]:
                s.arrow(x, 142, x, 190, ORANGE, 2.4)
                s.text(x, 214, '?', ORANGE, size=20, bold=True)
        s.text(x0 + 165, 64, answer, colour, size=18, bold=True)
    return s


def draw(lang, t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    for i, (sheet, title) in enumerate(zip((visit(t), machine(t), twice(t), tower(t), back(t), sentences(t), s), t['titles'], strict=True), 1):
        sheet.save(f'{i:02d}', lang, title)


both(draw, TEXT)
