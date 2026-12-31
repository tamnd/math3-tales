"""The seven pictures of D1 16.7. The chart, the lists and the questions come from sums.py."""
from itertools import permutations
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import OLIVER, SECOND, WAYS, looks


def place(v):
    """The point of an island: three rings, one inside the other."""
    if v <= 5:
        angle, rx, ry = -90 + 72 * (v - 1), 315, 178
    elif v <= 15:
        angle, rx, ry = -90 + 36 * (v - 6), 212, 121
    else:
        angle, rx, ry = -54 + 72 * (v - 16), 108, 61
    return 350 + rx * cos(angle * pi / 180), 206 + ry * sin(angle * pi / 180)


TEXT = {
    'en': dict(harbour='harbour', check='checking a list', walk='following the walks', islands='islands', yes='yes', no='no', looks='look',
               road=[('The chalk', 'stuck after 18 islands'), ('The list', 'checked in a minute'), ('The search', 'each island doubles it'),
                     ('The floor', 'six orders, four lists'), ('One question', 'many on one rope'), ('Before dark', 'the boat is back')],
               titles=['Twenty islands in three rings with thirty ways, three from each island, and the harbour on No. 1', "Oliver's walk from island 1 to island 3, with 6 and 11 left over",
                       'The closed round trip of the man on the same chart', 'Bars for 4, 6, 8 and 10 islands: 8, 12, 16, 20 steps against 12, 48, 192, 768 walks',
                       'A tree of questions for three slips a, b, c with six ends', 'The quay in the evening with a lamp, Alice, Oliver, the cat, and the pilot in her boat',
                       'Six steps: the chalk, the list, the search, the floor, one question, before dark']),
    'vi': dict(harbour='cảng', check='kiểm tra một danh sách', walk='đi thử mọi cách', islands='đảo', yes='có', no='không', looks='lần nhìn',
               road=[('Viên phấn', 'kẹt lại sau 18 đảo'), ('Tờ danh sách', 'kiểm tra trong một phút'), ('Cuộc tìm kiếm', 'thêm một đảo là gấp đôi'),
                     ('Cái sàn', 'sáu thứ tự, bốn dãy'), ('Một câu hỏi', 'nhiều câu chung một thừng'), ('Trước khi tối', 'thuyền đã về')],
               titles=['Hai mươi hòn đảo trong ba vòng với ba mươi lối, mỗi đảo ba lối, cảng nằm trên đảo số 1', 'Đường đi của Oliver từ đảo 1 đến đảo 3, còn sót đảo 6 và 11',
                       'Vòng đi khép kín của ông khách trên cùng một hải đồ', 'Các cột cho 4, 6, 8 và 10 đảo: 8, 12, 16, 20 bước so với 12, 48, 192, 768 cách đi',
                       'Cây câu hỏi cho ba tờ phiếu a, b, c với sáu chỗ kết thúc', 'Bến cảng buổi tối có ngọn đèn, Alice, Oliver, con mèo, và bác hoa tiêu trên thuyền',
                       'Sáu bước: viên phấn, tờ danh sách, cuộc tìm kiếm, cái sàn, một câu hỏi, trước khi tối']),
}


def chart(t, trip=(), closed=False, left=()):
    s = Sheet(700, 378)
    for a, b in WAYS:
        s.line(*place(a), *place(b), GREY, 2)
    stops = [*trip, trip[0]] if closed else trip
    for a, b in zip(stops, stops[1:], strict=False):
        s.line(*place(a), *place(b), ORANGE, 6)
    for v in range(1, 21):
        x, y = place(v)
        s.dot(x, y, INK if v == 1 else ORANGE if v in left else BLUE, 15, v)
        if v in left or not closed and trip and v == trip[-1]:
            s.ring(x, y, 21, ORANGE, 3)
    s.text(374, 26, t['harbour'], at='start', size=16)
    return s


def first(t, num):
    return chart(t)


