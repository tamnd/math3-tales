"""The pictures of tale S3 10.4: a scale whose numbers jump, and a scale that is as equal as a ladder.

Oliver's list stands at equal distances, so the heights of his bars come from the place of a number in this list. The real boxes come from the numbers themselves.
"""
import runpy
from pathlib import Path
from types import SimpleNamespace

import kit
from landing import DARK, INK
from market import BOX, board, closed_box, cloth, egg, hall
from sheet import Sheet, both

D = SimpleNamespace(**runpy.run_path(str(Path(__file__).resolve().parent.parent / 'door.py')))
THURSDAY, FRIDAY, CUSTOMERS, ORDERED = 4, 10, 10, 6
WRONG = [0, 2, 4, 10, 20]                                         # what Oliver writes, from the floor up, one step apart
PLACE = {n: step for step, n in enumerate(WRONG)}
assert (PLACE[THURSDAY], PLACE[FRIDAY]) == (2, 3) and ORDERED == THURSDAY // PLACE[THURSDAY] * PLACE[FRIDAY]
RED, BLUE = '#d2694f', '#5f97c9'
TEXT = {'en': dict(thu='Thursday', fri='Friday', title='Egg boxes last week', spoons='spoons', forks='forks', cups='cups', kitchen='In our kitchen'),
        'vi': dict(thu='thứ Năm', fri='thứ Sáu', title='Hộp trứng tuần trước', spoons='thìa', forks='nĩa', cups='cốc', kitchen='Trong bếp nhà em')}


def draw(lang, t, num):
    days = [t['thu'], t['fri']]
    s = Sheet(700, 470)
    cloth(s, '#e9dfc8')
    places = [(122 + 228 * (i % 3), 112 + 96 * (i // 3)) for i in range(ORDERED)]
    s.add(*[closed_box(x, y, 1.05) for x, y in places])
    eggs = D.six(egg, .86)
    for i, kind in enumerate(('hat', 'teapot', 'boot', 'pot')):
        s.add(D.holder(kind, 104 + 164 * i, 408, eggs, 1.12))
    assert len(places) + 4 == CUSTOMERS
    s.save('01', lang, 'Six shut egg boxes, and a hat, a teapot, a boot and a flower pot with 6 eggs each')

    s = Sheet(700, 480)
    cloth(s, '#dfe8d6')
    b = board(s, 200, 414, 2, 4, gap=74, width=84, between=62, numbers=dict(enumerate(WRONG)), names=days, title=t['title'], size=22)
    b.bar(1, PLACE[THURSDAY], RED)
    b.bar(2, PLACE[FRIDAY], BLUE)
    s.save('02', lang, 'The scale of Oliver has 0, 2, 4, 10 and 20 at equal distances; Thursday ends at 4 and Friday at 10')

    s = Sheet(700, 430)
    hall(s, 380, behind=False)
    b = board(s, 302, 356, 2, 4, gap=34, width=34, between=30, numbers={})
    b.bar(1, PLACE[THURSDAY], RED)
    b.bar(2, PLACE[FRIDAY], BLUE)
    for m in range(5):                                            # the numbers are there, but nobody can read them from here
        s.line(272, 356 - 34 * m, 286, 356 - 34 * m, '#9a9486', 5)
    s.add(kit.person('oliver', 180, 400, .95, 1, 20), kit.person('alice', 520, 400, .95, -1, 20))
    s.save('03', lang, 'From far away one sees only two bars and no numbers: one is two steps high and the other three')

    s = Sheet(700, 520)
    hall(s, 470, behind=False)
    k = .62
    for x, n in ((180, THURSDAY), (320, FRIDAY)):
        s.add(*[closed_box(x, 488 - BOX * k * i, k) for i in range(n)])
    s.text(180, 513, t['thu'], size=20, bold=True)
    s.text(320, 513, t['fri'], size=20, bold=True)
    s.add(D.chair(440, 490, 120), kit.person('alice', 440, 370, 1.5, -1, 58), kit.person('oliver', 590, 490, 1.55, -1, 12))
    s.save('04', lang, 'Real boxes: a stack of 4 for Thursday and a stack of 10 for Friday; Alice stands on a stool')

    s = Sheet(700, 470)
    cloth(s, '#cfe2ee')
    for x, rungs in ((170, WRONG), (440, range(0, 21, 2))):
        D.ladder(s, x, 430, rungs, 19, 104)
        for n in rungs:
            s.text(x - 20, 430 - 19 * n + 8, n, at='end', size=22, bold=True)
    s.save('05', lang, 'Two ladders. The left one has rungs only at 0, 2, 4, 10 and 20, the right one has a rung at each even number')

    s = Sheet(700, 480)
    cloth(s, '#dfe8d6')
    b = board(s, 200, 414, 2, 6, gap=49, step=2, width=84, between=62, names=days, title=t['title'], size=22)
    b.bar(1, THURSDAY, RED)
    b.bar(2, FRIDAY, BLUE)
    s.save('06', lang, 'The scale now has 0, 2, 4 and so on up to 12 at equal distances; Thursday ends at 4 and Friday at 10')

    s = Sheet(700, 450)
    cloth(s)
    b = D.paper(s, 84, 382, 3, 5, gap=54, step=2, width=56, between=32, names=[t['spoons'], t['forks'], t['cups']], title=t['kitchen'], size=20)
    b.bar(1, 8, '#8fa4ae')
    b.bar(2, 6, '#d8b04a')
    s.add(*[D.cup(466 + 82 * (i % 3) + 42 * (i // 3), 190 + 110 * (i // 3), 1.05) for i in range(5)])
    s.save('07', lang, 'A bar graph with the spoons at 8 and the forks at 6, no bar yet for the cups, and five cups beside it')


both(draw, TEXT)
