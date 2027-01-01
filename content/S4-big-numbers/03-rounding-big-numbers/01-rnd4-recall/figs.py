"""The pictures of S4 3.1: Zita on step 372, the two windows and the two doors beside her, and step 450 in the middle."""
# ruff: noqa: E501
import sys
from pathlib import Path

import kit
from lighthouse import door, room, stairs, zita
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from rounding import carrot, mouth, near, panes, paper_goat, tape, ways, whistle  # noqa: E402

HERE, MIDDLE, HOME = 372, 450, 37
OLIVER = 290                                                                       # beside door 300, so that no window above the door is hidden
ALICE = HERE - 5                                                                   # she walks five steps behind
assert (near(HERE, 10), near(HERE, 100), near(MIDDLE, 100), near(HOME, 10), near(HOME, 100)) == (370, 400, 500, 40, 0)

TEXT = {
    'en': dict(near='Zita the goat stands on step 372 with her two post bags. Alice stands five steps below her and blows a whistle. A window is at step 370 and another at step 380', rest='Zita lies at the window of step 370, and two arrows show the ways from step 372: 2 steps down to her window, 8 steps up to the window of step 380',
               wait='The stairs from door 300 to door 400. Zita stands on step 372, and Oliver waits beside door 300 with a carrot. Each tenth step has a window, and each door has one too', both='Zita is at door 400. From step 372 it was 28 steps up to door 400 and 72 steps down to door 300, where Oliver still stands with a bitten carrot',
               middle='Zita stands on step 450, in the middle between door 400 and door 500. One arrow goes down to door 400 and one up to door 500, each with a question mark', bed='Zita lies on straw in a round room. Oliver holds out the short end of a carrot, and Alice stands beside him',
               home='A paper goat stands with one hoof on the number 37 of a tape measure that goes from 0 to 100'),
    'vi': dict(near='Cô dê Zita đeo hai túi thư, đứng ở bậc 372. Alice đứng dưới cô năm bậc và thổi còi. Ở bậc 370 có một ô cửa sổ, ở bậc 380 có một ô cửa sổ nữa', rest='Cô dê Zita nằm nghỉ bên cửa sổ ở bậc 370, hai mũi tên vẽ hai đường từ bậc 372: xuống cửa sổ của cô 2 bậc, lên cửa sổ ở bậc 380 là 8 bậc',
               wait='Cầu thang từ cửa 300 đến cửa 400. Cô dê Zita đứng ở bậc 372, còn Oliver cầm củ cà rốt đợi bên cửa 300. Cứ mười bậc có một ô cửa sổ, trên cánh cửa cũng có một ô', both='Cô dê Zita đã đến cửa 400. Từ bậc 372 lên cửa 400 là 28 bậc, xuống cửa 300 là 72 bậc; Oliver vẫn đứng ở cửa 300 với củ cà rốt cắn dở',
               middle='Cô dê Zita đứng ở bậc 450, chính giữa cửa 400 và cửa 500. Một mũi tên chỉ xuống cửa 400, một mũi tên chỉ lên cửa 500, trên mỗi mũi tên có dấu hỏi', bed='Cô dê Zita nằm trên ổ rơm trong căn phòng tròn. Oliver đưa cho cô mẩu cà rốt còn lại, Alice đứng bên cạnh',
               home='Con dê giấy đặt một chân đúng vào số 37 trên chiếc thước dây từ 0 đến 100'),
}


def straw(s, x, y, half):
    """Her bed: a heap of straw."""
    s.path(f'M{x - half} {y} Q{x - half * .8} {y - 40} {x - half * .2} {y - 34} T{x + half * .7} {y - 32} Q{x + half} {y - 20} {x + half} {y} Z', fill='#e7c765', stroke='#b18a2c', width=2)
    for i in range(22):
        u = x - half * .86 + i * half * 1.72 / 21
        s.line(round(u, 1), y - 4 - i * 7 % 20, round(u + 16 - i * 11 % 30, 1), y - 16 - i * 7 % 20, '#b18a2c', 2)


