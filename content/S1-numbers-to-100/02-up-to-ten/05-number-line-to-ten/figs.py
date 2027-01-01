"""The pictures of S1 2.5: the jetty with the posts 0 to 10, two strings, and two ways to count four jumps.

The shore is at the left, and the post at the shore is 0. All steps are equal.
"""
import kit
from landing import CREAM, DARK, INK, RUST, bucket, cloud, jetty, jump, waves
from sheet import Sheet, both

LAST, NOTE = 10, 4                                                                 # the note says: four jumps from the shore
LUNCH = NOTE                                                                       # no jump is said at the 0
PAPER = NOTE - 1                                                                   # Oliver says "one" before the first jump, so he makes one jump less
STRINGS = [PAPER, LUNCH]
SHOES = 8
SAID, COUNTED = [1, 2, 3, 4], [0, 1, 2, 3, 4]                                      # what is said at the posts: by Oliver, and by Alice (the 0 in her head)

assert STRINGS == [3, 4] and LUNCH - PAPER == 1
assert (len(SAID) - 1, len(COUNTED) - 1) == (PAPER, LUNCH) and SAID[-1] == COUNTED[-1] == NOTE
assert sum(1 for said in range(2, NOTE + 1)) == PAPER                              # he says 2, 3 and 4 in the air
assert SHOES not in (LAST + 1, NOTE, PAPER, len(STRINGS))


def coast(s, y, water=60):
    """Sky and sea behind the jetty, whose boards are at y."""
    s.rect(0, 0, s.w, s.h, '#dff0f4')
    s.add(cloud(300, 50), cloud(560, 84, .7))
    s.rect(0, y - water, s.w, s.h - y + water, '#9dcbd8')
    waves(s, [(x, y - water + d) for x, d in ((180, 24), (420, 18), (610, 30))] + [(x, yy) for x, yy in ((120, y + 100), (360, y + 112), (560, y + 96)) if yy < s.h - 6])


def string(s, x, y, long=80):
    """A string that is tied to the boards and ends under the water."""
    s.path(f'M{x} {y - 2} V{y + long}', stroke='#fffdf7', width=5, opacity=0)
    s.path(f'M{x} {y - 2} V{y + long}', stroke='#cf4a3c', width=3, opacity=0)
    s.add(f'<path d="M{x} {y + 2} q-13 -9 -13 1 q3 6 13 -1 q13 -9 13 1 q-3 6 -13 -1" fill="none" stroke="#cf4a3c" stroke-width="3"/>')
    s.ring(x, y + long, 17, 5, '#fff', 2.4, dash='')


