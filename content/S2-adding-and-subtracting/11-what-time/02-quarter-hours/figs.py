"""The pictures of S2 11.2: crumbs at a quarter to five, and a paper plate that is folded in four.

The times are data. The asserts say which number the short hand has passed and how many quarters the long hand has done.
"""
from math import cos, pi, sin

import kit
from lane import DARK, GOLD, INK, RUST, WOOD, guest, lane, tower, town_clock
from sheet import Sheet, both

QUARTER = 15
assert 4 * QUARTER == 60 and QUARTER == 3 * 5                                  # four quarters in the hour, and three numbers in a quarter
TEA, CAME = (3, 45), (4, 45)
assert 4 * 60 - (TEA[0] * 60 + TEA[1]) == QUARTER                              # a quarter to four
assert (CAME[0] - TEA[0]) * 60 + CAME[1] - TEA[1] == 60                        # Oliver is an hour late
EARLY = (3, 30)
assert TEA[0] == EARLY[0] and TEA[1] - EARLY[1] == QUARTER                     # the next day he is a quarter of an hour early
DONE = '#f6d77a'


def spot(cx, cy, r, turn):
    return cx + r * sin(2 * pi * turn), cy - r * cos(2 * pi * turn)


def sector(s, cx, cy, r, a, b, colour, dash=''):
    """The part of the plate between two turns from 0 to 1."""
    (x1, y1), (x2, y2) = spot(cx, cy, r, a), spot(cx, cy, r, b)
    s.path(f'M{cx} {cy} L{x1:.1f} {y1:.1f} A{r} {r} 0 {int(b - a > .5)} 1 {x2:.1f} {y2:.1f} Z', fill=colour, stroke=RUST if dash else None, width=3, extra=f'stroke-dasharray="{dash}"' if dash else '')


def plate(s, cx, cy, r, hour=None, minute=0, done=0, missing=False, folds=True):
    """A paper plate as a clock. done: how many quarters are yellow. missing: the last quarter has a broken edge."""
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2.4"/>')
    if done:
        for q in range(done):
            sector(s, cx, cy, r * .93, q / 4, (q + 1) / 4, DONE)
    if missing:
        sector(s, cx, cy, r * .93, .75, 1, '#fff', '8 7')
    s.ring(cx, cy, r * .93, colour='#cfc8b8', width=1.6, dash='')
    if folds:
        for a in (0, 1, 2, 3):
            s.line(cx, cy, *spot(cx, cy, r * .62, a / 4), '#a79c86', 3, '9 6')          # the fold leaves the number free
            s.line(*spot(cx, cy, r * .91, a / 4), *spot(cx, cy, r * .99, a / 4), '#a79c86', 3)
    size = round(r * .2)
    for n in range(1, 13):
        x, y = spot(cx, cy, r * .78, n / 12)
        s.add(f'<text x="{x:.1f}" y="{y + size * .36:.1f}" font-size="{max(size, 18)}" font-weight="600" text-anchor="middle" fill="{INK}" stroke="#fff" stroke-width="5" stroke-opacity=".75" paint-order="stroke">{n}</text>')
    if hour:
        s.line(cx, cy, *spot(cx, cy, r * .6, minute / 60), INK, r * .055)
        for colour, width in (('#fff', .15), (RUST, .1)):                     # the short hand lies on top, so nothing hides it
            s.line(cx, cy, *spot(cx, cy, r * .4, (hour % 12 + minute / 60) / 12), colour, r * width)
        s.dot(cx, cy, GOLD, r * .07)


def dish(x, y, cake):
    g = f'<ellipse cx="{x}" cy="{y}" rx="36" ry="9" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    if cake:
        return g + f'<path d="M{x - 22} {y - 3} V{y - 26} Q{x} {y - 34} {x + 22} {y - 26} V{y - 3} Q{x} {y + 4} {x - 22} {y - 3} Z" fill="#d99a4a" stroke="{DARK}" stroke-width="2"/><path d="M{x - 22} {y - 26} Q{x} {y - 34} {x + 22} {y - 26} Q{x + 18} {y - 16} {x + 10} {y - 20} Q{x + 2} {y - 12} {x - 6} {y - 20} Q{x - 16} {y - 14} {x - 22} {y - 26} Z" fill="#fff6e2" stroke="{DARK}" stroke-width="1.6"/>'
    if cake is None:                                                      # clean, nothing left
        return g
    return g + ''.join(f'<circle cx="{x + a}" cy="{y + b}" r="{c}" fill="#a86a2c"/>' for a, b, c in ((-20, -1, 2.6), (-9, 2, 2), (0, -3, 2.8), (11, 1, 2.2), (20, -2, 2.5)))


