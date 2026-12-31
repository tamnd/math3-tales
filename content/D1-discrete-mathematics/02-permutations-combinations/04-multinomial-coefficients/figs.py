"""The seven pictures of D1 2.4, drawn from the orders of the flags and the signals in sums.py."""
from itertools import permutations

from sheet import GREY, INK, ORANGE, SAND, Sheet, both
from sums import ANNAS, BANANAS, SHIP, marked

WOOD = '#b58b45'
FLAG = {'A': '#f7dfc2', 'N': '#d5e3f6', 'B': '#ffffff'}
COLOUR = {'r': '#cf3a2e', 'b': '#2a6fbb', 'y': '#f2c53d'}
NUMBER = {'r': 1, 'b': 2, 'y': 3}
OLIVER = (('B', 1), ('A', 3), ('N', 2), ('A', 2), ('N', 1), ('A', 1))
TEXT = {
    'en': dict(
        masts=['as Fendrisk wants it', 'as Oliver tied it', 'seen from the sea'], steps=['places for A', 'places for N', 'place for B'],
        ways=['20 ways', '3 ways', '1 way'], sailors='sailor', watches=[('A', 'night', 3), ('N', 'morning', 2), ('B', 'noon', 1)],
        road=[('Like flags', 'the sea sees letters'), ('Equal piles', '720 / 12 = 60'), ('Place by place', '20 · 3 · 1 = 60'), ('Many kinds', 'multinomial coefficient'), ('Watches', 'boxes with names'), ('Powers', '81 signals, sorted')],
        titles=['Three masts with the word BANANA. On the first the A flags have the numbers 1, 2, 3 from the top, on the second 3, 2, 1, on the third there are no numbers',
                'Twelve rows of six flags that all read BANANA, with different small numbers',
                'Six groups with four orders each. The groups are the words AANN, ANAN, ANNA, NAAN, NANA, NNAA',
                'Six places in a row in three steps: three places for A, two for N, one for B',
                'Six sailors with the letters N, A, B, A, N, A, and three boxes for the watches',
                'Twelve ropes with four flags each: two red, one blue and one yellow',
                'The steps of the tale: like flags, equal piles, place by place, many kinds, watches, powers']),
    'vi': dict(
        masts=['theo ý ông Fendrisk', 'do Oliver buộc', 'nhìn từ ngoài khơi'], steps=['chỗ cho A', 'chỗ cho N', 'chỗ cho B'],
        ways=['20 cách', '3 cách', '1 cách'], sailors='thủy thủ', watches=[('A', 'đêm', 3), ('N', 'sáng', 2), ('B', 'trưa', 1)],
        road=[('Cờ giống nhau', 'ngoài khơi chỉ thấy chữ'), ('Chồng bằng nhau', '720 : 12 = 60'), ('Chọn từng chỗ', '20 · 3 · 1 = 60'), ('Nhiều loại', 'hệ số đa thức'), ('Ca trực', 'hộp có tên'), ('Lũy thừa', 'xếp loại 81 tín hiệu')],
        titles=['Ba cột cờ cùng mang từ BANANA. Ở cột thứ nhất các lá A mang số 1, 2, 3 từ trên xuống, ở cột thứ hai là 3, 2, 1, ở cột thứ ba không có số',
                'Mười hai dòng sáu lá cờ, dòng nào cũng đọc là BANANA, chỉ khác những con số nhỏ',
                'Sáu nhóm, mỗi nhóm bốn thứ tự. Các nhóm là những từ AANN, ANAN, ANNA, NAAN, NANA, NNAA',
                'Sáu chỗ trên một dòng, qua ba bước: ba chỗ cho A, hai chỗ cho N, một chỗ cho B',
                'Sáu thủy thủ với các chữ N, A, B, A, N, A và ba hộp cho ba ca trực',
                'Mười hai sợi dây, mỗi dây bốn lá cờ: hai đỏ, một xanh và một vàng',
                'Các bước của truyện: cờ giống nhau, chồng bằng nhau, chọn từng chỗ, nhiều loại, ca trực, lũy thừa']),
}


def letter(s, x, y, c, n=None, w=40, h=30, size=19):
    """A flag with a letter and, if n is given, its small number at the lower right."""
    s.rect(x, y, w, h, FLAG[c], INK, 1.3)
    s.text(x + w / 2 - (5 if n else 0), y + h / 2 + size * .36, c, size=size, bold=True)
    if n:
        s.text(x + w - 4, y + h - 4, n, ORANGE, at='end', size=17, bold=True)


