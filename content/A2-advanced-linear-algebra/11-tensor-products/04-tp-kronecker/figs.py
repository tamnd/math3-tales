"""The six pictures of A2 11.4. The numbers come from sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import COUPLED, SPLIT, A, B, back, couple, put, side

GREEN, PLUM = '#398d76', '#8a5aa0'
TEXT = {
    'en': dict(
        first='first hand, 4 beats', second='second hand, 3 beats', start='start', beat='beat', couple='the couple',
        rows=['quarter turn', 'other hand', 'the two coupled', 'two quarter turns coupled'], near='neighbours', two='coupled', size='size',
        work=['with the large plate', 'on the table'], times='multiplications',
        road=[('Two hands', 'two halves of a ticket'), ('The promise', 'one map A ⊗ B'), ('The large plate', 'B in each entry of A'),
              ('Counting beats', '12, but also 2'), ('Eigenvalues', 'all products'), ('In the drawer', 'work on the table')],
        titles=['Two planes with numbered axes. In the first the arrow goes round four places, in the second round three',
                'The plate A, the plate B, and the plate of size 4 that is cut into four blocks',
                'Four rows with twelve dots each. Home after beats 4, 8, 12, after 3, 6, 9, 12, after 12, and after each second beat',
                'Four square patterns of the sizes 4, 4, 5 and 6: two blocks on the diagonal, and one block in each entry',
                'Twenty tiles for 2 560 000 multiplications and one tile for 128 000',
                'The road of the tale in six boxes']),
    'vi': dict(
        first='kim thứ nhất, 4 nhịp', second='kim thứ hai, 3 nhịp', start='xuất phát', beat='nhịp', couple='máy ghép',
        rows=['kim quay 1/4 vòng', 'cây kim kia', 'hai kim ấy ghép lại', 'hai kim 1/4 vòng ghép lại'], near='hàng xóm', two='ghép đôi', size='cỡ',
        work=['dùng tấm biển lớn', 'làm trên bảng'], times='phép nhân',
        road=[('Hai cây kim', 'hai nửa của tấm phiếu'), ('Lời hứa', 'một ánh xạ A ⊗ B'), ('Tấm biển lớn', 'B nằm trong mỗi số của A'),
              ('Đếm nhịp', '12, mà cũng có khi 2'), ('Trị riêng', 'mọi tích'), ('Trong ngăn kéo', 'làm ngay trên bảng')],
        titles=['Hai mặt phẳng có trục ghi số. Ở hình đầu mũi tên đi qua bốn chỗ, ở hình sau qua ba chỗ',
                'Tấm biển A, tấm biển B và tấm biển cỡ 4 chia thành bốn khối',
                'Bốn hàng, mỗi hàng mười hai chấm. Về chỗ cũ sau nhịp 4, 8, 12, sau 3, 6, 9, 12, sau 12, và cứ hai nhịp một lần',
                'Bốn hình vuông cỡ 4, 4, 5 và 6: hai khối trên đường chéo, và mỗi số là một khối',
                'Hai mươi viên gạch cho 2 560 000 phép nhân và một viên cho 128 000',
                'Con đường của truyện trong sáu ô'])}


def show(n):
    return str(n).replace('-', '−')


def hands(t, num):
    s = Sheet(700, 330)
    for x, plate, name, colour in ((185, A, 'first', BLUE), (525, B, 'second', ORANGE)):
        s.text(x, 26, t[name], colour, bold=True)
        p = s.plane(x, 194, 94, (-1, 1), (-1, 1), numbers=False)
        for n in (-1, 1):
            s.text(p(n, 0)[0], 214, num(n), GREY, size=14)
            s.text(x - 10, p(0, n)[1] + 5, num(n), GREY, at='end', size=14)
        s.text(x + 10, 214, '0', GREY, at='start', size=14)
        v = (1, 0)
        places = [v]
        for _ in range(back(plate) - 1):
            v = put(plate, v)
            places.append(v)
        for k, v in enumerate(places):
            s.arrow(*p(0, 0), *p(*v), colour, 3.5)
            w = places[(k + 1) % len(places)]
            a, b = [(v[i] * .72 + w[i] * .28) * .93 for i in (0, 1)], [(v[i] * .28 + w[i] * .72) * .93 for i in (0, 1)]
            s.arrow(*p(*a), *p(*b), GREY, 1.6, '4 4', 8)
            dx, dy = {(1, 0): (14, -14), (0, 1): (-17, -2), (-1, 0): (-14, -14), (0, -1): (17, 12), (-1, -1): (-14, 16)}[v]
            q = p(*v)
            s.dot(q[0] + dx, q[1] + dy, colour, 11)
            s.text(q[0] + dx, q[1] + dy + 5, k, '#fff', size=14, bold=True)
    return s


def blocks(t, num):
    s = Sheet(700, 300)
    for y, name, m, colour in ((46, 'A', A, None), (180, 'B', B, INK)):
        s.text(30, y + 45, name, size=20, bold=True)
        s.matrix(52, y, [[show(n) for n in line] for line in m], 50, 38,
                 (lambda i, j: ('#fff', 1)) if colour else (lambda i, j: (((BLUE, GREEN), (ORANGE, PLUM))[i][j], .3)))
    s.arrow(192, 146, 276, 146, INK, 3)
    x, y, w, h = 312, 30, 76, 54
    kind = ((BLUE, GREEN), (ORANGE, PLUM))
    for i in range(4):
        for j in range(4):
            a, b = x + j * w + (14 if j > 1 else 0), y + i * h + (14 if i > 1 else 0)
            s.rect(a, b, w - 4, h - 4, kind[i // 2][j // 2], None, r=3, opacity=.24)
            s.text(a + w / 2 - 2, b + h / 2 + 4, show(COUPLED[i][j]), size=18, bold=bool(COUPLED[i][j]))
    for i in (0, 1):
        for j in (0, 1):
            a, b = x + j * (2 * w + 14) - 3, y + i * (2 * h + 14) - 3
            s.rect(a, b, 2 * w + 2, 2 * h + 2, 'none', kind[i][j], 2, 4)
            s.text(a + w + 1, y - 10 if i == 0 else y + 4 * h + 30, f'{show(A[i][j])} · B', kind[i][j], size=15, bold=True)
    return s


def beats(t, num):
    s, x0, d = Sheet(700, 260), 262, 36
    s.text(x0 - 26, 34, t['beat'], at='end', size=15)
    for n in range(1, 13):
        s.text(x0 + d * (n - 1), 34, n, size=15)
    for r, (period, colour) in enumerate(((back(A), BLUE), (back(B), ORANGE), (back(couple(A, B)), PLUM), (back(couple(A, A)), GREEN))):
        y = 74 + 46 * r + (10 if r > 1 else 0)
        s.text(x0 - 26, y + 6, t['rows'][r], colour, 'end', 15, True)
        for n in range(1, 13):
            x = x0 + d * (n - 1)
            s.dot(x, y, colour if n % period == 0 else GREY, 13)
            if n % period:
                s.dot(x, y, '#fff', 11.5)
    s.line(20, 148, 680, 148, PALE, 1.5)
    return s


def pattern(s, x, y, m, n, coupled):
    size, d = m * n if coupled else m + n, 27
    for i in range(size):
        for j in range(size):
            if coupled:
                colour, o = ((BLUE, GREEN), (ORANGE, PLUM))[i // n][j // n], .32
            else:
                colour, o = (BLUE, .32) if max(i, j) < m else (ORANGE, .32) if min(i, j) >= m else ('#fff', 1)
            s.rect(x + d * j, y + d * i, d - 2, d - 2, colour, GREY, .8, 2, o)
            if not coupled and colour == '#fff':
                s.text(x + d * j + 12.5, y + d * i + 18, 0, GREY, size=14)
    return size


def sizes(t, num):
    s = Sheet(700, 270)
    assert len(side(A, B)) == len(COUPLED) == 4
    x = 24
    for m, n in ((2, 2), (2, 3)):
        for coupled in (False, True):
            w = pattern(s, x, 48, m, n, coupled) * 27
            s.text(x + w / 2, 32, t['two' if coupled else 'near'], size=15, bold=True)
            s.text(x + w / 2, 238, f'{m} {"·" if coupled else "+"} {n} = {m * n if coupled else m + n}', size=17, bold=True)
            x += w + (36 if not coupled else 60)
        if n == 2:
            s.line(x - 31, 24, x - 31, 246, PALE, 1.5)
    return s


def work(t, num):
    s, d = Sheet(700, 236), 44
    n = SPLIT[0] // SPLIT[1]
    for k in range(n):
        s.rect(40 + d * (k % 10), 60 + d * (k // 10), d - 4, d - 4, BLUE, INK, 1.2, 3, .4)
    s.rect(580, 60 + d / 2, d - 4, d - 4, ORANGE, INK, 1.2, 3, .6)
    for x, name, count in ((258, 0, SPLIT[0]), (600, 1, SPLIT[1])):
        s.text(x, 36, t['work'][name], size=16, bold=True)
        s.text(x, 180, f'{count:,}'.replace(',', '\u2009'), size=18, bold=True)
        s.text(x, 204, t['times'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 226)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    for i, make in enumerate((hands, blocks, beats, sizes, work, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
