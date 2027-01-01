"""The seven pictures of D11 3.6, drawn from the rows and the moves in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ROWS, RUN4, RUN5, RUN6, block_at, blocks, count, move

GOLD, RIM, TIN = '#e8b64c', '#8f6a17', '#cfd3d6'
TEXT = {
    'en': dict(
        G='G', S='S', pull='one pull', drawer='drawer', n='blocks', kinds=['first block', 'in the middle', 'in the middle', 'last, odd number', 'last, even number'], need='four such blocks need 8 places', have='there are only 6 coins',
        finger='finger on coin', pulls='pulls', number='number of blocks', open='2 blocks: the drawer is open', all4='4 blocks each time',
        road=[('Count the blocks', 'never more'), ('Look at each move', 'first, middle, last'), ('Where can it rest?', 'last, even number'), ('Let it rest for ever', 'each block comes last'), ('Count the coins', 'there are too few')],
        titles=['A machine with the row S G S G G S; the two gold coins under the finger go to the left end', 'Five pairs of rows: the framed block goes to the left end, and the number of blocks before and after',
                'The twenty rows on five floors with 6, 5, 4, 3 and 2 blocks; every arrow leads down', 'Four boxes with two places each, and only six coins, so that two places are empty',
                'Four rows in a ring: GGSGSS, SSGGSG, GSSGGS, SGSSGG', 'Three lines: 6, 5, 4, 2, then 4, 4, 4, 2, and then 4 for ever',
                'Five steps: count the blocks, look at each move, where can it rest, let it rest for ever, count the coins']),
    'vi': dict(
        G='V', S='B', pull='một lần kéo', drawer='ngăn kéo', n='khối', kinds=['khối đầu', 'khối ở giữa', 'khối ở giữa', 'cuối, số khối lẻ', 'cuối, số khối chẵn'], need='bốn khối như thế cần 8 chỗ', have='mà chỉ có 6 đồng xu',
        finger='ngón tay ở đồng thứ', pulls='lần kéo', number='số khối', open='2 khối: ngăn kéo mở', all4='lúc nào cũng 4 khối',
        road=[('Đếm số khối', 'không bao giờ tăng'), ('Xét từng nước đi', 'đầu, giữa, cuối'), ('Đứng yên ở đâu?', 'cuối, số khối chẵn'), ('Cho đứng yên mãi', 'khối nào cũng tới cuối'), ('Đếm đồng xu', 'không đủ')],
        titles=['Chiếc máy với hàng xu B V B V V B; hai đồng vàng dưới ngón tay sắt chuyển sang đầu bên trái', 'Năm cặp hàng xu: khối đóng khung chuyển sang đầu bên trái, kèm số khối trước và sau',
                'Hai mươi hàng xu trên năm tầng có 6, 5, 4, 3 và 2 khối; mũi tên nào cũng đi xuống', 'Bốn ô, mỗi ô hai chỗ, mà chỉ có sáu đồng xu, nên hai chỗ bỏ trống',
                'Bốn hàng xu thành vòng: VVBVBB, BBVVBV, VBBVVB, BVBBVV', 'Ba đường: 6, 5, 4, 2, rồi 4, 4, 4, 2, rồi 4 mãi mãi',
                'Năm bước: đếm số khối, xét từng nước đi, đứng yên ở đâu, cho đứng yên mãi, đếm đồng xu']),
}


def coin(s, t, x, y, kind, r=16):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{GOLD if kind == "G" else TIN}" stroke="{RIM if kind == "G" else GREY}" stroke-width="{1.8 if r > 8 else 1}"/>')
    if r > 9:
        s.text(x, y + (6 if r > 12 else 5), t[kind], INK, size=17 if r > 12 else 14, bold=kind == 'G')


def line_of(s, t, x, y, word, r=16, gap=36, finger=None, frame=None):
    """(x, y) is the middle of the first coin. finger is a place, frame is the index of a block."""
    if frame is not None:
        b = blocks(word)
        a = sum(map(len, b[:frame]))
        s.rect(x + a * gap - r - 5, y - r - 5, (len(b[frame]) - 1) * gap + 2 * r + 10, 2 * r + 10, SAND, ORANGE, 2.6, r=r + 4)
    for i, c in enumerate(word):
        coin(s, t, x + i * gap, y, c, r)
    if finger:
        pointer(s, x + (finger - 1) * gap, y - r - 9, r)


def pointer(s, x, y, r=16):
    w = max(6, r * .5)
    s.poly([(x - w, y - 2 * w), (x + w, y - 2 * w), (x, y)], fill=BLUE)


def machine(t, num):
    s = Sheet(700, 250)
    word = 'SGSGGS'
    for x0, w, fr in ((20, word, block_at(word, 4)), (400, move(word, 4), 0)):
        s.rect(x0, 16, 280, 218, PALE, GREY, 2, r=14)
        s.rect(x0 + 14, 34, 252, 112, '#fff', GREY, 1.5, r=8)
        s.rect(x0 + 20, 124, 240, 9, RIM, None, r=3, opacity=.7)
        line_of(s, t, x0 + 40, 100, w, 17, 40, None, fr)
        pointer(s, x0 + 40 + 3 * 40, 68, 22)
        s.rect(x0 + 60, 164, 160, 46, '#fff', GREY, 2, r=6)
        s.text(x0 + 140, 192, t['drawer'])
    s.arrow(312, 90, 388, 90, INK, 3)
    s.text(350, 72, t['pull'], size=14, bold=True)
    return s


def kinds(t, num):
    s = Sheet(700, 372)
    s.text(655, 24, t['n'], size=15)
    cases = [('GGSGSS', 0), ('SGSGGS', 3), ('GGSGSS', 2), ('GSGSSG', 4), ('GSGGSS', 3)]
    for n, (word, i) in enumerate(cases):
        y, b = 60 + n * 66, blocks(word)
        new = b[i] + ''.join(b[:i] + b[i + 1:])
        s.text(14, y + 5, t['kinds'][n], at='start', size=15, bold=True)
        line_of(s, t, 180, y, word, 14, 32, None, i)
        s.arrow(366, y, 406, y, INK, 2.5)
        line_of(s, t, 434, y, new, 14, 32)
        s.text(655, y + 6, f'{count(word)} → {count(new)}', bold=True, size=17)
    return s


def floors(t, num):
    s = Sheet(700, 430)
    u, h, mid = 12.8, 21, 362    # a coin is drawn as a small tile with its letter
    left = {6: (['GSGSGS'], [291]), 5: (['SGSGGS', 'GSSGSG'], [291, 42]), 4: (['GGSGSS', 'GSGGSS', 'GSSGGS', 'GGSSGS'], [292, 208.5, 125, 41.5]),
            3: (['SGGGSS', 'SSGGGS'], [291, 42]), 2: (['GGGSSS'], [170])}
    at = {}
    for c, (words, far) in left.items():
        y = 36 + (6 - c) * 88
        s.rect(25, y - 19, 674, 38, PALE, None, r=8, opacity=.7)
        s.text(12, y + 6, c, bold=True, size=18)
        for w, d in zip(words, far, strict=False):
            # the right half is the left half with gold and silver exchanged
            at[w], at[w.translate(str.maketrans('GS', 'SG'))] = (mid - d, y), (mid + d, y)
    assert sorted(at) == sorted(ROWS)
    for w, (x, y) in at.items():
        if count(w) > 2:
            x2, y2 = at[move(w, 4)]
            s.arrow(x, y + 11, x2 + (x - x2) * .06, y2 - 13, BLUE, 1.9, head=8)
    for w, (x, y) in at.items():
        for i, c in enumerate(w):
            s.rect(x + (i - 3) * u, y - h / 2, u, h, GOLD if c == 'G' else TIN, '#fff', .8)
            s.text(x + (i - 2.5) * u, y + 4.6, t[c], size=13, bold=c == 'G')
        s.rect(x - 3 * u, y - h / 2, 6 * u, h, 'none', INK, 1.2, r=3)
    s.text(18, 424, t['n'], at='start', size=14)
    (x1, y1), (x2, _) = at['GGGSSS'], at['SSSGGG']
    s.arrow(x1 + 42, y1 - 5, x2 - 42, y1 - 5, ORANGE, 2.2, head=9)
    s.arrow(x2 - 42, y1 + 7, x1 + 42, y1 + 7, ORANGE, 2.2, head=9)
    return s


def places(t, num):
    s = Sheet(700, 190)
    for n, kind in enumerate('GSGS'):
        x = 96 + n * 148
        s.rect(x - 32, 62, 128, 64, SAND, ORANGE, 2.4, r=22)
        for j in range(2):
            full = n < 2 or j == 0
            if full:
                coin(s, t, x + 2 + j * 60, 94, kind, 22)
            else:
                s.ring(x + 2 + j * 60, 94, 22)
    s.text(350, 36, t['need'], bold=True)
    s.text(350, 164, t['have'], bold=True)
    assert 'GSGS'.count('G') * 2 == 4 > 3
    return s


def circle(t, num):
    s = Sheet(700, 300)
    spots = [(70, 66), (450, 66), (450, 238), (70, 238)]
    for (x, y), w in zip(spots, RUN6, strict=False):
        assert count(w) == 4
        line_of(s, t, x, y, w, 15, 35, 6, 3)
    s.arrow(288, 66, 418, 66, INK, 2.8)
    s.arrow(540, 100, 540, 184, INK, 2.8)
    s.arrow(418, 238, 288, 238, INK, 2.8)
    s.arrow(158, 204, 158, 104, INK, 2.8)
    s.text(350, 158, t['all4'], bold=True)
    return s


def curves(t, num):
    s = Sheet(700, 250)
    runs = [(4, RUN4[:4]), (5, RUN5[:4]), (6, RUN6)]
    for n, (k, rows) in enumerate(runs):
        x0, u, y0, v = 52 + n * 226, 36, 196, 24
        s.text(x0 + 84, 24, f"{t['finger']} {k}", bold=True, size=15)
        for c in (2, 4, 6):
            s.line(x0, y0 - (c - 1) * v, x0 + 168, y0 - (c - 1) * v, PALE, 1.5)
            s.text(x0 - 10, y0 - (c - 1) * v + 5, c, at='end', size=15)
        pts = [(x0 + 10 + i * u, y0 - (count(w) - 1) * v) for i, w in enumerate(rows)]
        s.curve(pts, colour=BLUE, width=3)
        for p in pts:
            s.dot(*p, ORANGE, 5.5)
        if k == 6:
            s.line(pts[-1][0] + 4, pts[-1][1], pts[-1][0] + 24, pts[-1][1], BLUE, 3, '4 4')
        for i in range(5):
            s.text(x0 + 10 + i * u, y0 + 20, i, size=14)
    s.text(350, 240, t['pulls'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, f in enumerate([machine, kinds, floors, places, circle, curves, road]):
        f(t, num).save(f'{n + 1:02}', lang, t['titles'][n])


assert all(count(move(w, 4)) < count(w) for w in ROWS if count(w) > 2)
both(draw, TEXT)
