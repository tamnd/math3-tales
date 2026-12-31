"""Pictures for F1 10.9: the window, a strip and a rule, the list with two slots, the shelf, what a yes is for, what rests on what."""
import runpy
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both

H = runpy.run_path(str(Path(__file__).parent.with_name('01-same-size') / 'hotel.py'))
box, sheets, porter, WOOD, DARK, LAMP = (H[k] for k in ('box', 'sheets', 'porter', 'WOOD', 'DARK', 'LAMP'))

TEXT = {
    'en': dict(
        sign='half a page', bag='100 pages', strip='a list on paper', end='here the paper ends', place='place', number='number',
        rule='the rule', twice='two times', page='page', beat='beat', answer=['strike', 'or rest'], new='the new pattern', opp='the opposite',
        word='inferInstance', order='go to the shelf', top=('fractions are countable', 'a proof on the shelf'),
        mid=[('pairs are countable', 'a proof'), ('parts of countable ones', 'a proof')], low=('a few basic rules', 'taken without a proof'),
        paper='on the paper: 5 things, 4 places', mind='in the head: 13 umbrellas, 12 holes', yes='yes', noyes='no answer',
        a=('a rule on one line', 'holds an endless list'), b=('a letter f', 'stands for each list'), c=('five lines', 'each step right for each f'),
        d=('proofs from the shelf', 'fetched with one word'), e=('yes', 'to exactly the claim on the paper'),
        titles=['A small window with a grille, two hands, Alice with a form and Oliver with a suitcase', 'A strip with even numbers and a rule that doubles',
                'The list f with two slots and the new pattern with one slot', 'A word that goes to the shelf, and proofs that rest on proofs',
                'Five things in four places on the paper, thirteen umbrellas and twelve holes in the head', 'What rests on what: rule, letter, steps and the yes']),
    'vi': dict(
        sign='nửa trang giấy', bag='100 trang', strip='danh sách trên giấy', end='đến đây hết giấy', place='vị trí', number='số',
        rule='quy tắc', twice='nhân hai', page='trang', beat='nhịp', answer=['gõ', 'hoặc nghỉ'], new='điệu mới', opp='làm ngược lại',
        word='inferInstance', order='hãy đến kệ', top=('phân số là đếm được', 'một chứng minh trên kệ'),
        mid=[('các cặp số là đếm được', 'một chứng minh'), ('phần của tập đếm được', 'một chứng minh')], low=('một ít quy tắc gốc', 'nhận mà không chứng minh'),
        paper='trên giấy: 5 vật, 4 chỗ', mind='trong đầu: 13 chiếc ô, 12 cái lỗ', yes='được', noyes='chưa trả lời',
        a=('quy tắc trên một dòng', 'ghi được danh sách vô tận'), b=('một chữ cái f', 'thay cho mọi danh sách'), c=('năm dòng', 'bước nào cũng đúng với mọi f'),
        d=('chứng minh trên kệ', 'lấy xuống bằng một từ'), e=('được', 'cho đúng điều viết trên giấy'),
        titles=['Ô cửa nhỏ có song sắt, hai bàn tay, Alice cầm tờ khai và Oliver xách va li', 'Một dải giấy ghi số chẵn và một quy tắc nhân hai',
                'Danh sách f có hai khe và điệu mới có một khe', 'Một từ đi đến kệ, và những chứng minh dựa trên chứng minh',
                'Trên giấy năm vật vào bốn chỗ, trong đầu mười ba chiếc ô và mười hai cái lỗ', 'Cái gì dựa trên cái gì: quy tắc, chữ cái, các bước và tiếng được']),
}


