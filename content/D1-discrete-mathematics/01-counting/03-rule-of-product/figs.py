"""The eight pictures of D1 1.3: coats, hats and boots, and the lock with three wheels."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import BOOTS, COATS, HATS

RED, GREEN, STONE, BLACK, STRAW, WOOD = '#b8372e', '#4d7c5a', '#8b9096', '#2b2a2e', '#d9b25a', '#8a6a48'
COLOURS = (RED, GREEN, STONE)
TEXT = {
    'en': dict(
        coats=['red', 'green', 'grey'], hats=['top hat', 'straw hat', 'cap', 'rain hat'], boots=['short', 'long'], add='3 + 4 + 4 = 11',
        step=['3 coats', '4 hats each', '2 pairs each', '24 tips'], choices=['9 choices', '9 choices', '8 choices'],
        ends=['the lock ends in 27', 'the lock ends in 07'], left=['7 digits are left', '8 digits are left'],
        parts=['648: three different digits', '252: a digit comes twice', 'or three times'], all='900 numbers from 100 to 999',
        road=[('What is a way?', 'a coat with a hat'), ('Step by step', 'how many choices?'), ('Always the same?', 'then multiply'),
              ('Not the same?', 'add the rows'), ('Special wish?', 'ask it first')],
        titles=['Three coats on pegs, a red one with a hood, a green one and a long grey one, and four different hats on a shelf',
                'A table with three rows for the coats and four columns for the hats. Each of its twelve boxes shows a coat and a hat',
                'A tree that divides into three branches, each of them into four and each of these into two',
                'The table with twelve boxes. The box of the red coat and the top hat is crossed out',
                'Three wheels with the digits 0 to 9. On the first one 0 is crossed out, on the second one 2, on the third one 2 and 7',
                'Two rows with the digits 0 to 9 for the first wheel. In the upper one 0, 2 and 7 are crossed out, in the lower one 0 and 7',
                'A bar for 900 numbers in two parts, 648 and 252',
                'Five steps: say what a way is, count the choices step by step, multiply if they stay the same, add if not, begin with the special wish']),
    'vi': dict(
        coats=['đỏ', 'xanh', 'xám'], hats=['mũ chóp cao', 'mũ rơm', 'mũ lưỡi trai', 'mũ đi mưa'], boots=['thấp cổ', 'cao cổ'], add='3 + 4 + 4 = 11',
        step=['3 áo', 'mỗi áo 4 mũ', 'mỗi mũ 2 đôi ủng', '24 đầu cành'], choices=['9 cách', '9 cách', '8 cách'],
        ends=['số trên khóa kết thúc bằng 27', 'số trên khóa kết thúc bằng 07'], left=['còn 7 chữ số', 'còn 8 chữ số'],
        parts=['648 số: ba chữ số khác nhau', '252 số: một chữ số', 'có mặt 2 hoặc 3 lần'], all='900 số từ 100 đến 999',
        road=[('Một cách là gì?', 'một áo đi cùng một mũ'), ('Đi từng bước', 'mỗi bước mấy cách?'), ('Luôn như nhau?', 'thì nhân'),
              ('Không như nhau?', 'cộng từng hàng'), ('Chỗ nào khó tính?', 'hỏi trước chỗ ấy')],
        titles=['Ba chiếc áo trên mắc, áo đỏ có trùm đầu, áo xanh, áo xám dài, và bốn chiếc mũ khác nhau trên giá',
                'Bảng có ba hàng cho áo và bốn cột cho mũ. Mỗi ô trong mười hai ô vẽ một áo và một mũ',
                'Một cái cây chia ba nhánh, mỗi nhánh chia bốn, mỗi cành lại chia hai',
                'Bảng mười hai ô. Ô của áo đỏ và mũ chóp cao bị gạch đi',
                'Ba vòng số từ 0 đến 9. Vòng đầu gạch 0, vòng hai gạch 2, vòng ba gạch 2 và 7',
                'Hai hàng chữ số từ 0 đến 9 của vòng đầu. Hàng trên gạch 0, 2 và 7, hàng dưới gạch 0 và 7',
                'Một thanh biểu diễn 900 số chia thành hai phần, 648 và 252',
                'Năm bước: nói rõ một cách là gì, đếm từng bước, nhân nếu luôn như nhau, cộng nếu không, hỏi trước chỗ khó tính']),
}


def coat(s, x, y, k, z=1.0):
    """A coat that hangs from the point (x, y). Coat 0 has a hood, and coat 2 is long."""
    c, h = COLOURS[k], (92, 92, 128)[k] * z
    p = [(-12, 12), (-34, 26), (-44, 74), (-30, 78), (-24, 44)]
    left = ' L'.join(f'{x + a * z:.1f} {y + b * z:.1f}' for a, b in p)
    right = ' L'.join(f'{x - a * z:.1f} {y + b * z:.1f}' for a, b in reversed(p))
    s.path(f'M{left} L{x - 28 * z:.1f} {y + h:.1f} L{x + 28 * z:.1f} {y + h:.1f} L{right} Z', fill=c, stroke=INK, width=1.6)
    if k == 0:
        s.path(f'M{x - 15 * z:.1f} {y + 16 * z:.1f} C{x - 24 * z:.1f} {y - 16 * z:.1f} {x + 24 * z:.1f} {y - 16 * z:.1f} {x + 15 * z:.1f} {y + 16 * z:.1f} Z', fill='#8f2820', stroke=INK, width=1.6)
    s.line(x, y + 18 * z, x, y + h, INK, 1.3)
    for i in (1, 2, 3):
        s.dot(x + 6 * z, y + 16 * z + i * 18 * z, '#fff', 2.4 * z)
    if k == 1:
        for d in (-22, 10):
            s.rect(x + d * z, y + 60 * z, 13 * z, 14 * z, stroke=INK, width=1.3)


def hat(s, x, y, k, z=1.0):
    """One of the four hats. Its brim is at the height y."""
    if k == 0:
        s.rect(x - 17 * z, y - 46 * z, 34 * z, 44 * z, BLACK, r=2)
        s.rect(x - 17 * z, y - 14 * z, 34 * z, 6 * z, STONE)
        s.line(x - 28 * z, y, x + 28 * z, y, BLACK, 5 * z)
    elif k == 1:
        s.path(f'M{x - 18 * z} {y}V{y - 14 * z}Q{x} {y - 28 * z} {x + 18 * z} {y - 14 * z}V{y}Z', fill=STRAW, stroke=INK, width=1.4)
        s.rect(x - 18 * z, y - 9 * z, 36 * z, 6 * z, RED)
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="{34 * z}" ry="{5 * z}" fill="{STRAW}" stroke="{INK}" stroke-width="1.4"/>')
    elif k == 2:
        s.path(f'M{x - 20 * z} {y}C{x - 24 * z} {y - 26 * z} {x + 16 * z} {y - 28 * z} {x + 18 * z} {y}Z', fill=BLUE, stroke=INK, width=1.4)
        s.path(f'M{x + 6 * z} {y - 3 * z}Q{x + 28 * z} {y - 8 * z} {x + 36 * z} {y + 3 * z}Q{x + 20 * z} {y + 2 * z} {x + 4 * z} {y}Z', fill=BLACK)
    else:
        s.path(f'M{x - 34 * z} {y + 4 * z}Q{x - 18 * z} {y - 6 * z} {x - 17 * z} {y - 14 * z}Q{x} {y - 34 * z} {x + 17 * z} {y - 14 * z}Q{x + 18 * z} {y - 6 * z} {x + 34 * z} {y + 4 * z}Z', fill='#8f9a3c', stroke=INK, width=1.6)


def pegs(t):
    s = Sheet(700, 290)
    s.rect(30, 70, 640, 9, WOOD, r=2)
    s.rect(30, 116, 640, 9, WOOD, r=2)
    for i in range(HATS):
        x = 110 + i * 160
        hat(s, x, 66, i)
        s.text(x, 100, t['hats'][i], size=15)
    for i in range(COATS):
        x = 150 + i * 200
        s.line(x, 118, x, 136, INK, 3)
        coat(s, x, 138, i)
        s.text(x + 54, 180, t['coats'][i], at='start', bold=True)
    return s


def table(t, crossed):
    w, h, x0, y0 = 128, 84, 130, 46
    s = Sheet(700, y0 + 3 * h + (46 if crossed else 20))
    for j in range(HATS):
        s.text(x0 + (j + .5) * w, 32, t['hats'][j], size=15, bold=True)
    for i in range(COATS):
        s.text(x0 - 16, y0 + (i + .5) * h + 6, t['coats'][i], at='end', bold=True)
        for j in range(HATS):
            x, y = x0 + j * w, y0 + i * h
            out = crossed and i == 0 and j == 0
            s.rect(x + 3, y + 3, w - 6, h - 6, SAND if not out else '#fff', GREY, 1.4, r=5)
            coat(s, x + 40, y + 10, i, .52)
            hat(s, x + 92, y + 54, j, .7)
            if out:
                s.line(x + 10, y + 10, x + w - 10, y + h - 10, ORANGE, 5)
                s.line(x + w - 10, y + 10, x + 10, y + h - 10, ORANGE, 5)
        if crossed:
            s.text(x0 + 4 * w + 14, y0 + (i + .5) * h + 6, str((3, 4, 4)[i]), at='start', bold=True, size=20, colour=ORANGE if i == 0 else INK)
    if crossed:
        s.text(x0 + 2 * w, y0 + 3 * h + 32, t['add'], bold=True, size=18)
    return s


def tree(t):
    s = Sheet(700, 330)
    n = COATS * HATS * BOOTS
    tip = [150 + i * 530 / (n - 1) for i in range(n)]
    root = (sum(tip) / n, 40)
    for i in range(COATS):
        a = tip[i * 8:i * 8 + 8]
        x1 = sum(a) / 8
        s.line(*root, x1, 110, COLOURS[i], 6)
        for j in range(HATS):
            b = a[2 * j:2 * j + 2]
            x2 = sum(b) / 2
            s.line(x1, 110, x2, 200, COLOURS[i], 3.5)
            for x in b:
                s.line(x2, 200, x, 284, COLOURS[i], 2)
                s.dot(x, 284, INK, 4)
            s.dot(x2, 200, COLOURS[i], 5)
        s.dot(x1, 110, COLOURS[i], 8)
        s.text(x1 + (18 if i else -18), 104, t['coats'][i], at='start' if i else 'end', size=15)
    s.dot(*root, INK, 8)
    for y, words in zip((80, 164, 250, 312), t['step'], strict=True):
        s.text(14, y, words, at='start', size=15, bold=True)
    return s


def digit(s, x, y, n, out, w=34):
    s.rect(x, y, w, 30, '#fff' if out else BLUE, r=4, opacity=1 if out else .15)
    s.rect(x, y, w, 30, stroke=ORANGE if out else BLUE, width=1.6, r=4)
    s.text(x + w / 2, y + 21, str(n), colour=GREY if out else INK, bold=not out)
    if out:
        s.line(x + 5, y + 25, x + w - 5, y + 5, ORANGE, 3)


def wheels(t):
    s = Sheet(700, 190)
    for k, (out, now) in enumerate((((0,), 2), ((2,), 7), ((2, 7), None))):
        x0 = 24 + k * 226
        for n in range(10):
            digit(s, x0 + n % 5 * 40, 24 + n // 5 * 38, n, n in out)
            if n == now:
                s.rect(x0 + n % 5 * 40 - 3, 21 + n // 5 * 38, 40, 36, stroke=INK, width=3, r=6)
        s.text(x0 + 97, 130, t['choices'][k], bold=True)
        s.text(x0 + 97, 162, str(now) if now is not None else '?', bold=True, size=24)
    return s


def backwards(t):
    s = Sheet(700, 200)
    for k, out in enumerate(((0, 2, 7), (0, 7))):
        y = 44 + k * 90
        s.text(30, y - 12, t['ends'][k], at='start', bold=True)
        for n in range(10):
            digit(s, 30 + n * 46, y, n, n in out, 38)
        s.text(504, y + 21, t['left'][k], at='start', bold=True)
    return s


def rest(t):
    s, k = Sheet(700, 160), 640 / 900
    s.text(350, 34, t['all'], bold=True)
    s.rect(30, 50, 648 * k, 44, BLUE, INK, 1.5, opacity=.25)
    s.rect(30 + 648 * k, 50, 252 * k, 44, ORANGE, INK, 1.5, opacity=.4)
    s.text(30 + 324 * k, 122, t['parts'][0], bold=True)
    s.text(30 + 774 * k, 122, t['parts'][1], bold=True)
    s.text(30 + 774 * k, 143, t['parts'][2], bold=True)
    return s


def draw(lang, t, num):
    pictures = [pegs(t), table(t, False), tree(t), table(t, True), wheels(t), backwards(t), rest(t)]
    road = Sheet(700, 220)
    road.road(t['road'])
    for i, s in enumerate([*pictures, road]):
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