def stuck(t, num):
    return chart(t, OLIVER, left=set(range(1, 21)) - set(OLIVER))


def trip(t, num):
    return chart(t, SECOND, closed=True)


def growth(t, num):
    s = Sheet(700, 290)
    y = 36
    for n in (4, 6, 8, 10):
        s.text(100, y + 25, f"{n} {t['islands']}", at='end', size=16)
        for k, (value, colour) in enumerate(((2 * n, BLUE), (3 * 2**(n - 2), ORANGE))):
            s.bar(112, y + 21 * k, value * .66, 17, colour)
            s.text(120 + value * .66, y + 21 * k + 14, value, at='start', size=15, bold=True)
        y += 61
    s.bar(400, 40, 18, 17, BLUE)
    s.text(426, 54, t['check'], at='start', size=16)
    s.bar(400, 68, 18, 17, ORANGE)
    s.text(426, 82, t['walk'], at='start', size=16)
    return s


def questions(t, num):
    s = Sheet(700, 330)
    # the ends of the tree: the answers of insertion sort for each order of a, b, c
    ends = {}
    for p in permutations((1, 2, 3)):
        a, b, c = p
        ends[tuple(p['abc'.index(q[0])] < p['abc'.index(q[1])] for q in looks(p))] = ' '.join(x for _, x in sorted(zip((a, b, c), 'abc', strict=True)))
    at = {(): (350, 40), (True,): (190, 120), (False,): (510, 120), (True, True): (80, 200), (True, False): (260, 200), (False, True): (440, 200),
          (False, False): (620, 200), (True, False, True): (200, 285), (True, False, False): (320, 285), (False, False, True): (545, 285), (False, False, False): (650, 285)}
    ask = {(): 'a < b', (True,): 'b < c', (False,): 'a < c', (True, False): 'a < c', (False, False): 'b < c'}
    assert set(ends) | set(ask) == set(at)
    for k, (x, y) in at.items():
        if k:
            u, v = at[k[:-1]]
            s.line(u, v, x, y, GREY, 2)
            mx, my = (u + x) / 2, (v + y) / 2
            s.text(mx + (-8 if k[-1] else 8), my - (2 if len(k) < 3 else -4), t['yes'] if k[-1] else t['no'], at='end' if k[-1] else 'start', size=15)
    for k, (x, y) in at.items():
        s.cell(x - 42, y - 18, 84, 36, f'{ask[k]} ?' if k in ask else ends[k], PALE if k in ask else ORANGE, 1, INK if k in ask else '#fff', True)
    return s


def evening(t, num):
    s = Sheet(700, 270)
    s.rect(0, 0, 700, 270, '#33415c', None, 0)
    for x, y in ((60, 40), (150, 78), (262, 30), (350, 92), (585, 34), (655, 86), (520, 66)):
        s.dot(x, y, '#ffffff', 2.4)
    s.rect(0, 190, 700, 80, '#22304a', None, 0)
    s.poly([(0, 172), (330, 172), (330, 192), (352, 192), (352, 212), (374, 212), (374, 270), (0, 270)], '#8a8f9a', None, 0)
    s.dot(290, 60, '#ffd76a', 46, None)
    s.line(290, 172, 290, 70, '#d9d9d9', 5)
    s.rect(280, 46, 20, 26, '#ffd76a', '#1f1f1f', 2)
    s.add(kit.person('oliver', 90, 172, .95, arm=10))
    s.add(kit.person('alice', 160, 172, .95, arm=35))
    s.add(kit.cat(228, 172, .85, '#c9ccd6'))
    s.add(kit.person(('clara', dict(coat='#3f6f8a', hair='#cfcac0')), 480, 244, .95, look=-1, arm=5))
    s.poly([(396, 208), (590, 208), (560, 246), (424, 246)], ORANGE, None, 0)
    s.line(500, 200, 580, 256, '#d8b98a', 5)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, picture in enumerate((first, stuck, trip, growth, questions, evening, road)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
