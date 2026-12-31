"""The seven pictures of D1 2.3, drawn from the sharings, the rows and the piles in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ALL, EXAMPLES, SMALL, answers, row

SWEET, STICK = '#f2c53d', '#c9a26a'
TEXT = {
    'en': dict(
        kids=['the big one', 'the middle one', 'the small one'], short=['big', 'middle', 'small'], lists='lists of answers',
        gets='the big child gets', wishes=[('at least one for each', '15 sharings'), ('the big one at least 3', '15 sharings'), ('the small one at most 2', '21 sharings')],
        road=[('Seven questions', '2187 lists of answers'), ('Unequal piles', 'no dividing here'), ('Two matchsticks', 'a row for each sharing'), ('Nine places', 'choose two: 36'), ('At least', 'give first, then share'), ('At most', '36 - 15 = 21')],
        titles=['Three plates with 3, 2 and 2 yellow sweets',
                'Four sharings with bars for their lists of answers: 1, 7, 42 and 210',
                'Three rows with seven sweets and two matchsticks each, and the sharings (3, 2, 2), (4, 0, 3) and (0, 7, 0)',
                'Six rows with two sweets and two matchsticks each, and the six sharings',
                'A triangle of 36 sharings in eight rows with 1 to 8 sharings',
                'Three triangles of 36 dots. In the first and in the second 15 dots are dark, in the third 21',
                'The steps of the tale: seven questions, unequal piles, two matchsticks, nine places, at least, at most']),
    'vi': dict(
        kids=['đứa lớn', 'đứa giữa', 'đứa nhỏ'], short=['lớn', 'giữa', 'nhỏ'], lists='số danh sách trả lời',
        gets='đứa lớn được', wishes=[('đứa nào cũng có', '15 cách chia'), ('đứa lớn ít nhất 3 viên', '15 cách chia'), ('đứa nhỏ nhiều nhất 2 viên', '21 cách chia')],
        road=[('Bảy câu hỏi', '2187 danh sách trả lời'), ('Chồng cao thấp', 'không chia được'), ('Hai que diêm', 'mỗi cách một dòng'), ('Chín chỗ', 'chọn hai: 36'), ('Ít nhất', 'đưa trước, rồi chia'), ('Nhiều nhất', '36 - 15 = 21')],
        titles=['Ba chiếc đĩa đựng 3, 2 và 2 viên kẹo vàng',
                'Bốn cách chia với các thanh chỉ số danh sách trả lời: 1, 7, 42 và 210',
                'Ba dòng, mỗi dòng có bảy viên kẹo và hai que diêm, ứng với các cách chia (3, 2, 2), (4, 0, 3) và (0, 7, 0)',
                'Sáu dòng, mỗi dòng có hai viên kẹo và hai que diêm, cùng sáu cách chia',
                'Tam giác gồm 36 cách chia trên tám dòng, từ 1 đến 8 cách',
                'Ba tam giác 36 chấm. Ở hình thứ nhất và thứ hai có 15 chấm đậm, ở hình thứ ba có 21',
                'Các bước của truyện: bảy câu hỏi, chồng cao thấp, hai que diêm, chín chỗ, ít nhất, nhiều nhất']),
}


def sweet(s, x, y, r=16):
    s.poly([(x - r * .8, y), (x - r * 1.7, y - r * .55), (x - r * 1.7, y + r * .55)], SWEET, INK, 1.2)
    s.poly([(x + r * .8, y), (x + r * 1.7, y - r * .55), (x + r * 1.7, y + r * .55)], SWEET, INK, 1.2)
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SWEET}" stroke="{INK}" stroke-width="1.4"/>')


def stick(s, x, y, h=52):
    s.rect(x - 3.5, y - h / 2, 7, h, STICK, INK, 1, r=1)
    s.add(f'<ellipse cx="{x}" cy="{y - h / 2 - 3}" rx="6" ry="8" fill="#b3372c" stroke="{INK}" stroke-width="1"/>')


def write(s):
    return '(' + ', '.join(map(str, s)) + ')'


def plates(t, num):
    s = Sheet(700, 180)
    spots = {2: [(-28, 0), (28, 0)], 3: [(-52, 0), (0, 0), (52, 0)]}
    for i, n in enumerate((3, 2, 2)):
        x = 130 + 222 * i
        s.add(f'<ellipse cx="{x}" cy="84" rx="98" ry="52" fill="{SAND}" stroke="{INK}" stroke-width="1.6"/>', f'<ellipse cx="{x}" cy="84" rx="82" ry="38" fill="#fff" stroke="{GREY}" stroke-width="1"/>')
        for dx, dy in spots[n]:
            sweet(s, x + dx, 84 + dy, 14)
        s.text(x, 162, f'{t["kids"][i]}: {n}', size=17, bold=True)
    return s


def piles(t, num):
    s = Sheet(700, 230)
    s.text(224, 24, t['lists'], GREY, at='start', size=15)
    for i, share in enumerate(EXAMPLES):
        y, n = 40 + 46 * i, answers(share)
        s.text(30, y + 22, write(share), at='start', size=18, bold=True)
        s.rect(224, y, n * 1.9, 30, ORANGE, r=1, opacity=.85)
        s.text(224 + n * 1.9 + 10, y + 21, n, at='start', size=18, bold=True)
    s.line(220, 34, 220, 218, INK, 1.6)
    return s


def rows(t, num):
    s = Sheet(700, 330)
    for i, share in enumerate(((3, 2, 2), (4, 0, 3), (0, 7, 0))):
        y = 48 + 108 * i
        spots = {}
        for k, sign in enumerate(row(share)):
            x = 48 + 56 * k
            s.text(x, y + 52, k + 1, GREY, size=14)
            if sign == 'o':
                sweet(s, x, y, 14)
            else:
                stick(s, x, y)
            spots[k] = x
        s.arrow(530, y, 566, y, INK, 2)
        s.text(630, y + 7, write(share), size=20, bold=True)
        if i < 2:
            s.line(20, y + 64, 680, y + 64, PALE, 1.5)
    return s


def tiny(t, num):
    s = Sheet(700, 220)
    for i, share in enumerate(SMALL):
        x, y = 20 + 228 * (i % 3), 14 + 104 * (i // 3)
        s.rect(x, y, 204, 92, SAND, GREY, r=6)
        for k, sign in enumerate(row(share)):
            cx = x + 32 + 47 * k
            if sign == 'o':
                sweet(s, cx, y + 36, 11)
            else:
                stick(s, cx, y + 36, 38)
        s.text(x + 102, y + 82, write(share), size=17, bold=True)
    return s


def triangle(s, x0, y0, dx, dy, cell):
    """All sharings: one row for each number of the big child, from 7 at the top to 0 at the foot. The small child's part grows to the right."""
    for big, middle, small in ALL:
        r = 7 - big
        cell(x0 + dx * (small - r / 2), y0 + dy * r, (big, middle, small))


