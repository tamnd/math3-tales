"""The pictures of the workshop of S1 chapter 5: the tray of the play, the tray with a sun and a moon, and seven puzzles.

Each puzzle is data, and the asserts hold the answers that stand in the text.
"""
import runpy
from pathlib import Path

from landing import DARK, INK, waves
from sheet import Sheet, both

A = runpy.run_path(str(Path(__file__).resolve().parent.parent / 'adding.py'))
aboard, raft, rope_plus, tray, box, lantern, word, slate, letter, crab, spoon, potato, evening, hang, label = (
    A[n] for n in 'aboard raft rope_plus tray box lantern word slate letter crab spoon potato evening hang label'.split())


def fruit(left, n, right, m):
    """n things at the left end of a tray and m at the right end, in columns of two from the outer edge."""
    ends = []
    for kind, count, side in ((left, n, -1), (right, m, 1)):
        for i in range(count):
            column, row = divmod(i, 2)
            lone = i == count - 1 and row == 0
            ends.append((kind, side * (200 - 74 * column), 0 if lone else (-38, 38)[row]))
    return ends


def side(things, which):
    return sum(1 for _, x, _ in things if x * which > 0)


PLAY = fruit('lemon', 3, 'plum', 6)
assert (side(PLAY, -1), side(PLAY, 1)) == (3, 6)
GOATS, SHEEP = ['goat'] * 5, ['sheep'] * 3
assert len(GOATS) + len(SHEEP) == 8                                     # puzzle 1
BOXED, BESIDE = 7, 3
assert [BOXED + 1 + i for i in range(BESIDE)] == [8, 9, 10]             # puzzle 2
TRAYS = {'A': ('lemon', 2, 'plum', 4), 'B': ('lemon', 4, 'plum', 2), 'C': ('plum', 4, 'lemon', 2)}
TURN = {name: (c, d, a, b) for name, (a, b, c, d) in TRAYS.items()}
assert [(p, q) for p in TRAYS for q in TRAYS if p < q and TURN[p] == TRAYS[q]] == [('A', 'C')]      # puzzle 3
WORDY = {'A': (2, 6), 'B': (4, 4), 'C': (6, 1)}                            # after the turn: fewer words, just as many, more
assert [(after > words) - (after < words) for after, words in WORDY.values()] == [-1, 0, 1]
ROW = [180, 350, 520]
assert len(ROW) + len(ROW) == 6                                         # puzzle 4
WORDS = [5, 6, 7]                                                       # puzzle 5: Oliver gives the word five to a lantern outside
assert WORDS[-1] != 5 + len(WORDS) == 8
SLATES = {'A': '7 = 5 + 2', 'B': '5 + 2 = 2 + 5', 'C': '3 + 3 = 7', 'D': '4 = 4 + 0'}
TRUE = [name for name, words in SLATES.items() if len({sum(map(int, part.split('+'))) for part in words.split('=')}) == 1]
assert TRUE == ['A', 'B', 'D']                                          # puzzle 6
HERE, COME = 3, 2
assert HERE + COME == 5                                                 # puzzle 7


def name_at(s, x, y, name):
    s.dot(x, y, INK, 17)
    s.text(x, y + 8, name, colour='#ffffff', size=23, bold=True)


TEXT = {
    'en': dict(wordy='Three trays with lemons at the left and plums at the right: A two and six, B four and four, C six and one', play='A tray with three lemons at the left end and six plums at the right end', make='The lid of a box with a sun drawn at one end and a moon at the other; four spoons lie near the sun and two potatoes near the moon',
               rafts='Five goats stand on one raft and three sheep on another', box='A closed box with the label 7, and three lanterns beside it', trays='Three trays. A has two lemons left and four plums right, B has four lemons left and two plums right, C has four plums left and two lemons right',
               wind='Three lanterns hang over wrinkled water', oliver='A closed box with the label 5 and three lanterns beside it, over which stand the numbers 5, 6 and 7', slates='Four slates: 7 = 5 + 2, 5 + 2 = 2 + 5, 3 + 3 = 7 and 4 = 4 + 0',
               blot='Three crabs sit on a stone, and the letter says 3 + blot = 5'),
    'vi': dict(wordy='Ba chiếc khay, chanh ở bên trái, mận ở bên phải: A hai và sáu, B bốn và bốn, C sáu và một', play='Chiếc khay có ba quả chanh ở đầu bên trái, sáu quả mận ở đầu bên phải', make='Một cái nắp hộp, một đầu vẽ mặt trời, đầu kia vẽ mặt trăng; bốn cái thìa nằm ở đầu mặt trời, hai củ khoai tây nằm ở đầu mặt trăng',
               rafts='Năm con dê đứng trên một bè, ba con cừu đứng trên bè khác', box='Một thùng đậy kín dán số 7, bên cạnh có ba chiếc đèn', trays='Ba chiếc khay. A có hai quả chanh bên trái, bốn quả mận bên phải. B có bốn quả chanh bên trái, hai quả mận bên phải. C có bốn quả mận bên trái, hai quả chanh bên phải',
               wind='Ba chiếc đèn treo trên mặt nước nhăn', oliver='Một thùng đậy kín dán số 5, bên cạnh có ba chiếc đèn, phía trên đèn là các số 5, 6 và 7', slates='Bốn tấm bảng: 7 = 5 + 2, 5 + 2 = 2 + 5, 3 + 3 = 7 và 4 = 4 + 0',
               blot='Ba con cua ngồi trên hòn đá, lá thư ghi 3 + vết mực = 5'),
}


