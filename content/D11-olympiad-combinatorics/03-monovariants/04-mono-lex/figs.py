"""The seven pictures of D11 3.4, drawn from the runs in sums.py."""
from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BALLS, RUN, SMALL_RUN, WORDS, place

LITTLE = '#6b6b6b'
LOOK = {3: (ORANGE, 17), 2: (BLUE, 14), 1: (LITTLE, 11)}
TEXT = {
    'en': dict(
        out='out', into='in, as many as you like', none='nothing comes in', start='start', move='after move', threes='3s', twos='2s', ones='1s', moves='moves',
        last3='last 3 goes out', last2='last 2 goes out', ends='empty', front='front of the dictionary', back='back',
        road=[('The heap grows', 'do not count balls'), ('No prices help', 'sums can be outweighed'), ('Three counts', 'the first place decides'),
              ('3s, then 2s, then 1s', 'each falls a last time'), ('It will be empty', 'but when?')],
        titles=['For a ball with a 3 come balls with 2 and 1, for a 2 only balls with 1, for a 1 nothing', 'A bag on a bench that grows from 6 balls to 158, and Professor Abel, who sits beside it and reads, at last on the floor',
                'Three pairs of lists: (2, 1, 3) and (1, 5, 5), (1, 5, 5) and (1, 4, 14), (1, 4, 14) and (1, 4, 13)', 'Three rows of small boxes: the numbers of 3s, 2s and 1s after each of 23 moves',
                'Rows of balls: one 2, and then no, one, two, five, twelve or twenty 1s', 'The words b, ab, aab, aaab and so on, each farther to the left on a shelf',
                'Five steps: the heap grows, no prices help, three counts, 3s then 2s then 1s, it will be empty']),
    'vi': dict(
        out='lấy ra', into='bỏ vào, bao nhiêu cũng được', none='không bỏ gì vào', start='lúc đầu', move='sau nước', threes='số quả 3', twos='số quả 2', ones='số quả 1', moves='số nước đi',
        last3='lấy quả 3 cuối cùng', last2='lấy quả 2 cuối cùng', ends='rỗng', front='đầu từ điển', back='cuối từ điển',
        road=[('Đống bóng lớn lên', 'đừng đếm số quả'), ('Không có bảng giá', 'cộng lại là thua'), ('Ba số lượng', 'chỗ đầu quyết định'),
              ('Hết 3, đến 2, đến 1', 'đều có lần giảm cuối'), ('Túi sẽ rỗng', 'nhưng bao giờ?')],
        titles=['Thay cho quả số 3 là các quả số 2 và số 1, thay cho quả số 2 chỉ có các quả số 1, thay cho quả số 1 không có gì',
                'Chiếc túi trên ghế lớn từ 6 quả đến 158 quả, và giáo sư Abel ngồi đọc sách bên cạnh, cuối cùng thì ngồi dưới sàn', 'Ba cặp bộ số: (2, 1, 3) và (1, 5, 5), (1, 5, 5) và (1, 4, 14), (1, 4, 14) và (1, 4, 13)',
                'Ba hàng ô vuông nhỏ: số quả 3, số quả 2 và số quả 1 sau từng nước trong 23 nước đi',
                'Các hàng bóng: một quả số 2, rồi không, một, hai, năm, mười hai hay hai mươi quả số 1', 'Các từ b, ab, aab, aaab, ..., từ sau đứng xa về bên trái hơn trên kệ',
                'Năm bước: đống bóng lớn lên, không có bảng giá, ba số lượng, hết 3 đến 2 đến 1, túi sẽ rỗng']),
}


def ball(s, x, y, n, scale=1.0):
    colour, r = LOOK[n]
    s.dot(x, y, colour, r * scale, n if r * scale >= 11 else None)