def draw(lang, t, num):
    def close():
        s = Sheet(700, 470)
        return s, stairs(s, 6, 416, 366, 381, 43, 17, labels=(370, HERE, 380))

    def flight(low):
        s = Sheet(700, 440)
        at = stairs(s, 14, 400, low - 14, low + 100, 5.5, 2.1, labels=(low, low + 100), body=36)
        panes(s, at, low, low + 100)
        return s, at

    # 1: one whistle on step 372
    s, at = close()
    x, y = at(ALICE)
    s.add(kit.person('alice', x, y, 1.05, 1, -70), whistle(x + 12, y - 84, .8, 1, 1), zita(*at(HERE), .9))
    s.save('01', lang, t['near'])

    # 2: she rests at 370
    s, at = close()
    assert (HERE - 370, 380 - HERE) == (2, 8)
    s.add(zita(*at(370), .9, rest=True, look=-1))
    ways(s, at, HERE, 370, 380, drop=148)
    s.line(at(HERE)[0], 158, at(HERE)[0], at(HERE)[1] - 4, '#8a6238', 2, '4 6')
    s.save('02', lang, t['rest'])

    # 3: two whistles, and Oliver waits at door 300
    s, at = flight(300)
    x, y = at(OLIVER)
    s.add(kit.person('oliver', x, y, .8, 1, -50), carrot(x + 29, y - 62, .62, 20), zita(*at(HERE), .55))
    s.rect(at(HERE)[0] - 20, at(HERE)[1] + 12, 40, 24, '#fffaf0', '#8a6238', 1.4, r=4)
    s.text(at(HERE)[0], at(HERE)[1] + 30, str(HERE), size=18, bold=True)
    s.save('03', lang, t['wait'])

    # 4: 72 down, 28 up
    s, at = flight(300)
    assert (HERE - 300, 400 - HERE) == (72, 28)
    x, y = at(OLIVER)
    s.add(kit.person('oliver', x, y, .8, 1, -50), carrot(x + 29, y - 62, .62, 20, .7))
    s.add(mouth(x, y, .8, 1, 118, 'sad'), zita(*at(400), .55))
    s.rect(at(HERE)[0] - 20, at(HERE)[1] + 12, 40, 24, '#fffaf0', '#8a6238', 1.4, r=4)
    s.text(at(HERE)[0], at(HERE)[1] + 30, str(HERE), size=18, bold=True)
    s.line(at(HERE)[0], 50, at(HERE)[0], at(HERE)[1] - 3, '#8a6238', 2, '4 6')
    ways(s, at, HERE, 300, 400, drop=42)
    s.save('04', lang, t['both'])

    # 5: step 450
    s, at = flight(400)
    assert MIDDLE - 400 == 500 - MIDDLE == 50
    s.add(zita(*at(MIDDLE), .6))
    s.rect(at(MIDDLE)[0] - 20, at(MIDDLE)[1] + 12, 40, 24, '#fffaf0', '#8a6238', 1.4, r=4)
    s.text(at(MIDDLE)[0], at(MIDDLE)[1] + 30, str(MIDDLE), size=18, bold=True)
    s.line(at(MIDDLE)[0], 50, at(MIDDLE)[0], at(MIDDLE)[1] - 60, '#8a6238', 2, '4 6')
    ways(s, at, MIDDLE, 400, 500, drop=42, words=('?', '?'))
    s.save('05', lang, t['middle'])

    # 6: the carrot arrives
    s = Sheet(700, 430)
    room(s, 400, 280, (110, 110))
    s.add(door(400, 610, 290, 1.5))
    straw(s, 210, 388, 170)
    s.add(zita(205, 358, 1.5, rest=True), kit.person('oliver', 412, 392, 1.5, -1, -40), carrot(357, 290, .9, 20, .45), kit.person('alice', 520, 396, 1.5, -1))
    s.save('06', lang, t['bed'])

    # 7: at home
    s = Sheet(700, 210)
    s.rect(0, 0, 700, 210, '#eadcc4')
    for y in (62, 132, 202):
        s.line(0, y, 700, y, '#d3bf9d', 2)
    at = tape(s, 32, 128, 6.36, 100, high=46)
    s.add(paper_goat(*at(HOME), .95))
    s.save('07', lang, t['home'])


both(draw, TEXT)
