"""The pictures of S1 7.1: thirteen people, three ferries, and a board with the right number.

WAITING has each person once. English and Vietnamese have another wrong number on the board, and the boats come from that number.
"""
import sys
from pathlib import Path

import kit
from landing import CREAM, DARK, INK, RUST, cloud, ferry, ferry_side, guest, harbour, rope, rope_ring, seat, waves
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from quay import COLOURS, board, crossing, hat, peg, rowing_side, rowing_top, seats, steers, table, walker, water  # noqa: E402

WAITING = list(range(1, 14))
WRONG = {'en': 31, 'vi': 30}
FULL = WAITING[:10]
REST = WAITING[10:]
assert len(WAITING) == len(set(WAITING)) == 13 and len(FULL) == 10 and len(REST) == 3
assert divmod(len(WAITING), 10) == (1, 3)
assert divmod(WRONG['en'], 10) == (3, 1) and divmod(WRONG['vi'], 10) == (3, 0)     # three ferries, and a small boat only in English

GUESTS = ('shoes', 'bucket', 'hat', 'professor')                                  # Vietnamese: who sits in the empty ferry
assert 10 - len(GUESTS) == 6

TEXT = {
    'en': dict(crowd='A crowd of people in hats waits on the landing, Oliver has an empty board, and Carla stands far away on the other side of the water beside three ferries and a small red rowing boat', board='Carla looks over the water at Oliver, who holds up a board with 31',
               come='Carla brings three ferries and a small rowing boat on a rope', above='The boats from above: the first ferry is full and Carla stands at its end, three people sit in the second, and the third ferry and the rowing boat are empty',
               right='A rope goes from the 1 of 13 to the full ferry, and another one from the 3 to the three people in the next ferry', many='For 31 people there are three full ferries and one more person in the rowing boat',
               end='Professor Abel sits in the rowing boat and fishes', home='Ten clothes pegs lie on a tray with ten squares, and three pegs and an empty sheet of paper lie beside it'),
    'vi': dict(crowd='Một đám đông đội mũ đứng chờ ở bến, Oliver có tấm bảng trống, còn bác Carla đứng tít bên kia, cạnh ba con đò', board='Bác Carla nhìn sang bên này, Oliver giơ tấm bảng ghi số 30',
               come='Bác Carla dắt theo ba con đò nối nhau bằng dây', above='Nhìn từ trên xuống: đò thứ nhất kín chỗ và có bác Carla đứng ở cuối, đò thứ hai có ba người, đò thứ ba trống không',
               right='Một sợi dây nối chữ số 1 của số 13 với con đò đầy, sợi kia nối chữ số 3 với ba người ở đò sau', many='Ba mươi người ngồi kín ba con đò',
               end='Giáo sư Abel ngồi câu trên con đò trống; đôi giày, cái xô và cái mũ rơm của ông mỗi thứ ngồi một ghế', home='Mười cái kẹp quần áo nằm trên khay mười ô, ba cái nữa và một tờ giấy trắng nằm bên cạnh'),
}


