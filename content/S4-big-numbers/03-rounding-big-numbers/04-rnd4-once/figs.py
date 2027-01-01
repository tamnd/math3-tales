"""The pictures of S4 3.4: 3449 letters become 4000 on the way up the stairs, because three kind people round one after the other."""
# ruff: noqa: E501
import sys
from pathlib import Path

import kit
from lighthouse import CREAM, DARK, INK, WOOD, bubble, door, guest, room, tower, tube, zita
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from rounding import NEAR, bag, big, heap, mouth, near, potato, tune, ways  # noqa: E402

NUMBER, WHISPERS, HOME = 3449, [3450, 3500, 4000], 2746
assert [near(NUMBER, 10), near(near(NUMBER, 10), 100), near(near(near(NUMBER, 10), 100), 1000)] == WHISPERS and near(NUMBER, 1000) == 3000
VISITORS = (('nell', dict(coat='#a33f4f', hair='#26211f')), ('bernard', dict(coat='#3c6e8f')), ('dealer', dict(coat='#5f7d3a', hair='#3a2b22')))      # three people who want to see the lamp

TEXT = {
    'en': dict(pipe='The kitchen at the foot of the lighthouse. Oliver stands beside a heap of letters with a paper on which 3449 is written. At the brass pipe stands Tibor the cook, and a song goes into it',
               up='The lower part of the lighthouse, cut open. Oliver is at the foot, three visitors stand at the doors 100, 200 and 300, and Alice is at door 400. Above her the lighthouse goes on', chain='Four pictures, at the doors 100, 200, 300 and 400. Oliver says 3449 to the lady in red, she says 3450 to the old gentleman, he says 3500 to the man with the hat, and what the man with the hat says to Alice is a question mark',
               large='The goat Zita stands before the stairs with a post bag marked 4000. It hangs down to the floor, and her front hooves stand on it. Alice and Oliver look on', steps='A line from 3400 to 4000, with a round glass over its beginning. In the glass an arrow goes from 3449 to 3450, on the line a second one from 3450 to 3500 and a third one from 3500 to 4000',
               twoways='A line from 3000 to 4000 with the middle 3500. From 3449 one arrow goes back to 3000 and another one goes on to 4000, and a bag stands at each end', potatoes='Tibor stands in the kitchen between a mountain of peeled potatoes and a mountain of potatoes with their skin',
               home='Five children in a row. The first one holds a paper with 2746, and the other four have empty bubbles'),
    'vi': dict(pipe='Gian bếp dưới chân hải đăng. Oliver đứng cạnh đống thư, tay cầm tờ giấy ghi 3449. Bác đầu bếp Tibor đứng bên ống đồng và hát vào trong ống',
               up='Phần dưới của ngọn hải đăng, vẽ bổ dọc. Oliver ở dưới chân, ba người khách đứng trước các cửa 100, 200 và 300, Alice ở cửa 400. Phía trên Alice, ngọn hải đăng còn cao nữa', chain='Bốn hình, ở các cửa 100, 200, 300 và 400. Oliver nói 3449 với cô áo đỏ, cô nói 3450 với cụ già, cụ nói 3500 với ông đội mũ, còn lời ông đội mũ nói với Alice là dấu hỏi',
               large='Cô dê Zita đứng trước cầu thang với chiếc túi thư ghi 4000. Túi thõng xuống tận sàn, hai chân trước của cô dê giẫm lên túi. Alice và Oliver đứng nhìn', steps='Đoạn tia số từ 3400 đến 4000, phía trên chỗ đầu có chiếc kính tròn. Trong kính có mũi tên đi từ 3449 đến 3450, trên tia số có mũi tên thứ hai từ 3450 đến 3500, mũi tên thứ ba từ 3500 đến 4000',
               twoways='Đoạn tia số từ 3000 đến 4000, chính giữa là 3500. Từ 3449 có một mũi tên lùi về 3000 và một mũi tên đi tới 4000, ở mỗi đầu có một chiếc túi', potatoes='Bác Tibor đứng trong bếp, một bên là núi khoai tây đã gọt, một bên là núi khoai tây chưa gọt',
               home='Năm bạn nhỏ đứng thành hàng. Bạn đầu tiên cầm tờ giấy ghi 2746, bốn bạn còn lại có bong bóng lời nói để trống'),
}


