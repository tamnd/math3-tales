"""The six pictures of F1 2.4: the five keys, the table with two questions, two games, two orders with numbers, the full row, and what lies on what."""
import runpy
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import DOORS, KEYS, LOCKS, NEW, table

STREET = runpy.run_path(str(Path(__file__).parents[1] / 'street.py'))
door, key, planks = (STREET[k] for k in ('door', 'key', 'planks'))
TEXT = {
    'en': dict(
        tooth='tooth', each='For every door there is a key', one='There is a key for every door', yes='true', no='false', mark='a mark in each column', full='no row is full', gap='gap',
        first='first', second='second', alice='Alice names a door', oliver='Oliver picks a key', door='door', sees='he sees the door', blind='he does not know the door yet', she='she sees the key', open='opens', shut='does not open',
        above='for each x there is a y: x < y', below='there is a y for all x: x < y', caught='y < y is false',
        now='full row: E', all_='and so a mark in each column',
        planks=[[(20, 314, 'One key for all: strong', 'a full row'), (396, 284, 'For each its own: weak', 'a mark in each column')],
                [(20, 314, 'The key is chosen first', 'it is chosen blind'), (396, 284, 'The door is named first', 'the choice may depend on it')],
                [(20, 660, 'Read from the left: each quantifier is one move', 'who moves later has seen more')]], gives='gives',
        titles=['Five keys, A to E, with three teeth each. The heights are A 2-3-4, B 4-3-1, C 2-1-1, D 4-2-2 and E 2-3-1',
                'The table of five keys and five doors twice. On the left one dot in each column is marked. On the right the gap in each row is marked, and no row is full',
                'Two games in two lines. Above, Alice names door 11 and then Oliver lays down key B. Below, Oliver lays down key E and then Alice names door 11',
                'Above, arrows from each number to the next one. Below, one number on the right with an arrow from the bracket over all others, and an arrow from itself to itself that is crossed out',
                'The table after the change at door 11. The row of key E is full, and under each column there is a mark',
                'Planks: read from the left at the bottom, then who chooses first, on top one key for all and each its own, with an arrow from the first to the second']),
    'vi': dict(
        tooth='răng', each='Cửa nào cũng có một chiếc chìa mở được', one='Có một chiếc chìa cửa nào cũng mở được', yes='đúng', no='sai', mark='cột nào cũng có dấu', full='không hàng nào đầy', gap='chỗ hở',
        first='đi trước', second='đi sau', alice='Alice gọi tên cửa', oliver='Oliver chọn chìa', door='cửa', sees='cậu đã biết cửa', blind='cậu chưa biết cửa nào', she='cô đã thấy chìa', open='mở được', shut='không mở được',
        above='với mỗi x, tồn tại y: x < y', below='tồn tại y cho mọi x: x < y', caught='y < y là sai',
        now='hàng đầy: E', all_='vậy cột nào cũng có dấu',
        planks=[[(20, 314, 'Một chìa cho tất cả: mạnh', 'một hàng đầy'), (396, 284, 'Mỗi cửa một chìa: yếu', 'cột nào cũng có dấu')],
                [(20, 314, 'Chìa được chọn trước', 'chọn mà chưa biết cửa'), (396, 284, 'Cửa được gọi trước', 'được chọn chìa tùy theo cửa')],
                [(20, 660, 'Đọc từ trái sang: mỗi lượng từ là một nước đi', 'ai đi sau thì đã thấy nhiều hơn')]], gives='suy ra',
        titles=['Năm chiếc chìa từ A đến E, mỗi chiếc ba răng. Độ cao của A là 2-3-4, B là 4-3-1, C là 2-1-1, D là 4-2-2, E là 2-3-1',
                'Bảng năm chìa và năm cửa, vẽ hai lần. Bên trái, mỗi cột có một dấu được khoanh. Bên phải, chỗ hở của từng hàng được đánh dấu, và không hàng nào đầy',
                'Hai ván chơi trên hai dòng. Ở trên, Alice gọi cửa 11 rồi Oliver đặt chìa B. Ở dưới, Oliver đặt chìa E rồi Alice gọi cửa 11',
                'Ở trên, mỗi số có mũi tên tới số kế tiếp. Ở dưới, một số ở bên phải nhận mũi tên từ dấu ngoặc phía trên mọi số khác, và mũi tên từ nó tới chính nó bị gạch chéo',
                'Bảng sau khi sửa cửa 11. Hàng của chìa E đầy, và dưới mỗi cột có một dấu',
                'Những tấm ván: đọc từ trái sang ở dưới cùng, rồi ai chọn trước, trên cùng là một chìa cho tất cả và mỗi cửa một chìa, có mũi tên từ tờ mạnh sang tờ yếu']),
}


def keys(t):
    s = Sheet(700, 250)
    for i, (name, cut) in enumerate(KEYS.items()):
        x, y = 52 + (i % 3) * 226 + (113 if i > 2 else 0), 46 + i // 3 * 118
        key(s, x, y, cut, label=name, long=104, tall=9)
        for j, height in enumerate(cut):
            s.text(x + 72 + 18 * j, y + 62, height, bold=True, size=15)
        s.text(x + 60, y + 62, f'{t["tooth"]}:', at='end', size=14)
    return s


