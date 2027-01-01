"""The pictures of S1 7.2: ten new posts, a small plate over the 0, and the plate after nineteen.

The jetty is drawn by figs/landing.py with the posts 0 to 20. Each number of the new posts is the plate 10 with one small plate over its 0.
"""
import sys
from pathlib import Path

import kit
from landing import CREAM, DARK, GOLD, INK, RUST, ferry, jetty, jump
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from quay import fish, plate, sea_side, seats, sitting, stool, water  # noqa: E402

OLD, LAST = 10, 20
SMALL = list(range(1, 10))
NEW = [OLD + n for n in SMALL]
assert NEW == list(range(11, 20)) and LAST == OLD + OLD == NEW[-1] + 1
assert [str(n) for n in NEW] == ['1' + str(k) for k in SMALL]                     # the small plate covers the 0 of the 10
assert '1' + str(OLD) == '110' != str(LAST)                                       # Oliver's plate for the last post

TEXT = {
    'en': dict(bare='The jetty from the side: ten old posts behind the shore have numbers, ten new posts have none, and the professor sits at post 10', hang='A small plate with a 1 goes over the 0 of the plate 10', three='Alice jumps along the jetty from post 10, one jump for each post, up to post 19 where the professor sits',
               wide='Oliver stands beside the last post; his small plate with a 10 hangs over the 0 of the plate 10 and sticks out at the side', two='Two full ferries seen from above', all='The jetty with the numbers 0 to 20; the professor fishes at 20, and five fish swim near the shore',
               home='Twenty slips of paper with the numbers 1 to 20 lie in a long row, and a sock with two button eyes walks beside them'),
    'vi': dict(bare='Cầu tàu nhìn ngang: các cột cũ có số đến 10, mười cột mới chưa có số, giáo sư ngồi ở cột số 10', hang='Tấm biển con số 1 treo đè lên số 0 của biển số 10', three='Giáo sư giật mình trên ghế, Oliver đứng ở cột bên cạnh vẫy tay',
               wide='Oliver đứng cạnh cột cuối; tấm biển con số 10 của cậu treo đè lên số 0 của biển số 10 và thò ra ngoài', two='Hai con đò kín chỗ nhìn từ trên xuống', all='Cầu tàu có đủ số từ 0 đến 20; giáo sư câu cá ở cột 20, năm con cá bơi gần bờ',
               home='Hai mươi mảnh giấy ghi số từ 1 đến 20 xếp thành một dãy dài, một chiếc tất có hai mắt đi bên cạnh'),
}


