"""The six pictures of A2 6.7: the bedroom, the noise of two and of three steps, the four ways of one fall, and stairs for the number 1."""
import sys
from pathlib import Path

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import noise

sys.path.append(str(Path(__file__).parents[1]))
from stairs import DARK, bend, stair

TEXT = {
    'en': dict(
        after=['at the start', 'after 1 beat', 'after 2 beats', 'after 3 beats'],
        attic='attic', bed='floor below', beats='beats', noise='on step 1', start='the first value', fall='falls', beat='beat ', two='two steps', three='three steps', on='on step 1 after m beats', single='single step',
        pair='two steps', rest='and so on', quiet='it stays 1',
        road=[('A noise that grows', '1, then 1.8, then 2.43'), ('From above', 'step 1 gets more each beat'), ('One fall', 'm beats to choose from'),
              ('More steps', 'choose j falls out of m'), ('Less than 1', 'silence in the end'), ('Exactly 1', 'only single steps stay')],
        titles=['Edmund stands in the attic. Under the floor hangs a stair with two steps, and below it the neighbour lies awake in bed',
                'Dots for the beats 1 to 50. They rise from 1 to 3.87 at the beats 9 and 10 and then go down, below 1 from beat 35 on',
                'Four rows with four cells. In row k the cell k says: falls. The other cells say 0.9',
                'Two curves of dots for 80 beats. The one for three steps rises to 28.5, the one for two steps only to 3.87',
                'Two rows of four states. A single step keeps the number 1. On the stair with two steps the lower step shows 0, 1, 2, 3 while the upper one keeps 1',
                'Six steps: a noise that grows, from above, one fall, more steps, less than 1, exactly 1']),
    'vi': dict(
        after=['lúc đầu', 'sau 1 nhịp', 'sau 2 nhịp', 'sau 3 nhịp'],
        attic='gác mái', bed='tầng dưới', beats='số nhịp', noise='trên bậc 1', start='mức lúc đầu', fall='rơi', beat='nhịp ', two='hai bậc', three='ba bậc', on='trên bậc 1 sau m nhịp', single='bậc rời',
        pair='hai bậc', rest='cứ như vậy', quiet='vẫn là 1',
        road=[('Tiếng ồn tăng', '1; rồi 1,8; rồi 2,43'), ('Từ trên xuống', 'nhịp nào bậc 1 cũng nhận'), ('Một lần rơi', 'chọn trong m nhịp'),
              ('Thêm bậc', 'chọn j nhịp trong m'), ('Nhỏ hơn 1', 'cuối cùng im lặng'), ('Đúng bằng 1', 'chỉ bậc rời đứng yên')],
        titles=['Ông Edmund đứng trên gác mái. Dưới sàn treo một cầu thang hai bậc, bên dưới nữa là ông hàng xóm nằm thao thức trên giường',
                'Các chấm ứng với nhịp 1 đến 50, đi lên từ 1 tới 3,87 ở nhịp 9 và 10 rồi đi xuống, từ nhịp 35 thì dưới 1',
                'Bốn hàng, mỗi hàng bốn ô. Ở hàng k, ô thứ k ghi: rơi. Các ô còn lại ghi 0,9',
                'Hai dãy chấm trong 80 nhịp. Dãy của ba bậc lên tới 28,5, dãy của hai bậc chỉ tới 3,87',
                'Hai hàng, mỗi hàng bốn trạng thái. Bậc rời giữ số 1. Với cầu thang hai bậc, bậc dưới chỉ 0; 1; 2; 3 còn bậc trên giữ số 1',
                'Sáu bước: tiếng ồn tăng, từ trên xuống, một lần rơi, thêm bậc, nhỏ hơn 1, đúng bằng 1']),
}


def room(lang, t, num):
    s = Sheet(700, 340)
    s.rect(40, 120, 620, 14, DARK, INK, 1.5)
    s.line(40, 324, 660, 324, DARK, 4)
    s.line(40, 20, 40, 324, DARK, 4)
    s.line(660, 20, 660, 324, DARK, 4)
    s.text(60, 44, t['attic'], GREY, at='start', size=15)
    s.text(60, 164, t['bed'], GREY, at='start', size=15)
    s.add(person('edmund', 470, 120, .86, -1, 20))
    for x in (222, 354):
        s.line(x, 134, x, 208 if x < 300 else 160, GREY, 2)
    stair(s, 210, 224, 2, 78, 32, ['', num(1)], r=13)
    bend(s, 300, 128, 262, 130, 254, 158, INK, 2.5)
    for k in (1, 2, 3):
        s.path(f'M{250 - 14 * k} {232 + 11 * k}Q250 {244 + 15 * k} {250 + 14 * k} {232 + 11 * k}', stroke=ORANGE, width=3)
    # the bed
    s.rect(420, 272, 200, 26, '#cfd8e6', INK, 2, r=5)
    s.rect(420, 298, 10, 26, DARK)
    s.rect(610, 298, 10, 26, DARK)
    s.rect(410, 226, 10, 98, DARK)
    s.rect(426, 254, 56, 20, '#fff', INK, 2, r=8)
    s.dot(456, 246, '#f0c9a4', 19)
    for x in (449, 463):
        s.dot(x, 243, '#fff', 6)
        s.dot(x, 243, INK, 2.5)
    s.line(450, 257, 462, 257, INK, 2)
    s.poly([(437, 240), (475, 240), (428, 204)], fill=BLUE, stroke=INK, width=1.5)
    s.dot(428, 204, '#fff', 5)
    s.path('M480 274Q492 232 550 240Q606 244 616 274Z', fill=BLUE, stroke=INK, width=2, opacity=.6)
    return s