def all36(t, num):
    s = Sheet(700, 342)
    s.text(18, 24, t['gets'], GREY, at='start', size=15)

    def one(x, y, share):
        hot = share == (3, 2, 2)
        s.rect(x - 24, y - 15, 48, 29, ORANGE if hot else BLUE, r=5, opacity=.35 if hot else .13)
        s.text(x, y + 6, ''.join(map(str, share)), size=17, bold=hot)
    triangle(s, 400, 50, 56, 38, one)
    for r in range(8):
        s.text(88, 56 + 38 * r, 7 - r, size=17, bold=True)
        s.text(650, 56 + 38 * r, r + 1, GREY, size=16)
    return s


def wishes(t, num):
    s = Sheet(700, 270)
    allowed = (lambda c: min(c) >= 1, lambda c: c[0] >= 3, lambda c: c[2] <= 2)
    for i, (good, (words, count)) in enumerate(zip(allowed, t['wishes'], strict=True)):
        def one(x, y, share, good=good):
            if good(share):
                s.dot(x, y, ORANGE, 8)
            else:
                s.add(f'<circle cx="{x}" cy="{y}" r="6" fill="#fff" stroke="{GREY}" stroke-width="1.5"/>')
        x = 122 + 228 * i
        triangle(s, x, 26, 25, 25, one)
        s.text(x, 234, words, size=15)
        s.text(x, 258, count, ORANGE, size=17, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((plates, piles, rows, tiny, all36, wishes, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
