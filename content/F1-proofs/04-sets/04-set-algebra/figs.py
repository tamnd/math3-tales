"""The seven pictures of F1 4.4: twelve cups, a note, a label, and what rings say about both."""
import sys
from math import cos, pi, sin
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from kit import person  # noqa: E402
from sheet import GREY, INK, ORANGE, SAND, Sheet, both  # noqa: E402
from sums import CUPS  # noqa: E402
from things import EDGE, at, block, carton, cup, lens, paper, signs  # noqa: E402

SKY, MARK, FIR = '#6fa8dc', '#8fc1f0', '#1f6b52'

TEXT = {
    'en': dict(
        kinds=['broken and blue: 1', 'broken and white: 2', 'whole and blue: 4', 'whole and white: 5'],
        note=['Not (broken or blue),', 'please.'], away='away: broken or blue', left='left: 5', ask=['Whole?', 'Not blue?'], yes='yes both times: 5',
        label='not broken or not blue', inn='11 cups', stay='1 cup stays', says=['not (A or B)', 'not A and not B', 'not (A and B)', 'not A or not B'],
        steps=['A: the broken cups, 3', 'the blue ones come: 7', 'the blue ones go: 2'],
        road=[('or, and, not', 'the laws of Chapter 1'), ('∪, ∩, complement', 'the signs of 4.3'), ('De Morgan', '"not" turns the word over'), ('Distributive laws', 'eight kinds, eight places'), ('First laws', 'order, brackets, ∅'), ('Not a law', '(A ∪ B) \\ B = A')],
        titles=['Twelve cups in four groups: one broken blue, two broken white, four whole blue, five whole white. Four cups have a gold rim',
                'On the left Alice with seven cups pushed away and five left. On the right Oliver with two questions and the same five cups',
                'A crate with eleven cups under a label, and one broken blue cup beside it',
                'Four pictures of two rings in a rectangle, two for each law of De Morgan. In both pictures of a law the same part is blue',
                'Four pictures of three rings, two for each distributive law. In both pictures of a law the same part is blue',
                'A tray three times: three broken cups, seven cups, two cups',
                'Three words at the bottom, the signs above them, and the laws on top. One false law stands aside']),
    'vi': dict(
        kinds=['vỡ và xanh: 1', 'vỡ và trắng: 2', 'lành và xanh: 4', 'lành và trắng: 5'],
        note=['Xin lấy tách', 'không (vỡ hoặc xanh).'], away='bỏ ra: vỡ hoặc xanh', left='còn lại: 5', ask=['Lành không?', 'Không xanh?'], yes='cả hai lần đáp có: 5',
        label='không vỡ hoặc không xanh', inn='11 cái tách', stay='1 cái ở lại', says=['không (A hoặc B)', 'không A và không B', 'không (A và B)', 'không A hoặc không B'],
        steps=['A: các tách vỡ, 3 cái', 'tách xanh đến: 7 cái', 'tách xanh đi: 2 cái'],
        road=[('hoặc, và, không', 'các luật của Chương 1'), ('∪, ∩, phần bù', 'các dấu của 4.3'), ('De Morgan', '"không" lật chữ ở giữa'), ('Luật phân phối', 'tám loại, tám chỗ'), ('Các luật đầu tiên', 'thứ tự, dấu ngoặc, ∅'), ('Không phải luật', '(A ∪ B) \\ B = A')],
        titles=['Mười hai cái tách chia bốn nhóm: một vỡ xanh, hai vỡ trắng, bốn lành xanh, năm lành trắng. Bốn cái có viền vàng',
                'Bên trái Alice đẩy bảy cái tách ra, còn năm cái. Bên phải Oliver hỏi hai câu và được đúng năm cái ấy',
                'Chiếc thùng dán nhãn có mười một cái tách, bên cạnh là một cái tách xanh bị vỡ',
                'Bốn hình vẽ hai vòng trong hình chữ nhật, mỗi luật De Morgan hai hình. Hai hình của một luật có cùng một phần màu xanh',
                'Bốn hình vẽ ba vòng, mỗi luật phân phối hai hình. Hai hình của một luật có cùng một phần màu xanh',
                'Chiếc khay ba lần: ba cái tách vỡ, bảy cái tách, hai cái tách',
                'Ba chữ ở dưới cùng, các dấu ở trên, trên nữa là các luật. Một luật sai đứng riêng']),
}


def one(s, c, x, y, k=.85):
    """A cup of the list CUPS: broken, blue, with a gold rim."""
    body = cup(SKY if c[1] else '#fff', c[0])
    if c[2] and not c[0]:
        body += '<path d="M-14 -27 H14" stroke="#d99a16" stroke-width="4" fill="none"/>'
    elif c[2]:
        body += '<path d="M4 -27 H14" stroke="#d99a16" stroke-width="4" fill="none"/>'
    s.add(at(x, y, body, k))