def reader(s, x, y, floor=None):
    """Professor Abel sits at (x, y) with a book. His feet are on the floor, or his legs lie on it when he sits there."""
    k, legs, coat = .8, '#3b3a36', '#6b5b8c'
    s.add(person(('abel', dict(h=118, legs='none')), x, y + 16.5 * k - 3, k, arm=-38))
    knee = x + 24
    d = f'M{x-4} {y-5}L{knee} {y-5}V{floor-3}h7' if floor else f'M{x-4} {y-4}L{x+52} {y-4}v-7'
    s.path(d, stroke=legs, width=6.5)
    s.path(f'M{x-8} {y-6}h{18 if floor else 16}', stroke=coat, width=10)
    bx, by = x + 32, y - 37    # the open book
    s.poly([(bx, by + 7), (bx - 11, by + 2), (bx - 11, by - 14), (bx, by - 9)], '#fff', INK, 1.4)
    s.poly([(bx, by + 7), (bx + 11, by + 2), (bx + 11, by - 14), (bx, by - 9)], '#fff', INK, 1.4)
    s.add(f'<circle cx="{bx-7}" cy="{by+4}" r="3.7" fill="#f0cba8"/>')


def rules(t, num):
    s = Sheet(700, 300)
    s.text(90, 26, t['out'], bold=True)
    s.text(440, 26, t['into'], bold=True)
    for y in (48, 146, 222):
        s.line(20, y - 6, 680, y - 6, PALE, 1.5)
    for y, n in ((90, 3), (182, 2), (258, 1)):
        ball(s, 90, y, n, 1.15)
        s.arrow(130, y, 196, y, INK, 2.5)
    for k in range(9):
        ball(s, 232 + k * 42, 74, 2)
    for k in range(12):
        ball(s, 229 + k * 31, 112, 1)
    for k in range(12):
        ball(s, 229 + k * 31, 182, 1)
    for y in (78, 112, 182):
        s.text(618, y + 3, '. . .', at='start', bold=True, size=20)
    s.text(229, 264, t['none'], at='start')
    return s


def bench(t, num):
    s = Sheet(700, 480)
    for n, b in enumerate(BALLS):
        x0, y0 = 22 + n % 3 * 226, 186 + n // 3 * 232
        s.rect(x0, y0, 204, 9, '#9a6434', r=2)
        for x in (x0 + 14, x0 + 184):
            s.rect(x, y0 + 9, 7, 28, '#9a6434')
        w = 200 * (b / BALLS[-1]) ** .5
        h = w * .62
        cx = x0 + 2 + w / 2
        s.add(f'<ellipse cx="{cx:.1f}" cy="{y0-h/2:.1f}" rx="{w/2:.1f}" ry="{h/2:.1f}" fill="#c9ad7d" stroke="#8a6230" stroke-width="2"/>')
        s.poly([(cx - 9, y0 - h - 13), (cx + 9, y0 - h - 13), (cx + 4, y0 - h + 2), (cx - 4, y0 - h + 2)], '#c9ad7d', '#8a6230', 2)
        s.text(cx, y0 - h / 2 - (24 if n == 5 else -6), b, bold=True, size=17)
        if n < 5:
            reader(s, x0 + w + (202 - w) / 2 - 12, y0, y0 + 38)
        else:
            reader(s, x0 + 78, y0 + 38)
        s.line(x0 - 6, y0 + 38, x0 + 210, y0 + 38, GREY, 1.5)
        s.text(x0 + 102, y0 - 158, t['start'] if n == 0 else f"{t['move']} {n}", size=15)
    return s