def window(t, num):
    s = Sheet(700, 330)
    s.rect(30, 20, 300, 290, '#e6ddcc', DARK, 2.2, r=8)
    s.text(400, 112, t['sign'], bold=True)
    s.line(388, 120, 360, 218, GREY, 1.6)
    s.rect(80, 78, 200, 160, '#4a4f58', DARK, 3)
    s.poly([(150, 100), (210, 100), (232, 134), (128, 134)], '#4f7f52', INK, 1.6)
    s.poly([(132, 135), (228, 135), (262, 236), (98, 236)], LAMP, LAMP, 1)
    for x, w in ((120, 1), (240, -1)):
        s.poly([(x, 236), (x + 30 * w, 236), (x + 40 * w, 206), (x + 24 * w, 200)], '#8d9199', INK, 1.4)
        s.dot(x + 40 * w, 206, '#f0cba8', 9)
    for k in range(9):
        s.line(80 + 25 * k, 78, 80 + 25 * k, 238, '#23262b', 3)
    s.rect(70, 240, 220, 16, WOOD, DARK, 1.8)
    s.rect(130, 256, 100, 7, '#23262b', INK, 1)
    s.add(kit.person('alice', 400, 306, 1.2, -1))
    s.rect(340, 222, 40, 27, '#fff', INK, 1.4)
    s.line(346, 231, 374, 231, INK, 1.2)
    s.add(kit.person('oliver', 490, 306, 1.2, -1))
    s.rect(524, 236, 106, 70, '#a9713f', INK, 2, r=7)
    s.rect(562, 224, 30, 12, 'none', INK, 3, r=4)
    s.text(577, 277, t['bag'], '#fff', size=15, bold=True)
    porter(s, 662, 306, 1.2, -1)
    return s


def rule(t, num):
    s = Sheet(700, 250)
    s.text(24, 28, t['strip'], at='start', bold=True)
    for k in range(10):
        s.rect(24 + 48 * k, 42, 48, 40, '#fff', INK, 1.5)
        s.text(48 + 48 * k, 68, 2 * k)
    s.line(512, 34, 512, 92, ORANGE, 3)
    s.text(526, 68, t['end'], at='start')
    s.text(24, 134, t['rule'], at='start', bold=True)
    s.rect(250, 142, 200, 84, '#dfeaf6', BLUE, 2.2, r=12)
    s.text(350, 180, t['twice'], bold=True)
    s.text(350, 206, '2n')
    s.arrow(150, 184, 244, 184, INK, 2.2)
    s.arrow(456, 184, 550, 184, INK, 2.2)
    s.text(100, 166, t['place'])
    s.text(100, 192, '500', size=20, bold=True)
    s.text(600, 166, t['number'])
    s.text(600, 192, '1000', size=20, bold=True)
    return s


def slots(t, num):
    s = Sheet(700, 360)
    s.text(74, 48, t['page'] + ' k', bold=True)
    s.text(74, 108, t['beat'] + ' n', bold=True)
    s.arrow(122, 43, 226, 58, INK, 2.2)
    s.arrow(122, 103, 226, 90, INK, 2.2)
    s.rect(230, 32, 130, 84, '#dfeaf6', BLUE, 2.2, r=12)
    s.text(295, 82, 'f', size=22, bold=True)
    s.arrow(364, 74, 556, 74, INK, 2.2)
    s.text(626, 68, t['answer'][0])
    s.text(626, 90, t['answer'][1])
    s.rect(130, 172, 420, 172, '#fdf6ea', ORANGE, 2, r=14)
    s.text(340, 198, t['new'], bold=True)
    s.text(64, 268, t['beat'] + ' n', bold=True)
    s.line(106, 263, 160, 263, INK, 2.2)
    s.arrow(160, 263, 226, 240, INK, 2.2)
    s.arrow(160, 263, 226, 288, INK, 2.2)
    s.text(184, 234, 'n')
    s.text(184, 302, 'n')
    s.rect(230, 222, 100, 84, '#dfeaf6', BLUE, 2.2, r=12)
    s.text(280, 271, 'f', size=22, bold=True)
    s.arrow(334, 264, 388, 264, INK, 2.2)
    s.rect(392, 236, 140, 56, '#fff', INK, 1.8, r=12)
    s.text(462, 269, t['opp'])
    s.arrow(536, 264, 584, 264, INK, 2.2)
    s.text(642, 258, t['answer'][0])
    s.text(642, 280, t['answer'][1])
    return s


