"""The pictures of S2 12.3: a sheet with seven squares in a row, one picture for two children, and half a cat for the thirteenth child.

The votes come from school.py. The asserts say how many pictures each animal needs when two children share one.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit
from landing import CREAM, DARK, INK, WOOD
from lane import room
from school import SCISSORS, TITLE, VOTES, animal, cat, graph, half_cat, ida, key, pair, sheet_of_paper, squares, voter
from sheet import Sheet, both

ROOM = 7
PICTURES = {kind: divmod(n, 2) for kind, n in VOTES.items()}
assert PICTURES == dict(cat=(6, 1), donkey=(5, 0), parrot=(3, 0), snail=(1, 0))
assert VOTES['cat'] > ROOM and sum(PICTURES['cat']) == ROOM                       # thirteen squares do not fit, six pictures and a half one do
SPOONS, FORKS = 7, 4

TEXT = {
    'en': dict(full='A sheet with four rows of seven squares. The row of the cat is full. Six more cats in squares lie on the table', donkeys='Ten children stand in a row, and below them are five squares with donkeys', pairs='The ten children stand in pairs, hand in hand. Below each pair is one square with a donkey',
               alone='Thirteen children who chose the cat. Six pairs hold hands and have a square with a cat below them. The last child has an empty square', cut='Ida has scissors in her hand and has cut a square with a cat down the middle. One half lies at the left and the other half at the right',
               graph='The graph of the school with the title Which animal for the door? It has six cats and half a cat, five donkeys, three parrots, one snail. A woman with a basket counts the donkeys', key='The graph of the school, and under it a sentence: one picture is 2 children', key_short='The end of the row of cats, seen from near by. The cat Euclid sits in front of it and looks at the half cat',
               home='Seven spoons and four forks, and beside them a sheet with two empty rows. Six small squares of paper of one size lie below it'),
    'vi': dict(full='Tờ giấy có bốn dãy, mỗi dãy bảy ô vuông. Dãy mèo đã đầy. Sáu ô vẽ mèo nữa còn nằm trên bàn', donkeys='Mười bạn đứng thành hàng, bên dưới có năm ô vuông vẽ lừa', pairs='Mười bạn nắm tay nhau thành từng đôi. Dưới mỗi đôi có một ô vuông vẽ lừa',
               alone='Mười ba bạn chọn mèo. Sáu đôi nắm tay nhau, đã có ô vẽ mèo ở bên dưới. Bạn cuối cùng có một ô còn trống', cut='Cô Ida cầm kéo, đã cắt đôi một ô vẽ mèo. Nửa bên trái và nửa bên phải nằm rời nhau',
               graph='Biểu đồ của trường có tên là Vẽ con gì lên cửa? Trên đó có sáu con mèo rưỡi, năm con lừa, ba con vẹt, một con ốc sên. Một bác xách làn đang đếm lừa', key='Biểu đồ của trường, bên dưới có một câu: một hình là 2 bạn', key_short='Đoạn cuối dãy mèo, nhìn thật gần. Mèo Euclid ngồi nhìn nửa con mèo trên giấy',
               home='Bảy chiếc thìa và bốn chiếc nĩa, bên cạnh là tờ giấy có hai dãy trống. Sáu mảnh giấy vuông nhỏ bằng nhau nằm bên dưới'),
}


def spoon(x, y, fork=False):
    head = ('<path d="M-9 -44 V-20 Q-9 -10 0 -9 Q9 -10 9 -20 V-44 M-3 -44 V-24 M3 -44 V-24" fill="none" stroke-width="3.4" stroke-linecap="round"/>' if fork
            else '<ellipse cy="-26" rx="12" ry="18" fill="#cfd8dc"/>')
    return f'<g transform="translate({x:.1f} {y:.1f})" stroke="#6f7a80" stroke-width="2"><path d="M-2.6 -10 H2.6 L4 42 Q0 47 -4 42 Z" fill="#cfd8dc"/>{head}</g>'


def mother(x, y, k):
    """A woman with a grey scarf and a shopping basket, who comes for her child."""
    return kit.person(('clara', dict(coat='#4d7c5a', hair='#6b4a2f')), x, y, k, -1, 12)


def draw(lang, t, num):
    # 1: seven squares, and thirteen cats
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#dcc193')
    sheet_of_paper(s, 20, 20, 440, 272, pins=False)
    squares(s, 52, 42, ROOM, 4, 56)
    for j in range(ROOM):
        s.add(animal('cat', 52 + 56 * (j + .5), 70, .86))
    left = VOTES['cat'] - ROOM
    for j in range(left):
        x, y = 520 + (j % 2) * 84, 40 + (j // 2) * 84
        s.rect(x, y, 56, 56, '#fffdf7', '#a89c80', 2)
        s.add(animal('cat', x + 28, y + 28, .86))
    s.add(f'<g transform="translate(90 400)">{kit.person("alice", 0, 60, 1.3, 1, 60)}</g>', kit.person('oliver', 250, 470, 1.35, 1, 30))
    s.save('01', lang, t['full'])

    # 2: ten children, five donkeys
    def donkeys(paired):
        s = Sheet(700, 300)
        s.rect(0, 0, 700, 300, CREAM)
        n = VOTES['donkey']
        for j in range(0, n, 2):
            if paired:
                s.add(pair('donkey', j, 70 + 70 * j, 142, 29, 1.3))
            else:
                s.add(voter('donkey', j, 62 + 64 * j, 142, 1.3), voter('donkey', j + 1, 126 + 64 * j, 142, 1.3))
        for j in range(n // 2):
            x = (190 + 80 * j) if not paired else 70 + 140 * j
            s.rect(x - 36, 196, 72, 72, '#fffdf7', INK, 2.5)
            s.add(animal('donkey', x, 232, 1.1))
            if paired:
                s.path(f'M{x - 52} 150 V164 H{x + 52} V150 M{x} 164 V190', stroke='#2f66ad', width=3.5)
        return s

    donkeys(False).save('02', lang, t['donkeys'])
    donkeys(True).save('03', lang, t['pairs'])

    # 4: six pairs and one child
    s = Sheet(700, 270)
    s.rect(0, 0, 700, 270, CREAM)
    for j in range(6):
        s.add(pair('cat', 2 * j, 56 + 98 * j, 120, 20, 1.05))
    s.add(voter('cat', 12, 56 + 98 * 6, 120, 1.05))
    for j in range(ROOM):
        x = 56 + 98 * j
        s.rect(x - 34, 172, 68, 68, '#fffdf7', INK, 2.5, r=0)
        w = 38 if j < 6 else 18
        s.path(f'M{x - w} 130 V142 H{x + w} V130 M{x} 142 V166', stroke='#2f66ad', width=3.5)
        if j < 6:
            s.add(animal('cat', x, 206, 1.05))
    s.save('04', lang, t['alone'])

    # 5: the cut
    s = Sheet(700, 330)
    room(s, 232)
    s.add(ida(90, 318, 1.5, 1, 10, SCISSORS))
    for side, x in (('left', 300), ('right', 420)):
        a = x - 84 if side == 'left' else x
        s.rect(a, 40, 84, 168, '#fffdf7', INK, 3)
        s.add(half_cat(x, 124, 2.7, side))
    s.path('M366 26 V226', stroke='#8d867a', width=2.5, extra='stroke-dasharray="7 7"')
    s.add(voter('cat', 12, 600, 318, 1.7))
    s.save('05', lang, t['cut'])

    # 6 and 7: the graph without its key, and with it
    def paper(s, x, high):
        sheet_of_paper(s, x, 14, 500, high)
        s.text(x + 250, 46, TITLE[lang], size=23)
        graph(s, x + 112, 64, 52, lang)

    s = Sheet(700, 400)
    room(s, 308)
    paper(s, 20, 276)
    s.add(mother(600, 384, 1.5), '<g stroke="#8a6238" stroke-width="2.5"><path d="M618 322 Q640 274 662 322" fill="none" stroke-width="4"/><path d="M610 322 H670 L662 362 H618 Z" fill="#b98f5e"/></g>', voter('donkey', 4, 470, 388, 1.35))
    s.save('06', lang, t['graph'])

    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#f3e4c8')
    sheet_of_paper(s, 60, 12, 580, 338)
    s.text(350, 46, TITLE[lang], size=25)
    graph(s, 186, 64, 52, lang)
    key(s, 350, 312, lang)
    s.save('07', lang, t['key'])

    # 8: the end of the row, and a cat who looks at it
    s = Sheet(700, 330)
    room(s, 250)
    s.rect(-20, 16, 446, 216, '#fffdf7', '#a89c80', 2.5)
    for j in range(3):
        s.rect(-96 + 160 * j, 44, 160, 160, 'none', '#bfb59c', 2)
    s.add(animal('cat', -16, 124, 2.45), animal('cat', 144, 124, 2.45), half_cat(304, 124, 2.45), cat(560, 318, 2.5, -1))
    s.save('08', lang, t['key_short'])

    # 9: at home
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#dcc193')
    for j in range(SPOONS):
        s.add(spoon(44 + 40 * j, 80))
    for j in range(FORKS):
        s.add(spoon(44 + 40 * j, 236, True))
    sheet_of_paper(s, 340, 24, 336, 220, pins=False)
    s.line(408, 44, 408, 224, '#c2410c', 5)
    s.line(360, 134, 656, 134, '#bfb59c', 2)
    s.add(f'<g transform="translate(374 90) scale(.8)">{spoon(0, 0)}</g>', f'<g transform="translate(374 184) scale(.8)">{spoon(0, 0, True)}</g>')
    for j in range(6):
        s.rect(352 + 54 * j, 266, 42, 42, '#fffdf7', INK, 2)
    s.save('09', lang, t['home'])


assert WOOD and DARK
both(draw, TEXT)