def tea_table(s, x, y, w, cakes):
    """A table with a cloth, a pot and three plates. y is the top. cakes: for each plate, is there a cake on it?"""
    for a in (x + 16, x + w - 16):
        s.line(a, y, a, y + 74, DARK, 8)
    s.path(f'M{x} {y - 5} H{x + w} V{y + 30} q-14 12 -28 0 ' + 'q-14 12 -28 0 ' * (w // 28 - 1) + 'Z', fill='#f7f3e8', stroke=INK, width=2)
    for i, cake in enumerate(cakes):
        s.add(dish(x + 46 + i * 78, y - 8, cake))
    px = x + w - 38
    s.add(f'<path d="M{px - 24} {y - 8} Q{px - 32} {y - 42} {px} {y - 44} Q{px + 30} {y - 42} {px + 22} {y - 8} Z" fill="#3f78b5" stroke="{INK}" stroke-width="2"/><path d="M{px - 27} {y - 26} q-14 -2 -16 -16" fill="none" stroke="#3f78b5" stroke-width="7" stroke-linecap="round"/><circle cx="{px}" cy="{y - 48}" r="5" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/>')


def foot_of_tower(s, hour, minute):
    """The lower part of the tower fills the left side, so that the clock is large and has its numbers."""
    lane(s, 190)
    s.path('M0 0 H262 L272 446 H0 Z', fill='#e8d6b4', stroke=DARK, width=3)
    for i, y in enumerate(range(34, 446, 46)):
        s.line(0, y, 262 + y / 45, y, '#d3bd92', 2)
        for x in range(36 + 42 * (i % 2), 262, 84):
            s.line(x, y, x, y + 46, '#d3bd92', 2)
    s.path('M90 446 V372 Q131 322 172 372 V446 Z', fill=WOOD, stroke=DARK, width=3)
    s.add(town_clock(131, 158, 116, hour, minute))


def daisy(x, y):
    return f'<path d="M{x} {y} q3 -14 0 -28" fill="none" stroke="#5f8f3a" stroke-width="3.4"/>' + ''.join(f'<circle cx="{x + 7 * cos(a * pi / 3):.1f}" cy="{y - 34 + 7 * sin(a * pi / 3):.1f}" r="4.6" fill="#fff" stroke="{INK}" stroke-width="1"/>' for a in range(6)) + f'<circle cx="{x}" cy="{y - 34}" r="4.6" fill="{GOLD}"/>'


TEXT = {
    'en': dict(crumbs='A tea table at the foot of the clock tower. Three plates have only crumbs. Rosamund and Alice stand behind the table, and Oliver comes with a daisy', five='The clock of the tower: the long hand is at the 9, and the short hand is between the 4 and the 5',
               folds='A paper plate with twelve numbers and two folds that cross in the middle. Both hands show three o\'clock', three='Three paper plates A, B and C. One quarter is yellow on A, two quarters on B and three quarters on C. The short hand creeps from the 3 towards the 4',
               both='Two paper plates A and B. On both the long hand is at the 9. On A the short hand is a little before the 4, on B it is a little before the 5',
               early='Oliver stands beside the tea table. The clock of the tower shows half past three. A cake stands on each of three plates, and the cat sits under the table', now='The same table. Now the long hand is at the 9, and the short hand is a little before the 4. Oliver holds a piece of cake, and his plate is empty', fold='A paper plate in three steps: whole, folded once and folded twice. Then it lies open again and has two folds'),
    'vi': dict(crumbs='Bàn trà dưới chân tháp đồng hồ. Ba chiếc đĩa chỉ còn vụn bánh. Bà Rosamund và Alice đứng sau bàn, Oliver cầm bông cúc đi tới', five='Đồng hồ trên tháp: kim dài ở số 9, kim ngắn ở giữa số 4 và số 5',
               folds='Một chiếc đĩa giấy có mười hai số và hai nếp gập cắt nhau ở giữa. Hai kim chỉ 3 giờ đúng', three='Ba chiếc đĩa giấy A, B, C. Đĩa A có một phần màu vàng, đĩa B hai phần, đĩa C ba phần. Kim ngắn nhích từ số 3 về phía số 4',
               both='Hai chiếc đĩa giấy A và B. Trên cả hai đĩa, kim dài đều ở số 9. Ở đĩa A, kim ngắn sắp tới số 4, ở đĩa B, kim ngắn sắp tới số 5',
               early='Oliver đứng cạnh bàn trà. Đồng hồ trên tháp chỉ 3 giờ rưỡi. Trên bàn có ba đĩa, đĩa nào cũng có bánh, chú mèo ngồi dưới gầm bàn', now='Vẫn bàn trà ấy. Bây giờ kim dài ở số 9, kim ngắn sắp tới số 4. Oliver cầm miếng bánh, đĩa của cậu đã trống', fold='Chiếc đĩa giấy qua từng bước: để nguyên, gập một lần, gập hai lần, rồi mở ra thấy hai nếp gập'),
}


def draw(lang, t, num):
    # 1: only crumbs
    s = Sheet(700, 470)
    lane(s, 190)
    s.add(tower(120, 430, 1.25, *CAME))
    s.add(guest('rosamund', 300, 375, 1.1, 1), kit.person('alice', 395, 375, 1.1, 1, 62))
    s.add(f'<path d="M397 284 L412 268 L426 275 L420 300 L402 302 Z" fill="#fffdf7" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>')                # she wipes her mouth
    tea_table(s, 240, 350, 308, (False, False, False))
    s.add(daisy(583, 340), kit.person('oliver', 625, 440, 1.1, -1, 12))
    s.save('01', lang, t['crumbs'])

    # 2: the clock when he comes
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#e8d6b4')
    for y in range(0, 400, 50):
        s.line(0, y, 700, y, '#d3bd92', 2)
    s.add(town_clock(350, 200, 168, *CAME))
    s.save('02', lang, t['five'])

    # 3: the plate with its folds
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#cba06b')
    plate(s, 350, 200, 175, 3, 0)
    s.save('03', lang, t['folds'])

    # 4: one, two, three parts
    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, '#cba06b')
    for i, name in enumerate('ABC'):
        x = 120 + 230 * i
        plate(s, x, 122, 108, 3, QUARTER * (i + 1), done=i + 1)
        s.text(x, 272, name, size=28, bold=True)
    s.save('04', lang, t['three'])

    # 5: the same long hand, another short hand
    s = Sheet(700, 380)
    s.rect(0, 0, 700, 380, '#cba06b')
    for x, name, time in ((180, 'A', CAME), (520, 'B', TEA)):
        plate(s, x, 165, 148, *time)
        s.text(x, 360, name, size=32, bold=True)
    s.save('05', lang, t['both'])

    # 6: the next day
    s = Sheet(700, 470)
    foot_of_tower(s, *EARLY)
    s.add(kit.person('oliver', 648, 440, 1.1, -1))
    s.add(guest('rosamund', 400, 375, 1.1, 1))
    tea_table(s, 292, 350, 308, (True, True, True))
    s.add(kit.cat(450, 446, .8))
    s.save('06', lang, t['early'])

    # 7: a quarter to four, and a piece of cake for Oliver
    s = Sheet(700, 470)
    foot_of_tower(s, *TEA)
    s.add(guest('rosamund', 400, 375, 1.1, 1))
    tea_table(s, 292, 350, 308, (True, True, None))
    s.add(kit.person('oliver', 648, 440, 1.1, -1, 25))
    s.add(f'<g transform="translate(602 355) scale(.62)">{dish(0, 0, True).split("/>", 1)[1]}</g>')
    s.add(kit.cat(450, 446, .8))
    s.save('07', lang, t['now'])

    # 8: folding
    s = Sheet(700, 210)
    s.rect(0, 0, 700, 210, '#cba06b')
    r, y = 76, 105
    s.add(f'<circle cx="90" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2.4"/><circle cx="90" cy="{y}" r="{r * .86:.0f}" fill="none" stroke="#cfc8b8" stroke-width="2"/>')
    s.path(f'M{200} {y + 38} a{r} {r} 0 0 1 {2 * r} 0 Z', fill='#fff', stroke=INK, width=2.4)
    s.line(202, y + 44, 350, y + 44, INK, 2.4)
    s.path(f'M{400} {y + 38} a{r} {r} 0 0 1 {r} {-r} V{y + 38} Z', fill='#fff', stroke=INK, width=2.4)
    s.path(f'M{400} {y + 44} H{r + 406} V{y - 32}', stroke=INK, width=2.4, opacity=0)
    s.add(f'<circle cx="600" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2.4"/>')
    s.line(600 - r, y, 600 + r, y, '#a79c86', 3, '9 6')
    s.line(600, y - r, 600, y + r, '#a79c86', 3, '9 6')
    for x in (172, 362, 490):
        s.arrow(x, y, x + 24, y, INK, 4, head=13)
    s.save('08', lang, t['fold'])


both(draw, TEXT)
