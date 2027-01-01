"""The seven pictures of A2 6.3, drawn from the five sets of Edmund's catalogue."""
import sys
from pathlib import Path

from sheet import BLUE, GREY, ORANGE, Sheet, both
from sums import HIDDEN, SETS

sys.path.append(str(Path(__file__).parents[1]))
from stairs import at, bend, block, dots, stair

TEXT = {
    'en': dict(
        beats=['start', '1 beat', '2 beats', '3 beats', '4 beats'], sets=['4', '3 and 1', '2 and 2', '2, 1 and 1', '1, 1, 1 and 1'],
        x='first dial', y='second dial', upper='(1, 0)', lower='(1, 1)', zero='falls to 0', names=['lower step', 'upper step'], mix=['a mixture', 'after 1 beat', 'after 2 beats'], gone='0',
        road=[('Falling', 'one step at each beat'), ('Five sets', 'the same weight'), ('What is left', 'the ranks of the powers'),
              ('Dots', 'a row is lost at each beat'), ('Chain', 'a step is a vector'), ('Independent', 'k steps, k dimensions')],
        titles=['A stair of four steps at five moments: the numbers 2, 5, 1, 3 fall one step at each beat until the stair is empty',
                'Five sets of stairs with four steps in all: 4, 3 and 1, 2 and 2, 2 and 1 and 1, and four single steps',
                'The five sets as columns of dots. The top row is drawn as rings and has 1, 2, 2, 3 and 4 of them',
                'Two arrows on squared paper: (1, 0) falls onto (1, 1), and (1, 1) falls to 0. Beside it a stair with (1, 0) on the upper step and (1, 1) on the lower one',
                'A stair with a, b, c on its three steps. After one beat b and c are left, after two beats only c',
                'A stair with the steps 6, 6t, 3t squared and t cubed, and an arrow from each step to the one below it',
                'Six steps: falling, five sets, what is left, dots, chain, independent']),
    'vi': dict(
        beats=['lúc đầu', '1 nhịp', '2 nhịp', '3 nhịp', '4 nhịp'], sets=['4', '3 và 1', '2 và 2', '2; 1 và 1', '1; 1; 1 và 1'],
        x='mặt số thứ nhất', y='mặt số thứ hai', upper='(1; 0)', lower='(1; 1)', zero='rơi về 0', names=['bậc dưới', 'bậc trên'], mix=['hỗn hợp', 'sau 1 nhịp', 'sau 2 nhịp'], gone='0',
        road=[('Rơi', 'mỗi nhịp một bậc'), ('Năm bộ', 'nặng như nhau'), ('Còn lại bao nhiêu', 'hạng của các lũy thừa'),
              ('Các chấm', 'mỗi nhịp mất một hàng'), ('Chuỗi', 'mỗi bậc là một vector'), ('Độc lập', 'k bậc cần k chiều')],
        titles=['Cầu thang bốn bậc ở năm thời điểm: các số 2; 5; 1; 3 mỗi nhịp rơi một bậc cho đến khi cầu thang trống',
                'Năm bộ cầu thang, mỗi bộ có tất cả bốn bậc: bộ 4; bộ 3 và 1; bộ 2 và 2; bộ 2; 1 và 1; bộ bốn bậc rời',
                'Năm bộ vẽ thành các cột chấm. Hàng trên cùng vẽ bằng vòng tròn rỗng, lần lượt có 1; 2; 2; 3 và 4 vòng',
                'Hai mũi tên trên giấy kẻ ô: (1; 0) rơi xuống (1; 1), còn (1; 1) rơi về 0. Bên cạnh là cầu thang có (1; 0) ở bậc trên và (1; 1) ở bậc dưới',
                'Cầu thang ba bậc mang a, b, c. Sau một nhịp còn b và c, sau hai nhịp chỉ còn c',
                'Cầu thang có các bậc 6, 6t, 3t bình phương và t lập phương, mỗi bậc có mũi tên chỉ xuống bậc dưới',
                'Sáu bước: rơi, năm bộ, còn lại bao nhiêu, các chấm, chuỗi, độc lập']),
}