def says(s, x, y, words):
    w = 30 + 17 * len(words)
    s.add(f'<path d="M{x} {y + 18} L{x - 22} {y + 48} L{x + 22} {y + 20} Z" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    s.rect(x - 14, y - 28, w, 50, '#fff', INK, 2, r=18)
    s.add(f'<path d="M{x + 2} {y + 16} h18 v6 h-18 Z" fill="#fff"/>')
    s.text(x - 14 + w / 2, y + 7, words, size=28, bold=True)


def fish(x, y, k=1.0, look=1, colour='#f0a65c'):
    return (f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M-22 0 L-44 -15 V15 Z" fill="{colour}"/><path d="M-26 0 C-12 -22 16 -24 32 0 C16 24 -12 22 -26 0 Z" fill="{colour}"/>'
            f'<circle cx="16" cy="-5" r="5.5" fill="#fff"/><circle cx="18" cy="-5" r="2.4" fill="{INK}" stroke="none"/><path d="M4 -10 q-7 10 0 20 M28 5 q-6 3 -9 0" fill="none"/></g>')


def shoe(x, y, colour, k=1.0):
    """A shoe from the side; its sole is at y and its toe looks to the right."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"><path d="M-28 -6 V-42 Q-16 -36 -4 -42 L6 -26 Q32 -24 32 -6 Z" fill="{colour}"/><path d="M-30 -7 H34 V0 H-30 Z" fill="#f6f1e4"/>'
            '<path d="M-6 -32 l9 -5 M0 -24 l9 -5" stroke="#fff" stroke-width="3"/><path d="M-28 -42 Q-16 -36 -4 -42 Q-16 -47 -28 -42 Z" fill="#4a3a2c"/></g>')


def paper(x, y):
    """The wet newspaper, small, on its string."""
    return (f'<g transform="translate({x} {y})" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M-20 0 H20 V46 L10 46 L5 36 L-3 46 H-20 Z" fill="#f3efe2"/>'
            '<path d="M-13 9 H13" stroke="#8d8a80" stroke-width="5"/><path d="M-13 19 H13 M-13 27 H13 M-13 35 H-2" stroke="#a7a294" stroke-width="3"/></g>')


def tin(x, y):
    """The red tin with the lunch, shut tightly."""
    return (f'<g transform="translate({x} {y})" stroke="{INK}" stroke-width="2"><rect x="-27" y="0" width="54" height="36" rx="7" fill="#cf4a3c"/><path d="M-27 12 H27"/><rect x="-6" y="7" width="12" height="11" rx="2" fill="#edc03e"/></g>')


TEXT = {
    'en': dict(one='One!', strings='A jetty from the side, with the shore at the left and two strings that hang into the water', says='Oliver stands on the first post at the shore, and he says: One!', paper='On the string hangs a wet newspaper, and two fishes look at it',
               same='Alice stands on the first post at the shore', lands='Alice has jumped from the first post to the next one', both='The jetty twice: above, Oliver says one on the first post and lands on the fourth post, beside the newspaper; below, Alice begins with zero on the first post and lands on the fifth post, beside the red tin', numbers='The jetty with a number on each post', shoes='A row of shoes, and the first one stands at the door'),
    'vi': dict(one='Một!', strings='Cầu tàu nhìn ngang, bờ ở bên trái, có hai sợi dây thả xuống nước', says='Oliver đứng trên chiếc cọc đầu tiên ở bờ và nói: Một!', paper='Đầu dây treo một tờ báo ướt, hai con cá đang nhìn',
               same='Alice đứng trên chiếc cọc đầu tiên ở bờ', lands='Alice vừa nhảy từ chiếc cọc đầu tiên sang cọc bên cạnh', both='Cầu tàu vẽ hai lần: hàng trên, Oliver nói một ở cọc đầu tiên và dừng ở cọc thứ tư, cạnh tờ báo; hàng dưới, Alice bắt đầu từ số 0 và dừng ở cọc thứ năm, cạnh hộp đỏ', numbers='Cầu tàu, cọc nào cũng có số', shoes='Một dãy giày, chiếc đầu tiên đặt cạnh cửa'),
}


def draw(lang, t, num):
    # 1: two strings
    s = Sheet(700, 400)
    coast(s, 250)
    at = jetty(s, 50, 250, 58, LAST, labels=False)
    for n in STRINGS:
        string(s, at(n), 250, 92)
    s.add(bucket(at(9), 250, .8), kit.person('abel', at(10), 250, 1.05, 1, 12))
    s.line(at(10) + 48, 140, 692, 96, DARK, 4)
    s.line(692, 96, 692, 330, INK, 1.3)
    s.dot(692, 332, '#cf4a3c', 6)
    s.save('01', lang, t['strings'])

    def near(words='', who='oliver', on=0):
        """The first posts, near to the eye."""
        s = Sheet(700, 430)
        coast(s, 290, 90)
        at = jetty(s, 100, 290, 112, 5, labels=False)
        for n in STRINGS:
            string(s, at(n), 290, 96)
        s.add(kit.person(who, at(on), 276, 1.5, 1, -6 if words else -50))
        if words:
            says(s, at(on) + 54, 84, words)
        return s, at

    # 2: he has not jumped
    s, at = near(t['one'])
    s.save('02', lang, t['says'])

    # 3: wet
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#dff0f4')
    s.add(cloud(110, 60, .8), cloud(600, 90, .8))
    s.rect(0, 322, 700, 108, '#9dcbd8')
    s.path('M350 0 V62', stroke='#cf4a3c', width=5, opacity=0)
    s.path('M214 64 L486 58 L492 300 L452 306 L440 286 L424 300 L410 276 L392 292 L380 312 L222 304 Z', fill='#f3efe2', stroke=INK, width=2.5)
    s.path('M214 64 Q350 88 486 58 L486 72 Q350 104 215 80 Z', fill='#dcd6c4', stroke=INK, width=1.6)
    for a, w in ((240, 220),):
        s.rect(a, 112, w, 22, '#8d8a80', r=3)
    s.rect(240, 150, 96, 74, '#c9c4b4', '#8d8a80', 2)
    s.path('M248 216 Q270 176 290 204 T328 196 V216 Z', fill='#8d8a80')
    for y in range(156, 262, 15):
        s.line(354, y, 460 if y < 250 else 420, y, '#a7a294', 5)
    for y in range(242, 292, 15):
        s.line(242, y, 334, y, '#a7a294', 5)
    for x, y in ((230, 316), (286, 324), (342, 318), (474, 314), (258, 346)):
        s.add(f'<path d="M{x} {y} q-7 13 0 16 q7 -3 0 -16 Z" fill="#3f93ad"/>')
    waves(s, [(40, 340), (600, 336), (330, 410)])
    s.add(fish(150, 378, 1.15, 1), fish(540, 380, 1.15, -1, '#e9c95a'))
    s.save('03', lang, t['paper'])

    # 4: the same place
    s, at = near(who='alice')
    s.save('04', lang, t['same'])

    # 5: the first jump
    s, at = near(who='alice', on=1)
    jump(s, at(0), at(1) - 22, 274, 74)
    s.rect(at(0) + 12, 148, 44, 46, CREAM, RUST, 2.4, r=8)
    s.text(at(0) + 34, 182, '1', size=32, bold=True)
    s.save('05', lang, t['lands'])

    # 6: above the way of Oliver, below the way of Alice, and over each post what is said there
    s = Sheet(700, 560)
    for top, who, end, words in ((0, 'oliver', PAPER, SAID), (280, 'alice', LUNCH, COUNTED)):
        y = top + 176
        s.rect(0, top, 700, 280, '#dff0f4')
        s.rect(0, y - 40, 700, 280 - (y - 40 - top), '#9dcbd8')
        waves(s, [(330, y - 26), (40, y + 92), (618, y + 84)])
        at = jetty(s, 90, y, 118, 5, labels=False)
        for n, thing in zip(STRINGS, (paper, tin), strict=True):
            s.line(at(n), y + 6, at(n), y + 44, '#cf4a3c', 3)
            s.add(thing(at(n), y + 44))
        for n in range(end):
            jump(s, at(n) + 4, at(n + 1) - 6 - 18 * (n + 1 == end), y - 16, 36)
        s.add(kit.person(who, at(end) + 4, y - 14, .74, 1, -50))
        for n, word in enumerate(words):
            px = at(n) + (4 if n == end else 0)
            s.rect(px - 20, top + 14, 40, 42, CREAM, RUST, 2.4, r=8)
            s.text(px, top + 45, str(word), size=30, bold=True)
    s.line(0, 280, 700, 280, '#fff', 6)
    s.save('06', lang, t['both'])

    # 7: the numbers
    s = Sheet(700, 360)
    coast(s, 230)
    at = jetty(s, 50, 230, 58, LAST, size=25)
    s.add(kit.person('oliver', at(1) + 10, 230, 1.0, 1, 20), kit.person('alice', at(4) - 4, 230, 1.05, 1, 10), bucket(at(9), 230, .8), kit.person('abel', at(10), 230, 1.05, -1, -8))
    s.rect(at(4) + 34, 158, 30, 20, '#cf4a3c', INK, 1.8, r=4)
    s.line(at(4) + 34, 165, at(4) + 64, 165, INK, 1.4)
    s.save('07', lang, t['numbers'])

    # 8: now you
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#fbf3e2')
    s.rect(0, 200, 700, 100, '#dcb98a')
    s.line(0, 200, 700, 200, DARK, 2.5)
    for x in range(40, 760, 110):
        s.line(x, 201, x - 40, 300, '#b98f5e', 1.4)
    s.rect(0, 12, 66, 188, '#3f78b5', DARK, 3)
    s.rect(10, 28, 40, 64, '#5a8fc8', DARK, 1.5)
    s.rect(10, 108, 40, 74, '#5a8fc8', DARK, 1.5)
    s.dot(56, 112, '#edc03e', 5)
    for i in range(SHOES):
        s.add(shoe(58 + 82 * i, 262, ('#cf4a3c', '#3f78b5', '#5f8f5b', '#8161ab')[i // 2], .96))
    s.save('08', lang, t['shoes'])


both(draw, TEXT)
