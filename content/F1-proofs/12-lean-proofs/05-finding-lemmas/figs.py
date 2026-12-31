"""The seven pictures of F1 12.5: the drawer, a name taken apart, 12 and 0, four ways, the card for line 6, two pairs of jugs, the paid debt."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import MEASURED_35, MEASURED_42

BRASS, GOOD, WOOD, RED = '#e3c26b', '#398d76', '#b9a27e', '#b5382c'
TEXT = {
    'en': dict(
        inside='the foundry', yard='the yard', goes='and so on', pieces=['less or equal', 'follows from', 'divides'], end='the conclusion', cond='the condition', made='m ≤ n', given='m ∣ n',
        three='12 = 3 · 4', zero='0 = 5 · 0', small='3 is at most 12', big='5 is not at most 0', goal='your goal', ways=['guess the name', 'ask exact?', 'the catalogue', 'search by form'], card='a card', test='#check', own='prove it yourself',
        none='no card', card6='If p is a prime and divides a power of m,', card7='then p divides m.', put=['p = 2', 'm = a', 'second power'], c1='2 is a prime', c2='2 divides a²', line5='line 5', line6='line 6: 2 divides a', cardprime='a card of its own',
        jugs=['3 and 5', '4 and 2'], left='what can be left over', page=['5 a² even', '6 a even', '7 a = 2c', '8 b² = 2c²', '9 b even', '10 against line 2'], big6='p prime, p ∣ mⁿ: then p ∣ m', two='2 is a prime', ch='the jugs of Chapter 8', bolt='first bolt: back', shut='second bolt: shut',
        titles=['A drawer that comes out under the small window and goes through the door and across the yard, with the cat in it and Oliver at a distance',
                'The name le_of_dvd in three pieces, with an arrow from the condition to the conclusion', 'On the left twelve dots in four groups of three, on the right a point at 0 and a bar of length five on a line',
                'A goal, four ways to a card with a red arrow from each to the next, and a fifth way after the last', 'A card with three places filled in; two conditions go in at the bottom and line 6 comes out at the top',
                'The amounts from 1 to 8 for the jugs 3 and 5 and for the jugs 4 and 2', 'Lines 6 and 9 lie on the card and on the fact that 2 is a prime. Beside it one bolt is back and one is shut']),
    'vi': dict(
        inside='xưởng đúc', yard='sân', goes='và cứ thế', pieces=['nhỏ hơn hoặc bằng', 'suy ra từ', 'là ước của'], end='kết luận', cond='điều kiện', made='m ≤ n', given='m ∣ n',
        three='12 = 3 · 4', zero='0 = 5 · 0', small='3 không lớn hơn 12', big='5 lớn hơn 0', goal='đích của bạn', ways=['đoán tên', 'hỏi exact?', 'xem danh mục', 'tìm theo dạng'], card='một tấm thẻ', test='#check', own='tự chứng minh',
        none='không có thẻ', card6='Nếu p là số nguyên tố và là ước của một lũy thừa của m', card7='thì p là ước của m.', put=['p = 2', 'm = a', 'lũy thừa bậc hai'], c1='2 là số nguyên tố', c2='2 là ước của a²', line5='dòng 5', line6='dòng 6: 2 là ước của a', cardprime='có thẻ riêng',
        jugs=['3 và 5', '4 và 2'], left='lượng nước đong được', page=['5 a² chẵn', '6 a chẵn', '7 a = 2c', '8 b² = 2c²', '9 b chẵn', '10 trái với dòng 2'], big6='p nguyên tố, p ∣ mⁿ thì p ∣ m', two='2 là số nguyên tố', ch='hai chiếc bình ở Chương 8', bolt='then thứ nhất: đã mở', shut='then thứ hai: còn đóng',
        titles=['Ngăn kéo thò ra dưới ô cửa nhỏ, đi qua cửa xưởng rồi băng qua sân, con mèo ngồi trong đó và Oliver ở đằng xa',
                'Cái tên le_of_dvd tách làm ba mảnh, mũi tên đi từ điều kiện tới kết luận', 'Bên trái là mười hai chấm chia thành bốn nhóm ba, bên phải là một điểm ở số 0 và một thanh dài năm trên trục số',
                'Một cái đích, bốn cách tìm thẻ có mũi tên đỏ từ cách này sang cách sau, và cách thứ năm sau cùng', 'Tấm thẻ với ba chỗ đã điền; hai điều kiện đi vào từ dưới và dòng 6 đi ra phía trên',
                'Các lượng từ 1 đến 8 với hai bình 3 và 5, và với hai bình 4 và 2', 'Dòng 6 và dòng 9 nằm trên tấm thẻ và trên điều 2 là số nguyên tố. Bên cạnh, một then đã mở và một then còn đóng']),
}


def code(s, x, y, words, size=16, at='middle'):
    s.add(f'<text x="{x}" y="{y}" text-anchor="{at}" font-family="Menlo, DejaVu Sans Mono, monospace" font-size="{size}" fill="{INK}">{words}</text>')


def drawer(t, num):
    s = Sheet(700, 270)
    s.rect(12, 14, 250, 222, '#efe8da', INK, 2)
    s.text(150, 42, t['inside'], GREY, bold=True, size=15)
    s.text(470, 42, t['yard'], GREY, bold=True, size=15)
    s.rect(28, 58, 92, 82, '#8d8579', INK, 2, r=4)
    s.rect(38, 68, 72, 62, '#f7e3a1', INK, 2)
    s.path('M50 130C52 104 96 104 98 130Z', '#8a8d94', INK, 1.4)
    for i in range(1, 5):
        s.line(38 + i * 14.4, 68, 38 + i * 14.4, 130, INK, 2.6)
    s.line(4, 236, 696, 236, GREY, 2)
    s.rect(255, 120, 14, 115, '#fff')
    s.path('M36 162L590 162L590 206L36 206Z', WOOD, INK, 2)
    for i in range(43):
        x = 46 + i * 12.6
        if not 294 < x < 352:
            s.rect(x, 148 - (i * 7) % 5, 9, 26, '#fff', GREY, 1)
    s.rect(36, 168, 554, 38, WOOD, INK, 2)
    s.dot(66, 187, BRASS, 7)
    s.text(620, 193, '. . .', bold=True, size=20)
    s.text(640, 218, t['goes'], GREY, size=14)
    s.add(kit.cat(322, 172, .75), kit.person('oliver', 664, 150, .55, look=-1), kit.person('alice', 180, 236, .95))
    s.line(640, 150, 690, 150, GREY, 1.6)
    return s


def name(t, num):
    s = Sheet(700, 250)
    for (x, w), piece, words, colour in zip(((60, 170), (276, 148), (470, 170)), ('le', 'of', 'dvd'), t['pieces'], (ORANGE, GREY, GOOD), strict=True):
        s.rect(x, 20, w, 54, BRASS, INK, 1.8, r=5)
        code(s, x + w / 2, 55, piece, 24)
        s.text(x + w / 2, 104, words, INK if colour == GREY else colour, bold=True)
    s.text(253, 55, '_', bold=True, size=24)
    s.text(447, 55, '_', bold=True, size=24)
    s.rect(60, 142, 170, 48, '#fff', ORANGE, 2.4, r=8)
    s.text(145, 173, t['made'], ORANGE, bold=True, size=20)
    s.rect(470, 142, 170, 48, '#fff', GOOD, 2.4, r=8)
    s.text(555, 173, t['given'], GOOD, bold=True, size=20)
    s.arrow(464, 166, 238, 166, INK, 3)
    s.text(145, 218, t['end'], GREY)
    s.text(555, 218, t['cond'], GREY)
    return s


def small_print(t, num):
    s = Sheet(700, 210)
    for i in range(4):
        s.rect(24 + i * 78, 24, 72, 32, SAND, BLUE, 1.8, r=8)
        for j in range(3):
            s.dot(40 + i * 78 + j * 20, 40, BLUE, 6)
    s.rect(24, 74, 72, 32, '#fff', BLUE, 2.4, r=8)
    s.text(60, 96, '3', BLUE, bold=True)
    s.text(177, 146, t['three'], bold=True, size=18)
    s.text(177, 178, t['small'], GOOD, bold=True)
    s.line(362, 16, 362, 192, GREY, 1.4, '5 5')
    s.line(410, 84, 660, 84, INK, 2)
    for i in range(6):
        s.line(430 + i * 40, 79, 430 + i * 40, 89, INK, 1.8)
        s.text(430 + i * 40, 110, i, bold=i in (0, 5))
    s.dot(430, 84, BLUE, 7)
    s.rect(430, 24, 200, 32, '#fff', RED, 2.4, r=8)
    s.text(530, 46, '5', RED, bold=True)
    s.text(530, 146, t['zero'], bold=True, size=18)
    s.text(530, 178, t['big'], RED, bold=True)
    return s


def ways(t, num):
    s = Sheet(700, 330)
    s.rect(270, 12, 160, 40, '#fff', ORANGE, 2.6, r=8)
    s.text(350, 38, t['goal'], ORANGE, bold=True)
    s.path('M268 32L78 32L78 84', stroke=INK, width=2)
    s.poly([(78, 92), (72, 82), (84, 82)], INK, INK)
    for i, words in enumerate(t['ways']):
        x = 8 + i * 181
        s.rect(x, 94, 140, 44, SAND, INK, 1.8, r=8)
        s.text(x + 70, 122, words, bold=True, size=15)
        s.line(x + 70, 140, 180 + i * 24, 194, GOOD, 1.8)
        if i < 3:
            s.arrow(x + 143, 116, x + 178, 116, RED, 2.4)
    s.rect(130, 196, 170, 44, BRASS, INK, 2, r=5)
    s.text(215, 224, t['card'], bold=True)
    s.arrow(215, 242, 215, 276, GOOD, 2.4)
    s.rect(150, 280, 130, 36, '#fff', GOOD, 2.2, r=8)
    code(s, 215, 304, t['test'])
    s.arrow(630, 140, 630, 232, RED, 2.4)
    s.text(620, 204, t['none'], RED, bold=True, at='end', size=15)
    s.rect(500, 236, 190, 42, '#fff', RED, 2.2, r=8)
    s.text(595, 262, t['own'], RED, bold=True)
    return s


def card(t, num):
    s = Sheet(700, 370)
    s.rect(215, 10, 270, 42, '#fff', ORANGE, 2.6, r=8)
    s.text(350, 37, t['line6'], ORANGE, bold=True)
    s.arrow(350, 92, 350, 58, ORANGE, 3)
    s.rect(100, 96, 500, 156, '#fffdf6', INK, 2.2, r=8)
    s.rect(100, 96, 500, 34, BRASS, INK, 2.2, r=8)
    code(s, 350, 119, 'dvd_of_dvd_pow', 17)
    s.text(350, 158, t['card6'], size=17)
    s.text(350, 182, t['card7'], size=17)
    for i, words in enumerate(t['put']):
        s.rect(122 + i * 156, 200, 144, 36, SAND, BLUE, 2, r=8)
        s.text(194 + i * 156, 224, words, BLUE, bold=True, size=15)
    for x, words, below in ((225, t['c1'], t['cardprime']), (475, t['c2'], t['line5'])):
        s.arrow(x, 294, x, 258, GOOD, 3)
        s.rect(x - 95, 298, 190, 38, '#fff', GOOD, 2.4, r=8)
        s.text(x, 323, words, GOOD, bold=True)
        s.text(x, 358, below, GREY, size=15)
    return s


def jugs(t, num):
    s = Sheet(700, 230)
    s.text(420, 26, t['left'], GREY, bold=True, size=15)
    for r, (words, sizes, got) in enumerate(zip(t['jugs'], ((3, 5), (4, 2)), (range(1, 9), MEASURED_42), strict=True)):
        y = 40 + r * 96
        for k, size in enumerate(sizes):
            x, h = 24 + k * 46, size * 12
            s.rect(x, y + 72 - h, 36, h, '#cfe0ef', BLUE, 2, r=3)
            s.text(x + 18, y + 66, size, bold=True, size=15)
        s.text(128, y + 50, words, at='start', bold=True, size=16)
        for v in range(1, 9):
            ok = v in got
            s.cell(208 + (v - 1) * 59, y + 22, 52, 46, v, (GOOD if v == 1 else BLUE) if ok else '#fff', .35 if ok else 1, INK if ok else GREY, bold=ok)
            if not ok:
                s.rect(208 + (v - 1) * 59, y + 22, 52, 46, 'none', GREY, 1.2)
    return s


def paid(t, num):
    s = Sheet(700, 400)
    spots = ((36, 246, 104), (36, 166, 104), (158, 206, 104), (280, 246, 104), (280, 166, 104), (115, 30, 190))
    for (x, y, w), words in zip(spots, t['page'], strict=True):
        s.rect(x, y, w, 38, BRASS, INK, 1.8, r=5)
        s.text(x + w / 2, y + 25, words, bold=True, size=16)
    s.arrow(80, 164, 145, 74, INK, 2)
    s.arrow(340, 164, 275, 74, INK, 2)
    s.arrow(100, 244, 100, 208, INK, 2)
    s.arrow(320, 244, 320, 208, INK, 2)
    s.arrow(128, 206, 154, 218, INK, 2)
    s.arrow(264, 236, 279, 250, INK, 2)
    s.rect(140, 118, 140, 32, '#fff', GOOD, 2.2, r=6)
    s.text(210, 139, t['two'], GOOD, bold=True, size=14)
    s.arrow(150, 152, 129, 172, GOOD, 2.2)
    s.arrow(270, 152, 291, 172, GOOD, 2.2)
    s.rect(72, 312, 276, 38, '#fffdf6', GOOD, 2.6, r=6)
    s.text(210, 337, t['big6'], GOOD, bold=True, size=15)
    s.path('M72 331L16 331L16 185L26 185', stroke=GOOD, width=2.4)
    s.poly([(34, 185), (24, 179), (24, 191)], GOOD, GOOD)
    s.path('M348 331L404 331L404 185L394 185', stroke=GOOD, width=2.4)
    s.poly([(386, 185), (396, 179), (396, 191)], GOOD, GOOD)
    s.arrow(210, 372, 210, 354, INK, 2)
    s.text(210, 390, t['ch'], GREY, bold=True, size=15)
    s.line(440, 20, 440, 385, GREY, 1.4, '5 5')
    s.rect(470, 40, 100, 330, '#3d3630', INK, 2)
    s.rect(610, 40, 70, 330, '#8d8579', INK, 2)
    for y, back, words, colour in ((120, True, t['bolt'], GOOD), (260, False, t['shut'], RED)):
        s.rect(500, y - 18, 58, 36, '#6d6257', INK, 1.6)
        s.rect(480 if back else 520, y - 7, 86 if back else 128, 14, BRASS, INK, 1.8, r=3)
        s.rect(476, y - 60, 200, 28, '#fff', colour, 2, r=5)
        s.text(576, y - 41, words, colour, bold=True, size=14)
    return s


def draw(lang, t, num):
    assert MEASURED_35[0] == 1
    pictures = (drawer, name, small_print, ways, card, jugs, paid)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