def lists(t, num):
    s = Sheet(700, 240)
    for n, (i, j) in enumerate(((0, 1), (1, 2), (2, 3))):
        x0 = 30 + n * 228
        k = place(RUN[i], RUN[j])
        s.rect(x0 + k * 62 - 2, 42, 58, 150, ORANGE, opacity=.22, r=6)
        for y, row in ((52, RUN[i]), (132, RUN[j])):
            for c, v in enumerate(row):
                colour = INK if c <= k else '#9a9a9a'
                s.rect(x0 + c * 62 + 4, y, 46, 50, '#fff', colour, 1.6, 5)
                s.text(x0 + c * 62 + 27, y + 32, v, colour, size=19, bold=c == k)
        for c, w in enumerate((3, 2, 1)):
            s.text(x0 + c * 62 + 27, 30, t[('threes', 'twos', 'ones')[3 - w]].replace('số ', ''), size=15)
        s.text(x0 + k * 62 + 27, 122, '>', bold=True, size=20)
        for c in range(k):
            s.text(x0 + c * 62 + 27, 122, '=', size=20)
        s.text(x0 + 89, 222, f"{RUN[j]} < {RUN[i]}", size=15)
    return s


def lanes(t, num):
    s, u = Sheet(700, 330), 25
    x0, base = 88, (78, 168, 290)
    for lane, (y, n, word) in enumerate(zip(base, (3, 2, 1), ('threes', 'twos', 'ones'), strict=True)):
        s.line(x0 - 4, y, x0 + 24 * u, y, GREY, 1.5)
        s.text(x0 - 12, y - 4, t[word], at='end', bold=True, size=15)
        for i, bag in enumerate(SMALL_RUN):
            for k in range(bag[lane]):
                s.rect(x0 + i * u + 3, y - 15 * (k + 1), 18, 13, LOOK[n][0], r=2)
    for i in (0, 5, 10, 15, 20, 23):
        s.text(x0 + i * u + 12, 308, i, size=14)
    s.text(x0 + 12 * u, 326, t['moves'], size=15)
    for lane, word in ((0, 'last3'), (1, 'last2')):
        i = max(k for k in range(1, 24) if SMALL_RUN[k][lane] < SMALL_RUN[k - 1][lane])
        x = x0 + i * u + 1
        s.line(x, 22, x, 290, INK, 1.8, '5 5')
        s.text(x + (6 if lane == 0 else -6), 32, t[word], at='start' if lane == 0 else 'end', size=15)
    return s


def runs(t, num):
    s = Sheet(700, 310)
    for row, m in enumerate((0, 1, 2, 5, 12, 20)):
        y = 30 + row * 42
        ball(s, 36, y, 2)
        for k in range(m):
            ball(s, 72 + k * 26, y, 1)
        x = 72 + m * 26 - (10 if m else 14)
        s.line(x, y - 13, x, y + 13, INK, 3)
        s.text(x + 10, y + 5, t['ends'], at='start', size=15)
    for k in range(3):
        s.dot(36, 276 + k * 12, GREY, 2.5)
    return s


def shelf(t, num):
    s = Sheet(700, 190)
    s.rect(30, 120, 640, 10, '#9a6434', r=2)
    xs, right = [], 664
    for w, gap in zip(WORDS, (44, 34, 26, 20, 15, 10), strict=True):
        xs.append(right - 14 - 5.2 * len(w))
        right -= 28 + 10.4 * len(w) + gap
    for n, (x, w) in enumerate(zip(xs, WORDS, strict=True)):
        half = 14 + 5.2 * len(w)
        s.rect(x - half, 66, 2 * half, 54, SAND, INK, 1.6, 4)
        s.text(x, 99, w, bold=True, size=18)
        if n:
            s.path(f'M{xs[n-1]} 62Q{(x + xs[n-1]) / 2} 22 {x + 9} 52', stroke=BLUE, width=2.4)
            s.arrow(x + 15, 47, x + 4, 60, BLUE, 2.4, head=9)
    s.text(right - 20, 99, '. . .', bold=True, size=18)
    s.text(30, 160, t['front'], at='start', size=15)
    s.text(670, 160, t['back'], at='end', size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, f in enumerate([rules, bench, lists, lanes, runs, shelf, road]):
        f(t, num).save(f'{n + 1:02}', lang, t['titles'][n])


assert SMALL_RUN[-1] == (0, 0, 0)
both(draw, TEXT)
