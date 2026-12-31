"""The six pictures of F1 11.7: the queue, the receipts, two replacements, one ticket for the class, a word missing, planks."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import lowest, words

GREEN, RED, WORKS = '#4d7c5a', '#b3261e', ('nell', dict(h=146, coat='#5d6672', hair='#4b3a2e'))
TEXT = {
    'en': dict(yes='yes', no='no', first='the first line', second='the second line', used=['add_succ', 'ih'], same='the same on both sides',
               family='tickets of one fare, and so on', drawer='the drawer', keep='in lowest terms', right='plus of Tuesday', lost='one word missing', counted='counted, but nobody moved',
               planks=[[(60, 580, '0 + n = n, for all n', 'the man at the window said "yes"')], [(60, 280, 'The two lines of plus', 'one for zero, one for succ'), (360, 280, 'Induction', 'the lamp of 0 and one step')],
                       [(60, 580, 'The first piece of paper', 'exactly the numbers that the two lines make')]],
               titles=['A window with a grille and two grey sleeves behind it. In front stand a woman with two pencils, then Alice, Oliver and Professor Abel', 'Three receipts for 0, 1 and 2: zero, succ zero, and succ of succ zero. The first comes from the first line, the others from the second line',
                       'Three equations under each other. The left side is changed twice, by add_succ and by ih. In the last one both sides are the same', 'On the left tickets 3 for 4, 6 for 8, 9 for 12 and 12 for 16. An arrow leads to a drawer with the ticket 3 for 4',
                       'Two streets from 3. Above, two steps lead to 5. Below, two loops stay at house 3', 'Planks: 0 plus n is n lies on the two lines of plus and on induction, and these lie on the first piece of paper']),
    'vi': dict(yes='được', no='không', first='dòng thứ nhất', second='dòng thứ hai', used=['add_succ', 'ih'], same='hai vế như nhau',
               family='những tấm vé cùng giá, và tiếp nữa', drawer='ngăn kéo', keep='đã tối giản', right='phép cộng hôm thứ Ba', lost='thiếu một từ', counted='đếm đủ mà không đi',
               planks=[[(60, 580, '0 + n = n, với mọi n', 'người thư ký nói "được"')], [(60, 280, 'Hai dòng của phép cộng', 'một dòng cho zero, một dòng cho succ'), (360, 280, 'Quy nạp', 'ngọn đèn của 0 và một bước truyền')],
                       [(60, 580, 'Tờ giấy đầu tiên', 'đúng những số do hai dòng làm ra')]],
               titles=['Một ô cửa có song sắt, phía sau là hai ống tay áo màu xám. Phía trước là một bà có hai cây bút chì, rồi đến Alice, Oliver và Giáo sư Abel', 'Ba tờ biên lai cho 0, 1 và 2: zero, succ zero, và succ của succ zero. Tờ đầu nhờ dòng thứ nhất, hai tờ sau nhờ dòng thứ hai',
                       'Ba đẳng thức xếp dưới nhau. Vế trái được thay hai lần, nhờ add_succ và nhờ ih. Ở đẳng thức cuối, hai vế giống nhau', 'Bên trái là các tấm vé 3 trên 4, 6 trên 8, 9 trên 12 và 12 trên 16. Một mũi tên dẫn tới ngăn kéo có tấm vé 3 trên 4',
                       'Hai con phố bắt đầu từ 3. Ở trên, hai bước dẫn tới 5. Ở dưới, hai vòng tròn ở yên tại nhà số 3', 'Những tấm ván: 0 cộng n bằng n dựa trên hai dòng của phép cộng và trên quy nạp, và hai tấm này dựa trên tờ giấy đầu tiên']),
}


def code(s, x, y, words, colour=INK, at='middle', size=19):
    anchor = f' text-anchor="{at}"'
    s.add(f'<text x="{x:g}" y="{y:g}" font-size="{size}" font-family="Menlo, Consolas, monospace" fill="{colour}"{anchor}>{words}</text>')


def ticket(s, x, y, a, b, colour=INK, fill='#fff', w=86, h=70):
    s.rect(x - w / 2, y - h / 2, w, h, fill, colour, 2.4, r=6)
    s.text(x, y - 8, str(a), colour, bold=True, size=20)
    s.line(x - 18, y, x + 18, y, colour, 2)
    s.text(x, y + 23, str(b), colour, bold=True, size=20)


def queue(t, num):
    s = Sheet(700, 270)
    s.rect(20, 20, 270, 230, SAND, INK, 2)
    s.rect(60, 50, 190, 120, '#fdfbf4', INK, 2.4)
    for x in (96, 214):                                      # two sleeves on the desk behind the grille
        s.line(x, 122, 155 + (x - 155) * .35, 150, '#8b8f96', 17)
        s.dot(155 + (x - 155) * .3, 152, '#f0cba8', 8)
    for x in range(79, 250, 19):
        s.line(x, 50, x, 156, GREY, 3)
    s.rect(50, 170, 210, 12, '#c9b68f', INK, 1.6)
    s.poly([(196, 160), (246, 160), (256, 176), (206, 176)], '#fff', INK, 1.6)
    for x, word, colour in ((105, 'yes', GREEN), (205, 'no', RED)):
        s.rect(x - 38, 200, 76, 34, '#fff', colour, 2, r=8)
        s.text(x, 223, t[word], colour, bold=True)
    s.add(kit.person(WORKS, 372, 250, 1.2, -1, 24))
    for tip in ((-1), 1):                                    # a pencil behind each ear
        s.line(372 + tip * 15, 92, 372 + tip * 24, 70, '#c79a2b', 5)
        s.dot(372 + tip * 25, 67, INK, 2.4)
    s.poly([(296, 88), (324, 82), (329, 112), (301, 118)], '#fff', INK, 1.6)
    s.add(kit.person('alice', 458, 250, 1.12, -1), kit.person('oliver', 540, 250, 1.12, -1), kit.person('abel', 636, 250, 1.12, -1))
    return s


def receipts(t, num):
    s = Sheet(700, 210)
    for n, (x, w) in enumerate(((95, 130), (300, 160), (555, 240))):
        colour = ORANGE if n == 0 else BLUE
        s.poly([(x - w / 2, 58), (x + w / 2, 58), (x + w / 2, 128), *((x + w / 2 - w / 8 * (k + .5) if k % 2 == 0 else x + w / 2 - w / 8 * (k + .5), 120 if k % 2 == 0 else 128) for k in range(8)), (x - w / 2, 128)], '#fff', colour, 2)
        code(s, x, 96, words(n), colour)
        s.text(x, 40, str(n), bold=True, size=22)
        s.text(x, 164, t['first' if n == 0 else 'second'], colour)
    s.arrow(166, 88, 214, 88, BLUE, 2.6)
    s.arrow(386, 88, 430, 88, BLUE, 2.6)
    return s


def rewrite(t, num):
    s = Sheet(700, 280)
    rows = (('add zero (succ k)', 'succ k', INK), ('succ (add zero k)', 'succ k', BLUE), ('succ k', 'succ k', GREEN))
    for i, (left, right, colour) in enumerate(rows):
        y = 48 + i * 88
        s.rect(60, y - 28, 250, 44, SAND if i < 2 else '#e3eee6', colour, 2, r=6)
        code(s, 185, y, left, colour)
        s.text(345, y + 1, '=', size=22, bold=True)
        s.rect(380, y - 28, 130, 44, '#fff' if i < 2 else '#e3eee6', INK if i < 2 else GREEN, 2, r=6)
        code(s, 445, y, right, INK if i < 2 else GREEN)
        if i < 2:
            s.arrow(185, y + 20, 185, y + 56, ORANGE, 2.6)
            code(s, 202, y + 44, t['used'][i], ORANGE, at='start', size=17)
    s.text(530, 225, t['same'], GREEN, at='start', size=15)
    return s


def drawer(t, num):
    s = Sheet(700, 230)
    s.rect(20, 46, 400, 116, '#fdf6e6', GREY, 1.6, r=16)
    for i, k in enumerate((1, 2, 3, 4)):
        a, b = 3 * k, 4 * k
        ticket(s, 74 + 97 * i, 104, a, b, GREEN if (a, b) == lowest(a, b) else INK, '#e3eee6' if k == 1 else '#fff')
    s.text(220, 192, t['family'])
    s.arrow(432, 104, 490, 104, GREEN, 3)
    s.rect(505, 36, 170, 136, SAND, INK, 2.4, r=6)
    s.rect(505, 152, 170, 34, '#c9b68f', INK, 2.4, r=4)
    s.dot(590, 169, INK, 5)
    ticket(s, 590, 96, *lowest(6, 8), GREEN, '#e3eee6')
    s.text(590, 26, t['drawer'], bold=True)
    s.text(590, 212, t['keep'], GREEN, bold=True)
    return s


def lost(t, num):
    s, at = Sheet(700, 300), lambda n: 130 + 95 * n
    for y, right in ((108, True), (238, False)):
        s.text(20, y - 72, t['right' if right else 'lost'], GREEN if right else RED, at='start', bold=True)
        s.line(at(0) - 30, y + 18, at(5) + 40, y + 18, GREY, 1.6)
        for n in range(6):
            on = n == (5 if right else 3)
            s.poly([(at(n) - 17, y + 18), (at(n) - 17, y - 8), (at(n), y - 24), (at(n) + 17, y - 8), (at(n) + 17, y + 18)], '#fff' if not on else '#e3eee6' if right else '#f6d9d5', INK, 1.8)
            s.text(at(n), y + 11, str(n), bold=True)
        if right:
            for n in (3, 4):
                s.path(f'M{at(n) + 4} {y - 28}C{at(n) + 20} {y - 62} {at(n + 1) - 24} {y - 62} {at(n + 1) - 7} {y - 34}', 'none', GREEN, 2.6)
                s.arrow(at(n + 1) - 11, y - 41, at(n + 1) - 5, y - 28, GREEN, 2.6)
        else:
            for side in (-1, 1):
                x = at(3) + side * 13
                s.path(f'M{x - 4} {y - 24}C{x - 22 + side * 10} {y - 66} {x + 22 + side * 10} {y - 66} {x + 5} {y - 30}', 'none', RED, 2.4)
                s.arrow(x + 7, y - 36, x + 4, y - 25, RED, 2.4)
            s.text(at(3) + 48, y - 46, t['counted'], RED, at='start')
    return s


def planks(t, num):
    """Each plank lies on the planks that it touches."""
    s, rows = Sheet(700, 14 + 74 * len(t['planks'])), t['planks']
    for i, row in enumerate(rows):
        for x, w, title, line in row:
            s.rect(x, 8 + i * 74, w, 72, SAND, INK, r=5)
            s.text(x + w / 2, 38 + i * 74, title, bold=True)
            s.text(x + w / 2, 61 + i * 74, line, size=14)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((queue, receipts, rewrite, drawer, lost, planks), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