def grid(s, x0, y0, opened, unit=48, row=None, filled=BLUE):
    for c, d in enumerate(DOORS):
        s.text(x0 + (c + .5) * unit, y0 - 10, d, bold=True)
    for r, (name, doors) in enumerate(opened.items()):
        s.text(x0 - 16, y0 + (r + .5) * unit + 6, name, bold=True)
        for c, d in enumerate(DOORS):
            x, y = x0 + c * unit, y0 + r * unit
            s.rect(x, y, unit, unit, '#fff' if name != row else '#fbdcc0', GREY, 1.2)
            if d in doors:
                s.dot(x + unit / 2, y + unit / 2, filled if name != row else ORANGE, 11)


def two(t):
    s, opened = Sheet(700, 372), table(LOCKS)
    for x0, title in ((56, t['each']), (412, t['one'])):
        s.text(x0 + 120, 26, title, bold=True, size=15)
        grid(s, x0, 66, opened)
    for c, r in enumerate((0, 0, 1, 1, 1)):                                    # the marks that the text reads off
        s.ring(56 + (c + .5) * 48, 66 + (r + .5) * 48, 19, colour=ORANGE, width=4, dash='')
    for r, doors in enumerate(opened.values()):
        c = next(i for i, d in enumerate(DOORS) if d not in doors)
        x, y = 412 + c * 48, 66 + r * 48
        s.rect(x + 3, y + 3, 42, 42, '#fbdcc0', ORANGE, 2.5)
        s.line(x + 13, y + 13, x + 35, y + 35, ORANGE, 3)
        s.line(x + 13, y + 35, x + 35, y + 13, ORANGE, 3)
    s.text(176, 330, t['mark'])
    s.text(176, 354, t['yes'], ORANGE, bold=True)
    s.text(532, 330, t['full'])
    s.text(532, 354, t['no'], ORANGE, bold=True)
    return s


def games(t):
    s = Sheet(700, 392)
    for r in range(2):
        y = 14 + r * 190
        names = (t['alice'], t['oliver']) if r == 0 else (t['oliver'], t['alice'])
        for i, name in enumerate(names):
            x = 14 + i * 270
            s.rect(x, y, 214, 172, '#eef4fa' if (r + i) % 2 == 0 else '#fbf0e3', INK, 1.8, r=10)
            s.text(x + 107, y + 24, f'{i + 1}. {name}', bold=True, size=15)
            if (r + i) % 2 == 0:
                door(s, x + 82, y + 38, 50, 88, 11)
            else:
                k = 'B' if r == 0 else 'E'
                key(s, x + 46, y + 72, KEYS[k], label=k)
            note = [['', t['sees']], [t['blind'], t['she']]][r][i]
            s.text(x + 107, y + 154, note, size=14)
        s.arrow(232, y + 84, 280, y + 84, INK, 4, head=14)
        s.arrow(502, y + 84, 540, y + 84, INK, 4, head=14)
        good = r == 0
        s.rect(546, y + 46, 144, 76, BLUE if good else ORANGE, None, r=8, opacity=.24)
        s.text(618, y + 78, f'{"B" if good else "E"}, {t["door"]} 11:', size=15)
        s.text(618, y + 102, t['open'] if good else t['shut'], bold=True, size=15)
    return s


def numbers(t):
    s = Sheet(700, 316)
    s.text(350, 26, t['above'], bold=True)
    for i in range(7):
        x = 82 + i * 90
        s.dot(x, 100, BLUE, 17)
        s.text(x, 106, i - 2, '#fff', bold=True)
        if i < 6:
            s.path(f'M{x + 8} 80q37 -34 72 -4', stroke=INK, width=2.2)
            s.arrow(x + 72, 70, x + 82, 79, INK, 2.2)
    s.arrow(640, 100, 684, 100, GREY, 2)
    s.line(20, 100, 58, 100, GREY, 2)
    s.text(350, 172, t['below'], bold=True)
    for i in range(6):
        x = 60 + i * 84
        s.dot(x, 274, BLUE, 15)
        s.text(x, 279.5, i - 2 if i < 5 else '...', '#fff', bold=True, size=14)
    s.path('M42 252v-12h456v12M270 240v-16h296', stroke=GREY, width=2.5)
    s.arrow(566, 224, 566, 250, GREY, 2.5)
    s.dot(570, 274, ORANGE, 21)
    s.text(570, 280, 'y', '#fff', italic=True, bold=True, size=18)
    s.path('M584 258c26 -46 66 -6 14 12', stroke=ORANGE, width=3)
    s.arrow(610, 265, 594, 272, ORANGE, 3)
    s.line(604, 230, 626, 254, INK, 3.5)
    s.line(626, 230, 604, 254, INK, 3.5)
    s.text(616, 212, t['caught'], size=15, bold=True)
    return s


def after(t):
    s = Sheet(700, 366)
    grid(s, 120, 40, table(NEW), row='E')
    for c in range(5):
        s.arrow(120 + (c + .5) * 48, 284, 120 + (c + .5) * 48, 318, ORANGE, 3)
        s.rect(120 + c * 48 + 14, 324, 20, 20, ORANGE, r=3, opacity=.8)
    s.text(388, 262, t['now'], ORANGE, at='start', bold=True)
    s.text(388, 340, t['all_'], at='start', bold=True)
    key(s, 408, 90, KEYS['E'], label='E', long=120, tall=9)
    s.text(478, 156, '2-3-1', bold=True)
    return s


def lies(t):
    s = Sheet(700, 212)
    planks(s, t['planks'])
    s.arrow(334, 44, 396, 44, ORANGE, 4, head=13)
    s.text(365, 32, t['gives'], ORANGE, size=14, bold=True)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((keys, two, games, numbers, after, lies), t['titles'], strict=True), 1):
        picture(t).save(f'{n:02d}', lang, title)


both(draw, TEXT)
