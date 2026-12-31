"""The seven pictures of F1 4.4: twelve cups, a note, a label, and what rings say about both."""
import sys
from math import cos, pi, sin
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from kit import person  # noqa: E402
from sheet import GREY, INK, ORANGE, SAND, Sheet, both  # noqa: E402
from sums import CUPS  # noqa: E402
from things import EDGE, at, block, carton, cup, lens, paper  # noqa: E402

SKY, MARK = '#6fa8dc', '#9fc3e6'

TEXT = {
    'en': dict(
        kinds=['broken and blue: 1', 'broken and white: 2', 'whole and blue: 4', 'whole and white: 5'],
        note=['Not (broken or blue),', 'please.'], away='away: broken or blue', left='left: 5', ask=['Whole?', 'Not blue?'], yes='yes both times: 5',
        label='not broken or not blue', inn='11 cups', stay='1 cup stays', says=['not (A or B)', 'not (A and B)'],
        steps=['A: the broken cups, 3', 'the blue ones come: 7', 'the blue ones go: 2'],
        road=[('or, and, not', 'the laws of Chapter 1'), ('∪, ∩, complement', 'the signs of 4.3'), ('De Morgan', '"not" turns the word over'), ('Distributive laws', 'eight kinds, eight places'), ('First laws', 'order, brackets, ∅'), ('Not a law', '(A ∪ B) \\ B = A')],
        titles=['Twelve cups in four groups: one broken blue, two broken white, four whole blue, five whole white. Four cups have a gold rim',
                'On the left Alice with seven cups pushed away and five left. On the right Oliver with two questions and the same five cups',
                'A crate with eleven cups under a label, and one broken blue cup beside it',
                'Two pictures of two rings in a rectangle. On the left all outside the rings is coloured, on the right all but the common part',
                'Two pictures of three rings. On the left the part of A that is in B or C, on the right all of A and the common part of B and C',
                'A tray three times: three broken cups, seven cups, two cups',
                'Three words at the bottom, the signs above them, and the laws on top. One false law stands aside']),
    'vi': dict(
        kinds=['vỡ và xanh: 1', 'vỡ và trắng: 2', 'lành và xanh: 4', 'lành và trắng: 5'],
        note=['Xin lấy tách', 'không (vỡ hoặc xanh).'], away='bỏ ra: vỡ hoặc xanh', left='còn lại: 5', ask=['Lành không?', 'Không xanh?'], yes='hai lần có: 5',
        label='không vỡ hoặc không xanh', inn='11 cái tách', stay='1 cái ở lại', says=['không (A hoặc B)', 'không (A và B)'],
        steps=['A: các tách vỡ, 3 cái', 'tách xanh đến: 7 cái', 'tách xanh đi: 2 cái'],
        road=[('hoặc, và, không', 'các luật của Chương 1'), ('∪, ∩, phần bù', 'các dấu của 4.3'), ('De Morgan', '"không" lật chữ ở giữa'), ('Luật phân phối', 'tám loại, tám chỗ'), ('Các luật đầu tiên', 'thứ tự, dấu ngoặc, ∅'), ('Không phải luật', '(A ∪ B) \\ B = A')],
        titles=['Mười hai cái tách chia bốn nhóm: một vỡ xanh, hai vỡ trắng, bốn lành xanh, năm lành trắng. Bốn cái có viền vàng',
                'Bên trái Alice đẩy bảy cái tách ra, còn năm cái. Bên phải Oliver hỏi hai câu và được đúng năm cái ấy',
                'Chiếc thùng dán nhãn có mười một cái tách, bên cạnh là một cái tách xanh bị vỡ',
                'Hai hình vẽ hai vòng trong hình chữ nhật. Bên trái tô mọi chỗ ngoài các vòng, bên phải tô mọi chỗ trừ phần chung',
                'Hai hình vẽ ba vòng. Bên trái tô phần của A thuộc B hoặc C, bên phải tô cả A và phần chung của B và C',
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

    s = Sheet(700, 290)
    for i in range(2):
        x0, y, r = 14 + 346 * i, 122, 76
        a, b = x0 + 120, x0 + 206
        s.rect(x0, 12, 326, 220, MARK, INK, 2, r=4)
        if i:
            s.path(lens(a, b, y, r), '#fff')
        else:
            for c in (a, b):
                s.add(f'<circle cx="{c}" cy="{y}" r="{r}" fill="#fff"/>')
        for c in (a, b):
            s.ring(c, y, r, None, INK, 2, '')
        s.text(a - 34, y + 7, 'A', bold=True, size=20)
        s.text(b + 34, y + 7, 'B', bold=True, size=20)
        s.text(x0 + 308, 36, 'U', bold=True, size=18)
        s.text(x0 + 163, 260, ('(A ∪ B)ᶜ = Aᶜ ∩ Bᶜ', '(A ∩ B)ᶜ = Aᶜ ∪ Bᶜ')[i], bold=True, size=18)
        s.text(x0 + 163, 282, t['says'][i], size=15)
    s.save('04', lang, t['titles'][3])

    s = Sheet(700, 330)
    for i in range(2):
        cx, cy, r, d = 176 + 348 * i, 146, 82, 52
        mid = [(cx + d * cos(v), cy - d * sin(v)) for v in (5 * pi / 6, pi / 6, -pi / 2)]
        disc = [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}"' for x, y in mid]
        s.rect(cx - 162, 12, 324, 278, '#fff', INK, 2, r=4)
        clips = ''.join(f'<clipPath id="k{i}{j}">{disc[j]}/></clipPath>' for j in range(3))
        s.add(f'<defs>{clips}</defs>')
        if i == 0:
            s.add(f'<g clip-path="url(#k{i}0)">{disc[1]} fill="{MARK}"/>{disc[2]} fill="{MARK}"/></g>')
        else:
            s.add(f'{disc[0]} fill="{MARK}"/><g clip-path="url(#k{i}1)">{disc[2]} fill="{MARK}"/></g>')
        for (x, y), name, (u, v) in zip(mid, 'ABC', ((-46, -14), (46, -14), (0, 52)), strict=True):
            s.ring(x, y, r, None, INK, 2, '')
            s.text(x + u, y + v, name, bold=True, size=20)
        s.text(cx, 314, ('A ∩ (B ∪ C)', 'A ∪ (B ∩ C)')[i], bold=True, size=19)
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
    s.save('07', lang, t['titles'][6])


if __name__ == '__main__':
    both(draw, TEXT)
