"""The eight pictures of T1 5.4: the book room, the folded strip, page 12, the dice, nine cards in heaps, page 6 with epsilon, the undoing book, the road."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import BOOKMARK, STRIP, TRIPLES, divisors, eps, ident, one, sigma

GREEN = '#2f8462'
WOOD = '#7a4a2b'
REGISTRAR = ('clara', dict(coat='#5b6b7a', hair='#6b5a4a'))
TEXT = {
    'en': dict(
        twelve='each pair makes 12', nine='each pair makes 9', self='the 3 is its own partner', fold='fold',
        first='page d of', second='page 12/d of', times='product', second6='page 6/d of', first6='page d of',
        seven='each pair makes 7', dice='two dice, sum 7', ab='same a · b', bc='same b · c', nine_cards='9 cards', row='page n', must='must be',
        road=[('The folded strip', 'd and n/d are partners'), ('Multiply, then add', 'f ∗ g'), ('Books of books', 'τ, σ and id'), ('Order, brackets', 'both are free'), ('ε and the way back', 'if f(1) is not 0'), ('Prime powers', 'they are enough')],
        titles=['Shelves of books, and the registrar with a large key on a cushion', 'The strip of 12 and the strip of 9, folded in the middle', 'Page 12 of the mixture of id and 1', 'The strip 1 to 6 folded, and the six throws of two dice with the sum 7',
                'The nine triples with product 6, in two kinds of heaps', 'Page 6 of the mixture of sigma and epsilon', 'The rows 1 to 6 of the undoing book', 'The steps of the tale']),
    'vi': dict(
        twelve='mỗi cặp có tích 12', nine='mỗi cặp có tích 9', self='3 cặp với chính mình', fold='nếp gập',
        first='trang d của', second='trang 12/d của', times='tích', second6='trang 6/d của', first6='trang d của',
        seven='mỗi cặp có tổng 7', dice='hai xúc xắc, tổng 7', ab='cùng a · b', bc='cùng b · c', nine_cards='9 thẻ', row='trang n', must='phải bằng',
        road=[('Băng giấy gập đôi', 'd bắt cặp với n/d'), ('Nhân rồi cộng', 'f ∗ g'), ('Sổ làm từ sổ', 'τ, σ và id'), ('Đổi chỗ, đặt ngoặc', 'thế nào cũng được'), ('ε và đường về', 'nếu f(1) khác 0'), ('Lũy thừa nguyên tố', 'chỉ cần thử ở đó')],
        titles=['Những giá sách, và bà trưởng phòng bưng chiếc chìa khóa lớn trên gối', 'Băng giấy của 12 và băng giấy của 9, gập đôi ở giữa', 'Trang 12 khi trộn id với 1', 'Băng giấy từ 1 đến 6 gập đôi, và sáu cách gieo hai con xúc xắc được tổng 7',
                'Chín bộ ba số có tích bằng 6, xếp chồng theo hai kiểu', 'Trang 6 khi trộn sigma với epsilon', 'Các hàng từ 1 đến 6 của quyển sổ gỡ', 'Các chặng của câu chuyện']),
}


def shelf(t, num):
    s = Sheet(700, 290)
    s.rect(14, 14, 470, 256, '#f3e8d2', WOOD, 5)
    s.rect(14, 134, 470, 8, WOOD)
    rows = [[('ω', 34, GREY), ('φ', 46, GREEN), ('id', 32, BLUE), ('σ', 92, ORANGE), ('1', 32, BLUE), ('τ', 44, GREEN), ('Ω', 38, GREY)],
            [('μ', 40, GREEN), ('λ', 42, GREEN), ('Λ', 58, GREY), ('ε', 26, BLUE)]]
    for (y, x0), row in zip(((134, 48), (267, 48)), rows, strict=True):
        x = x0
        for name, w, c in row:
            h = 98 if w > 80 else 86
            s.rect(x, y - h, w, h, c, INK, 1.4, r=3)
            s.rect(x + 3, y - h + 12, w - 6, 5, '#fff', opacity=.55)
            s.text(x + w / 2, y - 34, name, '#fff', size=22, bold=True)
            x += w + 6
    for i in range(3):
        s.rect(270 + 3 * i, 248 - 17 * i, 100, 15, [ORANGE, GREEN, BLUE][i], INK, 1.2, r=3, opacity=.6)
    s.add('<path d="M424 252h28l-4 14h-20z" fill="#9cb7d4" stroke="#2b2b2b"/><path d="M438 252v-22" stroke="#7a4a2b" stroke-width="3"/>')
    s.add(kit.person(REGISTRAR, 640, 272, 1.18, -1, 12))
    s.add('<g transform="translate(556 196)"><path d="M-30 0q30 -14 60 0q-4 12 -60 0z" fill="#b4576a" stroke="#2b2b2b" stroke-width="1.2"/><g fill="none" stroke="#a8842a" stroke-width="6"><circle cx="-34" cy="-14" r="11"/><path d="M-23 -14h66M30 -14v13M41 -14v13"/></g></g>')
    return s


def fold(s, x0, y, nums, note, second, t, a=54):
    """The flat strip at the top, and the folded one below with the partners on each other."""
    n = len(nums)
    for i, d in enumerate(nums):
        front = i < n / 2
        s.cell(x0 + a * i, y, a - 3, 44, d, BLUE if front and not (n % 2 and i == n // 2) else ORANGE, .28 if front else .32, bold=True)
    mid = x0 + a * n / 2 - 1.5
    for a1, a2 in (((-12, 8), (36, 56)) if n % 2 else ((-12, 56),)):  # at the strip of 9 the fold must not cross the digit
        s.line(mid, y + a1, mid, y + a2, INK, 2, '5 4')
    s.text(mid, y - 18, t['fold'], size=14)
    half = [(nums[i], nums[-1 - i]) for i in range(n // 2)]
    if n % 2:
        half.append((nums[n // 2], nums[n // 2]))
    y2 = y + 104
    left = mid - a * len(half) / 2
    s.arrow(mid, y + 62, mid, y2 - 6, GREY, 2)
    for i, (d, e) in enumerate(half):
        same = d == e
        s.cell(left + a * i, y2, a - 3, 40, d, BLUE if not same else ORANGE, .28, bold=True)
        if not same:
            s.cell(left + a * i, y2 + 42, a - 3, 40, e, ORANGE, .32, bold=True)
    s.text(mid, y2 + 106, note, bold=True)
    if second:
        s.text(mid, y2 + 128, second, size=15)


def strip(t, num):
    s = Sheet(700, 290)
    fold(s, 40, 44, STRIP, t['twelve'], '', t)
    s.line(410, 20, 410, 270, PALE, 2)
    fold(s, 470, 44, divisors(9), t['nine'], t['self'], t)
    return s


def page(t, n, f, g, names, first, second, off=False):
    s = Sheet(700, 246)
    ds = divisors(n)
    a, x0 = 64, 196 if len(ds) > 4 else 240
    for i, d in enumerate(ds):
        dead = off and g[n // d] == 0
        x = x0 + a * i
        s.text(x + a / 2, 28, f'd = {d}', GREY if dead else INK, bold=True, size=15)
        s.cell(x + 3, 42, a - 6, 42, f[d], GREY if dead else BLUE, .12 if dead else .26)
        s.text(x + a / 2, 103, '·', size=20, bold=True)
        s.cell(x + 3, 112, a - 6, 42, g[n // d], GREY if dead else ORANGE, .12 if dead else .3)
        s.text(x + a / 2, 174, '=', size=17, bold=True)
        s.cell(x + 3, 184, a - 6, 42, f[d] * g[n // d], GREY if dead else GREEN, .12 if dead else .26, bold=not dead)
        if i:
            s.text(x, 211, '+', bold=True)
    s.text(x0 - 14, 69, f'{first} {names[0]}', BLUE, 'end', bold=True)
    s.text(x0 - 14, 139, f'{second} {names[1]}', '#a85a00', 'end', bold=True)
    s.text(x0 - 14, 211, t['times'], GREEN, 'end', bold=True)
    end = x0 + a * len(ds)
    s.text(end + 14, 211, '=', size=18, bold=True)
    s.text(end + 48, 213, sum(f[d] * g[n // d] for d in ds), GREEN, size=24, bold=True)
    return s


def dice(t, num):
    s = Sheet(700, 270)
    fold(s, 24, 44, [1, 2, 3, 4, 5, 6], t['seven'], '', t, 50)
    s.line(372, 20, 372, 250, PALE, 2)
    s.text(536, 32, t['dice'], bold=True)
    pips = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, 1), (-1, 1), (1, -1)], 5: [(-1, -1), (1, 1), (-1, 1), (1, -1), (0, 0)], 6: [(-1, -1), (1, 1), (-1, 1), (1, -1), (-1, 0), (1, 0)]}
    for i in range(6):
        x, y = 402 + 98 * (i % 3), 66 + 92 * (i // 3)
        for k, v in enumerate((i + 1, 6 - i)):
            s.rect(x + 40 * k, y, 36, 36, [BLUE, ORANGE][k], INK, 1.3, r=6, opacity=.3)
            for dx, dy in pips[v]:
                s.dot(x + 40 * k + 18 + 10 * dx, y + 18 + 10 * dy, INK, 3.4)
        s.text(x + 38, y + 58, f'{i + 1} + {6 - i}')
    return s


def heaps(t, num):
    s = Sheet(700, 316)
    for x0, title, key, c in ((14, 'ab', lambda a, b, c: a * b, BLUE), (366, 'bc', lambda a, b, c: b * c, ORANGE)):
        s.text(x0 + 160, 24, t[title], bold=True)
        for j, d in enumerate((1, 2, 3, 6)):
            x = x0 + 80 * j
            heap = [tr for tr in TRIPLES if key(*tr) == d]
            s.rect(x, 78, 76, 188, c, None, opacity=.09, r=6)
            s.text(x + 38, 56, f"{'a' if title == 'ab' else 'b'} · {'b' if title == 'ab' else 'c'} = {d}", '#1f4f8f' if title == 'ab' else '#a85a00', bold=True, size=15)
            for i, (p, q, r) in enumerate(heap):
                y = 86 + 44 * i
                s.rect(x + 5, y, 66, 36, '#fff', INK, 1.3, r=4)
                s.text(x + 38, y + 24, f'{p} · {q} · {r}', size=15)
        s.text(x0 + 160, 298, t['nine_cards'] + ': 1 + 2 + 2 + 4', bold=True)
    s.line(350, 14, 350, 300, PALE, 2)
    return s


def undoing(t, num):
    s = Sheet(700, 340)
    a, h, x0, y0 = 68, 42, 130, 56
    s.text(x0 - 22, 38, t['row'], at='end', bold=True)
    for d in range(1, 7):
        s.text(x0 + a * (d - .5), 38, f'd = {d}', bold=True, size=15)
    s.text(x0 + a * 6 + 70, 38, t['must'], bold=True)
    for n in range(1, 7):
        y = y0 + 46 * (n - 1)
        s.text(x0 - 22, y + 27, n, at='end', bold=True)
        for d in range(1, 7):
            x = x0 + a * (d - 1)
            if n % d:
                s.dot(x + a / 2, y + h / 2, PALE, 3)
            else:
                new = d == n
                s.cell(x + 3, y, a - 6, h, num(BOOKMARK[d - 1]), ORANGE if new else BLUE, .45 if new else .2, bold=new)
                if new:
                    s.rect(x + 3, y, a - 6, h, 'none', INK, 2, r=3)
        s.text(x0 + a * 6 + 26, y + 27, '=', bold=True, size=18)
        s.text(x0 + a * 6 + 70, y + 27, eps[n], bold=True, size=18)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (shelf, strip, lambda t, num: page(t, 12, ident, one, ('id', '1'), t['first'], t['second']), dice, heaps,
                lambda t, num: page(t, 6, sigma, eps, ('σ', 'ε'), t['first6'], t['second6'], True), undoing, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
