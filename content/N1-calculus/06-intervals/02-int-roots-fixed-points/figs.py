"""The eight pictures of N1 6.2, drawn from the notebook, the rope, the polynomial and the round walk in sums.py."""
from fractions import Fraction as F

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import SAME, apart, between, climb, DOWN, UP, rope

TEXT = {
    'en': dict(
        hour='hour of the day', place='metres from the bridge', monday='Monday, up', tuesday='Tuesday, down', meet='half past ten, 1,450 m', ahead='Monday minus Tuesday (m)',
        zero='equal: difference 0', behind='Monday is behind', front='Monday is ahead', before='before', after='after', left='left post', right='right post', fold='fold', here='2 stays at 2',
        old='old place (m)', new='new place (m)', diagonal='old = new', fixed='fixed point 2', cheats=['cut', 'pushed', 'missing end', 'endless'], cx='old place', cy='new place',
        cube='x³', others='15x²', x='x', loud='size', equal='equal at 15', km='kilometres from the hut', height='height (m)', alice='Alice', oliver='Oliver', half='half a round: 2 km', thousand=',',
        road=[('Two things', 'are they equal somewhere?'), ('One difference', 'is it 0 somewhere?'), ('It changes sign', 'so it is 0 on the way'),
              ('Two days', 'same place, same hour'), ('Rope and cosine', 'a fixed point'), ('Odd degree', 'a root'), ('Half a round', 'the same height')],
        titles=['Two lines over the hours from 8 to 16. One rises from 0 to 3,200 metres, the other falls to 0. They cross at half past ten at 1,450 metres',
                'One line over the hours, from minus 3,200 to 3,200. It passes 0 at half past ten',
                'A straight rope between two posts, and below it the same rope after the throw, folded. An arrow shows that the bit at 2 metres comes down at 2 metres',
                'A square with its diagonal. The curve of the rope starts at height 4, falls to 1, rises to 8, and crosses the diagonal at 2',
                'Four small squares with a diagonal and a curve that does not meet it',
                'The curves of x cubed and of 15 times x squared from 0 to 20. They meet at 15, and then x cubed is above',
                'The heights of the round walk. A level line of 2 kilometres joins two points of the same height, 1,037 metres',
                'A row of boxes: two things, one difference, it changes its sign. Below them four uses']),
    'vi': dict(
        hour='giờ trong ngày', place='khoảng cách từ cây cầu (m)', monday='Thứ Hai, đi lên', tuesday='Thứ Ba, đi xuống', meet='mười giờ rưỡi, 1450 m', ahead='Thứ Hai trừ Thứ Ba (m)',
        zero='bằng nhau: hiệu là 0', behind='Thứ Hai ở phía sau', front='Thứ Hai ở phía trước', before='trước', after='sau', left='cọc trái', right='cọc phải', fold='chỗ gập', here='2 vẫn ở 2',
        old='chỗ cũ (m)', new='chỗ mới (m)', diagonal='cũ = mới', fixed='điểm bất động 2', cheats=['bị cắt', 'bị đẩy', 'mất đầu mút', 'dài vô tận'], cx='chỗ cũ', cy='chỗ mới',
        cube='x³', others='15x²', x='x', loud='độ lớn', equal='bằng nhau tại 15', km='khoảng cách từ căn lều (km)', height='độ cao (m)', alice='Alice', oliver='Oliver', half='nửa vòng: 2 km', thousand='',
        road=[('Hai thứ', 'có lúc nào bằng nhau?'), ('Một hiệu', 'có lúc nào bằng 0?'), ('Hiệu đổi dấu', 'nên dọc đường bằng 0'),
              ('Hai ngày', 'cùng chỗ, cùng giờ'), ('Sợi dây, cosin', 'một điểm bất động'), ('Bậc lẻ', 'một nghiệm'), ('Nửa vòng', 'cùng một độ cao')],
        titles=['Hai đường theo giờ từ 8 đến 16. Một đường đi lên từ 0 đến 3200 mét, đường kia đi xuống 0. Hai đường cắt nhau lúc mười giờ rưỡi ở 1450 mét',
                'Một đường theo giờ, từ âm 3200 đến 3200, đi qua 0 lúc mười giờ rưỡi',
                'Một sợi dây thẳng giữa hai cây cọc, bên dưới là sợi dây ấy sau khi ném, bị gập lại. Mũi tên cho thấy mẩu ở mét thứ 2 rơi lại mét thứ 2',
                'Một hình vuông có đường chéo. Đường cong của sợi dây bắt đầu ở độ cao 4, xuống 1, lên 8, và cắt đường chéo ở 2',
                'Bốn hình vuông nhỏ có đường chéo và một đường không gặp đường chéo',
                'Hai đường cong x mũ ba và 15 lần x bình phương từ 0 đến 20, gặp nhau ở 15, sau đó x mũ ba ở trên',
                'Các độ cao của vòng dạo. Một đoạn nằm ngang dài 2 kilômét nối hai điểm cùng cao 1037 mét',
                'Một hàng ô: hai thứ, một hiệu, hiệu đổi dấu. Bên dưới là bốn cách dùng']),
}