def masts(t, num):
    s = Sheet(700, 330)
    for i, flags in enumerate((marked(SHIP), OLIVER, [(c, None) for c in SHIP])):
        x = 92 + 224 * i
        s.line(x, 16, x, 288, WOOD, 6)
        s.dot(x, 16, WOOD, 6)
        for k, (c, n) in enumerate(flags):
            letter(s, x + 4, 28 + 42 * k, c, n, 72, 36, 22)
        s.text(x + 36, 316, t['masts'][i], size=16, bold=True)
    return s


def twelve(t, num):
    s = Sheet(700, 264)
    assert len(BANANAS) == 12
    for i, order in enumerate(sorted(BANANAS)):
        x, y = 16 + 344 * (i % 2), 10 + 42 * (i // 2)
        s.text(x + 18, y + 24, i + 1, GREY, size=15, at='end')
        for k, (c, n) in enumerate(order):
            letter(s, x + 32 + 48 * k, y, c, n, 44, 34)
    return s


def anna(t, num):
    s = Sheet(700, 372)
    for i, (word, orders) in enumerate(sorted(ANNAS.items())):
        x, y = 16 + 228 * (i % 3), 10 + 182 * (i // 3)
        s.rect(x, y, 212, 170, SAND, GREY, r=6)
        s.text(x + 34, y + 92, word, size=17, bold=True)
        for k, order in enumerate(sorted(orders)):
            for j, (c, n) in enumerate(order):
                letter(s, x + 68 + 34 * j, y + 9 + 39 * k, c, n, 32, 34, 16)
    return s


def places(t, num):
    s = Sheet(700, 262)
    spots = [i for i, c in enumerate(SHIP) if c == 'A'], [i for i, c in enumerate(SHIP) if c == 'N'], [0]
    done = {}
    for k, (c, mine) in enumerate(zip('ANB', spots, strict=True)):
        y = 34 + 78 * k
        s.text(22, y + 28, t['steps'][k], at='start', size=17)
        for i in range(6):
            x = 176 + 64 * i
            if i in done:
                letter(s, x, y, done[i], None, 54, 42, 21)
            elif i in mine:
                s.rect(x, y, 54, 42, FLAG[c], ORANGE, 3)
                s.text(x + 27, y + 29, c, ORANGE, size=21, bold=True)
            else:
                s.rect(x, y, 54, 42, '#ffffff', GREY, 1.3)
            if k == 0:
                s.text(x + 27, 22, i + 1, GREY, size=14)
        done |= dict.fromkeys(mine, c)
        s.text(680, y + 28, t['ways'][k], at='end', size=17, bold=True)
    return s


def watches(t, num):
    s = Sheet(700, 300)
    plan = 'NABANA'
    for i, c in enumerate(plan):
        x = 100 + 100 * i
        s.add(f'<circle cx="{x}" cy="34" r="15" fill="#f0cba8" stroke="{INK}" stroke-width="1.4"/>')
        s.path(f'M{x - 20} 88 L{x - 15} 56 Q{x} 46 {x + 15} 56 L{x + 20} 88 Z', '#5f7f9a', INK, 1.4)
        s.path(f'M{x - 15} 28 Q{x} 6 {x + 15} 28 Z', '#ffffff', INK, 1.4)
        s.text(x, 80, i + 1, '#ffffff', size=16, bold=True)
        letter(s, x - 23, 98, c, None, 46, 36, 21)
    for k, (c, words, size) in enumerate(t['watches']):
        x = 20 + 228 * k
        s.rect(x, 172, 204, 112, SAND, INK, r=6)
        letter(s, x + 12, 184, c, None, 36, 28, 17)
        s.text(x + 60, 205, words, at='start', size=17, bold=True)
        who = [i + 1 for i, d in enumerate(plan) if d == c]
        assert len(who) == size
        for j, n in enumerate(who):
            cx = x + 102 + 58 * (j - (size - 1) / 2)
            s.add(f'<circle cx="{cx}" cy="250" r="19" fill="#5f7f9a" stroke="{INK}" stroke-width="1.4"/>')
            s.text(cx, 256, n, '#ffffff', size=17, bold=True)
    return s


def signals(t, num):
    s = Sheet(700, 220)
    all12 = sorted(set(permutations('rrby')), key=lambda p: [NUMBER[c] for c in p])
    assert len(all12) == 12
    for i, order in enumerate(all12):
        x = 28 + 56 * i
        s.line(x, 14, x, 176, WOOD, 4)
        s.dot(x, 14, WOOD, 4.5)
        for k, c in enumerate(order):
            y = 24 + 37 * k
            s.rect(x + 2, y, 36, 31, COLOUR[c], INK, 1.2)
            s.add(f'<circle cx="{x + 20}" cy="{y + 15.5}" r="10" fill="#fff" stroke="{INK}" stroke-width="1"/>')
            s.text(x + 20, y + 20.5, c, size=15, bold=True)
        s.text(x + 18, 202, i + 1, GREY, size=15)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((masts, twelve, anna, places, watches, signals, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