def boards(s):
    s.rect(0, 0, s.w, s.h, '#e7efe2')
    s.rect(0, s.h - 92, s.w, 92, '#cda678')
    for y in (s.h - 92, s.h - 50, s.h - 16):
        s.line(0, y, s.w, y, '#a47e50', 1.6)


def draw(lang, t, num):
    # 1: the tray of the play
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#c58f57')
    tray(s, PLAY, 350, 122, 1.2)
    s.save('01', lang, t['play'])

    # 2: the tray to make
    s = Sheet(700, 400)
    A['table'](s)
    s.rect(90, 110, 520, 206, DARK, r=14)
    s.rect(90, 102, 520, 206, '#d6b384', DARK, 2.4, r=14)
    s.rect(104, 115, 492, 180, '#ecd9b6', DARK, 1.4, r=8)
    s.dot(150, 205, '#edc03e', 19)
    for a in range(8):
        s.add(f'<path d="M0 -25 V-35" stroke="#c98a1c" stroke-width="5" stroke-linecap="round" transform="translate(150 205) rotate({45 * a})"/>')
    s.add('<path d="M556 176 A30 30 0 1 0 572 226 A25 25 0 1 1 556 176 Z" fill="#3f6f9f" stroke="#2f4560" stroke-width="2"/>')
    spoons, potatoes = [(246, 142 + 42 * i) for i in range(4)], [(440, 170), (462, 246)]
    assert (len(spoons), len(potatoes)) == (4, 2)
    for x, y in spoons:
        s.add(spoon(x, y, .85))
    for x, y in potatoes:
        s.add(potato(x, y, .9))
    s.save('02', lang, t['make'])

    # 3: puzzle 1, two rafts
    s = Sheet(700, 200)
    s.rect(0, 0, 700, 200, '#9dcbd8')
    waves(s, ((40, 32), (330, 30), (610, 34), (440, 150)))
    raft(s, 16, 96, 382)
    assert len(aboard(s, GOATS, 52, 138, 72, .86)) == 5
    raft(s, 452, 96, 232)
    assert len(aboard(s, SHEEP, 490, 138, 68, .9)) == 3
    s.save('03', lang, t['rafts'])

    # 4: puzzle 2, the closed box
    s = Sheet(700, 230)
    boards(s)
    box(s, 50, 196, 1, True, BOXED)
    for i in range(BESIDE):
        s.add(lantern(340 + 125 * i, 196, .95))
    s.save('04', lang, t['box'])

    # 5: puzzle 3, which tray was turned
    s = Sheet(700, 530)
    s.rect(0, 0, 700, 530, '#c58f57')
    for i, (name, (a, n, b, m)) in enumerate(TRAYS.items()):
        y = 90 + 173 * i
        things = fruit(a, n, b, m)
        assert (side(things, -1), side(things, 1)) == (n, m)
        tray(s, things, 385, y, .84, turn=0 if name == 'A' else 180)        # B too, so that the stalks do not give C away
        name_at(s, 88, y, name)
    s.save('05', lang, t['trays'])

    # 10: three trays that will be turned
    s = Sheet(700, 530)
    s.rect(0, 0, 700, 530, '#c58f57')
    for i, (name, (n, m)) in enumerate(WORDY.items()):
        things = fruit('lemon', n, 'plum', m)
        assert (side(things, -1), side(things, 1)) == (n, m)
        tray(s, things, 385, 90 + 173 * i, .84)
        name_at(s, 88, 90 + 173 * i, name)
    s.save('10', lang, t['wordy'])

    # 6: puzzle 4, the wind
    s = Sheet(700, 380)
    evening(s, calm=False)
    hang(s, ROW, below=False)
    s.save('06', lang, t['wind'])

    # 7: puzzle 5, Oliver's words
    s = Sheet(700, 250)
    boards(s)
    box(s, 50, 216, 1, True, 5)
    for i, n in enumerate(WORDS):
        s.add(lantern(340 + 125 * i, 216, .95))
        word(s, 340 + 125 * i, 84, str(n), 30)
    s.save('07', lang, t['oliver'])

    # 8: puzzle 6, four slates
    s = Sheet(700, 270)
    s.rect(0, 0, 700, 270, '#e7efe2')
    for i, (name, words) in enumerate(SLATES.items()):
        x, y = 66 + 332 * (i % 2), 28 + 122 * (i // 2)
        slate(s, x, y, 272, 92, words, 42)
        name_at(s, x - 32, y + 46, name)
    s.save('08', lang, t['slates'])

    # 9: puzzle 7, the blot
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#f0dcae')
    s.add(f'<path d="M34 170 Q20 112 84 98 Q176 78 268 96 Q322 112 306 170 Q170 190 34 170 Z" fill="#a7adb0" stroke="{INK}" stroke-width="2"/>')
    for i in range(HERE):
        s.add(crab(82 + 88 * i, 132 + 6 * (i % 2), .86))
    letter(s, 336, 88, 340, 124)
    for x, sign in ((376, '3'), (434, '+'), (578, '='), (634, '5')):
        s.text(x, 175, sign, size=70, bold=True)
    s.add('<path d="M478 134 q10 -24 32 -16 q26 -10 32 16 q16 18 -4 32 q-10 22 -32 12 q-26 6 -28 -16 q-14 -14 0 -28 Z" fill="#3f78b5"/><circle cx="548" cy="186" r="5" fill="#3f78b5"/><circle cx="474" cy="118" r="4" fill="#3f78b5"/>')
    s.save('09', lang, t['blot'])


both(draw, TEXT)
