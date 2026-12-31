"""The seven pictures of F1 4.7: five lists, the hole, the fork, the table, the folder, the window, the road."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from kit import person  # noqa: E402
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both  # noqa: E402
from sums import LISTS, TABLE  # noqa: E402
from things import CARD, EDGE, GREEN, RED, block, paper  # noqa: E402

TEXT = {
    'en': dict(
        names=['Kitchen', 'Hats', 'Coffee stain', 'All lists', 'Paper things'], kitchen=['kettle', 'spoon', 'string', 'duck', 'candle'], hats=['top hat', 'straw hat', 'nightcap'],
        wrap='wrapping paper', own='names itself', new='New list', add='It does not name itself: write it in!', rub='It names itself: rub it out!', folder='the folder', outside='outside',
        suppose=('Suppose the list is there', 'Is its own name on it?'), ways=[('Yes, it is', 'Only those that do not name'), ('No, it is not', 'All those that do not name')], more='themselves stand here.',
        ends=['So it is not.', 'So it is.'], stop='Both ways break. There is no such list.', turned='turned round',
        kinds=['a number', 'a set of numbers', 'goes in: yes or no', 'does not go in'], numbers='set of numbers',
        road=[('The free rule', 'each description makes a set'), ('Contradiction', 'R ∈ R exactly when R ∉ R'), ('Only from a set A', '{x ∈ A | P(x)}'), ('Types', 'x ∈ x cannot be handed in'), ('No set of all sets', 'something is always outside')],
        titles=['Five lists in a folder. The list of all lists and the list of paper things have their own name on them',
                'Oliver between two sheets of paper: he writes the name in and rubs it out, round and round',
                'A fork with two ways. From yes comes no, from no comes yes, and both end at: there is no such list',
                'A table with five rows and five columns. The five places from top left to bottom right are marked, and below is a new row with the opposite in each place',
                'A folder with five lists, and next to it the new list with three names',
                'A clerk behind a window. A ball fits into the round hole of a box, a box does not',
                'Five blocks: the free rule, the contradiction above it, two ways out, and above the first way: no set of all sets']),
    'vi': dict(
        names=['Đồ bếp', 'Mũ', 'Vết cà phê', 'Mọi bản', 'Đồ bằng giấy'], kitchen=['ấm đun nước', 'thìa', 'cuộn dây', 'vịt gỗ', 'nến'], hats=['mũ chóp cao', 'mũ rơm', 'mũ ngủ'],
        wrap='giấy gói', own='ghi tên mình', new='Bản mới', add='Nó không ghi tên mình: viết vào!', rub='Nó ghi tên mình: xóa đi!', folder='tập hồ sơ', outside='ở ngoài',
        suppose=('Giả sử có bản danh sách ấy', 'Trên đó có tên của nó không?'), ways=[('Có', 'Ở đây chỉ có những bản'), ('Không', 'Ở đây có mọi bản')], more='không ghi tên mình.',
        ends=['Vậy là không.', 'Vậy là có.'], stop='Cả hai đường đều hỏng. Không có bản nào như thế.', turned='lật ngược',
        kinds=['một số', 'một tập hợp số', 'vào được: có hoặc không', 'không vào được'], numbers='tập hợp số',
        road=[('Quy tắc thả cửa', 'mô tả nào cũng cho tập hợp'), ('Mâu thuẫn', 'R ∈ R khi và chỉ khi R ∉ R'), ('Chỉ lấy từ một tập hợp A', '{x ∈ A | P(x)}'), ('Kiểu', 'x ∈ x không nộp vào được'), ('Không có tập hợp của mọi tập hợp', 'luôn có thứ ở ngoài')],
        titles=['Năm bản danh sách trong tập hồ sơ. Danh sách mọi bản và danh sách đồ bằng giấy có ghi tên chính mình',
                'Oliver ngồi giữa hai tờ giấy: viết tên vào rồi lại xóa đi, cứ thế quay vòng',
                'Một ngã rẽ hai đường. Từ có ra không, từ không ra có, và cả hai đều dừng ở: không có bản nào như thế',
                'Một cái bảng năm hàng năm cột. Năm ô từ góc trên bên trái xuống góc dưới bên phải được đánh dấu, bên dưới là hàng mới ngược lại ở từng ô',
                'Tập hồ sơ có năm bản danh sách, bên cạnh là bản mới với ba cái tên',
                'Viên thư kí sau ô cửa. Quả bóng lọt qua lỗ tròn của chiếc hộp, chiếc hộp thì không lọt',
                'Năm khối: quy tắc thả cửa, bên trên là mâu thuẫn, hai lối ra, và bên trên lối thứ nhất: không có tập hợp của mọi tập hợp']),
}


def stain(s, x, y):
    s.ring(x, y, 19, 18, '#a9713c', 4, '')
    s.ring(x + 1, y + 1, 17, 16, '#c99a6a', 1.5, '')


def folder(s, x, y, w, h, words):
    s.poly([(x, y), (x + 16, y - 20), (x + 130, y - 20), (x + 146, y)], CARD, EDGE, 2)
    s.rect(x, y, w, h, CARD, EDGE, 2, r=5)
    s.text(x + 73, y - 4, words, size=15, bold=True)


def draw(lang, t, num):
    n = t['names']

    s = Sheet(700, 300)
    folder(s, 6, 34, 688, 250, t['folder'])
    lines = [t['kitchen'], t['hats'], [n[0], n[3]], n, [*n, t['wrap']]]
    for i, words in enumerate(lines):
        x = 16 + 135 * i
        if i > 2:
            s.text(x + 64, 272, t['own'], RED, bold=True, size=15)
        paper(s, x, 50, 128, words, n[i], mark=(i,) if i > 2 else (), h=200, size=14)
        if i in (0, 3):
            stain(s, x + 98, 222)
    s.save('01', lang, t['titles'][0])

    s = Sheet(700, 330)
    paper(s, 20, 76, 170, n[:3], t['new'], step=28)
    paper(s, 510, 76, 170, [*n[:3], t['new']], t['new'], step=28, mark=(3,))
    s.add(person('oliver', 350, 300, 1.25))
    s.path('M196 96 C260 38 440 38 498 90', stroke=GREEN, width=3)
    s.arrow(488, 81, 504, 96, GREEN, 3)
    s.text(350, 34, t['add'], GREEN, bold=True)
    s.path('M504 226 C480 262 440 282 402 284', stroke=RED, width=3)
    s.path('M298 284 C250 280 216 254 198 222', stroke=RED, width=3)
    s.arrow(205, 236, 194, 212, RED, 3)
    s.text(350, 322, t['rub'], RED, bold=True)
    s.save('02', lang, t['titles'][1])

    s = Sheet(700, 370)
    block(s, 190, 10, 320, *t['suppose'], fill='#dbe8f5')
    for x, (word, line), end, colour in ((30, t['ways'][0], t['ends'][0], GREEN), (390, t['ways'][1], t['ends'][1], RED)):
        other = RED if colour == GREEN else GREEN
        s.arrow(350 + (x - 210) * .4, 74, x + 140, 106, colour, 3)
        s.rect(x, 110, 280, 140, SAND, INK, r=9)
        s.text(x + 140, 138, word, colour, bold=True, size=20)
        s.text(x + 140, 168, line, size=15)
        s.text(x + 140, 189, t['more'], size=15)
        s.text(x + 140, 226, end, other, bold=True, size=20)
        s.arrow(x + 140, 254, 350 + (x - 210) * .4, 296, other, 3)
    s.rect(130, 300, 440, 54, '#fdf6e3', INK, r=9)
    s.text(350, 333, t['stop'], bold=True)
    s.save('03', lang, t['titles'][2])

    s = Sheet(700, 340)
    x0, y0, w, h = 160, 40, 102, 40
    for i in range(len(LISTS)):
        s.text(x0 + w * (i + .5), 28, n[i], size=14, bold=True)
        s.text(x0 - 12, y0 + h * (i + .5) + 5, n[i], at='end', size=15, bold=True)
    for i, row in enumerate(TABLE):
        for j, yes in enumerate(row):
            s.rect(x0 + w * j, y0 + h * i, w, h, '#fbe3c4' if i == j else '#fff', GREY, 1.2)
            if yes:
                s.dot(x0 + w * (j + .5), y0 + h * (i + .5), ORANGE if i == j else BLUE, 8)
    y = 280
    s.text(x0 - 12, y + 25, t['new'], at='end', size=15, bold=True, colour=RED)
    for j in range(len(LISTS)):
        s.rect(x0 + w * j, y, w, h, '#fbe3c4', RED, 2)
        if not TABLE[j][j]:
            s.dot(x0 + w * (j + .5), y + h / 2, RED, 8)
    s.arrow(x0 + w * 2.5, 246, x0 + w * 2.5, 274, RED, 2.5)
    s.text(x0 + w * 2.5 + 14, 266, t['turned'], RED, at='start', size=15)
    s.save('04', lang, t['titles'][3])

    s = Sheet(700, 310)
    folder(s, 10, 34, 420, 262, t['folder'])
    for i, name in enumerate(n):
        x, y = (26 + 134 * i, 50) if i < 3 else (92 + 134 * (i - 3), 178)
        s.rect(x, y, 122, 104, '#fffdf5', RED if i < 3 else GREY, 3 if i < 3 else 1.5, r=3)
        s.text(x + 61, y + 26, name, size=15, bold=True)
        for k in range(3):
            s.line(x + 14, y + 46 + 17 * k, x + 100 - 14 * k, y + 46 + 17 * k, GREY, 1.5)
    s.arrow(418, 102, 494, 126, RED, 3)
    paper(s, 502, 74, 170, n[:3], t['new'], step=28)
    s.text(587, 238, t['outside'], bold=True)
    s.save('05', lang, t['titles'][4])

    s = Sheet(700, 310)
    s.rect(20, 20, 190, 250, '#d9cdb8', EDGE, 3, r=4)
    s.rect(44, 44, 142, 166, '#fffdf5', EDGE, 3)
    s.add(person('officer', 115, 268, 1.45))
    s.rect(22, 212, 186, 57, '#d9cdb8')
    for i in range(5):
        s.line(62 + 26 * i, 46, 62 + 26 * i, 208, '#8a939c', 2)
    s.rect(34, 208, 162, 12, EDGE)
    for y, k in ((30, 0), (170, 1)):
        s.rect(480, y, 130, 100, CARD, EDGE, 3, r=3)
        s.add(f'<circle cx="480" cy="{y + 50}" r="21" fill="#3b3a36"/>')
        s.text(558, y + 124, t['numbers'], size=15)
        if k:
            s.rect(270, y + 6, 114, 88, CARD, EDGE, 3, r=3)
            s.add(f'<circle cx="270" cy="{y + 50}" r="18" fill="#3b3a36"/>')
        else:
            s.add(f'<circle cx="326" cy="{y + 50}" r="17" fill="{BLUE}"/>')
            s.text(326, y + 56, '7', '#fff', bold=True, size=18)
        s.arrow(394 if k else 352, y + 50, 450, y + 50, RED if k else GREEN, 3.5)
        s.text(326, y + (124 if k else 94), t['kinds'][k], size=15)
        s.text(650, y + 62, '✗' if k else '✓', RED if k else GREEN, bold=True, size=36)
    s.save('06', lang, t['titles'][5])

    s = Sheet(700, 380)
    q = t['road']
    block(s, 200, 308, 300, *q[0], fill='#dbe8f5')
    block(s, 200, 212, 300, *q[1])
    block(s, 20, 114, 300, *q[2], fill='#fdf6e3')
    block(s, 380, 114, 300, *q[3], fill='#fdf6e3')
    block(s, 20, 18, 300, *q[4], fill='#fdf6e3')
    for x1, y1, x2, y2 in ((350, 304, 350, 276), (290, 208, 210, 178), (410, 208, 490, 178), (170, 110, 170, 82)):
        s.arrow(x1, y1, x2, y2, INK, 2)
    s.save('07', lang, t['titles'][6])


if __name__ == '__main__':
    both(draw, TEXT)