def draw(lang, t, num):
    en = lang == 'en'
    # 1: the crowd
    s = Sheet(700, 480)
    crossing(s, 232)
    s.add(guest('carla', 560, 104, .5, -1), ferry_side(470, 126, .34), ferry_side(360, 126, .34), ferry_side(250, 126, .34))
    if en:
        s.add(rowing_side(148, 128, .6))
    board(s, 24, 246, 128, 88, legs=60)
    s.add(kit.person('oliver', 90, 466, 1, 1, 60), kit.person('alice', 166, 466, 1, 1, 5))
    places = [(214 + 74 * i, 342) for i in range(7)] + [(262 + 76 * i, 464) for i in range(6)]
    for n, (x, y) in zip(WAITING, places, strict=True):
        s.add(walker(x, y, .98, n, -1))
    s.save('01', lang, t['crowd'])

    # 2: what Carla reads
    s = Sheet(700, 400)
    crossing(s, 300)
    s.add(kit.person('alice', 110, 104, .62, 1))
    s.add(kit.person('oliver', 190, 104, .62, 1, 70))
    board(s, 210, 14, 128, 84, str(WRONG[lang]), 66)
    for k, c in enumerate(WAITING):
        s.add(walker(380 + 25 * k, 104, .5, c, -1))
    for x in (76, 212, 348) if en else (96, 260, 424):
        s.add(ferry_side(x, 274, .5 if en else .6))
    if en:
        s.add(rowing_side(469, 276, .8))
    s.add(guest('carla', 580, 392, 1.72, -1, 46))
    s.save('02', lang, t['board'])

    # 3: the boats come
    s = Sheet(700, 400)
    harbour(s, sun=(540, 44))
    s.add(kit.person('oliver', 62, 172, .74, 1, -50), kit.person('alice', 642, 172, .74, -1, -50))
    for i, n in enumerate(WAITING):
        s.add(walker(108 + 40 * i, 172, .78, n))
    at = [110, 282, 454, 604] if en else [130, 345, 560]
    k = .56 if en else .66
    for a, b in zip(at, at[1:], strict=False):
        rope(s, f'M{a + 118 * k} 326 Q{(a + b) / 2} 350 {b - (118 * k if b < 600 else 50)} 326', .6)
    s.add(guest('carla', at[0] - 30, 336, .8, -1, 20), f'<path d="M{at[0] - 2} 262 L{at[0] - 96} 384" stroke="{DARK}" stroke-width="5" stroke-linecap="round"/>')
    for x in at[:3]:
        s.add(ferry_side(x, 340, k))
    if en:
        s.add(rowing_side(at[3], 340, .84))
    s.save('03', lang, t['come'])

    # 4: who sits where
    s = Sheet(700, 360)
    water(s)
    who = {i + 1: n for i, n in enumerate(FULL)}, {i + 1: n for i, n in enumerate(REST)}
    assert sum(map(len, who)) == len(WAITING)
    ferry(s, 18, 12, .97, who[0], seats(who[0]))
    ferry(s, 362, 12, .97, who[1], seats(who[1]))
    steers(s, 18, 12, .97)
    ferry(s, 18 if en else 190, 188, .97)
    if en:
        s.add(rowing_top(500, 270, 1.1))
    s.save('04', lang, t['above'])

    # 5: the right number
    s = Sheet(700, 360)
    water(s)
    ferry(s, 18, 12, .97, who[0], seats(who[0]))
    ferry(s, 362, 12, .97, who[1], seats(who[1]))
    steers(s, 18, 12, .97)
    x, y = seat(362, 12, 2, .97)
    rope_ring(s, x, y, 84, 25, .7)
    rope(s, 'M324 246 C324 200 180 226 180 172', .8)
    rope(s, f'M376 246 C376 196 {x} 220 {x} {y + 27}', .8)
    board(s, 262, 236, 176, 112, '13', 92)
    s.save('05', lang, t['right'])

    # 6: the crowd for the wrong number
    s = Sheet(700, 360)
    water(s)
    crowd = list(range(1, WRONG[lang] + 1))
    groups = [crowd[i:i + 10] for i in range(0, len(crowd), 10)]
    assert [len(g) for g in groups] == ([10, 10, 10, 1] if en else [10, 10, 10])
    for (x, y), g in zip(((18, 12), (362, 12), (18 if en else 190, 188)), groups, strict=False):
        faces = {i + 1: n for i, n in enumerate(g)}
        ferry(s, x, y, .97, faces, seats(faces))
    if en:
        s.add(rowing_top(440, 282, 1.1, hat(440, 282, 1.1, groups[3][0])))
    board(s, *((556, 220, 124, 88) if en else (30, 230, 124, 88)), str(WRONG[lang]), 64)
    s.save('06', lang, t['many'])

    # 7: the professor and the empty boat
    s = Sheet(700, 340)
    if en:
        s.rect(0, 0, 700, 340, '#fdeccb')
        s.dot(120, 92, '#f6b65c', 40)
        s.add(cloud(520, 60, .9))
        s.rect(0, 190, 700, 150, '#9dcbd8')
        waves(s, [(60, 230), (180, 300), (420, 316), (590, 236), (520, 290), (30, 320)])
        s.add(kit.person('abel', 330, 284, 1.25, 1, 20))
        s.line(390, 158, 540, 76, DARK, 5)
        s.line(540, 76, 540, 244, INK, 1.4)
        s.dot(540, 248, '#cf4a3c', 8)
        s.add(rowing_side(330, 262, 2.1))
    else:
        water(s)
        ferry(s, 90, 26, 1.58)
        shoes, bucket, straw, (x, y) = (seat(90, 26, n, 1.58) for n in range(1, 1 + len(GUESTS)))
        for side in (-1, 1):
            s.add(f'<g transform="translate({shoes[0] + 9 * side} {shoes[1]}) rotate({6 * side})" stroke="{INK}" stroke-width="1.8"><path d="M-7 15 Q-9 -2 -6 -12 Q0 -21 6 -12 Q9 -2 7 15 Q0 20 -7 15 Z" fill="#6b4a32"/><ellipse cy="8" rx="4.6" ry="6" fill="{INK}"/></g>')
        s.add(f'<g transform="translate({bucket[0]} {bucket[1]})" stroke="{INK}" stroke-width="2"><circle r="21" fill="#8fa3ad"/><circle r="15" fill="#dfe7ea"/><path d="M-21 0 Q0 30 21 0" fill="none" stroke-width="2.6"/></g>')
        s.add(f'<g transform="translate({straw[0]} {straw[1]})" stroke="{INK}" stroke-width="1.8"><circle r="25" fill="#e6c774"/><circle r="13" fill="#e6c774" stroke="{RUST}" stroke-width="5"/><circle r="10" fill="#eed48e" stroke-width="1"/></g>')
        s.line(x + 16, y + 10, 566, 284, DARK, 5)
        s.add(f'<path d="M566 284 Q600 268 616 286" fill="none" stroke="{INK}" stroke-width="1.6"/><circle cx="618" cy="291" r="8" fill="#cf4a3c" stroke="{INK}"/>')
        s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale(1.5)" stroke="{INK}" stroke-width="1.4"><ellipse cy="5" rx="21" ry="11" fill="#6b5b8c"/><circle r="12" fill="{kit.SKIN}"/>'
              '<path d="M-12 1 C-17 -12 -6 -17 0 -14 C6 -17 17 -12 12 1 C8 -6 -8 -6 -12 1 Z" fill="#e9e6de"/><circle cx="-4.5" cy="4" r="3.4" fill="none"/><circle cx="4.5" cy="4" r="3.4" fill="none"/></g>')
    s.save('07', lang, t['end'])

    # 8: now you
    s = Sheet(700, 330)
    table(s)
    s.rect(70, 62, 360, 196, '#c3d0d6', INK, 2.5, r=16)
    s.rect(84, 76, 332, 168, CREAM, INK, 1.5, r=4)
    for i in range(10):
        row, column = divmod(i, 5)
        s.rect(84 + 66.4 * column, 160 - 84 * row, 66.4, 84, 'none', INK, 1.5)
        s.add(peg(84 + 66.4 * (column + .5), 160 - 84 * row + 42, 1, COLOURS[(i * 3 + row) % 5]))
    for (x, y, a), i in zip(((470, 112, 12), (522, 190, -20), (574, 108, 8)), range(3), strict=True):
        s.add(peg(x, y, 1, COLOURS[i], a))
    s.add('<g transform="translate(610 210) rotate(8)"><rect x="-48" y="-34" width="96" height="72" fill="#fff" stroke="#8a8a8a" stroke-width="1.5"/></g>', '<g transform="translate(622 212) rotate(-30)"><rect x="-44" y="-5" width="76" height="10" fill="#edc03e" stroke="#3b3a36" stroke-width="1.5"/><path d="M32 -5 L48 0 L32 5 Z" fill="#f0cba8" stroke="#3b3a36" stroke-width="1.5"/></g>')
    s.save('08', lang, t['home'])


both(draw, TEXT)