def slip(s, x, y, n, size=26, turn=0):
    w = (len(big(n)) * .6 + .9) * size
    s.add(f'<g transform="translate({x} {y}) rotate({turn})"><rect x="{-w / 2:.1f}" y="{-size * .8:.1f}" width="{w:.1f}" height="{size * 1.6:.1f}" fill="#fffdf7" stroke="{DARK}" stroke-width="2.2"/><text x="0" y="{size * .36:.1f}" font-size="{size}" font-weight="600" text-anchor="middle" fill="{INK}">{big(n)}</text></g>')


def draw(lang, t, num):
    # 1: the pipe is busy
    s = Sheet(700, 420)
    room(s, 0, 270, window=None)
    s.add(heap(144, 388, 6, 1.0))
    s.add(kit.person('oliver', 300, 372, 1.7, 1, 12))
    slip(s, 372, 232, NUMBER, 30, 5)
    tube(s, [(640, 158), (668, 158), (668, -60), (640, -60)], 1.0, clips=False)
    s.add(guest('tibor', 528, 380, 1.5, 1, 30))
    for x, y, r in ((470, 110, -8), (510, 66, 10), (562, 96, 4), (592, 56, -12)):
        s.add(tune(x, y, 1.15, r))
    s.save('01', lang, t['pipe'])

    # 2: three visitors out of breath
    s = Sheet(700, 660)
    s.rect(0, 0, 700, 660, '#dff0f4')
    s.rect(0, 622, 700, 38, '#b9cfa0')
    at = tower(s, 350, 630, height=590, low=0, high=500, half=160, size=24, rooms=False)
    for who, n in zip(('oliver', *VISITORS, 'alice'), range(0, 401, 100), strict=True):
        y = at(n)[1]
        s.add(door(n, 468 - n * .05, y - 1, .78) if n else '', kit.person(who, 392, y - 1, .66, 1 if n % 200 == 0 else -1))
    s.save('02', lang, t['up'])

    # 3: each one climbs to the next one and whispers
    s = Sheet(700, 540)
    says = (str(NUMBER), str(WHISPERS[0]), str(WHISPERS[1]), '?')
    people = ('oliver', *VISITORS, 'alice')
    for i, words in enumerate(says):
        x, y = 10 + 346 * (i % 2), 10 + 266 * (i // 2)
        s.rect(x, y, 334, 254, CREAM, DARK, 2.6, r=6)
        s.rect(x + 1, y + 222, 332, 31, '#dcbb8c')
        s.line(x, y + 222, x + 334, y + 222, DARK, 2)
        s.add(door(100 * (i + 1), x + 278, y + 222, 1.5))
        a, b = people[i], people[i + 1]
        h = 134 if i else 118
        s.add(kit.person(a, x + 76, y + 236, 1.02, 1, 30), kit.person(b, x + 196, y + 236, 1.02, -1))
        bubble(s, x + 46, y + 14, 130, 58, (x + 94, round(y + 236 - (h - 26) * 1.02)), (words,), size=34)
    s.save('03', lang, t['chain'])

    # 4: much too large
    s = Sheet(700, 430)
    room(s, 0, 280, window=(110, 120))
    for i in range(4):
        s.rect(590 + 36 * i, 330 - 30 * i, 180, 32, '#b98a55', DARK, 2)
    s.add(zita(352, 392, 2.3, 1))
    s.path('M352 372 Q392 376 428 386 Q446 394 440 402 H330 Z', fill='#c98f4e', stroke=INK, width=2.2)
    legs = 'M384 340 V384 M403 340 V384'
    s.path(legs, stroke=INK, width=18.4)
    s.path(legs, stroke='#e9e5da', width=11.5)
    s.add(bag(300, 403, 1.12, str(WHISPERS[2]), .25, 124, 130))
    s.add(kit.person('alice', 74, 400, 1.3, 1, 8), mouth(74, 400, 1.3, 1, 104, 'sad'), kit.person('oliver', 176, 408, 1.3, 1, 30))
    s.save('04', lang, t['large'])

    # 5: the three steps
    s = Sheet(700, 330)
    place = lambda n: (round(60 + (n - 3400) * .98, 1), 262)                       # noqa: E731
    s.line(36, 262, 674, 262, INK, 3)
    for n in range(3400, 4001, 100):
        s.line(place(n)[0], 252, place(n)[0], 272, INK, 2.6)
        s.text(place(n)[0], 304, str(n), size=22, bold=n in WHISPERS)
    coats = [v[1]['coat'] for v in VISITORS]

    def hop(u, v, y, high, colour):
        s.path(f'M{u} {y} Q{(u + v) / 2} {y - high} {v} {y - 3}', stroke=colour, width=5)
        s.poly([(v, y + 1), (v - 17, y - 7), (v - 5, y - 20)], fill=colour)
    a, b, c, d = (place(n)[0] for n in (NUMBER, *WHISPERS))
    hop(b, c, 252, 60, coats[1])
    hop(c, d, 252, 150, coats[2])
    s.poly([(a + .5, 256), (72, 152), (150, 158)], fill='#fffdf7', stroke=DARK, width=2)
    s.add(f'<circle cx="112" cy="90" r="82" fill="#fffdf7" stroke="{DARK}" stroke-width="4"/>')
    s.line(36, 100, 188, 100, INK, 3)
    for u, n in ((76, NUMBER), (148, WHISPERS[0])):
        s.line(u, 91, u, 109, INK, 2.6)
        s.text(u, 134, str(n), size=22, bold=True)
    hop(76, 148, 90, 56, coats[0])
    s.save('05', lang, t['steps'])

    # 6: back to the number itself
    s = Sheet(700, 360)
    place = lambda n: (round(90 + (n - 3000) * .52, 1), 300)                       # noqa: E731
    s.line(50, 300, 650, 300, INK, 3)
    for n in range(3000, 4001, 100):
        u, big_one = place(n)[0], n % 500 == 0
        s.line(u, 288 if big_one else 293, u, 312 if big_one else 307, INK, 3 if big_one else 2)
        if big_one:
            s.text(u, 342, str(n), size=24, bold=True)
    s.line(place(3500)[0], 120, place(3500)[0], 284, '#a59a86', 2, '6 6')
    s.line(40, 192, 146, 192, WOOD, 7)
    s.line(534, 192, 676, 192, WOOD, 7)
    s.add(bag(92, 190, .9, '3000', 1, 104, 110), bag(604, 190, 1.1, '4000', 1, 124, 130))
    x = place(NUMBER)[0]
    ways(s, place, NUMBER, 3000, 4000, drop=246, size=24)
    s.line(x, 256, x, 300, DARK, 2, '4 5')
    s.dot(x, 300, NEAR, 6)
    slip(s, x - 24, 150, NUMBER, 30)
    s.line(x - 6, 176, x, 232, DARK, 2)
    s.save('06', lang, t['twoways'])

    # 7: about four thousand of what?
    s = Sheet(700, 430)
    room(s, 0, 270, window=(90, 100))
    for _, peeled, x0 in ((-1, True, 152), (1, False, 548)):
        for r in range(11):
            for i in range(11 - r):
                s.add(potato(round(x0 + (i - (10 - r) / 2) * 25, 1), 400 - r * 17, 1.0, (i * 41 + r * 67) % 70 - 35, peeled))
    s.add(guest('tibor', 344, 408, 1.55, 1, -8), potato(438, 232, 1.0, 20, False))
    tube(s, [(412, 70), (378, 70), (378, -60), (390, -60)], .8, clips=False)
    s.save('07', lang, t['potatoes'])

    # 8: at home
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#eadcc4')
    coats = ('#2f6f8f', '#7a4a72', '#4d7c5a', '#b8501e', '#d9a41c')
    for i, coat in enumerate(coats):
        x = 60 + i * 142
        s.add(kit.person((('oliver', 'alice')[i % 2], dict(coat=coat, hair=('#8a5a2b', '#2f2320', '#2f2320', '#a8492e', '#5a4632')[i])), x, 284, 1.3, 1, 20 if i else -20))
        if i:
            bubble(s, x - 46, 22, 112, 56, (x + 20, 186 if i % 2 == 0 else 200), (), size=30)
    slip(s, 84, 50, HOME, 32, -3)
    s.save('08', lang, t['home'])


both(draw, TEXT)