def falling(lang, t, num):
    s, v = Sheet(700, 178), (2, 5, 1, 3)
    for i in range(5):
        x = 16 + i * 138
        stair(s, x, 134, 4, 28, 20, [str(c) if c else None for c in v], r=11)
        s.text(x + 56, 162, t['beats'][i], size=15)
        v = at(block(4), v)
    return s


def catalogue(lang, t, num):
    s, x = Sheet(700, 170), 24
    for i, sizes in enumerate(SETS):
        start = x
        for k in sizes:
            stair(s, x, 122, k, 24, 22)
            x += k * 24 + 7
        s.text((start + x - 7) / 2, 150, t['sets'][i], bold=True)
        x += 21
    return s


def icicles(lang, t, num):
    s = Sheet(700, 180)
    for i, sizes in enumerate(SETS):
        x = 70 + i * 134
        dots(s, x - (len(sizes) - 1) * 14, 30, sizes, 28, 9, 1)
        s.text(x, 162, t['sets'][i], bold=True)
    return s


def plane(lang, t, num):
    s = Sheet(700, 280)
    p = s.plane(90, 230, 130, (0, 1), (0, 1), names=(t['x'], t['y']))
    u = (1, 0)
    w = at(HIDDEN, u)
    s.arrow(*p(0, 0), *p(*u), ORANGE, 5, head=16)
    s.arrow(*p(0, 0), *p(*w), BLUE, 5, head=16)
    bend(s, p(1, 0)[0] + 12, p(1, 0)[1] - 8, p(1, 0)[0] + 46, p(1, .5)[1], p(1, 1)[0] + 12, p(1, 1)[1] + 6)
    s.text(p(1, 1)[0] + 20, p(1, 1)[1] - 10, t['lower'], at='start', bold=True)
    s.text(p(1, 0)[0] + 32, p(1, 0)[1] - 24, t['upper'], at='start', bold=True)
    bend(s, p(.5, .5)[0] - 14, p(.5, .5)[1] - 10, p(.12, .42)[0], p(.12, .42)[1], p(.05, .12)[0], p(.05, .12)[1], dash='5 4')
    s.text(p(.07, .62)[0], p(.07, .62)[1], t['zero'], at='start', size=14)
    x, y, w, h = 430, 230, 110, 60
    stair(s, x, y, 2, w, h, names=t['names'])
    for j, (word, colour) in enumerate(((t['lower'], BLUE), (t['upper'], ORANGE))):
        s.cell(x + (j + .5) * w - 30, y - (j + 1) * h - 32, 60, 26, word, colour, .28, bold=True)
    bend(s, x + 1.2 * w, y - 2 * h - 20, x + .7 * w, y - 2 * h - 34, x + .5 * w, y - h - 38)
    bend(s, x + .2 * w, y - h - 20, x - .1 * w, y - h - 24, x - .15 * w, y - 10, dash='5 4')
    return s


def mixture(lang, t, num):
    s, v = Sheet(700, 200), ('a', 'b', 'c')
    for i in range(3):
        x = 50 + i * 226
        stair(s, x, 152, 3, 50, 32, [*v[i:], *[None] * i], r=13)
        s.text(x + 75, 184, t['mix'][i], bold=True)
        if i < 2:
            s.arrow(x + 162, 122, x + 208, 122)
    return s


def recipes(lang, t, num):
    s, x, y, w, h = Sheet(700, 230), 190, 206, 86, 40
    stair(s, x, y, 4, w, h)
    for j, word in enumerate(('6', '6t', '3t²', 't³')):
        s.text(x + (j + .5) * w, y - (j + 1) * h + 26, word, size=18, bold=True)
        top = y - (j + 1) * h
        bend(s, x + (j + .4) * w, top - 6, x + (j - .25) * w, top - 28, x + (j - .35) * w, top + (h - 5 if j else 14))
    s.text(x - .36 * w, y - 6, '0', GREY, size=18, bold=True)
    return s


def draw(lang, t, num):
    for i, make in enumerate((falling, catalogue, icicles, plane, mixture, recipes)):
        make(lang, t, num).save(f'0{i + 1}', lang, t['titles'][i])
    s = Sheet(700, 212)
    s.road(t['road'])
    s.save('07', lang, t['titles'][6])


both(draw, TEXT)