def stripes(s, box, inside, way, colour, gap=16):
    """Stripes at 45 degrees in the part of the box where inside(x, y) is true. way = 1 rises, way = -1 falls."""
    x0, y0, w, h = box
    out = []
    for k in range(gap // 2, w + h, gap):
        start = None
        for i in range(2 * w + 1):
            x = x0 + i / 2
            y = y0 + k - i / 2 if way == 1 else y0 + h - k + i / 2
            on = i < 2 * w and y0 < y < y0 + h and inside(x, y)
            if on and start is None:
                start = (x, y)
            elif not on and start is not None:
                out.append(f'M{start[0]:g} {start[1]:g}L{x:g} {y:g}')
                start = None
    s.path(' '.join(out), 'none', colour, 1.4)


def tag(s, x, y, name):
    """The name of a set on a small white disc, so that no stripe goes through the letter."""
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="12" fill="#fff"/>')
    s.text(x, y + 6.5, name, bold=True, size=18)


def draw(lang, t, num):
    groups = [sorted(c for c in CUPS if c[:2] == kind) for kind in ((True, True), (True, False), (False, True), (False, False))]
    bad, good = groups[0] + groups[1] + groups[2], groups[3]

    s = Sheet(700, 290)
    s.rect(20, 196, 660, 12, '#b98a4e', EDGE, 1.5, r=3)
    x = 44
    for group, words in zip(groups, t['kinds'], strict=True):
        w = 44 * len(group)
        for i, c in enumerate(group):
            one(s, c, x + 20 + 44 * i, 194, .92)
        a, b = words.split(': ')
        s.text(x + w / 2, 236, b, size=20, bold=True)
        first, second = a.split(' ', 1)
        s.text(x + w / 2, 258, first, size=14)
        s.text(x + w / 2, 276, second, size=14)
        x += w + 28
    paper(s, 236, 22, 228, t['note'], size=17, step=28)
    s.save('01', lang, t['titles'][0])

    s = Sheet(700, 330)
    s.line(350, 14, 350, 316, GREY, 1, '4 5')
    s.add(person('alice', 52, 190, .82))
    s.rect(100, 20, 226, 130, SAND, GREY, 1.5, r=6)
    s.text(213, 44, t['away'], bold=True)
    for i, c in enumerate(bad):
        one(s, c, 130 + 52 * (i % 4) + 26 * (i // 4), 90 + 48 * (i // 4), .8)
    s.arrow(206, 168, 206, 196, INK, 2)
    s.add(person('oliver', 646, 190, .82, -1))
    for i, words in enumerate(t['ask']):
        s.rect(386, 24 + 62 * i, 190, 44, '#fff', INK, 1.5, r=20)
        s.text(481, 52 + 62 * i, words, bold=True, size=18)
    s.arrow(481, 146, 481, 196, INK, 2)
    for x0, words in ((86, t['left']), (372, t['yes'])):
        s.rect(x0, 206, 244, 66, '#fdf6e3', ORANGE, 2.5, r=6)
        for i, c in enumerate(good):
            one(s, c, x0 + 28 + 46 * i, 254, .85)
        s.text(x0 + 122, 298, words, ORANGE, bold=True)
    s.save('02', lang, t['titles'][1])

    s = Sheet(700, 290)
    carton(s, 60, 60, 420, 200, None)
    row = groups[1] + groups[2] + groups[3]
    for i, c in enumerate(row):
        one(s, c, 98 + 64 * (i % 6) + 32 * (i // 6), 118 + 60 * (i // 6), .95)
    s.rect(120, 204, 300, 42, '#fffdf5', GREY, 1.5, r=3)
    s.text(270, 231, t['label'], bold=True, size=19)
    s.text(270, 30, t['inn'], bold=True, size=18)
    one(s, groups[0][0], 598, 200, 1.7)
    s.line(530, 204, 670, 204, EDGE, 5)
    s.text(600, 240, t['stay'], bold=True, size=18)
    s.save('03', lang, t['titles'][2])

    s = Sheet(700, 470)
    for i, (row, col) in enumerate(((0, 0), (0, 1), (1, 0), (1, 1))):
        x0, y0, r = 14 + 372 * col, 8 + 236 * row, 66
        y, a, b, w, h = y0 + 88, x0 + 108, x0 + 178, 300, 176
        ins = [lambda x, z, c=c: (x - c) ** 2 + (z - y) ** 2 < r * r for c in (a, b)]
        s.rect(x0, y0, w, h, MARK, INK, 2, r=4)
        if row:
            s.path(lens(a, b, y, r), '#fff')
        else:
            for c in (a, b):
                s.add(f'<circle cx="{c}" cy="{y}" r="{r}" fill="#fff"/>')
        box = (x0, y0, w, h)
        if col:
            stripes(s, box, lambda x, z: not ins[0](x, z), 1, ORANGE)
            stripes(s, box, lambda x, z: not ins[1](x, z), -1, FIR)
        elif row:
            stripes(s, box, lambda x, z: ins[0](x, z) and ins[1](x, z), 1, INK)
        else:
            stripes(s, box, lambda x, z: ins[0](x, z) or ins[1](x, z), 1, INK)
        for c, name, u in ((a, 'A', -34), (b, 'B', 34)):
            s.ring(c, y, r, None, INK, 2, '')
            tag(s, c + u, y, name)
        tag(s, x0 + w - 20, y0 + 20, 'U')
        s.text(x0 + w / 2, y0 + h + 24, ('(A ∪ B)ᶜ', 'Aᶜ ∩ Bᶜ', '(A ∩ B)ᶜ', 'Aᶜ ∪ Bᶜ')[i], bold=True, size=18)
        s.text(x0 + w / 2, y0 + h + 44, t['says'][i], size=15)
        if col:
            s.text(350, y + 10, '=', bold=True, size=30)
    signs(s)
    s.save('04', lang, t['titles'][3])

    s = Sheet(700, 530)
    for i, (row, col) in enumerate(((0, 0), (0, 1), (1, 0), (1, 1))):
        x0, y0, r, d, w, h = 14 + 372 * col, 8 + 262 * row, 66, 42, 300, 222
        cx, cy = x0 + w / 2, y0 + 101
        mid = [(cx + d * cos(v), cy - d * sin(v)) for v in (5 * pi / 6, pi / 6, -pi / 2)]
        disc = [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}"' for x, y in mid]
        s.rect(x0, y0, w, h, '#fff', INK, 2, r=4)
        clips = ''.join(f'<clipPath id="k{i}{j}">{disc[j]}/></clipPath>' for j in range(3))
        s.add(f'<defs>{clips}</defs>')
        if row == 0:
            s.add(f'<g clip-path="url(#k{i}0)">{disc[1]} fill="{MARK}"/>{disc[2]} fill="{MARK}"/></g>')
        else:
            s.add(f'{disc[0]} fill="{MARK}"/><g clip-path="url(#k{i}1)">{disc[2]} fill="{MARK}"/></g>')
        ia, ib, ic = (lambda x, z, c=c: (x - c[0]) ** 2 + (z - c[1]) ** 2 < r * r for c in mid)
        one_, two = (
            (ia, lambda x, z: ib(x, z) or ic(x, z)),
            (lambda x, z: ia(x, z) and ib(x, z), lambda x, z: ia(x, z) and ic(x, z)),
            (ia, lambda x, z: ib(x, z) and ic(x, z)),
            (lambda x, z: ia(x, z) or ib(x, z), lambda x, z: ia(x, z) or ic(x, z)),
        )[i]
        stripes(s, (x0, y0, w, h), one_, 1, ORANGE)
        stripes(s, (x0, y0, w, h), two, -1, FIR)
        for (x, y), name, (u, v) in zip(mid, 'ABC', ((-40, -14), (40, -14), (0, 44)), strict=True):
            s.ring(x, y, r, None, INK, 2, '')
            tag(s, x + u, y + v, name)
        s.text(cx, y0 + h + 26, ('A ∩ (B ∪ C)', '(A ∩ B) ∪ (A ∩ C)', 'A ∪ (B ∩ C)', '(A ∪ B) ∩ (A ∪ C)')[i], bold=True, size=18)
        if col:
            s.text(350, cy + 10, '=', bold=True, size=30)
    signs(s)
    s.save('05', lang, t['titles'][4])

    s = Sheet(700, 230)
    both_, red, blue = groups[0], groups[1], groups[2]
    for i, row in enumerate((both_ + red, both_ + red + blue, red)):
        x0 = 14 + 230 * i
        for j, c in enumerate(row):
            one(s, c, x0 + 36 + 46 * (j % 4), 154 - 50 * (j // 4), .85)
        s.path(f'M{x0} 148 L{x0 + 10} 164 H{x0 + 196} L{x0 + 206} 148', 'none', '#8a6a3b', 5)
        s.text(x0 + 103, 200, t['steps'][i], bold=True, size=15)
        if i:
            s.arrow(x0 - 20, 112, x0 + 2, 112, ORANGE, 3)
    s.save('06', lang, t['titles'][5])

    s = Sheet(700, 290)
    q = t['road']
    block(s, 40, 218, 260, *q[0], fill='#dbe8f5')
    block(s, 400, 218, 260, *q[1], fill='#dbe8f5')
    s.arrow(304, 248, 394, 248, INK, 2)
    for i in range(3):
        x0 = 12 + 232 * i
        block(s, x0, 112, 212, *q[2 + i])
        s.arrow(480 + 50 * i, 214, x0 + 116 + 20 * i, 178, INK, 2)
    s.rect(224, 16, 252, 60, '#fff', ORANGE, 2, r=9)
    s.text(350, 42, q[5][0], ORANGE, bold=True)
    s.text(350, 63, q[5][1], ORANGE, size=15)
    s.line(262, 58, 438, 58, ORANGE, 2)
    signs(s)
    s.save('07', lang, t['titles'][6])


if __name__ == '__main__':
    both(draw, TEXT)