def draw(lang, t, num):
    # 1: bare posts
    s = Sheet(700, 360)
    sea_side(s, 226)
    at = jetty(s, 32, 210, 31.6, LAST, labels=set(range(OLD + 1)), size=17)
    s.add(sitting(at(10), 210, .78), kit.person('alice', at(3), 210, .8, 1, 10), kit.person('oliver', at(6), 210, .8, 1, -10))
    s.add(plate(at(8), 198, '', .36, width=92), plate(at(8) + 2, 193, '', .36, width=92), plate(at(8) - 1, 186, '10', .36))
    s.save('01', lang, t['bare'])

    # 2: the small plate goes over the 0
    s = Sheet(700, 300)
    sea_side(s, 244)
    for x in (120, 350, 580):
        s.rect(x - 13, 60, 26, 240, DARK, r=4)
    s.add(plate(120, 130, '10', 1.7), plate(350, 130, '10', 1.7), plate(412, 88, '1', 1.7, GOLD, 16))
    s.add(plate(580, 130, '10', 1.7), plate(580 + 36, 130, '1', 1.7, GOLD))
    for x in (218, 448):
        s.path(f'M{x} 218 h34', stroke=RUST, width=6, opacity=0, extra='stroke-linecap="round"')
        s.poly([(x + 52, 218), (x + 32, 207), (x + 32, 229)], fill=RUST)
    s.save('02', lang, t['hang'])

    # 3: English: the jumps. Vietnamese: the professor is startled
    s = Sheet(700, 360)
    sea_side(s, 226)
    if lang == 'en':
        at = jetty(s, 40 - 59 * OLD, 214, 59, LAST, labels={OLD, *NEW}, size=25, shore=False)
        for n in NEW:
            jump(s, at(n - 1) + 5, at(n) - 5, 208, 20)
        s.add(kit.person('alice', at(13.5), 168, .95, 1, 40), sitting(at(19), 214, .84))
    else:
        at = jetty(s, 40 - 59 * OLD, 214, 59, LAST, labels=set(range(OLD, 16)), size=25, shore=False)
        s.add(kit.person('oliver', at(14) - 12, 214, 1, 1, 50), kit.cat(at(11), 214, .9, '#26241f'))
        s.add(stool(at(15), 214), kit.person('abel', at(15) + 6, 186, 1, 1, 64))
        for dx, dy in ((-34, -150), (-44, -122), (40, -158)):
            s.line(at(15) + dx, 186 + dy, at(15) + dx * 1.45, 186 + dy * 1.1, RUST, 4)
        s.line(at(17), 196, at(18) + 20, 96, DARK, 5)
        s.add(f'<path d="M{at(18) + 20} 96 q30 40 4 70 t6 60" fill="none" stroke="{INK}" stroke-width="1.5"/><circle cx="{at(18) + 30}" cy="228" r="7" fill="#cf4a3c"/>')
    s.save('03', lang, t['three'])

    # 4: the plate that is too wide
    s = Sheet(700, 340)
    sea_side(s, 276)
    s.rect(330, 60, 36, 280, DARK, r=5)
    s.rect(0, 262, 420, 18, '#b98f5e', DARK, 2)
    s.add(plate(348, 130, '10', 2.1), plate(348 + 42 * 2.1 / 2 + 47, 130, '10', 2.1, GOLD, 2))
    s.add(kit.person('oliver', 170, 262, 1.35, 1, 28), kit.cat(66, 262, 1.1, '#26241f'))
    s.save('04', lang, t['wide'])

    # 5: two tens
    s = Sheet(700, 190)
    water(s)
    for x, first in ((18, 1), (362, 11)):
        people = {i: first + i - 1 for i in range(1, 11)}
        ferry(s, x, 12, .97, people, seats(people))
    s.save('05', lang, t['two'])

    # 6: the whole jetty
    s = Sheet(700, 360)
    sea_side(s, 226)
    at = jetty(s, 32, 210, 31.6, LAST, size=17)
    s.add(kit.person('alice', at(13), 210, .8, 1, -30), kit.person('oliver', at(15), 210, .8, 1, 20), kit.cat(at(3), 210, .8, '#26241f'))
    s.add(stool(at(20) - 4, 210, .78), sitting(at(20) - 4, 210, .78, 1, 14, rod=False), f'<path d="M{at(20) + 20} 128 L692 104 V250" fill="none" stroke="{DARK}" stroke-width="2.6"/><circle cx="691" cy="252" r="5" fill="#cf4a3c"/>')
    for x, y, look in ((at(2) + 16, 290, 1), (at(4) + 14, 314, -1), (at(5) + 18, 284, 1), (at(7) + 10, 322, 1), (at(8) + 14, 288, -1)):
        s.add(fish(x, y, .78, look))
    s.save('06', lang, t['all'])

    # 7: now you
    s = Sheet(700, 270)
    s.rect(0, 0, 700, 270, '#ecd2a8')
    for y in (44, 88, 212, 256):
        s.line(0, y, 700, y, '#dcb98a', 2)
    for n in range(1, 21):
        x = 36 + 33 * (n - 1) - 14 + 14
        s.rect(x - 14, 128, 28, 70, CREAM if n != OLD else '#f6dfae', INK, 1.6, r=3)
        s.text(x, 170, str(n), size=19, bold=True)
    s.add(f'<g transform="translate(412 108)" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"><path d="M-16 8 V-44 Q-16 -62 4 -62 H26 Q44 -62 42 -46 Q40 -34 22 -34 Q14 -34 14 -24 V8 Z" fill="#8161ab"/><path d="M-16 2 H14" stroke="#fff" stroke-width="5"/>'
          '<circle cx="8" cy="-50" r="4.5" fill="#fff"/><circle cx="22" cy="-50" r="4.5" fill="#fff"/><path d="M8 -50 h.1 M22 -50 h.1" stroke-width="3.4" stroke-linecap="round"/></g>')
    s.save('07', lang, t['home'])


both(draw, TEXT)