def thousand(t, n):
    return f'{n:,}'.replace(',', t['thousand']).replace('-', '−')


def days(s, t, low, high, step, y0, tall, name):
    """Hours to the right, metres upwards."""
    def at(x, y):
        return 90 + (float(x) - 8) * 70, y0 - (float(y) - low) / (high - low) * tall
    for v in range(low, high + 1, step):
        s.line(*at(8, v), *at(16, v), PALE, 1)
        s.text(80, at(8, v)[1] + 5, thousand(t, v), '#666', at='end', size=14)
    for h in range(8, 17):
        s.line(at(h, 0)[0], y0, at(h, 0)[0], y0 + 5, GREY, 1.2)
        s.text(at(h, 0)[0], y0 + 21, h, '#666', size=14)
    s.line(90, y0, 650, y0, GREY, 1.5)
    s.line(90, y0, 90, y0 - tall - 14, GREY, 1.5)
    s.text(370, y0 + 44, t['hour'], size=15)
    s.text(20, y0 - tall - 24, name, at='start', size=15)
    return at


def two_days(t, num):
    s = Sheet(700, 372)
    at = days(s, t, 0, 3200, 400, 318, 272, t['place'])
    s.curve([at(h, v) for h, v in DOWN.items()], ORANGE, 3)
    s.curve([at(h, v) for h, v in UP.items()], BLUE, 3)
    x, y = at(F(21, 2), 1450)
    s.line(x, y, x, 318, INK, 1.2, '4 4')
    s.line(90, y, x, y, INK, 1.2, '4 4')
    s.dot(x, y, INK, 7)
    s.line(x + 5, y - 12, x + 22, y - 56, INK, 1.2)
    s.text(x + 14, y - 64, t['meet'], at='start', bold=True)
    s.text(at(14, 0)[0] + 20, at(0, 2500)[1] + 26, t['monday'], BLUE, at='start')
    s.text(at(9, 0)[0] + 16, at(0, 2600)[1] - 12, t['tuesday'], ORANGE, at='start')
    return s


def difference(t, num):
    s = Sheet(700, 372)
    at = days(s, t, -3200, 3200, 1600, 318, 272, t['ahead'])
    s.rect(90, at(8, 0)[1], 560, 136, SAND)
    s.line(*at(8, 0), *at(16, 0), INK, 1.8)
    stops = sorted(set(UP) | set(DOWN))
    s.curve([at(h, apart(h)) for h in stops], BLUE, 3.5)
    s.dot(*at(F(21, 2), 0), INK, 7)
    s.text(at(10.5, 0)[0] + 18, at(8, 0)[1] + 24, t['zero'], at='start', bold=True)
    s.text(at(12.7, 0)[0], at(8, -2000)[1], t['behind'], '#555')
    s.text(at(9.6, 0)[0], at(8, 2000)[1], t['front'], '#555')
    return s