def shelf(t, num):
    s = Sheet(700, 330)
    s.rect(20, 32, 190, 64, '#fff', INK, 1.8, r=6)
    s.text(115, 60, t['word'], bold=True)
    s.text(115, 82, t['order'], size=14)
    s.arrow(214, 64, 318, 64, INK, 2.2)
    s.rect(230, 14, 460, 302, 'none', DARK, 2.4, r=10)
    s.arrow(356, 142, 420, 100, GREY, 2)
    s.arrow(570, 142, 506, 100, GREY, 2)
    s.arrow(420, 238, 356, 214, GREY, 2)
    s.arrow(506, 238, 570, 214, GREY, 2)
    box(s, 322, 32, 280, 64, *t['top'], fill='#dfeaf6', stroke=BLUE)
    box(s, 244, 146, 212, 64, *t['mid'][0], fill='#fff')
    box(s, 468, 146, 212, 64, *t['mid'][1], fill='#fff')
    box(s, 332, 242, 260, 64, *t['low'], fill='#fdeedd', stroke=ORANGE)
    s.add(kit.cat(110, 306, 1))
    return s


def claims(t, num):
    s = Sheet(700, 290)
    s.rect(14, 14, 326, 262, '#fff', BLUE, 2.2, r=12)
    s.rect(360, 14, 326, 262, '#f1f1ef', GREY, 2, r=12)
    s.text(177, 42, t['paper'], bold=True, size=15)
    s.text(523, 42, t['mind'], bold=True, size=15)
    goal = [0, 1, 1, 2, 3]
    for k, g in enumerate(goal):
        x, y = 61 + 58 * k, 82 + 0 * g
        s.arrow(x, y + 11, 90 + 58 * g + (7 * (k - 1.5) if g == 1 else 0), 152, GREY, 2)
        s.rect(x - 9, y - 14, 18, 17, ORANGE if g == 1 else '#8d9199', INK, 1.5, r=3)
        s.rect(x - 16, y + 1, 32, 6, ORANGE if g == 1 else '#8d9199', INK, 1.5, r=3)
    s.rect(56, 154, 242, 10, WOOD, DARK, 1.6)
    for g in range(4):
        x = 90 + 58 * g
        s.path(f'M {x} 164 V 180 A 7 7 0 0 0 {x + 14} 180 V 174', stroke=INK, width=3)
    for k in range(13):
        x = 385 + 23 * k
        s.line(x, 80, x, 98, INK, 2)
        s.poly([(x - 10, 82), (x - 7, 73), (x, 69), (x + 7, 73), (x + 10, 82)], INK, INK, 1)
    for k in range(12):
        s.rect(387 + 23 * k, 158, 17, 26, '#dfeaf6', INK, 1.5, r=4)
    s.rect(117, 206, 120, 46, '#dff0e2', '#4f7f52', 2.6, r=8)
    s.text(177, 236, t['yes'], '#2f5f38', size=20, bold=True)
    s.rect(443, 206, 160, 46, '#fff', GREY, 1.6, r=8)
    s.text(523, 235, t['noyes'], size=15)
    return s


def rests(t, num):
    s = Sheet(700, 340)
    s.arrow(150, 254, 150, 210, GREY, 2)
    s.arrow(150, 136, 270, 96, GREY, 2)
    s.arrow(550, 136, 430, 96, GREY, 2)
    s.arrow(410, 256, 294, 208, GREY, 2)
    box(s, 20, 258, 260, 66, *t['a'], fill='#fdeedd', stroke=ORANGE)
    box(s, 410, 258, 270, 66, *t['b'], fill='#fdeedd', stroke=ORANGE)
    box(s, 20, 140, 270, 66, *t['c'])
    box(s, 410, 140, 270, 66, *t['d'])
    box(s, 210, 26, 280, 66, *t['e'], fill='#dfeaf6', stroke=BLUE)
    s.add(kit.cat(630, 92, .8))
    return s


both(lambda lang, t, num: sheets((window, rule, slots, shelf, claims, rests), t, num, lang), TEXT)
