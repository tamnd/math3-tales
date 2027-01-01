"""The six pictures of D11 1.6, drawn from the weights in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import FIVE, blocks

WOOD = '#ecdcc0'
TEXT = {
    'en': dict(
        weights='the weights', one='one without a partner', all_='all in pairs', pans=('3 wanted, 4 there', '3 wanted, 2 there'),
        road=[('The first card', 'true, and not complete'), ('The suspicious reader', '"Does it work for 100?"'), ('A way for each', 'the outer two, the inner two'),
              ('A reason against', 'the total is odd'), ('Exactly', 'two lists, no gap'), ('Not sufficient', '1, 1 and 4')],
        titles=['A balance with two empty pans. Beside it stand five weights with the numbers 1 to 5',
                'Sixteen small balances in four rows, and each of them tilts. The sums on the pans are never equal. The nearest are 7 and 8, in orange',
                'A row of eleven cells and a row of twelve cells. In each block of four the two outer cells are orange and the two inner ones white',
                'Four groups of dots in two rows: 15, 21, 28 and 36. In the first two groups one dot is alone',
                'A balance. On the left pan, which is down, stands the weight 4. On the right pan stand the weights 1 and 1',
                'Six boxes: the first card, the suspicious reader, a way for each, a reason against, exactly, not sufficient']),
    'vi': dict(
        weights='các quả cân', one='một ki-lô-gam lẻ đôi', all_='đều có đôi', pans=('cần 3, đang có 4', 'cần 3, đang có 2'),
        road=[('Bài đầu tiên', 'đúng mà còn thiếu'), ('Người đọc đa nghi', '"100 có được không?"'), ('Cách cho từng số', 'hai quả ngoài, hai quả trong'),
              ('Lý do loại trừ', 'tổng là số lẻ'), ('Khi và chỉ khi', 'hai danh sách không hở'), ('Cần mà chưa đủ', '1, 1 và 4')],
        titles=['Một chiếc cân với hai đĩa trống. Bên cạnh là năm quả cân mang số từ 1 đến 5',
                'Mười sáu chiếc cân nhỏ xếp bốn hàng, chiếc nào cũng nghiêng. Tổng trên hai đĩa không lần nào bằng nhau. Gần nhau nhất là 7 và 8, ghi màu cam',
                'Một hàng mười một ô và một hàng mười hai ô. Trong mỗi khối bốn ô, hai ô ngoài màu cam, hai ô trong màu trắng',
                'Bốn nhóm chấm xếp thành hai hàng: 15, 21, 28 và 36. Ở hai nhóm đầu có một chấm đứng lẻ',
                'Một chiếc cân. Đĩa trái hạ xuống, trên có quả cân 4. Đĩa phải có hai quả cân 1 và 1',
                'Sáu ô: bài đầu tiên, người đọc đa nghi, cách cho từng số, lý do loại trừ, khi và chỉ khi, cần mà chưa đủ']),
}


def weight(s, x, y, n, k=1.0, fill=SAND):
    """A weight of n kilograms that stands at (x, y)."""
    w, h = (22 + 3 * n) * k, (26 + 5 * n) * k
    s.rect(x - 5 * k, y - h - 9 * k, 10 * k, 10 * k, INK, INK, r=3)
    s.rect(x - w / 2, y - h, w, h, fill, INK, r=4)
    s.text(x, y - h / 2 + 6, n, size=17, bold=True)


def balance(s, x, y, tilt=0, arm=120):
    """A balance with its foot at (x, y); tilt is the height by which the left pan is lower. Returns the places of the pans."""
    top = y - 170
    s.line(x, y, x, top, INK, 5)
    s.rect(x - 46, y - 8, 92, 8, INK, INK, r=3)
    left, right = (x - arm, top + tilt), (x + arm, top - tilt)
    s.line(*left, *right, INK, 4)
    s.dot(x, top, ORANGE, 6)
    for u, v in (left, right):
        s.line(u, v, u - 46, v + 84, GREY, 1.5)
        s.line(u, v, u + 46, v + 84, GREY, 1.5)
        s.path(f'M{u - 58} {v + 84}H{u + 58}C{u + 46} {v + 100} {u - 46} {v + 100} {u - 58} {v + 84}Z', fill=WOOD, stroke=INK, width=2)
    return (left[0], left[1] + 84), (right[0], right[1] + 84)


def start(t, num):
    s = Sheet(700, 260)
    balance(s, 200, 236)
    x = 398
    for n in range(1, 6):
        weight(s, x, 236, n)
        x += 52 + 3 * n
    s.line(20, 236, 680, 236, GREY, 1.5)
    s.text(514, 150, t['weights'], size=15)
    return s


def sixteen(t, num):
    s = Sheet(700, 378)
    for k, (a, b) in enumerate(sorted(FIVE, key=lambda ab: abs(sum(ab[0]) - sum(ab[1])))):
        x, y = 94 + 171 * (k % 4), 30 + 92 * (k // 4)
        near = abs(sum(a) - sum(b)) == 1
        tilt = (2.5 + .55 * abs(sum(a) - sum(b))) * (1 if sum(a) > sum(b) else -1)  # the left pan is lower by this on the screen
        s.line(x - 40, y + 20 + tilt, x + 40, y + 20 - tilt, INK, 2)
        for side, low, pan in ((-40, tilt, a), (40, -tilt, b)):
            s.text(x + side, y + 12 + low, ' '.join(map(str, sorted(pan))), size=16)
            s.line(x + side - 34, y + 20 + low, x + side + 34, y + 20 + low, INK, 3)
            s.text(x + side, y + 52, sum(pan), ORANGE if near else BLUE, size=17, bold=True)
        s.poly([(x, y + 20), (x - 7, y + 38), (x + 7, y + 38)], INK, INK)
    return s


def fours(t, num):
    s = Sheet(700, 230)
    for row, n in enumerate((11, 12)):
        one = blocks(n)[0]
        y = 46 + 100 * row
        x = 30
        for k in range(1, n + 1):
            s.rect(x, y, 46, 46, '#f0b27a' if k in one else '#fff', INK, 1.5, r=4)
            s.text(x + 23, y + 29, k, size=18, bold=True)
            last = k == 3 if n == 11 else k == 4
            x += 46 + (20 if k % 4 == n % 4 else 2)
            if last:
                s.text(30 + (71 if n == 11 else 95), y - 10, '1 + 2 = 3' if n == 11 else '1 + 4 = 2 + 3', size=15)
            elif k % 4 == n % 4:
                s.text(x - 20 - 95, y - 10, f'{k - 3} + {k} = {k - 2} + {k - 1}', size=15)
    return s


def pairs(t, num):
    s = Sheet(700, 290)
    for (n, x, y) in ((5, 40, 62), (6, 330, 62), (7, 40, 200), (8, 330, 200)):
        total = n * (n + 1) // 2
        s.text(x - 8, y - 24, ' + '.join(map(str, range(1, n + 1))) + f' = {total}', at='start', size=15, bold=True)
        for k in range(total):
            odd = total % 2 == 1 and k == total - 1
            s.dot(x + 18.5 * (k // 2), y + 20 * (k % 2), ORANGE if odd else BLUE, 7)
        s.text(x - 8, y + 52, t['one'] if total % 2 else t['all_'], at='start', size=15)
    return s


def four(t, num):
    s = Sheet(700, 280)
    a, b = balance(s, 350, 256, 26, 150)
    weight(s, a[0], a[1], 4)
    weight(s, b[0] - 20, b[1], 1)
    weight(s, b[0] + 20, b[1], 1)
    s.line(20, 256, 680, 256, GREY, 1.5)
    s.text(a[0] - 72, a[1] - 20, t['pans'][0], at='end', size=15)
    s.text(b[0] + 72, b[1] - 20, t['pans'][1], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 222)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((start, sixteen, fours, pairs, four, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