def thrown(t, num):
    s = Sheet(700, 330)

    def at(x):
        return 80 + 54 * x
    for x, words, side in ((0, t['left'], 'start'), (10, t['right'], 'end')):
        s.line(at(x) + (-6 if x == 0 else 6), 44, at(x) + (-6 if x == 0 else 6), 262, '#8a6a45', 8)
        s.text(at(x) + (-12 if x == 0 else 12), 28, words, at=side, size=15)
    s.text(12, 85, t['before'], at='start', size=15)
    s.text(12, 215, t['after'], at='start', size=15)
    s.line(at(0), 80, at(10), 80, BLUE, 6)
    # after the throw: from 4 back to 1, and from 1 on to 8
    s.path(f'M{at(4)} 196H{at(1)}a9 9 0 0 0 0 18H{at(8)}', stroke=BLUE, width=6)
    for a, b, y in ((0, 4, 196), (10, 8, 214)):
        s.arrow(at(a), 92, at(b), y - 7, GREY, 1.6, '5 5')
    s.arrow(at(2), 92, at(2), 187, ORANGE, 2.5)
    for a in (0, 2, 3, 10):
        s.dot(at(a), 80, ORANGE if a == 2 else INK, 6)
        s.text(at(a) + (0 if a not in (0, 10) else 14 if a == 0 else -14), 66, a, size=15, bold=a == 2)
    s.dot(at(4), 196, INK, 6)
    s.dot(at(2), 196, ORANGE, 6)
    s.dot(at(8), 214, INK, 6)
    s.text(at(1), 246, t['fold'], size=15)
    s.text(at(2) - 12, 168, t['here'], at='end', size=15, bold=True)
    for v in range(0, 11):
        s.line(at(v), 276, at(v), 283, GREY, 1.3)
        s.text(at(v), 303, v, '#666', size=14)
    s.line(at(0), 276, at(10), 276, GREY, 1.5)
    s.text(at(10) + 14, 303, 'm', '#666', size=14, at='start')
    return s


def square(t, num):
    s = Sheet(700, 410)
    x0, y0, u = 190, 350, 30

    def at(x, y):
        return x0 + u * float(x), y0 - u * float(y)
    s.rect(x0, y0 - 300, 300, 300, SAND)
    for v in range(0, 11, 2):
        s.line(*at(v, 0), *at(v, 10), PALE, 1)
        s.line(*at(0, v), *at(10, v), PALE, 1)
        s.text(at(v, 0)[0], y0 + 21, v, '#666', size=14)
        s.text(x0 - 10, at(0, v)[1] + 5, v, '#666', at='end', size=14)
    s.line(*at(0, 0), *at(10, 10), GREY, 2, '8 6')
    s.curve([at(x, rope(x)) for x in (0, 3, 10)], BLUE, 3.5)
    s.dot(*at(0, 4), BLUE, 6)
    s.dot(*at(10, 8), BLUE, 6)
    s.dot(*at(2, 2), ORANGE, 7)
    s.line(*at(2.3, 5.4), *at(2.05, 2.4), INK, 1.2)
    s.text(at(2.5, 0)[0], at(0, 5.7)[1], t['fixed'], bold=True)
    s.text(at(8, 0)[0] - 4, at(0, 8.6)[1], t['diagonal'], '#555', at='end', size=15)
    s.text(x0 + 150, y0 + 46, t['old'], size=15)
    s.text(x0 - 40, 32, t['new'], size=15)
    return s


def cheats(t, num):
    s = Sheet(700, 250)
    for k, name in enumerate(t['cheats']):
        x0, y0, u = 34 + k * 172, 206, 12

        def at(x, y, x0=x0, y0=y0, u=u):
            return x0 + u * x, y0 - u * y
        s.text(x0 + 60, 24, name, bold=True)
        if k < 3:
            s.rect(x0, y0 - 120, 120, 120, SAND, PALE)
            s.line(*at(0, 0), *at(10, 10), GREY, 1.8, '6 5')
        else:
            s.line(*at(-1, -1), *at(11, 11), GREY, 1.8, '6 5')
        if k == 0:
            s.line(*at(0, 5), *at(5, 10), BLUE, 3)
            s.line(*at(5, 0), *at(10, 5), BLUE, 3)
            s.ring(*at(5, 10), 5, colour=BLUE, width=2, dash='')
            s.dot(*at(5, 0), BLUE, 5)
        elif k == 1:
            s.line(*at(0, 1), *at(10, 11), BLUE, 3)
            s.dot(*at(10, 11), BLUE, 5)
        elif k == 2:
            s.line(*at(0, 0), *at(10, 5), BLUE, 3)
            s.dot(*at(0, 0), '#fff', 5)
            s.ring(*at(0, 0), 5, colour=BLUE, width=2, dash='')
        else:
            s.arrow(*at(4, 5), *at(10.6, 11.6), BLUE, 3)
            s.arrow(*at(6, 7), *at(-1.4, -.4), BLUE, 3)
    s.arrow(34, 236, 74, 236, GREY, 1.6)
    s.text(82, 241, t['cx'], '#555', at='start', size=14)
    s.arrow(14, 206, 14, 72, GREY, 1.6)
    s.text(8, 60, t['cy'], '#555', at='start', size=14)
    return s