def frame(s, t, x0, y0, u, last, lines, v, tick, num):
    for c in lines:
        s.line(x0, y0 - c * v, x0 + last * u, y0 - c * v, '#e6e6e6', 1)
        s.text(x0 - 10, y0 - c * v + 5, num(c), GREY, at='end', size=15)
    s.line(x0, y0, x0 + last * u + 10, y0, INK, 2)
    for m in range(0, last + 1, tick):
        s.line(x0 + m * u, y0, x0 + m * u, y0 + 5, INK, 1.5)
        s.text(x0 + m * u, y0 + 22, str(m), GREY, size=15)
    s.text(x0 + last * u / 2, y0 + 44, t['beats'], size=15)


def one_fall(lang, t, num):
    s, x0, y0, u, v = Sheet(700, 318), 70, 262, 11.6, 52
    frame(s, t, x0, y0, u, 50, range(5), v, 5, num)
    s.line(x0, y0 - v, x0 + 50 * u, y0 - v, GREY, 2, dash='6 5')
    s.text(x0 + 50 * u, y0 - v - 10, t['start'], GREY, at='end', size=15)
    for m in range(1, 51):
        q = float(noise(m))
        s.dot(x0 + m * u, y0 - q * v, BLUE if q > 1 or m == 1 else ORANGE, 4.5)
    s.text(x0 + 9.5 * u, y0 - 3.87 * v - 14, num(3.87, 2), bold=True)
    s.text(x0 + 35 * u, y0 - .97 * v + 24, num(.97, 2), ORANGE, bold=True)
    s.text(x0 - 10, 24, t['noise'], GREY, size=15)
    return s


def ways(lang, t, num):
    s, w, h = Sheet(700, 246), 96, 42
    for j in range(4):
        s.text(150 + (j + .5) * w, 28, t['beat'] + str(j + 1), size=15, bold=True)
        for i in range(4):
            s.cell(150 + j * w, 42 + i * (h + 6), w - 6, h, t['fall'] if i == j else '× ' + num(.9, 1), ORANGE if i == j else BLUE, .45 if i == j else .12, bold=i == j)
    return s


def compare(lang, t, num):
    s, x0, y0, u, v = Sheet(700, 318), 70, 262, 7.4, 7.6
    frame(s, t, x0, y0, u, 80, (0, 5, 10, 15, 20, 25, 30), v, 10, num)
    for falls, colour in ((2, ORANGE), (1, BLUE)):
        for m in range(1, 81):
            s.dot(x0 + m * u, y0 - float(noise(m, falls)) * v, colour, 3.5)
    s.text(x0 + 27 * u, y0 - 28.5 * v - 2, t['three'] + ': ' + num(28.5, 1), ORANGE, at='start', bold=True)
    s.text(x0 + 17 * u, y0 - 9 * v, t['two'] + ': ' + num(3.87, 2), BLUE, at='start', bold=True)
    s.line(x0 + 16.5 * u, y0 - 8.6 * v, x0 + 10.5 * u, y0 - 3.87 * v - 7, BLUE, 1.2, dash='3 3')
    return s


def border(lang, t, num):
    s, h = Sheet(700, 286), 40
    for k in range(4):
        x = 176 + 132 * k
        s.text(x + 44, 24, t['after'][k], bold=True)
        stair(s, x, 110, 1, 54, h, [num(1)], r=16)
        stair(s, x, 256, 2, 54, h, [num(k) if k else None, num(1)], BLUE, PALE, r=16)
    s.text(20, 94, t['single'], at='start', bold=True)
    s.text(20, 226, t['pair'], at='start', bold=True)
    s.line(20, 128, 680, 128, SAND, 3)
    return s


def draw(lang, t, num):
    for i, make in enumerate((room, one_fall, ways, compare, border)):
        make(lang, t, num).save(f'0{i + 1}', lang, t['titles'][i])
    s = Sheet(700, 212)
    s.road(t['road'])
    s.save('06', lang, t['titles'][5])


both(draw, TEXT)