def loud(t, num):
    s = Sheet(700, 340)

    def at(x, y):
        return 100 + 26 * x, 286 - y * .03
    for v in range(0, 8001, 2000):
        s.line(*at(0, v), *at(20, v), PALE, 1)
        s.text(90, at(0, v)[1] + 5, thousand(t, v), '#666', at='end', size=14)
    for x in range(0, 21, 5):
        s.line(at(x, 0)[0], 286, at(x, 0)[0], 291, GREY, 1.2)
        s.text(at(x, 0)[0], 307, x, '#666', size=14)
    s.line(100, 286, 620, 286, GREY, 1.5)
    s.line(100, 286, 100, 32, GREY, 1.5)
    xs = [i / 4 for i in range(81)]
    s.curve([at(x, 15 * x * x) for x in xs], ORANGE, 3)
    s.curve([at(x, x**3) for x in xs], BLUE, 3.5)
    s.line(at(15, 0)[0], 286, *at(15, 3375), INK, 1.2, '4 4')
    s.dot(*at(15, 3375), INK, 6)
    s.text(at(15, 0)[0] - 16, at(0, 3375)[1] - 8, t['equal'], at='end', bold=True)
    s.text(at(20, 0)[0] + 8, at(0, 8000)[1] + 5, t['cube'], BLUE, at='start', bold=True)
    s.text(at(20, 0)[0] + 8, at(0, 6000)[1] + 5, t['others'], ORANGE, at='start', bold=True)
    s.text(632, 291, t['x'], at='start', size=15)
    s.text(76, 20, t['loud'], size=15)
    return s


def round_walk(t, num):
    s = Sheet(700, 340)

    def at(x, y):
        return 90 + 135 * float(x), 286 - (float(y) - 920) * 1.15
    for v in range(920, 1121, 40):
        s.line(*at(0, v), *at(4, v), PALE, 1)
        s.text(80, at(0, v)[1] + 5, thousand(t, v), '#666', at='end', size=14)
    for x in range(5):
        s.line(at(x, 0)[0], 286, at(x, 0)[0], 291, GREY, 1.2)
        s.text(at(x, 0)[0], 307, x, '#666', size=14)
    s.line(90, 286, 630, 286, GREY, 1.5)
    s.line(90, 286, 90, 40, GREY, 1.5)
    s.curve([at(x, climb(x)) for x in range(5)], BLUE, 3.5)
    a, b = at(SAME, climb(SAME)), at(SAME + 2, climb(SAME + 2))
    s.line(*a, *b, ORANGE, 2.5, '8 6')
    for (x, y), name, side in ((a, t['alice'], 14), (b, t['oliver'], 14)):
        s.dot(x, y, INK, 7)
        s.text(x + side, y + (22 if name == t['alice'] else -8), name, at='start', bold=True)
    s.text((a[0] + b[0]) / 2 + 20, a[1] - 8, t['half'], size=15)
    s.text(360, 330, t['km'], size=15)
    s.text(20, 26, t['height'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 216)
    for i, (title, line) in enumerate(t['road'][:3]):
        x = 12 + i * 240
        s.rect(x, 14, 196, 68, SAND, INK, r=9)
        s.text(x + 98, 43, title, bold=True)
        s.text(x + 98, 65, line, size=14)
        if i < 2:
            s.arrow(x + 200, 48, x + 236, 48, INK, 2)
    s.line(590, 86, 590, 108, INK, 2)
    s.line(88, 108, 612, 108, INK, 2)
    for i, (title, line) in enumerate(t['road'][3:]):
        x = 10 + i * 173
        s.arrow(x + 80, 108, x + 80, 130, INK, 2)
        s.rect(x, 134, 161, 68, '#fff', INK, r=9)
        s.text(x + 80, 163, title, bold=True)
        s.text(x + 80, 185, line, size=14)
    return s


PICTURES = [two_days, difference, thrown, square, cheats, loud, round_walk, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    assert between(UP, 9) == 700
    both(draw, TEXT)
